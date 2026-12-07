# 심층 2026-12-06 'AI 양쪽 간극 — 거래소' 편 — 인용 원문 3곳 화면 + 문장 위치(box) → zoomshot 재료 (doc_boxes.json)
# python scripts/deep_20261206_both_ways/capture_docs.py
# PDF(Cboe 콜 원고·마크스 메모)는 PyMuPDF 로 쪽을 1920 폭으로 그리고 search_for 로 글자 상자를 잼.
# HTML(CME 8-K 보도자료, sec.gov)은 Playwright 로 글자 범위(Range)를 잼. 모두 한 줄 구절만(두 줄이면 '!!').
import json
import pathlib
import subprocess

import PIL.Image as I
import pymupdf

ROOT = pathlib.Path(__file__).resolve().parents[2]
FD = ROOT / "projects/20261206-market-deep-ai-both-ways/04_assets/footage"
SRC = FD / "_src"
SRC.mkdir(parents=True, exist_ok=True)

PDFS = {
    "doc_cboe": {"pdf": "cboe3q26.pdf", "url": "https://s202.q4cdn.com/174824971/files/doc_financials/2026/q3/3Q26-Earnings-Script-Final.pdf",
                 "page": 2, "frags": ["SPX options volume has kept growing across market cycles and volatility regimes."]},
    "doc_marks": {"pdf": "marks.pdf", "url": "https://www.brookfield.com/sites/default/files/documents/A%20Memo%20From%20Howard%20Marks_A%20Layman%20Thinks%20About%20AI.pdf",
                  "page": 4, "frags": ["The key here is that data centers aren’t a “layup.”",
                                       "I think the successes of the winners and failures of the losers",
                                       "may be even more pronounced than is usual in “infrastructure.”"]},
}
HTML = {
    "doc_cme": {"url": "https://finviz.com/news/405063/cme-group-inc-reports-highest-q3-revenue-on-record-for-q3-2026",
                "css": "",
                "frags": ["said CME Group Chairman and Chief Executive Officer Terry Duffy", "As uncertainty intensified in Q3, clients turned to CME Group in record numbers to manage risk and"]},
}
out_p = SRC / "doc_boxes.json"
out = json.loads(out_p.read_text(encoding="utf-8")) if out_p.exists() else {}


def finish(key, full, bx, url, frags):
    im = I.open(full)
    ys = [q["y"] for q in bx if q] + [q["y"] + q["h"] for q in bx if q]
    top = int(max(0, min(im.height - 1080, (min(ys) + max(ys)) / 2 - 540)))
    im.crop((0, top, 1920, top + 1080)).convert("RGB").save(SRC / f"{key}.png")
    out[key] = {"url": url, "boxes": [{"frag": f, "box": [round(q["x"] - 6), round(q["y"] - top - 4), round(q["w"] + 12), round(q["h"] + 8)] if q else None,
                                       "lines": q["lines"] if q else None} for f, q in zip(frags, bx)]}
    for bb in out[key]["boxes"]:
        bad = (bb["box"] is None) or bb["lines"] != 1 or bb["box"][1] < 0 or bb["box"][1] + bb["box"][3] > 1080
        print(("!! " if bad else "   ") + key, bb["lines"], bb["box"], bb["frag"][:60])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(SRC / f"{key}.png"), "-t", "60", "-r", "30",
                    "-vf", "scale=1920:1080,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", str(FD / f"{key}.mp4")], check=True)


import sys
ONLY = set(sys.argv[1:])
for key, sh in PDFS.items():
    if ONLY and key not in ONLY:
        continue
    pg = pymupdf.open(SRC / sh["pdf"])[sh["page"]]
    z = 1920 / pg.rect.width
    full = SRC / f"_{key}_full.png"
    pg.get_pixmap(matrix=pymupdf.Matrix(z, z)).save(str(full))
    bx = []
    for f in sh["frags"]:
        r = pg.search_for(f)
        if not r:
            bx.append(None)
            continue
        lines = len({round(q.y0) for q in r})
        x0, y0, x1, y1 = min(q.x0 for q in r), min(q.y0 for q in r), max(q.x1 for q in r), max(q.y1 for q in r)
        bx.append({"x": x0 * z, "y": y0 * z, "w": (x1 - x0) * z, "h": (y1 - y0) * z, "lines": lines})
    finish(key, full, bx, sh["url"], sh["frags"])

CORE = r"""(frag) => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; let txt = ''; const map = [];
 while ((n = w.nextNode())) { const t = n.textContent; for (let k = 0; k < t.length; k++) { let c = t[k]; if (/\s/.test(c)) c = ' ';
   if (c === ' ' && txt.endsWith(' ')) continue; txt += c; map.push([n, k]); } }
 const i = txt.indexOf(frag); if (i < 0) return null;
 const [n0, k0] = map[i]; const [n1, k1] = map[i + frag.length - 1];
 const r = document.createRange(); r.setStart(n0, k0); r.setEnd(n1, k1 + 1); const rs = [...r.getClientRects()].filter(q => q.width > 1);
 const x0 = Math.min(...rs.map(q=>q.left)), y0 = Math.min(...rs.map(q=>q.top)) + window.scrollY, x1 = Math.max(...rs.map(q=>q.right)), y1 = Math.max(...rs.map(q=>q.bottom)) + window.scrollY;
 const lines = new Set(rs.map(q => Math.round(q.top / 8))).size;
 return {x: x0, y: y0, w: x1 - x0, h: y1 - y0, lines}; }"""
if HTML:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        p = b.new_page(viewport={"width": 1920, "height": 1080},
                       user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36")
        for key, sh in HTML.items():
            if ONLY and key not in ONLY:
                continue
            p.goto(sh["url"], wait_until="domcontentloaded", timeout=90000)
            p.wait_for_timeout(2500)
            if sh.get("css"):
                p.add_style_tag(content=sh["css"])
            p.wait_for_timeout(800)
            full = SRC / f"_{key}_full.png"
            p.screenshot(path=str(full), full_page=True)
            bx = [p.evaluate(CORE, f) for f in sh["frags"]]
            finish(key, full, bx, sh["url"], sh["frags"])
        b.close()
out_p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
