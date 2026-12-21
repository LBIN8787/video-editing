"""Owner-side, read-only checks for the market routine. No upload or retry here."""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import urlencode

CHANNEL_ID = "UC6vhFy8cXwqv2NgXaMsYfpQ"
ID = re.compile(r"[A-Za-z0-9_-]{11}")


def _reader():
    root = str(Path(__file__).resolve().parents[1])
    if root not in sys.path:
        sys.path.insert(0, root)
    from ytflow.stages import ytpublish

    token = ytpublish._token()

    def read(path):
        result, seen = [], set()
        url = ytpublish.API + "/" + path
        page = url
        while True:
            data, _ = ytpublish._req(token, "GET", page)
            result.extend(data["items"])
            cursor = data.get("nextPageToken")
            if not cursor:
                return result
            if cursor in seen:
                raise ValueError("pagination")
            seen.add(cursor)
            page = url + "&" + urlencode({"pageToken": cursor})

    return read


def _failure(reason, video_id=""):
    return dict(ok=False, reason=reason, video_id=video_id, channel_id="", privacy="", upload_status="")


def _normalized(text):
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


def _title(edit):
    md = (edit / "youtube.md").read_text(encoding="utf-8-sig")
    match = re.search(r"## 제목[^\n]*\n1\. (.+)", md)
    return match.group(1).strip()[:100] if match else ""


def verify_video_id(video_id, *, fetch=None, title=None):
    if not isinstance(video_id, str) or not ID.fullmatch(video_id):
        return _failure("invalid_video_id")
    try:
        read = fetch or _reader()
        items = read("videos?part=snippet,status,processingDetails&id=" + video_id)
        if len(items) != 1 or items[0]["id"] != video_id:
            return _failure("video_not_found", video_id)
        row = items[0]
        snippet, status = row["snippet"], row["status"]
        processing = row.get("processingDetails", {}).get("processingStatus", "")
        result = dict(video_id=video_id, channel_id=snippet["channelId"], privacy=status["privacyStatus"],
                      upload_status=status["uploadStatus"], processing=processing)
        for mismatch, reason in (
            (result["channel_id"] != CHANNEL_ID, "unexpected_channel"),
            (result["privacy"] != "private", "not_private"),
            ("publishAt" in status, "scheduled"),
            (result["upload_status"] not in {"processed", "uploaded"}, "upload_failed"),
            (processing not in {"", "processing", "succeeded"}, "processing_failed"),
            (title and _normalized(snippet["title"]) != _normalized(title), "title_mismatch"),
        ):
            if mismatch:
                return dict(result, ok=False, reason=reason)
        return dict(result, ok=True, reason="verified_private")
    except (Exception, SystemExit):
        return _failure("youtube_check_failed", video_id)


def verify_private(project: Path, *, fetch=None):
    edit = Path(project) / "05_edit"
    try:
        receipt = json.loads((edit / "youtube_publish.json").read_text(encoding="utf-8-sig"))
        if receipt.get("project", edit.parent.name) != edit.parent.name:
            return _failure("project_mismatch")
        title = _title(edit)
        if not title or _normalized(receipt.get("title", title)) != _normalized(title):
            return _failure("receipt_title_mismatch")
        return verify_video_id(receipt.get("video_id"), fetch=fetch, title=title)
    except (Exception, SystemExit):
        return _failure("missing_or_invalid_receipt")


def duplicate_check(project: Path, *, fetch=None):
    """Require a finished local candidate and an unambiguous channel history."""
    edit = Path(project) / "05_edit"
    receipt = edit / "youtube_publish.json"
    try:
        if receipt.exists():
            vid = json.loads(receipt.read_text(encoding="utf-8-sig")).get("video_id")
            return _failure("existing_receipt", vid if isinstance(vid, str) and ID.fullmatch(vid) else "")
        title = _normalized(_title(edit))
        size = (edit / "final.mp4").stat().st_size
        if not title or size <= 0:
            return _failure("missing_candidate")
    except Exception:
        return _failure("invalid_receipt_or_candidate")
    try:
        read = fetch or _reader()
        channels = read("channels?part=contentDetails&mine=true")
        if len(channels) != 1 or channels[0]["id"] != CHANNEL_ID:
            return _failure("unexpected_channel")
        uploads = channels[0]["contentDetails"]["relatedPlaylists"]["uploads"]
        entries = read("playlistItems?part=contentDetails&maxResults=50&" + urlencode({"playlistId": uploads}))
        ids = [item["contentDetails"]["videoId"] for item in entries]
        if not ids or not all(ID.fullmatch(i) for i in ids):
            return _failure("incomplete_upload_history")
        for start in range(0, len(ids), 50):
            batch = ids[start:start + 50]
            rows = read("videos?part=snippet,fileDetails&id=" + ",".join(batch))
            if {row["id"] for row in rows} != set(batch):
                return _failure("incomplete_upload_history")
            for row in rows:
                if row["snippet"]["channelId"] != CHANNEL_ID:
                    return _failure("unexpected_channel")
                if _normalized(row["snippet"]["title"]) == title:
                    return _failure("duplicate_title", row["id"])
                if int(row.get("fileDetails", {}).get("fileSize", 0)) == size:
                    return _failure("duplicate_file_size", row["id"])
        return dict(ok=True, reason="no_duplicate_found", video_id="", channel_id=CHANNEL_ID, scanned=len(ids))
    except (Exception, SystemExit):
        return _failure("youtube_check_failed")
