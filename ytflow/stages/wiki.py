"""채널 위키 — 영상이 쌓일수록 주제·사람 페이지가 자라는 'LLM 위키' (2026-11-30 사용자).

> "광학이 중요하다고 누가 말했다 > 왜 중요한지 사실인지 숫자로 따질수도 있지만 공학적 기술적으로도 따질 수 있음 등등
>  다각화로 뻗어나갈 수 있었으면 … 이전에 체크해야 할 점 주의해야 할 점 등 … 하나의 거대한 llm wiki같은 느낌으로"

사용:
    python -m ytflow wiki build          # wiki/topics/*.md · wiki/people/*.md · wiki/index.md 의 '자동 수집' 칸을 다시 채움
    python -m ytflow wiki gaps           # 주제마다 아직 비어 있는 축 = 다음에 뻗을 곳 (훑기·이어 뻗기 후보)
    python -m ytflow wiki show optics    # 한 페이지를 그대로 출력

페이지 한 장은 두 부분입니다.
    · 자동 수집 칸 (<!-- auto:start --> … <!-- auto:end -->): 이 코드가 우리 영상 색인(video-index)·이어 뻗기 장부·신호 점검·
      심층 후보·시청자 질문에서 그 주제의 줄을 모아 매번 새로 씀. 손으로 고치지 않음.
    · 위키 본문 (그 밖의 모든 절): 에이전트가 영상을 만들고·검수할 때마다 키움 — 축별 분석, 체크할 점·주의할 점, 열린 질문.
      build 는 본문을 건드리지 않음. 처음 만들 때만 빈 틀을 둠.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

from .. import config
from . import videoindex

ROOT = config.ROOT
WIKI = ROOT / "wiki"
AUTO_START, AUTO_END = "<!-- auto:start -->", "<!-- auto:end -->"

# 뻗어 나갈 축 — branches.md 의 축과 같음 (+ 숫자). 한 주제를 이 여섯 쪽에서 따진다.
AXES = [
    ("numbers", "🔢 숫자·재무", "실적·값·수급 숫자로 사실인지"),
    ("engineering", "⚙️ 공학·물리", "기술적으로 왜 그런가"),
    ("market", "🏛️ 시장 구조·원리", "누가 무엇을 사고팔며 어떻게 움직이나"),
    ("rules", "📜 제도·규칙", "법·허가·표준"),
    ("history", "🕰️ 역사", "같은 일이 전에 어떻게 풀렸나"),
    ("supply", "🔗 공급망", "누가 무엇을 만들고 어디가 막히나"),
]
NOT_PERSON = re.compile(r"보고서|이사회|위원회|대변인|연준|연방|신고서|설명서|상무부|산업안보국|외교부|직원|평가|미디어|은행|증권|매체|보도|파이낸스|포브스|애널리시스|블룸버그|로이터|CNBC|^엔비디아$|외$|\(.*\)$|위원들")


def _topics() -> list[dict]:
    p = WIKI / "topics.yaml"
    return (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("topics", []) if p.exists() else []


def _hit(text: str, aliases: list[str]) -> bool:
    t = (text or "").lower()
    return any(a.lower() in t for a in aliases)


def _deep_topic_rows() -> list[str]:
    p = ROOT / "inbox" / "research" / "deep-topics.md"
    try:
        return [l for l in p.read_text(encoding="utf-8").splitlines() if re.match(r"^\| \d+ \|", l)]
    except OSError:
        return []


def _ledger_lines() -> list[str]:
    p = ROOT / "inbox" / "viewer-questions" / "ledger.md"
    try:
        return [l for l in p.read_text(encoding="utf-8").splitlines() if l.startswith("- [")]
    except OSError:
        return []


def _branch_blocks() -> list[tuple[str, str]]:
    p = ROOT / "inbox" / "research" / "branches.md"
    try:
        text = p.read_text(encoding="utf-8")
    except OSError:
        return []
    out = []
    for block in re.split(r"\n(?=### )", text):
        if block.startswith("### "):
            out.append((block.splitlines()[0][4:].strip(), block))
    return out


def _signals() -> list[dict]:
    p = ROOT / "config" / "signal_watch.yaml"
    try:
        return (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("signals") or []
    except (OSError, yaml.YAMLError):
        return []


def _vlink(v: dict) -> str:
    when = f"{v['date'][4:6]}/{v['date'][6:]}"
    return f"[{when} {v['title']}]({v['url']})" if v.get("url") else f"{when} {v['title']} (`{v['project']}`, 올리지 않음)"


def _cell(row: str, i: int) -> str:
    parts = [c.strip() for c in row.strip().strip("|").split("|")]
    return parts[i] if len(parts) > i else ""


def topic_auto(t: dict, vids: list[dict], ctx: dict, cap: int = 12) -> str:
    al = t.get("aliases") or [t["title"]]
    L = [AUTO_START, "## 자동 수집 (고치지 마세요 — `python -m ytflow wiki build` 가 다시 씀)", ""]
    mine = []
    for v in vids:
        head = " ".join([v["title"], v["question"], v["core"], v["new_angle"]])
        n = sum(_hit(x["text"], al) for k in ("facts", "voices", "claims") for x in v[k])
        if _hit(head, al) or n >= 2:
            mine.append((v, n))
    mine.sort(key=lambda x: x[0]["project"], reverse=True)
    L.append(f"### 이 주제를 다룬 우리 영상 ({len(mine)})")
    L += [f"- {_vlink(v)} — {v['kind']}" + (f" · 원본: {', '.join(v['people'][:4])}" if v["people"] else "") for v, _ in mine[:cap]] or ["- 아직 없음"]
    for key, head, mark in (("voices", "이름 있는 사람의 말 (💭 — 그 사람의 시각, 사실 아님)", "💭"),
                            ("facts", "확인한 사실 (✅ — 그 편의 기준일 값, 다시 쓸 때 지금 값 확인)", "✅"),
                            ("claims", "우리가 내린 해석 (💬 — 맞았는지 다음 편에서 확인)", "💬")):
        rows = [(v, x["text"]) for v in vids for x in v[key] if _hit(x["text"], al)]
        rows.sort(key=lambda r: r[0]["project"], reverse=True)
        L += ["", f"### {head} ({len(rows)})"]
        L += [f"- {v['date'][4:6]}/{v['date'][6:]} `{v['project']}` {mark} {txt}" for v, txt in rows[:cap]] or ["- 아직 없음"]
        if len(rows) > cap:
            L.append(f"- … {len(rows) - cap}줄 더 — `python -m ytflow video-index find {al[0]}`")
    sig = [s for s in ctx["signals"] if _hit(f"{s.get('what', '')} {s.get('baseline', '')} {s.get('q', '')}", al)]
    L += ["", f"### 지켜볼 신호 (config/signal_watch.yaml, {len(sig)})"]
    L += [f"- {s.get('what', '')} — 지금: {s.get('baseline', '')} → {s.get('means', '')}" for s in sig] or ["- 없음"]
    br = [title for title, block in ctx["branches"] if _hit(title + block[:400], al)]
    L += ["", f"### 이어 뻗기 장부 (inbox/research/branches.md, {len(br)})"]
    L += [f"- {b}" for b in br] or ["- 없음"]
    dt = [r for r in ctx["deep_topics"] if _hit(r, al)]
    L += ["", f"### 심층 주제 후보 (inbox/research/deep-topics.md, {len(dt)})"]
    L += [f"- {_cell(r, 0)}번 {re.sub(r'[*]', '', _cell(r, 1))[:150]} — 상태: {_cell(r, 6)[:80]}" for r in dt] or ["- 없음"]
    vq = [l for l in ctx["ledger"] if _hit(l, al)]
    L += ["", f"### 시청자 질문 (inbox/viewer-questions/ledger.md, {len(vq)})"]
    L += [f"{l[:260]}" for l in vq] or ["- 없음"]
    L += ["", AUTO_END]
    return "\n".join(L)


def topic_skeleton(t: dict) -> str:
    rel = " · ".join(f"[{r}]({r}.md)" for r in t.get("related") or [])
    axes = "\n".join(f"| {name} | {q} | 빈칸 | — | — |" for _, name, q in AXES)
    return f"""# {t['title']}

