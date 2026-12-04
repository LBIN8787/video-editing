# 심층 2026-12-03 구리 벽 편 — 엔비디아 블로그 원문 화면 캡처 + 문장 위치(box) → zoomshot 재료
# python scripts/deep_20261203_copper/capture_docs.py  (창 스크롤이 안 먹는 페이지라 전체 페이지를 찍어 잘라 냄)
import json
import pathlib
import subprocess

import PIL.Image as I
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
FD = ROOT / "projects/20261203-market-pqc-lattice/04_assets/footage"
SRC = FD / "_src"
SRC.mkdir(parents=True, exist_ok=True)
T = "https://www.tenable.com/blog/anthropics-lattice-cryptography-papers-what-they-mean-for-post-quantum-security"
B = "https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/"
SHOTS = {"src_t_nopract": (T, ["the results do not have practical, real-world consequences for today's security systems"]),
         "src_t_block": (T, ["For comparison, the observable universe has roughly", "build their lattices from blocks of a fixed size (256)"]),
         "src_t_default": (T, ["ML-KEM is already the default post-quantum key exchange in major browsers"]),
         "src_t_improve": (T, ["It is reasonable to expect that the attack will be improved in the near future"]),
         "src_bd_nsa": (B, ["immediately accelerate", "Frontier SI companies have engaged with the U.S. government", "Adversaries are already collecting encrypted information"]),
         "src_bd_public": (B, ["do not present an immediate and widespread threat"]),
         "src_bd_prince": (B, ["Assume anything that uses RSA or Elliptic Curve cryptography."])}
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
        im = I.open(full)
        ys = [q["y"] for q in bx if q]
        top = int(max(0, min(im.height - 1080, (min(ys) + max(ys)) / 2 - 500)))
        im.crop((0, top, 1920, top + 1080)).save(SRC / f"{key}.png")
        out[key] = {"url": url, "boxes": [{"frag": f, "box": [round(q["x"] - 6), round(q["y"] - top - 4), round(q["w"] + 12), round(q["h"] + 8)] if q else None}
                                          for f, q in zip(frags, bx)]}
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(SRC / f"{key}.png"), "-t", "60", "-r", "30",
                        "-vf", "scale=1920:1080,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", str(FD / f"{key}.mp4")], check=True)
        print(key, top, out[key]["boxes"])
    b.close()
(SRC / "doc_boxes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
