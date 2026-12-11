"""급락일 다음 편 — hybrid.json · cuts.json · 발언 구간 mp4 만들기 (2026-12-11, PC 제작 단계).

실행: python projects/20261211-market-deep-selloff-two-hikes/02_script/make_hybrid.py
근거: 01_research/factsheet.md · 받아쓰기 04_assets/footage/_src/*.tr.json (faster-whisper small.en, 단어 시각)
원본: CNBC Television(PzJqTSY2nms)·Bloomberg Television(fLsZhLEA1V4) 해싯 인터뷰 12/10, 연준 공식 채널 워시 기자회견(_R5bWNkOOVY, 앞 편에서 받음)
틀: 20261210-market-deep-warsh-hike-2027 (bite·motionboard·compare·bars·versus·checklist 모양)
"""
import json
import subprocess
from pathlib import Path

P = Path(__file__).resolve().parents[1]
FD = P / "04_assets/footage"
SRC = FD / "_src"
WARSH_DIR = P.parent / "20261210-market-deep-warsh-hike-2027/04_assets/footage/_src"

SOURCES = {
    "H": {"vid": "PzJqTSY2nms", "file": SRC / "PzJqTSY2nms.mp4", "tr": SRC / "PzJqTSY2nms.tr.json", "who": "케빈 해싯", "role": "백악관 국가경제위원회(NEC) 위원장",
          "rights": "broadcast", "credit": "CNBC Television 공식 채널 (YouTube) · 인터뷰 2026.12.10", "title": "NEC Director Kevin Hassett on November CPI: 'This is a fantastic inflation number'",
          "date": "2026-12-10 (현지)", "license": "방송사 공식 채널 · 해설 곁들임 · 출처 표시", "lab": "CNBC 공식 채널 · 2026.12.10 (현지) · "},
    "B": {"vid": "fLsZhLEA1V4", "file": SRC / "fLsZhLEA1V4.mp4", "tr": SRC / "fLsZhLEA1V4.tr.json", "who": "케빈 해싯", "role": "백악관 국가경제위원회(NEC) 위원장",
          "rights": "broadcast", "credit": "Bloomberg Television 공식 채널 (YouTube) · 인터뷰 2026.12.10", "title": "CPI Shows Its a Bad Time for the Fed to Lift Rates, Hassett Says",
          "date": "2026-12-10 (현지)", "license": "방송사 공식 채널 · 해설 곁들임 · 출처 표시", "lab": "블룸버그 TV 공식 채널 · 2026.12.10 (현지) · "},
    "W": {"vid": "_R5bWNkOOVY", "file": WARSH_DIR / "R5bWNkOOVY.mp4", "tr": WARSH_DIR / "R5bWNkOOVY.tr.json", "who": "케빈 워시", "role": "연준(Fed) 의장",
          "rights": "public", "credit": "연준(Federal Reserve) 공식 유튜브 채널 · FOMC 기자회견 2026.12.09 (현지) · 미 연방정부 저작물", "title": "FOMC Press Conference, December 9, 2026",
          "date": "2026-12-09 (현지)", "license": "미 연방정부 저작물 · 공식 채널 · 출처 표시", "lab": "연준 공식 채널 · FOMC 기자회견 (2026.12.09 현지, 한국 12.10 04:30) · "},
}
WORDS = {k: [w for s in json.loads(v["tr"].read_text(encoding="utf-8")) for w in s["words"]] for k, v in SOURCES.items()}


def t_of(src, first, near):
    c = [w for w in WORDS[src] if abs(w["s"] - near) < 2.5 and w["w"].strip().lower().replace("'", "").startswith(first.lower().replace("'", ""))]
    assert c, (src, first, near)
    return min(c, key=lambda w: abs(w["s"] - near))["s"]


def end_of(src, hint):
    return [w["e"] for w in WORDS[src] if w["s"] < hint][-1]


footage, CUTS, scenes = {}, {}, []


def jclip(key, src, subs, end_hint):
    S = SOURCES[src]
    times = [t_of(src, f, n) for f, n, _, _ in subs]
    a, b = times[0], end_of(src, end_hint)
    pa, pb = max(0.0, a - 0.5), b + 0.5
    footage[key] = {"file": f"{key}.mp4", "url": f"https://www.youtube.com/watch?v={S['vid'].lstrip('_')}&t={int(pa)}",
                    "start": f"{int(pa // 60)}:{pa % 60:04.1f}", "end": f"{int(pb // 60)}:{pb % 60:04.1f}",
                    "who": S["who"], "rights": S["rights"], "credit": S["credit"], "title": S["title"], "date": S["date"], "license": S["license"]}
    out = FD / f"{key}.mp4"
    if not out.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{pa:.2f}", "-i", str(S["file"]), "-t", f"{pb - pa:.2f}",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", str(out)], check=True)
    sub = [{"t": round(times[k] - a, 2), "en": en, "ko": ko} for k, (_, _, en, ko) in enumerate(subs)]
    return {"src": key, "lang": "en", "cuts": [{"find": u["en"], "ko": u["ko"]} for u in sub]}, \
        [{"key": sub[0]["en"], "start": round(a - pa, 2), "end": round(b - pa, 2), "score": 1, "subs": sub}]


def add(sc, ch, cut=None):
    sc["chapter"] = ch
    sc["id"] = len(scenes) + 1
    scenes.append(sc)
    if cut:
        CUTS[str(sc["id"])] = cut


def D(situation, pick, why, intent, refs=None, over=(), differs=None):
    d = {"situation": situation, "pick": pick, "why": why, "intent": intent,
         "refs": refs or ["manual/templates/market-analysis.md#4"], "over": [{"id": a, "why_not": b} for a, b in over]}
    if differs:
        d["differs"] = differs
    return d


BITE_OVER = [("quote", "원본 영상이 있어 본인 목소리로 — 글 카드는 원본이 없을 때만"),
             ("motionboard", "설명 무대가 먼저 오면 내레이션이 주장을 대신 요약하게 됨 — 발언 → 의문 → 설명")]


def bite(key, src, subs, end_hint, pre, label, why, intent, ch):
    S = SOURCES[src]
    clip, cut = jclip(key, src, subs, end_hint)
    sc_extra = {}
    if src in ("H", "B"):   # 방송 화면은 자체 이름·자막 띠가 있어 위로 줄여 아래 띠를 우리 자막 자리로 (skills/market-analysis-video §2)
        clip["vf"] = "scale=1664:936,pad=1920:1080:128:0:color=0x15171c"
        sc_extra = {"show_lower": False}
    add({"type": "bite", "insight": True, "who": S["who"], "role": S["role"], "label": S["lab"] + label,
         "clip": clip, "show_en": True, "beats": [{"say": pre}], "when": "2026년 12월 10일 12월 9일 11월 12월 11일", **sc_extra,
         "decide": D("said", "bite", why, intent, None, BITE_OVER)}, ch, cut)


# ═════════════ 기 — 붙잡기 (질문·결론 먼저) ═════════════
bite("h_bad_time", "B", [
    ("And", 64.5, "I think that in monetary theory, when you get a supply shock, then it's not the case that everybody believes that the Fed should hike rates when you see a supply shock.",
     "통화이론으로 보면, 공급 충격이 왔을 때 연준이 금리를 올려야 한다고 모두가 믿는 것은 아닙니다."),
    ("And", 73.3, "And I think we're seeing right now that the supply shock is nearing an end because energy prices have come down so much.",
     "지금은 에너지 가격이 크게 내려서 공급 충격이 끝나 가고 있다고 봅니다."),
    ("And", 78.5, "And so I think that it's really kind of a bad time to be lifting rates because the economy and energy prices are doing the inflation fighting for us.",
     "그래서 지금은 금리를 올리기에 꽤 나쁜 때라고 생각합니다. 경제와 에너지 가격이 우리 대신 물가와 싸우고 있으니까요.")], 86.9,
    "12월 10일, 연준이 금리를 올린 바로 다음 날입니다. 백악관 국가경제위원회의 케빈 해싯 위원장이 블룸버그 방송에서 11월 물가 지표를 놓고 이렇게 말했습니다.",
    "입장: 지금은 금리를 올리기 나쁜 때 — 에너지 가격이 대신 물가와 싸운다",
    "기 = 결론이 분명한 이름 있는 사람의 말로 연다 — 인상 다음 날 백악관 경제 수장의 '지금은 올릴 때가 아니다'", "첫 장면: 해싯의 결론 발언", 0)

