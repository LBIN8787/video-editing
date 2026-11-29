"""Adapt Gmail connector exports to the newsletter index without storing mail in Git."""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timedelta, timezone
from email.utils import parseaddr
from html.parser import HTMLParser
from pathlib import Path

from . import newsletters


class ArticleLinks(HTMLParser):
    """Extract visible anchor text for HTML-only newsletters without loading the page."""

    def __init__(self) -> None:
        super().__init__()
        self.href = ""
        self.title: list[str] = []
        self.lines: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.href = dict(attrs).get("href") or ""
            self.title.clear()

    def handle_data(self, data):
        if self.href:
            self.title.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.href:
            title = " ".join("".join(self.title).split()).replace("[", "(").replace("]", ")")
            if title and self.href.startswith(("https://", "http://")):
                self.lines.append(f"[{title}]({self.href})")
            self.href = ""


def gmail_query(config: dict) -> str:
    senders = sorted({sender for source in config["sources"] if source.get("status") != "blocked"
                      for sender in source.get("match", [])})
    terms = " ".join(f'from:"{sender}"' for sender in senders)
    # 휴대폰 MacroDroid 메일(본인이 보냄 → SENT 라벨)도 같은 수집에 태운다 (2026-11-29, docs/80).
    # 예전 `-in:sent` 는 이 메일들을 빼 버렸다. 뉴스레터는 from: 으로 이미 남의 주소만 잡히므로 빼도 같다.
    phone = " ".join(f'subject:"[{t}]"' for t in phone_tags(config))
    return f'newer_than:2d in:anywhere -in:trash {{label:뉴스레터 {terms} {phone}}}'.replace("  ", " ")


def phone_tags(config: dict) -> list[str]:
    """제목으로만 알아보는(보낸 사람 = 본인) 휴대폰 매크로 메일의 제목 낱말."""
    return sorted({t for source in config["sources"] if not source.get("match") and source.get("subject")
                   and source.get("status") != "blocked"
                   for t in re.findall(r"[0-9A-Za-z가-힣]+알림|[0-9A-Za-z가-힣]+메모", source["subject"])})


def phone_query(config: dict) -> str:
    """휴대폰 MacroDroid 가 본인에게 보내는 메일(보낸 사람 = 본인, 제목으로만 알아봄)의 검색식.

    뉴스레터 검색식은 `-in:sent` 라 본인이 보낸 메일이 빠진다. 이 메일들은 docs/36 §8-3 처럼
    본문을 raw JSON 으로 받아 `python -m ytflow newsletters ingest … --no-resolve` 로 넣는다.
    """
    tags = phone_tags(config)
    terms = " OR ".join(f'subject:"[{t}]"' for t in tags)
    return f"newer_than:2d in:anywhere -in:trash ({terms})"


def sender_matches(sender: str, matchers: list[str]) -> bool:
    local, separator, domain = sender.lower().rpartition("@")
    if not separator:
        return False
    for matcher in matchers:
        matcher = matcher.lower()
        if "@" in matcher and sender.lower() == matcher:
            return True
        if "." in matcher and (domain == matcher or domain.endswith("." + matcher)):
            return True
        if "." not in matcher and (domain.split(".")[0] == matcher or
                                   (domain == "substack.com" and local.split("+")[0] == matcher)):
            return True
    return False


def ingest_exports(directory: Path, config: dict, label_id: str) -> dict:
    messages, label_ids = [], []
    counts = {"candidates": 0, "unknown": 0, "no_public_links": 0, "first_issues": []}
    days = [newsletters._load(p.stem) for p in newsletters.OUT.glob("*.json")]
    seen = {m["id"] for day in days for m in day["messages"]}
    seen_sources = {item["source"] for day in days for item in day["items"] if item.get("msg") != "rss"}
    cutoff = datetime.now(timezone.utc) - timedelta(days=2)
    for path in sorted(directory.glob("*.json")):
        mail = json.loads(path.read_text(encoding="utf-8-sig"))
        counts["candidates"] += 1
        labels = set(mail.get("labels", []))
        source_msg_id = mail["id"]
        received = datetime.fromtimestamp(int(mail["internal_date"]) / 1000, timezone.utc)
        if received < cutoff:
            continue
        sender = parseaddr(mail["sender"])[1]
        message = {"id": source_msg_id, "sender": sender, "subject": mail["subject"], "date": received.isoformat()}
        source = newsletters.which(message, config)
        phone = bool(source) and not source.get("match")   # 휴대폰 매크로 메일: 제목으로만 알아봄
        if not source or source.get("status") == "blocked" or not (phone or sender_matches(sender, source["match"])):
            counts["unknown"] += label_id in labels
            continue
        if newsletters.NOISE_SUBJ.search(message["subject"]):
            continue
        if label_id not in labels and not mail.get("bulk") and not phone:
            continue
        if {source_msg_id, newsletters.message_key(source_msg_id)}.isdisjoint(seen):
            message["body"] = mail.get("plain") or ""
            if not message["body"] and mail.get("html"):
                links = ArticleLinks()
                links.feed(mail["html"])
                message["body"] = "\n".join(links.lines)
            if not newsletters.items_from(message, config, do_resolve=False):
                counts["no_public_links"] += 1
                continue
            messages.append(message)
            if source["id"] not in seen_sources and (source.get("status") == "planned" or source["id"] == "tldr-tech"):
                counts["first_issues"].append(source["id"])
                seen_sources.add(source["id"])
        if label_id not in labels or {"INBOX", "SPAM"}.intersection(labels):
            label_ids.append(source_msg_id)
    newsletters.ingest_messages(messages, config, do_resolve=False)
    return {**counts, "new_messages": len(messages), "label_message_ids": label_ids}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("query")
    commands.add_parser("phone-query")
    ingest = commands.add_parser("ingest")
    ingest.add_argument("directory", type=Path)
    ingest.add_argument("summary", type=Path)
    ingest.add_argument("label_id")
    args = parser.parse_args()
    config = newsletters.cfg()
    if args.command == "query":
        print(gmail_query(config))
    elif args.command == "phone-query":
        print(phone_query(config))
    else:
        summary = ingest_exports(args.directory, config, args.label_id)
        args.summary.write_text(json.dumps(summary), encoding="utf-8")


if __name__ == "__main__":
    main()
