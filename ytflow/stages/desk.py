"""데스크 — 월가 데스크처럼 여러 '화면'(층)의 소식을 모아 한 장의 블로터로 (docs/83).

2026-12-01 사용자: "월스트리트처럼 저도 소식들을 모으고 취합하고싶어요 … 각종 터미널을 띄우고 취합하는거로 …
양질의 데이터를 소스로삼고 모델이 취합하고 정리하길 원합니다"

하는 일 (기계가 할 일만 — 판단은 모델이):
  1. config/desk.yaml 의 층별 피드(status: on)를 모은다 — 스쿼크·셀사이드 콜(보도 경유)·당국 원문.
  2. 같은 소식을 묶는다(제목 낱말 겹침). 다른 매체 N곳이 같은 소식을 다루면 🔥 (hot_sources 이상).
  3. 소식마다 이어지는 후보 주제(deep-topics #)를 낱말로 표시한다.
  4. inbox/desk/<날짜>.md·.json 에 쓴다 — 맨 아래 '취합' 칸은 모델(아침 작업·감시 작업)이 채운다:
     스토리마다 무엇·누가(매체·증권사)·1차 출처·시장에 무엇·이어지는 주제·확인 상태.
robots 가 막은 곳(chrome)·키가 필요한 곳(key)·유료(paid)는 자동으로 가져오지 않고 목록만 보여 준다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

import yaml

from .. import config

KST = timezone(timedelta(hours=9))
UA = {"User-Agent": "Mozilla/5.0 (compatible; ytflow-desk/1.0)"}
LAYERS = [("squawk", "① 스쿼크·와이어 — 지금 들어온 한 줄"),
          ("sellside", "② 셀사이드 콜 — 증권사 의견·목표가 (보도 경유 — 단서, 원문 리포트로 확인)"),
          ("official", "③ 당국·통계 원문")]
STOP = set("the a an of to in on for and or with as at by is are be from after its it this that will new says said "
           "의 를 을 이 가 은 는 에 도 와 과 로 으로 및 한 더 등".split())


def cfg() -> dict:
    c = yaml.safe_load((config.ROOT / "config" / "desk.yaml").read_text(encoding="utf-8")) or {}
    for fs in (c.get("feeds") or {}).values():   # YAML 1.1 은 on 을 True 로 읽음 — 글자로 되돌림
        for f in fs:
            if f.get("status") is True:
                f["status"] = "on"
    return c


def _gn(q: str, hl: str) -> str:
    loc = {"en": "hl=en-US&gl=US&ceid=US:en", "ko": "hl=ko&gl=KR&ceid=KR:ko"}[hl]
    return f"https://news.google.com/rss/search?q={urllib.parse.quote(q)}&{loc}"


def _when(s: str) -> datetime | None:
    if not s:
        return None
    try:
        t = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        try:
            t = parsedate_to_datetime(s)
        except (TypeError, ValueError):
            return None
    return t if t.tzinfo else t.replace(tzinfo=KST)


def split_publisher(title: str, src_el: str = "") -> tuple[str, str]:
    """Google 뉴스 제목 'Headline - Publisher' → (Headline, Publisher)."""
    if src_el:
        t = title[: -len(src_el) - 3] if title.endswith(" - " + src_el) else title
        return t.strip(), src_el.strip()
    m = re.match(r"(.+?)\s+-\s+([^-]{2,60})$", title)
    return (m.group(1).strip(), m.group(2).strip()) if m else (title.strip(), "")


def fetch(feed: dict, now: datetime, hours: int) -> list[dict]:
    url = feed.get("url") or _gn(feed["q"], feed.get("hl", "en"))
    root = ET.fromstring(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25).read())
    A = "{http://www.w3.org/2005/Atom}"
    out = []
    for e in (root.findall(".//item") or root.findall(f"{A}entry"))[: feed.get("limit", 60)]:
        raw = (e.findtext("title") or e.findtext(f"{A}title") or "").strip()
        link = e.findtext("link") or ((e.find(f"{A}link").get("href")) if e.find(f"{A}link") is not None else "")
        t = _when(e.findtext("pubDate") or e.findtext(f"{A}updated") or e.findtext(f"{A}published") or "")
        if not raw or not link or (t and now - t > timedelta(hours=hours)):
            continue
        if "news.google" in url:
            title, pub = split_publisher(raw, e.findtext("source") or "")
        else:   # 매체 자체 피드 — 제목 앞 'FinancialJuice:' 같은 머리만 떼고, ' - ' 로 자르지 않음
            title, pub = re.sub(r"^\w+:\s+", "", raw) if raw.startswith(feed["name"] + ":") else raw, feed["name"]
        out.append({"title": title, "publisher": pub or feed["name"], "url": link.strip(), "feed": feed["id"],
                    "time": t.astimezone(KST).isoformat(timespec="minutes") if t else ""})
    return out


def _words(t: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9가-힣$%.]+", t.lower()) if w not in STOP and len(w) > 1}


def cluster(items: list[dict], thr: float = 0.5) -> list[dict]:
    """제목 낱말이 많이 겹치면 같은 소식 — 대표 하나 + 같은 소식을 다룬 매체 목록."""
    groups: list[dict] = []
    for it in sorted(items, key=lambda x: x.get("time", ""), reverse=True):
        w = _words(it["title"])
        for g in groups:
            inter = len(w & g["w"])
            if w and inter / max(1, min(len(w), len(g["w"]))) >= thr and inter >= 3:
                g["also"].append(it)
                g["w"] |= w
                break
        else:
            groups.append({**it, "w": w, "also": []})
    for g in groups:
        g["outlets"] = sorted({g["publisher"], *(a["publisher"] for a in g["also"])} - {""})
        g.pop("w")
    return groups


def topics_for(title: str, tmap: dict) -> list[int]:
    low = f" {title.lower()} "
    return sorted(int(n) for n, kws in (tmap or {}).items() if any(k.lower() in low for k in kws))


def collect(day: str | None = None) -> dict:
    c = cfg()
    now = datetime.now(timezone.utc)
    hours = int(c.get("window_hours", 36))
    layers, skipped = {}, []
    for lid, _ in LAYERS:
        got = []
        for f in c.get("feeds", {}).get(lid, []):
            if f.get("status") != "on":
                skipped.append({**f, "layer": lid})
                continue
            for attempt in (1, 2):   # 같은 곳에 연달아 묻지 않게 간격, 429 면 한 번만 더 (우회 아님 — 기다렸다 다시)
                time.sleep(1.5 if attempt == 1 else 20)
                try:
                    got += fetch(f, now, hours)
                    break
                except Exception as e:  # noqa: BLE001 — 피드 하나가 막혀도 나머지는 모음
                    if attempt == 2 or "429" not in str(e):
                        skipped.append({**f, "layer": lid, "status": f"오류 {str(e)[:60]}"})
                        break
        groups = cluster(got)
        for g in groups:
            g["topics"] = topics_for(" ".join([g["title"], *(a["title"] for a in g["also"])]), c.get("topics"))
            g["hot"] = len(g["outlets"]) >= int(c.get("hot_sources", 3))
        groups.sort(key=lambda g: (not g["hot"], -len(g["outlets"]), not g["topics"], -_ts(g.get("time", ""))))
        layers[lid] = groups
    today = date.fromisoformat(day) if day else datetime.now(KST).date()
    cal = [x for x in c.get("calendar", []) if today <= date.fromisoformat(str(x["date"])) <= today + timedelta(days=10)]
    return {"day": today.isoformat(), "made": datetime.now(KST).isoformat(timespec="minutes"),
            "layers": layers, "calendar": cal, "skipped": skipped}


def _ts(iso: str) -> float:
    try:
        return datetime.fromisoformat(iso).timestamp()
    except ValueError:
        return 0.0


def _cell(s: str) -> str:
    return s.replace("|", "／").replace("\n", " ")


def to_md(d: dict, per_layer: int = 25) -> str:
    day = d["day"]
    L = [f"# 데스크 블로터 — {day}", "",
         "> 월가 데스크처럼 화면(층)마다 소식을 모아 한 장으로 (`python -m ytflow desk`, docs/83). **모두 단서** — 숫자·발언은 링크를 따라 1차 출처로 확인합니다.",
         f"> 🔥 = 같은 소식을 다른 매체 {cfg().get('hot_sources', 3)}곳 이상이 다룸 · `#n` = 이어지는 후보 주제(`inbox/research/deep-topics.md`) · 만든 시각 {d['made']} KST", ""]
    L += ["## ④ 앞으로 10일 일정 (확인된 것만, config/desk.yaml)", "", "| 날짜 | 시각 | 무엇 | 출처 |", "|---|---|---|---|"]
    L += [f"| {x['date']} | {x.get('et', '')} | {x['what']} | {x.get('src', '')} |" for x in d["calendar"]] or ["| — | | 등록된 일정 없음 | |"]
    for lid, head in LAYERS:
        gs = d["layers"].get(lid, [])
        L += ["", f"## {head} — {len(gs)}건", "", "| | 소식 | 매체 (같은 소식) | 시각(KST) | 주제 |", "|---|---|---|---|---|"]
        for g in gs[:per_layer]:
            outs = ", ".join(g["outlets"][:4]) + (f" 외 {len(g['outlets']) - 4}" if len(g["outlets"]) > 4 else "")
            L.append(f"| {'🔥' if g['hot'] else ''} | [{_cell(g['title'])[:140]}]({g['url']}) | {_cell(outs)} | {g.get('time', '')[5:16].replace('T', ' ')} | "
                     f"{' '.join(f'#{n}' for n in g['topics'])} |")
        if len(gs) > per_layer:
            L.append(f"| | … {len(gs) - per_layer}건 더 (`inbox/desk/{day}.json`) | | | |")
    L += ["", "## ⑤ 다른 화면 (이미 따로 모으는 것)", "",
          f"- 리서치·뉴스레터: `inbox/newsletters/{day.replace('-', '')}.md` · 사람의 판단: `inbox/insights/{day}.md` · 원본 레이더: `inbox/radar/` · 시청자 질문: `inbox/viewer-questions/` · 후보 지도: `inbox/research/topic-map.md`"]
    off = [s for s in d["skipped"] if s.get("status") != "on"]
    if off:
        L += ["", "## 자동으로 가져오지 않는 화면", "", "| 화면 | 상태 | 어떻게 |", "|---|---|---|"]
        how = {"chrome": "robots 가 막음 — 사용자 Chrome 으로 읽기만(우회 금지)", "key": "키·연락처 필요 — 사용자 결정", "paid": "유료 선택지 — 사용자 결정",
               "blocked": "자동 요청 거절 — 우회하지 않음"}
        for s in off:
            L.append(f"| [{s['name']}]({s.get('url', '')}) | {s['status']} | {how.get(s['status'], s['status'])} |")
    L += ["", "## ⑦ 취합 — 모델이 채움 (아침 작업·감시 작업)", "",
          "> 위 층들을 읽고 **스토리 카드**로 묶습니다 — 소식 수가 아니라 시장에 걸린 질문 단위. 카드마다:",
          "> `### 🔥? 스토리 한 줄` · 무엇이 나왔나(층·매체 수) · 누가(증권사·당국·회사 — 이름) · 1차 출처(공시·보도자료·리포트 원문, 없으면 '확인 전') · 엇갈리는 쪽(같은 사안의 반대 의견, 확인된 것만) · 이어지는 주제 `#n`(없으면 새 후보 제안 + ⚡/🌐) · 확인 상태 ✅/⚠️",
          "> 카드는 3~7개. 단순 시세·광고성 기사는 버립니다. 셀사이드 콜은 '목표가 숫자'보다 '근거 한 줄'을 적습니다.", ""]
    return "\n".join(L) + "\n"


def run(day: str = "") -> int:
    d = collect(day or None)
    out = config.ROOT / "inbox" / "desk"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{d['day']}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    p = out / f"{d['day']}.md"
    keep = ""
    if p.exists():   # 모델이 이미 채운 취합 칸은 다시 돌려도 지키기
        old = p.read_text(encoding="utf-8")
        i = old.find("## ⑦ 취합")
        if i >= 0 and "### " in old[i:]:
            keep = old[i:]
    md = to_md(d)
    if keep:
        md = md[: md.find("## ⑦ 취합")] + keep
    p.write_text(md, encoding="utf-8")
    n = {k: len(v) for k, v in d["layers"].items()}
    hot = sum(g["hot"] for v in d["layers"].values() for g in v)
    print(f"[desk] {d['day']} — 스쿼크 {n.get('squawk', 0)} · 셀사이드 {n.get('sellside', 0)} · 당국 {n.get('official', 0)} · 🔥 {hot} → inbox/desk/{d['day']}.md")
    for s in d["skipped"]:
        if str(s.get("status", "")).startswith("오류"):
            print(f"  ⚠️ {s['id']}: {s['status']}")
    return 0
