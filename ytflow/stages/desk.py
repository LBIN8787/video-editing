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
import os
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


# ── 키가 있어야 여는 화면 (docs/83 §4) — 키·연락처는 환경변수로만, 저장소·채팅에 쓰지 않음 ──
KEYS = {"sec-edgar": "SEC_CONTACT_EMAIL", "dart": "DART_API_KEY", "fred": "FRED_API_KEY"}


def has_key(feed: dict) -> bool:
    k = KEYS.get(feed.get("id", ""))
    return bool(k and os.environ.get(k))


def _get(url: str, headers: dict | None = None) -> bytes:
    return urllib.request.urlopen(urllib.request.Request(url, headers=headers or UA), timeout=25).read()


def _watched(name: str, watch: list[str]) -> bool:
    low = name.lower()
    return any(w.lower() in low for w in watch or [])


def fetch_sec(feed: dict, now: datetime, hours: int) -> list[dict]:
    """EDGAR 최근 제출(8-K·13F) — SEC 는 자동 요청에 '이름 + 연락처'를 요구(fair access). 관심 회사만."""
    ua = {"User-Agent": f"ytflow-desk {os.environ['SEC_CONTACT_EMAIL']}"}
    A = "{http://www.w3.org/2005/Atom}"
    out = []
    for form in feed.get("forms", ["8-K"]):
        url = ("https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent"
               f"&type={urllib.parse.quote(form)}&count=100&output=atom")
        root = ET.fromstring(_get(url, ua))
        for e in root.findall(f"{A}entry"):
            title = (e.findtext(f"{A}title") or "").strip()
            t = _when(e.findtext(f"{A}updated") or "")
            ln = e.find(f"{A}link")
            link = ln.get("href") if ln is not None else ""
            if not title or (t and now - t > timedelta(hours=hours)) or not _watched(title, feed.get("watch")):
                continue
            out.append({"title": title, "publisher": "SEC EDGAR", "url": link, "feed": feed["id"],
                        "time": t.astimezone(KST).isoformat(timespec="minutes") if t else ""})
        time.sleep(0.5)   # SEC 초당 10회 한도보다 훨씬 느리게
    return out


def fetch_dart(feed: dict, now: datetime, hours: int) -> list[dict]:
    """DART 오픈API 공시 목록 — 관심 회사 또는 관심 보고서(자사주·전환사채·잠정실적 …)만."""
    end = now.astimezone(KST).date()
    bgn = end - timedelta(days=max(1, hours // 24))
    out = []
    for page in range(1, int(feed.get("pages", 5)) + 1):
        q = urllib.parse.urlencode({"crtfc_key": os.environ["DART_API_KEY"], "bgn_de": bgn.strftime("%Y%m%d"),
                                    "end_de": end.strftime("%Y%m%d"), "page_no": page, "page_count": 100})
        d = json.loads(_get(f"https://opendart.fss.or.kr/api/list.json?{q}"))
        if d.get("status") == "013":   # 조회된 데이터 없음
            break
        if d.get("status") != "000":
            raise RuntimeError(f"DART {d.get('status')} {d.get('message', '')}")
        for x in d.get("list", []):
            name, rep_nm = x.get("corp_name", ""), " ".join(x.get("report_nm", "").split())
            if feed.get("markets") and x.get("corp_cls") not in feed["markets"]:
                continue
            if not (_watched(name, feed.get("watch")) or any(k in rep_nm for k in feed.get("reports", []))):
                continue
            dt = x.get("rcept_dt", "")
            out.append({"title": f"{name} — {rep_nm}", "publisher": "DART", "feed": feed["id"],
                        "url": f"https://dart.fss.or.kr/dsaf001/main.do?rcpNo={x.get('rcept_no', '')}",
                        "time": f"{dt[:4]}-{dt[4:6]}-{dt[6:8]}T00:00+09:00" if len(dt) == 8 else ""})
        if page >= int(d.get("total_page", 1)):
            break
        time.sleep(0.5)
    return out


def fred_calendar(feed: dict, today: date, days: int = 10) -> list[dict]:
    """FRED 발표 일정 — 관심 발표(고용·CPI·GDP·PCE …)만 ④ 일정표에 더함."""
    q = urllib.parse.urlencode({"api_key": os.environ["FRED_API_KEY"], "file_type": "json", "limit": 1000,
                                "realtime_start": today.isoformat(),
                                "realtime_end": (today + timedelta(days=days)).isoformat(),
                                "include_release_dates_with_no_data": "true", "sort_order": "asc"})
    d = json.loads(_get(f"https://api.stlouisfed.org/fred/releases/dates?{q}"))
    want = [w.lower() for w in feed.get("releases", [])]
    return [{"date": r["date"], "what": r.get("release_name", ""), "src": "FRED 발표 일정"}
            for r in d.get("release_dates", []) if any(w in r.get("release_name", "").lower() for w in want)]


SPECIAL = {"sec-edgar": fetch_sec, "dart": fetch_dart}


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
            keyed = f.get("status") == "key" and has_key(f)
            if f.get("status") != "on" and not keyed:
                skipped.append({**f, "layer": lid})
                continue
            if f.get("id") == "fred":   # 소식이 아니라 일정 — 아래 ④ 일정표로
                continue
            for attempt in (1, 2):   # 같은 곳에 연달아 묻지 않게 간격, 429 면 한 번만 더 (우회 아님 — 기다렸다 다시)
                time.sleep(1.5 if attempt == 1 else 20)
                try:
                    got += SPECIAL.get(f.get("id"), fetch)(f, now, hours)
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
    fred = next((f for f in c.get("feeds", {}).get("official", []) if f.get("id") == "fred"), None)
    if fred and has_key(fred):
        try:
            seen = {(str(x["date"]), x["what"]) for x in cal}
            cal += [x for x in fred_calendar(fred, today) if (x["date"], x["what"]) not in seen]
            cal.sort(key=lambda x: str(x["date"]))
        except Exception as e:  # noqa: BLE001
            skipped.append({**fred, "layer": "official", "status": f"오류 {str(e)[:60]}"})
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
