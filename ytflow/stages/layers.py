"""메인 레포 → 주제 레포 → 영상 한 편: 상황에 맞춰 편집을 채우는 층 (docs/33).

    python -m ytflow topics                 → 주제 레포마다 물려받은·바꾼·더한 상황 요약
    python -m ytflow edit-plan <프로젝트>    → 02_script/edit_plan.json·md (박자마다 상황 → 장면 종류·연출 기법)
                                             + 02_script/EDIT_CONTEXT.md (이 영상에 적용되는 규칙 묶음 — 에이전트가 먼저 읽음)

메인 = manual/ (원칙·작업 기준) + manual/situations.yaml (공통 상황) + styles/techniques.yaml (연출 기법)
주제 = topics/<brand>/topic.yaml — inherits: main, defaults(스타일 기본값 덮어쓰기), situations(add·override·drop)
영상 = projects/<이름> — edit.yaml 의 channel → channels/<id>/channel.yaml 의 brand → 주제
"""
from __future__ import annotations

import copy
import json
import re
from pathlib import Path

import yaml

from .. import config

ROOT = config.ROOT
MAIN_SIT = ROOT / "manual" / "situations.yaml"
TOPICS = ROOT / "topics"
TECH = ROOT / "styles" / "techniques.yaml"
TECH_STATUS = {"have": "있음", "partial": "비슷한 것 있음", "candidate": "후보", "hold": "보류"}

# 글씨 카드로 끝나는 설명 (2026-11-29 사용자: "단순 글씨카드에서 끝나는게 아니라 추가 설명이 있으면 좋은 장면은
# 3d그래픽이나 상황에 따라 모션그래픽 등을 추가") — manual/05 §0-10. 금지가 아니라 '다시 볼 곳' 표시.
TEXT_CARDS = {"card_type", "checklist", "bignum", "kinetic", "recap", "statecard"}
EXPLAIN_SITS = {"explain", "structure", "cause", "change", "ratio", "route"}
CARD_BOARDS = {"motionboard", "versus", "compare"}   # 카드는 남기고 아래 창에 3D 를 얹을 수 있는 장면
SETS_YAML = ROOT / "styles" / "3d-docu-motion" / "sets.yaml"


def _three_d(text: str) -> list[dict]:
    """대본이 3D 세트의 소재(context 낱말 둘 이상)와 맞고 샷 keywords 가 맞으면 → [{set, shot, hits}] (맞는 낱말 많은 순)."""
    try:
        sets = (yaml.safe_load(SETS_YAML.read_text(encoding="utf-8")) or {}).get("sets", {}) or {}
    except Exception:  # noqa: BLE001
        return []
    out = []
    for sid, st in sets.items():
        ctx = {k for k in (st.get("context") or []) if k and k in (text or "")}
        if len(ctx) < 2:   # 소재가 맞지 않으면 샷 낱말('지금은'·'앞으로')만으로 추천하지 않음
            continue
        for shot, x in (st.get("shots") or {}).items():
            hits = [k for k in (x.get("keywords") or []) if k and k in (text or "")]
            if hits:
                out.append({"set": sid, "shot": shot, "hits": hits})
    return sorted(out, key=lambda r: -len(r["hits"]))


def _lab_mark(set_id: str) -> str:
    """시각 연구소 목록의 상태 표시 (manual/15 §6) — 통과 ✅, 검수 대기 🟡, 그 밖 🧪."""
    try:
        reg = (yaml.safe_load((ROOT / "styles" / "lab" / "registry.yaml").read_text(encoding="utf-8")) or {}).get("items", {})
    except Exception:  # noqa: BLE001
        return ""
    for v in reg.values():
        if ((v.get("use") or {}).get("set")) == set_id:
            return {"approved": "✅", "user-review": "🟡"}.get(v.get("status"), "🧪")
    return ""


def card_gap(rec: dict, eff: dict) -> dict | None:
    """지금 장면이 글씨 카드이고, 박자가 설명할 거리(구조·원리·원인·변화·비율·이동)를 담고 있으면 → 더할 그림 후보."""
    if rec.get("type") in CARD_BOARDS:   # 카드 그림(설명 무대·비교)은 그대로 두고, 3D 세트가 맞으면 그 아래 창(inset3d) 후보
        if rec.get("inset3d"):
            return None
        d3 = _three_d(" ".join(b["say"] for b in rec.get("beats") or []))[:3]
        return {"because": ["structure"], "scenes": ["cutaway3d", "inset3d(실험)"], "three_d": d3, "inset": True} if d3 else None
    if rec.get("type") not in TEXT_CARDS:
        return None
    sits = [x for b in rec.get("beats") or [] for x in b["situations"]]
    why = [x for x in dict.fromkeys(sits) if x in EXPLAIN_SITS]
    if not why:
        return None
    text = " ".join(b["say"] for b in rec.get("beats") or [])
    scenes = []
    for sid in why:
        for t in (eff["situations"].get(sid) or {}).get("scenes") or []:
            if t not in TEXT_CARDS and t not in scenes:
                scenes.append(t)
    d3 = _three_d(text)[:3]
    if d3 and "cutaway3d" not in scenes:
        scenes.insert(0, "cutaway3d")
    return {"because": why, "scenes": scenes[:5], "three_d": d3}