bite("h_cond", "B", [
    ("And", 306.8, "And I think Mike would agree that if you had two or three more months that looked exactly like this, that the odds of the Fed doing both of those rate hikes would be reduced significantly in financial markets.",
     "진행자도 동의하겠지만, 이런 달이 두세 번 더 나오면 연준이 두 번 모두 올릴 가능성이 금융시장에서 크게 줄어들 겁니다.")], 315.8,
    "같은 인터뷰에서 진행자가 연준의 내년 두 번 인상이 실수라는 말이냐고 묻자, 해싯은 조건을 달았습니다.",
    "입장: 이런 달이 두세 번 더 나오면 시장이 매긴 두 번 인상 확률이 크게 준다",
    "기 = 결론 바로 뒤 해싯 본인의 조건 — 영상 전체의 질문이 걸린 문장을 원본으로 먼저", "해싯의 조건(원본)", 0)

bite("w_test", "W", [
    ("Inflation's", 1478.9, "Inflation's too high, and our job is to get it down.", "인플레이션은 너무 높고, 우리 일은 그것을 낮추는 것입니다."),
    ("But", 1482.2, "But I don't believe that the inflation situation is deteriorating.", "다만 인플레이션 상황이 나빠지고 있다고는 보지 않습니다."),
    ("We", 1491.3, "We have begun to bring it down through the transmission mechanisms in financial markets,", "금융시장을 통한 경로로 낮추기 시작했고,"),
    ("and", 1497.1, "and the test is what will we see in the real economy in 2027.", "시험은 2027년 실물경제에서 무엇이 보이느냐입니다.")], 1501.4,
    "하루 앞서, 금리를 올린 쪽의 말은 달랐습니다. 기자회견에서 케빈 워시 연준 의장은 물가를 이렇게 말했습니다.",
    "입장: 물가는 너무 높지만 나빠지진 않았고, 시험은 2027년",
    "그와 부딪히는 말 = 인상 당사자 본인의 물가 진단 — 같은 대상(인상의 때)에 반대 결론을 하루 간격으로", "질문의 긴장: 올리는 쪽의 말", 0)

add({"type": "motionboard", "title": "질문 하나 — 그리고 먼저 답",
     "label": "12/10 마감: TheStreet Pro·CBS 뉴스 · 점도표: 연준 경제전망요약(SEP) 2026.12.9 · 근원 월 0.2% 기준은 CPI 산수이고 기준 숫자는 계산(가설) · 일정: BLS CPI 발표 일정·연준 FOMC 달력",
     "els": {
         "c1": {"kind": "card", "x": 480, "y": 300, "icon": "trending-up", "label": "12월 10일 나스닥", "value": "-3.0% (반도체 -4.7%)", "w": 520},
         "c2": {"kind": "card", "x": 1380, "y": 300, "icon": "landmark", "label": "연준 점도표 중간값", "value": "내년 두 번 더 인상", "w": 520},
         "q": {"kind": "text", "x": 960, "y": 520, "text": "그 두 번은 어떤 숫자가 나오면 사라지나?", "size": 58},
         "a1": {"kind": "card", "x": 480, "y": 730, "icon": "scale", "label": "12월부터 석 달, 근원 월 0.2% 안팎", "value": "시장이 매긴 두 번이 줄 수 있음", "w": 600},
         "a2": {"kind": "card", "x": 1380, "y": 730, "icon": "activity", "label": "월 0.3% 근처로 복귀", "value": "두 번 그대로", "w": 600},
         "a3": {"kind": "text", "x": 960, "y": 890, "text": "첫 시험 1월 13일 · 석 달이 차는 날 3월 10일", "size": 44, "color": "red"},
         "qb": {"kind": "brush", "pts": [[420, 600], [1500, 600]], "width": 12}},
     "beats": [
         {"say": "12월 10일 미국 증시는 크게 빠졌고, 연준은 내년에도 두 번 더 올리겠다는 그림을 내놓았습니다. 반도체나 나스닥을 들고 있다면, 이 두 번이 정말 오는지가 걱정입니다.",
          "do": ["c1", "c2"], "at": {"c1": "증시는", "c2": "내년에도"}},
         {"say": "이 영상의 질문은 하나입니다. 그 두 번은 어떤 숫자가 나오면 사라지는가?", "do": ["q", "qb"], "at": {"q": "질문은", "qb": "어떤 숫자가"}},
         {"say": "먼저 답부터 말씀드리겠습니다. 해싯의 조건은 11월 같은 숫자가 두세 번 더 나오는 것이고, 연준 의장의 조건은 근원 물가가 분명히, 충분한 속도로 내려오는 것입니다. 11월 근원은 0.2%였습니다. 가설로는 12월부터 석 달, 근원이 0.2% 안팎으로 이어지면 시장이 매긴 두 번이 줄 수 있고, 0.3% 근처로 돌아가면 그대로 갑니다. 첫 시험은 1월 13일이고, 석 달이 차는 날은 3월 10일입니다.",
          "do": ["a1", "a2", "a3"], "at": {"a1": "0.2% 안팎이", "a2": "0.3% 근처로", "a3": "첫 시험은"},
          "hold": "열기의 답 박자 — 결론 문장을 끝까지 듣는 곳"}],
     "decide": D("explain", "motionboard", "열기의 마지막 — 질문 한 줄과 결론을 먼저, 이어지는 장에서 하나씩 근거를 대기 위한 지도",
                 "시청자가 질문·사실·조건부 결론을 한 화면에서 쥐고 1장으로 간다", None,
                 [("checklist", "목록은 질문과 사실, 결론의 위계가 안 보임"), ("bignum", "큰 숫자 하나로는 조건부 결론이 안 보임")])}, 0)

# ═════════════ 승 1 — 해싯의 읽기 ═════════════
add({"type": "bars", "title": "12월 10일 미국 증시 · 12월 11일 한국 장중 낙폭 (%)", "unit": "%", "emph": 1, "skin": "dark-doc",
     "label": "한국 장중: CNBC 12/10 라이브(9:21 PM ET 판, 한국 12/11 11시대) — 종가 아님 · TheStreet Pro(12/10 5:48 PM ET)·CBS 뉴스(12/10 6:05 PM ET) 마감 · S&P500 7,047 · 나스닥 종합 23,334 · 다우 49,149 · 필라델피아 반도체지수 낙폭",
     "items": [{"label": "나스닥", "value": 3.0, "text": "-3.0%", "t": "나스닥"},
               {"label": "필라델피아 반도체", "value": 4.7, "text": "-4.7%", "t": "반도체"},
               {"label": "SK하이닉스 (한국 장중)", "value": 7.0, "text": "-7%", "t": "하이닉스"},
               {"label": "삼성전자 (한국 장중)", "value": 5.0, "text": "-5%", "t": "삼성전자"}],
     "beats": [
         {"say": "그날 마감입니다. 반도체 지수가 4.7%로 가장 크게 빠졌고, 나스닥이 3.0% 빠졌습니다."},
         {"say": "한국 시장도 12월 11일 장중에 SK하이닉스가 7%, 삼성전자가 5% 안팎 내렸다고 CNBC가 전했습니다. 종가가 아닌 장중 숫자입니다.",
          "hold": "마무리 박자 — 겹친 이유를 끝까지 듣는 곳, 네 막대는 이미 놓여 있음"}],
     "decide": D("ratio", "bars", "같은 단위(%) 네 값 — 반도체가 가장 크게 빠졌다는 것을 길이 차이로", "그날 낙폭의 크기를 잡고 질문의 무게를 느끼게 한다", ["manual/README.md#3"],
                 [("compare", "항목이 지수 하나의 같은 단위라 표보다 막대"), ("bignum", "큰 숫자 하나로는 지수 간 비교가 안 보임")])}, 0)

add({"type": "chapter", "num": "1", "title": "해싯의 읽기: 6개월이면 1.9%", "icon": "activity", "look": "photo", "bg": "photo", "bg_src": "h_six",
     "beats": [{"say": "해싯의 숫자는 맞지만, 6개월이라는 창은 가장 낮게 나오는 자리입니다. 그 이유를 차례로 보겠습니다."}]}, 1)

