"""시세 데이터 — 그래프에 실제 가격을 쓰기 위해.

기본 소스: Yahoo Finance 차트 데이터(공개 엔드포인트, 비공식 API). 미국(NVDA)·한국(005930.KS, 000660.KS)
지수(^IXIC, ^GSPC, ^SOX, ^KS11) 모두 된다. 응답은 프로젝트 01_research/prices/ 에 캐시해 재현 가능하게 둔다.
다른 소스로 바꾸려면 fetch() 만 교체하면 된다 (반환 형식: [{date, open, high, low, close}]).
주의: 비공식 엔드포인트라 형식이 바뀌거나 막힐 수 있다. 막히면 카드의 items(수동 값)로 대체된다.
"""
from __future__ import annotations

import json
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

INTERVAL = {"5d": "1h", "1mo": "1d", "3mo": "1d", "6mo": "1d", "1y": "1wk", "2y": "1wk", "5y": "1mo", "10y": "1mo"}


def fetch(ticker: str, period: str = "6mo", cache_dir: Path | None = None,
          start: str = "", end: str = "") -> list[dict]:
    """start/end(YYYY-MM-DD)를 주면 그 기간(과거 사례: 2000년 시스코 등), 아니면 오늘까지 period."""
    period = period if period in INTERVAL else "6mo"
    if start:
        t0 = int(datetime.strptime(start, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp())
        t1 = int(datetime.strptime(end, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp()) if end \
            else int(datetime.now(timezone.utc).timestamp())
        days = (t1 - t0) / 86400
        iv = "1d" if days <= 200 else "1wk" if days <= 3 * 366 else "1mo"
        key, q = f"{start}_{end or 'now'}", f"period1={t0}&period2={t1}&interval={iv}"
    else:
        key, q = period, f"range={period}&interval={INTERVAL[period]}"
    cache = cache_dir / f"{ticker.replace('^', 'IDX_')}_{key}.json" if cache_dir else None
    if cache and cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.request.quote(ticker)}?{q}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 ytflow"}), timeout=20) as r:
            res = json.loads(r.read())["chart"]["result"][0]
    except Exception as e:
        print(f"  ! 시세 실패 {ticker}: {str(e)[:80]}")
        return []
    q = res["indicators"]["quote"][0]
    rows = []
    for i, ts in enumerate(res.get("timestamp") or []):
        o, h, l, c = (q.get(k, [None])[i] for k in ("open", "high", "low", "close"))
        if None in (o, h, l, c):
            continue
        rows.append({"date": datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d"),
                     "open": round(o, 2), "high": round(h, 2), "low": round(l, 2), "close": round(c, 2)})
    meta = res.get("meta", {})
    if rows and cache:
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
        (cache.with_suffix(".meta.json")).write_text(json.dumps(
            {"ticker": ticker, "currency": meta.get("currency"), "source": "Yahoo Finance chart",
             "fetched": datetime.now(timezone.utc).isoformat()}, ensure_ascii=False), encoding="utf-8")
    return rows


def currency(ticker: str, cache_dir: Path | None = None) -> str:
    if ticker.startswith("^"):  # 지수(코스피 ^KS11, 나스닥 ^IXIC)는 통화가 아니라 포인트
        return "PT"
    if cache_dir:
        for f in cache_dir.glob(f"{ticker.replace('^', 'IDX_')}_*.meta.json"):
            return json.loads(f.read_text()).get("currency") or ""
    return "KRW" if ticker.endswith((".KS", ".KQ")) else "USD"


def fmt_price(v: float, cur: str) -> str:
    if cur == "PT":
        return f"{v:,.2f}"
    if cur == "KRW":
        return f"{v:,.0f}원"
    if cur in ("USD", ""):
        return f"${v:,.2f}" if v < 1000 else f"{v:,.0f}"
    return f"{v:,.2f}"


# 지수 이름 (레이더의 '큰 날' 판단·생태계 훑기에서 같이 씀)
INDICES = [("^GSPC", "S&P 500", "us"), ("^IXIC", "나스닥", "us"), ("^DJI", "다우", "us"), ("^SOX", "필라델피아 반도체", "us"),
           ("^VIX", "VIX(변동성)", "us"), ("^KS11", "코스피", "kr"), ("^KQ11", "코스닥", "kr"),
           ("KRW=X", "원/달러 환율", "fx"), ("^TNX", "미 10년물 금리", "rate")]


def closed(ticker: str, date: str) -> bool:
    """그 날짜의 장이 이미 끝났나 (장중 값은 '마감'이 아님). 한국 15:30 KST, 미국 16:00 ET(≈21:00 UTC), 그 밖은 하루 지나면."""
    now_utc = datetime.now(timezone.utc)
    if ticker.endswith((".KS", ".KQ")) or ticker in ("^KS11", "^KQ11"):
        end = datetime.fromisoformat(date).replace(hour=6, minute=30, tzinfo=timezone.utc)
    elif ticker.endswith(("=X", "=F", "-USD", ".T", ".TW", ".PA")):
        end = datetime.fromisoformat(date).replace(tzinfo=timezone.utc) + timedelta(days=1)
    else:
        end = datetime.fromisoformat(date).replace(hour=21, minute=15, tzinfo=timezone.utc)
    return now_utc >= end


def last_change(rows: list[dict], day: str, ticker: str = "") -> dict | None:
    """day(YYYY-MM-DD) 이하, 장이 끝난 가장 최근 거래일의 종가와 그 전 거래일 대비 등락."""
    rows = [r for r in rows if r["date"] <= day and (not ticker or closed(ticker, r["date"]))]
    if len(rows) < 2:
        return None
    a, b = rows[-2], rows[-1]
    return {"date": b["date"], "close": b["close"], "prev": a["close"], "pct": round((b["close"] / a["close"] - 1) * 100, 2)}
