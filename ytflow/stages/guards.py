"""피드백 성적표 — 사용자가 한 번 지적한 것이 다음 편에서 다시 빠지지 않게 (2026-12-04).

사용자: "매 영상 결과물이 들쭉날쭉 이전 피드백들도 들어갔다 안 들어갔다 하는 게 제일 문제",
        "매뉴얼 자체가 지키라고 만든 건데 안 지켜지는데 왜죠?"
원인: 피드백이 매뉴얼 문장으로만 남고 막는 코드가 없어서, 그 문장을 읽은 세션만 지켰다.
그래서 지킬 것을 '대본·타임라인에서 잴 수 있는 것'으로 바꾸어 편마다 잰다.

두 가지를 낸다.
1. 구조 검사 — 이유 없이 빠지면 실패 (MUST). 숫자 상한·하한이 아니라 '있나·이유를 적었나'.
2. 후퇴 표시 — 비중·개수는 목표가 아니라, 사용자가 통과시킨 편(기준선)보다 크게 떨어졌는지만 표시 (참고).

규칙과 원문 피드백 연결: manual/guards.yaml (없으면 아래 기본값).
명령: python -m ytflow guards <프로젝트> [--baseline]  → 05_edit/guards.json, guards.md
"""
from __future__ import annotations

import json
import re
import statistics
from pathlib import Path

from . import standing

ROOT = Path(__file__).resolve().parents[2]

# 설명 장면 — 말이 계속되는 동안 화면이 바뀌어야 하는 장면 (말할 때 바뀜, 12-04 '슬라이드쇼' 지적)
EXPLAIN = {"motionboard", "checklist", "compare", "versus", "bars", "zoomshot", "chart", "share", "twocol"}
# 박자 안에서 화면을 바꾸는 필드 (렌더러 hybrid.py 가 읽는 것)
CHANGE_KEYS = ("do", "upto", "motion", "reveal", "show", "show_result", "hit", "focus", "mark", "zoom", "question")
# 사물이 동작하는 그림이 아니라 글자 카드뿐인 판
CARD_KINDS = {"card", "text", "arrow"}

# 사용자가 통과시킨 시장 분석 편 (manual/reviews.md 통과) — 후퇴를 재는 기준선
DEFAULT_BASELINE = [
    "20261122-market-deep-memory-chicken", "20261122-market-deep-nvidia-circular",
    "20261122-market-deep-nvidia-insight", "20261122-market-deep-memory-insight",
    "20261122-market-deep-openai", "20261126-market-deep-dc-funding",
]
# '인터뷰 먼저·길게'(2026-11-27) 이후 사용자가 좋다고 한 원본 발언 중심 편 — 원본 발언 비중의 기준선
BITE_BASELINE = [
    "20261126-market-deep-eisman-capex", "20261127-market-deep-anthropic-damodaran",
    "20261130-market-deep-sharma-korea-ai-trade",
]


# 2026-12-11 사용자: "예 필수로 하세요 인터뷰 영상을 좀 길게 하시구요" (docs/89 §10-1·2)
RUNTIME_MIN_S = 15 * 60      # 영상 길이 하한 — 사용자가 직접 정한 숫자 ("영상 길이는 최소 15분 이상")
BITE_SHARE_MIN = 0.50        # 원본 발언 비중 하한 — docs/89 제안값(약 절반). 늘어난 시간은 설명이 아니라 발언 몫


def _load(p: Path):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def _beat_durs(tl_scene: dict | None, n: int) -> list[float]:
    if tl_scene and tl_scene.get("beats"):
        return [float(b[1]) for b in tl_scene["beats"]] + [0.0] * max(0, n - len(tl_scene["beats"]))
    return [0.0] * n


def _sentences(say: str) -> list[tuple[int, int]]:
    """문장 경계 (시작, 끝) 글자 위치."""
    out, a = [], 0
    for m_ in re.finditer(r"[.?!](?=\s|$)", say):
        z = m_.end()
        if say[a:z].strip():
            out.append((a, z))
        a = z
    if say[a:].strip():
        out.append((a, len(say)))
    return out


