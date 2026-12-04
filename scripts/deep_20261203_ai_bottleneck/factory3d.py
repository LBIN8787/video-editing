"""ai-factory 탁상 디오라마 렌더 (시각 연구소 시안, manual/15) — styles/lab/ai-factory/set/factory.html 을 브라우저로 프레임마다 뽑아 mp4.

python scripts/deep_20261203_ai_bottleneck/factory3d.py queue  --stills 3,8,13,18,26,33,39 [--out 폴더]   # 확인용 정지 화면
python scripts/deep_20261203_ai_bottleneck/factory3d.py detour --video --out <프로젝트>/04_assets/footage/gfx_detour.mp4
길이는 02_script/gfx_timing.json 의 dur (gfx_queue · gfx_detour). 같은 HTML·길이면 다시 만들지 않음(.sig).
"""
from __future__ import annotations

import argparse, base64, functools, hashlib, http.server, json, subprocess, sys, threading, time
from pathlib import Path

WT = Path(__file__).resolve().parents[2]                       # 이 작업 폴더
SERVE = WT                                                     # three.js 는 저장소 본체 tools/ 에 있음 → 본체를 함께 서빙
REPO = WT if (WT / "tools/hyperframes/node_modules/three").exists() else Path(r"D:/ytflow/video-editing")
SET = WT / "styles/lab/ai-factory/set/factory.html"
FONT = WT / "ytflow/assets/fonts/NanumGothic-ExtraBold.ttf"
TIMING = WT / "projects/20261203-market-deep-ai-bottleneck-gfx/02_script/gfx_timing.json"
FPS = 30


class _H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

    def translate_path(self, path):
        p = path.split("?")[0]
        if p.startswith("/tools/"):
            return str(REPO / p.lstrip("/"))
        return str(WT / p.lstrip("/"))


def serve() -> int:
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv.server_address[1]


def open_page(pw, shot: str):
    port = serve()
    b = pw.chromium.launch(headless=True, args=["--enable-gpu", "--ignore-gpu-blocklist", "--use-angle=d3d11", "--enable-unsafe-webgpu"])
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    pg.on("console", lambda m: print("[page]", m.text) if m.type in ("error", "warning") else None)
    pg.on("pageerror", lambda e: print("[pageerror]", e))
    pg.add_init_script(f"window.CFG={json.dumps({'shot': shot, 'font': '/ytflow/assets/fonts/NanumGothic-ExtraBold.ttf'})}")
    for k in range(4):   # 가끔 모듈 하나가 연결 거부로 안 읽혀 멈춤 → 다시 읽기 (2026-12-04)
        pg.goto(f"http://127.0.0.1:{port}/styles/lab/ai-factory/set/factory.html")
        try:
            pg.wait_for_function("window.ready !== undefined", timeout=20000)
            break
        except Exception:
            print(f"[retry] 페이지 다시 읽기 {k + 1}")
    else:
        raise RuntimeError("세트 페이지를 읽지 못함")
    pg.evaluate("window.ready")
    print("[gpu]", pg.evaluate("window.gpu()"))
    return b, pg


def jpeg(pg, t: float, q: float = 0.92) -> bytes:
    d = pg.evaluate(f"window.frame({t:.4f}, {q})")
    return base64.b64decode(d.split(",", 1)[1])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("shot", choices=["queue", "detour", "factory", "optic", "memory", "why"])
    ap.add_argument("--stills", default="")
    ap.add_argument("--video", action="store_true")
    ap.add_argument("--out", default="")
    ap.add_argument("--dur", type=float, default=0)
    a = ap.parse_args(argv)
    from playwright.sync_api import sync_playwright
    dur = a.dur or json.loads(TIMING.read_text(encoding="utf-8"))[f"gfx_{a.shot}"]["dur"]
    with sync_playwright() as pw:
        b, pg = open_page(pw, a.shot)
        if a.stills:
            out = Path(a.out or ".")
            out.mkdir(parents=True, exist_ok=True)
            for s in [float(x) for x in a.stills.split(",")]:
                t0 = time.time(); data = jpeg(pg, s)
                f = out / f"{a.shot}_{s:05.1f}.jpg"; f.write_bytes(data); print(f, f"{time.time() - t0:.2f}s")
        if a.video:
            out = Path(a.out)
            sig = hashlib.sha1(SET.read_bytes() + f"{a.shot}{dur:.3f}".encode()).hexdigest()
            sf = out.with_suffix(".sig")
            if out.exists() and sf.exists() and sf.read_text() == sig:
                print("[cache] 같음 —", out); return 0
            n = int(round(dur * FPS))
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS), str(out)],
                                  stdin=subprocess.PIPE)
            t0 = time.time()
            for i in range(n):
                ff.stdin.write(jpeg(pg, i / FPS, 0.95))
                if i % 150 == 0:
                    print(f"  {i}/{n}  {time.time() - t0:.0f}s", flush=True)
            ff.stdin.close(); ff.wait()
            sf.write_text(sig)
            print("[done]", out, f"{time.time() - t0:.0f}s")
        b.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
