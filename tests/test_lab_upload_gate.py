"""랩 실행기 편의 업로드 문: 단계별 통과 기록·초안은 비공개만·ElevenLabs 는 사용자 통과 뒤 (렌더·네트워크 없음)."""
import hashlib
import json

import pytest

from ytflow.project import Project
from ytflow.stages import checklist, labepisode, preflight, standing, ytpublish

STAGES = labepisode.STAGES[:-1]


@pytest.fixture
def ep(tmp_path):
    root = tmp_path / "20261222-market-deep-demo"
    for d in ("01_research", "02_script", "03_voice", "04_assets", "05_edit", "episode/out/qa"):
        (root / d).mkdir(parents=True)
    (root / "edit.yaml").write_text("channel: ch-market-daily\n", encoding="utf-8")
    (root / "05_edit/final.mp4").write_bytes(b"video")
    (root / "episode/out/qa/contact_0.jpg").write_bytes(b"sheet")
    (root / "episode/scenes.json").write_text(json.dumps({"scenes": [{"id": "S1", "say": ["11월 18일 발표입니다."]}]}), encoding="utf-8")
    sha = lambda b: hashlib.sha256(b).hexdigest()
    proof = {"engine": "langgraph", "final_sha256": sha(b"video"), "lab": {"dirty": False, "check_ok": True, "commit": "abc"},
             "review": {"verdict": "pass", "by": "senior", "looked_at": {"out/qa/contact_0.jpg": sha(b"sheet")}},
             "stages": {s: {"ok": True} for s in STAGES}}
    proof["stages"]["voice"]["engine"] = "edge"
    pr = Project(root)

    def save(**kw):
        proof.update(kw)
        (root / "05_edit/lab_proof.json").write_text(json.dumps(proof), encoding="utf-8")
    save()
    pr_ns = type("Ep", (), dict(project=pr, root=root, proof=proof, save=staticmethod(save)))
    return pr_ns


def test_complete_proof_passes(ep):
    ytpublish.lab_gate(ep.project)
    got, sheets = preflight.lab_checks(ep.project)
    assert got["pass"] and got["voice"] == "edge" and sheets == ["episode/out/qa/contact_0.jpg"]


@pytest.mark.parametrize("stage", STAGES)
def test_missing_stage_record_blocks(ep, stage):
    ep.proof["stages"][stage] = {}
    ep.save()
    with pytest.raises(SystemExit, match="단계 통과 기록 없음"):
        ytpublish.lab_gate(ep.project)
    assert not preflight.lab_checks(ep.project)[0]["pass"]


def test_missing_proof_changed_video_or_sheet_blocks(ep):
    (ep.root / "episode/out/qa/contact_0.jpg").write_bytes(b"other")
    assert not preflight.lab_checks(ep.project)[0]["pass"]
    (ep.root / "05_edit/final.mp4").write_bytes(b"changed")
    with pytest.raises(SystemExit, match="해시"):
        ytpublish.lab_gate(ep.project)
    (ep.root / "05_edit/lab_proof.json").unlink()
    assert not preflight.lab_checks(ep.project)[0]["pass"]
    with pytest.raises(SystemExit):
        ytpublish.lab_gate(ep.project)


def test_preflight_uses_lab_proof(ep, monkeypatch):
    monkeypatch.setattr(preflight, "_hybrid_checks", lambda *a: pytest.fail("랩 편에서 hybrid 검사를 부름"))
    done = type("R", (), dict(returncode=0, stdout="ok", stderr=""))
    monkeypatch.setattr(preflight.subprocess, "run", lambda *a, **k: done)
    assert not preflight.run(ep.project)["pass"]              # 아직 보지 않음
    assert preflight.run(ep.project, looked=True)["pass"]
    assert preflight.gate(ep.project) is None
    ep.proof["stages"]["render"] = {}
    ep.save()
    assert not preflight.run(ep.project, looked=True)["pass"]
    assert "lab_proof" in preflight.gate(ep.project)


def test_draft_voice_stays_private():
    ytpublish.draft_gate("edge", "private", None)
    ytpublish.draft_gate("el", "public", None, passed=True)
    with pytest.raises(SystemExit, match="통과 기록"):
        ytpublish.draft_gate("el", "private", None)
    ytpublish.draft_gate(None, "public", None)                # 랩 이전 편은 그대로
    for privacy, when in (("public", None), ("unlisted", None), ("private", "2026-12-25T07:00")):
        with pytest.raises(SystemExit):
            ytpublish.draft_gate("edge", privacy, when)


def test_draft_record_kept_when_final_voice_uploaded(tmp_path):
    rec = tmp_path / "youtube_publish.json"
    old = {"video_id": "x", "voice": "edge"}
    rec.write_text(json.dumps(old), encoding="utf-8")
    assert ytpublish._retire_draft(old, "edge", rec, False) == old and rec.exists()
    assert ytpublish._retire_draft(old, "el", rec, True) == {} and rec.exists()
    assert ytpublish._retire_draft(old, "el", rec, False) == {} and not rec.exists()
    assert json.loads((tmp_path / "youtube_publish_draft.json").read_text(encoding="utf-8")) == old