def _y(p: Path) -> dict:
    try:
        return yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    except Exception:
        return {}


def main_situations() -> dict:
    return _y(MAIN_SIT).get("situations", {}) or {}


def techniques() -> dict:
    return _y(TECH).get("techniques", {}) or {}


def topic_ids() -> list[str]:
    return sorted(p.parent.name for p in TOPICS.glob("*/topic.yaml"))


def load_topic(tid: str) -> dict:
    return _y(TOPICS / tid / "topic.yaml")


def resolve(tid: str | None) -> dict:
    """메인 + 주제 → 이 주제의 유효 규칙. 상황마다 origin: main | override | add."""
    sits = {k: {**v, "id": k, "origin": "main"} for k, v in main_situations().items()}
    t = load_topic(tid) if tid else {}
    s = t.get("situations") or {}
    for k in s.get("drop") or []:
        sits.pop(k, None)
    for k, v in (s.get("override") or {}).items():
        if k in sits:
            base = copy.deepcopy(sits[k])
            base.update(v or {})
            base.update(origin="override", base_scenes=sits[k].get("scenes"), base_techniques=sits[k].get("techniques"))
            sits[k] = base
    for k, v in (s.get("add") or {}).items():
        sits[k] = {**(v or {}), "id": k, "origin": "add"}
    avoid_t = set(t.get("avoid_techniques") or [])
    tq = techniques()
    for v in sits.values():
        v["techniques_ok"] = [x for x in v.get("techniques") or [] if x not in avoid_t]
        v["techniques_blocked"] = [x for x in v.get("techniques") or [] if x in avoid_t]
        v["technique_status"] = {x: (tq.get(x) or {}).get("status", "?") for x in v.get("techniques") or []}
        v["_re"] = [re.compile(p) for p in v.get("signals") or []]
    return {"id": tid or "main", "name": t.get("name", "메인 (주제 없음)"), "topic": t, "situations": sits,
            "defaults": t.get("defaults") or {}, "avoid_techniques": sorted(avoid_t), "manual": t.get("manual") or [],
            "channels": t.get("channels") or [], "look": t.get("look", ""),
            "dropped": (s.get("drop") or []), "overridden": list((s.get("override") or {}).keys()),
            "added": list((s.get("add") or {}).keys())}


def brand_of(path: Path) -> str | None:
    ch = (_y(Path(path) / "edit.yaml")).get("channel")
    if not ch:
        return None
    b = _y(ROOT / "channels" / ch / "channel.yaml").get("brand")
    return b if b and (TOPICS / b / "topic.yaml").exists() else None


def detect(text: str, eff: dict) -> list[dict]:
    """한 박자 문장 → 상황 후보 (점수 높은 순). 주제가 더한 상황은 더 구체적이라 조금 더 쳐 줌."""
    out = []
    for k, v in eff["situations"].items():
        hits = [m.group(0) for r in v["_re"] for m in [r.search(text or "")] if m]
        if hits:
            score = len(hits) + (0.5 if v["origin"] == "add" else 0.25 if v["origin"] == "override" else 0)
            out.append({"id": k, "score": score, "hits": hits[:4]})
    return sorted(out, key=lambda x: -x["score"])


def _spec(path: Path) -> dict | None:
    f = Path(path) / "02_script" / "hybrid.json"
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        return None