> 이 페이지는 채널 위키입니다(wiki/README.md). 위쪽은 에이전트가 영상을 만들 때마다 키우는 본문, 아래 '자동 수집'은 코드가 다시 씁니다.
> 관련: {rel or '—'}

## 한 줄 요약
빈칸 — 이 주제를 처음 듣는 사람에게 한 문장으로.

## 누가 무엇이 중요하다고 했나 (주장 → 근거를 판 축)
| 누가 (언제·어디서) | 무엇을 말했나 | 우리 영상 | 근거를 어느 축에서 팠나 |
|---|---|---|---|

## 따져 볼 축 — 다각화로 뻗어 나갈 곳
| 축 | 질문 | 상태 (빈칸·조사함·영상 만듦) | 지금까지 알게 된 것 | 1차 출처 |
|---|---|---|---|---|
{axes}

## 체크할 점·주의할 점
- 빈칸 — 숫자의 정의(무엇의 몇 %인가), 흔한 오해, 출처가 흐린 주장(카더라·근거 미제시), 지난 편에서 틀렸거나 고친 것.

## 열린 질문 → 다음 편 후보
- 빈칸

"""


def person_auto(name: str, vids: list[dict], ctx: dict) -> str:
    L = [AUTO_START, "## 자동 수집 (고치지 마세요)", ""]
    bites = [v for v in vids if name in v["people"]]
    L.append(f"### 원본 발언으로 쓴 우리 영상 ({len(bites)})")
    L += [f"- {_vlink(v)}" for v in sorted(bites, key=lambda v: v["project"], reverse=True)] or ["- 없음"]
    said = [(v, x["text"]) for v in vids for x in v["voices"] if name in x["text"]]
    L += ["", f"### 팩트시트에 남은 이 사람의 말 (💭, {len(said)})"]
    L += [f"- {v['date'][4:6]}/{v['date'][6:]} `{v['project']}` {t}" for v, t in sorted(said, key=lambda r: r[0]["project"], reverse=True)[:15]] or ["- 없음"]
    dt = [r for r in ctx["deep_topics"] if name in r]
    L += ["", f"### 심층 주제 후보에 나온 곳 ({len(dt)})"]
    L += [f"- {_cell(r, 0)}번 {re.sub(r'[*]', '', _cell(r, 1))[:150]}" for r in dt] or ["- 없음"]
    L += ["", AUTO_END]
    return "\n".join(L)


def person_skeleton(name: str) -> str:
    return f"""# {name}

