# 심층 2026-12-03 ASIC 2부작 2편 — 공시·발표 원문 화면 캡처 + 문장 위치(box) → zoomshot 재료
# python scripts/deep_20261203_asic_makers/capture_docs.py
# 틀: scripts/deep_20261202_memory_peak/capture_docs.py
import json
import pathlib
import subprocess

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
FD = ROOT / "projects/20261204-market-deep-asic-links/04_assets/footage"
SRC = FD / "_src"
SRC.mkdir(parents=True, exist_ok=True)
AWS = "https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip"
KED = "https://www.kedglobal.com/korean-chipmakers/newsView/ked202612030015"
ARX = "https://arxiv.org/abs/2403.14123"
SHOTS = {  # 한 장에 한 곳 — 두 번째 문장이 화면 밖이면 따로 찍음
    "src_aws_decode": (AWS, ["largely removes that bottleneck"]),
    "src_aws_pair": (AWS, ["Trainium3 handles prefill", "one high-speed scale-out network"]),
    "src_aws_trn4": (AWS, ["5x the memory bandwidth"]),
    "src_ked": (KED, ["Amazon teams up with Samsung", "As SRAM gains traction"]),
    "src_arxiv": (ARX, ["peak server hardware FLOPS has been scaling at 3.0x/2yrs", "only scaled at 1.6 and 1.4 times every 2 years", "the primary bottleneck in AI applications, particularly in serving"]),
}

JS_FIND = """(frag) => {
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = w.nextNode())) {
    const raw = n.textContent; const norm = raw.replace(/\\s+/g,' ');
    if (norm.indexOf(frag) < 0) continue;
    const r = document.createRange();
    const i = raw.indexOf(frag);
    try { if (i >= 0) { r.setStart(n, i); r.setEnd(n, i + frag.length); } else { r.selectNodeContents(n); } }
    catch (e) { r.selectNodeContents(n); }
    const rs = [...r.getClientRects()];
    if (!rs.length) continue;
    const x0 = Math.min(...rs.map(q=>q.left)), y0 = Math.min(...rs.map(q=>q.top));
    const x1 = Math.max(...rs.map(q=>q.right)), y1 = Math.max(...rs.map(q=>q.bottom));
    return {x: x0 + scrollX, y: y0 + scrollY, w: x1 - x0, h: y1 - y0};
  }
  return null;
}"""

out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    cur = None
    for key, (url, frags) in SHOTS.items():
        if url != cur:
            pg.goto(url, wait_until="domcontentloaded", timeout=60000)
            pg.wait_for_timeout(5000)
            for lab in ("Reject All", "Reject all", "Decline", "I Agree", "Accept"):
                try:
                    pg.get_by_role("button", name=lab).first.click(timeout=1500)
                    pg.wait_for_timeout(800)
                    break
                except Exception:
                    pass
            pg.add_style_tag(content="body{font-size:22px !important} p,li,td{line-height:1.55 !important} body{max-width:1500px;margin:0 auto !important}")
            pg.wait_for_timeout(800)
            cur = url
        boxes = [pg.evaluate(JS_FIND, f) for f in frags]
        if not boxes[0]:
            print(key, "못 찾음:", frags[0])
            continue
        top = max(0, boxes[0]["y"] - 380)
        pg.evaluate(f"window.scrollTo(0,{top})")
        pg.wait_for_timeout(300)
        sy = pg.evaluate("scrollY")
        png = SRC / f"{key}.png"
        pg.screenshot(path=str(png))
        bx = [{"frag": f, "box": ([round(q["x"] - 6), round(q["y"] - sy - 4), round(q["w"] + 12), round(q["h"] + 8)] if q else None)}
              for f, q in zip(frags, boxes)]
        out[key] = {"url": url, "boxes": bx}
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(png), "-t", "60", "-r", "30",
                        "-vf", "scale=1920:1080,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", str(FD / f"{key}.mp4")], check=True)
        print(key, bx)
    b.close()

(SRC / "doc_boxes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