def plan(path: Path, eff: dict | None = None) -> dict:
    path = Path(path)
    tid = brand_of(path)
    eff = eff or resolve(tid)
    spec = _spec(path) or {}
    rows, counts = [], {}
    for i, sc in enumerate(spec.get("scenes") or []):
        beats = sc.get("beats") or ([{"say": sc.get("say", "")}] if sc.get("say") else [])
        agg: dict[str, float] = {}
        brows = []
        for b in beats:
            say = b.get("say", "") or ""
            d = detect(say, eff)
            brows.append({"say": say[:160], "situations": [x["id"] for x in d[:2]], "hits": d[0]["hits"] if d else []})
            for x in d[:2]:
                agg[x["id"]] = agg.get(x["id"], 0) + x["score"]
        top = sorted(agg.items(), key=lambda kv: -kv[1])
        sid = top[0][0] if top else None
        s = eff["situations"].get(sid) if sid else None
        cur = sc.get("type")
        rec = {"scene": i + 1, "type": cur, "chapter": sc.get("chapter"), "situation": sid, "inset3d": bool(sc.get("inset3d")),
               "situation_name": s.get("name") if s else None, "origin": s.get("origin") if s else None,
               "also": [k for k, _ in top[1:3]], "beats": brows}
        if s:
            counts[sid] = counts.get(sid, 0) + 1
            rec.update(recommended_scenes=s.get("scenes") or [], type_fits=cur in (s.get("scenes") or []) or cur in ("chapter",),
                       techniques=[{"id": t, "status": s["technique_status"].get(t, "?")} for t in s["techniques_ok"]],
                       blocked=s["techniques_blocked"], avoid=s.get("avoid", ""), why=s.get("why", ""))
        gap = card_gap(rec, eff)
        if gap:
            rec["card_gap"] = gap
        rows.append(rec)
    matched = [r for r in rows if r["situation"]]
    return {"project": path.name, "topic": eff["id"], "topic_name": eff["name"], "scenes": rows,
            "coverage": round(len(matched) / len(rows), 2) if rows else 0,
            "fit": round(sum(1 for r in matched if r.get("type_fits")) / len(matched), 2) if matched else 0,
            "counts": dict(sorted(counts.items(), key=lambda kv: -kv[1])), "defaults": eff["defaults"],
            "card_gaps": sum(1 for r in rows if r.get("card_gap"))}


