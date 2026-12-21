"""시장 편 — 워크플로 랩 실행기(orchestration.market_episode)를 이 프로젝트의 작업 폴더로 돌리고, 결과를 05_edit 로 옮긴다.

2026-12-21 사용자: "예약 지시문도 새 실행기로 바꿔줘". 시장 편은 랩 그래프 하나로 만들고(manual/README.md 맨 위),
이 저장소는 포장·업로드만 한다. 예약 실행이 `python -m ytflow <명령>` 만 허락받으므로, 랩 그래프를 부르는 길을 여기 하나로 둔다.

작업 폴더: projects/<프로젝트>/episode/ (brief.json · scenes.json · ledger.json · media/ · src/ · out/) — 계약은 랩 docs/market-episode.md.
랩: 환경변수 YTFLOW_LAB(기본 E:/CodexWork/video-workflow-lab-episode — 이 명령만 쓰는 복제본, 돌기 전에 원격 main 으로 빨리 감기만.
    Codex 작업본 video-workflow-lab 이나 다른 세션 브랜치가 있는 복제본은 쓰지 않는다),
    파이썬 YTFLOW_LAB_PYTHON(기본 E:/CodexWork/orchestration/langgraph/.venv/Scripts/python.exe).
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
from pathlib import Path

from ..project import Project

LAB = Path(os.environ.get("YTFLOW_LAB", "E:/CodexWork/video-workflow-lab-episode"))
PY = Path(os.environ.get("YTFLOW_LAB_PYTHON", "E:/CodexWork/orchestration/langgraph/.venv/Scripts/python.exe"))
STAGES = ("brief", "script", "scenes", "voice", "render", "verify", "package", "handoff")


def workdir(project: Project) -> Path:
    return (project.path / "episode").resolve()


def _sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sync_lab() -> str:
    """랩 복제본을 원격 main 최신으로(빨리 감기만). 로컬 변경·다른 갈래면 멈춘다 — 증명(proof.lab.dirty)이 깨끗해야 올릴 수 있다."""
    git = lambda *a: subprocess.run(["git", "-C", str(LAB), *a], capture_output=True, text=True, encoding="utf-8")
    if git("status", "--porcelain").stdout.strip():
        raise SystemExit(f"[lab-episode] 랩 복제본에 커밋 안 된 변경이 있습니다: {LAB} — 랩 변경은 따로 커밋·push 한 뒤")
    if git("fetch", "-q", "origin", "main").returncode or git("merge", "-q", "--ff-only", "origin/main").returncode:
        raise SystemExit(f"[lab-episode] 랩 복제본을 원격 main 으로 빨리 감지 못했습니다: {LAB}")
    return git("log", "-1", "--format=%h %s").stdout.strip()


def run(project: Project, start: str | None = None, until: str = "verify", engine: str = "edge",
        redo: str | None = None, route: str | None = None) -> int:
    w = workdir(project)
    if not (w / "brief.json").is_file():
        raise SystemExit(f"[lab-episode] {w}/brief.json 이 없습니다 — 작업 폴더 계약: 랩 docs/market-episode.md")
    if not (LAB / "orchestration/market_episode/__main__.py").is_file():
        raise SystemExit(f"[lab-episode] 랩 실행기가 없습니다: {LAB} (YTFLOW_LAB 로 지정, 원격 main 최신 복제본)")
    print("[lab-episode] 랩", sync_lab())
    cmd = [str(PY), "-X", "utf8", "-m", "orchestration.market_episode", str(w)]
    if route:
        cmd += ["--route", route]
    else:
        cmd += ["--until", until, "--engine", engine]
        if start:
            cmd += ["--start", start]
        if redo:
            cmd += ["--redo", redo]
    print("[lab-episode]", " ".join(cmd), f"(cwd {LAB})")
    return subprocess.run(cmd, cwd=LAB, env={**os.environ, "PYTHONIOENCODING": "utf-8"}).returncode


def handoff(project: Project) -> dict:
    """그래프 인계(out/proof.json)가 끝난 결과를 05_edit 로 옮긴다. 증명과 다른 파일은 옮기지 않는다."""
    out = workdir(project) / "out"
    proof_p, final = out / "proof.json", out / "final.mp4"
    if not (proof_p.is_file() and final.is_file()):
        raise SystemExit("[lab-episode] out/proof.json·final.mp4 가 없습니다 — 그래프를 handoff 까지 (--start package --until handoff)")
    proof = json.loads(proof_p.read_text(encoding="utf-8"))
    lab = proof.get("lab") or {}
    bad = []
    if proof.get("engine") != "langgraph":
        bad.append("engine 이 langgraph 아님")
    if (proof.get("review") or {}).get("verdict") != "pass":
        bad.append("검수 verdict pass 아님")
    if lab.get("dirty") or not lab.get("check_ok"):
        bad.append(f"랩 판본 dirty={lab.get('dirty')} check_ok={lab.get('check_ok')}")
    if _sha(final) != proof.get("final_sha256"):
        bad.append("final.mp4 해시가 증명과 다름")
    if bad:
        raise SystemExit("[lab-episode] 인계 거절 — " + " · ".join(bad))
    edir = project.dir("edit")
    edir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(final, edir / "final.mp4")
    shutil.copyfile(proof_p, edir / "lab_proof.json")
    if (out / "captions.ass").is_file():
        shutil.copyfile(out / "captions.ass", edir / "subs.ass")
    assert _sha(edir / "final.mp4") == proof["final_sha256"]
    res = {"final": str(edir / "final.mp4"), "sha256": proof["final_sha256"], "lab": lab.get("commit"),
           "seconds": ((proof.get("stages") or {}).get("verify") or {}).get("seconds")}
    print("[lab-episode] 인계", json.dumps(res, ensure_ascii=False))
    return res


def chapters(project: Project) -> list[str]:
    """설명란 챕터 줄(분:초 제목) — out/timeline.json 시각으로, 첫 장면·질문 장면·장(chapter 값)이 바뀌는 첫 장면."""
    w = workdir(project)
    tl = json.loads((w / "out/timeline.json").read_text(encoding="utf-8"))
    sc = {s["id"]: s for s in json.loads((w / "scenes.json").read_text(encoding="utf-8"))["scenes"]}
    rows, prev = [], None
    for x in tl:
        s = sc.get(x["id"]) or {}
        ch, sec = s.get("chapter"), s.get("section") or x["id"]
        t = int(x["start"])
        if not rows:
            title = sec
        elif s.get("role") == "question":
            title = sec
        elif ch not in (None, 0, "0", "") and ch != prev:
            title = f"{ch}. {sec}"
        else:
            title = None
        if title:
            rows.append(f"{t // 60:02d}:{t % 60:02d} {title}" if not rows else f"{t // 60}:{t % 60:02d} {title}")
        prev = ch
    return rows