add({"type": "compare", "title": "11월 CPI — 한 달 전보다, 1년 전보다",
     "label": "미 노동통계국(BLS) 11월 CPI 발표 2026.12.10 08:30 ET(한국 22:30) · 계절조정 전월 대비, 12개월은 비조정 · 근원 = 식품·에너지 제외 · 출처 bls.gov/news.release/cpi.nr0.htm",
     "cols": ["한 달 전보다", "1년 전보다"], "row_h": 130,
     "rows": [{"label": "전체 물가", "a": "-0.1%", "b": "+3.7%"},
              {"label": "근원 물가", "a": "+0.2%", "b": "+2.9%"},
              {"label": "휘발유", "a": "-8.6%", "b": "+22.2%"}],
     "beats": [
         {"say": "그날 아침 나온 11월 CPI입니다. 한 달 전보다 전체 물가는 0.1% 내렸는데, 휘발유가 8.6% 내린 덕입니다.", "upto": 1},
         {"say": "식품과 에너지를 뺀 근원 물가는 한 달에 0.2% 올랐고, 1년으로는 2.9%입니다.", "upto": 2},
         {"say": "그런데 1년 전과 비교하면 전체 물가는 아직 3.7% 높습니다. 같은 숫자를 해싯은 환상적이라 했고, 미국 매체의 보도는 끈질긴 물가와 금리 인상 우려를 제목으로 올렸습니다.", "upto": 3, "show_result": True}],
     "skin": "dark-doc",
     "decide": D("ratio", "compare", "같은 CPI 세 항목을 한 달·1년 두 기준으로 — 같은 숫자의 두 읽기가 어디서 갈리는지의 출발점",
                 "전체·근원·휘발유가 서로 다른 얘기를 한다는 것", ["manual/README.md#3"],
                 [("bars", "항목마다 방향이 다르고(마이너스·플러스) 두 기준이라 표가 빠름"), ("bignum", "숫자 하나로는 두 기준의 차이가 안 보임")],
                 "앞 bars 는 지수 낙폭 한 줄, 여기는 같은 CPI 세 항목을 두 기준(한 달·1년)으로 — 뜻이 다름")}, 1)

add({"type": "bars", "title": "근원 물가 월 변화를 연율로 바꾸면 (%)", "unit": "%", "emph": 1, "skin": "dark-doc",
     "label": "산수: 월 0.2% → (1.002)^12 − 1 = 2.43% · 월 0.3% → 3.66% · 연 2.0% = 월 약 0.165% · CPI 기준 계산이며 연준이 보는 PCE 로 그대로 옮기지 않음(근원 12개월 CPI 2.9%·PCE 3.3%)",
     "items": [{"label": "연 2% 목표 (월 0.17%)", "value": 2.0, "text": "2.0%", "t": "목표"},
               {"label": "월 0.2%", "value": 2.4, "text": "2.4%", "t": "0.2%"},
               {"label": "월 0.3%", "value": 3.7, "text": "3.7%", "t": "0.3%"}],
     "beats": [
         {"say": "먼저 숫자를 읽는 법입니다. 근원 물가가 한 달에 0.2% 오르면 1년으로는 2.4%, 0.3%면 3.7%입니다. 연 2%는 한 달에 0.17% 정도입니다."},
         {"say": "그래서 이 영상에서는 한 달 0.2%와 0.3%의 차이를 계속 보게 됩니다.", "hold": "마무리 박자 — 기준 문장을 끝까지 듣는 곳"}],
     "decide": D("ratio", "bars", "같은 단위(연율 %) 세 값 — 월 0.2와 0.3의 차이가 연율로 얼마인지 길이로", "가름 숫자를 개인 계좌의 감각(연율)으로 옮긴다", ["manual/README.md#3"],
                 [("compare", "항목이 세 개뿐이고 같은 단위"), ("bignum", "큰 숫자 하나로는 세 값의 차이가 안 보임")],
                 "앞 bars(월별 시간 순서)와 달리 월→연 환산 세 값")}, 1)

bite("h_six", "H", [
    ("And", 110.4, "And the point is just that if you look at, say, the top line over the last six months, it's annualized 1.9%.",
     "핵심은, 전체 물가를 최근 6개월로 보면 연율로 1.9%라는 겁니다."),
    ("So", 117.4, "So over the last six months, top line inflation in the U.S. has gone all the way down to 1.9%.",
     "6개월 동안 미국의 전체 물가 상승률이 1.9%까지 내려왔습니다."),
    ("But", 122.9, "But because you're using year over year numbers, then what you keep doing is looking at the points where prices were going up a lot because gas prices were going up.",
     "그런데 1년 단위 숫자를 쓰면, 휘발유가 올라 물가가 많이 오르던 시기를 계속 평균에 넣게 됩니다.")], 131.0,
    "CNBC 인터뷰입니다. 진행자가 11월 물가에도 여전히 인플레이션 문제가 있지 않느냐고 묻자, 해싯은 이렇게 답했습니다.",
    "입장: 전체 물가는 6개월로 보면 연 1.9%, 1년 숫자는 지난 봄이 섞여 낡았다",
    "근거 — 그의 결론을 받치는 숫자(6개월 1.9%)를 본인 입으로", "해싯의 근거 숫자", 1)

add({"type": "motionboard", "title": "해싯의 논리 — 세 고리",
     "label": "해싯 인터뷰(CNBC·블룸버그 2026.12.10) · 3~5월 석 달 연율 8.2%·6개월 1.94%는 FRED CPIAUCSL 계절조정 지수로 계산 · 에너지가 돌아오지 않는다는 전제는 확인된 사실이 아님",
     "els": {
         "l1": {"kind": "card", "x": 360, "y": 400, "icon": "factory", "label": "① 봄에 에너지가 뛰었다", "value": "3~5월 연율 8.2% (계산)", "w": 500},
         "l2": {"kind": "card", "x": 960, "y": 400, "icon": "activity", "label": "② 에너지가 내려 6개월은 낮다", "value": "연율 1.94% (계산, 맞음)", "w": 500},
         "l3": {"kind": "card", "x": 1560, "y": 400, "icon": "scale", "label": "③ 그러니 지금 올릴 때가 아니다", "value": "에너지가 안 돌아온다면", "w": 500},
         "e1": {"kind": "arrow", "from": "l1", "to": "l2", "label": ""},
         "e2": {"kind": "arrow", "from": "l2", "to": "l3", "label": ""},
         "ok": {"kind": "text", "x": 660, "y": 760, "text": "①② 숫자로 확인됨", "size": 46},
         "q": {"kind": "text", "x": 1480, "y": 760, "text": "③ 조건이 붙음", "size": 46, "color": "red"},
         "b1": {"kind": "brush", "pts": [[260, 840], [1060, 840]], "width": 12}},
     "beats": [
         {"say": "해싯의 논리는 세 고리입니다. 첫째, 봄에 에너지 값이 뛰어 물가를 밀어 올렸습니다. 둘째, 에너지가 내려서 6개월로 보면 물가가 낮습니다.",
          "do": ["l1", "e1", "l2"], "at": {"l1": "첫째", "e1": "에너지가 내려서", "l2": "6개월로"}},
         {"say": "셋째, 그러니 공급 충격이 끝나 가는 지금은 올릴 때가 아닙니다. 앞의 두 고리는 숫자로 확인됩니다. 봄 석 달은 전체 물가가 크게 뛰었고, 5월에서 11월까지 6개월은 1.94%로, 해싯의 숫자가 맞습니다.",
          "do": ["l3", "e2", "ok", "b1"], "at": {"l3": "셋째", "e2": "그러니", "ok": "앞의 두 고리는", "b1": "봄 석 달"}},
         {"say": "세 번째 고리는 에너지가 다시 오르지 않아야 서는 말입니다. 그리고 두 번째 고리의 6개월이라는 창에는 살펴볼 것이 있습니다.", "do": ["q"], "at": {"q": "세 번째 고리는"}}],
     "decide": D("explain", "motionboard", "해싯의 말을 '전제 → 그래서 → 결론' 세 고리로 풀고 고리마다 숫자로 받치는지 표시 — 주장 해부",
                 "어느 고리가 숫자로 서고 어느 고리가 조건부인지 구분해서 가져간다", ["manual/README.md#3"],
                 [("bars", "고리 사이 인과 흐름이 막대로 안 보임"), ("checklist", "순서가 아니라 인과")])}, 1)

