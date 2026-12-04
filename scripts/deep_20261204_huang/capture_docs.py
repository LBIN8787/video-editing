# 심층 2026-12-04 황 청문회 편 — 엔비디아 SEC 공시 원문 화면 캡처 + 문장 위치(box) → zoomshot 재료
# python scripts/deep_20261204_huang/capture_docs.py
# 공시 원문(htm)은 EDGAR 에서 받은 파일(_src/*.htm)을 그대로 연다 — 주소는 DOCS 에.
import json
import pathlib
import subprocess

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
FD = ROOT / "projects/20261204-market-deep-huang-senate-oath/04_assets/footage"
SRC = FD / "_src"
SHOTS = {
    "doc_k25": ("k25.htm", ["23,684", "Customers use Singapore to centralize invoicing while our products are almost always shipped elsewhere",
                            "Singapore were less than 2% of fiscal year 2025 total revenue"]),
    "doc_q2fy26": ("nvda-20250727.htm", ["10,156", "Singapore represented 22%",
                                         "Over 99% of controlled Data Center compute revenue billed to Singapore was for orders from U.S.-based customers"]),
    "doc_q3fy26": ("nvda-20251026.htm", ["Geographic Revenue based upon Customer Headquarters Location",
                                          "Previously, revenue by geographic area was reported based on the billing location of our customers",
                                          "The end customer and shipping location may be different"]),
    "doc_q2fy27": ("q2fy27.htm", ["If we were ever found to have violated export control laws", "even if the violation occurred without our knowledge"]),
}
CORE = """(frag, scroll) => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; let txt = ''; const map = [];
 while ((n = w.nextNode())) { const t = n.textContent; for (let k = 0; k < t.length; k++) { let c = t[k]; if (/\s/.test(c)) c = ' ';
   if (c === ' ' && txt.endsWith(' ')) continue; txt += c; map.push([n, k]); } }
 const i = txt.indexOf(frag); if (i < 0) return null;
 const [n0, k0] = map[i]; const [n1, k1] = map[i + frag.length - 1];
 if (scroll) n0.parentElement.scrollIntoView({block:'center'});
 const r = document.createRange(); r.setStart(n0, k0); r.setEnd(n1, k1 + 1); const rs = [...r.getClientRects()].filter(q => q.width > 1);
 const x0 = Math.min(...rs.map(q=>q.left)), y0 = Math.min(...rs.map(q=>q.top)), x1 = Math.max(...rs.map(q=>q.right)), y1 = Math.max(...rs.map(q=>q.bottom));
 return {x: x0, y: y0, w: x1 - x0, h: y1 - y0}; }"""
out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    for key, (fn, frags) in SHOTS.items():
        pg.goto((SRC / fn).as_uri(), wait_until="domcontentloaded", timeout=120000)
        pg.add_style_tag(content="body{zoom:1.55 !important; background:#fff !important}")
        pg.wait_for_timeout(1500)
        first = pg.evaluate(CORE, [frags[0], True]) if False else pg.evaluate("([f,s]) => (" + CORE + ")(f,s)", [frags[0], True])
        pg.wait_for_timeout(500)
        bx = [pg.evaluate("([f,s]) => (" + CORE + ")(f,s)", [f, False]) for f in frags]
        pg.screenshot(path=str(SRC / f"{key}.png"))
        out[key] = {"file": fn, "boxes": [{"frag": f, "box": [round(q["x"] - 6), round(q["y"] - 4), round(q["w"] + 12), round(q["h"] + 8)] if q else None}
                                          for f, q in zip(frags, bx)]}
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(SRC / f"{key}.png"), "-t", "60", "-r", "30",
                        "-vf", "scale=1920:1080,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", str(FD / f"{key}.mp4")], check=True)
        print(key, out[key]["boxes"])
    b.close()
(SRC / "doc_boxes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
