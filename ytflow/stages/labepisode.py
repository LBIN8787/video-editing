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


def required(project: Project) -> bool:
    """랩 증명이 있어야 올릴 수 있는 편: 2026-12-21 이후 시장 편. 그 전 편은 그대로."""
    try:
        import yaml
        ch = (yaml.safe_load((project.path / "edit.yaml").read_text(encoding="utf-8")) or {}).get("channel", "")
    except Exception:  # noqa: BLE001
        ch = ""
    name = project.path.name
    return ch == "ch-market-daily" and name[:8].isdigit() and name[:8] >= "20261221"


def proof_problems(proof: dict, final: Path | None = None) -> list[str]:
    """랩 증명에서 모자란 것 — 인계·preflight·업로드가 같은 기준을 쓴다. final 이 있으면 해시까지."""
    lab, review, stages = proof.get("lab") or {}, proof.get("review") or {}, proof.get("stages") or {}
    bad = []
    if proof.get("engine") != "langgraph":
        bad.append("engine 이 langgraph 아님")
    if review.get("verdict") != "pass" or not review.get("by"):
        bad.append("검수 verdict pass·검수자 기록 없음")
    if lab.get("dirty") is not False or not lab.get("check_ok"):
        bad.append(f"랩 판본 dirty={lab.get('dirty')} check_ok={lab.get('check_ok')}")
    missing = [s for s in STAGES[:-1] if (stages.get(s) or {}).get("ok") is not True]
    if missing:
        bad.append("단계 통과 기록 없음: " + ", ".join(missing))
    if voice(proof) not in ("edge", "el"):
        bad.append("목소리 종류 기록 없음")
    if final is not None and (not final.is_file() or _sha(final) != proof.get("final_sha256")):
        bad.append("final.mp4 해시가 증명과 다름")
    return bad


def load_proof(project: Project) -> dict | None:
    f = project.path / "05_edit" / "lab_proof.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else None


def voice(proof: dict | None) -> str | None:
    """이 편의 목소리: edge(무료 초안) | el(ElevenLabs 최종)."""
    return (((proof or {}).get("stages") or {}).get("voice") or {}).get("engine")


def user_passed(project: Project) -> bool:
    """사용자가 통과시킨 편인가 (python -m ytflow review <프로젝트> --pass)."""
    f = project.path / "state.json"
    d = json.loads(f.read_text(encoding="utf-8")) if f.is_file() else {}
    return (d.get("reviewed") or {}).get("result") == "pass"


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
    if engine == "el" and not route and not user_passed(project):
        raise SystemExit("[lab-episode] ElevenLabs 는 사용자가 통과시킨 편만 — 비공개 초안을 본 사용자가 통과시키면 "
                         f"python -m ytflow review {project.path.name} --pass 로 기록한 뒤 다시")
    if not route and STAGES.index(until) >= STAGES.index("voice"):
        from . import standing
        standing.require_d2(project.path, "목소리·렌더")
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
        raise SystemExit("[lab-episode] out/proof.json·final.mp4 가 없습니다 — 그래프를 handoff 까지 (--start verify --until handoff)")
    proof = json.loads(proof_p.read_text(encoding="utf-8"))
    lab = proof.get("lab") or {}
    bad = proof_problems(proof, final)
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


def words(project: Project, force: bool = False) -> dict:
    """원음 받아쓰기(faster-whisper, 파일마다 캐시) → episode/src/bite_words.json 과 transcript_<파일>.txt.

    transcript 는 긴 원본(청문회·콜)에서 녹취 문장의 초를 찾는 용도. bite.from·to 가 정해진 장면만
    bite_words.json 에 그 구간 단어를 넣고, 이미 있는 장면(사람이 오인식을 고쳤을 수 있음)은 --force 일 때만 다시 쓴다."""
    from . import align
    from .clips import to_sec
    w = workdir(project)
    doc = json.loads((w / "scenes.json").read_text(encoding="utf-8"))
    foot = doc.get("footage") or {}
    src = w / "src"
    src.mkdir(parents=True, exist_ok=True)
    out_p = src / "bite_words.json"
    have = json.loads(out_p.read_text(encoding="utf-8")) if out_p.exists() else {}
    cache: dict[Path, list[dict]] = {}
    for sc in doc.get("scenes", []):
        b = sc.get("bite") or {}
        if not b.get("file"):
            continue
        f = (w / b["file"]).resolve()
        if not f.is_file():
            print(f"[lab-episode] {sc.get('id')} 원음 파일 없음: {b['file']} — 먼저 clip-fetch")
            continue
        if f not in cache:
            lang = b.get("lang") or (foot.get(b.get("src")) or {}).get("lang") or "en"
            print(f"[lab-episode] 받아쓰기 {f.name} ({lang})")
            cache[f] = align.transcribe(f, lang)
            lines, cur = [], []
            for x in cache[f]:
                cur.append(x)
                if len(cur) >= 14 or x["word"].endswith((".", "?", "!")):
                    lines.append(f"[{cur[0]['start']:9.2f}~{cur[-1]['end']:9.2f}] " + " ".join(y["word"] for y in cur))
                    cur = []
            if cur:
                lines.append(f"[{cur[0]['start']:9.2f}~{cur[-1]['end']:9.2f}] " + " ".join(y["word"] for y in cur))
            (src / f"transcript_{f.stem}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
        if b.get("from") is None or b.get("to") is None or (sc["id"] in have and not force):
            continue
        lo, hi = to_sec(b["from"]), to_sec(b["to"])
        # 랩 bilingual 은 단어를 그대로 이어 붙인다(''.join) — faster-whisper 원래 모양처럼 앞에 공백을 둔다
        have[sc["id"]] = [[x["start"], x["end"], " " + x["word"]] for x in cache[f] if x["end"] > lo and x["start"] < hi]
    out_p.write_text(json.dumps(have, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[lab-episode] 받아쓰기 {len(cache)}개 파일 · bite_words {len(have)}장면 → {out_p}")
    return have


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