def context_md(eff: dict, p: dict | None = None) -> str:
    """이 영상(또는 주제)에 적용되는 규칙 묶음 — 맷 포콕식 '프로젝트마다 한 번 셋업한 CLAUDE.md' 역할."""
    from . import manualgraph as mg
    tq = techniques()
    L = [f"# 편집 맥락 — {p['project'] if p else eff['name']}", "",
         "> 자동 생성 (python -m ytflow edit-plan). 고치지 말고 메인(manual/·manual/situations.yaml·styles/techniques.yaml)이나 "
         f"주제 레포(topics/{eff['id']}/topic.yaml)를 고친 뒤 다시 만드세요.", "",
         f"**층:** 메인 → 주제 `{eff['id']}` ({eff['name']})" + (f" → 영상 `{p['project']}`" if p else ""), ""]
    L += ["## 1. 메인에서 물려받는 것 (모든 영상)",
          "- 영구 원칙 = `manual/README.md` §3 (진짜 금지) · 규칙의 네 층 = §3-1 (스타일 기본값·실험 기록은 금지 아님)",
          "- 작업 절차 8단계 + check 게이트 G0~G8 = `manual/README.md` §2, `manual/06-checklist.md`",
          "- 인트로 없음·미주일기 문법·길이는 종류·대본이 정함 = README §2-1·§2-3·§2-4 · 말하는 것이 화면에 생긴다 (작업 기준)", ""]
    try:
        g = mg.build()
        bans = [b for b in g["bans"] if b.get("tier") == "principle"]
        L += ["### 영구 원칙 (요약)"] + [f"- {b['text'][:110]}" for b in bans if b.get("absolute")][:7] + [""]
    except Exception:
        pass
    L += [f"## 2. 주제 `{eff['id']}` 가 바꾸는 것", f"- 매뉴얼: {', '.join(eff['manual']) or '-'} · 화면 개성: {eff['look'] or '-'}",
          "- 스타일 기본값 (금지 아님): " + (", ".join(f"`{k}: {v}`" for k, v in eff["defaults"].items()) or "-"),
          f"- 이 주제에서 기본으로 쓰지 않는 기법: {', '.join(eff['avoid_techniques']) or '-'}",
          f"- 더한 상황: {', '.join(eff['added']) or '-'} · 바꾼 상황: {', '.join(eff['overridden']) or '-'} · 뺀 상황: {', '.join(eff['dropped']) or '-'}", ""]
    L += ["## 3. 상황 → 화면 (이 주제의 유효 표)", "| 상황 | 출처 | 1순위 → 2순위 장면 | 연출 기법 (상태) | 피할 것 |", "|---|---|---|---|---|"]
    for k, s in eff["situations"].items():
        tech = ", ".join(f"{t}({TECH_STATUS.get((tq.get(t) or {}).get('status'), '?')})" for t in s["techniques_ok"]) or "-"
        o = {"main": "메인", "override": "주제가 바꿈", "add": "주제가 더함"}[s["origin"]]
        L.append(f"| {s.get('name', k)} | {o} | {' → '.join(s.get('scenes') or [])} | {tech} | {s.get('avoid', '')} |")
    if p:
        L += ["", f"## 4. 이 영상에서 찾은 상황 (장면 {len(p['scenes'])}개 · 상황을 찾은 장면 {int(p['coverage'] * 100)}% · 지금 장면 종류가 추천과 맞는 비율 {int(p['fit'] * 100)}%)",
              "", "| 장면 | 지금 | 상황 | 추천 장면 | 기법 |", "|---|---|---|---|---|"]
        for r in p["scenes"]:
            if not r["situation"]:
                L.append(f"| {r['scene']} | {r['type']} | (못 찾음) | | |")
                continue
            mark = "" if r.get("type_fits") else " ⚠"
            L.append(f"| {r['scene']} | {r['type']}{mark} | {r['situation_name']} | {' → '.join(r['recommended_scenes'])} | "
                     + ", ".join(f"{t['id']}({TECH_STATUS.get(t['status'], '?')})" for t in r["techniques"]) + " |")
        L += ["", "⚠ = 지금 장면 종류가 상황의 추천 목록에 없음 — 틀린 게 아니라 다시 볼 곳. 기법이 '후보'면 아직 렌더러에 없음."]
        gaps = [r for r in p["scenes"] if r.get("card_gap")]
        L += ["", f"## 5. 글씨 카드로 끝나는 설명 — 그림을 더할 곳 ({len(gaps)}곳, manual/05 §0-10)", ""]
        if not gaps:
            L.append("없음 — 설명 박자가 모두 그림·모션그래픽·자료 화면으로 채워져 있음.")
        else:
            L += ["글씨 카드(체크리스트·큰 숫자·키네틱 등)인데 대본이 구조·원리·원인·변화를 설명하는 장면입니다. "
                  "카드를 지우라는 뜻이 아니라, 카드 앞이나 뒤에 **그 설명을 보여 주는 장면을 하나 더할지** 판단할 곳입니다. "
                  "더하지 않으면 그 이유를 DIRECTION_LOG 에 한 줄 남깁니다.", "",
                  "| 장면 | 지금 | 설명 거리 | 더할 장면 후보 | 3D 세트 샷 (맞은 낱말) |", "|---|---|---|---|---|"]
            names = {k: (eff["situations"].get(k) or {}).get("name", k) for r in gaps for k in r["card_gap"]["because"]}
            for r in gaps:
                g = r["card_gap"]
                d3 = "; ".join(f"{_lab_mark(x['set'])}`{x['set']}:{x['shot']}` ({', '.join(x['hits'])})" for x in g["three_d"]) or "-"
                L.append(f"| {r['scene']} | {r['type']} | {', '.join(names[k] for k in g['because'])} | "
                         f"{' · '.join(g['scenes']) or '-'} | {d3} |")
            L += ["", "고르는 법 — 구조·공간·안쪽(무엇이 어디에 있고 어떻게 이어지나) → `cutaway3d` (세트·샷: `python -m ytflow cutaway3d list`) · "
                  "돈·물건이 도는 원리 → `mechanism` · 값 사이 차이·몫·이후 누적 → `spread`·`share`·`afterline` · "
                  "말에 맞춰 생기는 사물 → `motionboard` · 원인→결과 → `map_causal`. (실험) 카드를 남기고 그 아래 창에 3D → 박자 `shot3d` + 장면 `inset3d` — 기준 아님, 쓰면 D3 에서 따로 판정.",
                  "",
                  "🟡 = 사용자 검수 전 템플릿(쓰면 이 영상 D3 에서 함께 판정) · ✅ = 통과. **맞는 템플릿이 없으면** 억지로 끼우지 말고 "
                  "`python -m ytflow vislab new <id> --need \"…\" --type <structure|flow|process|scale|change|mechanism|place>` "
                  "→ 레퍼런스 조사·프레임 분해·제작·1차 검수 → 사용자 통과 뒤 목록에 (manual/15). 지금 목록: `python -m ytflow vislab list`."]
    return "\n".join(L) + "\n"


