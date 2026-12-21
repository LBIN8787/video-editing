"""No web services, queue mutations, model invocation or publication."""
import json
from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
from market_workflow_bridge import Bridge, RepairStructure

@pytest.fixture
def bridge(tmp_path):
    return Bridge(tmp_path,tmp_path,"20261216-123000-000000","market-deep-watch")


def candidate(key,category="ai_infra",**changes):
    return dict(dict(id="20261216-market-deep-"+key,title=key+" 영향은?",category=category,
                     central=category!="other",ai_link="추론 증가로 가용 전력 제약",promotional=False,
                     event="새 자료",source="https://example.org/"+key,published="2026-12-15",
                     primary=True,latest=True,impact="신규 착공 지연",baseline="인도 예정일",
                     change="지연 발표",counter="절전",signal="전력계약",duplicate=False,
                     prior_check="기존과 구별되는 수요 분석"), **changes)


def save(path,**data):
    path.write_text(json.dumps(data),encoding="utf8")


@pytest.mark.parametrize("category",["ai_rd","ai_frontier","ai_infra"])
def test_each_priority(bridge,category):
    ordinary=candidate("other","other",published="2026-12-16")
    ai=candidate("ai",category)
    bridge.topics.collect("브리핑\n```market-candidates\n"+json.dumps([ordinary,ai])+"\n```")
    assert bridge.topics.preliminary["selected"]==ai["id"]
    assert ai["id"] in bridge.topics.prompt("judge","")
    path=bridge.wt/"DEEP_WATCH.json"
    save(path,topic_id=ordinary["id"],question=ordinary["title"],sources=[{"url":ordinary["source"]}])
    with pytest.raises(ValueError,match="공통 기준"):
        bridge.topics.choose(path)
    save(path,topic_id=ai["id"],question=ai["title"],sources=[{"url":ai["source"]}])
    bridge.topics.choose(path)
    with pytest.raises(ValueError,match="1차 URL"):
        bridge.topics.check_plan(dict(question=ai["title"],beats=[]))


@pytest.mark.parametrize("change",[dict(primary=False),dict(latest=False),dict(promotional=True),
    dict(counter=""),dict(ai_link="AI"),dict(central=False),dict(duplicate=True),
    dict(prior_check=""),dict(published="2026-12-17")])
def test_quality_before_theme(bridge,change):
    other=candidate("other","other",published="2026-12-16")
    result=bridge.topics.rank("test",[candidate("tech",**change),other])
    assert result["selected"]==other["id"]


@pytest.mark.parametrize("direct",[False,True])
def test_queue_selection(bridge,direct):
    rows=[candidate("rates","other"),candidate("grid"),candidate("rd","ai_rd",published="2026-12-16")]
    files=[bridge.wt/f"{i}.json" for i in range(3)]
    for i,(p,c) in enumerate(zip(files,rows)):
        save(p,project=c["id"],question=c["title"],user_requested=direct and i==0)
    before=[p.read_bytes() for p in files]
    bridge.enqueue(files)
    winner=rows[0] if direct else rows[2]
    assert "queue 전체" in bridge.topics.prompt("structure",bridge.scope.name)
    save(bridge.scope,candidates=rows[:1],topic_id=rows[0]["id"])
    with pytest.raises(RepairStructure,match="후보 누락"):
        bridge.after("structure",{},"",[])
    path=bridge.wt/"DEEP_WATCH.json"
    save(bridge.scope,candidates=rows,topic_id=winner["id"])
    bridge.topics.choose(path,bridge.scope)
    bridge.bind()
    assert bridge.slug==winner["id"]
    assert [p.read_bytes() for p in files]==before
    assert json.loads(path.read_text(encoding="utf8"))["queue_file"]==("0.json" if direct else "2.json")


def test_manual_cannot_override_evidence(bridge):
    bad=candidate("bad","other",primary=False)
    bridge.topics.requested=bad["id"]
    assert bridge.topics.rank("test",[bad,candidate("grid")])["status"]=="review"