def test_elevenlabs_needs_user_pass(ep, monkeypatch, tmp_path):
    (ep.root / "episode/brief.json").write_text("{}", encoding="utf-8")
    lab = tmp_path / "lab"
    (lab / "orchestration/market_episode").mkdir(parents=True)
    (lab / "orchestration/market_episode/__main__.py").write_text("", encoding="utf-8")
    calls = []
    monkeypatch.setattr(labepisode, "LAB", lab)
    monkeypatch.setattr(labepisode, "sync_lab", lambda: "ok")
    monkeypatch.setattr(labepisode.subprocess, "run", lambda c, **k: calls.append(c) or type("R", (), dict(returncode=0)))
    with pytest.raises(SystemExit, match="통과시킨 편만"):
        labepisode.run(ep.project, engine="el")
    assert not calls
    (ep.root / "state.json").write_text(json.dumps({"reviewed": {"result": "pass"}}), encoding="utf-8")
    with pytest.raises(SystemExit, match="D2"):              # 독립 대본 검수 기록 없이는 목소리·렌더로 가지 않음
        labepisode.run(ep.project, engine="el")
    assert labepisode.run(ep.project, until="scenes") == 0 and len(calls) == 1
    monkeypatch.setattr(standing, "approvals", lambda p: {"D2": {"quote": "통과"}})
    assert labepisode.run(ep.project, engine="el") == 0 and len(calls) == 2


def test_checklist_reads_lab_script(ep):
    rows = {r["id"] if "id" in r else r["what"] if "what" in r else str(r): r for r in checklist.run(ep.root).rows}
    text = lambda key: next(r for k, r in rows.items() if key in json.dumps(r, ensure_ascii=False))
    assert text("랩 실행기 증명")["ok"]
    assert text("core_message·question·logic")["level"] == "참고"
    assert text("투자 권유 표현 0개")["ok"]
    (ep.root / "episode/scenes.json").write_text(json.dumps({"scenes": [{"id": "S1", "say": [checklist.INVEST[0]]}]}), encoding="utf-8")
    bad = [r for r in checklist.run(ep.root).rows if "투자 권유 표현 0개" in json.dumps(r, ensure_ascii=False)]
    assert not bad[0]["ok"] and bad[0]["level"] == "MUST"


def _complete(ep):
    """지시문(deep-watch-make.md 2절)대로 채운 랩 편."""
    def w(p, v):
        (ep.root / p).write_text(v if isinstance(v, str) else json.dumps(v, ensure_ascii=False), encoding="utf-8")
    w("episode/scenes.json", {"footage": {"k": {"url": "https://youtube.com/x", "credit": "CNBC"}},
                              "scenes": [{"id": "S1", "bite": {"src": "k", "subs": [[0, "수요가 강합니다"]]}}, {"id": "Q", "say": ["수요는 계속될까요?"]}]})
    w("01_research/topic_brief.json", {"desire": "a", "viewer_question": "b", "trigger": "c", "why_now": "d",
                                       "score": {"desire": 3, "visuals": 3}, "demand_evidence": ["x"]})
    w("01_research/save_check.md", "상태: 확인 못 함: 알림 없음\n")
    w("01_research/factsheet.md", "실적 ET KST ✅ https://a.b/1 https://a.b/2 https://a.b/3\n## 해석\n- x\n## 인사이트\n| 이름 | 입장 |\n|---|---|\n| A | 낙관 |\n## 영상 소스\n없음: x\n")
    w("02_script/script_review.md", "근거 검수 구성요소\n")
    w("02_script/package.json", {"package": {"title": "A 수요 계속될까?", "title_options": ["a", "b", "c"], "title_why": ["a", "b", "c"]}})
    for k in "ABC":
        (ep.root / f"05_edit/thumbnail_{k}.png").write_bytes(b"x")
    w("05_edit/thumbnail_qa.json", {k: {"ok": True} for k in "ABC"})


def _must(ep):
    return [r["item"] for r in checklist.run(ep.root).must_fail() if not r["gate"] == "G0"]


def test_complete_lab_episode_has_no_must_failure(ep):
    _complete(ep)
    assert _must(ep) == []
    (ep.root / "05_edit/youtube_publish.json").write_text("{}", encoding="utf-8")   # 올린 뒤에는 기록이 있어야
    assert _must(ep) == ["episodes.md 기록"]


def test_bite_without_credit_blocks(ep):
    _complete(ep)
    for foot in ({}, {"k": {"url": "https://youtube.com/x"}}):
        doc = json.loads((ep.root / "episode/scenes.json").read_text(encoding="utf-8"))
        (ep.root / "episode/scenes.json").write_text(json.dumps({**doc, "footage": foot}), encoding="utf-8")
        assert _must(ep) == ["자료 화면마다 credit·url"]


def test_reject_closes_elevenlabs_again(ep, monkeypatch, tmp_path):
    monkeypatch.setattr(checklist, "MANUAL", tmp_path / "manual")
    (tmp_path / "manual").mkdir()
    (tmp_path / "manual/CHANGELOG.md").write_text("## 반영 대기\n", encoding="utf-8")
    checklist.review(ep.root, True)
    assert labepisode.user_passed(ep.project)
    checklist.review(ep.root, False, "다시")
    assert not labepisode.user_passed(ep.project)


def test_refused_schedule_stops_before_github_request(ep, monkeypatch):
    monkeypatch.setattr(ytpublish.Project, "open", lambda p: ep.project)
    monkeypatch.setattr(ytpublish, "auto_thumb", lambda pr, t: t)
    (ep.root / "05_edit/youtube.md").write_text("x", encoding="utf-8")
    for voice in ("edge", "el"):
        (ep.root / "05_edit/youtube_publish.json").write_text(json.dumps({"video_id": "x", "voice": voice}), encoding="utf-8")
        with pytest.raises(SystemExit, match="초안은 비공개|통과 기록"):
            ytpublish.request_github("demo", at="2026-12-25T07:00", update_meta=True)
