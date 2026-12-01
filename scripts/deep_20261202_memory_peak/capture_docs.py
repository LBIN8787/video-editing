# 심층 2026-12-02 메모리 고점 편 — 기사·보도자료 원문 화면 캡처 + 문장 위치(box) → zoomshot 재료
# python scripts/deep_20261202_memory_peak/capture_docs.py
import json
import pathlib
import subprocess

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
FD = ROOT / "projects/20261202-market-deep-memory-peak-2027/04_assets/footage"
SRC = FD / "_src"
SRC.mkdir(parents=True, exist_ok=True)
CW = "https://computerworld.com/article/4229635/memory-squeeze-set-to-tighten-through-2028-micron-says-3.html"
YH = "https://finance.yahoo.com/markets/stocks/articles/micron-stock-just-got-brutal-114708173.html"
MT = "https://www.mt.co.kr/en/stock/2026/11/18/2026111813420114599"
TF = "https://www.trendforce.com/presscenter/news/20261127-13327.html"
SHOTS = {
    "src_cw": (CW, ["much tighter in calendar 2027 and 2028", "We do not have line of sight", "Even with new cleanroom space"]),
    "src_cw_ramp": (CW, ["takes time to ramp", "starting a few quarters after initial output"]),
    "src_cw_price": (CW, ["committed more than 75% of its 2027 output", "negotiated with higher pricing based on prevailing market conditions"]),
    "src_bnp": (YH, ["downgraded Micron Technology", "as soon as mid-2027", "cut its price target to $775"]),
    "src_bnp2": (YH, ["peak at 40% in 2027", "being reduced in Vera Rubin Ultra"]),
    "src_gs": (MT, ["revised down by 70%", "this level of pessimism is excessive", "fell 54% from its June peak"]),
    "src_tf": (TF, ["1Q28", "4Q27"]),
}

JS_FIND = """(frag) => {
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = w.nextNode())) {
    const i = n.textContent.replace(/\\s+/g,' ').indexOf(frag);
    if (i >= 0) {
      const raw = n.textContent; // 원문 위치를 대략 맞춤(공백 차이 무시)
      const j = raw.indexOf(frag.split(' ')[0]);
      const r = document.createRange();
      try { r.setStart(n, Math.max(0, raw.indexOf(frag) >= 0 ? raw.indexOf(frag) : j)); r.setEnd(n, Math.min(raw.length, (raw.indexOf(frag) >= 0 ? raw.indexOf(frag) : j) + frag.length)); }
      catch (e) { r.selectNodeContents(n); }
      const rs = [...r.getClientRects()];
      if (!rs.length) continue;
      const x0 = Math.min(...rs.map(q=>q.left)), y0 = Math.min(...rs.map(q=>q.top));
      const x1 = Math.max(...rs.map(q=>q.right)), y1 = Math.max(...rs.map(q=>q.bottom));
      return {x: x0 + scrollX, y: y0 + scrollY, w: x1 - x0, h: y1 - y0};
    }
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
            pg.goto(url, wait_until="domcontentloaded", timeout=60000); pg.wait_for_timeout(5000)
            for lab in ("Reject All", "I Agree", "Accept"):
                try:
                    pg.get_by_role("button", name=lab).first.click(timeout=1500); pg.wait_for_timeout(800); break
                except Exception:
                    pass
            pg.add_style_tag(content="body{font-size:22px !important} p,li{line-height:1.55 !important}")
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
        bx = []
        for f, q in zip(frags, boxes):
            if q:
                bx.append({"frag": f, "box": [round(q["x"] - 6), round(q["y"] - sy - 4), round(q["w"] + 12), round(q["h"] + 8)]})
            else:
                bx.append({"frag": f, "box": None})
        out[key] = {"url": url, "boxes": bx}
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(png), "-t", "60", "-r", "30",
                        "-vf", "scale=1920:1080,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", str(FD / f"{key}.mp4")], check=True)
        print(key, bx)
    b.close()
(SRC / "doc_boxes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

# Computerworld 는 창이 스크롤되지 않음(쿠키 창·본문 스크롤 영역) → 전체 페이지를 찍어 잘라 냄
import PIL.Image as _I
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    pg.goto(CW, wait_until="domcontentloaded", timeout=60000); pg.wait_for_timeout(5000)
    for lab in ("Reject All", "I Agree"):
        try:
            pg.get_by_role("button", name=lab).first.click(timeout=1500); pg.wait_for_timeout(800); break
        except Exception:
            pass
    pg.add_style_tag(content="body{font-size:22px !important} p,li{line-height:1.55 !important}")
    pg.wait_for_timeout(800)
    full = SRC / "_cw_full.png"
    pg.screenshot(path=str(full), full_page=True)
    b.close()
im = _I.open(full)
data = json.loads((SRC / "doc_boxes.json").read_text(encoding="utf-8"))
for key in ("src_cw", "src_cw_ramp", "src_cw_price"):
    frags = SHOTS[key][1]
    with sync_playwright() as pw:
        pass
    bx0 = data[key]["boxes"]
    top = max(0, min(im.height - 1080, bx0[0]["box"][1] - 380))
    im.crop((0, top, 1920, top + 1080)).save(SRC / f"{key}.png")
    for q in bx0:
        if q["box"]:
            q["box"][1] -= top
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(SRC / f"{key}.png"), "-t", "60", "-r", "30",
                    "-vf", "scale=1920:1080,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", str(FD / f"{key}.mp4")], check=True)
    print("cw crop", key, top, bx0)
(SRC / "doc_boxes.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
