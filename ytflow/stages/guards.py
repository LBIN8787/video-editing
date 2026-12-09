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
        return sum(len(b.get("say", "")) for b in sc.get("beats", [])) / 7.0   # 타임라인 없을 때 어림 (글자/초)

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


DENSE_NUMS, DENSE_TERMS, CLUSTER_CLUSTER, CLUSTER_MAX = 7, 4, 3, 3
_NUM_RE = re.compile(r"\d[\d,\.]*")
_TERM_RE = re.compile(r"[A-Za-z][A-Za-z0-9\-]{1,}")


def _density(scenes: list, glossary=()) -> dict:
    """설명 장면 내레이션의 문장별 숫자·영문 용어 밀도 (원본 발언 bite·장 표지·끝 화면은 제외)."""
    many_nums, many_terms, cluster, seen = [], [], [], set()
    jt = (_load(ROOT / "data" / "jargon.json") or {}).get("terms") or []
    gl_txt, narr = " ".join((g.get("term", "") + " " + g.get("plain", "")) if isinstance(g, dict) else str(g) for g in glossary), ""
    for sc in scenes:
        if sc.get("type") in ("bite", "chapter", "outro"):
            continue
        say = " ".join(b.get("say", "") for b in sc.get("beats", []))
        narr += " " + say
        for a, z in _sentences(say):
            t = say[a:z].strip()
            nn = len(_NUM_RE.findall(t))
            terms = {x.lower() for x in _TERM_RE.findall(t)}
            tag = f"장면 {sc.get('id')} '{t[:38]}…' (숫자 {nn}·용어 {len(terms)})"
            if nn > DENSE_NUMS:
                many_nums.append(tag)
            if len(terms) >= DENSE_TERMS:
                many_terms.append(tag)
            if len(terms) >= CLUSTER_CLUSTER:
                cluster.append(tag)
    return {"many_nums": many_nums, "many_terms": many_terms, "cluster": cluster,
            "unglossed": sorted(j for j in jt if j in narr and j not in gl_txt)}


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
    if bb.get("bite_share"):
        add("bite-share-regress", "참고", m["bite_share"] >= bb["bite_share"] * 0.6,
            "원본 발언 비중이 기준 편보다 크게 떨어지지 않았나 (목표 아님)",
            f"이 편 {m['bite_share']:.0%} · 기준 {bb['bite_share']:.0%} ({', '.join(x[9:30] for x in bb['_from'])})")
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
    # 7) 쏟아내기 금지 — 숫자·전문용어가 한 문장에 몰리면 배경지식 없는 시청자는 따라가지 못함 (2026-12-09 사용자: "가장 흔한 AI 영상이
    #    주르르륵 정보 아무거나 뱉는 건데 … 이해시키는 그래픽으로", 연결 지도 편 "숫자랑 전문용어 와바바박"). glossary '있음'만 보던 G4 를 보완.
    #    기준값은 사용자 통과 편(chip-bottleneck: 한 문장 숫자 최대 6·용어 3개 문장 2곳)을 재서 그 근처로.
    dense = _density(sc_, (json.loads((path / '02_script' / 'hybrid.json').read_text(encoding='utf-8'))).get('glossary') or [])
    add("sentence-numbers", "MUST", not dense["many_nums"],
        f"한 문장에 숫자 {DENSE_NUMS}개 넘게 쏟지 않는다 — 숫자는 하나씩 그림(칸·막대·비교)으로 보이며 나눠 말하기, 나머지는 줄이기",
        dense["many_nums"][:4], "12-09 숫자·전문용어 와바바박 / 쏟아내기만")
    add("sentence-terms", "MUST", not dense["many_terms"],
        f"한 문장에 영문 용어·약어를 {DENSE_TERMS}개 이상 쏟지 않는다 — 뜻 먼저 한 문장, 용어는 하나씩",
        dense["many_terms"][:4], "12-09 숫자·전문용어 와바바박")
    add("term-clusters", "MUST", len(dense["cluster"]) <= CLUSTER_MAX,
        f"용어 {CLUSTER_CLUSTER}개 이상 든 문장이 편 전체에서 {CLUSTER_MAX}곳 이하 — 넘치면 시청자에게 쏟아내는 대본: 문장을 나누고 뜻 먼저, 그림으로",
        f"{len(dense['cluster'])}곳 {dense['cluster'][:4]}", "12-09 이해시키는 그래픽으로 설명")
    add("jargon-unexplained", "참고", not dense["unglossed"],
        "data/jargon.json 의 어려운 말이 glossary 에 없이 나옴 — 처음 나올 때 뜻 먼저(glossary 또는 바로 뒤 문장)",
        dense["unglossed"][:8], "")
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