add({"type": "bars", "title": "같은 11월 숫자, 시작점에 따른 전체 물가 연율 (%)", "unit": "%", "emph": 0, "skin": "dark-doc",
     "label": "FRED CPIAUCSL(계절조정) 직접 계산 · 연율 = (11월 지수 ÷ 시작월 지수)^(12÷개월 수) − 1 · 6개월 1.94%·5개월 3.37%·3개월 3.72%·12개월 3.73%(3~12개월 열 개 창 중 6개월이 최저) · 5월 지수 333.979는 봄 급등이 끝난 자리(6월 332.568)",
     "items": [{"label": "6개월 (5월에서)", "value": 1.9, "text": "1.9%", "t": "5월에서"},
               {"label": "5개월 (6월에서)", "value": 3.4, "text": "3.4%", "t": "6월에서"},
               {"label": "3개월 (8월에서)", "value": 3.7, "text": "3.7%", "t": "3개월"},
               {"label": "12개월", "value": 3.7, "text": "3.7%", "t": "12개월"}],
     "beats": [
         {"say": "같은 11월 숫자를 끝점에 두고, 시작점만 옮겨 보겠습니다. 5월에서 시작하면 해싯의 1.9%입니다. 5월은 봄 급등이 끝난 자리이고, 6월에 물가가 0.4% 내려서 그 하락이 창 안에 들어옵니다."},
         {"say": "한 달만 늦춰 6월에서 시작하면 3.4%입니다. 지난 3개월은 3.7%, 12개월도 3.7%입니다. 해싯의 숫자가 틀린 것이 아니라, 3개월에서 12개월까지 어떤 창을 잡아도 6개월이 가장 낮게 나오는 자리라는 뜻입니다.",
          "hold": "마무리 박자 — 창에 따라 숫자가 갈린다는 판단을 끝까지 듣는 곳"}],
     "decide": D("ratio", "bars", "같은 단위(%) 네 값 — 시작점 한 칸 차이로 숫자가 1.9에서 3.4로 뛰는 것을 길이로",
                 "6개월이라는 창의 위치가 결론을 좌우한다는 것을 계산으로 보게 한다", ["manual/README.md#3"],
                 [("compare", "열이 아니라 한 줄 시작점 비교"), ("bignum", "숫자 하나로는 창 이동이 안 보임")],
                 "앞 bars 는 지수 낙폭, 여기는 같은 지표의 시작점별 연율 — 뜻이 다름")}, 1)

bite("h_core", "H", [
    ("It's", 179.2, "It's because historically, core is a better predictor of top line than top line itself.", "역사적으로 근원이 전체 물가를 더 잘 예측하기 때문입니다."),
    ("That's", 183.7, "That's why the Fed chose to use core as its main target.", "그래서 연준이 근원을 주된 목표 지표로 삼았습니다."),
    ("But", 187.2, "But when you're at a time right now where energy prices went up and now they're coming down, then unless you're highly uncertain that prices are going to go back to where they were, energy prices, say in June, like if you think that's a high risk, well, then you should worry about core.",
     "에너지 가격이 올랐다가 내려오는 지금은, 에너지 가격이 6월 수준으로 되돌아갈 위험이 크다고 보면 그때는 근원 물가를 걱정해야 합니다."),
    ("But", 201.4, "But if you think that prices are now heading back to normal because of all the progress we've made, then you should look at the top line.",
     "하지만 우리가 해 온 일 덕에 가격이 정상으로 돌아가고 있다고 보면, 전체 물가를 봐야 합니다."),
    ("And", 207.8, "And the top line right now is below the Fed's target.", "그리고 지금 전체 물가는 연준 목표보다 낮습니다.")], 209.8,
    "해싯도 같은 인터뷰에서 연준이 왜 근원 물가를 쓰는지 인정했고, 언제 근원을 봐야 하는지 스스로 기준을 밝혔습니다.",
    "입장: 에너지가 되돌아올 위험이 크면 근원을, 아니면 전체 물가를 본다",
    "근거 — 본인이 든 기준(에너지가 돌아올 위험)이 근원 물가를 시험대로 만든다", "해싯 자신의 조건", 1)

add({"type": "bars", "title": "근원 CPI 월 변화 (%) — 연율 6개월 2.8%·3개월 3.6% (전체 물가는 1.9%~3.7%)", "unit": "%", "emph": 5, "skin": "dark-doc",
     "label": "FRED CPILFESL(계절조정) 직접 계산 · 월 변화 6월 -0.02·7월 +0.22·8월 +0.29·9월 +0.34·10월 +0.30·11월 +0.25% · 연율 환산 6개월 2.76%·3개월 3.56% · 근원 = 식품·에너지 제외 · 0.2%는 BLS 발표(소수 한 자리) 기준, FRED 계산은 0.245%",
     "items": [{"label": "6월", "value": 0.02, "text": "0.0%", "t": "6월"},
               {"label": "7월", "value": 0.2, "text": "0.2%", "t": "7월"},
               {"label": "8월", "value": 0.3, "text": "0.3%", "t": "8월"},
               {"label": "9월", "value": 0.3, "text": "0.3%", "t": "9월"},
               {"label": "10월", "value": 0.3, "text": "0.3%", "t": "10월"},
               {"label": "11월", "value": 0.2, "text": "0.2%", "t": "11월"}],
     "beats": [
         {"say": "앞서 해싯은 에너지가 되돌아갈 위험이 작다고 보니 전체 물가를 보자고 했습니다. 하지만 연준은 근원으로 셉니다. 이제 근원으로 재 보겠습니다.", "hold": "해싯의 결론에서 근원으로 넘어가는 다리 — 문장을 끝까지 듣는 곳"},
         {"say": "6월에는 거의 오르지 않았고, 7월 0.2%, 8월부터 10월까지는 석 달 내내 0.3%, 11월은 0.2%입니다.", "hold": "여섯 달 막대를 하나씩 읽는 박자 — 막대는 이미 놓여 있음"},
         {"say": "연율로 옮기면 근원은 6개월이 2.8%, 3개월이 3.6%입니다. 같은 창으로 재도 근원이 덜 출렁입니다. 그러니 연준의 셈을 바꾸려면 근원이 11월 0.2%처럼 나와야 합니다.",
          "hold": "마무리 박자 — 연율로 옮긴 계산과 판단 문장을 끝까지 듣는 곳, 여섯 막대는 이미 놓여 있음"}],
     "decide": D("ratio", "bars", "같은 단위(월 %) 여섯 달 — 0.3%대 행진과 11월 0.2%를 길이로", "해싯의 조건이 닿는 숫자가 근원 월 0.2%임을 잡는다", ["manual/README.md#3"],
                 [("chart", "가격 선이 아니라 월 변화 여섯 값"), ("compare", "열이 아니라 한 줄 시간 순서")],
                 "앞 bars(시작점별 연율)와 달리 월별 시간 순서")}, 1)

# ═════════════ 승 2 — 워시의 시험 ═════════════
add({"type": "chapter", "num": "2", "title": "워시의 시험: 분명히, 충분한 속도로", "icon": "target", "look": "photo", "bg": "photo", "bg_src": "w_speed",
     "beats": [{"say": "그럼 올리는 쪽은 어떤 숫자를 보는가. 해싯의 인터뷰 하루 전에, 워시 의장이 이미 기준을 말했습니다."}]}, 2)

bite("w_speed", "W", [
    ("My", 624.4, "My standard for policy action is the one I defined in the Jackson Hole framework.", "정책을 움직이는 제 기준은 잭슨홀에서 제가 밝힌 틀입니다."),
    ("We", 629.9, "We have to be confident that underlying inflation is moving to our objective, clearly and at sufficient speed.",
     "기저 물가가 목표를 향해, 분명하게, 충분한 속도로 움직인다는 확신이 있어야 합니다.")], 638.4,
    "하루 앞선 기자회견, 인상을 설명하는 첫머리입니다. 의장이 정책을 움직이는 기준을 이렇게 밝혔습니다.",
    "입장: 기저 물가가 분명히, 충분한 속도로 내려온다는 확신이 기준",
    "근거 — 올리는 쪽의 기준을 본인 입으로(같은 문장을 질의응답에서 한 번 더 되풀이)", "워시의 기준", 2)

