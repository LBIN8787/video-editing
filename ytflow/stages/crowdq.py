"""시장 궁금증 레이더 — 커뮤니티·X·검색어에서 사람들이 묻고·헷갈리고·놓치는 것을 모은다 (docs/81).

    python -m ytflow crowd-q                       # 검색 자동완성 + 브라우저로 읽은 것(있으면) → inbox/crowd-questions/<날짜>.md
    python -m ytflow crowd-q --plan                # 브라우저로 읽을 곳(X 검색·클리앙)과 읽는 스크립트만 출력
    python -m ytflow crowd-q --yt "메모리 가격"     # + 같은 주제 큰 유튜브 영상 댓글 (viewer-q 를 함께 돌림)

2026-11-30 사용자: "주기적으로 커뮤니티나 x에서 사람들이 주로 궁금해하는 시장의 궁금증이나 궁금해 하는 주제
잘 모르거나 오해하는 부분 간과하는 부분 등 이들의 니즈와 놓치고 있는 부분을 파악해줘 매크로 드로이드를 사용해도
좋고 내 계정을 활용해도 좋아"

어디서 무엇을 (봇 차단·robots 금지는 우회하지 않음 — docs/81 §2):
- 검색 자동완성(Google, 키 없음): '주식 왜 …', '환율 오르면 …' 처럼 사람들이 실제로 치는 질문.
- X·클리앙 주식한당: 스크립트 접근은 막혀 있어서 **사용자의 Chrome(로그인된 본인 계정)** 으로 에이전트가 몇 화면만
  읽는다(정기 작업 단계). 읽은 결과를 inbox/crowd-questions/<날짜>-browser/<곳>.json 에 두면 이 명령이 합친다.
- 유튜브 댓글: viewer-q (manual/09 §3-0-4) 그대로.
- 휴대폰: MacroDroid `[주제메모]`·`[링크메모]` 에 `#궁금` 을 달면 뉴스레터 수집이 시장 칸에 넣는다(docs/80) — 선택.

이 명령은 모으기만 한다. 오해·헷갈림·의문·간과·니즈로 나누고 주제로 올리는 판단은 에이전트가
inbox/viewer-questions/ledger.md(질문 장부)와 needs.md(니즈 지도)에 한다. 원본 모음은 커밋하지 않고 작성자도 남기지 않는다.
"""
from __future__ import annotations

import datetime as dt
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

from .. import config

OUT = config.ROOT / "inbox" / "crowd-questions"
KST = dt.timezone(dt.timedelta(hours=9))

# 사람들이 치는 질문의 앞부분 × 시장 낱말. 늘리려면 여기 한 줄.
SUBJECTS = ["주식", "코스피", "코스닥", "미국주식", "나스닥", "환율", "금리", "채권", "반도체", "삼성전자", "하이닉스",
            "엔비디아", "SOXL", "레버리지 ETF", "증안펀드", "공매도", "배당", "비트코인", "금값", "국민연금"]
TAILS = ["왜", "이유", "하면", "언제", "뜻", "전망", "사도 되나", "망하면"]

