"""업로드 전 종합 검수 — 통과해야 yt-publish 가 새 영상을 올린다.

2026-11-21 사용자: "업로드 하기 전 항상 글씨겹침 그래픽끼리 겹침 자막밀림 자막과 나레이션 싱크 화면과 자막이 일치하는지 등
종합적으로 검수하세요" (manual/09 §9-1)

    python -m ytflow preflight <프로젝트>            # 기계 검사 + 장면 프레임 모음(05_edit/preflight_frames.jpg)
    python -m ytflow preflight <프로젝트> --looked   # 프레임 모음을 눈으로 본 뒤: 사람 눈 확인까지 통과로 기록

무엇을 보나 (왜):
1. 글씨끼리·그래픽끼리·글씨와 카드·자막 자리 겹침, 화면 밖 잘림 — overlapqa 를 완성본 기준으로 새로 돌림 (예전 결과를 믿지 않음)
2. 자막 ↔ 내레이션 싱크 — syncqa 를 새로 돌려 전체 95% 와 **가장 많이 밀린 한 줄**을 함께 봄
   (평균이 좋아도 한 줄이 2~3초 밀리면 보는 사람에게는 밀린 영상이다 — 11/21 심층에서 실제로 그랬음)
3. 화면 ↔ 소리 (영상과 음성 길이·어긋남)
4. 렌더 전 배치 점검 layout_qa 가 비어 있나
5. 대본 검사 check 의 MUST 실패가 없나 (화면 숫자 = 대사 숫자 같은 규칙 포함)
6. 사람 눈: 장면마다 끝 프레임을 한 장에 모은 그림을 실제로 봤나 (--looked)
랩 실행기 편(시장)은 1~4·엔진 표시를 랩 증명(05_edit/lab_proof.json: 단계마다 통과 기록·검수·해시)으로 대신하고,
눈 확인은 랩이 만든 시트(episode/out/qa/contact_*.jpg)로 한다 (2026-12-22 사용자 승인).
결과: 05_edit/preflight.json — final.mp4 가 바뀌면 다시 해야 함 (파일 크기·시각을 같이 적음).
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

from ..project import Project

LINE_MAX = 1.0      # 자막 한 줄이 소리보다 이만큼 넘게 어긋나면 실패 — 보는 사람이 '밀렸다'고 느끼는 정도
P95_MAX = 0.5       # manual/09 §9 의 기존 기준 (95% 가 0.5초 안)
AV_MAX = 0.1        # 화면−소리


def _stamp(f: Path) -> dict:
    st = f.stat()
    return {"size": st.st_size, "mtime": int(st.st_mtime)}


ENGINE_STAMP = "engine_stamp.json"


def mark_engine(final: Path, engine: str) -> None:
    """엔진(hybrid·short·hookshort·presenter)이 final.mp4 를 막 만들었다는 표시 (DESIGN.md §1, 2026-12-05).

    사용자: "codex가 수정한 부분만 유독 그래픽이 괴리감" — 엔진 밖 스크립트(PIL·자체 HTML)로 완성본 위에 그림을 덧대어
    채널 디자인과 다른 화면이 나갔다. 엔진이 남긴 표시와 지금 final.mp4 가 다르면 preflight 가 업로드를 막는다.
    """
    if final.exists():
        (final.parent / ENGINE_STAMP).write_text(json.dumps({"engine": engine, "final": _stamp(final),
                                                             "at": time.strftime("%Y-%m-%dT%H:%M:%S")}, ensure_ascii=False), encoding="utf-8")


def engine_made(project: Project) -> dict:
    """final.mp4 가 엔진이 만든 그대로인가. 엔진 밖 편집이 꼭 필요했으면 02_script/design_exceptions.md 에 무엇을·왜."""
    edir = project.dir("edit")
    final, f = edir / "final.mp4", edir / ENGINE_STAMP
    exc = project.path / "02_script" / "design_exceptions.md"
    d = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    ok = bool(d) and final.exists() and d.get("final") == _stamp(final)
    note = ("엔진(python -m ytflow hybrid 등)으로 다시 렌더하세요 — 완성본 위에 PIL·자체 HTML·ffmpeg 로 그림을 덧대면 "
            "채널 디자인과 달라집니다(DESIGN.md). 없는 그래픽은 엔진의 공용 장면으로 추가합니다.")
    if not ok and exc.exists() and exc.read_text(encoding="utf-8").strip():
        return {"pass": True, "engine": d.get("engine"), "exception": "02_script/design_exceptions.md", "note": "엔진 밖 편집 — 예외 기록 있음, 사용자에게 알릴 것"}
    return {"pass": ok, "engine": d.get("engine"), "note": "" if ok else note}


def frames_sheet(project: Project) -> Path:
    """장면마다 끝 무렵 프레임 한 장씩 → 한 장의 모음 그림 (사람 눈 확인용)."""
    from PIL import Image, ImageDraw
    edir = project.dir("edit")
    hb = edir / "hybrid_timeline.json"
    if hb.exists():
        tl = json.loads(hb.read_text(encoding="utf-8"))
    else:   # 캔버스 렌더러 편(호기심 지우 삽화, render_full.py): <spec>_timeline.json — id·dur 를 같은 꼴로 (2026-11-26 포모 편)
        from . import overlapqa
        cs = overlapqa.canvas_spec(project.path)
        if not cs:
            raise SystemExit("[preflight] 장면 시각표가 없습니다 (05_edit/hybrid_timeline.json 또는 <spec>_timeline.json)")
        tl = [{"scene": x["id"], "dur": x["dur"]} for x in json.loads(cs[0].read_text(encoding="utf-8"))]
    tmp = edir / "hb_work" / "preflight"
    tmp.mkdir(parents=True, exist_ok=True)
    t, shots = 0.0, []
    for x in tl:
        ts = t + x["dur"] * 0.9
        out = tmp / f"{x['scene']:03d}.jpg"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{ts:.2f}", "-i", str(edir / "final.mp4"),
                        "-frames:v", "1", "-vf", "scale=640:-1", str(out)], check=False)
        if out.exists():
            shots.append((x["scene"], out))
        t += x["dur"]
    cols, w, h = 4, 640, 360
    rows = (len(shots) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * h), "black")
    for k, (sid, f) in enumerate(shots):
        im = Image.open(f).resize((w, h))
        ImageDraw.Draw(im).text((8, 8), f"#{sid}", fill=(255, 60, 60))
        sheet.paste(im, ((k % cols) * w, (k // cols) * h))
    out = edir / "preflight_frames.jpg"
    sheet.save(out, quality=85)
    return out


import re as _re

# 만든 날을 기준으로만 맞는 말 — 올리는 날·보는 날이 달라지면 틀린다. '올해·내년·지난 3월'처럼 해·달 단위는 그해 안에선 맞으므로 뺌.
#   달 없이 날짜만 쓴 말('22일까지의 자료')도 다음 달에 보면 헷갈림 → '11월 22일'처럼 (2026-11-23 끝 화면)
_BARE_DAY = _re.compile(r"(?<![\d.])(\d{1,2})일(?!\s?(간|동안|뒤|안|만|째|치|전|후|분|씩|마다|\s?이내))")
_REL = _re.compile(r"(어제|그제|그저께|내일|모레|이번\s?주|지난\s?주(?!년)|다음\s?주|이번\s?달|지난\s?달|다음\s?달|금주|지난\s?주말|이번\s?주말|"
                   r"며칠\s?전|\d+\s?일\s?전|지난\s?\d{1,2}\s?일|오는\s?\d{1,2}\s?일|방금)")


def relative_dates(project: Project) -> list[str]:
    """대본(내레이션·원문 번역·화면 글자)에서 만든 날 기준 상대 날짜가 든 문장."""
    f = project.path / "episode" / "scenes.json"   # 랩 실행기 편
    if not f.exists():
        f = project.dir("script") / "hybrid.json"
    if not f.exists():
        return []
    out: list[str] = []

    def walk(o, key=""):
        if isinstance(o, dict):
            for k, v in o.items():
                walk(v, k)
        elif isinstance(o, list):
            for v in o:
                walk(v, key)
        elif isinstance(o, str) and key not in ("id", "icon", "kind", "type", "src", "url", "file", "photo"):
            m = _REL.search(o)
            if not m and "월" not in o:   # 달이 하나도 없는 글에 날짜만 — '22일까지의 자료'
                m = next((b for b in _BARE_DAY.finditer(o) if 1 <= int(b.group(1)) <= 31), None)
            if m and o not in out:
                out.append(o if len(o) < 160 else o[max(0, m.start() - 60):m.end() + 60])

    walk(json.loads(f.read_text(encoding="utf-8")).get("scenes", []))
    return out


def lab_checks(project: Project) -> tuple[dict, list[str]]:
    """랩 실행기 편: (증명 검사, 직접 볼 시트). 시트는 랩 검수가 본 것과 같은 그림이어야 한다."""
    from . import labepisode
    proof = labepisode.load_proof(project)
    if proof is None:
        return {"pass": False, "problems": ["05_edit/lab_proof.json 없음 — lab-episode --start package --until handoff → --handoff"]}, []
    bad = labepisode.proof_problems(proof, project.dir("edit") / "final.mp4")
    seen = (proof.get("review") or {}).get("looked_at") or {}
    sheets, ep = [], labepisode.workdir(project)
    if not seen:
        bad.append("검수가 본 시트 기록(review.looked_at) 없음")
    for rel, sha in seen.items():
        f = ep / rel
        if not f.is_file() or labepisode._sha(f) != sha:
            bad.append(f"시트가 검수 때와 다름: {rel}")
        else:
            sheets.append(f"episode/{rel}")
    return {"pass": not bad, "problems": bad, "voice": labepisode.voice(proof)}, sheets


def _hybrid_checks(project: Project, C: dict) -> None:
    """hybrid 엔진 편: 겹침·싱크·배치를 완성본으로 새로 잰다."""
    # 1. 겹침 (완성본 장면 HTML 로 새로)
    from . import overlapqa
    ov = overlapqa.run(project.path.name)
    n_ov = sum(len(v["issues"]) for v in ov["scenes"].values())
    C["overlap"] = {"pass": n_ov == 0, "issues": n_ov, "file": "05_edit/overlap_qa.json"}

    # 2·3. 싱크 (새로 잼)
    from . import syncqa
    sq = syncqa.run(project)
    worst = max((abs(w.get("off", 0)) for w in sq.get("worst", [])), default=0.0)
    C["subtitle_sync"] = {"pass": bool(sq.get("p95_abs_offset") is not None and sq["p95_abs_offset"] <= P95_MAX and worst <= LINE_MAX),
                          "p95": sq.get("p95_abs_offset"), "worst_line": round(worst, 2),
                          "worst": [w for w in sq.get("worst", []) if abs(w.get("off", 0)) > LINE_MAX][:5]}
    av = sq.get("video_minus_audio_s")
    C["av_sync"] = {"pass": av is not None and abs(av) <= AV_MAX, "video_minus_audio_s": av}

    # 4. 배치 점검
    lq = project.dir("assets") / "layout_qa.json"
    lqd = json.loads(lq.read_text(encoding="utf-8")) if lq.exists() else {}
    C["layout"] = {"pass": not lqd, "issues": len(lqd) if isinstance(lqd, (dict, list)) else 1}


def run(project: Project, looked: bool = False) -> dict:
    edir = project.dir("edit")
    final = edir / "final.mp4"
    if not final.exists():
        raise SystemExit("[preflight] 05_edit/final.mp4 가 없습니다 — 먼저 렌더")
    res = {"project": project.path.name, "final": _stamp(final), "at": time.strftime("%Y-%m-%dT%H:%M:%S"), "checks": {}}
    C = res["checks"]

    from . import labepisode
    lab = labepisode.required(project) or labepisode.load_proof(project) is not None
    if lab:
        C["lab_proof"], sheets = lab_checks(project)
    else:
        _hybrid_checks(project, C)

    # 5. 대본 검사 (MUST)
    r = subprocess.run([sys.executable, "-m", "ytflow", "check", str(project.path)], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
    C["check_must"] = {"pass": r.returncode == 0, "tail": (r.stdout or r.stderr).strip().splitlines()[-3:]}

    # 7. 나중에 올려도 맞나 — 만든 날 기준 상대 날짜 (2026-11-23 사용자: "나중에 올려도 영상 내용에 문제를 끼치지 않는지도
    #    검수하세요 예시로 날짜나 발언 등등") — '이번 주 인터뷰'는 다음 주에 올리면 틀린 말이 됨 → '11월 18일 인터뷰'로
    # 매일 브리핑(…-daily)은 만든 날 아침에 올리는 영상이라 '오늘·이번 주'가 맞는 말 — 빼고, 나머지는 모두 봄
    stale = [] if project.path.name.endswith("-daily") else relative_dates(project)
    C["timing"] = {"pass": not stale, "lines": stale[:8],
                   "note": "만든 날 기준 상대 날짜(이번 주·지난주·어제·지난 N일…)를 실제 날짜로 바꾸고 다시 렌더 — 올리는 날과 보는 날이 달라도 맞게"}

    # 8. 제목·썸네일 (2026-11-25 사용자: "오늘올린 썸네일 이전과 계속 똑같은데" · "엔비디아는 지켰다가 맞나요? 제목도…애매")
    #    바로 앞 편과 같은 사진, '왜 X만 -11%' 처럼 팩트시트와 어긋나는 '혼자' 주장을 막음
    from . import thumbnail as _th
    pi = _th.packaging_issues(project)
    C["packaging"] = {"pass": not pi, "issues": pi[:5], "notes": _th.packaging_notes(project),
                      "note": "새 사진으로 썸네일을 다시 만들거나 제목·썸네일 글을 고친 뒤 thumbnail → preflight"}

    # 9. 엔진이 만든 그대로인가 (DESIGN.md §1 — 다른 AI 가 엔진 밖에서 그린 화면이 채널 디자인과 달랐음, 2026-12-05)
    if not lab:
        C["engine_render"] = engine_made(project)

    # 6. 사람 눈
    if not lab:
        sheets = [str(frames_sheet(project).relative_to(project.path)).replace("\\", "/")]
    C["looked"] = {"pass": bool(looked and sheets), "sheet": ", ".join(sheets),
                   "note": "프레임 모음을 직접 보고 겹침·잘림·화면 숫자=자막 숫자를 확인한 뒤 --looked 로 다시"}

    res["pass"] = all(v["pass"] for v in C.values())
    (edir / "preflight.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    bad = [k for k, v in C.items() if not v["pass"]]
    print(f"[preflight] {'통과' if res['pass'] else '실패: ' + ', '.join(bad)} → {edir / 'preflight.json'}")
    for k in bad:
        print(f"  ✗ {k}: {json.dumps({kk: vv for kk, vv in C[k].items() if kk != 'pass'}, ensure_ascii=False)[:300]}")
    return res


def gate(project: Project) -> str | None:
    """yt-publish 가 새로 올리기 전에 부름. 문제가 있으면 이유 문장, 없으면 None."""
    edir = project.dir("edit")
    f = edir / "preflight.json"
    if not f.exists():
        return "업로드 전 종합 검수를 안 했습니다 — python -m ytflow preflight <프로젝트> (manual/09 §9-1)"
    d = json.loads(f.read_text(encoding="utf-8"))
    if (edir / "final.mp4").exists() and d.get("final") != _stamp(edir / "final.mp4"):
        return "검수한 뒤 final.mp4 가 바뀌었습니다 — preflight 를 다시"
    if not d.get("pass"):
        bad = [k for k, v in d.get("checks", {}).items() if not v.get("pass")]
        return "종합 검수 실패: " + ", ".join(bad) + " (05_edit/preflight.json)"
    return None
