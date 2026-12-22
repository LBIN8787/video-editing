"""시장 작업 모델 정책 테스트 — 모델·API 호출 없음 (subprocess·claude 는 가짜)."""
import importlib.util
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parents[1] / "scripts" / "local_routine.py"
spec = importlib.util.spec_from_file_location("local_routine", SRC)
lr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lr)

light = lr.model_for("collect")
main = lr.model_for("make")
frontier = lr.model_for("final_review")

HANDOFF = Path("handoff/x-opus-review.md")
DAILY = [{"name": "collect", "prompt": "a.md"}, {"name": "judge", "prompt": "b.md", "model": "claude-opus-5-5"},
         {"name": "make", "prompt": "c.md"}, {"name": "review", "prompt": "d.md", "model": "claude-fable-5-2"}]


def test_daily_models_review_by_opus_5_6():
    out = lr.market_steps("market-daily", DAILY, HANDOFF)
    assert [s["name"] for s in out] == ["collect", "judge", "make", "review_opus", "review"]
    assert [s["model"] for s in out] == [light, frontier, main, frontier, frontier]
    assert frontier == "claude-opus-5-6" and not any("fable" in s["model"] for s in out)


def test_deep_watch_and_other_jobs():
    dw = lr.market_steps("market-deep-watch", [s for s in DAILY if s["name"] in ("make", "review")], HANDOFF)
    assert [s["model"] for s in dw] == [main, frontier, frontier]
    other = [{"name": "x", "prompt": "p.md", "model": "claude-fable-5-2"}]
    assert lr.market_steps("curiosity", other, HANDOFF) is other   # 다른 작업은 그대로


def test_prompts(tmp_path):
    (tmp_path / "d.md").write_text("원문 지시문", encoding="utf-8")
    out = lr.market_steps("market-daily", DAILY, tmp_path / "h.md")
    opus = lr.step_prompt(out[3], tmp_path)
    assert "업로드·예약·공개" in opus and str(tmp_path / "h.md") in opus
    final = lr.step_prompt(out[4], tmp_path)
    assert final.index("모델 정책") < final.index("원문 지시문") < final.index("최종 검수 보강")
    assert "되풀이하지 않고" in final and "자동 승인 금지" in final


def test_fail_closed(monkeypatch):
    monkeypatch.setattr(lr, "find_claude", lambda: None)
    monkeypatch.setattr(lr.shutil, "which", lambda n: "/bin/codex")   # codex 가 있어도 쓰지 않음
    with pytest.raises(RuntimeError):
        lr.agent_cmd(Path("."), {}, None, light, strict=True)
    monkeypatch.setattr(lr, "find_claude", lambda: "claude")
    monkeypatch.setattr(lr, "claude_ready", lambda e, env: False)
    with pytest.raises(RuntimeError):
        lr.agent_cmd(Path("."), {}, None, main, strict=True)
    monkeypatch.setattr(lr, "claude_ready", lambda e, env: True)
    cmd, who = lr.agent_cmd(Path("."), {}, None, frontier, strict=True)
    assert cmd[-2:] == ["--model", frontier]

    assert "bypassPermissions" not in cmd


def test_general_vs_orchestration(monkeypatch):
    assert (light, main, frontier) == ("claude-sonnet-5-6", "claude-opus-5-6", "claude-opus-5-6")
    assert lr.model_for("unknown") == lr.model_for("script") == main
    assert lr.model_for("review") == lr.model_for("judge") == lr.model_for("orchestration") == lr.model_for("hardest") == frontier
    assert lr.model_for("simple") == light
    monkeypatch.setattr(lr, "find_claude", lambda: None)
    monkeypatch.setattr(lr.shutil, "which", lambda n: "codex")
    cmd, _ = lr.agent_cmd(Path("."), {}, None, task="format")
    assert cmd[cmd.index("-m") + 1] == lr.model_for("format", "openai")
    assert "workspace-write" in cmd


def test_uncommitted_files_are_preserved(tmp_path, monkeypatch):
    git = lr.git
    remote, root = tmp_path / "remote", tmp_path / "runner"
    remote.mkdir()
    git(remote, "init", "-b", "main")
    git(remote, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
        "commit", "--allow-empty", "-m", "initial")
    git(tmp_path, "clone", str(remote), str(root))
    monkeypatch.setattr(lr, "ROOT", root)
    monkeypatch.setattr(lr, "WORK", tmp_path / "work")
    a, _ = lr.worktree("demo")
    assert lr.worktree("demo")[0] == a
    (a / "draft.txt").write_text("original", encoding="utf-8")
    b, _ = lr.worktree("demo")
    assert b != a and (a / "draft.txt").read_text(encoding="utf-8") == "original"
    git(a, "add", "draft.txt")
    git(a, "-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-m", "private")
    before = git(a, "rev-parse", "HEAD")
    assert lr.worktree("demo")[0] != a
    assert git(a, "rev-parse", "HEAD") == before


def test_weekly_writing_uses_main():
    tasks = lr.market_steps("market-daily", DAILY, HANDOFF, weekly=True)
    assert [(step["name"], step["model"]) for step in tasks] == [("collect", main)]
    with pytest.raises(RuntimeError):
        lr.market_steps("market-daily", DAILY[1:], HANDOFF, weekly=True)
    # 별도 대기열로 들어온 심층 작업의 독립 검수는 일요일에도 유지한다.
    deep = lr.market_steps("market-deep-watch", DAILY[2:], HANDOFF, weekly=True)
    assert [s["model"] for s in deep] == [main, frontier, frontier]


@pytest.mark.parametrize("job,weekly,expected", [
    ("market-daily", False, [light, frontier, main, frontier, frontier]),
    ("market-daily", True, [main]),
    ("market-deep-watch", True, [main, frontier, frontier]),
])
def test_scheduled_model_plan_from_real_jobs(job, weekly, expected):
    scheduled = lr.load_jobs(lr.ROOT)[job]["steps"]
    plan = lr.market_steps(job, scheduled, HANDOFF, weekly=weekly)
    assert [step["model"] for step in plan] == expected
    assert all(lr.step_prompt(step, lr.ROOT).strip() for step in plan)


def test_reviewer_agent_is_opus(tmp_path):
    lr.require_opus_agent(lr.ROOT)
    f = tmp_path / ".claude/agents/senior.md"
    f.parent.mkdir(parents=True)
    for model in ("fable", "sonnet"):
        f.write_text(f"---\nname: senior\nmodel: {model}\n---\n", encoding="utf-8")
        with pytest.raises(RuntimeError):
            lr.require_opus_agent(tmp_path)
