"""ytflow 명령줄.

  python -m ytflow benchmark [--video]            # 기준 채널 분석 → data/style_profile.json
  python -m ytflow new "작업명"                     # 영상 프로젝트 생성
  python -m ytflow run <프로젝트> [--until 단계]      # 게이트 전까지 자동 진행
  python -m ytflow approve <프로젝트> topic --pick 2  # 사람 승인
  python -m ytflow stage <프로젝트> <단계>             # 단계 하나만 (재)실행
  python -m ytflow make --topic "주제" [--style paper]  # 자료조사~영상까지 한 번에
  python -m ytflow shorts [--repo owner/name]      # AI·깃허브 트렌드 쇼츠 (9:16)
  python -m ytflow rebuild <프로젝트>              # 클립 받기~가편집 재생성 (PC에서 원본 클립 넣을 때)
  python -m ytflow validate <프로젝트>             # 대본 점검 (에이전트가 직접 쓴 경우 필수)
  python -m ytflow schemas                        # schemas/*.schema.json 내보내기
  python -m ytflow styles                         # 편집 스타일 라이브러리 목록
  python -m ytflow status <프로젝트>
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
import yaml

from . import config
from .project import GATE_AFTER, STAGES, Project
from .stages import benchmark, clips, discover, media, report, scout, sources, style, writing

RUNNERS = {
    "discover": lambda p, a: discover.run(p, a.keywords),
    "scout": lambda p, a: scout.run(p),
    "select": lambda p, a: writing.select(p),
    "research": lambda p, a: writing.research(p),
    "article": lambda p, a: writing.article(p),
    "script": lambda p, a: writing.script(p),
    "sources": lambda p, a: sources.run(p),
    "clips": lambda p, a: clips.run(p),
    "voice": lambda p, a: media.voice(p),
    "subtitles": lambda p, a: media.subtitles(p),
    "assets": lambda p, a: media.assets(p),
    "assemble": lambda p, a: media.assemble(p),
    "package": lambda p, a: writing.package(p),
    "report": lambda p, a: report.run(p),
}


def export_schemas() -> None:
    import json as _json
    from .stages.style import StyleRules
    from .stages.writing import ArticleList, Package, Script, TopicShortlist
    out = config.ROOT / "schemas"
    out.mkdir(exist_ok=True)
    for name, model in {"scenes": Script, "shortlist": TopicShortlist, "articles": ArticleList,
                        "upload": Package, "style_rules": StyleRules}.items():
        (out / f"{name}.schema.json").write_text(_json.dumps(model.model_json_schema(), ensure_ascii=False, indent=2),
                                                 encoding="utf-8")
        print("schemas/" + f"{name}.schema.json")


def _isnum(v) -> bool:
    try:
        float(str(v).replace(",", ""))
        return True
    except ValueError:
        return False


def layout_qa(p: Project) -> bool:
    """모든 카드를 정지 화면으로 그려 배치 관리자가 못 푼 겹침을 모은다 (렌더링 없이 빠르게)."""
    from .stages import flat, paper
    st = config.load("pipeline").get("edit", {}).get("style", "sixsigma")
    flat.CURRENT["name"] = "dark" if st == "sixsigma" else "flat"
    ctx = flat._flat() if st in ("flat", "sixsigma") else __import__("contextlib").nullcontext()
    bad = 0
    with ctx:
        for s in p.read_json("script", "scenes.json")["scenes"]:
            c = s.get("card")
            if not c:
                continue
            S = paper.Scene(s["id"])
            paper.LAYOUT.get(c.get("type"), paper.l_text)(S, c)
            if S.issues:
                bad += 1
                print(f"✗ #{s['id']} {c.get('type')}: " + "; ".join(S.issues))
    flat.CURRENT["name"] = "flat"
    print("✓ 겹침 없음" if not bad else f"겹침 남은 카드 {bad}개 → 대본에서 글자를 줄이거나 장면을 나누세요")
    return not bad


def validate(p: Project) -> bool:
    """대본 스키마·장면 규칙 점검. 문제를 출력하고 통과 여부를 돌려준다."""
    from .stages.paper import LAYOUT as RENDER
    from .stages.writing import Script
    from .scriptcheck import check
    issues = []
    try:
        data = Script.model_validate(p.read_json("script", "scenes.json")).model_dump()
    except Exception as e:  # 스키마 자체가 틀림
        print("✗ scenes.json 스키마 오류:\n", str(e)[:2000])
        return False
    for i, s in enumerate(data["scenes"], 1):
        tag = f"#{s['id']}"
        if s["id"] != i:
            issues.append(f"{tag}: id 는 1부터 순서대로여야 합니다 (기대값 {i})")
        if s["kind"] not in ("narration", "quote"):
            issues.append(f"{tag}: kind={s['kind']} (narration|quote)")
        if s["kind"] == "quote" and not s["quote_en"]:
            issues.append(f"{tag}: quote 장면에 quote_en(원문)이 없습니다")
        if s["visual_type"] == "card" and not s["card"]:
            issues.append(f"{tag}: card 장면에 card 내용이 없습니다")
        if s["card"] and s["card"]["type"] in ("bars", "line"):
            bad = [it["value"] for it in s["card"]["items"] if not _isnum(it["value"])]
            if bad:
                issues.append(f"{tag}: {s['card']['type']} 카드의 value 는 숫자만 (단위는 label/sub 로): {bad[:3]} → 지금은 표로 대체됨")
        if s["card"] and s["card"]["type"] not in RENDER:
            issues.append(f"{tag}: card.type={s['card']['type']} ({' | '.join(RENDER)})")
        src = s.get("source") or {}
        if s["visual_type"] in ("source_video", "screenshot") or s["kind"] == "quote":
            if not (src.get("url") or src.get("query")):
                issues.append(f"{tag}: {s['visual_type']} 장면에 source.url 또는 source.query 가 필요합니다")
        if not s.get("label") and s["visual_type"] != "card":
            issues.append(f"{tag}: label(날짜 · 출처)이 비어 있습니다")
    family = config.style_family()
    errs, warns = check(data, family)
    issues += errs
    for x in issues:
        print("✗", x)
    for x in warns:
        print("⚠", x)
    print(("✓ 통과" if not issues else f"문제 {len(issues)}건") + f" (권고 {len(warns)}건) — 장면 {len(data['scenes'])}개 · 계열 {family}")
    return not issues


def cmd_make(a) -> None:
    """자료조사 → 대본 → 소스 → 영상 → 업로드 패키지 → 보고서를 한 번에 (승인 게이트는 자동 통과)."""

    ch = config.channel(a.channel) if a.channel else {}
    if ch.get("format") == "shorts":  # 쇼츠 채널은 쇼츠 파이프라인으로
        from .stages import shorts
        p = shorts.make(a.name, None, a.topic, ch)
        _log_episode(ch["id"], p)
        return
    imported = Path(a.from_text).read_text(encoding="utf-8") if a.from_text else ""
    if imported and not a.topic:  # 가져온 글의 첫 제목을 주제로
        a.topic = next((l.lstrip("# ").strip() for l in imported.splitlines() if l.strip()), "가져온 글")[:60]
    p = Project.create(a.name or ((ch.get("id", "") + "-") if ch else "") + (a.topic or "auto")[:30])
    if ch:
        a.style_ref = a.style_ref or ch.get("style_ref")
    if not a.style_ref and not a.style:  # 계열의 기본 스타일 (자체 제작 = 미주일기)
        a.style_ref = (config.load("pipeline").get("default_styles") or {}).get(a.family or "infographic")
    if a.style_ref:  # 분석한 레퍼런스의 설정을 그대로 가져온다
        ref = config.STYLES_DIR / a.style_ref / "edit.yaml"
        if not ref.exists():
            raise SystemExit(f"먼저 실행: python -m ytflow style {a.style_ref} <레퍼런스 영상들>")
        (p.path / "edit.yaml").write_text(ref.read_text(encoding="utf-8"), encoding="utf-8")
    if ch:  # 채널 설정을 프로젝트에 얹는다: 분야·키워드·분량·형식
        import yaml as _y
        cur = _y.safe_load((p.path / "edit.yaml").read_text(encoding="utf-8")) if (p.path / "edit.yaml").exists() else {}
        cur.update({"channel": ch["id"], "format": ch.get("format", "longform"), "channel_niche": ch.get("niche", "")})
        cur.setdefault("discover", {})["seed_keywords"] = ch.get("seed_keywords") or []
        if ch.get("tts"):  # 채널 목소리 (확정되면 channel.yaml 의 tts: {backend: elevenlabs, elevenlabs: {voice_id: ...}})
            cur["tts"] = ch["tts"]
        (p.path / "edit.yaml").write_text(_y.safe_dump(cur, allow_unicode=True, sort_keys=False), encoding="utf-8")
    if imported:
        (p.dir("source") / "input.md").write_text(imported, encoding="utf-8")
    if a.style:
        import yaml as _y
        cur = _y.safe_load((p.path / "edit.yaml").read_text(encoding="utf-8")) if (p.path / "edit.yaml").exists() else {}
        cur.setdefault("edit", {})["style"] = a.style
        (p.path / "edit.yaml").write_text(_y.safe_dump(cur, allow_unicode=True), encoding="utf-8")
    p = Project.open(str(p.path))
    print(f"=== make: {p.path.name} (style={config.load('pipeline')['edit']['style']}, ref={a.style_ref or '-'})")
    if a.topic:  # 주제를 직접 준 경우: 소스 탐색·주제 선정 생략
        p.write_json("source", "shortlist.json", [{"title_working": a.topic, "angle": a.angle or "", "why_now": "",
                                                   "source_video_ids": [], "hook_idea": "", "score": 100, "risks": ""}])
        for st in ("discover", "select"):
            p.mark_done(st)
        RUNNERS["scout"](p, a)  # 주제를 줘도 소스부터 찾는다
    else:  # 소스 먼저: 트렌드 → 화제별 소스 찾기 → 소스가 강한 주제 선정(형식 판단)
        RUNNERS["discover"](p, a)
        RUNNERS["scout"](p, a)
        RUNNERS["select"](p, a)
    if a.plan:  # 기획만: 주제·형식·소스를 사람이 먼저 본다
        print(f"\n📋 기획 완료: {p.dir('source')}/shortlist.md (주제별 형식·소스)\n"
              f"   고른 뒤: python -m ytflow approve {p.path.name} topic --pick N && python -m ytflow run {p.path.name}")
        return
    stt = p.state()
    stt["pick"] = 1
    p.save_state(stt)
    for g in sorted(set(GATE_AFTER.values())):
        p.approve(g)
    for stage in STAGES[STAGES.index("research"):]:
        print(f"--- {stage}")
        RUNNERS[stage](p, a)
    if ch:
        _log_episode(ch["id"], p)
    print(f"\n✅ 완료: {p.path}/REPORT.md , {p.path}/05_edit/final.mp4")


def _log_episode(cid: str, p: Project) -> None:
    """channels/<id>/episodes.md 에 한 줄 추가 (같은 프로젝트면 갱신)."""
    from .stages.media import duration
    f = config.CHANNELS_DIR / cid / "episodes.md"
    final = p.dir("edit") / "final.mp4"
    vid = final if final.exists() else p.dir("edit") / "draft.mp4"
    try:
        title = p.read_json("package", "upload.json")["titles"][0].replace("|", "/")
    except Exception:
        title = p.state().get("name", p.path.name)
    secs = duration(vid) if vid.exists() else 0
    row = (f"| {p.path.name[:8]} | `projects/{p.path.name}` | {title} | {int(secs // 60)}:{int(secs % 60):02d} | "
           f"{'완성' if final.exists() else '가편집'} — REPORT.md 의 남은 일 확인 |")
    lines = [l for l in f.read_text(encoding="utf-8").splitlines() if f"projects/{p.path.name}`" not in l]
    f.write_text("\n".join(lines + [row]) + "\n", encoding="utf-8")
    print(f"[channel] {f} 에 기록")


def cmd_run(p: Project, a) -> None:
    done = set(p.state()["done"])
    for stage in STAGES:
        if stage not in done or a.force:
            RUNNERS[stage](p, a)
        gate = GATE_AFTER.get(stage)
        if gate and not p.gate_open(gate):
            print(f"\n⏸  '{gate}' 승인 대기. 결과를 확인한 뒤:  python -m ytflow approve {p.path.name} {gate}")
            return
        if a.until and stage == a.until:
            return
    print("\n✅ 전체 완료:", p.path)


# 최신 main 이 아니면 멈추는 명령 (제작·포장·업로드). 읽기·기록 명령은 제외
FRESH_CMDS = {"make", "run", "stage", "rebuild", "hybrid", "check", "preflight", "thumbnail", "upload", "yt-publish", "yt-pack", "cut",
              "voice-import", "clip-order", "clip-fetch", "lab-episode", "sync-qa", "review-packet", "short", "hookshort", "presenter"}


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="ytflow", description="벤치마킹 기반 유튜브 제작 자동화")
    sub = ap.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("benchmark", help="기준 채널 분석 → 스타일 프로필")
    b.add_argument("--video", action="store_true", help="저화질 영상을 받아 컷 속도까지 측정")
    b.add_argument("--no-llm", action="store_true", help="수치 통계만 (API 호출 없음)")

    n = sub.add_parser("new", help="영상 프로젝트 생성")
    n.add_argument("name")

    r = sub.add_parser("run", help="게이트 전까지 순서대로 실행")
    r.add_argument("project")
    r.add_argument("--until", choices=STAGES)
    r.add_argument("--force", action="store_true", help="완료된 단계도 다시 실행")
    r.add_argument("--keywords", nargs="*")

    s = sub.add_parser("stage", help="단계 하나만 실행")
    s.add_argument("project")
    s.add_argument("stage", choices=STAGES)
    s.add_argument("--keywords", nargs="*")

    g = sub.add_parser("approve", help="사람 승인 게이트 통과")
    g.add_argument("project")
    g.add_argument("gate", choices=sorted(set(GATE_AFTER.values())))
    g.add_argument("--pick", type=int, help="topic 게이트: shortlist 번호")

    sh = sub.add_parser("shorts", help="AI 활용·깃허브 화제 기술 쇼츠(9:16)를 한 번에")
    sh.add_argument("--repo", help="owner/name (없으면 GitHub·뉴스 트렌드에서 자동 선택)")
    sh.add_argument("--topic", help="주제 (저장소 없이 뉴스·팁 소재)")
    sh.add_argument("--name")

    sy = sub.add_parser("style", help="레퍼런스 영상 파일로 편집 스타일을 분석 → styles/<id>/")
    sy.add_argument("name", help="스타일 id (영문 소문자 권장, 예: mijudiary)")
    sy.add_argument("videos", nargs="+")
    sy.add_argument("--title", help="표시 이름 (예: 미주일기)")

    sub.add_parser("styles", help="스타일 라이브러리 목록")
    sub.add_parser("channels", help="운영 채널 목록 (channels/)")
    sp = sub.add_parser("skin-preview", help="같은 연출을 그래픽 스킨마다 렌더해 비교표 만들기 → 05_edit/skin_preview.png")
    sp.add_argument("project")
    sp.add_argument("--scenes", default="12,16,21,24")
    sp.add_argument("--skins", default="paper-sketch,clean-flat,dark-doc")
    th = sub.add_parser("thumbnail", help="제목·썸네일(A/B/C) 만들기 → 05_edit/thumbnail_*.png, package.md")
    th.add_argument("project")
    ck = sub.add_parser("check", help="제작 체크리스트 자동 검사 (manual/README.md) → 05_edit/checklist.md, MUST 실패 시 종료 코드 1")
    ck.add_argument("project"); ck.add_argument("--upto", default="G8", help="이 게이트까지만 (예: G4 = 대본까지)")
    gd = sub.add_parser("guards", help="피드백 성적표: 과거 피드백(원본 발언으로 장 열기·말할 때 화면 바뀜·체크리스트 그림…)이 이 편에서 지켜졌나 → 05_edit/guards.md, MUST 실패 시 종료 코드 1")
    gd.add_argument("project")
    rv = sub.add_parser("review", help="사용자 검토 기록: --pass 면 매뉴얼 그대로, --reject \"이유\" 면 기준 변경 대기로")
    rv.add_argument("project"); rv.add_argument("--pass", dest="passed", action="store_true")
    rv.add_argument("--reject", default=""); rv.add_argument("--note", default="")
    uo = sub.add_parser("user-ok", help="승인 기록(D1~D4) — 승인한 쪽(사용자 또는 시장 영상의 Opus 5.6 검수)의 판정 원문을 --quote 로 그대로 (standing.py)")
    uo.add_argument("project"); uo.add_argument("gate", choices=["D1", "D2", "D3", "D4"]); uo.add_argument("--quote", required=True)
    so = sub.add_parser("short", help="세로 쇼츠 (Claude 판, HyperFrames): 02_script/short.json → 05_edit/final.mp4")
    so.add_argument("project")
    lk = sub.add_parser("looks", help="화풍 목록 — 모션그래픽·삽화·실사 색보정 (styles/looks.yaml, 영상마다 고름)")
    lk.add_argument("--kind", choices=["motion", "illust", "footage"], default=None)
    lk.add_argument("--gallery", default="", help="눈으로 고르는 예시 페이지(HTML)를 이 경로에 만듦 — '화풍목록 보여줘' (skills/looks-gallery)")
    lk.add_argument("--draw", default="", choices=["", "auto", "codex", "gemini", "manual"], help="예시 없는 삽화 화풍을 같은 장면으로 그리기 (auto: Codex 구독 → Gemini 키 → 주문서만)")
    lk.add_argument("--order", action="store_true", help="클라우드: 예시 그림을 PC 할 일로 (inbox/pc-tasks)")
    lk.add_argument("--register", action="store_true", help="예시 폴더에 직접 넣은 그림을 목록(styles/looks_examples.json)에 올림")
    lk.add_argument("--examples", default="", help="삽화 예시 그림 폴더 (<화풍 id>.png) — 기본 YTFLOW_DRIVE/looks 또는 ~/.cache/ytflow/looks")
    lc = sub.add_parser("look", help="이 영상의 화풍 고르기/보기 → edit.yaml look (styles/looks.yaml)")
    lc.add_argument("project"); lc.add_argument("--motion", default=""); lc.add_argument("--illust", default=""); lc.add_argument("--footage", default="")
    lc.add_argument("--set", action="append", default=[], help="구성요소 카테고리=스타일 (styles/components.yaml): text=count-up graphic=stagger transition=match-move bgm=rest-now …")
    sub.add_parser("recipes", help="편집 스타일 등록부 목록 (styles/recipes/*.yaml — 파일 하나 추가로 늘림)")
    spk = sub.add_parser("style-pick", help="topic_brief 에 맞는 편집 스타일 추천 (영상 전체·훅·결론) → 01_research/style_pick.md")
    spk.add_argument("project")
    mb = sub.add_parser("manual-bump", help="기각 사유를 반영해 매뉴얼을 고친 뒤 버전 올리기 (manual/VERSION, CHANGELOG)")
    mb.add_argument("summary")
    ml = sub.add_parser("manual-lock", help="매뉴얼 잠금 — 고칠 때만 잠그고 순서대로, 잠겨 있으면 요청 (status|acquire|request|release|check, docs/35)")
    ml.add_argument("action", choices=["status", "acquire", "request", "release", "check"])
    ml.add_argument("text", nargs="?", default="", help="request 의 내용")
    ml.add_argument("--anyway", action="store_true", help="release: main 에 안 합친 변경이 있어도 풀기")
    ml.add_argument("--no-sync", action="store_true", help="acquire: main 합치기 건너뛰기")
    ml.add_argument("--purpose", default=""); ml.add_argument("--force", action="store_true"); ml.add_argument("--reason", default="")
    ml.add_argument("--hours", type=float, default=None); ml.add_argument("--path", default="")
    mp = sub.add_parser("manual-propose", help="급하지 않은 것·잠금이 없을 때 매뉴얼에 넣을 것을 제안함에 남기기 → proposals/manual/ (docs/35)")
    mp.add_argument("text"); mp.add_argument("--kind", default="fix", choices=["feedback", "review", "fix", "rule", "tool", "request"])
    mp.add_argument("--project", default=""); mp.add_argument("--source", default="")
    au = sub.add_parser("manual-audit", help="매뉴얼 정기 검토: 충돌·과적합·폐지된 기준 잔재·깨진 참조·층 미정 피드백 → manual/audit.md (docs/34)")
    au.add_argument("--quiet", action="store_true"); au.add_argument("--note", default="")
    au.add_argument("--fixed", action="append", default=[], help="이번 검토에서 고친 것 한 줄 (여러 번)")
    au.add_argument("--checked", action="store_true", help="모순 점검을 마침 → contradictions.yaml 의 기준 커밋을 지금으로 (변경분 점검 끝)")
    au.add_argument("--full", action="store_true", help="--checked 와 함께: 전체 모순 점검도 마침 (다음은 7일 뒤)")
    vl = sub.add_parser("vislab", help="시각 연구소: 필요한 3D·모션그래픽을 레퍼런스 조사 → 프레임 분해 → 제작 → 1차 검수 → 사용자 통과 → 목록 (manual/README.md §9-6) — list|new|frames|review|pass|reject")
    vl.add_argument("args", nargs=argparse.REMAINDER)
    c3 = sub.add_parser("cutaway3d", help="3D 구조 세트(cutaway3d 장면): list = 세트·샷 목록, sheet = 샷마다 한 장 미리보기 (styles/3d-docu-motion/sets.yaml)")
    c3.add_argument("args", nargs=argparse.REMAINDER)
    ep = sub.add_parser("edit-plan", help="메인 → 주제 레포 → 이 영상: 박자마다 상황을 찾아 장면 종류·연출 기법 채우기 → 02_script/EDIT_CONTEXT.md·edit_plan.json (docs/33)")
    ep.add_argument("project")
    dcp = sub.add_parser("decide", help="연출 결정 기록: 영상 방향·장면마다 고른 것·버린 대안·근거·의도 검사 → 02_script/DIRECTION_LOG.md (docs/66)")
    dcp.add_argument("project")
    dcp.add_argument("--draft", action="store_true", help="decide 가 없는 장면에 edit-plan 추천으로 뼈대(TODO) 채우기")
    sub.add_parser("topics", help="주제 레포(topics/<brand>) 목록 — 메인에서 물려받고 바꾸고 더한 상황")
    mg = sub.add_parser("manual-graph", help="매뉴얼 지식 그래프 → manual/graph.json (검토→버전→절·게이트·규칙·검사 코드), --html 로 보기 전용 페이지")
    mg.add_argument("--html", default=None); mg.add_argument("--artifact", default=None, help="공유 페이지(Artifact)로 올릴 HTML")
    fb = sub.add_parser("feedback", help="사용자가 한 말을 원문 그대로 기록 (영상 검토 밖의 방향·뜻 바로잡기 포함) → manual/feedback.yaml + 그래프 갱신")
    fb.add_argument("quote"); fb.add_argument("--kind", default="direction", choices=["direction", "clarify", "tool", "review"])
    fb.add_argument("--project", default=""); fb.add_argument("--about", default="", help="바로잡는 의도 ID (intent:xxxx)")
    fb.add_argument("--note", default=""); fb.add_argument("--pending", action="store_true", help="매뉴얼 '반영 대기'에도 넣기 (check G0)")
    fb.add_argument("--scope", default="", choices=["", "principle", "standard", "style", "trial"],
                    help="이 말의 층: principle 영구 원칙 · standard 작업 기준 · style 스타일 기본값 · trial 실험 기록(금지로 만들지 않음)")
    fb.add_argument("--repo", default="", choices=["", "main", "market", "curiosity", "issues", "ai"],
                    help="어느 레포의 말인가: main 메인(모든 채널 공통) · market · curiosity · issues · ai (생략하면 --project 이름으로 추정, 없으면 main)")
    mu = sub.add_parser("manual-ui", help="매뉴얼 그래프 보기·고치기 도구 (로컬 서버): 검토 기록·반영 대기·버전 올리기·md 편집")
    mu.add_argument("--port", type=int, default=8770); mu.add_argument("--host", default="127.0.0.1")
    pf = sub.add_parser("preflight", help="업로드 전 종합 검수: 글씨·그래픽 겹침, 자막 밀림, 자막↔내레이션·화면↔소리 싱크, 대본 검사, 프레임 모음 (manual/README.md §3-1)")
    pf.add_argument("project")
    pf.add_argument("--looked", action="store_true", help="프레임 모음(05_edit/preflight_frames.jpg)을 직접 본 뒤")
    it = sub.add_parser("intl", help="해외 시청자: 영어 제목·설명·자막 만들기(05_edit/youtube_en.json·subs_en.srt), --apply 면 올린 영상에 붙이기 ")
    it.add_argument("project")
    it.add_argument("--apply", action="store_true", help="이미 올린 영상(youtube_publish.json)에 영어 제목·설명·자막을 붙임")
    sq = sub.add_parser("sync-qa", help="완성 영상의 자막·목소리·화면 싱크를 받아쓰기로 재기 → 05_edit/sync_qa.json")
    sq.add_argument("project")
    vi = sub.add_parser("voice-import", help="긴 내레이션 음성(ElevenLabs 웹·커넥터 mp3)을 대본 박자별로 잘라 03_voice 에 넣기")
    vi.add_argument("project")
    vi.add_argument("parts", nargs="+")
    dm = sub.add_parser("demand", help="분야별 수요 분석 (검색 → 채널 → 아웃라이어) → .cache/demand/<날짜>/summary.md")
    dm.add_argument("--channel", default="ch-knowledge")
    dm.add_argument("--top", type=int, default=25)
    svc = sub.add_parser("save-check", help="SAVE(오선) 소식 확인 표 → 01_research/save_check.md (사람이 앱/웹에서 보고 채움)")
    svc.add_argument("project")
    svc.add_argument("--date", default="", help="기준 날짜 YYYY-MM-DD (기본: 오늘)")
    ins = sub.add_parser("insights", help="인사이트 수집: 기술·시장 인사이트가 나오는 자리를 훑고 '앞으로에 대한 판단'을 주제별 장부로 → inbox/insights/<날짜>.md (docs/70)")
    ins.add_argument("--no-llm", action="store_true", help="자리 훑기만 (거르기·판단 뽑기 없이)")
    ins.add_argument("--extract", type=int, default=None, help="자막까지 열어 판단을 뽑을 후보 수 (기본: config 의 extract_top)")
    ins.add_argument("--mark", nargs=2, metavar=("영상id", "상태"), help="made|skip|watch")
    ins.add_argument("--our", default="", help="--mark made 와 함께: 우리 유튜브 영상 id (공개→업로드 걸린 날 기록)")
    rd = sub.add_parser("radar", help="원본 레이더: 이름 있는 사람의 원본 영상(원본형 2~9일)·큰 날(사건형 ±3%) 추적 → inbox/radar/<날짜>.md (docs/63)")
    rd.add_argument("--date", default="")
    rd.add_argument("--people", default="", help="쉼표로 몇 사람만 (예: 드러켄밀러,젠슨 황)")
    rd.add_argument("--no-kr", action="store_true", help="국내 해설(경쟁) 확인 생략")
    rd.add_argument("--mark", nargs=2, metavar=("VIDEO_ID", "STATUS"), help="추적표 상태: made|skip|watch")
    cu = sub.add_parser("cut", help="원본 발언 컷편집: bite 장면의 문장을 긴 원본(어닝콜·기자회견)에서 찾아 구간 목록 → 02_script/cuts.json")
    cu.add_argument("project")
    cu.add_argument("--force", action="store_true", help="이미 찾은(사람이 고친) 구간도 다시 찾기")
    for _n, _h in (("clip-order", "원본 발언 구간 주문서(클라우드): bite 원본의 주소·구간 → 02_script/clip_orders.json + inbox/pc-tasks (docs/50)"),
                   ("clip-fetch", "PC 에서 주문서 구간만 받기(본인 브라우저 로그인) → 04_assets/footage + Drive + clip_manifest.json (docs/50)"),
                   ("clip-pull", "Drive 가 붙은 환경에서 clip_manifest 대로 원본 구간 가져오기 (docs/50)")):
        _c = sub.add_parser(_n, help=_h)
        _c.add_argument("project")
        if _n == "clip-fetch":
            _c.add_argument("--force", action="store_true", help="이미 받은 구간도 다시 받기")
    ab = sub.add_parser("art-brief", help="손그림 삽화 주문서: illust 장면마다 그릴 내용·파일 이름·카메라가 볼 곳 → 02_script/art_brief.md")
    ab.add_argument("project")
    ag = sub.add_parser("art-gen", help="그림 생성 (02_script/art_plan.json 시트 → 조각): --backend openai|gemini|codex|manual (docs/28)")
    ag.add_argument("args", nargs=argparse.REMAINDER)
    ac = sub.add_parser("art-cut", help="그림 시트 → 조각 (흰·투명 배경 지우고 세로 빈 열에서 자름): 시트.png 출력폴더 이름1,이름2")
    ac.add_argument("args", nargs="*")
    hs = sub.add_parser("hookshort", help="훅 쇼츠 (얼굴 없이): AI 목소리 + 실제 화면 꽉 채움 · 훅 제목 · 큰 자막 · 튀어나오는 카드 (02_script/hookshort.json)")
    hs.add_argument("project")
    pz = sub.add_parser("presenter", help="말하는 사람 쇼츠: 본인 촬영 영상 → 점프 컷·펀치 인·훅 제목·큰 자막·끼워 넣는 카드 (02_script/presenter.json)")
    pz.add_argument("project")
    yu = sub.add_parser("yt-publish", help="유튜브 올리기·관리: 업로드(예약 공개)·썸네일·자막·재생목록 (공식 API, docs/24-youtube-publish.md)")
    yu.add_argument("project")
    yu.add_argument("--via", choices=["github", "here"], default=None, help="github: Actions 가 올림(기본, 키는 저장소 비밀값) / here: 이 컴퓨터에서 (YT_* 환경변수, 랩 편을 새로 올릴 때 기본 — 증명한 원본 그대로)")
    yu.add_argument("--at", default=None, help="공개 시각 (예: 2026-11-14T10:00, 한국 시간). 없으면 채널 publish_time, 지났으면 바로 공개. 'none' = 예약 없이(--privacy private 와 함께 비공개 업로드). --update-meta 와 함께 주면 올린 영상을 그 시각 예약 공개로 바꿈")
    yu.add_argument("--privacy", choices=["public", "unlisted", "private"], default=None)
    yu.add_argument("--thumb", default="auto", help="썸네일 A/B/C 또는 auto(기본: thumbnail 단계가 docs/49·55 근거 점수로 고른 것 05_edit/thumbnail_pick.json)")
    yu.add_argument("--dry-run", action="store_true", help="올리지 않고 무엇을 할지만 보기")
    yu.add_argument("--resume", action="store_true", help="이미 올린 영상에 빠진 단계(썸네일·자막·재생목록)만 다시")
    yu.add_argument("--delete", metavar="영상ID", help="올린 영상을 영구 삭제 (사용자가 지우라고 한 것만 — 되돌릴 수 없음)")
    yu.add_argument("--update-meta", action="store_true", help="이미 올린 영상의 제목·설명란·태그를 youtube.md(제목 1번)로 다시 맞추기")
    yu.add_argument("--skip-preflight", default="", metavar="이유", help="종합 검수 없이 올리기 (사용자가 허락한 경우만, 이유를 기록)")
    op = sub.add_parser("ops", help="채널 운영·분석: 올린 영상 수치·시청 지속·노출·댓글 수집 → channels/<채널>/ops/<날짜>.md (docs/63)")
    op.add_argument("channels", nargs="*", help="config/channel_ops.yaml 의 이름 (없으면 전부: market curiosity)")
    op.add_argument("--no-report", action="store_true", help="수집만")
    op.add_argument("--report-only", action="store_true", help="수집 없이 지난 수치로 보고서만")
    vq = sub.add_parser("viewer-q", help="시청자 질문 장부: 우리·같은 주제 큰 채널 댓글 모으기 → inbox/viewer-questions/<날짜>.md (manual/README.md §4-4)")
    vq.add_argument("channel", nargs="?", default="market", help="config/channel_ops.yaml 의 이름 (기본 market)")
    vq.add_argument("--search", action="append", default=[], metavar="검색어", help="같은 주제 큰 채널 영상(최근 14일 조회순 5편)의 댓글도 (여러 번 가능)")
    vq.add_argument("--videos", nargs="*", default=[], help="댓글을 볼 영상 ID")
    cq = sub.add_parser("crowd-q", help="시장 궁금증 레이더: 검색 자동완성·X·커뮤니티(내 Chrome)·유튜브 댓글 → inbox/crowd-questions/<날짜>.md (docs/81)")
    cq.add_argument("--plan", action="store_true", help="브라우저로 읽을 곳과 읽는 스크립트만 JSON 으로 출력")
    cq.add_argument("--no-suggest", action="store_true", help="검색 자동완성 건너뛰기")
    cq.add_argument("--yt", action="append", default=[], metavar="검색어", help="같은 주제 큰 유튜브 영상 댓글도 (viewer-q, 여러 번 가능)")
    oa = sub.add_parser("ops-act", help="채널 운영 행동 (허용된 것만, manual/README.md §9-10): tidy 사본 정리 · playlists · retitle · rethumb · revert · resave(챕터 재처리)")
    oa.add_argument("channel", help="config/channel_ops.yaml 의 이름 (market | curiosity)")
    oa.add_argument("what", choices=["tidy", "playlists", "retitle", "rethumb", "revert", "resave"])
    oa.add_argument("--video", default=None)
    oa.add_argument("--to", default=None, help="retitle: youtube.md 제목 후보 번호(2·3) 또는 새 제목 / rethumb: B·C")
    oa.add_argument("--dry-run", action="store_true")
    oa.add_argument("--force", action="store_true")
    le = sub.add_parser("lab-episode", help="시장 편: 랩 실행기(orchestration.market_episode)를 projects/<p>/episode 로 돌림, --handoff 로 05_edit 에 옮김")
    le.add_argument("project")
    le.add_argument("--start", choices=["brief", "script", "scenes", "voice", "render", "verify", "package", "handoff"])
    le.add_argument("--until", default="verify", choices=["brief", "script", "scenes", "voice", "render", "verify", "package", "handoff"])
    le.add_argument("--engine", default="edge", choices=["edge", "el"])
    le.add_argument("--redo", help="다시 렌더할 장면 id, 쉼표")
    le.add_argument("--route", choices=["brief", "script", "scenes", "voice", "render", "verify", "package", "handoff"],
                    help="실행하지 않고 그 단계의 블록·스킬 안내서만")
    le.add_argument("--handoff", action="store_true", help="out/proof.json 을 확인하고 final.mp4·lab_proof.json·subs.ass 를 05_edit 로")
    le.add_argument("--chapters", action="store_true", help="설명란 챕터 줄(out/timeline.json) 출력")
    le.add_argument("--words", action="store_true", help="원음 받아쓰기 → episode/src/bite_words.json·transcript_<파일>.txt (긴 원본에서 녹취 문장의 초 찾기)")
    le.add_argument("--force", action="store_true", help="--words: 이미 있는 장면 단어도 다시 씀")
    yp = sub.add_parser("yt-pack", help="유튜브 업로드 묶음: 설명란(챕터 타임코드·출처·면책)·제목 후보·태그 → 05_edit/youtube.md")
    yp.add_argument("project")
    ec = sub.add_parser("earnings-call", help="어닝콜 녹취록 정리: 준비 발언 핵심 문장·애널리스트 질문표·질문 주제 → 01_research/earnings/<TICKER>_call.md")
    ec.add_argument("project")
    ec.add_argument("source", help="공식 녹취록 PDF·텍스트 경로 또는 주소 (IR 우선)")
    ec.add_argument("--ticker", default="")
    ec.add_argument("--period", default="", help="예: 3Q26")
    cp_ = sub.add_parser("company-photo", help="브리핑 썸네일용 기업 사진 (list | pick <프로젝트> <회사> | find \"검색어\" | add <회사> \"File:…\")")
    cp_.add_argument("args", nargs=argparse.REMAINDER)
    nl = sub.add_parser("newsletters", help="뉴스레터 → 채널별 소재 목록 (ingest 메일JSON… | rss | show [--brand b --days n] | sources), docs/36")
    nl.add_argument("args", nargs=argparse.REMAINDER)
    ar = sub.add_parser("archive", help="공공 기록 사진·영상 찾기: search(미국 의회도서관)·commons(위키미디어)·si(스미스소니언 CC0)")
    ar.add_argument("args", nargs="*")
    rp = sub.add_parser("review-packet", help="검수 묶음: 지난 검수 뒤 바뀐 장면만 → 02_script/review_packet.md (검수자에게 전체 대신 이것만)")
    rp.add_argument("project")
    rp.add_argument("--mark", action="store_true", help="검수가 끝나면 지금 대본을 다음 비교 기준으로 찍기")
    hb = sub.add_parser("hybrid", help="하이브리드 스타일 영상 만들기 (02_script/hybrid.json → final.mp4)")
    hb.add_argument("project")
    hb.add_argument("--workers", type=int, default=3)
    hb.add_argument("--fast", action="store_true", help="빠른 수정: 바뀐 장면만 다시 그리고 점검(움직임·겹침·썸네일·싱크)은 건너뜀. 확정 전엔 빼고 한 번")
    hb.add_argument("--skip-check", default="", metavar="이유", help="렌더 전 check(G5 MUST) 실패를 무시 — 사용자가 허락한 경우만, 이유는 05_edit/check_skipped.md 에")
    vs = sub.add_parser("voice-sample", help="ElevenLabs 목소리 들어 보기 (채널 목소리 고를 때)")
    vs.add_argument("--voice-id", required=True)
    vs.add_argument("--text", default="메타는 석 달 동안 번 돈보다 3억 달러를 더 썼습니다. 그런데 주가는 왜 올랐을까요? 숫자로 따라가 보겠습니다.")
    up = sub.add_parser("upload", help="완성 영상을 Google Drive 의 채널(편집 스타일)별 폴더에 올리기 (Git 에는 기획·메타데이터, 영상은 Drive — 2026-11-20 사용자)")
    up.add_argument("project", nargs="?")
    up.add_argument("--all", action="store_true", help="영상이 있는 모든 프로젝트")
    up.add_argument("--archive", action="store_true", help="영상과 함께 보관 자료(장면 소스·원본 클립·자막·시세)도 올리기")
    up.add_argument("--to", choices=["github", "drive"], default="drive", help="drive(기본: PC 는 YTFLOW_DRIVE 폴더, 클라우드는 Drive 커넥터) | github(선택: 공개해도 되는 것만 GitHub Release)")
    sub.add_parser("schemas", help="에이전트가 직접 쓰는 파일들의 JSON Schema 를 schemas/ 에 내보내기")
    qa = sub.add_parser("qa", help="카드 화면을 렌더링해 글자·그래프 겹침과 안전 영역 침범을 점검")
    qa.add_argument("project")
    va = sub.add_parser("validate", help="프로젝트의 대본(scenes.json)과 파일을 점검")
    va.add_argument("project")

    mk = sub.add_parser("make", help="자료조사부터 영상·업로드 패키지까지 한 번에")
    mk.add_argument("--topic", help="주제 (없으면 소스 탐색으로 자동 선정)")
    mk.add_argument("--channel", help="채널 id (channels/<id>/channel.yaml: 스타일·형식·키워드·분량·소스 찾기)")
    mk.add_argument("--plan", action="store_true", help="트렌드 → 소스 찾기 → 주제 선정(형식 판단)까지만 하고 멈춤")
    mk.add_argument("--from-text", help="가져온 조사 글(.md/.txt): 대화형 LLM 답·메모를 사실 확인 → 원고 → 영상으로")
    mk.add_argument("--angle", help="관점·방향 메모 (선택)")
    mk.add_argument("--name", help="프로젝트 이름 (선택)")
    mk.add_argument("--style", choices=["sixsigma", "paper", "flat"], help="렌더러 (보통은 --style-ref 로 스타일째 고름)")
    mk.add_argument("--style-ref", help="스타일 id (styles/<id>). 없으면 --family 의 기본 스타일")
    mk.add_argument("--family", choices=["infographic", "source"], default="infographic",
                    help="스타일 계열: infographic(자체 제작 → 미주일기, 기본) | source(원본 영상 → 식스시그마)")
    mk.add_argument("--keywords", nargs="*")

    rb = sub.add_parser("rebuild", help="소스 클립 받기 → 음성 → 화면 → 자막 → 가편집을 한 번에 (원본 클립을 넣은 뒤)")
    rb.add_argument("project")

    st = sub.add_parser("status")
    st.add_argument("project")

    a = ap.parse_args(argv)
    if a.cmd in FRESH_CMDS:   # 12-11: 낡은 폴더에서 시작하면(PC 매뉴얼 v34) 어느 단계든 멈춤 — 렌더·검사 말고도
        from .stages import gate as _gate
        _gate.ensure_fresh(a.cmd)
    if a.cmd == "benchmark":
        benchmark.run(with_video=a.video, skip_llm=a.no_llm)
    elif a.cmd == "new":
        p = Project.create(a.name)
        print("생성:", p.path)
    elif a.cmd == "run":
        cmd_run(Project.open(a.project), a)
    elif a.cmd == "stage":
        p = Project.open(a.project)
        RUNNERS[a.stage](p, a)
    elif a.cmd == "approve":
        p = Project.open(a.project)
        if a.gate == "topic" and a.pick:
            stt = p.state()
            stt["pick"] = a.pick
            p.save_state(stt)
        p.approve(a.gate)
        print(f"승인: {a.gate}. 이어서:  python -m ytflow run {p.path.name}")
    elif a.cmd == "shorts":
        from .stages import shorts
        shorts.make(a.name, a.repo, a.topic)
    elif a.cmd == "style":
        style.run(a.name, a.videos, a.title)
    elif a.cmd == "schemas":
        export_schemas()
    elif a.cmd == "qa":
        raise SystemExit(0 if layout_qa(Project.open(a.project)) else 1)
    elif a.cmd == "validate":
        raise SystemExit(0 if validate(Project.open(a.project)) else 1)
    elif a.cmd == "styles":
        for d in sorted(config.STYLES_DIR.iterdir()):
            if d.is_dir() and not d.name.startswith("_") and (d / "STYLE.md").exists():
                head = (d / "STYLE.md").read_text(encoding="utf-8").split("---")[1] if (d / "STYLE.md").read_text(encoding="utf-8").startswith("---") else ""
                meta = dict(l.split(":", 1) for l in head.strip().splitlines() if ":" in l)
                fam = config.style_family(((yaml.safe_load((d / "edit.yaml").read_text(encoding="utf-8")) or {}).get("edit") or {})
                                          if (d / "edit.yaml").exists() else {})
                print(f"{d.name:14} {fam:12} {meta.get('title', '').strip():12} renderer={meta.get('renderer', '').split('#')[0].strip():9} status={meta.get('status', '').split('#')[0].strip()}")
    elif a.cmd == "upload":
        from .stages import upload
        names = [d.name for d in sorted(config.PROJECTS_DIR.iterdir()) if (d / "05_edit").is_dir()] if a.all else ([a.project] if a.project else [])
        for n in names:
            if a.to == "github":
                upload.github_release(Project.open(n), a.archive)
                continue
            upload.run(Project.open(n))
            if a.archive:
                upload.archive(Project.open(n))
        if a.archive and a.all:
            upload.archive_repo()
    elif a.cmd == "voice-sample":
        from .stages.media import _elevenlabs
        ec = dict(config.load("pipeline").get("tts", {}).get("elevenlabs") or {}, voice_id=a.voice_id)
        out = config.CACHE_DIR / "voice_samples" / f"{a.voice_id}.mp3"
        out.parent.mkdir(parents=True, exist_ok=True)
        print(f"[voice-sample] {_elevenlabs(a.text, out, ec)}")
    elif a.cmd == "skin-preview":
        from .stages import skin
        skin.preview(Project.open(a.project), [int(x) for x in a.scenes.split(",")], a.skins.split(","))
    elif a.cmd == "thumbnail":
        from .stages import thumbnail
        thumbnail.run(Project.open(a.project))
    elif a.cmd == "check":
        from .stages import checklist, gate
        gate.ensure_fresh("검사")
        p = Project.open(a.project)
        R = checklist.run(p.path, a.upto)
        out = checklist.write(p.path, R)
        print(out.read_text(encoding="utf-8"))
        if R.must_fail():
            raise SystemExit(1)
    elif a.cmd == "guards":
        from .stages import guards
        p = Project.open(a.project)
        sc = guards.scorecard(p.path)
        print(guards.write(p.path, sc).read_text(encoding="utf-8"))
        if sc["must_fail"]:
            raise SystemExit(1)
    elif a.cmd == "review":
        from .stages import checklist
        if not a.passed and not a.reject:
            raise SystemExit("--pass 또는 --reject \"이유\" 중 하나를 주세요")
        from .stages import governance as gv
        if not gv.can_write("자동: 영상 검토 기록"):   # 비어 있으면 잡고, 다른 사람이 쓰는 중일 때만 제안함 (docs/35)
            gv.propose(("통과" if a.passed else "기각") + f": {a.reject or a.note}", "review", a.project,
                       f"python -m ytflow review {a.project} " + ("--pass" if a.passed else f'--reject "{a.reject}"'))
        else:
            checklist.review(Project.open(a.project).path, a.passed, a.reject or a.note)
            from .stages import manualgraph
            manualgraph.write()
    elif a.cmd == "user-ok":
        from .stages import standing
        print("[user-ok] 기록 →", standing.record_approval(Project.open(a.project).path, a.gate, a.quote))
    elif a.cmd == "short":
        from .stages import shorts_hf
        shorts_hf.make(Project.open(a.project))
    elif a.cmd == "looks":
        from .stages import looks
        if a.order:
            looks.order()
        if a.register:
            print("[looks] 등록:", looks.register())
        if a.draw:
            print("[looks] 그림:", looks.draw_examples(a.draw) or f"주문서만 → {looks.examples_dir() / 'ORDERS.md'}")
        if a.gallery:
            from pathlib import Path as _P
            out = looks.gallery(_P(a.gallery), _P(a.examples) if a.examples else None)
            print(f"[looks] 화풍 목록 페이지 → {out}" + (f" (공유 페이지 {looks.GALLERY_URL} 에 다시 올림)" if looks.GALLERY_URL else ""))
        elif not (a.draw or a.order or a.register):
            print(looks.listing(a.kind))
    elif a.cmd == "look":
        from .stages import looks
        cur = looks.choose(Project.open(a.project).path, a.motion, a.illust, a.footage)
        if a.set:
            cur = looks.choose_any(Project.open(a.project).path, a.set)
        print("화풍:", ", ".join(f"{k}={v}" for k, v in cur.items()) or "고르지 않음 (python -m ytflow looks 로 목록)")
    elif a.cmd == "recipes":
        from .stages import stylepick
        print(stylepick.listing())
    elif a.cmd == "style-pick":
        from .stages import stylepick
        print(stylepick.run(Project.open(a.project).path).read_text(encoding="utf-8"))
    elif a.cmd == "manual-bump":
        from .stages import checklist, manualgraph, governance as gv
        gv.guard_or_exit("manual-bump")
        checklist.bump(a.summary)
        manualgraph.write()
    elif a.cmd == "manual-lock":
        from .stages import governance as gv
        if a.action == "status":
            print(gv.status())
        elif a.action == "acquire":
            gv.acquire(a.purpose or "매뉴얼 작업", a.force, a.reason, a.hours, sync=not a.no_sync)
        elif a.action == "request":
            if not a.text:
                raise SystemExit("요청 내용을 주세요: manual-lock request \"…\"")
            gv.request(a.text)
        elif a.action == "release":
            gv.release(a.anyway)
        else:
            ok = (not a.path or not gv.is_protected(a.path)) or gv.can_write()
            print(gv.holder_ok()[1]); raise SystemExit(0 if ok else 2)
    elif a.cmd == "manual-propose":
        from .stages import governance as gv
        gv.propose(a.text, a.kind, a.project, a.source)
    elif a.cmd == "manual-audit":
        from .stages import audit
        if a.checked:
            audit.mark_checked(a.full)
        audit.write(a.quiet, a.note, a.fixed)
    elif a.cmd == "vislab":
        from .stages import vislab
        raise SystemExit(vislab.main(a.args or ["list"]))
    elif a.cmd == "cutaway3d":
        from .stages import cutaway3d
        raise SystemExit(cutaway3d.main(a.args or ["list"]))
    elif a.cmd == "edit-plan":
        from .stages import layers
        layers.write_plan(Project.open(a.project).path)
    elif a.cmd == "decide":
        import json
        from .stages import decisions
        pth = Project.open(a.project).path
        if a.draft:
            print(f"[decide] 뼈대 {decisions.draft(pth)}곳 채움 — why·intent·why_not 의 TODO 를 직접 쓰세요")
        out = decisions.write(pth)
        r = json.loads((pth / "02_script" / "direction_log.json").read_text(encoding="utf-8"))
        print(f"[decide] {'통과' if r['pass'] else '실패'} → {out}")
        for i in r["items"][:30]:
            print(f"  [{i['level']}] 장면 {i['scene']}: {i['msg']}")
        if not r["pass"]:
            raise SystemExit(1)
    elif a.cmd == "topics":
        from .stages import layers
        print(layers.listing())
    elif a.cmd == "manual-graph":
        from .stages import manualgraph
        manualgraph.write(a.html, a.artifact)
    elif a.cmd == "feedback":
        from .stages import manualgraph
        from .stages import governance as gv
        if not gv.can_write("자동: 피드백 기록"):   # 비어 있으면 잡고, 다른 사람이 쓰는 중일 때만 제안함 (docs/35)
            gv.propose(a.quote, "feedback", a.project, f"feedback --kind {a.kind} --scope {a.scope} --about {a.about} --note {a.note}")
            return
        it = manualgraph.add_feedback(a.quote, a.kind, a.project, a.about, a.note, a.pending, a.scope, a.repo)
        print(f"[feedback] {it['date']} · {manualgraph.FB_KIND.get(a.kind)} 기록 → manual/feedback.yaml" + (" + 반영 대기" if a.pending else ""))
    elif a.cmd == "manual-ui":
        from .stages import manualgraph
        manualgraph.serve(a.port, a.host)
    elif a.cmd == "preflight":
        from .stages import gate
        gate.ensure_fresh("업로드 전 검수")
        from .stages import preflight
        r = preflight.run(Project.open(a.project), looked=a.looked)
        sys.exit(0 if r["pass"] else 1)
    elif a.cmd == "sync-qa":
        from .stages import syncqa
        syncqa.run(Project.open(a.project))
    elif a.cmd == "voice-import":
        from .stages import voice_import
        voice_import.run(Project.open(a.project), a.parts)
    elif a.cmd == "demand":
        from .stages import demand
        demand.run(a.channel, a.top)
    elif a.cmd == "cut":
        from .project import Project as _P
        from .stages import cutedit
        cutedit.find(_P.open(a.project), force=a.force)
    elif a.cmd in ("clip-order", "clip-fetch", "clip-pull"):
        from .project import Project as _P
        from .stages import cliplane
        pr = _P.open(a.project)
        {"clip-order": lambda: cliplane.order(pr), "clip-fetch": lambda: cliplane.fetch(pr, force=a.force),
         "clip-pull": lambda: cliplane.pull(pr)}[a.cmd]()
    elif a.cmd == "art-brief":
        from .project import Project as _P
        from .stages import illust
        illust.brief(_P.open(a.project))
    elif a.cmd == "art-gen":
        from .stages import imagegen
        imagegen.main_gen(a.args)
    elif a.cmd == "art-cut":
        from .stages import imagegen
        imagegen.main_cut(a.args)
    elif a.cmd == "hookshort":
        from .project import Project as _P
        from .stages import hookshort
        hookshort.make(_P.open(a.project))
    elif a.cmd == "presenter":
        from .project import Project as _P
        from .stages import presenter
        presenter.make(_P.open(a.project))
    elif a.cmd == "yt-publish":
        from .stages import ytpublish
        if os.environ.get("YTFLOW_HOLD_PUBLISH") and not (a.update_meta or a.dry_run or a.delete):
            # 2026-11-24 사용자: "시장채널 일단은 업로드 자동업로드하지말고 냅둬주세요" — 정기 작업이 이 값을 켜고 돌림
            raise SystemExit("[yt-publish] 보류 — 자동 업로드를 멈춰 둠(YTFLOW_HOLD_PUBLISH). 영상은 만들어 두고 올리지 않습니다")
        if not (a.resume or a.update_meta or a.dry_run or a.delete):   # 새로 올릴 때만: 업로드 전 종합 검수 (2026-11-21 사용자, manual/README.md §3-1)
            from .stages import preflight
            why = preflight.gate(Project.open(a.project))
            if why and not a.skip_preflight:
                raise SystemExit(f"[yt-publish] 올리지 않음 — {why}")
            if why:
                print(f"[yt-publish] 종합 검수 건너뜀 (사유: {a.skip_preflight}) — {why}")
        if a.via is None:
            from .stages import labepisode
            new = not (a.resume or a.update_meta or a.delete)
            a.via = "here" if new and labepisode.required(Project.open(a.project)) else "github"
        if a.dry_run or a.via == "here":
            ytpublish.run(a.project, at=a.at, privacy=a.privacy, dry_run=a.dry_run, thumb=a.thumb, resume=a.resume, update_meta=a.update_meta, delete=a.delete)
        else:
            ytpublish.request_github(a.project, at=a.at, privacy=a.privacy, thumb=a.thumb, resume=a.resume, update_meta=a.update_meta, delete=a.delete)
    elif a.cmd == "intl":
        from .stages import intl
        intl.apply_project(a.project) if a.apply else intl.make(a.project)
    elif a.cmd == "ops":
        from .stages import channelops
        channelops.run(a.channels or None, do_fetch=not a.report_only, do_report=not a.no_report)
    elif a.cmd == "viewer-q":
        from .stages import viewerq
        viewerq.run(a.channel, a.search, a.videos)
    elif a.cmd == "crowd-q":
        from .stages import crowdq
        if a.plan:
            import json as _j
            print(_j.dumps(crowdq.plan(), ensure_ascii=False, indent=1))
        else:
            crowdq.run(not a.no_suggest, a.yt)
    elif a.cmd == "ops-act":
        from .stages import channelops
        channelops.act(a.channel, a.what, a.video, a.to, a.dry_run, a.force)
    elif a.cmd == "lab-episode":
        from .stages import labepisode
        p = Project.open(a.project)
        if a.handoff:
            labepisode.handoff(p)
        elif a.chapters:
            print("\n".join(labepisode.chapters(p)))
        elif a.words:
            labepisode.words(p, a.force)
        else:
            sys.exit(labepisode.run(p, a.start, a.until, a.engine, a.redo, a.route))
    elif a.cmd == "yt-pack":
        from .stages import ytpack
        ytpack.run(a.project)
    elif a.cmd == "earnings-call":
        from .stages import earnings
        earnings.run(a.project, a.source, a.ticker, a.period)
    elif a.cmd == "save-check":
        from datetime import datetime as _dt, timedelta as _td, timezone as _tz
        from .stages import savecheck
        rdir = Project.open(a.project).path / "01_research"
        rdir.mkdir(parents=True, exist_ok=True)
        print(savecheck.ensure(rdir, a.date or _dt.now(_tz(_td(hours=9))).date().isoformat()))
    elif a.cmd == "insights":
        from .stages import insights
        if a.mark:
            insights.mark(a.mark[0], a.mark[1], a.our)
        else:
            insights.run(a.extract, not a.no_llm)
    elif a.cmd == "radar":
        from .stages import radar
        if a.mark:
            radar.mark(*a.mark)
        else:
            radar.run(a.date, [x.strip() for x in a.people.split(",") if x.strip()] or None, not a.no_kr)
    elif a.cmd == "company-photo":
        from .stages import companyphoto
        companyphoto.main(a.args)
    elif a.cmd == "newsletters":
        from .stages import newsletters
        newsletters.main(a.args)
    elif a.cmd == "archive":
        from .stages import archive
        archive.main(a.args)
    elif a.cmd == "review-packet":
        from .stages import reviewpacket
        reviewpacket.build(Project.open(a.project), a.mark)
    elif a.cmd == "hybrid":
        from .stages import hybrid, gate
        gate.ensure_fresh("렌더")
        gate.check_before_render(Project.open(a.project).path, a.skip_check)
        hybrid.make(Project.open(a.project), a.workers, a.fast)
    elif a.cmd == "channels":
        for d in sorted(config.CHANNELS_DIR.iterdir()):
            if (d / "channel.yaml").exists():
                c = config.channel(d.name)
                n = sum(1 for l in (d / "episodes.md").read_text(encoding="utf-8").splitlines() if l.startswith("| 2")) \
                    if (d / "episodes.md").exists() else 0
                print(f"{c['id']:16} {c.get('format', ''):9} style={c.get('style_ref', ''):14} 에피소드 {n:3}  {c.get('title', '')}")
    elif a.cmd == "make":
        cmd_make(a)
    elif a.cmd == "rebuild":
        p = Project.open(a.project)
        for stage in ("clips", "voice", "assets", "subtitles", "assemble", "report"):
            RUNNERS[stage](p, a)
    elif a.cmd == "status":
        p = Project.open(a.project)
        stt = p.state()
        has_profile = bool(config.style_profile())
        print(f"{p.path.name}  (스타일 프로필: {'있음' if has_profile else '없음'})")
        for stage in STAGES:
            mark = "✔" if stage in stt["done"] else "·"
            gate = GATE_AFTER.get(stage)
            gs = f"  [게이트 {gate}: {'승인' if p.gate_open(gate) else '대기'}]" if gate else ""
            print(f"  {mark} {stage}{gs}")


if __name__ == "__main__":
    main()
