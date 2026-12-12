from pathlib import Path
from runpy import run_path
from types import SimpleNamespace

# Newsletter tests install a ytflow.config stub in sys.modules during collection.
config = SimpleNamespace(**run_path(str(Path(__file__).resolve().parents[1] / "ytflow/config.py")))


def test_common_structure_in_long_and_short_prompts():
    for name in ("script", "shorts_script"):
        text = config.prompt(name)
        assert text.count("### 대본 구성과 재작성 기준") == 1
        assert all(word in text for word in ("열기", "기 · 질문", "승 · 원리", "전 · 검증", "결 · 답", "대본 통과 전"))
        assert "제목·썸네일 (모든 채널)" not in text


def test_unrelated_prompts_are_unchanged():
    assert config.prompt("research") == (config.PROMPT_DIR / "research.md").read_text(encoding="utf-8")
