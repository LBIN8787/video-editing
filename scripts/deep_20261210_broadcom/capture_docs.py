# 심층 2026-12-10 브로드컴 공동 성명 편 — 1차 문서 원문 화면 캡처 + 문장 위치(box) → zoomshot 재료
# python scripts/deep_20261206_pqc/capture_docs.py [key ...]   (키를 주면 그것만 다시 찍음)
# 상자는 글자 범위(Range)로 재고, 두 줄에 걸치면 경고(12-04 Fable: 상자가 옆 줄을 가로지름) — 한 줄 구절만 씀
import json
import pathlib
import subprocess
import sys

import PIL.Image as I

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
FD = ROOT / "projects/20261210-market-deep-broadcom-ai-2028/04_assets/footage"
SRC = FD / "_src"
SRC.mkdir(parents=True, exist_ok=True)

SHOTS = json.loads((pathlib.Path(__file__).with_name("shots.json")).read_text(encoding="utf-8"))
CORE = r"""([frag, scroll]) => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; let txt = ''; const map = [];
 while ((n = w.nextNode())) { const t = n.textContent; for (let k = 0; k < t.length; k++) { let c = t[k]; if (/\s/.test(c)) c = ' ';
   if (c === ' ' && txt.endsWith(' ')) continue; txt += c; map.push([n, k]); } }
 let i = txt.indexOf(frag); let rs = [], n0, k0, n1, k1;
 while (i >= 0) { [n0, k0] = map[i]; [n1, k1] = map[i + frag.length - 1];
   if (scroll) { n0.parentElement.scrollIntoView({block:'center'}); window.scrollBy(0, scroll === true ? 0 : scroll); }
   const r = document.createRange(); r.setStart(n0, k0); r.setEnd(n1, k1 + 1); rs = [...r.getClientRects()].filter(q => q.width > 1 && q.height > 4);
   if (rs.length) break; i = txt.indexOf(frag, i + 1); }
 if (!rs.length) return null;
 const x0 = Math.min(...rs.map(q=>q.left)), y0 = Math.min(...rs.map(q=>q.top)), x1 = Math.max(...rs.map(q=>q.right)), y1 = Math.max(...rs.map(q=>q.bottom));
 const lines = new Set(rs.map(q => Math.round(q.top / 8))).size;
 return {x: x0, y: y0, w: x1 - x0, h: y1 - y0, lines}; }"""
outp = SRC / "doc_boxes.json"
out = json.loads(outp.read_text(encoding="utf-8")) if outp.exists() else {}
only = set(sys.argv[1:])
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    for key, sh in SHOTS.items():
        if only and key not in only:
            continue
        src = sh["src"]
        url = src if src.startswith("http") else (SRC / src).as_uri()
        pg.set_viewport_size({"width": 1920, "height": int(sh.get("vh", 1080))})
        pg.goto(url, wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(int(sh.get("wait", 5000)))
        for lab in ("Accept All Cookies", "Accept all", "Accept", "Reject All", "Got it"):
            try:
                pg.get_by_role("button", name=lab).first.click(timeout=1200); pg.wait_for_timeout(600); break
            except Exception:
                pass
        if sh.get("css"):
            pg.add_style_tag(content=sh["css"])
        pg.wait_for_timeout(1200)
        # 창 스크롤이 안 먹는 페이지(부드러운 스크롤 라이브러리) — 전체 페이지를 찍어 문장 둘레 1080 을 잘라 냄
        full = SRC / f"_{key}_full.png"
        pg.screenshot(path=str(full), full_page=not sh.get("vh"))
        bx = [pg.evaluate(CORE, [f, False]) for f in sh["frags"]]
        if sh.get("frame"):   # X 게시물 임베드(iframe) — 프레임 안에서 재고 iframe 자리·배율로 옮김
            pg.wait_for_timeout(4000)
            pg.screenshot(path=str(full), full_page=True)
            bx = []
            for f in sh["frags"]:
                q = None
                for fr in pg.frames[1:]:
                    try:
                        q = fr.evaluate(CORE, [f, False])
                    except Exception:
                        q = None
                    if q:
                        bb = fr.frame_element().bounding_box()
                        sc = bb["width"] / fr.evaluate("innerWidth")
                        q = {"x": bb["x"] + q["x"] * sc, "y": bb["y"] + q["y"] * sc, "w": q["w"] * sc, "h": q["h"] * sc, "lines": q["lines"]}
                        break
                bx.append(q)
        im = I.open(full)
        ys = [q["y"] for q in bx if q] + [q["y"] + q["h"] for q in bx if q]
        top = int(sh["top"]) if "top" in sh else int(max(0, min(im.height - 1080, (min(ys) + max(ys)) / 2 - 540)))
        im.crop((0, top, 1920, top + 1080)).save(SRC / f"{key}.png")
        out[key] = {"url": sh.get("url", src), "boxes": [{"frag": f, "box": [round(q["x"] - 6), round(q["y"] - top - 4), round(q["w"] + 12), round(q["h"] + 8)] if q else None,
                                                    "lines": q["lines"] if q else None} for f, q in zip(sh["frags"], bx)]}
        for bb in out[key]["boxes"]:
            bad = (bb["box"] is None) or bb["lines"] != 1 or bb["box"][1] < 0 or bb["box"][1] + bb["box"][3] > 1080
            print(("!! " if bad else "   ") + key, bb["lines"], bb["box"], bb["frag"][:60])
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(SRC / f"{key}.png"), "-t", "60", "-r", "30",
                        "-vf", "scale=1920:1080,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", str(FD / f"{key}.mp4")], check=True)
    b.close()
outp.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
