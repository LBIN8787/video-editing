"""휴대폰 MacroDroid 매크로 메일(뉴스 앱 알림·링크/주제 메모) → 같은 5개 카테고리 (docs/80). 네트워크·실제 메일 없이 검사."""
import importlib.util
import json
import sys
import types
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[1]
pkg = types.ModuleType("ytflow"); pkg.__path__ = []
sys.modules.setdefault("ytflow", pkg)
cfg = types.ModuleType("ytflow.config"); cfg.ROOT = ROOT
sys.modules.setdefault("ytflow.config", cfg)
stages = types.ModuleType("ytflow.stages"); stages.__path__ = []
sys.modules.setdefault("ytflow.stages", stages)
spec = importlib.util.spec_from_file_location("ytflow.stages.newsletters", ROOT / "ytflow/stages/newsletters.py")
n = importlib.util.module_from_spec(spec); spec.loader.exec_module(n)

C = yaml.safe_load((ROOT / "config/newsletters.yaml").read_text(encoding="utf-8"))
PERSONAL = "s99078634@gmail.com"

sys.modules["ytflow.stages.newsletters"] = n
sys.modules["ytflow.stages"].newsletters = n
gspec = importlib.util.spec_from_file_location("ytflow.stages.newsletter_gmail", ROOT / "ytflow/stages/newsletter_gmail.py")
g = importlib.util.module_from_spec(gspec); gspec.loader.exec_module(g)

C = yaml.safe_load((ROOT / "config/newsletters.yaml").read_text(encoding="utf-8"))
ME = "someone@example.com"


def msg(subject, body, date="2026-11-29T12:55:20+09:00"):
    return {"id": "private-id", "sender": ME, "subject": subject, "body": body, "date": date}


def items(subject, body):
    with patch.object(n.urllib.request, "urlopen", side_effect=AssertionError("HTTP forbidden")) as http:
        out = n.items_from(msg(subject, body), C, do_resolve=False)
        http.assert_not_called()
    return out


class PhoneSourceTests(unittest.TestCase):
    def test_subjects_route_to_sources(self):
        for subject, sid in [("[뉴스알림]", "newsalert"), ("[링크메모]", "memo"), ("[주제메모]", "memo"), ("[X알림]", "xalert"), ("[유튜브알림]", "ytalert"), ("[save알림]", "save")]:
            self.assertEqual(sid, (n.which(msg(subject, "x"), C) or {}).get("id"), subject)

    def test_no_personal_match_in_config(self):
        for sid in ("newsalert", "memo"):
            s = next(x for x in C["sources"] if x["id"] == sid)
            self.assertFalse(s.get("match"))

    def test_phone_query_lists_every_tag(self):
        q = g.phone_query(C)
        for t in ("save알림", "뉴스알림", "X알림", "유튜브알림", "링크메모", "주제메모"):
            self.assertIn(f'subject:"[{t}]"', q)
        self.assertNotIn("-in:sent", q)   # 본인이 보낸 메일이라 빼면 안 된다


class NewsAlertTests(unittest.TestCase):
    def test_filled_app_title_text(self):
        out = items("[뉴스알림]", "연합뉴스 | 속보 | 美 연준, 기준금리 동결…인하 서두르지 않아")
        self.assertEqual("美 연준, 기준금리 동결…인하 서두르지 않아", out[0]["title"])
        self.assertEqual("", out[0]["url"])

    def test_long_title_kept(self):
        out = items("[뉴스알림]", "한국경제 | 엔비디아 실적 발표 앞두고 반도체주 약세 | 필라델피아 반도체지수 2% 하락")
        self.assertTrue(out[0]["title"].startswith("엔비디아 실적 발표 앞두고"))
        self.assertIn("필라델피아", out[0]["title"])

    def test_unreplaced_magic_text_dropped(self):
        out = items("[뉴스알림]", "[not_app_name] | [not_title] | 코스피 2% 상승 마감")
        self.assertEqual("코스피 2% 상승 마감", out[0]["title"])


class MemoTests(unittest.TestCase):
    def test_share_trackers_removed(self):
        out = items("[링크메모]", "CEO 인터뷰 원본 — 수요 발언\nhttps://youtu.be/abcDEF12345?si=TRACKtrack99")
        self.assertEqual("https://youtu.be/abcDEF12345", out[0]["url"])
        out = items("[링크메모]", "인터뷰 원본 다시 보기\nhttps://www.youtube.com/watch?v=abcDEF12345&pp=ygUF&feature=shared")
        self.assertEqual("https://www.youtube.com/watch?v=abcDEF12345", out[0]["url"])

    def test_hashtag_picks_category_and_ref(self):
        out = items("[링크메모]", "편집 구조 참고 #레퍼 #역사\nhttps://www.youtube.com/watch?v=abcDEF12345")
        self.assertEqual("history", out[0]["brand"])
        self.assertEqual("media", out[0]["kind"])
        self.assertIn("복제 금지", out[0]["reuse"])
        self.assertNotIn("#", out[0]["title"])

    def test_topic_memo_without_link(self):
        out = items("[주제메모]", "왜 사람들은 줄 서는 식당을 더 믿을까 #호기심\n[clipboard]")
        self.assertEqual(1, len(out))
        self.assertEqual(("curiosity", ""), (out[0]["brand"], out[0]["url"]))
        self.assertEqual("왜 사람들은 줄 서는 식당을 더 믿을까", out[0]["title"])

    def test_shared_text_from_share_menu(self):
        out = items("[링크메모]", "젠슨 황 기조연설 원본 #시장\n[shared_text]")
        self.assertEqual(("market", "젠슨 황 기조연설 원본", ""), (out[0]["brand"], out[0]["title"], out[0]["url"]))

    def test_link_without_memo_dropped(self):
        self.assertEqual([], items("[링크메모]", "[lv=메모]\nhttps://example.com/article"))

    def test_private_link_not_published(self):
        out = items("[링크메모]", "내 문서 초안 확인\nhttps://example.com/doc?token=abcdef")
        self.assertEqual(1, len(out))
        self.assertEqual("", out[0]["url"])   # 메모는 남기되 주소는 싣지 않는다

    def test_markdown_has_no_empty_link_or_address(self):
        d = {"day": "20261129", "messages": [], "items": items("[주제메모]", "환율이 오르면 왜 수입 물가가 늦게 오를까 #시장")}
        md = n.to_md(d)
        self.assertNotIn("](", md)
        self.assertNotIn(ME, md)
        self.assertIn("(알림 11-29 12:55)", md)


if __name__ == "__main__":
    unittest.main()
