"""후보 주제 시간대 지도 — 긴급(⚡)과 거시(🌐)를 나누고, 긴급이 어느 거시로 이어지는지 점검한다.

2026-12-01 사용자: "후보주제들을 시간대별로 즉 긴급한 후보주제 예시로 속보나 현재 보고서 보도들이랑
시간대에 덜 민감한 거시적인 주제를 구분하세요. 예시로 긴급한 후보주제를 바탕으로 거시적인 주제를 엮을 수도
있습니다 이 관계성을 체크 할 수 있도록 하세요" (manual/09 §0-00 '시간대와 엮임').

읽는 곳: inbox/research/deep-topics.md 의 후보 표 — `시간대` 칸과 `엮임` 칸.
  시간대: `⚡긴급 ~12/05` (기한까지 — 사건형 24~48시간·원본형 2~9일·일정형은 그 날), `⚡긴급 12/08~12/10` (시작~끝),
          `🌐거시` (기한 없음 — 언제 만들어도 됨, 대신 '지금의 고리'가 생길 때가 좋은 때)
  엮임:   `#19 #23` 처럼 이어지는 주제 번호. 긴급 줄에는 '이 소식을 입구로 풀 수 있는 거시 주제'를 적는다.
          거시 줄의 들어오는 고리(어느 긴급이 이 주제로 이어지나)는 이 명령이 거꾸로 계산한다 — 두 번 적지 않는다.
쓰는 곳: inbox/research/topic-map.md (사람·감시 작업이 읽음). 문제(빠진 칸·없는 번호·기한 지남)는 화면에도 찍는다.
"""
from __future__ import annotations

import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from .. import config

KST = timezone(timedelta(hours=9))
SRC = "inbox/research/deep-topics.md"
OUT = "inbox/research/topic-map.md"
CLOSED = ("만듦", "만드는 중", "보류", "버림", "닫음")   # 상태가 이렇게 시작하면 기한 경고를 하지 않음

_DATE = r"(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2})"


def _today() -> date:
    return datetime.now(KST).date()


def _parse_day(s: str, today: date) -> date | None:
    s = s.strip()
    try:
        if "-" in s:
            return date.fromisoformat(s)
        m, d = (int(x) for x in s.split("/"))
        cand = date(today.year, m, d)
    except ValueError:
        return None
    # 연도 없는 날짜: 오늘에서 가장 가까운 해로 (12월에 적은 3/14 → 다음 해, 1월에 적은 12/30 → 지난해)
    best = min((cand.replace(year=today.year + k) for k in (-1, 0, 1)), key=lambda x: abs((x - today).days))
    return best


def parse_timing(cell: str, today: date) -> dict:
    """'⚡긴급 ~12/05' · '⚡긴급 12/08~12/10' · '🌐거시' → {'kind','start','end','raw'}"""
    raw = cell.strip()
    if "🌐" in raw or "거시" in raw:
        return {"kind": "macro", "start": None, "end": None, "raw": raw}
    if "⚡" in raw or "긴급" in raw:
        m = re.search(rf"{_DATE}?\s*~\s*{_DATE}", raw)
        start = end = None
        if m:
            start = _parse_day(m.group(1), today) if m.group(1) else None
            end = _parse_day(m.group(2), today)
        else:
            one = re.search(_DATE, raw)
            end = _parse_day(one.group(1), today) if one else None
        return {"kind": "urgent", "start": start, "end": end, "raw": raw, "hot": "🔥" in raw}
    return {"kind": "", "start": None, "end": None, "raw": raw}


def _strip(s: str) -> str:
    return re.sub(r"\*\*|`", "", s).strip()


def load(text: str, today: date | None = None) -> tuple[list[dict], list[str]]:
    """후보 표를 읽어 주제 목록과 표 문제를 돌려준다."""
    today = today or _today()
    rows, problems, header = [], [], None
    for ln in text.splitlines():
        if not ln.startswith("|"):
            if header and rows and ln.strip() == "":
                break          # 첫 표가 끝남 (아래 메모·쌓인 단서는 따로)
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if header is None:
            if cells and cells[0] == "#":
                header = cells
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        if not re.fullmatch(r"\d+", cells[0] or ""):
            continue
        r = dict(zip(header, cells + [""] * (len(header) - len(cells))))
        num = int(cells[0])
        title = _strip(r.get("주제 (질문)", ""))
        title = re.split(r" — |\s\(", title)[0] if title else ""
        t = parse_timing(r.get("시간대", ""), today)
        links = [int(x) for x in re.findall(r"#(\d+)", r.get("엮임", ""))]
        rows.append({"num": num, "title": title or f"#{num}", "timing": t, "links": links,
                     "link_text": r.get("엮임", "").strip(), "status": _strip(r.get("상태", "")),
                     "why_now": r.get("왜 지금 (단서·날짜)", "")})
    if header is None:
        problems.append("후보 표의 머리줄(| # | …)을 찾지 못함")
    else:
        for need in ("시간대", "엮임"):
            if need not in header:
                problems.append(f"후보 표에 '{need}' 칸이 없음 — 머리줄에 더하세요 (manual/09 §0-00)")
    return rows, problems


