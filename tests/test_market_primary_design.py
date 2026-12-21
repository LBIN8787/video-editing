"""Primary-document evidence cannot stand in for a demonstration or cutaway."""
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import market_scene_check as checks
import market_workflow_bridge as bridge


def document():
    url = "https://www.sec.gov/Archives/edgar/data/10/20/corp-20260101.htm"
    clause = "no borrowings were outstanding under the Supplier Credit Agreement"
    scene = dict(id=7, type="quote", who="기업", role="보고서 (10-Q 주석 4)",
                 label="기업 10-Q 주석 4 (XBRL R13)", orig=clause+".", quote="미상환 잔액이 없습니다.")
    target = dict(kind="document", source="기업 · 보고서 (10-Q 주석 4)",
                  original=scene["orig"], text=scene["quote"], start_frame=30, end_frame=90)
    locked = dict(target, id=7, tag="quote", reference=scene["label"])
    proof = dict(kind="document", locator=url+" · 10-Q 주석 4 (XBRL R13)", claim='"'+clause+'"')
    return scene, locked, target, proof, "| 기업 | 10-Q | "+url+" |"


def test_real_document():
    args = document()
    assert checks.document_match(*args) == args[3]["claim"][1:-1]
    assert checks.documentary_only("documented", dict(signals=["primary"], proof=[args[3]]))


@pytest.mark.parametrize("signals,need", [(["primary","demo"],None), (["primary","inside"],None),
    (["demo"],None), (["inside"],None), (["primary"],"demo"), (["primary"],"inside")])
def test_no_alternate_for_demo(signals, need):
    assert not checks.documentary_only("documented", dict(signals=signals, visual_need=need, proof=[document()[3]]))


@pytest.mark.parametrize("index,field,value", [
    (0,"type","card"), (0,"orig","fake"), (0,"who",""), (0,"quote",""),
    (1,"reference","stale"), (2,"kind","quote"), (2,"original","unrelated"),
    (2,"source",""), (2,"text",""), (3,"claim",'"no borrowings"'),
    (3,"claim",'"no borrowings were reported under the Supplier Credit Agreement"'),
    (3,"claim",'"no borrowings … under the Supplier Credit Agreement"')
])
def test_fake_document(index, field, value):
    args = document()
    args[index][field] = value
    assert checks.document_match(*args) is None


@pytest.mark.parametrize("old,new", [("주석 4","주석 40"), ("R13","R10"), ("corp","elsewhere"),
                                     ("10-Q","8-K"), ("sec.gov","not-sec.gov")])
def test_locator(old, new):
    args = document()
    args[3]["locator"] = args[3]["locator"].replace(old,new)
    assert checks.document_match(*args) is None


def test_invalid_final_is_rejected(monkeypatch):
    def reject(_):
        raise RuntimeError("확정판 변경")
    monkeypatch.setattr(bridge,"verify_design",reject)
    with pytest.raises(RuntimeError,match="확정판 변경"):
        checks.verified_documents(Path("."))


def test_empty_picture_cannot_pass(monkeypatch):
    scene, locked, target, proof, facts = document()
    monkeypatch.setattr(checks.subprocess, "run", lambda *a,**k: type("Sample",(),{"stdout":bytes(320*180)}))
    bundle = {7:locked}, {7:target}, facts, "verified", "hash"
    with pytest.raises(RuntimeError, match="양쪽"):
        checks.check_document(Path("."),[scene],dict(role="test",proof=[proof]),bundle,30)