add({"type": "motionboard", "title": "'분명히, 충분한 속도로'를 숫자로 옮기면",
     "label": "워시 기자회견(2026.12.9): 같은 기준 문장을 모두 발언과 질의응답에서 두 번 말함 · 세 낱말을 근원·품목의 폭·월 속도로 옮긴 것은 풀이(가설)이며 연준이 정한 숫자 기준이 아님",
     "els": {
         "s": {"kind": "text", "x": 960, "y": 250, "text": "기저 물가가 목표로, 분명히, 충분한 속도로", "size": 54},
         "k1": {"kind": "card", "x": 400, "y": 560, "icon": "activity", "label": "기저 물가", "value": "근원 — 에너지 뺀 물가", "w": 520},
         "k2": {"kind": "card", "x": 960, "y": 560, "icon": "users", "label": "분명히", "value": "오른 품목이 넓게 줄었나", "w": 520},
         "k3": {"kind": "card", "x": 1520, "y": 560, "icon": "trending-up", "label": "충분한 속도로", "value": "월 몇 %씩, 몇 달", "w": 520},
         "hyp": {"kind": "text", "x": 960, "y": 880, "text": "숫자 기준은 연준이 말하지 않음 — 이 풀이는 가설", "size": 42, "color": "red"},
         "bk": {"kind": "brush", "pts": [[200, 760], [1720, 760]], "width": 12}},
     "beats": [
         {"say": "앞서 한 말은, 숫자 하나가 내려가는 것으로는 부족하고 기저 물가가 분명히, 충분한 속도로 내려와야 한다는 뜻입니다. 이 문장을 풀어 보겠습니다.",
          "do": ["s"], "at": {"s": "앞서"}},
         {"say": "풀면, 기저 물가는 에너지처럼 널뛰는 것을 뺀 근원입니다. 분명히는 몇몇 품목이 아니라 오른 품목의 폭이 넓게 줄었느냐입니다. 충분한 속도는 한 달에 몇 퍼센트씩, 몇 달 이어지느냐입니다.",
          "do": ["k1", "k2", "k3", "bk"], "at": {"k1": "기저 물가는", "k2": "분명히는", "k3": "충분한 속도는", "bk": "몇 달"}},
         {"say": "의장은 이 기준을 숫자로 바꿔 말하지 않았습니다.", "do": ["hyp"], "at": {"hyp": "숫자로"}}],
     "decide": D("explain", "motionboard", "원본 바로 뒤 — 주장 한 줄을 다시 말하고 세 낱말을 하나씩 풀어 다음 발언이 무엇의 증거인지 보이게 함",
                 "'분명히'가 품목의 폭이라는 것을 다음 발언(52%)이 받게 한다", ["manual/README.md#3"],
                 [("checklist", "세 낱말 풀이는 목록보다 한 문장 아래 세 칸"), ("cutaway3d", "구조·공간이 아니라 말 풀이")])}, 2)

bite("w_breadth", "W", [
    ("If", 320.2, "If I were to look at the 199 individual components of PCE price measures over the past 12 months, what do we find?",
     "지난 12개월 PCE 물가를 이루는 199개 품목을 하나하나 보면 무엇이 보일까요?"),
    ("52", 329.6, "52 percent of those goods and services showed price increases above 3 percent.", "그 가운데 52%가 3%를 넘게 올랐습니다."),
    ("That", 335.5, "That is still well above the 32 percent level in the two decades that preceded the pandemic and its aftermath.",
     "팬데믹 이전 20년 동안은 32%였으니 여전히 훨씬 높습니다."),
    ("Now,", 343.4, "Now, the six-month measure has shown a bit of improvement, as did the measure I just referenced, but I wouldn't take too much from that.",
     "6개월 지표는 조금 나아졌고 앞서 말한 지표도 그랬지만, 거기서 너무 많은 것을 읽지는 않겠습니다."),
    ("It's", 351.2, "It's still telling us largely the same story.", "여전히 대체로 같은 이야기를 하고 있습니다.")], 353.5,
    "같은 기자회견에서 의장은 물가를 평균 뒤에서 어떻게 보는지, 그리고 6개월짜리 지표를 어떻게 보는지도 밝혔습니다.",
    "입장: 3% 넘게 오른 품목이 절반 넘고, 6개월 개선에는 큰 의미를 두지 않는다",
    "근거 — '분명히'의 폭 지표(52%)와, 해싯의 6개월 창에 대한 연준 의장의 하루 전 대답", "워시의 폭·6개월 답", 2)

add({"type": "compare", "title": "같은 물가, 두 사람이 보는 것 (12/9 워시 · 12/10 해싯)",
     "label": "워시 기자회견(2026.12.9, 연준 공식 채널) · 해싯 CNBC·블룸버그 인터뷰(2026.12.10) · 워시의 6개월은 PCE 기준이고 해싯의 6개월은 CPI 기준 — 지표가 달라 직접 비교가 아니라 논리의 비교",
     "cols": ["해싯", "워시"], "row_h": 150,
     "rows": [{"label": "무엇을 보나", "a": "전체 물가", "b": "근원과 품목의 폭"},
              {"label": "기간은", "a": "최근 6개월", "b": "6개월 개선엔 큰 의미 안 둠"},
              {"label": "멈추는 조건", "a": "이런 달이 두세 번", "b": "분명히, 충분한 속도로"}],
     "beats": [
         {"say": "두 사람의 기준을 나란히 놓겠습니다. 해싯은 에너지가 내린 전체 물가를 봅니다. 워시는 근원과 오른 품목의 폭을 봅니다.", "upto": 1},
         {"say": "기간도 다릅니다. 해싯은 최근 6개월로 보고, 워시는 하루 먼저, 6개월 개선에는 큰 의미를 두지 않겠다고 했습니다. 지표가 달라 직접 맞붙은 것은 아니지만, 짧은 창을 어떻게 받아들이느냐가 갈립니다. 워시의 52%도 지난 12개월 창이라, 해싯이 평균에서 빼자던 봄 급등 기간이 들어 있습니다.", "upto": 2},
         {"say": "멈추는 조건은 해싯이 이런 달이 두세 번, 워시가 분명히 충분한 속도로입니다. 앞 조건은 숫자를 말했고, 뒤 조건은 숫자를 말하지 않았습니다.", "upto": 3, "show_result": True}],
     "skin": "dark-doc",
     "decide": D("compare", "compare", "닫기 직전의 정리 — 같은 대상(인상의 때)을 겨눈 두 기준을 세 가지 축으로 같은 무게로",
                 "'둘이 어디서 갈리나'를 보는 지표·기간·조건 세 칸으로 가져간다", ["manual/README.md#3"],
                 [("versus", "닫기에서 한 번 더 — 여기는 세 축 비교"), ("bars", "숫자가 아니라 기준 문장")],
                 "앞 compare 는 CPI 숫자 세 줄, 여기는 두 사람의 기준 세 줄 — 뜻이 다름")}, 2)

# ═════════════ 승 3 — 시장과 전문가는 몇 번으로 보나 ═════════════
add({"type": "chapter", "num": "3", "title": "시장과 전문가는 몇 번으로 보나", "icon": "git-branch", "look": "photo", "bg": "photo", "bg_src": "w_test", "no_bite": "기관 전망은 보도로만 확인(원 보고서 유료·발언 영상 못 엶) — 발언 영상 없이 보도 기준 표로",
     "beats": [{"say": "그럼 시장과 전문가들은 내년 인상을 몇 번으로 보고 있을까요."}]}, 3)

add({"type": "bars", "title": "내년 인상 횟수 전망 (25bp 기준, 12/10 전후)", "unit": "번", "emph": 5, "skin": "dark-doc",
     "label": "기관 전망은 investingLive·MPA 등 보도 기준(원 보고서는 유료, 이코노미스트 이름은 보도에 없음) · 점도표: 연준 SEP 2026.12.9 · 선물: TheStreet Pro가 인용한 CME FedWatch, 2027년 11월까지 반영 48bp ÷ 25bp",
     "items": [{"label": "HSBC (보도)", "value": 1, "text": "한 번 (3월)", "t": "HSBC"},
               {"label": "바클레이스 (보도)", "value": 2, "text": "두 번 (1·3월)", "t": "바클레이스"},
               {"label": "연준 점도표 중간값", "value": 2, "text": "두 번", "t": "점도표"},
               {"label": "점도표 18명 중 8명", "value": 3, "text": "세 번", "t": "8명"},
               {"label": "모건스탠리 (보도, 회의마다)", "value": 3, "text": "세 번", "t": "모건스탠리"},
               {"label": "선물 가격 (12/10 늦은 오후)", "value": 1.9, "text": "약 두 번 (48bp)", "t": "선물"}],
     "beats": [
         {"say": "점도표는 연준 참가자들이 각자 연말 금리를 찍은 표입니다. 그 중간값이 두 번이고, 선물시장도 늦은 오후 두 번 근처를 반영했습니다."},
         {"say": "보도 기준으로 HSBC는 한 번, 바클레이스는 두 번, 모건스탠리는 세 번을 봅니다. 해싯은 횟수가 아니라 조건을 말했기 때문에 이 줄에 넣지 않았습니다.",
          "hold": "마무리 박자 — 분포의 위치를 끝까지 듣는 곳"}],
     "decide": D("ratio", "bars", "같은 단위(번) 여섯 값 — 해싯 쪽(적게)에서 모건스탠리(많이)까지 전망의 분포를 한 줄에", "내년 인상 횟수 전망이 한 번~세 번 사이에 놓인다는 것을 길이로", ["manual/README.md#3"],
                 [("compare", "항목이 여섯이고 같은 단위라 표보다 막대"), ("versus", "맞대기는 닫기에서")])}, 3)

