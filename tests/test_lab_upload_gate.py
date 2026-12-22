"""랩 실행기 편의 업로드 문: 단계별 통과 기록·초안은 비공개만·ElevenLabs 는 사용자 통과 뒤 (렌더·네트워크 없음)."""
import hashlib
import json

import pytest

from ytflow.project import Project
from ytflow.stages import checklist, labepisode, preflight, ytpublish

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
    ytpublish.draft_gate("el", "public", None)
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
    assert labepisode.run(ep.project, engine="el") == 0 and calls


def test_checklist_reads_lab_script(ep):
    rows = {r["id"] if "id" in r else r["what"] if "what" in r else str(r): r for r in checklist.run(ep.root).rows}
    text = lambda key: next(r for k, r in rows.items() if key in json.dumps(r, ensure_ascii=False))
    assert text("랩 실행기 증명")["ok"]
    assert text("core_message·question·logic")["level"] == "참고"
    assert text("투자 권유 표현 0개")["ok"]
    (ep.root / "episode/scenes.json").write_text(json.dumps({"scenes": [{"id": "S1", "say": [checklist.INVEST[0]]}]}), encoding="utf-8")
    bad = [r for r in checklist.run(ep.root).rows if "투자 권유 표현 0개" in json.dumps(r, ensure_ascii=False)]
    assert not bad[0]["ok"] and bad[0]["level"] == "MUST"
