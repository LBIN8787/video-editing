"""지시문·매뉴얼의 피드백은 '할 일 + 완료 조건'으로 — scripts/goal_check.py
2026-12-12 사용자: 「하지말라했다 x 뭘 해야한다 완료조건을 적으시구요 목적지향적이 아닌 피드백 다 수정하세요」"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import goal_check


def test_no_dont_only_lines():
    hits = goal_check.scan()
    assert not hits, "하지 말 것만 적은 줄 %d건: %s" % (len(hits), "; ".join(map(str, hits[:5])))