def write_plan(path: Path) -> Path:
    path = Path(path)
    p = plan(path)
    eff = resolve(p["topic"] if p["topic"] != "main" else None)
    d = path / "02_script"
    d.mkdir(parents=True, exist_ok=True)
    md = context_md(eff, p)
    visual_guide = "[표현 방식과 인포그래픽 레퍼런스](../../../manual/12-visual-storytelling.md)"
    guide = "[대본별 화풍과 움직임](../../../docs/42-script-to-motion.md)"
    pinned = d / "motion_edition.json"
    if pinned.is_file():
        edition = json.loads(pinned.read_text(encoding="utf-8-sig"))
        p["visual_handoff"] = {"source": pinned.name, "style": edition["style"], "shots": len(edition["shots"])}
        handoff = (f"**이 편의 연출 판본** · {edition['style']} · [발화별 실제 장면표]({pinned.name})\n\n"
                   f"해당 장면표의 순서·원화·동작을 기본 제작 명령으로 재생한다. 아래 자동 추천은 기획 참고 자료다. {guide} · {visual_guide}")
    elif p["topic"] == "issues":
        handoff = (f"**S5 장면 기획** · {visual_guide}를 참고한다. 기존 스페인독감 편처럼 실제 사진·영상·지면으로 "
                   "사건을 확인하고, 지도·연표·인포그래픽으로 관계를 설명한다. 장면표에 대사, 확인할 근거, "
                   "출처, 자료에서 지목할 부분과 보여 줄 시간을 기록한다.")
    else:
        handoff = (f"**S5 연출 선택** · {visual_guide}로 장면의 표현 방식을 고른다. 행동 중심 장면은 {guide}에 따라 "
                   "시작 상태, 변화가 일어나는 말, 도착 상태와 다음 컷의 첫 자세를 기록한다. "
                   "D3에는 이 장면들이 이어지는 동영상과 화풍 승인 범위를 함께 제시한다.")
    first, _, rest = md.partition("\n")
    md = f"{first}\n\n{handoff}\n\n{rest}"
    (d / "edit_plan.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
    (d / "EDIT_CONTEXT.md").write_text(md, encoding="utf-8")
    (d / "edit_plan.md").write_text(md.split("## 4.", 1)[-1].join(["## 4.", ""]) if "## 4." in md else md, encoding="utf-8")
    print(f"[edit-plan] {path.name} · 주제 {p['topic']} · 장면 {len(p['scenes'])} · 상황 찾음 {int(p['coverage'] * 100)}% · "
          f"장면 종류 맞음 {int(p['fit'] * 100)}% → 02_script/EDIT_CONTEXT.md, edit_plan.json")
    return d / "EDIT_CONTEXT.md"


def corpus(limit_examples: int = 3) -> dict:
    """모든 영상에 상황 찾기를 돌려, 주제마다 상황이 얼마나·어떤 문장에서 나왔나 (그래프용)."""
    out: dict = {}
    for pdir in sorted((ROOT / "projects").iterdir()):
        if not (pdir / "02_script" / "hybrid.json").exists():
            continue
        tid = brand_of(pdir)
        if not tid:
            continue
        try:
            p = plan(pdir)
        except Exception:
            continue
        t = out.setdefault(tid, {"projects": [], "situations": {}})
        t["projects"].append({"project": pdir.name, "scenes": len(p["scenes"]), "coverage": p["coverage"], "fit": p["fit"],
                              "rows": [{"s": r["scene"], "type": r["type"], "sit": r["situation"], "fit": bool(r.get("type_fits")),
                                        "rec": (r.get("recommended_scenes") or [])[:3],
                                        "say": (r["beats"][0]["say"] if r["beats"] else "")[:90]} for r in p["scenes"]]})
        for r in p["scenes"]:
            if not r["situation"]:
                continue
            s = t["situations"].setdefault(r["situation"], {"count": 0, "fit": 0, "examples": []})
            s["count"] += 1
            s["fit"] += 1 if r.get("type_fits") else 0
            if len(s["examples"]) < limit_examples:
                say = next((b["say"] for b in r["beats"] if r["situation"] in b["situations"]), "")
                s["examples"].append({"project": pdir.name, "scene": r["scene"], "type": r["type"], "say": say[:120],
                                      "fit": bool(r.get("type_fits"))})
    return out


def listing() -> str:
    L = []
    for tid in topic_ids():
        e = resolve(tid)
        L.append(f"{tid:10s} {e['name']} — 상황 {len(e['situations'])} (메인 {sum(1 for s in e['situations'].values() if s['origin'] == 'main')} · "
                 f"바꿈 {len(e['overridden'])} · 더함 {len(e['added'])} · 뺌 {len(e['dropped'])}) · 기본값 {e['defaults']}")
    return "\n".join(L)