add({"type": "motionboard", "title": "그날 선물 가격은 점도표 쪽으로 돌아왔다",
     "label": "TheStreet Pro 2026.12.10(CME FedWatch 인용): 2027년 11월까지 반영된 인상폭 50bp → CPI 직후 58bp → 늦은 오후 48bp · 1월 인상 확률 76% → 80% → 74% · 연준 점도표 중간값 두 번 = 50bp · '점도표 쪽으로 돌아옴'은 해석",
     "els": {
         "t1": {"kind": "card", "x": 400, "y": 330, "icon": "activity", "label": "CPI 직전", "value": "반영 50bp · 1월 76%", "w": 520},
         "t2": {"kind": "card", "x": 960, "y": 330, "icon": "trending-up", "label": "CPI 직후", "value": "반영 58bp · 1월 80%", "w": 520},
         "t3": {"kind": "card", "x": 1520, "y": 330, "icon": "scale", "label": "늦은 오후", "value": "반영 48bp · 1월 74%", "w": 520},
         "e1": {"kind": "arrow", "from": "t1", "to": "t2", "label": ""},
         "e2": {"kind": "arrow", "from": "t2", "to": "t3", "label": ""},
         "dot": {"kind": "card", "x": 960, "y": 760, "icon": "landmark", "label": "연준 점도표 중간값 두 번", "value": "= 50bp", "w": 560},
         "line": {"kind": "brush", "pts": [[1240, 700], [1520, 500]], "width": 12}},
     "beats": [
         {"say": "그날 가격은 이렇게 움직였습니다. 지표가 나오기 전 선물은 내년 11월까지 50bp를 반영하고 있었습니다.", "do": ["t1"], "at": {"t1": "지표가"}},
         {"say": "지표 직후에는 58bp로 올랐고, 1월 인상 확률도 올랐습니다. 시장은 처음엔 물가가 더 나쁘다고 읽은 것입니다.", "do": ["t2", "e1"], "at": {"t2": "지표 직후에는", "e1": "58bp로"}},
         {"say": "그런데 늦은 오후에는 48bp로 내려왔습니다. 연준 점도표 중간값 두 번, 50bp와 거의 같은 자리입니다.", "do": ["t3", "e2", "dot", "line"], "at": {"t3": "늦은 오후에는", "e2": "내려왔습니다", "dot": "점도표", "line": "거의 같은"}}],
     "decide": D("explain", "motionboard", "시간순 세 칸 + 점도표 기준선 — 하루 안에 가격이 어디로 갔다가 어디로 돌아왔나를 흐름으로",
                 "앞 편의 질문(점도표 대 선물)에 대한 답을 가져간다", ["manual/README.md#3"],
                 [("bars", "시간 흐름과 두 지표(인상폭·확률)를 같이 보이기 어려움"), ("chart", "실제 가격 선을 확인하지 못함")])}, 3)

# ═════════════ 전 — 해싯의 조건은 어디에 닿나 ═════════════
add({"type": "chapter", "num": "4", "title": "해싯의 조건이 닿는 곳", "icon": "activity", "look": "photo", "bg": "photo", "bg_src": "h_two_three",
     "beats": [{"say": "해싯의 말대로라면 시장이 매긴 두 번이 줄어드는 데는 조건이 있습니다. 11월 같은 숫자가 두세 번이어야 합니다. 그 두세 번이 언제 채워지는지 날짜를 세어 보겠습니다."}]}, 4)

bite("h_two_three", "B", [
    ("Well,", 283.1, "Well, of course, the Fed's job is to watch the data and as the data come in to respond accordingly.",
     "물론 연준의 일은 자료를 보고, 자료가 나오는 대로 대응하는 것입니다."),
    ("And", 289.4, "And if my analysis is right, that we had something that still looks bad in the 12-month numbers because we had this big run-up of inflation in the summer after the Iran situation began, that if that's behind us, energy prices are coming down, then you're going to see more months like this.",
     "내 분석이 맞다면, 12개월 숫자가 아직 나빠 보이는 것은 이란 사태 뒤 여름에 물가가 크게 오른 탓이고, 그게 지나갔고 에너지 가격이 내려오면 이런 달이 더 나올 겁니다.")], 306.4,
    "그 조건이 어떤 가정 위에 서 있는지, 해싯은 이렇게 답했습니다.",
    "입장: 에너지가 내려오는 중이면 이런 달이 더 나온다는 가정",
    "근거 — 해싯의 조건이 서는 가정(에너지가 계속 내려옴)을 본인 입으로", "해싯의 가정", 4)

add({"type": "motionboard", "title": "날짜를 세어 보면 — 11월 같은 숫자는 언제 채워지나",
     "label": "BLS CPI 발표 일정(12월분 2027.1.13·1월분 2.11·2월분 3.10, 각 08:30 ET, 한국 22:30) · 연준 FOMC 달력(2027.1.26~27·3.16~17, 결정 14:00 ET) · 불러드: CNBC 인터뷰(야후파이낸스 12/10 인용) '1월은 close call' · '해싯의 조건은 두 번째 인상에 닿는다'는 가설",
     "els": {
         "d1": {"kind": "card", "x": 330, "y": 330, "icon": "activity", "label": "1월 13일", "value": "12월 CPI — 첫 번째", "w": 440},
         "f1": {"kind": "card", "x": 330, "y": 700, "icon": "landmark", "label": "1월 27일 결정", "value": "그 전엔 CPI 하나뿐", "w": 440},
         "d2": {"kind": "card", "x": 960, "y": 330, "icon": "activity", "label": "2월 11일", "value": "1월 CPI — 두 번째", "w": 440},
         "d3": {"kind": "card", "x": 1500, "y": 330, "icon": "activity", "label": "3월 10일", "value": "2월 CPI — 세 번째", "w": 440},
         "f2": {"kind": "card", "x": 1500, "y": 700, "icon": "landmark", "label": "3월 17일 결정 + 점도표", "value": "두세 달이 채워진 뒤", "w": 520},
         "e1": {"kind": "arrow", "from": "d1", "to": "d2", "label": ""},
         "e2": {"kind": "arrow", "from": "d2", "to": "d3", "label": ""},
         "b": {"kind": "brush", "pts": [[1100, 900], [1860, 900]], "width": 14}},
     "beats": [
         {"say": "해싯이 말한 11월 같은 숫자를 연준의 셈인 근원으로 옮기면 0.2% 안팎입니다. 이런 숫자가 한 번 더 나올 수 있는 날은 1월 13일, 12월 CPI입니다. 1월 27일 연준 결정 전에 볼 수 있는 물가 지표는 이것 하나뿐입니다.",
          "do": ["d1", "f1"], "at": {"d1": "1월 13일", "f1": "1월 27일"}},
         {"say": "두 번째, 세 번째 숫자는 2월 11일과 3월 10일에 나오고, 연준은 3월 17일에 다음 결정과 새 점도표를 내놓습니다.",
          "do": ["d2", "e1", "d3", "e2", "f2"], "at": {"d2": "2월 11일", "e1": "2월 11일", "d3": "3월 10일", "e2": "3월 10일", "f2": "3월 17일"}},
         {"say": "그러니 해싯이 말한 두세 달은 3월 회의 직전에야 채워집니다. 그의 조건이 닿는 곳은 1월 인상보다 두 번째 인상입니다.",
          "do": ["b"], "at": {"b": "두 번째 인상"}}],
     "decide": D("explain", "motionboard", "뒤집기 = 해싯의 '두세 달'을 달력 위에 놓으면 첫 인상(1월)이 아니라 두 번째 인상(3월 이후)에 닿는다는 확인된 날짜 산수",
                 "시청자가 '조건이 채워지는 날'을 날짜로 가져간다", ["manual/templates/market-analysis.md#3"],
                 [("checklist", "마지막 정리에서 쓸 것 — 여기는 날짜 사이의 순서·간격"), ("bars", "숫자가 아니라 날짜")])}, 4)