def _scene_anchors(sc: dict) -> list[str]:
    """장면 요소(체크리스트 줄·그림·막대·확대 표시 …)에 적힌 기준 낱말 't' — 렌더러가 그 낱말에서 요소를 띄운다."""
    out = []

    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get("t"), str) and x["t"]:
                out.append(x["t"])
            for k, v in x.items():
                if k != "beats":
                    walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(sc)
    return out


def _change_offsets(b: dict, say: str, first: bool, anchors: list[str] = ()) -> list[int]:
    """박자 안에서 화면이 바뀌는 글자 위치. 기준 낱말(at·t)이 있으면 그 자리, 없으면 박자 시작."""
    offs = []
    at = b.get("at") if isinstance(b.get("at"), dict) else {}

    def pos(word):
        j = say.find(word) if word else -1
        return j if j >= 0 else 0

    for d_ in b.get("do") or []:
        key = d_ if isinstance(d_, str) else next(iter(d_.values()), "") if isinstance(d_, dict) else ""
        offs.append(pos(at.get(key, "")) if isinstance(key, str) else 0)
    for m_ in b.get("motion") or []:
        offs.append(pos(m_.get("t", "")))
    if any(b.get(c) for c in CHANGE_KEYS if c not in ("do", "motion")):
        offs.append(pos(b.get("t", "")) if isinstance(b.get("t"), str) else 0)
    for w in anchors:
        j = say.find(w)
        if j >= 0:
            offs.append(j)
    if first:
        offs.append(0)          # 판이 처음 놓이는 순간
    return offs


