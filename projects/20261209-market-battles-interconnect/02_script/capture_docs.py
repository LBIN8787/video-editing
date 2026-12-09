# 싸움 지도 편 — 마벨 12/8 AEC 보도자료 원문 화면 캡처 + 문장 위치(box) → zoomshot 재료 (scripts/deep_20261203_copper/capture_docs.py 와 같은 방식)
import json, pathlib, subprocess
import PIL.Image as I
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[3]
FD = ROOT / "projects/20261209-market-battles-interconnect/04_assets/footage"
SRC = FD / "_src"
SRC.mkdir(parents=True, exist_ok=True)
URL = "https://investor.marvell.com/news-events/press-releases/detail/1046/marvell-introduces-industry-leading-active-electrical-cable-product-line-to-extend-copper-reach-for-ai-infrastructure"
SHOTS = {"src_mrvl": (URL, ["today announced the Marvell active electrical cable (AEC) product line", "general availability expected in Q1 2027"])}
JS = """(frag) => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
 while ((n = w.nextNode())) { const raw = n.textContent; const i = raw.indexOf(frag); if (i < 0) continue;
  const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + frag.length); const rs = [...r.getClientRects()]; if (!rs.length) continue;
  const x0 = Math.min(...rs.map(q=>q.left)), y0 = Math.min(...rs.map(q=>q.top)), x1 = Math.max(...rs.map(q=>q.right)), y1 = Math.max(...rs.map(q=>q.bottom));
  return {x: x0 + scrollX, y: y0 + scrollY, w: x1 - x0, h: y1 - y0}; } return null; }"""
out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    for key, (url, frags) in SHOTS.items():
        pg.goto(url, wait_until="domcontentloaded", timeout=60000); pg.wait_for_timeout(6000)
        for lab in ("Accept All Cookies", "Accept", "Reject All"):
            try:
                pg.get_by_role("button", name=lab).first.click(timeout=1500); pg.wait_for_timeout(800); break
            except Exception:
                pass
        pg.add_style_tag(content="body{font-size:22px !important} p,li{line-height:1.55 !important}")
        pg.wait_for_timeout(1000)
        full = SRC / f"_{key}_full.png"
        pg.screenshot(path=str(full), full_page=True)
        bx = [pg.evaluate(JS, f) for f in frags]
        print(bx)
        im = I.open(full)
        ys = [q["y"] for q in bx if q]
        top = int(max(0, min(im.height - 1080, (min(ys) + max(ys)) / 2 - 500)))
        im.crop((0, top, 1920, top + 1080)).save(SRC / f"{key}.png")
        out[key] = {"url": url, "boxes": [{"frag": f, "box": [round(q["x"] - 6), round(q["y"] - top - 4), round(q["w"] + 12), round(q["h"] + 8)] if q else None} for f, q in zip(frags, bx)]}
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(SRC / f"{key}.png"), "-t", "60", "-r", "30",
                        "-vf", "scale=1920:1080,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", str(FD / f"{key}.mp4")], check=True)
        print(key, top, out[key]["boxes"])
    b.close()
(SRC / "doc_boxes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
