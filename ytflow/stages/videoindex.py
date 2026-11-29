"""우리 영상 색인 — 지난 편의 내용이 다음 편의 소스가 되도록 (2026-11-30 사용자: "영상이 쌓이고 쌓으면서 나중에 이 영상 내용 또한 소스가 되는 구조").

사용:
    python -m ytflow video-index build              # projects/*-market-* → inbox/research/our-videos.{json,md}
    python -m ytflow video-index find 광학 마벨       # 낱말 하나라도 들어간 지난 편과 그 줄들 (색인을 그 자리에서 다시 읽음)
    python -m ytflow video-index find 마이크론 --brief # 편 목록만

한 편에서 모으는 것 (모두 이미 커밋된 기획 문서에서 — 새로 조사하지 않음):
    - 제목·업로드 주소·공개 상태 (02_script/hybrid.json, 05_edit/youtube_publish.json)
    - 질문·핵심 한 줄·새 각도 (01_research/topic_brief.json, hybrid.json)
    - ✅ 확인한 사실 · 💭 이름 있는 사람의 말 · 💬 우리 해석 (01_research/factsheet.md 의 줄)
    - 원본으로 쓴 사람 (hybrid.json bite 장면의 who)
    - 지켜볼 신호 (config/signal_watch.yaml) · 이어 뻗기 (inbox/research/branches.md)
쓰는 법: 주제를 고를 때 '이미 무엇을 말했나'를 보고, 같은 말이면 '새 변화'가 있을 때만, 숫자가 바뀌었으면 '지난 편과 달라진 것'으로 잇는다.
색인은 단서 목록이다 — 지난 편의 숫자도 쓸 때는 그때의 출처·날짜와 함께, 지금 값은 다시 확인한다.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

from .. import config

ROOT = config.ROOT
PROJECTS = ROOT / "projects"
OUT_JSON = ROOT / "inbox" / "research" / "our-videos.json"
OUT_MD = ROOT / "inbox" / "research" / "our-videos.md"
LINE_MAX = 260


def _read_json(p: Path) -> dict:
    try:
        return json.loads(p.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return {}


def _kind(name: str) -> str:
    for k, ko in (("-deep", "심층"), ("-weekly", "주간"), ("-daily", "매일 브리핑"), ("-call", "어닝콜"), ("-analysis", "분석")):
        if k in name:
            return ko
    return "기타"


def _clip(s: str, n: int = LINE_MAX) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def factsheet_lines(text: str) -> dict:
    """팩트시트에서 ✅ 사실 · 💭 사람의 말 · 💬 우리 해석 줄을 섹션 제목과 함께."""
    out = {"facts": [], "voices": [], "claims": []}
    section = ""
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("#"):
            section = _clip(line.lstrip("# "), 80)
            continue
        if not line.startswith(("-", "*", "|")) and not line[:2].strip():
            continue
        body = line.lstrip("-* ").strip()
        if "✅" in body[:6]:
            out["facts"].append({"text": _clip(body.replace("✅", "", 1).strip()), "section": section})
        elif "💭" in body[:6]:
            out["voices"].append({"text": _clip(body.replace("💭", "", 1).strip()), "section": section})
        elif "💬" in body[:6] or (section.startswith("해석") and body):
            out["claims"].append({"text": _clip(body.replace("💬", "", 1).strip()), "section": section})
    return out


def _signals() -> dict:
    p = ROOT / "config" / "signal_watch.yaml"
    try:
        d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return {}
    by_key = {k: (v or {}).get("project", "") for k, v in (d.get("videos") or {}).items()}
    out: dict[str, list] = {}
    for s in d.get("signals") or []:
        for key in s.get("from") or []:
            proj = by_key.get(key)
            if proj:
                out.setdefault(proj, []).append(_clip(f"{s.get('what', '')} — 지금: {s.get('baseline', '')}", 200))
    return out


def _branches() -> dict:
    p = ROOT / "inbox" / "research" / "branches.md"
    try:
        text = p.read_text(encoding="utf-8")
    except OSError:
        return {}
    out: dict[str, list] = {}
    for block in re.split(r"\n(?=### )", text):
        if not block.startswith("### "):
            continue
        title = block.splitlines()[0][4:].strip()
        state = re.search(r"\*\*상태:\*\*\s*(.+)", block)
        for proj in set(re.findall(r"\d{8}-market-[a-z0-9-]+", block)):
            out.setdefault(proj, []).append(_clip(f"{title} ({state.group(1).strip() if state else '상태 미기재'})", 200))
    return out


def video(pdir: Path, signals: dict, branches: dict) -> dict | None:
    hy = _read_json(pdir / "02_script" / "hybrid.json")
    tb = _read_json(pdir / "01_research" / "topic_brief.json")
    fs_path = pdir / "01_research" / "factsheet.md"
    fs = fs_path.read_text(encoding="utf-8") if fs_path.exists() else ""
    if not (hy or tb or fs):
        return None
    pub = _read_json(pdir / "05_edit" / "youtube_publish.json")
    who = []
    for sc in hy.get("scenes") or []:
        if isinstance(sc, dict) and sc.get("type") in ("bite", "quote", "source_video") and sc.get("who"):
            who.append(str(sc["who"]).strip())
    first = fs.splitlines()[0].lstrip("# ").strip() if fs else ""
    lines = factsheet_lines(fs)
    return {
        "project": pdir.name,
        "date": pdir.name[:8],
        "kind": _kind(pdir.name),
        "title": hy.get("title") or (hy.get("package") or {}).get("title") or tb.get("topic") or first,
        "url": pub.get("url", ""),
        "privacy": pub.get("privacy", ""),
        "publish_at": pub.get("publishAt", ""),
        "question": tb.get("viewer_question") or hy.get("question") or "",
        "core": _clip(hy.get("core_message") or tb.get("new_angle") or "", 400),
        "new_angle": _clip(tb.get("new_angle") or "", 400),
        "people": list(dict.fromkeys(who)),
        "facts": lines["facts"],
        "voices": lines["voices"],
        "claims": lines["claims"],
        "watch": signals.get(pdir.name, []),
        "branches": branches.get(pdir.name, []),
    }


def build_index() -> list[dict]:
    sig, br = _signals(), _branches()
    vids = []
    for pdir in sorted(PROJECTS.glob("*-market-*")):
        if pdir.is_dir():
            v = video(pdir, sig, br)
            if v:
                vids.append(v)
    return vids


def to_md(vids: list[dict]) -> str:
    L = ["# 우리 영상 색인 — 시장 채널 (자동 생성, 고치지 말고 `python -m ytflow video-index build`)", "",
         "> 지난 편이 무엇을 말했는지 — 다음 주제를 고를 때 먼저 봅니다 (`video-index find <낱말>`). "
         "같은 말이면 '새 변화'가 있을 때만, 숫자가 바뀌었으면 '지난 편과 달라진 것'으로 잇습니다. 지난 숫자는 그때의 출처·날짜와 함께, 지금 값은 다시 확인합니다.", "",
         f"> {len(vids)}편 · 사실 {sum(len(v['facts']) for v in vids)}줄 · 사람의 말 {sum(len(v['voices']) for v in vids)}줄 · 우리 해석 {sum(len(v['claims']) for v in vids)}줄", ""]
    for v in sorted(vids, key=lambda x: x["project"], reverse=True):
        link = v["url"] or "올리지 않음"
        state = f" · {v['privacy']}" if v["privacy"] else ""
        L.append(f"## {v['date'][4:6]}/{v['date'][6:]} {v['kind']} — {v['title']}")
        L.append(f"- `{v['project']}` · {link}{state}")
        if v["question"]:
            L.append(f"- 질문: {v['question']}")
        if v["core"]:
            L.append(f"- 핵심: {v['core']}")
        if v["people"]:
            L.append(f"- 원본으로 쓴 사람: {', '.join(v['people'])}")
        L.append(f"- 쌓인 것: ✅ {len(v['facts'])} · 💭 {len(v['voices'])} · 💬 {len(v['claims'])}")
        for w in v["watch"][:4]:
            L.append(f"- 지켜볼 것: {w}")
        for b in v["branches"][:3]:
            L.append(f"- 이어 뻗기: {b}")
        L.append("")
    return "\n".join(L)


def build() -> list[Path]:
    vids = build_index()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps({"videos": vids}, ensure_ascii=False, indent=1), encoding="utf-8")
    OUT_MD.write_text(to_md(vids), encoding="utf-8")
    print(f"[video-index] {len(vids)}편 → {OUT_MD.relative_to(ROOT)} · {OUT_JSON.relative_to(ROOT)}")
    return [OUT_JSON, OUT_MD]


def find(terms: list[str], brief: bool = False, per_video: int = 6) -> list[dict]:
    """낱말 하나라도 들어간 지난 편. 색인 파일이 아니라 지금 문서를 다시 읽는다(늘 최신)."""
    terms = [t.lower() for t in terms if t.strip()]
    hits = []
    for v in build_index():
        fields = [("제목", v["title"]), ("질문", v["question"]), ("핵심", v["core"]), ("새 각도", v["new_angle"]),
                  ("사람", " ".join(v["people"]))]
        rows = [(k, t) for k, t in fields if t and any(x in t.lower() for x in terms)]
        for k, key in (("✅", "facts"), ("💭", "voices"), ("💬", "claims")):
            rows += [(k, x["text"]) for x in v[key] if any(t in x["text"].lower() for t in terms)]
        rows += [("지켜볼 것", w) for w in v["watch"] if any(t in w.lower() for t in terms)]
        rows += [("이어 뻗기", b) for b in v["branches"] if any(t in b.lower() for t in terms)]
        if rows:
            hits.append({**v, "hits": rows})
    hits.sort(key=lambda x: (-len(x["hits"]), x["project"]))
    for h in hits:
        print(f"\n## {h['date'][4:6]}/{h['date'][6:]} {h['kind']} — {h['title']}  ({h['url'] or '올리지 않음'}) · 맞은 줄 {len(h['hits'])}")
        print(f"   `{h['project']}`")
        if not brief:
            for k, t in h["hits"][:per_video]:
                print(f"   - [{k}] {t}")
    if not hits:
        print(f"[video-index] '{' '.join(terms)}' 를 다룬 지난 편 없음 — 새 주제")
    return hits


def main(argv: list[str]) -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, rest = argv[0], argv[1:]
    if cmd == "build":
        build()
    elif cmd == "find":
        find([a for a in rest if not a.startswith("--")], brief="--brief" in rest)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