# ═════════════ 결 ═════════════
add({"type": "versus", "insight": True, "title": "같은 숫자, 두 조건 — 인상 두 번은 사라지나",
     "label": "해싯: 블룸버그 TV 인터뷰 2026.12.10 · 워시: FOMC 기자회견 2026.12.9 · 의견이며 사실이 아닙니다",
     "bg_split": ["04_assets/vs_h.jpg", "04_assets/vs_w.jpg"], "mid": "vs",
     "left": {"value": "이런 달이 두세 번", "who": "케빈 해싯", "label": "케빈 해싯 · 백악관 NEC", "icon": "briefcase"},
     "right": {"value": "분명히, 충분한 속도로", "who": "케빈 워시", "label": "케빈 워시 · 연준 의장", "icon": "landmark"},
     "beats": [
         {"say": "두 사람의 조건을 나란히 놓겠습니다. 해싯은 11월 같은 숫자가 두세 번이면 시장이 매긴 두 번 인상 확률이 크게 줄 것이라고 했습니다. 워시는 기저 물가가 분명히, 충분한 속도로 내려온다는 확신이 있어야 한다고 했습니다."},
         {"question": "갈리는 고리 — 11월 0.2%는 방향이 바뀐 것인가, 한 달인가",
          "say": "갈리는 고리는 하나입니다. 11월 근원 0.2%를 방향이 바뀐 신호로 보느냐, 0.3%대 행진 중의 한 달로 보느냐입니다. 이 답은 숫자가 나와야 알 수 있습니다."}],
     "decide": D("compare", "versus", "닫기 = 같은 질문에 두 조건을 같은 무게로 — 갈리는 고리를 한 문장으로", "'11월 0.2%의 뜻'이라는 고리를 가져간다", ["manual/templates/market-analysis.md#3"],
                 [("motionboard", "두 결론을 같은 무게·같은 틀로 놓는 데는 좌우 고정 틀")],
                 "앞 compare 는 두 사람의 기준 세 축 표, 여기는 같은 두 사람의 조건을 한 쌍으로 마지막에 한 번 더 — 닫기의 맞대기")}, 5)

add({"type": "motionboard", "title": "틀리는 경우 — 에너지가 다시 오르면",
     "label": "BLS 11월 CPI 발표 · 월 0.2%·0.3% 기준은 CPI 산수이며 연준이 보는 PCE 로 그대로 옮기지 않음(근원 12개월 CPI 2.9%·PCE 3.3%) · 12/10 급락 원인은 CBS·TheStreet·CNBC 가 물가·금리와 AI 데이터센터 자금(엔스케일 건설 중단) 소식을 함께 듦 — 하나로 단정하지 않음 · 휘발유가 마이너스에 기여한 크기는 계산하지 못함",
     "els": {
         "g": {"kind": "card", "x": 480, "y": 400, "icon": "activity", "label": "11월 휘발유", "value": "-8.6%", "w": 480},
         "r": {"kind": "card", "x": 1000, "y": 400, "icon": "trending-up", "label": "휘발유가 다시 오르면", "value": "전체 물가도 다시 오름", "w": 520},
         "a": {"kind": "arrow", "from": "g", "to": "r", "label": ""},
         "x": {"kind": "card", "x": 1500, "y": 400, "icon": "scale", "label": "해싯의 '이런 달'", "value": "이어지지 않음", "w": 440},
         "b": {"kind": "brush", "pts": [[260, 640], [1700, 640]], "width": 12}},
     "beats": [
         {"say": "틀리는 경우도 하나 적어 두겠습니다. 11월은 휘발유가 크게 내린 달이었습니다.", "do": ["g"], "at": {"g": "휘발유가"}},
         {"say": "해싯 스스로 든 되돌아올 위험이 현실이 되면 전체 물가도 다시 오르고, 그의 이런 달은 이어지지 않습니다.", "do": ["a", "r", "x", "b"], "at": {"a": "해싯", "r": "전체 물가도", "x": "이런 달은", "b": "이어지지"}}],
     "decide": D("explain", "motionboard", "만약에 검수의 결과 — 결론을 가장 흔드는 하나(에너지 반등)를 원인-결과 흐름으로", "해싯의 조건이 에너지에 달려 있음을 가져간다", ["manual/README.md#3"],
                 [("checklist", "원인에서 결과로 이어지는 흐름이 목록으로는 안 보임")])}, 5)

add({"type": "checklist", "skin": "dark-doc", "g_skip": True, "title": "반도체를 들고 있다면 볼 것 넷", "x": 150, "text_w": 880,
     "label": "일정: BLS CPI 발표 일정(08:30 ET, 한국 22:30) · 연준 FOMC 달력(결정 14:00 ET, 한국 +14시간) · 1월 인상 확률은 TheStreet Pro가 인용한 CME FedWatch 12/10 · 투자 권유가 아닙니다",
     "pics": [{"t": "첫째", "kind": "lamps", "items": [
         {"t": "1/13", "text": "12월 CPI", "icon": "activity", "tag": "근원 월 0.2% 대 0.3%"},
         {"t": "1/27", "text": "1월 결정", "icon": "landmark", "tag": "한국 1월 28일 새벽"},
         {"t": "2/11·3/10", "text": "1월·2월 CPI", "icon": "activity", "tag": "0.2%가 석 달?"},
         {"t": "3/17", "text": "3월 점도표", "icon": "target", "tag": "두 번 쪽 증감"}]}],
     "rows": [{"label": "1월 13일 12월 CPI", "state": "date", "t": "첫째", "label_full": "근원이 11월처럼 월 0.2% 안팎인지, 0.3% 근처로 돌아가는지 — 한국 시간 밤 10시 30분"},
              {"label": "1월 27일 연준 결정", "state": "date", "t": "둘째", "label_full": "1월 인상 여부와 성명 문구 — 결과는 한국 1월 28일 새벽"},
              {"label": "2월 11일·3월 10일 CPI", "state": "date", "t": "셋째", "label_full": "11월 같은 숫자가 석 달 채워지는지 — 해싯의 두세 달이 닿는 날"},
              {"label": "3월 17일 새 점도표", "state": "date", "t": "넷째", "label_full": "내년 말 점에서 두 번 쪽이 늘었나 줄었나 — 한국 3월 18일 새벽"}],
     "beats": [
         {"say": "SK하이닉스나 삼성전자를 들고 있다면 볼 것은 넷입니다. 첫째, 1월 13일 12월 CPI입니다. 근원이 11월처럼 0.2% 안팎인지, 0.3% 근처로 돌아가는지 보면 됩니다. 한국 시간으로는 밤 10시 30분입니다.", "upto": 1},
         {"say": "둘째, 1월 27일 연준 결정입니다. 결과는 한국 시간 1월 28일 새벽에 나옵니다.", "upto": 2},
         {"say": "셋째, 2월 11일과 3월 10일의 CPI입니다. 11월 같은 숫자가 석 달 채워지는지가 해싯의 조건이 닿는 날입니다.", "upto": 3},
         {"say": "넷째, 3월 17일 새 점도표입니다. 두 번 쪽 점이 늘었는지 줄었는지가 답을 알려 줍니다.", "upto": 4}],
     "decide": D("say-vs-do", "checklist", "닫기 신호 — 날짜 있는 판가름 넷을 순서대로", "무엇이 나오면 누가 맞는지를 날짜로 가져간다", ["manual/README.md#3"],
                 [("bars", "항목마다 단위가 다름")])}, 5)

add({"type": "outro", "title": "시장이 매긴 인상 두 번이 줄어들려면 — 근원 물가 월 0.2% 안팎이 석 달, 첫 시험은 1월 13일 (해석)",
     "sub": "출처는 설명란에 · 투자 권유가 아닙니다", "dark": True,
     "beats": [
         {"say": "처음 질문으로 돌아가겠습니다. 내년 인상 두 번은 어떤 숫자가 나오면 사라지는가. 12월부터 석 달, 근원 물가가 한 달에 0.2% 안팎으로 이어지면 시장이 매긴 두 번이 줄 수 있고, 0.3% 근처로 돌아가면 그대로 갑니다."},
         {"say": "첫 시험은 1월 13일 12월 CPI이고, 석 달이 차는 날은 3월 10일입니다. 해싯의 조건은 첫 번째보다 두 번째 인상에 닿습니다."}]}, 5)

def _split_beats(sc):
    out = []
    import re
    for b in sc.get("beats", []):
        say = b.get("say", "")
        sents = [x for x in re.split(r"(?<=[.?!다요])\s+(?=[가-힣A-Z0-9\"'])", say) if x]
        if sc["type"] in ("compare", "checklist", "versus") and not b.get("do") and not b.get("hold") and len(sents) > 1:
            for k, t in enumerate(sents):
                nb = {kk: vv for kk, vv in b.items() if kk not in ("say", "question")}
                nb["say"] = t
                if k == 0 and "question" in b:
                    nb["question"] = b["question"]
                out.append(nb)
        else:
            out.append(b)
    sc["beats"] = out


