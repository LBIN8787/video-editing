"""우리 영상 색인 (video-index) — 지난 편의 사실·사람의 말·해석이 다음 편의 소스로 찾아지는지. 네트워크 없이."""
import importlib.util
import io
import json
import sys
import types
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
pkg = types.ModuleType("ytflow"); pkg.__path__ = []
sys.modules.setdefault("ytflow", pkg)
cfg = types.ModuleType("ytflow.config"); cfg.ROOT = ROOT
sys.modules.setdefault("ytflow.config", cfg)
stages = types.ModuleType("ytflow.stages"); stages.__path__ = []
sys.modules.setdefault("ytflow.stages", stages)
spec = importlib.util.spec_from_file_location("ytflow.stages.videoindex", ROOT / "ytflow/stages/videoindex.py")
vi = importlib.util.module_from_spec(spec); spec.loader.exec_module(vi)

FACTSHEET = """# 팩트시트 — 가짜 편: 광학 병목 (2026-11-28)

## 이야기 1 — 마벨 머피의 판단
- 💭 "customers are planning scale-up optics" — 머피, 8/27 콜
- ✅ 마벨 데이터센터 매출 21.72억 달러 (8-K)

## 해석 (💬 근거 번호)
- 💬 이번 실적의 새 정보는 수요가 아니라 매출총이익률이다
"""


def make_project(root: Path, name: str, url: str = "") -> None:
    p = root / "projects" / name
    (p / "01_research").mkdir(parents=True)
    (p / "02_script").mkdir()
    (p / "05_edit").mkdir()
    (p / "01_research" / "factsheet.md").write_text(FACTSHEET, encoding="utf-8")
    (p / "01_research" / "topic_brief.json").write_text(json.dumps(
        {"viewer_question": "다음 병목은 연결인가", "new_angle": "수요가 아니라 마진"}, ensure_ascii=False), encoding="utf-8")
    (p / "02_script" / "hybrid.json").write_text(json.dumps({
        "title": "마벨 머피 \"광학이 데이터센터 안으로\"", "core_message": "다음은 연결",
        "scenes": [{"type": "bite", "who": "맷 머피"}, {"type": "say"}]}, ensure_ascii=False), encoding="utf-8")
    if url:
        (p / "05_edit" / "youtube_publish.json").write_text(json.dumps({"url": url, "privacy": "private"}), encoding="utf-8")


class VideoIndexTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        root = Path(self.tmp.name)
        make_project(root, "20261128-market-deep-optics", url="https://youtu.be/AAAAAAAAAAA")
        make_project(root, "20261128-curiosity-x")          # 시장 채널이 아니면 넣지 않음
        (root / "config").mkdir()
        (root / "config" / "signal_watch.yaml").write_text(
            "videos:\n  optics: {project: 20261128-market-deep-optics}\n"
            "signals:\n  - {id: gm, from: [optics], what: 마벨 매출총이익률, baseline: '예고 대비'}\n", encoding="utf-8")
        (root / "inbox" / "research").mkdir(parents=True)
        (root / "inbox" / "research" / "branches.md").write_text(
            "### 1. 왜 구리 대신 빛인가\n- **출발점:** `20261128-market-deep-optics`\n- **상태:** 후보\n", encoding="utf-8")
        self.patch = {"ROOT": root, "PROJECTS": root / "projects",
                      "OUT_JSON": root / "inbox/research/our-videos.json", "OUT_MD": root / "inbox/research/our-videos.md"}
        self.old = {k: getattr(vi, k) for k in self.patch}
        for k, v in self.patch.items():
            setattr(vi, k, v)

    def tearDown(self):
        for k, v in self.old.items():
            setattr(vi, k, v)
        self.tmp.cleanup()

    def test_index_collects_what_we_said(self):
        vids = vi.build_index()
        self.assertEqual(["20261128-market-deep-optics"], [v["project"] for v in vids])
        v = vids[0]
        self.assertEqual("https://youtu.be/AAAAAAAAAAA", v["url"])
        self.assertEqual(["맷 머피"], v["people"])
        self.assertEqual(1, len(v["facts"]))
        self.assertIn("21.72억", v["facts"][0]["text"])
        self.assertEqual(1, len(v["voices"]))
        self.assertTrue(any("매출총이익률" in c["text"] for c in v["claims"]))
        self.assertTrue(v["watch"] and "매출총이익률" in v["watch"][0])
        self.assertTrue(v["branches"] and "구리 대신 빛" in v["branches"][0])

    def test_build_writes_md_and_json(self):
        with redirect_stdout(io.StringIO()):
            vi.build()
        md = self.patch["OUT_MD"].read_text(encoding="utf-8")
        self.assertIn("광학이 데이터센터 안으로", md)
        self.assertIn("원본으로 쓴 사람: 맷 머피", md)
        self.assertEqual(1, len(json.loads(self.patch["OUT_JSON"].read_text(encoding="utf-8"))["videos"]))

    def test_find_hits_and_misses(self):
        with redirect_stdout(io.StringIO()) as out:
            hits = vi.find(["매출총이익률"])
        self.assertEqual(1, len(hits))
        self.assertIn("[💬]", out.getvalue())
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual([], vi.find(["양자컴퓨터"]))
        self.assertIn("새 주제", out.getvalue())


if __name__ == "__main__":
    unittest.main()
