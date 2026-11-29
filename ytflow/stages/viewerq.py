"""시청자 질문 장부 — 유튜브 댓글에서 오해·헷갈림·의문을 모아 주제·대본의 질문으로 쓴다 (manual/09 §3-0-4).

    python -m ytflow viewer-q                          # 우리 채널(market) 댓글 전부 → inbox/viewer-questions/<날짜>.md
    python -m ytflow viewer-q --search "메모리 가격"    # + 같은 주제 큰 채널 영상(최근 14일, 조회 많은 순)의 댓글
    python -m ytflow viewer-q --videos ID1 ID2          # + 지정한 영상의 댓글

2026-11-29 사용자: "유튜브 댓글을 확인허고 시청자들이 오해하거나 헷갈리는 점 의문점 등을 주제로 활용해줘"

이 명령은 모으기만 한다(읽기 전용). 댓글을 오해·헷갈림·의문으로 나누고 주제로 올리는 판단은 에이전트가
`inbox/viewer-questions/ledger.md` 에 한다 (만드는 법은 그 파일 머리말).
작성자 이름·채널은 저장하지 않는다. 다른 채널 댓글은 질문을 찾는 단서일 뿐 — 영상에 문장을 옮기지 않고, 답은 1차 출처로.
"""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

from .. import config
from . import channelops as co
from . import ytpublish as yp

OUT = config.ROOT / "inbox" / "viewer-questions"


def _titles(tok: str, ids: list[str]) -> dict:
    out = {}
    for i in range(0, len(ids), 50):
        r = co._call(tok, co.YT + "videos", {"part": "snippet,statistics", "id": ",".join(ids[i:i + 50])})
        for it in r.get("items", []):
            out[it["id"]] = {"title": it["snippet"]["title"], "channel": it["snippet"]["channelTitle"],
                             "views": int(it.get("statistics", {}).get("viewCount", 0))}
    return out


def own(name: str) -> list[dict]:
    f = co.DATA / name / "comments.jsonl"
    if not f.exists():
        return []
    rows = [json.loads(ln) for ln in f.read_text(encoding="utf-8").splitlines() if ln.strip()]
    return [dict(r, src="ours") for r in rows]


def search(tok: str, q: str, n: int = 5, days: int = 14) -> list[str]:
    after = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    r = co._call(tok, co.YT + "search", {"part": "id", "q": q, "type": "video", "order": "viewCount", "maxResults": n,
                                       "publishedAfter": after, "regionCode": "KR", "relevanceLanguage": "ko"})
    return [it["id"]["videoId"] for it in r.get("items", []) if it.get("id", {}).get("videoId")]


def others(tok: str, vids: list[str], per: int = 40) -> list[dict]:
    rows = []
    for v in vids:
        try:
            r = co._call(tok, co.YT + "commentThreads", {"part": "snippet", "videoId": v, "order": "relevance",
                                                        "maxResults": per, "textFormat": "plainText"})
        except (co.NoScope, RuntimeError) as e:  # 댓글을 막아 둔 영상 등 — 건너뜀
            print(f"[viewer-q] {v}: 댓글 못 읽음 ({str(e)[:80]})")
            continue
        for it in r.get("items", []):
            s = it["snippet"]["topLevelComment"]["snippet"]
            rows.append({"id": it["id"], "video_id": v, "at": s["publishedAt"], "text": s.get("textDisplay", "")[:600],
                         "likes": s.get("likeCount", 0), "replies": it["snippet"].get("totalReplyCount", 0),
                         "src": "others"})
    return rows


def run(name: str = "market", queries: list[str] | None = None, videos: list[str] | None = None) -> Path:
    ch = co.cfg()["channels"][name]
    rows = own(name)
    ext: list[str] = list(videos or [])
    tok = None
    if queries or ext or rows:
        tok = yp._token(ch.get("credentials") or None)
    for q in queries or []:
        try:
            ext += search(tok, q)
        except (co.NoScope, RuntimeError) as e:
            print(f"[viewer-q] 검색 실패 '{q}': {str(e)[:120]}")
    ext = list(dict.fromkeys(ext))
    if ext:
        rows += others(tok, ext)
    meta = _titles(tok, list({r["video_id"] for r in rows if r.get("video_id")})) if tok and rows else {}
    OUT.mkdir(parents=True, exist_ok=True)
    day = co.now().strftime("%Y%m%d")
    (OUT / f"{day}.json").write_text(json.dumps({"made": co.now().isoformat(timespec="minutes"), "channel": name,
                                                 "queries": queries or [], "videos": meta, "comments": rows},
                                                ensure_ascii=False, indent=1), encoding="utf-8")
    lines = [f"# 시청자 댓글 모음 — {co.now():%Y-%m-%d %H:%M} ({name})", "",
             "분류·주제 판단은 `ledger.md` 머리말대로 (오해 / 헷갈림 / 의문 / 기타). 작성자는 저장하지 않음.", ""]
    by: dict = {}
    for r in rows:
        by.setdefault(r.get("video_id"), []).append(r)
    for vid, cs in sorted(by.items(), key=lambda kv: (kv[1][0]["src"] != "ours", -len(kv[1]))):
        m = meta.get(vid, {})
        tag = "우리" if cs[0]["src"] == "ours" else f"다른 채널 · {m.get('channel', '?')} · 조회 {m.get('views', 0):,}"
        lines += [f"## [{tag}] {m.get('title', vid)} (`{vid}`)", ""]
        for c in sorted(cs, key=lambda c: -c.get("likes", 0)):
            t = " ".join(c["text"].split())
            lines.append(f"- 👍{c.get('likes', 0)} · 답글 {c.get('replies', 0)} · {c['at'][:10]} — {t}")
        lines.append("")
    p = OUT / f"{day}.md"
    p.write_text("\n".join(lines), encoding="utf-8")
    print(f"[viewer-q] 우리 {sum(r['src'] == 'ours' for r in rows)} · 다른 채널 {sum(r['src'] == 'others' for r in rows)}"
          f" (영상 {len(ext)}) → {p.relative_to(config.ROOT)}")
    return p