def measure(path: Path) -> dict:
    """대본(02_script/hybrid.json)과 타임라인(05_edit/hybrid_timeline.json)에서 잰다."""
    spec = _load(path / "02_script" / "hybrid.json") or {}
    scenes = spec.get("scenes") or []
    tl = _load(path / "05_edit" / "hybrid_timeline.json") or []
    tl_by = {int(t["scene"]): t for t in tl if isinstance(t, dict) and "scene" in t}
    have_tl = bool(tl_by)

    def dur(i, sc):
        t = tl_by.get(i + 1)
        if t:
            return float(t.get("dur") or 0)
        d = sum(len(b.get("say", "")) for b in sc.get("beats", [])) / 7.0   # 타임라인 없을 때 어림 (글자/초)
        if sc.get("type") == "bite":   # 원본 발언 구간 길이도 더함 (12-11: 렌더 전 어림이 발언을 빼서 비중이 6% 로 나왔음)
            segs = (_load(path / "02_script" / "cuts.json") or {}).get(str(sc.get("id"))) or []
            d += sum(max(0.0, float(x.get("end", 0)) - float(x.get("start", 0))) for x in segs if isinstance(x, dict))
        return d

    total = sum(dur(i, s) for i, s in enumerate(scenes)) or 1.0
    bite_s = sum(dur(i, s) for i, s in enumerate(scenes) if s.get("type") == "bite")

    # 장 구조: chapter 장면 다음 첫 내용 장면이 원본 발언인가 (원본이 없는 장은 chapter 에 no_bite: "이유")
    chapters, cur = [], None
    for i, s in enumerate(scenes):
        if s.get("type") == "chapter":
            cur = {"id": s.get("id"), "title": s.get("title", ""), "first": None, "has_bite": False,
                   "no_bite": s.get("no_bite") or ""}
            chapters.append(cur)
        elif cur is not None and s.get("type") not in ("outro", "kinetic"):
            if cur["first"] is None:
                cur["first"] = s.get("type")
            if s.get("type") == "bite":
                cur["has_bite"] = True
    ch_no_bite = [f"{c['id']}:{c['title'][:18]}" for c in chapters if not c["has_bite"] and not c["no_bite"]]
    ch_open_bite = sum(1 for c in chapters if c["first"] == "bite")

    # 말할 때 바뀜 (문장 단위): 설명 장면에서 화면이 한 번도 안 바뀐 채 두 문장 넘게 이어지는 구간.
    # 숫자(초) 기준이 아니라 '문장마다 화면이 바뀐다'(video-direction 움직임 문법). 멈출 이유가 있으면 박자에 hold: "이유".
    static, static_s, explain_s, longest = [], 0.0, 0.0, (0.0, "")
    for i, s in enumerate(scenes):
        if s.get("type") not in EXPLAIN:
            continue
        beats = s.get("beats") or []
        ds = _beat_durs(tl_by.get(i + 1), len(beats))
        run_n, run_s, run_at = 0, 0.0, ""
        anchors = _scene_anchors(s)
        for k, b in enumerate(beats):
            say = b.get("say", "")
            d = ds[k] or len(say) / 7.0
            explain_s += d
            offs = _change_offsets(b, say, first=(k == 0), anchors=anchors)
            sents = _sentences(say)
            for a, z in sents:
                sec = d * (z - a) / max(1, len(say))
                if b.get("hold") or any(a <= o < z for o in offs):
                    if run_n >= 2:
                        static.append(f"{run_at}({run_n}문장)")
                        static_s += run_s
                        if run_s > longest[0]:
                            longest = (run_s, run_at)
                    run_n, run_s, run_at = 0, 0.0, ""
                else:
                    if run_n == 0:
                        run_at = f"{s.get('id')}-{k + 1}"
                    run_n += 1
                    run_s += sec
        if run_n >= 2:
            static.append(f"{run_at}({run_n}문장)")
            static_s += run_s
            if run_s > longest[0]:
                longest = (run_s, run_at)

    # 체크리스트 그림: 항목마다 동작하는 그림(pics)이 붙었나 (최태원 편 기준, 12-04 사용자 '제멋대로')
    cks = [s for s in scenes if s.get("type") == "checklist"]
    ck_rows = sum(len(s.get("rows") or s.get("items") or []) for s in cks)
    ck_pics = sum(len(s.get("pics") or []) for s in cks)
    ck_nopic = [str(s.get("id")) for s in cks if not s.get("pics") and not s.get("no_pics")]
    pic_kinds = sorted({p.get("kind") for s in cks for p in (s.get("pics") or []) if p.get("kind")})

    # 글자 카드뿐인 판: motionboard 요소가 카드·글자·화살표뿐이고 동작(motion) 없음
    boards = [s for s in scenes if s.get("type") == "motionboard"]
    card_only = [str(s.get("id")) for s in boards
                 if {e.get("kind") for e in (s.get("els") or {}).values()} <= CARD_KINDS
                 and not any(b.get("motion") for b in s.get("beats", []))]
    motion_beats = sum(1 for s in scenes for b in s.get("beats", []) if b.get("motion"))

    return {
        "project": path.name, "timeline": have_tl, "total_s": round(total, 1),
        "bite_share": round(bite_s / total, 3), "bite_s": round(bite_s, 1),
        "bite_durs": {s.get("id"): round(dur(i, s), 1) for i, s in enumerate(scenes) if s.get("type") == "bite"},
        "chapters": len(chapters), "chapters_open_bite": ch_open_bite, "chapters_no_bite": ch_no_bite,
        "explain_static_share": round(static_s / explain_s, 3) if explain_s else 0.0,
        "static_beats": static, "longest_static": [round(longest[0], 1), longest[1]],
        "checklists": len(cks), "checklist_rows": ck_rows, "checklist_pics": ck_pics,
        "checklist_pic_share": round(ck_pics / ck_rows, 3) if ck_rows else None,
        "checklists_no_pic": ck_nopic, "pic_kinds": pic_kinds,
        "boards": len(boards), "card_only_boards": card_only,
        "card_only_share": round(len(card_only) / len(boards), 3) if boards else None,
        "motion_beats": motion_beats,
    }

# ── 2026-12-11 매뉴얼 정리(v193): 사용자 말로 막는 것 ─────────────────────────────────────────────

