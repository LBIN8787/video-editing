# 심층 2026-12-03 ASIC 2부작 1편 — 공시·발표 원문 화면 캡처 + 문장 위치(box) → zoomshot 재료
# python scripts/deep_20261203_asic_makers/capture_docs.py
# 틀: scripts/deep_20261202_memory_peak/capture_docs.py
import json
import pathlib
import subprocess

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
FD = ROOT / "projects/20261203-market-deep-asic-makers/04_assets/footage"
SRC = FD / "_src"
SRC.mkdir(parents=True, exist_ok=True)
MRVL_8K = "https://investor.marvell.com/sec-filings/all-sec-filings/content/0001193125-26-356217/d412696d8k.htm"   # SEC 는 자동 브라우저를 막음 → 회사 IR 사본
AVGO_8K = "https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm"
LITE = "https://investor.marvell.com/sec-filings/all-sec-filings/content/0001193125-26-442714/d81187dex991.htm"
AWS = "https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip"
TF = "https://www.trendforce.com/news/2026/11/30/news-amazon-reportedly-pushes-direct-ai-chip-sales-to-rival-nvidia-tsmc-3nm-capacity-could-pose-a-challenge/"
SHOTS = {  # 한 장에 한 곳 — 두 번째 문장이 화면 밖이면 따로 찍음
    "src_mrvl_goog": (MRVL_8K, ["attach to the TPU ecosystem", "58,970,907", "$500 million"]),
    "src_mrvl_goog2": (MRVL_8K, ["240 equal tranches"]),
    # 브로드컴 8-K: SEC 가 자동 브라우저를 막음 — 우회하지 않고 원문 확대는 뺌 (설명 장면에 출처 표시)
    "src_mrvl_lite": (LITE, ["4.500 shares", "$115 billion", "architectural shift toward optical connectivity"]),
    "src_aws_trn4": (AWS, ["10x the compute"]),
    "src_aws_rate": (AWS, ["$25 billion annual revenue run rate"]),
    "src_aws_bedrock": (AWS, ["majority of traffic on Amazon Bedrock"]),
    "src_tf_sell": (TF, ["directly to external customers", "late 2027"]),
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

# 마벨 3분기 FY27 실적 자료 p.6 (PDF) — 'Marvell IP: building blocks' 줄
PDF = SRC / "mrvl_q3fy27.pdf"
if PDF.exists():
    import fitz   # PyMuPDF (pdftoppm 없는 PC)
    page = fitz.open(PDF)[5]
    pm = page.get_pixmap(matrix=fitz.Matrix(1920 / page.rect.width, 1080 / page.rect.height))
    pm.save(str(SRC / "src_mrvl_ip.png"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(SRC / "src_mrvl_ip.png"), "-t", "60", "-r", "30",
                    "-vf", "scale=1920:1080,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", str(FD / "src_mrvl_ip.mp4")], check=True)
    out["src_mrvl_ip"] = {"url": "https://investor.marvell.com/_assets/_66a7e50d71ac3b2b30ddb5dd8cbb4a38/marvell/db/3734/35446/presentation/2026_12_01_Marvell_Q3_FY27_financial_business_results_FINAL.pdf",
                          "boxes": "PDF p.6 — 상자 위치는 그림 보고 손으로 (make_hybrid.py)"}
(SRC / "doc_boxes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
