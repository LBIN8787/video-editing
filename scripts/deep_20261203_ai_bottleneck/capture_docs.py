# 심층 2026-12-03 AI 병목 편 — 보도자료·녹취 원문 화면 캡처 + 문장 위치(box) → zoomshot 재료
# python scripts/deep_20261203_ai_bottleneck/capture_docs.py
import json
import pathlib
import subprocess

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
FD = ROOT / "projects/20261203-market-deep-ai-bottleneck/04_assets/footage"
SRC = FD / "_src"
SRC.mkdir(parents=True, exist_ok=True)
GEV = "https://www.gevernova.com/news/ge-vernova-reports-strong-third-quarter-2026-financial-performance"  # SEC 는 자동 도구 403 → 회사 원문
LITE = "https://www.fool.com/earnings/call-transcripts/2026/08/18/lumentum-lite-q4-2026-earnings-call-transcript/"
MSFT = "https://www.fool.com/earnings/call-transcripts/2026/08/07/microsoft-msft-q4-2026-earnings-call-transcript/"
SHOTS = {
    "src_gev": (GEV, ["Gas Power equipment backlog and slot reservation agreements grew from 116 to 122 GW"]),
    "src_lite": (LITE, ["We are way behind. Our shipments, unfortunately, on high-powered lasers."]),
    "src_msft": (MSFT, ["Customer demand continues to exceed available capacity."]),
}
JS_FIND = """(frag) => {
  const norm = s => s.replace(/\\s+/g,' ');
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = w.nextNode())) {
    const raw = n.textContent; const i = norm(raw).indexOf(frag);
    if (i < 0) continue;
    const k = raw.indexOf(frag);
    const r = document.createRange();
    try { if (k >= 0) { r.setStart(n, k); r.setEnd(n, k + frag.length); } else r.selectNodeContents(n); } catch (e) { r.selectNodeContents(n); }
    const rs = [...r.getClientRects()].filter(q => q.width > 0);
    if (!rs.length) continue;
    const x0 = Math.min(...rs.map(q=>q.left)), y0 = Math.min(...rs.map(q=>q.top));
    const x1 = Math.max(...rs.map(q=>q.right)), y1 = Math.max(...rs.map(q=>q.bottom));
    return {x: x0 + scrollX, y: y0 + scrollY, w: x1 - x0, h: y1 - y0};
  }
  return null;
}"""
import sys as _s
ONLY = set(_s.argv[1:])
if ONLY: SHOTS = {k: v for k, v in SHOTS.items() if k in ONLY}
out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for key, (url, frags) in SHOTS.items():
        pg = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        try:
            resp = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
        except Exception as e:
            print(key, "열기 실패:", e); continue
        print(key, "status", resp.status if resp else None, pg.title())
        pg.wait_for_timeout(5000)
        for lab in ("Reject All", "I Agree", "Accept", "Accept All"):
            try:
                pg.get_by_role("button", name=lab).first.click(timeout=1500); pg.wait_for_timeout(800); break
            except Exception:
                pass
        pg.evaluate("""() => { document.querySelectorAll('*').forEach(e => { const c = getComputedStyle(e);
            if (c.position === 'fixed' && e.getBoundingClientRect().top > 160) e.remove();
            else if (c.position === 'fixed' && e.getBoundingClientRect().height > 600) e.remove(); }); }""")
        pg.add_style_tag(content="body{font-size:22px !important} p,li{line-height:1.55 !important}")
        pg.wait_for_timeout(800)
        boxes = [pg.evaluate(JS_FIND, f) for f in frags]
        if not boxes[0]:
            print(key, "못 찾음:", frags[0]); pg.close(); continue
        pg.evaluate(f"window.scrollTo(0,{max(0, boxes[0]['y'] - 380)})"); pg.wait_for_timeout(400)
        sy = pg.evaluate("scrollY")
        boxes = [pg.evaluate(JS_FIND, f) for f in frags]
        png = SRC / f"{key}.png"
        pg.screenshot(path=str(png))
        bx = [{"frag": f, "box": [round(q["x"] - 6), round(q["y"] - sy - 4), round(q["w"] + 12), round(q["h"] + 8)] if q else None} for f, q in zip(frags, boxes)]
        out[key] = {"url": url, "boxes": bx}
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(png), "-t", "60", "-r", "30",
                        "-vf", "scale=1920:1080,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", str(FD / f"{key}.mp4")], check=True)
        print(key, bx)
        pg.close()
    b.close()
_old = json.loads((SRC / "doc_boxes.json").read_text(encoding="utf-8")) if (SRC / "doc_boxes.json").exists() else {}
_old.update(out); out = _old
(SRC / "doc_boxes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