# 브라우저(사용자 Chrome)로 읽을 곳. {since} 는 7일 전 날짜.
X_QUERIES = [
    "(주식 OR 증시 OR 코스피 OR 환율 OR 금리 OR 반도체) (왜 OR 궁금 OR 헷갈 OR 이해가 OR 모르겠) lang:ko min_faves:10 since:{since} -filter:replies",
    "(주식 OR 코스피 OR 미장 OR 국장) (오해 OR 착각 OR 잘못 알 OR 사실은 OR 많이들 모르) lang:ko min_faves:10 since:{since} -filter:replies",
    "(레버리지 OR SOXL OR TQQQ OR 증안펀드 OR 공매도 OR 환율) lang:ko min_faves:30 since:{since} -filter:replies",
    # 뜨거운 논쟁: 맞서는 말이 붙는 주제 (2026-11-30 사용자: "사람들이 주로 토론하거나 뜨거운 주제들이 있다면 이에 대한 인사이트 등도 다룰 예정")
    "(반도체 OR 코스피 OR AI OR 메모리 OR 증시 OR 엔비디아) (버블 OR 고점 OR 바닥 OR 끝났 OR 논쟁 OR 반박 OR 의견) lang:ko min_faves:50 since:{since} -filter:replies",
    "(stock market OR stocks OR fed OR bond yields OR semis) (why OR confused OR \"explain\" OR misunderst) lang:en min_faves:200 since:{since} -filter:replies",
]
COMMUNITY = {"clien": "https://www.clien.net/service/board/cm_stock"}
# 브라우저에서 돌리는 스크립트. X 는 화면 밖 글을 지우므로 스크롤할 때마다 COLLECT 로 모으고 마지막에 DUMP.
# DUMP 는 모은 것을 화면에 JSON 한 덩어리로 바꿔 놓는다(새로 고치면 원래대로) → get_page_text 로 통째로 읽어 저장.
JS_X_COLLECT = ("window.__cq=window.__cq||{};document.querySelectorAll('article').forEach(a=>{"
                "const t=a.querySelector('[data-testid=tweetText]');const tm=a.querySelector('time');if(!t||!tm)return;"
                "const g=(a.querySelector('[role=group]')||{getAttribute:()=>''}).getAttribute('aria-label')||'';"
                r"const n=k=>{const m=g.match(new RegExp('([\\d,]+) '+k));return m?+m[1].replace(/,/g,''):0};"
                r"const x=t.innerText.replace(/\s+/g,' ').slice(0,280);"
                "window.__cq[x.slice(0,60)]={at:tm.getAttribute('datetime').slice(0,10),likes:n('like'),rt:n('repost'),"
                "replies:n('repl'),views:n('view'),text:x}});Object.keys(window.__cq).length")
JS_CLIEN_COLLECT = ("window.__cq=window.__cq||{};document.querySelectorAll('.list_item.symph_row').forEach(r=>{"
                    "const t=(r.querySelector('.subject_fixed')||{}).title;if(!t)return;window.__cq[t]={title:t,"
                    "hit:(r.querySelector('.hit')||{}).innerText,re:(r.querySelector('.rSymph05')||{}).innerText||'0',"
                    "at:((r.querySelector('.timestamp')||{}).innerText||'').slice(0,10)}});Object.keys(window.__cq).length")
JS_DUMP = ("(()=>{const d=JSON.stringify(Object.values(window.__cq||{}));const p=document.createElement('pre');"
           "p.textContent=d;const m=document.createElement('main');m.appendChild(p);document.body.innerHTML='';"
           "document.body.appendChild(m);return d.length})()")


def now() -> dt.datetime:
    return dt.datetime.now(KST)


def plan() -> dict:
    since = (now() - dt.timedelta(days=7)).strftime("%Y-%m-%d")
    xs = [{"name": f"x{i + 1}", "url": "https://x.com/search?f=top&q=" + urllib.parse.quote(q.format(since=since)),
           "collect": JS_X_COLLECT, "scrolls": 3} for i, q in enumerate(X_QUERIES)]
    cs = [{"name": k, "url": u, "collect": JS_CLIEN_COLLECT, "scrolls": 0} for k, u in COMMUNITY.items()]
    return {"save_to": str((OUT / f"{now():%Y%m%d}-browser").relative_to(config.ROOT)).replace("\\", "/"),
            "rules": "사용자 Chrome 에서 읽기만 (글쓰기·좋아요·팔로우 금지). 곳마다 한 화면 + 아래로 몇 번만. "
                     "로그인 화면·봇 확인이 뜨면 그 곳은 건너뜀. 결과 배열을 <save_to>/<name>.json 으로 저장.",
            "steps": "곳마다: navigate → 4초 → collect → (스크롤 10칸 → 2초 → collect) × scrolls → dump → get_page_text 의 JSON 을 "
                     "<save_to>/<name>.json 으로 Write. 다음 곳으로 가기 전 navigate 하면 window.__cq 는 비워짐.",
            "dump": JS_DUMP, "places": xs + cs}


def suggest(q: str) -> list[str]:
    url = "https://suggestqueries.google.com/complete/search?client=firefox&hl=ko&gl=kr&q=" + urllib.parse.quote(q)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "ytflow-crowd-q"}), timeout=10) as r:
            data = json.loads(r.read().decode("utf-8", "replace"))
        return [s for s in data[1] if s.strip() != q]
    except Exception as e:  # 막히면 건너뜀
        print(f"[crowd-q] 자동완성 실패 '{q}': {str(e)[:80]}")
        return []


