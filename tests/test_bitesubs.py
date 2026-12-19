import json
import tempfile
import unittest
from pathlib import Path

from ytflow.stages import bitesubs

EN = r"{\fs34\c&H00D8D8D8&\b0}We removed certain contracts\N{\r}일부 계약을 뺐습니다"
G = dict(kind="G17", title="맥슨: 뺀 계약은 다시 채웠다", hub="잔고",
         labels=["규정", "분기 안", "분기 뒤"], notes=["제외", "채움", "나머지"])


def project(text, graphic=G, manifest=True, name="20261218-market-deep-x"):
    p = Path(tempfile.mkdtemp()) / name
    (p / "05_edit").mkdir(parents=True)
    (p / "edit.yaml").write_text("channel: ch-market-daily\n", encoding="utf8")
    (p / "05_edit" / "subs.ass").write_text(f"Dialogue: 0,0:00:01.00,0:00:03.00,Sub,,0,0,0,,{text}\n", encoding="utf8")
    if manifest:
        (p / "05_edit" / "bites.json").write_text(json.dumps(dict(bites=[dict(id="Q01", start=1, end=3, graphic=graphic)])), encoding="utf8")
    return p


class Bites(unittest.TestCase):
    def test_english_and_graphic_pass(self):
        self.assertEqual(bitesubs.problems(project(EN)), [])

    def test_missing_english_fails(self):
        self.assertIn("영어 원문", bitesubs.problems(project("일부 계약을 뺐습니다"))[0])

    def test_slide_only_fails(self):
        self.assertIn("G17", bitesubs.problems(project(EN, dict(G, kind="G04")))[0])

    def test_market_episode_needs_manifest(self):
        self.assertIn("bites.json", bitesubs.problems(project(EN, manifest=False))[0])
        self.assertEqual(bitesubs.problems(project(EN, manifest=False, name="20261210-market-deep-x")), [])


if __name__ == "__main__":
    unittest.main()