def clue_days(text: str) -> dict[int, list[str]]:
    """`## 쌓인 단서` 의 '- MM/DD #n …' 줄에서 주제마다 쌓인 날짜."""
    out: dict[int, set] = {}
    on = False
    for ln in text.splitlines():
        if ln.startswith("## "):
            on = ln.strip() == "## 쌓인 단서"
            continue
        m = re.match(r"-\s*(\d{1,2}/\d{1,2})\s+(.*)", ln) if on else None
        if not m:
            continue
        for n in re.findall(r"#(\d+)", m.group(2)[:40]):
            out.setdefault(int(n), set()).add(m.group(1))
    return {k: sorted(v, key=lambda s: tuple(int(x) for x in s.split("/"))) for k, v in out.items()}


def _closed(status: str) -> bool:
    return status.startswith(CLOSED) or status.startswith("나중")


def check(rows: list[dict], today: date | None = None) -> list[str]:
    today = today or _today()
    by = {r["num"]: r for r in rows}
    out = []
    for r in rows:
        n, t = r["num"], r["timing"]
        if not t["kind"]:
            out.append(f"#{n} 시간대 칸이 비었음 — ⚡긴급 ~MM/DD 또는 🌐거시")
            continue
        for x in r["links"]:
            if x == n:
                out.append(f"#{n} 엮임에 자기 번호")
            elif x not in by:
                out.append(f"#{n} 엮임의 #{x} 는 표에 없음")
        if t["kind"] == "urgent":
            if not t["end"]:
                out.append(f"#{n} 긴급인데 기한이 없음 — '⚡긴급 ~MM/DD' (사건형 24~48시간·원본형 2~9일·일정형은 그 날)")
            elif t["end"] < today and not _closed(r["status"]):
                out.append(f"#{n} 긴급 기한 {t['end']:%m/%d} 지남 — 거시로 내리거나(🌐, 이어 갈 질문이 남았으면) 상태를 닫으세요")
            if not any(by.get(x, {}).get("timing", {}).get("kind") == "macro" for x in r["links"]):
                out.append(f"#{n} 긴급인데 이어지는 거시 주제가 없음 — 엮을 거시를 찾거나, 단독 소식이면 '엮임: 없음(단독)'으로 적기")
    return out


def _window(t: dict, today: date) -> str:
    if t["kind"] != "urgent" or not t["end"]:
        return ""
    left = (t["end"] - today).days
    if t["start"] and t["start"] > today:
        return f"{t['start']:%m/%d}부터 · {left}일 남음"
    return "오늘까지" if left == 0 else (f"{left}일 남음" if left > 0 else f"{-left}일 지남")