> 채널 위키 — 사람 페이지. 위쪽은 에이전트가 키우는 본문, 아래 '자동 수집'은 코드가 다시 씁니다.

## 어떤 자리에서 말하는 사람인가
빈칸 — 직함·이해관계(회사·포지션)를 함께. 이해관계가 있으면 말의 무게를 그만큼 낮춰 읽음.

## 입장 요약과 바뀐 기록
- 빈칸 — 날짜와 원문 출처를 붙여서. 생각을 바꿨으면 언제·왜.

## 체크할 점
- 빈칸 — 근거를 제시했나, 맞았던·틀렸던 예측, 같은 숫자를 다르게 쓴 적.

"""


def _write(path: Path, skeleton: str, auto: str) -> bool:
    text = path.read_text(encoding="utf-8") if path.exists() else skeleton
    if AUTO_START in text and AUTO_END in text:
        a, b = text.index(AUTO_START), text.index(AUTO_END) + len(AUTO_END)
        new = text[:a] + auto + text[b:]
    else:
        new = text.rstrip() + "\n\n" + auto + "\n"
    if path.exists() and path.read_text(encoding="utf-8") == new:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(new, encoding="utf-8")
    return True


def _people_aliases() -> dict:
    p = WIKI / "topics.yaml"
    return ((yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("people_aliases") or {}) if p.exists() else {}


def _norm_people(vids: list[dict]) -> None:
    """같은 사람의 다른 표기(베센트/베선트)를 하나로 — wiki/topics.yaml 의 people_aliases."""
    al = _people_aliases()
    for v in vids:
        v["people"] = list(dict.fromkeys(al.get(re.sub(r"\s*\(.*\)$", "", x).strip(), x) for x in v["people"]))


def _people(vids: list[dict]) -> list[str]:
    names = set()
    for v in vids:
        for p in v["people"]:
            p = re.sub(r"\s*\(.*\)$", "", p).strip()
            if p and not NOT_PERSON.search(p) and len(p) <= 12:
                names.add(p)
    try:
        ceo = yaml.safe_load((ROOT / "config" / "ceo_watch.yaml").read_text(encoding="utf-8")) or {}
        for c in ceo.get("ceos") or []:
            n = c.get("name", "")
            if n and not NOT_PERSON.search(n) and any(n in " ".join(x["text"] for x in v["voices"]) or n in v["people"] for v in vids):
                names.add(n)
    except (OSError, yaml.YAMLError):
        pass
    return sorted(names)


def slug_person(name: str) -> str:
    return re.sub(r"\s+", "-", name.strip())


def axis_table(text: str) -> dict:
    """본문의 '따져 볼 축' 표 → {축 이름: 상태}."""
    out = {}
    m = re.search(r"## 따져 볼 축.*?\n(\|.*?)(?:\n\n|\n## |\Z)", text, re.S)
    if not m:
        return out
    for row in m.group(1).splitlines():
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0] not in ("축", "---") and not set(cells[0]) <= set("-"):
            out[cells[0]] = cells[2]
    return out


def build() -> None:
    vids = videoindex.build_index()
    _norm_people(vids)
    ctx = {"signals": _signals(), "branches": _branch_blocks(), "deep_topics": _deep_topic_rows(), "ledger": _ledger_lines()}
    changed, index_rows = 0, []
    for t in _topics():
        path = WIKI / "topics" / f"{t['slug']}.md"
        auto = topic_auto(t, vids, ctx)
        changed += _write(path, topic_skeleton(t), auto)
        axes = axis_table(path.read_text(encoding="utf-8"))
        empty = [a for a, st in axes.items() if st.startswith("빈칸")]
        nvid = int(re.search(r"이 주제를 다룬 우리 영상 \((\d+)\)", auto).group(1))
        index_rows.append(f"| [{t['title']}](topics/{t['slug']}.md) | {nvid} | {len(axes) - len(empty)}/{len(axes)} | {', '.join(a.split()[-1] for a in empty) or '—'} |")
    people = _people(vids)
    for name in people:
        changed += _write(WIKI / "people" / f"{slug_person(name)}.md", person_skeleton(name), person_auto(name, vids, ctx))
    idx = ["# 채널 위키 — 목차 (자동 생성)", "",
           "> 영상이 쌓일수록 자라는 주제·사람 페이지입니다. 규칙은 [README](README.md). 다음에 뻗을 곳은 `python -m ytflow wiki gaps`.", "",
           f"> 주제 {len(index_rows)} · 사람 {len(people)} · 우리 영상 {len(vids)}편", "",
           "## 주제", "| 주제 | 다룬 영상 | 채운 축 | 빈 축 (뻗을 곳) |", "|---|---|---|---|", *index_rows, "",
           "## 사람", " · ".join(f"[{n}](people/{slug_person(n)}.md)" for n in people), ""]
    (WIKI / "index.md").write_text("\n".join(idx), encoding="utf-8")
    print(f"[wiki] 주제 {len(index_rows)} · 사람 {len(people)} · 바뀐 페이지 {changed} → wiki/index.md")


def gaps() -> None:
    for t in _topics():
        path = WIKI / "topics" / f"{t['slug']}.md"
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        axes = axis_table(text)
        empty = [a for a, st in axes.items() if st.startswith("빈칸")]
        nvid = re.search(r"이 주제를 다룬 우리 영상 \((\d+)\)", text)
        if empty:
            print(f"- {t['title']} (우리 영상 {nvid.group(1) if nvid else 0}편) — 빈 축: {', '.join(empty)}")


def main(argv: list[str]) -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, rest = argv[0], argv[1:]
    if cmd == "build":
        build()
    elif cmd == "gaps":
        gaps()
    elif cmd == "show" and rest:
        p = WIKI / "topics" / f"{rest[0]}.md"
        p = p if p.exists() else WIKI / "people" / f"{rest[0]}.md"
        print(p.read_text(encoding="utf-8") if p.exists() else f"[wiki] 없음: {rest[0]}")
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