for _s in scenes:
    _split_beats(_s)
    if _s["type"] == "versus":
        for _b in _s["beats"]:
            if _b["say"].startswith("해싯은"):
                _b["at"] = {"left": "해싯은"}
            if _b["say"].startswith("워시는"):
                _b["at"] = {"right": "워시는"}
        for _k in (1, 5):
            if len(_s["beats"]) > _k:
                _s["beats"][_k]["hold"] = "두 조건을 맞대어 읽는 박자 — 좌우 두 칸은 이미 놓여 있고 문장을 끝까지 듣는 곳"

REASON = {
    "map_causal": "인과 지도는 여러 고리가 이어지는 사슬용 — 이 장면은 한 가지(발언·표·갈래·정리)를 보이는 일이라 더 직접적인 화면을 고름",
    "card_type": "글자 카드는 설명이 아님(사용자 12-04·12-07) — 막대·사람·화살표가 먼저",
    "versus": "맞대기는 두 결론이 놓일 때 — 이 장면은 한 사람의 근거 발언 하나",
    "newspapers": "매체 제목 비교 화면은 제목이 본론일 때 — 여기는 이름 있는 사람의 말과 숫자가 본론(기사는 출처 label)",
    "people": "인물 소개 화면은 이름표뿐이라 맞서는 숫자·결론이 안 보임",
    "bignum": "큰 숫자 카드 금지(11-26) — 근거는 자료, 뜻은 그림",
    "kb": "용어 풀이 카드는 글 — 그림이 먼저",
    "chart": "실제 가격 선이 아니라 계산한 값·전망",
    "quote": "원본이 있어 본인 영상으로 — 글 카드는 원본이 없을 때만",
}
_ep = P / "02_script/edit_plan.json"
if _ep.exists():
    for _r in json.loads(_ep.read_text(encoding="utf-8")).get("scenes", []):
        _sc = next((x for x in scenes if x["id"] == _r.get("scene")), None)
        _rec = _r.get("recommended_scenes") or []
        if _sc and _sc.get("decide") and _rec and _sc["type"] not in _rec and _rec[0] not in [o["id"] for o in _sc["decide"]["over"]]:
            _sc["decide"]["over"].append({"id": _rec[0], "why_not": REASON.get(_rec[0], "이 장면이 하는 일과 맞지 않음 — 위 why 참고")})

TITLE = "해싯 \"지금은 금리를 올리기 나쁜 때\" — 급락 다음 날, 내년 인상 두 번은 어떤 숫자에서 사라지나"
spec = {
    "asof": "2026년 12월 11일",
    "opinion_tag": False,
    "title": TITLE,
    "brand": "market",
    "zoom": "off",
    "core_message": "연준이 올린 다음 날(12/10) 나스닥은 3.0%, 반도체 지수는 4.7% 빠졌다. 해싯은 같은 11월 CPI를 6개월 연율 1.9%로 읽고 '이런 달이 두세 번이면 두 번 인상 가능성이 크게 준다'고 했고, 워시는 하루 앞서 근원이 '분명히, 충분한 속도로' 내려온다는 확신을 기준으로 삼으며 6개월 개선에 큰 의미를 두지 않는다고 했다. 6개월 1.9%는 맞지만 시작점을 한 달만 옮기면 3.4%. 가설: 가름 숫자는 근원 월 0.2% 안팎이 석 달 이어지느냐(0.3% 근처 복귀면 두 번 그대로)이고, 첫 시험은 1월 13일 12월 CPI, 석 달이 차는 날은 3월 10일이다.",
    "question": "내년 인상 두 번은 어떤 숫자가 나오면 사라지나?",
    "logic": [
        "열기: 해싯 '지금은 올리기 나쁜 때'(블룸버그 원본) → 워시 '물가는 너무 높고 시험은 2027년'(원본) → 질문 + 조건부 결론 먼저",
        "1장 해싯의 읽기: 그날 낙폭·11월 CPI → 6개월 1.9%(원본) → 세 고리 해부 → 시작점에 따른 연율(1.9→3.4→3.7) → 근원이 시험대(해싯 본인의 조건) → 근원 월별",
        "2장 워시의 시험: '분명히, 충분한 속도로'(원본) → 세 낱말 풀이 → 52%와 6개월 답(원본) → 두 기준 나란히",
        "3장 시장·전문가: 내년 인상 횟수 분포(한 번~세 번) → 그날 선물이 점도표 쪽으로 돌아옴",
        "전: 해싯의 '두세 달'(원본) → 날짜를 세면 3월 10일, 1월 결정 전엔 CPI 하나",
        "결: 월 0.2/0.3 → 연율 → versus 두 조건 → 볼 것 넷 → 틀리는 경우 → 한국 → 답 한 줄"],
    "compare_to": [
        {"value": "6개월(5월에서) 전체 CPI 연율 1.9%", "to": "5개월(6월에서) 3.4% · 3개월 3.7% · 12개월 3.7%"},
        {"value": "근원 월 0.2% = 연 2.4%", "to": "월 0.3% = 연 3.7%"},
        {"value": "12/10 선물 반영 48bp", "to": "점도표 중간값 두 번 = 50bp"}],
    "analogies": [],
    "past_cases": [],
    "glossary": [
        {"term": "근원 물가", "plain": "식품·에너지처럼 널뛰는 것을 뺀 물가"},
        {"term": "연율", "plain": "한 달·석 달 변화가 1년 내내 이어진다고 보고 1년치로 환산한 값"},
        {"term": "bp(베이시스포인트)", "plain": "0.01%p — 25bp 는 금리 한 번 인상의 크기"},
        {"term": "점도표", "plain": "연준 참가자 18명이 각자 연말 금리를 점으로 찍은 표"}],
    "package": {
        "title": TITLE,
        "title_options": [
            TITLE,
            "해싯 \"이런 달이 두세 번 더 나오면\" vs 워시 \"분명히, 충분한 속도로\" — 내년 인상 두 번, 어떤 숫자에서 사라지나",
            "6개월 물가 1.9%는 맞다, 그런데 한 달만 옮기면 3.4% — 해싯의 '인상 두 번 줄어든다'는 언제 확인되나"],
        "title_why": ["이름 + 따옴표(원본 확인된 말) + 질문", "이름 둘 + 따옴표 둘 + 질문", "반전 숫자 + 이름 + 날짜 질문"],
        "thumb_test": ["A", "B", "C"],
        "tags": ["해싯", "케빈 해싯", "워시", "연준", "금리 인상", "CPI", "11월 CPI", "근원 물가", "나스닥 급락", "반도체 급락", "FOMC",
                 "점도표", "인플레이션", "SK하이닉스", "삼성전자", "미국 금리", "2027 금리", "1월 FOMC"],
        "hashtags": ["해싯", "CPI", "연준"]},
    "structure_change": "사건형 심층(12/10 급락일 다음)의 본체가 같은 지표를 창별로 직접 계산해 맞대는 막대(bars)와 두 사람의 기준표(compare)라서 장면 종류가 기준 편과 다름 — 장 순서는 열기(원본)→승→전→결 유지, VS 는 기존 고정 방식(두 사람 사진·대비색)",
    "footage": footage,
    "direction": {
        "pick": "hybrid-causal — 사건형: 급락 다음 날 이름 있는 두 사람의 조건을 날짜순으로 엮음. 장마다 원본 발언 → 의문 → 직접 계산 그림",
        "over": [{"id": "docu", "why_not": "역사 사건용 — 이 편은 살아 있는 판단 해부"},
                 {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                 {"id": "moneycrew", "why_not": "원본 발언을 들려줘야 하는 편"}],
        "vocabulary": ["bite", "motionboard", "compare", "bars", "versus", "checklist", "chapter", "outro"],
        "refs": ["manual/templates/market-analysis.md", "manual/README.md#3"],
        "why": "질문이 '어떤 숫자가 나오면 인상이 사라지나'라서, 조건을 말한 해싯·워시의 원본과 직접 계산한 숫자(창별 연율·근원 월별)를 같은 영상에서 맞대야 한다",
        "intent": "시청자는 해싯의 6개월 1.9%가 창 선택에 민감하다는 것, 두 사람의 서로 다른 기준, 가름 숫자(근원 월 0.2 대 0.3)와 날짜(1/13·1/27·3/10·3/17)를 들고 간다"},
    "scenes": scenes,
}

(P / "02_script/hybrid.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
(P / "02_script/cuts.json").write_text(json.dumps(CUTS, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes", len(scenes), "bites", sum(s["type"] == "bite" for s in scenes),
      "bite sec", round(sum(g["end"] - g["start"] for v in CUTS.values() for g in v), 1))
