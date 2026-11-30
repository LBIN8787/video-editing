"""해외 시청자 — 영어 제목·설명(현지화)과 영어 자막 트랙 (manual/19 §7).

2026-11-30 사용자: "해외 유튜브 시청자들도 이를 볼 수 있도록 조취를 취하고 자동자막같은거도 설정해주세요"

  python -m ytflow intl <프로젝트>            # 05_edit/youtube_en.json · subs_en.srt 만들기 (LLM 번역)
  python -m ytflow intl <프로젝트> --apply    # 이미 올린 영상에 영어 제목·설명·자막 붙이기 (youtube_publish.json 의 video_id)
yt-publish 는 올릴 때 두 파일이 있으면 같은 일을 함께 한다(단계 이름 'intl').

번역 규칙(사실 규칙은 한국어판과 같음): 숫자·이름·날짜·회사명은 그대로, 조건부는 조건부로(단정 수위를 올리지 않음),
'가설' = hypothesis, 투자 권유 아님 문구도 옮김. 원본 발언 구간처럼 자막에 영어 원문 줄이 이미 있으면 그 줄을 쓴다.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from ..project import Project

SYS = ("You translate Korean YouTube metadata and subtitles for a market-analysis channel into natural English for international viewers. "
       "Keep every number, date, name, ticker and company name exactly. Keep conditional statements conditional — never make a claim more certain. "
       "Translate '가설' as 'hypothesis'. Keep the not-investment-advice disclaimer. Do not add information.")


def _blocks(srt: str) -> list[dict]:
    out = []
    for b in re.split(r"\n\s*\n", srt.strip()):
        ln = b.strip().splitlines()
        if len(ln) >= 3 and "-->" in ln[1]:
            out.append({"n": ln[0].strip(), "t": ln[1].strip(), "text": "\n".join(ln[2:]).strip()})
    return out


def _has_english_line(text: str) -> str | None:
    """원본 발언 짝 자막(영어 원문 줄 + 한글 줄)이면 영어 줄을 돌려준다."""
    for ln in text.splitlines():
        if re.search(r"[A-Za-z]{3,}", ln) and not re.search(r"[가-힣]", ln):
            return ln.strip()
    return None


def make(project: str, chunk: int = 60) -> dict:
    from .. import llm
    from .ytpublish import ass_to_srt, pack
    pr = Project.open(project)
    edir = pr.dir("edit")
    p = pack(pr)
    meta_raw = llm.text(SYS + " Return only JSON: {\"title\": ..., \"description\": ...}. Title at most 100 characters.",
                        json.dumps({"title": p["title"], "description": p["description"]}, ensure_ascii=False), task="intl")
    m = re.search(r"\{.*\}", meta_raw, re.S)
    meta = json.loads(m.group(0)) if m else {}
    meta["title"] = (meta.get("title") or "")[:100]
    (edir / "youtube_en.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")

    blocks = _blocks(ass_to_srt(edir / "subs.ass"))
    todo = [b for b in blocks if not _has_english_line(b["text"])]
    for b in blocks:
        en = _has_english_line(b["text"])
        if en:
            b["en"] = en
    for i in range(0, len(todo), chunk):
        part = todo[i:i + chunk]
        req = [{"id": b["n"], "ko": b["text"].replace("\n", " ")} for b in part]
        raw = llm.text(SYS + " Subtitles: translate each item; keep ids; one short line each (subtitle length). "
                       "Return only a JSON array [{\"id\": ..., \"en\": ...}].", json.dumps(req, ensure_ascii=False), task="intl")
        mm = re.search(r"\[.*\]", raw, re.S)
        got = {str(x["id"]): x["en"] for x in (json.loads(mm.group(0)) if mm else [])}
        for b in part:
            b["en"] = got.get(b["n"], "")
    miss = [b["n"] for b in blocks if not b.get("en")]
    srt = "\n".join(f"{k}\n{b['t']}\n{b['en']}\n" for k, b in enumerate([b for b in blocks if b.get("en")], 1))
    (edir / "subs_en.srt").write_text(srt, encoding="utf-8")
    print(f"[intl] 영어 제목: {meta['title']} · 자막 {len(blocks) - len(miss)}/{len(blocks)}줄 → {edir / 'subs_en.srt'}"
          + (f" · 번역 못 한 줄 {len(miss)}" if miss else ""))
    return {"title": meta["title"], "subs": len(blocks) - len(miss), "missing": miss}


def apply(tok, vid: str, edir: Path) -> list[str]:
    """올린 영상에 영어 제목·설명(localizations.en)과 영어 자막 트랙을 붙인다. 한국어 기본 언어·음성 언어도 확인."""
    from .ytpublish import API, UP, _req
    done = []
    en_meta = edir / "youtube_en.json"
    if en_meta.exists():
        m = json.loads(en_meta.read_text(encoding="utf-8"))
        cur, _ = _req(tok, "GET", f"{API}/videos?part=snippet,localizations&id={vid}")
        it = cur["items"][0]
        sn = it["snippet"]
        for k in ("thumbnails", "localized", "channelTitle", "publishedAt", "channelId"):
            sn.pop(k, None)
        sn.setdefault("defaultLanguage", "ko")
        sn["defaultLanguage"] = sn.get("defaultLanguage") or "ko"
        sn["defaultAudioLanguage"] = sn.get("defaultAudioLanguage") or "ko"   # 한국어 자동 자막 → 시청자 자동 번역의 바탕
        loc = it.get("localizations") or {}
        loc["en"] = {"title": m["title"][:100], "description": (m.get("description") or "")[:5000]}
        _req(tok, "PUT", f"{API}/videos?part=snippet,localizations", {"id": vid, "snippet": sn, "localizations": loc})
        done.append("localizations.en")
    srt = edir / "subs_en.srt"
    if srt.exists():
        have, _ = _req(tok, "GET", f"{API}/captions?part=snippet&videoId={vid}")
        if not any((c.get("snippet") or {}).get("language") == "en" for c in have.get("items", [])):
            b = "ytflowboundary"
            meta = json.dumps({"snippet": {"videoId": vid, "language": "en", "name": "English", "isDraft": False}})
            body = (f"--{b}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n"
                    f"--{b}\r\nContent-Type: application/octet-stream\r\n\r\n{srt.read_text(encoding='utf-8')}\r\n--{b}--").encode()
            _req(tok, "POST", f"{UP}/captions?part=snippet&uploadType=multipart", body, ctype=f"multipart/related; boundary={b}")
        done.append("captions.en")
    return done


def apply_project(project: str) -> list[str]:
    from .ytpublish import _token, settings
    pr = Project.open(project)
    edir = pr.dir("edit")
    rec_p = edir / "youtube_publish.json"
    rec = json.loads(rec_p.read_text(encoding="utf-8"))
    tok = _token(settings(pr).get("credentials"))
    done = apply(tok, rec["video_id"], edir)
    rec.setdefault("steps", [])
    for d in done:
        if d not in rec["steps"]:
            rec["steps"].append(d)
    rec_p.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[intl] {rec['url']} · {', '.join(done) or '붙일 것 없음 (먼저 intl 로 번역 파일을 만드세요)'}")
    return done