# 자료·사진·확대 녹취록 화면 — 발언 원본을 못 찾을 때만 (12-01 사용자: "자료사진보다는 발언을 중시하며 발언이 없을 시 자료사진을 사용합니다")
MATERIAL_TYPES = {"zoomshot", "quote", "newspapers", "people"}

# 판단을 밝히는 말은 '가설'이라고만 (11-21 "이건 이 채널의 의견 이런거 없애주세요", 11-22 "이채널해석 … 그냥 가설", 12-01 "이 채널이보단 가설로 정정")
_OURS = re.compile(r"저희|이\s*채널\s*(?:의|이|은|만의)?\s*(?:해석|가설|판단|의견|생각|시각|분석)|이채널\s*(?:해석|가설|판단|의견)"
                   r"|우리\s*(?:의\s*)?(?:해석|가설|판단|의견|시각|생각)")
_NOT_SHOWN = {"decide", "hold", "no_bite", "open_reason", "cards_only", "no_pics", "no_source", "why", "why_not", "_role", "_from",
              "intent", "structure_change", "refs", "situation", "pick",
              "clip", "ko", "en", "quote_en"}   # 설계 메모 + 말한 사람의 원문·번역(그 사람의 '저희'는 우리 말이 아님)


def our_interpretation(spec: dict) -> list[str]:
    """대본(화면·소리에 나가는 글)에서 '저희/이 채널의 해석/우리 가설' 류를 찾는다."""
    hits: list[str] = []

    def walk(x, where):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in _NOT_SHOWN:
                    continue
                walk(v, f"{where}.{k}" if where else str(k))
        elif isinstance(x, list):
            for i, v in enumerate(x):
                walk(v, f"{where}[{i}]")
        elif isinstance(x, str):
            m_ = _OURS.search(x)
            if m_:
                hits.append(f"{where}: '{m_.group(0)}'")

    walk(spec.get("scenes") or [], "scenes")
    walk({k: v for k, v in spec.items() if k not in ("scenes", "footage")}, "")
    return hits


def versus_photos(sc: dict, project_dir: Path) -> list[str]:
    """VS 장면의 두 사람 사진(프로젝트 기준 경로). 없으면 ValueError — 사진 두 장이 없으면 렌더하지 않는다."""
    ph = list(sc.get("bg_split") or [])
    if len(ph) < 2:
        ph = [(sc.get("left") or {}).get("photo"), (sc.get("right") or {}).get("photo")]
    ph = [p for p in ph if p]
    if len(ph) < 2:
        raise ValueError(f"versus #{sc.get('id')} 에 두 사람 사진이 없음 — bg_split 또는 left.photo·right.photo (2026-12-11 사용자: VS 는 두 사람 사진 반씩)")
    miss = [p for p in ph[:2] if not (project_dir / p).exists()]
    if miss:
        raise ValueError(f"versus #{sc.get('id')} 사진 파일이 없음: {miss}")
    return ph[:2]


VS_ONE_LINE = 20   # '짧은 한 줄' 어림: 통과한 VS 칸 값은 모두 17자 이내였다 (11-26 dc-funding·11-30·12-06)