def suggestions() -> dict[str, list[str]]:
    out = {}
    for s in SUBJECTS:
        for t in TAILS:
            q = f"{s} {t}"
            out[q] = suggest(q)
            time.sleep(0.4)
    return out


def browser_rows(day: str) -> dict[str, list]:
    d = OUT / f"{day}-browser"
    rows = {}
    for f in sorted(d.glob("*.json")) if d.exists() else []:
        try:
            rows[f.stem] = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print(f"[crowd-q] 읽지 못함: {f.name}")
    return rows


def _likes(r) -> int:
    if isinstance(r, dict):
        if isinstance(r.get("likes"), int):
            return r["likes"]
        stats = r.get("stats", "")
    else:
        stats = r
    for part in (stats or "").split(","):
        p = part.strip()
        if p.endswith("likes") or p.endswith("like"):
            try:
                return int(p.split()[0].replace(",", ""))
            except ValueError:
                return 0
    return 0


def run(do_suggest: bool = True, yt: list[str] | None = None) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    day = now().strftime("%Y%m%d")
    sug = suggestions() if do_suggest else {}
    br = browser_rows(day)
    vq_note = ""
    if yt:
        try:
            from . import viewerq
            p = viewerq.run("market", yt, [])
            vq_note = f"유튜브 댓글은 `{p.relative_to(config.ROOT).as_posix()}` (viewer-q, 검색어: {', '.join(yt)})"
        except Exception as e:  # 토큰·할당량 문제 — 나머지는 계속
            vq_note = f"유튜브 댓글 못 모음: {str(e)[:120]}"
    (OUT / f"{day}.json").write_text(json.dumps({"made": now().isoformat(timespec="minutes"), "suggest": sug,
                                                 "browser": br, "youtube": vq_note}, ensure_ascii=False, indent=1),
                                     encoding="utf-8")
    L = [f"# 시장 궁금증 모음 — {now():%Y-%m-%d %H:%M}", "",
         "분류·판단은 `inbox/viewer-questions/ledger.md` 머리말대로(🔀 오해 · 🌀 헷갈림 · ❓ 의문 · 🙈 간과 · 🎯 니즈 · 🔥 논쟁), "
         "주간 정리는 `needs.md`. 이 파일은 커밋하지 않음. 글은 단서 — 사실은 1차 출처로.", ""]
    if sug:
        L += ["## 1. 검색 자동완성 — 사람들이 실제로 치는 질문", ""]
        seen = set()
        for q, ss in sug.items():
            ss = [s for s in ss if s not in seen]
            seen.update(ss)
            if ss:
                L.append(f"- **{q}** → " + " · ".join(ss[:8]))
        L.append("")
    for name, rows in br.items():
        if name.startswith("x"):
            L += [f"## 2. X — {name} (좋아요 순)", ""]
            for r in sorted(rows, key=lambda r: -_likes(r))[:25]:
                t = " ".join((r.get("text") or "").split())[:300]
                L.append(f"- ♥{_likes(r)} · 답글 {r.get('replies', '?')} · 조회 {r.get('views', '?')} · {(r.get('at') or '')[:10]} — {t}")
        else:
            L += [f"## 3. 커뮤니티 — {name} (조회 순)", ""]
            for r in sorted(rows, key=lambda r: -int(str(r.get("hit") or "0").replace(",", "") or 0))[:30]:
                L.append(f"- 조회 {r.get('hit', '?')} · 댓글 {r.get('re') or 0} · {(r.get('at') or '')[:10]} — {r.get('title')}")
        L.append("")
    if not br:
        L += ["## 2·3. X·커뮤니티 — 아직 없음", "", "`python -m ytflow crowd-q --plan` 의 곳을 Chrome 으로 읽어 저장한 뒤 다시 실행.", ""]
    if vq_note:
        L += ["## 4. 유튜브 댓글", "", vq_note, ""]
    p = OUT / f"{day}.md"
    p.write_text("\n".join(L), encoding="utf-8")
    print(f"[crowd-q] 자동완성 {sum(len(v) for v in sug.values())} · 브라우저 {sum(len(v) for v in br.values())}"
          f" ({', '.join(br) or '없음'}) → {p.relative_to(config.ROOT).as_posix()}")
    return p
