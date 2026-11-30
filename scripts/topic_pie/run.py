"""경제·AI 유튜브 전체 파이: 검색 → 채널 → 채널별 최근 영상 배수 → 주제 분류."""
import sys, json, re, statistics, collections, concurrent.futures as cf
sys.path.insert(0, sys.argv[1])
from ytflow import yt
OUT = sys.argv[2]
Q = {
 "AI랩": ["오픈AI 수익 적자", "앤트로픽 상장", "샘 올트먼 오픈AI 위기", "AI 기업 수익모델", "구글 제미나이 오픈AI 경쟁"],
 "AI기술": ["AI 발전 속도", "AGI 언제", "AI 스케일링 한계", "AI 에이전트 미래"],
 "AI산업영향": ["AI 일자리 대체", "AI 전력 데이터센터", "AI 버블", "AI 소프트웨어 기업 타격"],
 "반도체": ["엔비디아 주가 전망", "SK하이닉스 HBM", "삼성전자 주가 반도체", "메모리 반도체 사이클"],
 "매크로": ["연준 금리 인상", "환율 원달러 전망", "미국 국채 금리", "경기 침체 신호", "인플레이션 물가"],
 "시장": ["코스피 폭락 이유", "미국 증시 전망", "주식 시장 버블 붕괴", "나스닥 하락"],
 "인물": ["워런 버핏", "드러켄밀러", "손정의", "일론 머스크 테슬라", "젠슨 황 인터뷰"],
 "기업": ["실적 발표 주가", "테슬라 로봇", "애플 AI", "팔란티어"],
}
BROAD = re.compile(r"KBS|MBC|SBS|EBS|tvN|JTBC|YTN|채널A|MBN|TV조선|연합뉴스|한국경제TV|매일경제|머니투데이|SBS Biz|서울경제|조선일보|중앙일보|동아일보")
def search(q):
    try: return yt.flat_playlist(f"ytsearch40:{q}", 40).get("entries", []) or []
    except Exception: return []
def chan(cid):
    try: j = yt.flat_playlist(f"https://www.youtube.com/channel/{cid}/videos", 60)
    except Exception: return {}
    vs = [{"t": e.get("title") or "", "v": e.get("view_count") or 0, "d": e.get("duration") or 0, "id": e.get("id")} for e in j.get("entries", []) or []]
    xs = [x["v"] for x in vs if x["v"]]
    med = statistics.median(xs) if xs else 0
    for x in vs: x["x"] = round(x["v"]/med, 2) if med else 0
    return {"name": j.get("channel") or j.get("uploader"), "subs": j.get("channel_follower_count"), "med": med, "videos": vs}
jobs = [(c, q) for c, qs in Q.items() for q in qs]
with cf.ThreadPoolExecutor(8) as ex: res = dict(zip(jobs, ex.map(lambda j: search(j[1]), jobs)))
json.dump({f"{c}|{q}": v for (c, q), v in res.items()}, open(f"{OUT}/search.json", "w", encoding="utf-8"), ensure_ascii=False)
agg = collections.defaultdict(lambda: {"v": 0, "n": 0, "cats": set(), "id": None})
for (c, _), es in res.items():
    for e in es:
        n = e.get("channel") or ""
        if not n or not e.get("view_count") or not e.get("channel_id"): continue
        a = agg[n]; a["v"] += e["view_count"]; a["n"] += 1; a["cats"].add(c); a["id"] = e["channel_id"]
# 개인·전문 채널: 2개 분야 이상에 걸린 채널 우선, 방송사 제외
pick = [kv for kv in sorted(agg.items(), key=lambda kv: -kv[1]["v"]) if not BROAD.search(kv[0]) and len(kv[1]["cats"]) >= 2][:45]
with cf.ThreadPoolExecutor(8) as ex: chs = dict(zip([n for n, _ in pick], ex.map(lambda kv: chan(kv[1]["id"]), pick)))
json.dump({"pick": [[n, a["v"], a["n"], sorted(a["cats"])] for n, a in pick], "channels": chs}, open(f"{OUT}/channels.json", "w", encoding="utf-8"), ensure_ascii=False)
print("channels", len([c for c in chs.values() if c]))
