"""지시문에 고정 참조(버전·절 번호·없는 문서)가 다시 생기면 실패 — scripts/pin_check.py
사용자 2026-12-11: 「무언가를 지정해서 이걸 참조해야 하는건 안좋은 것 같습니다」"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import pin_check


def test_no_pinned_references_in_instructions():
    hits = pin_check.scan()
    assert not hits, "고정 참조 %d건: %s" % (len(hits), "; ".join(f"{r}:{i} {s}" for r, i, _, s in hits[:5]))
