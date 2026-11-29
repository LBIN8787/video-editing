"""채널 위키 — 자동 칸은 다시 쓰고 본문은 지키는지, 빈 축(gaps)이 나오는지. 네트워크 없이."""
import importlib.util
import io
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


def load(name):
    full = f"ytflow.stages.{name}"
    if full not in sys.modules:
        spec = importlib.util.spec_from_file_location(full, ROOT / f"ytflow/stages/{name}.py")
        mod = importlib.util.module_from_spec(spec)
        sys.modules[full] = mod
        setattr(sys.modules["ytflow.stages"], name, mod)
        spec.loader.exec_module(mod)
    return sys.modules[full]


vi = load("videoindex")
wk = load("wiki")

VID = {"project": "20261128-market-deep-optics", "date": "20261128", "kind": "심층", "title": "마벨 머피 광학 편",
       "url": "https://youtu.be/AAAAAAAAAAA", "privacy": "private", "publish_at": "", "question": "다음 병목은 연결인가",
       "core": "광학이 랙 안으로", "new_angle": "", "people": ["맷 머피", "엔비디아 분기 보고서"],
       "facts": [{"text": "마벨 데이터센터 매출 +46%", "section": ""}],
       "voices": [{"text": "맷 머피 — 스케일업도 빛으로", "section": ""}],
       "claims": [{"text": "지금 매출은 랙 사이 몫", "section": ""}], "watch": [], "branches": []}


class WikiTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        root = Path(self.tmp.name)
        (root / "wiki").mkdir()
        (root / "wiki" / "topics.yaml").write_text(
            "topics:\n  - {slug: optics, title: 광학 연결, aliases: [광학, 스케일업], related: [power]}\n"
            "people_aliases:\n  맷 머피: 맷 머피\n", encoding="utf-8")
        (root / "config").mkdir()
        (root / "inbox" / "research").mkdir(parents=True)
        self.old = {k: getattr(wk, k) for k in ("ROOT", "WIKI")}
        wk.ROOT, wk.WIKI = root, root / "wiki"
        self.old_bi = vi.build_index
        vi.build_index = lambda: [dict(VID, people=list(VID["people"]))]
        self.root = root

    def tearDown(self):
        wk.ROOT, wk.WIKI = self.old["ROOT"], self.old["WIKI"]
        vi.build_index = self.old_bi
        self.tmp.cleanup()

    def build(self):
        with redirect_stdout(io.StringIO()):
            wk.build()
        return (self.root / "wiki" / "topics" / "optics.md").read_text(encoding="utf-8")

    def test_first_build_creates_skeleton_and_auto(self):
        page = self.build()
        self.assertIn("## 따져 볼 축", page)
        self.assertIn("## 체크할 점·주의할 점", page)
        self.assertIn("마벨 머피 광학 편", page)
        self.assertIn("스케일업도 빛으로", page)
        self.assertTrue((self.root / "wiki" / "people" / "맷-머피.md").exists())
        self.assertFalse((self.root / "wiki" / "people" / "엔비디아-분기-보고서.md").exists())   # 문서는 사람이 아님

    def test_body_kept_auto_rewritten(self):
        page = self.build()
        page = page.replace("- 빈칸 — 숫자의 정의", "- 매출채권과 매출을 섞지 않는다\n- 빈칸 — 숫자의 정의")
        page = page.replace("| ⚙️ 공학·물리 | 기술적으로 왜 그런가 | 빈칸 |", "| ⚙️ 공학·물리 | 기술적으로 왜 그런가 | 조사함 |")
        page = page.replace("마벨 머피 광학 편", "옛 제목")   # 자동 칸 안을 손으로 고쳐도
        (self.root / "wiki" / "topics" / "optics.md").write_text(page, encoding="utf-8")
        page2 = self.build()
        self.assertIn("매출채권과 매출을 섞지 않는다", page2)          # 본문은 그대로
        self.assertIn("마벨 머피 광학 편", page2)                      # 자동 칸은 다시 씀
        self.assertEqual(1, page2.count("<!-- auto:start -->"))
        with redirect_stdout(io.StringIO()) as out:
            wk.gaps()
        self.assertNotIn("⚙️ 공학·물리", out.getvalue())             # 채운 축은 빈 축이 아님
        self.assertIn("🏛️ 시장 구조·원리", out.getvalue())
        idx = (self.root / "wiki" / "index.md").read_text(encoding="utf-8")
        self.assertIn("| 1 | 1/6 |", idx)


if __name__ == "__main__":
    unittest.main()
