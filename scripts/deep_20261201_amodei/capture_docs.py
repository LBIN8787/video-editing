# 심층 2026-12-01 아모데이 편 — 에세이 원문 화면(1·2편)을 1920×1080 로 찍고, 문장마다 화면 위 위치(box)를 기록 → 60초 mp4 (zoomshot 재료)
# python scripts/deep_20261201_amodei/capture_docs.py
import json
import pathlib
import subprocess

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
FD = ROOT / "projects/20261201-market-deep-amodei-speed-limit/04_assets/footage"
SRC = FD / "_src"
SRC.mkdir(parents=True, exist_ok=True)
P2 = "https://darioamodei.com/post/we-must-pace-the-frontier-part-2"
P1 = "https://darioamodei.com/post/we-must-pace-the-frontier"
# key: (url, 찾을 문장 조각들 — 첫 조각에 화면 가운데를 맞춤)
SHOTS = {
    "src_delay": (P2, ["delayed the pretraining of our next model", "not due to any safety or security incidents", "We will extend the delay"]),
    "src_rsi": (P2, ["60 to 90 days", "control rod"]),
    "src_14d": (P2, ["For the first 14 days after training"]),
    "src_floor": (P2, ["floor rather than a ceiling", "something I publicly fought against", "states should be free to go further"]),
    "src_chips": (P2, ["Chip Security"]),
    "src_gap": (P2, ["rarely more than a few months apart"]),
    "src_pace": (P2, ["limiting the amount of compute", "certain capability thresholds", "currently more enthusiastic about (b)"]),
    "src_revenue": (P2, ["given up revenue or substantial chunks", "infeasible and undesirable"]),
    "src_p1": (P1, ["We must slow the pace at which we improve"]),
    "src_p1b": (P1, ["pacing does not mean halting"]),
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
            pg.goto(url, wait_until="networkidle", timeout=60000)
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
