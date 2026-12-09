"""영상 디자인 잠금 — 시장 채널 새 편은 '사용자가 가장 최근에 통과시킨 편'의 디자인으로 고정한다.

2026-12-09 사용자: "디자인 선택지 많게 하지말고 일단은 고정해줘 나중에 그 선택지들은 내가 다른 선택지를 고르고 싶을 때
영상스타일 바꾸고 싶을 때만 사용햐" · "왜 자꾸 사건파일 이딴거쓰죠? 장면 넘어갈때마다 사용하는 기본 디자인 있잖아요 그걸로
고정하세요 매번 바꾸지말고" · "매 영상 다르게 나오는데 썸네일부터 시작해서 영상 전부다 템플릿 디자인 고정시키세여" ·
"왜 예전영상이나 이상한영상 멋대로 기준삼는데 최신 기준으로 해야할거아냐 내가 통과시킨것만"

기준 편은 사람이 손으로 적은 목록이 아니라 통과 기록에서 자동으로 정해진다 (latest_passed):
  manual/reviews.md 의 '통과' 행 · proposals/manual/*.md 의 `kind: review` '통과' · 프로젝트 state.json 의 reviewed.result=pass
  → 시장 편(hybrid.json 있는 …-market-…) 중 날짜가 가장 늦은 것. 그 편이나 같은 날 이후에 '기각'이 기록된 편은 제외.

잠금이 막는 것 (모두 check G5·G6 MUST → hybrid 렌더·preflight·yt-publish 가 멈춤):
  1. 장면 종류: 기준 편이 쓴 종류 + DESIGN.md §3 표의 종류(STANDARD_TYPES) 밖은 못 씀
  2. 장 표지: 모든 chapter 가 look: photo + bg_src (코르크판 board·chalk·dash·window·tint 금지)
  3. 썸네일: package.thumbnails 가 있으면 layout 이 person 뿐 (versus·board·punch·trend·composite 금지),
     완성 뒤에는 02_script/make_thumbs.py (한 사람 사진 + 그 사람의 주장 한 줄)
  4. 시작 틀: manual/templates/market-analysis.hybrid.json 의 최상위 항목을 그대로 가진 hybrid.json
  5. 자료 부족: 장 표지 사진·원본 발언 클립이 footage 에 없으면 다른 디자인으로 메우지 말고 멈춤
     ('자료 부족: 사용자 PC 에서 clip-fetch 필요' → 05_edit/design_lock.md · REPORT.md)

푸는 법 — 사용자가 스타일을 바꾸고 싶다고 말한 때만, 에이전트가 스스로는 못 씀:
  edit.yaml:  design_override: {style: "<고를 선택지>", user_said: "<사용자 원문>", date: "YYYY-MM-DD"}
  셋 중 하나라도 비면 잠금 그대로. 풀려도 preflight·checklist 에 '잠금 해제됨 + 원문'이 남아 사용자가 본다.
  디자인을 바꾸자는 에이전트 판단은 `python -m ytflow manual-propose "내용"` 으로 제안만.

    python -m ytflow design-lock [프로젝트]     # 기준 편 + (프로젝트가 있으면) 잠금 점검 결과
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "manual" / "templates" / "market-analysis.hybrid.json"

# DESIGN.md §3 장면 사전 표의 종류 — 기준 편이 안 쓴 날도 쓸 수 있는 '기본 틀'의 어휘
STANDARD_TYPES = {"bite", "zoomshot", "footage", "chart", "motionboard", "mechanism", "cutaway3d",
                  "checklist", "compare", "bars", "versus", "chapter", "outro"}
LOCKED_LOOK = "photo"
LOCKED_THUMB_LAYOUTS = {"person"}


def _load(p: Path):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return None


def _norm_date(s: str) -> str:
    d = re.sub(r"\D", "", s or "")[:8]
    return f"{d[:4]}-{d[4:6]}-{d[6:8]}" if len(d) == 8 else ""


def _records() -> list[tuple[str, str, bool, str]]:
    """(날짜, 프로젝트, 통과여부, 출처) — 저장소가 남기는 사용자 검토 신호를 모두 모음."""
    out: list[tuple[str, str, bool, str]] = []
    rv = ROOT / "manual" / "reviews.md"
    if rv.exists():
        for line in rv.read_text(encoding="utf-8").splitlines():
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) >= 4 and re.match(r"\d{4}-\d{2}-\d{2}$", c[0]) and c[3] in ("통과", "기각"):
                out.append((c[0], c[1], c[3] == "통과", "reviews.md"))
    pd = ROOT / "proposals" / "manual"
    for f in sorted(pd.glob("*.md")) if pd.exists() else []:
        t = f.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
        if not m:
            continue
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except Exception:  # noqa: BLE001
            continue
        body = m.group(2).strip()
        if fm.get("kind") != "review" or not fm.get("project"):
            continue
        res = "통과" if body.startswith(("통과", "합격")) or "합격입니다" in body[:40] else ("기각" if body.startswith(("기각", "불합격")) else "")
        if not res:
            continue
        d = _norm_date(str(fm.get("date") or "")) or _norm_date(f.name)
        out.append((d, Path(str(fm["project"])).name, res == "통과", "proposals/" + f.name))
    for st in (ROOT / "projects").glob("*/state.json"):
        d = _load(st) or {}
        rvd = d.get("reviewed") or {}
        if rvd.get("result") == "pass" and rvd.get("date"):
            out.append((str(rvd["date"])[:10], st.parent.name, True, "state.json"))
    return out


def latest_passed() -> str | None:
    """가장 최근에 사용자가 통과시킨 시장 편. 기각된 편·그 뒤 기각이 있는 편은 제외."""
    recs = _records()
    rejected = {n for _, n, ok, _ in recs if not ok}
    best: tuple[str, str] | None = None
    for d, n, ok, _src in recs:
        if not ok or "-market-" not in n or n in rejected:
            continue
        if not (ROOT / "projects" / n / "02_script" / "hybrid.json").exists():
            continue
        if best is None or (d, n) > best:
            best = (d, n)
    return best[1] if best else None


def reference() -> dict:
    """기준 편에서 뽑은 고정 틀 (장면 종류·장 표지 look·썸네일 방식)."""
    name = latest_passed()
    if not name:
        return {"name": None, "types": set(STANDARD_TYPES), "looks": {LOCKED_LOOK}, "thumb": "person"}
    spec = _load(ROOT / "projects" / name / "02_script" / "hybrid.json") or {}
    sc = spec.get("scenes") or []
    types = {s.get("type") for s in sc if s.get("type")}
    looks = {s.get("look") for s in sc if s.get("type") == "chapter" and s.get("look")}
    tp = ROOT / "projects" / name / "02_script" / "make_thumbs.py"
    return {"name": name, "types": types | STANDARD_TYPES, "ref_types": sorted(types), "looks": looks or {LOCKED_LOOK},
            "thumb": "person" if tp.exists() or not (spec.get("package") or {}).get("thumbnails") else "package",
            "scenes": len(sc)}


def override(path: Path) -> dict | None:
    """edit.yaml 의 design_override — style·user_said·date 가 모두 채워진 때만 유효."""
    try:
        ed = yaml.safe_load((path / "edit.yaml").read_text(encoding="utf-8")) or {}
    except Exception:  # noqa: BLE001
        return None
    o = ed.get("design_override")
    if not isinstance(o, dict):
        return None
    if str(o.get("style") or "").strip() and len(str(o.get("user_said") or "").strip()) >= 6 and str(o.get("date") or "").strip():
        return {"style": str(o["style"]), "user_said": str(o["user_said"]), "date": str(o["date"])}
    return None


def applies(path: Path, brand: str) -> bool:
    return brand == "market"


def audit(path: Path, final: bool = False) -> dict:
    """잠금 점검. rows: [{id, ok, rule, detail}], missing: 자료 부족 목록, override: 해제 정보."""
    ref = reference()
    spec = _load(path / "02_script" / "hybrid.json") or {}
    sc = spec.get("scenes") or []
    foot = spec.get("footage") or {}
    ov = override(path)
    rows: list[dict] = []

    def add(i, ok, rule, detail):
        rows.append({"id": i, "ok": bool(ok), "rule": rule, "detail": detail})

    extra = sorted({s.get("type") for s in sc if s.get("type") and s.get("type") not in ref["types"]})
    add("lock-scene-types", not extra,
        f"장면 종류는 기준 편({ref['name']})·DESIGN.md §3 표 안에서만 — 다른 종류는 사용자가 스타일 변경을 말한 때만 (design_override)",
        f"기준 밖 {extra}")
    chs = [s for s in sc if s.get("type") == "chapter"]
    bad_look = [str(s.get("id") or s.get("title") or "?")[:20] + f":{s.get('look') or '없음'}" for s in chs if s.get("look") != LOCKED_LOOK or s.get("bg") not in (None, "photo")]
    add("lock-chapter-photo", not bad_look,
        "장 표지는 전부 사진(look: photo, bg_src = 그 장 첫 발언 클립) — board(사건 파일 코르크판)·chalk·dash·window·tint 는 잠금",
        f"사진 아님 {bad_look[:6]}")
    th = (spec.get("package") or {}).get("thumbnails") or []
    bad_th = [f"{t.get('id')}:{t.get('layout') or 'photo'}" for t in th if (t.get("layout") or "photo") not in LOCKED_THUMB_LAYOUTS]
    add("lock-thumb-layout", not bad_th,
        "썸네일은 한 사람 사진 + 그 사람의 주장 한 줄(02_script/make_thumbs.py 방식, layout person) — versus·board·punch·trend·composite 는 잠금",
        f"다른 배치 {bad_th}")
    tkeys = [k for k in (_load(TEMPLATE) or {}) if not k.startswith("_")]
    miss_k = [k for k in tkeys if k not in spec and k != "template"]
    add("lock-start-template", not miss_k or spec.get("template") == "market-analysis.hybrid.json",
        "시작 틀 manual/templates/market-analysis.hybrid.json 을 복사해 시작 (최상위 항목 그대로, 또는 \"template\" 표시)",
        f"빠진 최상위 항목 {miss_k}")

    # 자료 부족 — 다른 디자인으로 메우지 않고 멈춤
    fk = set(foot) if isinstance(foot, (dict, list)) else set()
    if isinstance(foot, list):
        fk = {f.get("id") or f.get("key") for f in foot if isinstance(f, dict)}
    miss = []
    for s in chs:
        if s.get("look") == LOCKED_LOOK and s.get("bg_src") not in fk:
            miss.append(f"장 표지 '{(s.get('title') or '')[:16]}' 사진 {s.get('bg_src')!r} 이 footage 에 없음")
    for s in sc:
        if s.get("type") == "bite" and (s.get("clip") or {}).get("src") not in fk:
            miss.append(f"bite {s.get('id')} 클립 {(s.get('clip') or {}).get('src')!r} 이 footage 에 없음")
    if final:
        thumbs = list((path / "04_assets" / "thumb").glob("*")) if (path / "04_assets" / "thumb").exists() else []
        if not (path / "02_script" / "make_thumbs.py").exists():
            add("lock-thumb-script", False, "완성 뒤 썸네일은 02_script/make_thumbs.py (직전 통과 편 것을 복사해 사진·문구만)", "make_thumbs.py 없음")
        if not any(f.suffix.lower() in (".jpg", ".jpeg", ".png") for f in thumbs):
            miss.append("썸네일 인물 사진 — 04_assets/thumb/ 에 없음")
    add("lock-material", not miss,
        "자료 부족이면 멈춤 — 인물 사진·인터뷰 클립이 없다고 다른 디자인(board 표지·versus 썸네일)으로 메우지 않음. "
        "'자료 부족: 사용자 PC 에서 clip-fetch 필요' 로 보고, 접근 차단은 우회하지 않고 임시 화면",
        f"자료 부족 {miss[:6]}")
    return {"reference": ref["name"], "rows": rows, "missing": miss, "override": ov,
            "fail": [r["id"] for r in rows if not r["ok"]]}


def apply_to_report(R, path: Path, brand: str, stage: str) -> None:
    """checklist.Report 에 잠금 점검 행을 붙임. 시장 편만. 풀린 편은 '해제됨 + 원문' 만 남김."""
    if not applies(path, brand):
        return
    a = audit(path, final=(stage == "G7"))
    if a["override"]:
        o = a["override"]
        R.add("G5", "참고", f"디자인 잠금 해제됨 — 사용자 요청 '{o['style']}' ({o['date']})", True, f"사용자 원문: {o['user_said'][:100]}")
        return
    for r in a["rows"]:
        gate = "G6" if r["id"].startswith("lock-thumb") else "G5"
        R.add(gate, "MUST", "디자인 잠금: " + r["rule"], r["ok"], r["detail"])
    write_report(path, a)


def write_report(path: Path, a: dict) -> None:
    out = path / "05_edit"
    out.mkdir(parents=True, exist_ok=True)
    L = [f"# 디자인 잠금 — 기준 편 {a['reference']}", ""]
    L += [f"- {'✅' if r['ok'] else '❌'} {r['rule']} — {r['detail']}" for r in a["rows"]]
    (out / "design_lock.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    rp = path / "REPORT.md"
    if a["missing"]:
        block = "\n## 자료 부족 (디자인 잠금)\n\n" + "\n".join(f"- {m}" for m in a["missing"]) + \
                "\n\n**자료 부족: 사용자 PC 에서 clip-fetch 필요** — 다른 디자인으로 메우지 말고 임시 화면을 두세요(사이트 접근 차단 우회 금지).\n"
        s = rp.read_text(encoding="utf-8") if rp.exists() else ""
        s = re.sub(r"\n## 자료 부족 \(디자인 잠금\).*?(?=\n## |\Z)", "", s, flags=re.S)
        rp.write_text(s.rstrip("\n") + "\n" + block, encoding="utf-8")


def preflight_check(project_path: Path) -> dict:
    """preflight 한 항목 — 시장 편 잠금 (완성 기준)."""
    from . import checklist
    brand = checklist._brand(project_path)[0]
    if not applies(project_path, brand):
        return {"pass": True, "note": "시장 채널 아님 — 잠금 해당 없음"}
    a = audit(project_path, final=True)
    if a["override"]:
        return {"pass": True, "override": a["override"], "note": "잠금 해제됨(사용자 요청) — 사용자에게 알릴 것"}
    write_report(project_path, a)
    return {"pass": not a["fail"], "fail": a["fail"], "missing": a["missing"][:6], "reference": a["reference"],
            "note": "05_edit/design_lock.md. 기준 편 디자인으로 고치거나 자료를 준비. 사용자가 스타일 변경을 말했을 때만 edit.yaml design_override"}


def main(project: str | None = None) -> None:
    ref = reference()
    print(f"[design-lock] 기준 편(사용자 통과 중 가장 최근): {ref['name']}")
    print(f"  장면 종류: 기준 편 {ref.get('ref_types')} + 기본 어휘 → {sorted(ref['types'])}")
    print(f"  장 표지 look: {sorted(ref['looks'])} · 썸네일: {ref['thumb']}")
    if project:
        p = Path(project) if Path(project).exists() else ROOT / "projects" / project
        a = audit(p, final=(p / "05_edit" / "final.mp4").exists())
        if a["override"]:
            print(f"  잠금 해제됨: {a['override']}")
        for r in a["rows"]:
            print(f"  {'✅' if r['ok'] else '❌'} {r['id']}: {r['detail']}")
