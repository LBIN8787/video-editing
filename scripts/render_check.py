"""렌더 + 검사 한 번에 — 결과는 다섯 줄 안팎만 (2026-12-01 사용자: 렌더 토큰 최적화).

하는 일 (하이브리드 영상):
  1) 02_script/make_hybrid.py 가 있으면 다시 돌려 hybrid.json 을 만든다
  2) edge-tts 경로를 잡고 YTFLOW_TTS=edge(무료 목소리)로 `python -m ytflow hybrid` — 긴 출력은 05_edit/render.log 로
  3) 이번에 새로 그려진 장면(04_assets/hb_NNN.sig 시각이 시작 뒤)만 골라, 장면마다 프레임 2장(가운데·끝)을 작게 모아
     05_edit/changed_sheet.jpg 한 장으로 — 바뀐 장면만 눈으로 본다
  4) 겹침(overlap_qa)·싱크(sync_qa)·글자 대비(layout_qa 의 contrast 줄) 결과를 한 줄씩
  5) --preview: 휴대폰 팝업용 540p 축소판을 Drive(YTFLOW_DRIVE/영상/미리보기)에

    python scripts/render_check.py projects/<프로젝트> [--preview] [--voice elevenlabs]
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import sysconfig
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(cmd, log=None, env=None):
    with (open(log, "w", encoding="utf-8") if log else open(os.devnull, "w")) as f:
        return subprocess.run(cmd, cwd=ROOT, env=env, stdout=f, stderr=subprocess.STDOUT).returncode


def scene_starts(edit: Path) -> list[float]:
    t = json.loads((edit / "hybrid_timeline.json").read_text(encoding="utf-8"))
    rows = t if isinstance(t, list) else t.get("scenes", t)
    st = [0.0]
    for s in rows:
        st.append(st[-1] + float(s.get("dur") or s.get("end") or 0))
    return st


def duration(mp4: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def sheet(edit: Path, assets: Path, since: float) -> tuple[list[int], Path | None]:
    sigs = sorted(assets.glob("hb_*.sig"))
    changed = [int(p.stem.split("_")[1]) for p in sigs if p.stat().st_mtime >= since]
    if not changed:
        return [], None
    st, mp4 = scene_starts(edit), edit / "final.mp4"
    k = duration(mp4) / st[-1] if st[-1] else 1
    tmp = edit / "_frames"
    tmp.mkdir(exist_ok=True)
    shots = []
    for n in changed:
        if n >= len(st):
            continue
        a, b = st[n - 1] * k, st[n] * k
        for j, t in enumerate((a + (b - a) * 0.5, b - 0.6)):
            out = tmp / f"s{n:03d}_{j}.jpg"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(t, 0):.2f}", "-i", str(mp4), "-frames:v", "1",
                            "-vf", "scale=480:-1", str(out)])
            shots.append(out)
    if not shots:
        return changed, None
    from PIL import Image, ImageDraw
    cols, w, h = 4, 480, 270
    rows = (len(shots) + cols - 1) // cols
    im = Image.new("RGB", (cols * w, rows * h), (20, 20, 22))
    for i, p in enumerate(shots):
        x, y = (i % cols) * w, (i // cols) * h
        im.paste(Image.open(p).resize((w, h)), (x, y))
        ImageDraw.Draw(im).text((x + 6, y + 4), p.stem.replace("s", "#").split("_")[0].lstrip("#0"), fill=(255, 220, 60))
    out = edit / "changed_sheet.jpg"
    im.save(out, quality=82)
    for p in shots:
        p.unlink()
    return changed, out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--voice", default="edge", help="edge(기본, 무료) | elevenlabs (사용자 승인 뒤에만)")
    ap.add_argument("--skip-precheck", action="store_true", help="렌더 전 G5 까지 검사를 건너뜀 (권장하지 않음)")
    a = ap.parse_args()
    proj = (ROOT / a.project).resolve()
    script, edit, assets = proj / "02_script", proj / "05_edit", proj / "04_assets"
    env = dict(os.environ, YTFLOW_TTS=a.voice, PYTHONIOENCODING="utf-8")
    env["PATH"] = sysconfig.get_path("scripts", "nt_user") + os.pathsep + env.get("PATH", "")   # edge-tts.exe
    t0 = time.time()
    if (script / "make_hybrid.py").exists() and run([sys.executable, str(script / "make_hybrid.py")], env=env):
        sys.exit("[render-check] make_hybrid.py 실패")
    # 렌더 전에 렌더 없이 볼 수 있는 MUST(대본·연출 결정 기록 등, G5 까지)를 먼저 — 렌더 뒤에 걸려 다시 렌더하는 일을 막는다 (2026-12-01 사용자: "재렌더가 너무 잦은 것 아닌가요")
    if not a.skip_precheck:
        pre = subprocess.run([sys.executable, "-m", "ytflow", "check", str(proj.relative_to(ROOT)), "--upto", "G5"], cwd=ROOT, env=env,
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        bad = [ln for ln in pre.stdout.splitlines() if "| MUST |" in ln and "❌" in ln]
        if bad:
            print("[render-check] 렌더 전 검사에서 MUST 실패 — 고친 뒤 렌더 (렌더하지 않음):", *[b[:200] for b in bad], sep="\n  ")
            sys.exit(1)
    log = edit / "render.log"
    rc = run([sys.executable, "-m", "ytflow", "hybrid", str(proj.relative_to(ROOT))], log=log, env=env)
    tail = [ln for ln in log.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()][-12:]
    if rc:
        print("[render-check] 렌더 실패 — 마지막 줄:", *tail[-4:], sep="\n  ")
        sys.exit(rc)
    pick = lambda key: next((ln.strip() for ln in reversed(tail) if key in ln), "")   # noqa: E731
    changed, sh = sheet(edit, assets, t0)
    lay = json.loads((assets / "layout_qa.json").read_text(encoding="utf-8")) if (assets / "layout_qa.json").exists() else {}
    contrast = {k: [x for x in v if "대비" in str(x)] for k, v in lay.items()}
    contrast = {k: v for k, v in contrast.items() if v}
    print(f"[render-check] {duration(edit / 'final.mp4') / 60:.1f}분 · 다시 그린 장면 {changed or '없음'}")
    print("  " + (pick("[overlap]") or "겹침 결과 없음"))
    print("  " + (pick("[sync-qa]") or "싱크 결과 없음"))
    if contrast:
        n = sum(len(v) for v in contrast.values())
        first = next(iter(contrast.items()))
        print(f"  대비: {n}곳 (장면 {', '.join(contrast)}) — 예: #{first[0]} {first[1][0][:80]} · 전체 04_assets/layout_qa.json")
    else:
        print("  대비: 문제 없음")
    print(f"  바뀐 장면 프레임: {sh}" if sh else "  바뀐 장면 없음 — 프레임 시트 생략")
    if a.preview:
        drive = Path(os.environ.get("YTFLOW_DRIVE", "")) / "영상" / "미리보기"
        drive.mkdir(parents=True, exist_ok=True)
        out = drive / f"{proj.name}-preview.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(edit / "final.mp4"), "-vf", "scale=-2:540", "-c:v", "libx264",
                        "-preset", "veryfast", "-b:v", "150k", "-maxrate", "200k", "-bufsize", "400k", "-c:a", "aac", "-b:a", "56k",
                        "-ac", "1", "-movflags", "+faststart", str(out)])
        print(f"  축소판: {out} ({out.stat().st_size / 1e6:.1f}MB)")


if __name__ == "__main__":
    main()
