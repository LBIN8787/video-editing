"""화면이 DESIGN.md 와 다르면 렌더 전에 멈춘다 — ytflow/stages/design_lock.py, 성적표 design-lock(MUST)
2026-12-12 사용자: 「기존영상과 디자인부터 다른데… 챕터별 디자인·그래픽도 다르고」"""
import copy
import json
from pathlib import Path

from ytflow.stages import design_lock, guards   # 다른 테스트가 ytflow.stages 를 빈 모듈로 바꾸기 전에 불러 둠 (test_00_)

ROOT = Path(__file__).resolve().parent.parent
TPL = json.loads((ROOT / "manual" / "templates" / "market-analysis.hybrid.json").read_text(encoding="utf-8"))


def _scene(t):
    return next(s for s in TPL["scenes"] if s["type"] == t)


def test_start_template_passes():
    assert design_lock.problems(TPL) == []


def test_types_come_from_design_table():
    types = design_lock.allowed_types()
    assert {"bite", "zoomshot", "motionboard", "mechanism", "checklist", "compare", "bars",
            "versus", "chapter", "outro"} <= types
    assert "kinetic" not in types and "title" not in types


def test_unknown_type_blocks_unless_user_exception(tmp_path):
    spec = copy.deepcopy(TPL)
    spec["scenes"].append({"id": 99, "type": "kinetic", "beats": []})
    assert any("kinetic" in p for p in design_lock.problems(spec))
    (tmp_path / "02_script").mkdir()
    (tmp_path / "02_script" / "design_exceptions.md").write_text('- type: kinetic — "사용자 말"\n', encoding="utf-8")
    assert not any("kinetic" in p for p in design_lock.problems(spec, tmp_path))


def test_hex_color_and_style_keys_block():
    spec = copy.deepcopy(TPL)
    mb = _scene("motionboard")
    i = spec["scenes"].index(mb)
    spec["scenes"][i]["els"] = {"x": {"kind": "card", "color": "#D9AE57"}}
    spec["scenes"][i]["style"] = {"font": "Malgun Gothic"}
    probs = design_lock.problems(spec)
    assert any("색 코드" in p for p in probs) and any("스타일" in p for p in probs)


def test_skin_only_dark_doc_on_summary_boards():
    spec = copy.deepcopy(TPL)
    for s in spec["scenes"]:
        if s["type"] == "checklist":
            s["skin"] = "slate"
        if s["type"] == "bite":
            s["skin"] = "dark-doc"
    probs = design_lock.problems(spec)
    assert any("checklist" in p and "skin" in p for p in probs)
    assert any("bite" in p and "정리 판" in p for p in probs)


def test_chapter_must_be_photo_with_bg_src():
    spec = copy.deepcopy(TPL)
    for s in spec["scenes"]:
        if s["type"] == "chapter":
            s["look"] = "type"
            s.pop("bg_src", None)
    assert any("장 표지" in p for p in design_lock.problems(spec))


def test_outro_and_zoom_fixed():
    spec = copy.deepcopy(TPL)
    spec["zoom"] = "beat"
    for s in spec["scenes"]:
        if s["type"] == "outro":
            s["pics"] = ["x.png"]
    probs = design_lock.problems(spec)
    assert any("zoom" in p for p in probs) and any("끝 화면" in p for p in probs)


def test_scorecard_has_design_lock_must_row(tmp_path):
    (tmp_path / "02_script").mkdir()
    spec = copy.deepcopy(TPL)
    spec["scenes"].append({"id": 99, "type": "kinetic", "beats": []})
    (tmp_path / "02_script" / "hybrid.json").write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
    sc = guards.scorecard(tmp_path)
    row = next(r for r in sc["rows"] if r["id"] == "design-lock")
    assert row["level"] == "MUST" and not row["ok"] and "design-lock" in sc["must_fail"]
    assert not any(r["id"] == "bite-share-low" for r in sc["rows"])   # 12-12 사용자가 지운 50% 조건