def render(rows: list[dict], clues: dict[int, list[str]], problems: list[str], today: date | None = None) -> str:
    today = today or _today()
    by = {r["num"]: r for r in rows}
    incoming: dict[int, list[int]] = {}
    for r in rows:
        if r["timing"]["kind"] == "urgent":
            for x in r["links"]:
                incoming.setdefault(x, []).append(r["num"])

    def live(n: int) -> bool:
        r = by[n]
        t = r["timing"]
        return (t["kind"] == "urgent" and not _closed(r["status"]) and t["end"] is not None and t["end"] >= today
                and (t["start"] is None or t["start"] <= today + timedelta(days=7)))

    def name(n: int) -> str:
        return f"#{n} {by[n]['title']}" if n in by else f"#{n}"

    def days(n: int) -> str:
        d = clues.get(n, [])
        return f"{len(d)}일 ({', '.join(d[-4:])})" if d else "—"

    L = [f"# 후보 주제 시간대 지도 — {today.isoformat()}", "",
         f"> `python -m ytflow topic-map` 이 `{SRC}` 의 `시간대`·`엮임` 칸으로 만든 파일입니다 — 고치려면 원본 표를 고치고 다시 실행 (manual/09 §0-00).",
         "> ⚡긴급 = 속보·막 나온 보고서·보도·일정(기한 안에 내야 의미) · 🌐거시 = 시간에 덜 민감한 구조·흐름(언제든, 대신 고리가 생길 때가 때).",
         "> 🔥 = 핫 소식(사람들이 지금 이야기하는 것 — 큰 이름의 서한·보고서, 증권가 리포트 쏠림, 깜짝 발표). 시간대 칸에 🔥 를 붙이면 맨 앞에 옵니다.",
         "> **긴급을 입구로 거시를 엮을 수 있다** — 아래 ②의 '지금 걸린 고리'가 있는 거시 주제는 그 소식으로 열고 구조로 들어가는 편이 된다.", ""]

    L += ["## ① 긴급 — 🔥핫 소식 먼저, 그다음 기한 순 (manual/09 §0-00 '핫 소식이 먼저')", "", "| 주제 | 기한 | 남음 | 엮을 거시 | 쌓인 날 | 상태 |", "|---|---|---|---|---|---|"]
    urg = [r for r in rows if r["timing"]["kind"] == "urgent"]
    urg.sort(key=lambda r: (_closed(r["status"]), not r["timing"].get("hot"), r["timing"]["end"] or date.max))
    for r in urg:
        t = r["timing"]
        macro = [x for x in r["links"] if by.get(x, {}).get("timing", {}).get("kind") == "macro"]
        other = [x for x in r["links"] if x not in macro]
        hook = " · ".join(name(x) for x in macro) or ("없음(단독)" if "단독" in r["link_text"] else "⚠️ 없음")
        if other:
            hook += " · (긴급끼리: " + " ".join(f"#{x}" for x in other) + ")"
        end = f"{t['end']:%m/%d}" if t["end"] else "⚠️ 없음"
        if t["start"]:
            end = f"{t['start']:%m/%d}~{end}"
        L.append(f"| {'🔥 ' if t.get('hot') else ''}{name(r['num'])} | {end} | {_window(t, today) or '—'} | {hook} | {days(r['num'])} | {r['status'][:30]} |")
    if not urg:
        L.append("| (없음) | | | | | |")

    L += ["", "## ② 거시 — 지금 걸린 고리가 있는 것부터", "",
          "| 주제 | 지금 걸린 고리 (살아 있는 긴급) | 닫힌·지난 고리 | 가지 (다른 거시) | 쌓인 날 | 상태 |", "|---|---|---|---|---|---|"]
    mac = [r for r in rows if r["timing"]["kind"] == "macro"]

    def score(r):
        inc = incoming.get(r["num"], [])
        return (_closed(r["status"]), -sum(live(x) for x in inc), -len(clues.get(r["num"], [])), r["num"])

    for r in sorted(mac, key=score):
        inc = incoming.get(r["num"], [])
        now = " · ".join(name(x) + f" ({_window(by[x]['timing'], today)})" for x in inc if live(x)) or "—"
        past = " ".join(f"#{x}" for x in inc if not live(x)) or "—"
        branch = " ".join(f"#{x}" for x in r["links"] if by.get(x, {}).get("timing", {}).get("kind") == "macro") or "—"
        L.append(f"| {name(r['num'])} | {now} | {past} | {branch} | {days(r['num'])} | {r['status'][:30]} |")

    none = [r for r in rows if not r["timing"]["kind"]]
    if none:
        L += ["", "## ③ 시간대 미분류", ""] + [f"- {name(r['num'])}" for r in none]

    L += ["", "## ④ 점검 — 고칠 것", ""]
    L += [f"- {p}" for p in problems] or ["- 없음"]
    L.append("")
    return "\n".join(L)


def run(write: bool = True, strict: bool = False) -> int:
    src = config.ROOT / SRC
    text = src.read_text(encoding="utf-8")
    today = _today()
    rows, problems = load(text, today)
    problems += check(rows, today)
    md = render(rows, clue_days(text), problems, today)
    if write:
        (config.ROOT / OUT).write_text(md, encoding="utf-8")
    urg = sum(r["timing"]["kind"] == "urgent" for r in rows)
    mac = sum(r["timing"]["kind"] == "macro" for r in rows)
    print(f"[topic-map] 후보 {len(rows)}개 — ⚡긴급 {urg} · 🌐거시 {mac} · 미분류 {len(rows) - urg - mac}"
          + (f" → {OUT}" if write else ""))
    for p in problems:
        print("  ⚠️ " + p)
    return 1 if (strict and problems) else 0
