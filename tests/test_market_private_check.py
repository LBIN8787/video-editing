import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from scripts import market_private_check as guard


class PrivateChecks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)
        self.edit = self.project / "05_edit"
        self.edit.mkdir()
        self.receipt = self.edit / "youtube_publish.json"
        self.vid = "abcdefghijk"
        self.record = {"video_id": self.vid, "project": self.project.name, "title": "CPU 수요"}
        (self.edit / "youtube.md").write_text("## 제목 후보\n1. CPU 수요\n2. 무관", encoding="utf-8")
        (self.edit / "final.mp4").write_bytes(b"local")
        self.row = {
            "id": self.vid, "snippet": {"title": "CPU 수요", "channelId": guard.CHANNEL_ID},
            "status": {"privacyStatus": "private", "uploadStatus": "processed"},
            "processingDetails": {"processingStatus": "succeeded"},
        }

    def read(self, path):
        if path.startswith("channels?"):
            return [{"id": guard.CHANNEL_ID, "contentDetails": {"relatedPlaylists": {"uploads": "UU"}}}]
        if path.startswith("playlistItems?"):
            return [{"contentDetails": {"videoId": self.vid}}]
        if path.startswith("videos?"):
            return [self.row]
        self.fail(path)

    def verify(self):
        self.receipt.write_text(json.dumps(self.record), encoding="utf-8")
        return guard.verify_private(self.project, fetch=self.read)

    def test_valid_receipt_and_remote(self):
        self.assertTrue(self.verify()["ok"])
        self.assertEqual(self.verify()["video_id"], self.vid)

    def test_receipt_pairing(self):
        self.assertFalse(guard.verify_private(self.project, fetch=self.read)["ok"])
        for key, value in [("project", "elsewhere"), ("title", "다른 제목"), ("video_id", "x&part=id"),
                           ("video_id", "wrong_vid_1")]:
            with self.subTest(key=key), patch.dict(self.record, {key: value}):
                self.assertFalse(self.verify()["ok"])

    def test_remote_identity_status_and_schedule(self):
        for part, key, value in [
            ("snippet", "channelId", "elsewhere"), ("snippet", "title", "changed"),
            ("status", "privacyStatus", "public"), ("status", "privacyStatus", "unlisted"),
            ("status", "publishAt", "2028-01-01"), ("status", "uploadStatus", "rejected"),
            ("status", "uploadStatus", "failed"), ("status", "uploadStatus", "deleted"),
            ("processingDetails", "processingStatus", "failed"),
        ]:
            with self.subTest(key=key, value=value), patch.dict(self.row[part], {key: value}):
                self.assertFalse(self.verify()["ok"])

    def test_local_receipt_always_blocks_repeat(self):
        reader = Mock()
        for text in ["", "{", "{}", json.dumps(self.record)]:
            self.receipt.write_text(text, encoding="utf-8")
            self.assertFalse(guard.duplicate_check(self.project, fetch=reader)["ok"])
        reader.assert_not_called()

    def test_remote_duplicates_and_clean_candidate(self):
        self.row["snippet"]["title"] = " cpu    수요 "
        self.assertEqual(guard.duplicate_check(self.project, fetch=self.read)["reason"], "duplicate_title")
        self.row["snippet"]["title"] = "unrelated"
        self.assertTrue(guard.duplicate_check(self.project, fetch=self.read)["ok"])
        self.row["fileDetails"] = {"fileSize": "5"}
        self.assertEqual(guard.duplicate_check(self.project, fetch=self.read)["reason"], "duplicate_file_size")

    def test_error_is_closed_and_redacted(self):
        for reader in (Mock(side_effect=SystemExit("secret")), Mock(side_effect=RuntimeError("secret")),
                       Mock(return_value=[]), Mock(return_value=[{"id": "wrong"}])):
            for result in (guard.duplicate_check(self.project, fetch=reader),
                           guard.verify_video_id(self.vid, fetch=reader)):
                self.assertFalse(result["ok"])
                self.assertNotIn("secret", str(result))

    def test_read_only_pagination(self):
        from ytflow.stages import ytpublish
        pages = [({"items": [1], "nextPageToken": "other"}, {}), ({"items": [2]}, {})]
        with patch.object(ytpublish, "_token", return_value="fake"), patch.object(
                ytpublish, "_req", side_effect=pages) as request:
            self.assertEqual(guard._reader()("channels?mine=true"), [1, 2])
            self.assertEqual([c.args[1] for c in request.call_args_list], ["GET", "GET"])
            self.assertIn("pageToken=other", request.call_args.args[2])


if __name__ == "__main__":
    unittest.main()
