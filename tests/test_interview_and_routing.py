"""No live model calls, media rendering, or network access."""
import json

import pytest

from ytflow import llm
from ytflow.stages import guards


@pytest.mark.parametrize("seconds,clip", [(900, 160), (599, 300), (900, 450)])
def test_interview_share_is_diagnostic(tmp_path, seconds, clip, monkeypatch):
    monkeypatch.setattr(guards, "baseline", lambda _: {})
    monkeypatch.setattr(guards, "reference_episode", lambda: None)
    script, edit = tmp_path / "02_script", tmp_path / "05_edit"
    script.mkdir()
    edit.mkdir()
    spec = {"scenes": [{"type": "chapter", "id": "intro"}, {"type": "bite", "id": "answer"},
                       {"type": "explain", "id": "analysis"}]}
    timeline = [{"scene": 1, "dur": 5}, {"scene": 2, "dur": clip}, {"scene": 3, "dur": seconds - clip - 5}]
    (edit / "hybrid_timeline.json").write_text(json.dumps(timeline), encoding="utf-8")
    path = script / "hybrid.json"
    path.write_text(json.dumps(spec), encoding="utf-8")
    score = guards.scorecard(tmp_path)
    assert score["measure"]["bite_share"] == pytest.approx(clip / seconds, abs=0.001)
    assert not any("bite-share" in row["id"] for row in score["rows"])
    assert not any(r["id"] in ("runtime-min", "structure-same-as-passed") for r in score["rows"])  # 12-17 폐지
    assert "bite-each-chapter" not in score["must_fail"]
    assert {"latest-axis", "no-speech-cap"} <= {r["id"] for r in score["rows"] if r["level"] == "MUST"}
    spec["scenes"][1]["type"] = "explain"
    path.write_text(json.dumps(spec), encoding="utf-8")
    assert "bite-each-chapter" in guards.scorecard(tmp_path)["must_fail"]


def test_pipeline_model_resolution():
    expected = {"openai": ("gpt-6.3-astra", "gpt-6.2-sol", "gpt-6-luna"),
                "anthropic": ("claude-fable-5-2", "claude-opus-5-5", "claude-sonnet-5-5")}
    for task, tier in [("hardest", 0), ("orchestration", 0), ("final_review", 0),
                       ("script", 1), ("review", 1), ("", 1), ("transcription", 2), ("render", 2)]:
        token = llm._TASK.set(task)
        try:
            for provider, models in expected.items():
                assert llm._role(provider)["model"] == models[tier]
        finally:
            llm._TASK.reset(token)
