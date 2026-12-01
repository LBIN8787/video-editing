from datetime import date

from ytflow.stages import topicmap

TODAY = date(2026, 12, 1)
HEAD = "| # | 시간대 | 주제 (질문) | 왜 지금 (단서·날짜) | 엮임 | 상태 |\n|---|---|---|---|---|---|\n"


def _rows(body):
    rows, probs = topicmap.load(HEAD + body, TODAY)
    return rows, probs + topicmap.check(rows, TODAY)


def test_timing_parse():
    t = topicmap.parse_timing("⚡긴급 12/08~12/10 (FOMC)", TODAY)
    assert t["kind"] == "urgent" and t["start"] == date(2026, 12, 8) and t["end"] == date(2026, 12, 10)
    assert topicmap.parse_timing("⚡긴급 ~3/18", TODAY)["end"] == date(2027, 3, 18)   # 연도 없는 날짜는 가까운 해
    assert topicmap.parse_timing("🌐거시", TODAY)["kind"] == "macro"


def test_hook_and_problems():
    rows, probs = _rows(
        "| 1 | 🌐거시 | **거시 A** | x | #2 | 후보 |\n"
        "| 2 | ⚡긴급 ~12/05 | **속보 B** | x | #1 | 후보 |\n"
        "| 3 | ⚡긴급 ~11/20 | **지난 C** | x | #9 | 후보 |\n"
        "| 4 | | **빈 D** | x | | 후보 |\n")
    text = "\n".join(probs)
    assert "#3 긴급 기한 11/20 지남" in text
    assert "#3 엮임의 #9 는 표에 없음" in text
    assert "#3 긴급인데 이어지는 거시 주제가 없음" in text
    assert "#4 시간대 칸이 비었음" in text
    assert not any(p.startswith("#2 ") for p in probs)
    md = topicmap.render(rows, {}, probs, TODAY)
    assert "| #1 거시 A | #2 속보 B (4일 남음)" in md      # 거시 쪽 들어오는 고리를 거꾸로 계산


def test_closed_urgent_not_flagged():
    _, probs = _rows("| 1 | 🌐거시 | **A** | x | | 후보 |\n| 2 | ⚡긴급 ~11/20 | **B** | x | #1 | 만듦 (p) |\n")
    assert probs == []