def versus_problems(sc: dict, project_dir: Path) -> list[str]:
    """VS 장면 고정 규칙 (2026-12-11 사용자: '이전처럼'). 문제 목록, 비면 통과."""
    out, sid = [], f"#{sc.get('id')}"
    if sc.get("even"):
        out.append(f"{sid} 'even'(같은 색) 옵션 — 오른쪽은 대비되는 강조색으로 고정, 옵션 없음")
    try:
        versus_photos(sc, project_dir)
    except ValueError as e:
        out.append(str(e))
    L, R = sc.get("left") or {}, sc.get("right") or {}
    for side, it in (("left", L), ("right", R)):
        who = (it.get("who") or "").strip()
        if not who:
            out.append(f"{sid} {side}.who(이름 있는 사람)이 없음 — 이름 있는 두 사람의 판단을 하나씩 맞댐")
        elif who not in (it.get("label") or ""):
            out.append(f"{sid} {side}.label 에 이름('{who}')이 보이지 않음")
        v = (it.get("value") or "").strip()
        if not v or len(v) > VS_ONE_LINE or "\n" in v:
            out.append(f"{sid} {side}.value 는 짧은 한 줄이어야 함 ({len(v)}자: '{v[:24]}')")
    if (L.get("who") or "").strip() and (L.get("who") or "").strip() == (R.get("who") or "").strip():
        out.append(f"{sid} 두 칸이 같은 사람 — 이름 있는 '두 사람'")
    kl, kr = L.get("kind", "판단"), R.get("kind", "판단")
    mid = sc.get("mid", "vs")
    if kl != kr and mid != "그런데":
        out.append(f"{sid} 종류가 다른 두 칸({kl}/{kr})은 'vs' 가 아니라 mid:'그런데' (11-22)")
    if kl == kr and mid not in ("vs", ""):
        out.append(f"{sid} 같은 종류끼리는 mid 'vs' (지금 '{mid}')")
    beats = sc.get("beats") or []
    anchored = {k for b in beats for k in ((b.get("at") or {}) if isinstance(b.get("at"), dict) else {})}
    if not {"left", "right"} <= anchored:
        out.append(f"{sid} 말하는 순간에 맞춰 나타나게 beats[].at 에 left·right 낱말 (12-01 '맞대기는 정적이지 않게')")
    return out


def reference_episode(root: Path = ROOT) -> str:
    """직전 통과 편 = manual/reviews.md 에서 가장 나중에 '통과'된 시장 심층 편 (manual/structure_reference.txt 가 있으면 그 첫 줄)."""
    f = root / "manual" / "structure_reference.txt"
    if f.exists() and f.read_text(encoding="utf-8").strip():
        return f.read_text(encoding="utf-8").strip().splitlines()[0].strip()
    last = ""
    rv = root / "manual" / "reviews.md"
    if rv.exists():
        for ln in rv.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cells) >= 4 and cells[3] == "통과" and "-market-deep" in cells[1]:
                last = cells[1]
    return last


def _first_order(types: list[str]) -> list[str]:
    seen: list[str] = []
    for t in types:
        if t and t not in seen:
            seen.append(t)
    return seen


def structure_vs_reference(scenes: list[dict], ref_scenes: list[dict]) -> list[str]:
    """영상 구성 — 장면 종류(기준 편에 없는 종류 금지)와 장 순서(종류가 처음 나오는 차례가 기준 편과 같음)."""
    new_t = [s.get("type") for s in scenes]
    ref_t = [s.get("type") for s in ref_scenes]
    probs = []
    extra = sorted({t for t in new_t if t} - {t for t in ref_t if t})
    if extra:
        probs.append(f"기준 편에 없는 장면 종류: {extra}")
    fo_new, fo_ref = _first_order(new_t), _first_order(ref_t)
    common = [t for t in fo_ref if t in fo_new]
    seq_new = [t for t in fo_new if t in common]
    if seq_new != common:
        probs.append(f"종류가 처음 나오는 차례가 기준 편과 다름: 이 편 {seq_new} · 기준 {common}")
    return probs



def baseline(names: list[str]) -> dict:
    ms = [measure(ROOT / "projects" / n) for n in names if (ROOT / "projects" / n / "02_script" / "hybrid.json").exists()]
    out = {}
    for k in ("bite_share", "explain_static_share", "checklist_pic_share", "card_only_share"):
        vals = [m[k] for m in ms if m.get(k) is not None]
        if vals:
            out[k] = round(statistics.median(vals), 3)
    out["_from"] = [m["project"] for m in ms]
    return out


