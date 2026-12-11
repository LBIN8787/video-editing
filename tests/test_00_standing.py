"""영구 검사(standing.py) — 사용자가 되풀이 지적한 것이 렌더 전에 멈추는지 (2026-12-11)."""
import json
from pathlib import Path

import pytest

from ytflow.stages import standing


def _proj(tmp_path, name="20261212-market-deep-x"):
    p = tmp_path / name
    (p / "01_research").mkdir(parents=True)
    (p / "02_script").mkdir()
    return p


def test_time_caps_flags_but_allows_폐지(tmp_path):
    p = _proj(tmp_path)
    (p / "01_research" / "factsheet.md").write_text("| 혹 탄 | CNBC | 방송사 원본(구간 20초 이내) |\n", encoding="utf-8")
    (p / "02_script" / "cuts_notes.md").write_text("- (12-11 정정) 위 '20초 제한'은 폐지됨\n", encoding="utf-8")
    hits = standing.time_caps(p)
    assert len(hits) == 1 and "factsheet.md:1" in hits[0]


def test_latest_axis_stops_when_old_speech_only(tmp_path):
    p = _proj(tmp_path)
    (p / "01_research" / "factsheet.md").write_text(
        "## 자료 지도\n| 2026-09-14 | CNBC 인터뷰 | x |\n| 2026-12-09 | 4분기 실적 콜 전사본 | y |\n| 2026-12-10 | 해설 영상 | z |\n", encoding="utf-8")
    spec = {"scenes": [{"id": 1, "type": "bite", "label": "CNBC · 2026.09.14 공개"}]}
    ok, why = standing.latest_axis(p, spec, {1: 30.0})
    assert not ok and "2026-12-09" in why
    spec["scenes"].append({"id": 2, "type": "bite", "label": "콜 · 2026.12.09"})
    ok, _ = standing.latest_axis(p, spec, {1: 30.0, 2: 90.0})
    assert ok


def test_d2_needs_user_record(tmp_path, monkeypatch):
    p = _proj(tmp_path)
    monkeypatch.setattr(standing.config, "ROOT", tmp_path)
    with pytest.raises(SystemExit):
        standing.require_d2(p)
    with pytest.raises(SystemExit):
        standing.record_approval(p, "D2", " ")           # 말 원문 없이는 기록하지 않음
    standing.record_approval(p, "D2", "대본 통과입니다")
    standing.require_d2(p)