def scorecard(path: Path) -> dict:
    """구조 검사(must) + 기준선 대비 후퇴 표시(note)."""
    m = measure(path)
    base = baseline(DEFAULT_BASELINE)
    bb = baseline(BITE_BASELINE)
    rows = []

    def add(gid, level, ok, rule, detail, fb=""):
        rows.append({"id": gid, "level": level, "ok": bool(ok), "rule": rule, "detail": detail, "feedback": fb})

    # 1) 원본 발언으로 장을 연다 (11-27 '인터뷰 먼저·길게', 12-04 '인터뷰 비중이 줄어서')
    add("bite-each-chapter", "MUST", not m["chapters_no_bite"],
        "장마다 원본 발언(bite)이 있다 — 원본이 없는 장은 chapter 에 no_bite: \"이유\"",
        m["chapters_no_bite"][:6], "11-27 인터뷰 먼저·길게 / 12-04 인터뷰 비중")
    # 2026-12-11 사용자: "영상 길이는 최소 15분 이상" · "인터뷰 길이를 길게 넣는다" · "예 필수로 하세요" (11-21 '타임기준 없음'보다 나중 말)
    add("runtime-min", "MUST", m["total_s"] >= RUNTIME_MIN_S,
        "영상 길이가 15분 이상이다 — 늘어난 시간은 설명이 아니라 원본 발언에서 나온다 (docs/89)",
        f"{m['total_s'] / 60:.1f}분 (하한 15분)",
        "12-11 영상 길이는 최소 15분 이상")
    add("bite-share-low", "MUST", m["bite_share"] >= BITE_SHARE_MIN,
        f"원본 발언 비중이 {BITE_SHARE_MIN:.0%} 이상이다 — 인터뷰를 길게, 설명은 간결하게",
        f"이 편 {m['bite_share']:.0%} ({m['bite_s']:.0f}초) · 하한 {BITE_SHARE_MIN:.0%}"
        + (f" · 참고: 이전 발언 중심 편 중앙 {bb['bite_share']:.0%}" if bb.get("bite_share") else ""),
        "12-01 발언을 중시 / 12-09 인터뷰 길게 설명은 간결 / 12-11 발언을 길게·인터뷰를 길게 넣는다")
    # 2) 말할 때 화면이 바뀜 — 숫자 없는 박자도 (12-04 '슬라이드쇼')
    add("explain-beat-changes", "MUST", not m["static_beats"],
        "설명 장면에서 화면이 안 바뀐 채 두 문장 넘게 말하지 않는다(do·at·upto·motion 으로 문장마다) — 멈출 이유가 있으면 박자에 hold: \"이유\"",
        f"{len(m['static_beats'])}곳 {m['static_beats'][:8]} · 가장 긴 {m['longest_static'][0]}초 {m['longest_static'][1]} · 설명 시간 중 {m['explain_static_share']:.0%}",
        "11-15 PPT 다음 PPT 말고 / 12-04 슬라이드쇼")
    # 3) 체크리스트 항목마다 동작하는 그림 (12-04 '어떤 영상은 넣고 어떤 영상은 안 넣고')
    add("checklist-pics", "MUST", not m["checklists_no_pic"],
        "체크리스트마다 그 표 전체가 말하는 것을 그림 하나(pics)로, 줄을 읽을 때마다 한 칸씩 — 맞는 그림이 없으면 no_pics: \"이유\"",
        f"그림 없는 체크리스트 {m['checklists_no_pic']} · 항목 {m['checklist_rows']} 그림 {m['checklist_pics']} · 종류 {m['pic_kinds']}",
        "12-04 애니메이션 효과 들쭉날쭉")
    # (줄마다 그림 비율은 재지 않는다 — 11-30 기준은 '체크리스트 전체가 말하는 것을 그림 하나로, 줄을 읽을 때마다 한 칸씩'.
    #  최태원 편처럼 줄마다 그림을 다는 것은 개념 여럿을 차례로 설명하는 장면에만 — 09 §5-00-1 8)
    # 4) 기-1: 첫 장면은 이름 있는 사람의 결론 발언 (09 §5-00 기승전결, 11-23·11-26·11-29)
    sc_ = (json.loads((path / "02_script" / "hybrid.json").read_text(encoding="utf-8")).get("scenes") or [])
    first = next((x for x in sc_ if x.get("type") not in ("chapter",)), {})
    add("opens-with-bite", "MUST", first.get("type") == "bite" or bool(first.get("open_reason")),
        "첫 장면은 이름 있는 사람의 결론 발언(bite) — 원본이 없으면 첫 장면에 open_reason: \"이유\"",
        f"첫 장면: {first.get('type')}", "11-23 숫자로 열지 않기 / 11-29 기-1 결론 발언")
    # 5) 결: 끝은 처음 질문의 답 한 줄 — 체크리스트 여러 장으로 끝내지 않음 (09 §5-00 결, 11-29)
    body = [x.get("type") for x in sc_ if x.get("type") not in ("outro",)]
    tail_ck = 0
    for t_ in reversed(body):
        if t_ != "checklist":
            break
        tail_ck += 1
    add("ends-with-answer", "MUST", tail_ck <= 1,
        "끝(끝 화면 앞)이 체크리스트 여러 장이 아니다 — 처음 질문에 답 한 줄, 볼 것은 판가름에 쓰는 것만 한 장",
        f"끝 화면 앞 연속 체크리스트 {tail_ck}장", "11-29 결에 두지 않는 것: 체크리스트 여러 장")
    # 6) 설명 판이 글자 카드뿐 — 두 번째 지적이라 MUST (12-04 '그래픽과 카드를 같이', 12-07 칩 병목 편
    #    '설명카드만 있고 그래픽 설명이 없어서 이해하기 힘든 부분이 많아' — 22판 거의 모두 카드·글자·화살표, 3D 0)
    #    판마다 그래픽(카드·글자·화살표 아닌 요소, 박자 motion, 또는 3D·차트 장면으로 교체)이 있거나,
    #    정말 글자판이어야 하면(정리·질문 한 줄) 장면에 cards_only: "이유".
    no_gfx = [str(s.get("id")) for s in sc_ if s.get("type") == "motionboard"
              and str(s.get("id")) in m["card_only_boards"] and not s.get("cards_only")]
    add("explain-has-graphic", "MUST", not no_gfx,
        "설명 판은 동사를 연기하는 그래픽과 함께(카드만 X) — 정리·질문 한 줄처럼 글자판이어야 하면 cards_only: \"이유\"",
        f"글자 카드뿐인 판 {len(no_gfx)}장 {no_gfx[:8]}",
        "12-04 그래픽과 카드를 같이 / 12-07 설명카드만 있고 그래픽 설명이 없다")
    if base.get("card_only_share") is not None and m["card_only_share"] is not None:
        add("card-only-regress", "참고", m["card_only_share"] <= max(base["card_only_share"] * 1.5, 0.34),
            "설명 판이 글자 카드뿐인 비율이 통과 편보다 크게 늘지 않았나 — 동사를 연기하는 사물로",
            f"이 편 {m['card_only_share']:.0%} ({m['card_only_boards'][:6]}) · 통과 편 {base['card_only_share']:.0%}")
    # 7) 자료·사진·확대 녹취록 화면은 발언 원본을 못 찾을 때만 (12-01·12-11) — 장면에 no_source: "못 찾은 이유"
    mat = [f"#{x.get('id')}:{x.get('type')}" for x in sc_ if x.get("type") in MATERIAL_TYPES and not x.get("no_source")]
    add("material-needs-no-source", "MUST", not mat,
        "자료·사진·확대 녹취록 화면(zoomshot·quote·newspapers·people)은 발언 원본을 못 찾았을 때만 — 장면에 no_source: \"못 찾은 이유\"",
        f"이유 없는 자료 장면 {len(mat)}장 {mat[:8]}", "12-01 자료사진보다 발언, 발언이 없을 시 자료사진")
    # 8) 판단은 '가설'이라고만 — 저희·이 채널의 해석·우리 가설 금지 (11-21·11-22·12-01)
    spec_ = _load(path / "02_script" / "hybrid.json") or {}
    ours = our_interpretation(spec_)
    # 발언 구간 시간 상한이 자료표·대본에 남아 있으면 멈춤 (12-10 폐지, 12-11 재지적 — 코드·자료표에 20초가 남아 있었음)
    _cap = standing.time_caps(path)
    add("no-speech-cap", "MUST", not _cap, "자료표·대본에 발언 구간 시간 상한(N초 이내)이 없다 — 생각이 끝나는 자리까지",
        f"{len(_cap)}곳 {_cap[:4]}", "12-10 발언 길게 (20초 폐지) / 12-11 재지적")
    # 같은 인물·회사의 더 새로운 자료가 있으면 그것이 축 (12-11 '제발 옛날 보다는 최신내용')
    _spec = _load(path / "02_script" / "hybrid.json") or {}
    _ok, _why = standing.latest_axis(path, _spec, m.get("bite_durs") or {})
    add("latest-axis", "MUST", _ok or bool(_spec.get("latest_waiver")),
        "같은 인물·회사의 더 새로운 자료(실적 콜·공시·새 인터뷰)가 있으면 그것이 축이다 — 옛 발언은 새 자료와 맞대어 볼 때만 (latest_waiver: \"사용자 승인 문구\")",
        _why, "11-23 → 12-07 → 12-11 '제발 옛날 보다는 최신내용'")
    add("hypothesis-wording", "MUST", not ours, "판단을 밝힐 때는 '가설'이라고만 — '저희·이 채널의 해석·우리 가설' 쓰지 않음",
        f"{len(ours)}곳 {ours[:5]}", "11-21 이 채널의 의견 없애기 / 11-22 이채널해석→가설 / 12-01 이 채널→가설")
    # 9) VS 장면 고정 (12-11)
    vs_bad = [p_ for x in sc_ if x.get("type") == "versus" for p_ in versus_problems(x, path)]
    add("versus-fixed", "MUST", not vs_bad, "VS 는 이전 방식 하나로 — 두 사람 사진 반씩·오른쪽 대비 강조색·이름 있는 두 사람·짧은 한 줄·말할 때 나타남",
        vs_bad[:6], "12-11 이전처럼 고정 / 11-22 vs 자리 / 12-01 정적이지 않게")
    # 10) 영상 구성은 직전 통과 편과 같게 (12-11) — 바꾸려면 spec.structure_change: "이유(사용자 말·날짜)"
    ref = reference_episode()
    rp = ROOT / "projects" / ref / "02_script" / "hybrid.json" if ref else None
    if rp is not None and rp.exists() and ref != path.name:
        diffs = structure_vs_reference(sc_, (_load(rp) or {}).get("scenes") or [])
        ok_ = (not diffs) or bool(spec_.get("structure_change"))
        add("structure-same-as-passed", "MUST", ok_, f"영상 구성(장면 종류·장 순서)이 직전 통과 편({ref})과 같다 — 바꾸려면 structure_change: \"이유\"",
            diffs or "같음", "12-11 매번 영상 구성이 달라지기만 해봐")
    return {"measure": m, "baseline": base, "bite_baseline": bb, "rows": rows,
            "must_fail": [r["id"] for r in rows if r["level"] == "MUST" and not r["ok"]]}


def write(path: Path, sc: dict) -> Path:
    out = path / "05_edit"
    out.mkdir(parents=True, exist_ok=True)
    (out / "guards.json").write_text(json.dumps(sc, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [f"# 피드백 성적표 — {path.name}", "",
             "과거 피드백이 이 편에서 지켜졌나. MUST 는 이유 없이 빠지면 실패, 참고는 통과 편 대비 후퇴 표시(목표 숫자 아님).", "",
             "| | 규칙 | 결과 | 근거 피드백 |", "|---|---|---|---|"]
    for r in sc["rows"]:
        mark = "✅" if r["ok"] else ("❌" if r["level"] == "MUST" else "ℹ️")
        lines.append(f"| {mark} {r['level']} | {r['rule']} | {r['detail']} | {r['feedback']} |")
    md = out / "guards.md"
    md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return md
