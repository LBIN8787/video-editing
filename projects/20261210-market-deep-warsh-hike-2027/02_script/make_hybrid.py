"""워시 편 — hybrid.json · cuts.json · 발언 구간 mp4 만들기 (2026-12-10, PC 제작 단계).

실행: python projects/20261210-market-deep-warsh-hike-2027/02_script/make_hybrid.py
근거: 01_research/factsheet.md · 받아쓰기 04_assets/footage/_src/R5bWNkOOVY.tr.json (faster-whisper small.en, 단어 시각)
원본: 연준 공식 유튜브 'FOMC Press Conference, December 9, 2026' (_R5bWNkOOVY, 38분) — 미 연방정부 저작물
틀: 20261130-market-deep-dale-fed-bounce(체크리스트 pics 모양) · 20261201-market-deep-asic(bite·compare·bars·versus 모양)
"""
import json
import subprocess
from pathlib import Path

P = Path(__file__).resolve().parents[1]
FD = P / "04_assets/footage"
SRC = FD / "_src"
VID = "_R5bWNkOOVY"
FILE = "R5bWNkOOVY.mp4"
CREDIT = "연준(Federal Reserve) 공식 유튜브 채널 · FOMC 기자회견 2026.12.09 (현지) · 미 연방정부 저작물"
TITLE = "FOMC Press Conference, December 9, 2026"
WS, WS_ROLE = "케빈 워시", "연준(Fed) 의장"

W = [w for s in json.loads((SRC / "R5bWNkOOVY.tr.json").read_text(encoding="utf-8")) for w in s["words"]]


def t_of(first: str, near: float) -> float:
    c = [w for w in W if abs(w["s"] - near) < 2.5 and w["w"].strip().lower().replace("'", "").startswith(first.lower().replace("'", ""))]
    return min(c, key=lambda w: abs(w["s"] - near))["s"] if c else near


def end_of(hint: float) -> float:
    c = [w["e"] for w in W if w["s"] < hint]
    return c[-1]


footage, CUTS, scenes = {}, {}, []


def jclip(key, subs, end_hint):
    """subs = [(찾을 첫 단어, 근처 초, 영어 원문, 한글 번역)] · end_hint = 마지막 문장이 끝난 직후 초. 원본 영상(전체 mp4) 시각 기준."""
    times = [t_of(f, n) for f, n, _, _ in subs]
    a, b = times[0], end_of(end_hint)
    assert b - a <= 26.5, (key, b - a)
    pa, pb = max(0.0, a - 0.5), b + 0.5
    footage[key] = {"file": f"{key}.mp4", "url": f"https://www.youtube.com/watch?v={VID}&t={int(pa)}",
                    "start": f"{int(pa // 60)}:{pa % 60:04.1f}", "end": f"{int(pb // 60)}:{pb % 60:04.1f}",
                    "who": WS, "rights": "public", "credit": CREDIT, "title": TITLE, "date": "2026-12-09 (현지)",
                    "license": "미 연방정부 저작물 · 공식 채널 · 출처 표시"}
    out = FD / f"{key}.mp4"
    if not out.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{pa:.2f}", "-i", str(SRC / FILE), "-t", f"{pb - pa:.2f}",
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
LAB = "연준 공식 채널 · FOMC 기자회견 (2026.12.09 현지, 한국 12.10 04:30) · "


def bite(key, subs, end_hint, pre, label, why, intent, ch, first=False):
    clip, cut = jclip(key, subs, end_hint)
    add({"type": "bite", "insight": True, "who": WS, "role": WS_ROLE, "label": LAB + label,
         "clip": clip, "show_en": True, "beats": [{"say": pre}],
         "decide": D("said", "bite", why, intent, None, BITE_OVER)}, ch, cut)


# ═════════════ 기 — 붙잡기 (질문·결론 먼저) ═════════════
bite("w_inflation", [
    ("Inflation's", 1478.9, "Inflation's too high, and our job is to get it down.", "인플레이션은 너무 높고, 우리 일은 그것을 낮추는 것입니다."),
    ("But", 1482.2, "But I don't believe that the inflation situation is deteriorating.", "다만 인플레이션 상황이 나빠지고 있다고는 보지 않습니다."),
    ("We", 1491.3, "We have begun to bring it down through the transmission mechanisms in financial markets,", "금융시장을 통한 경로로 낮추기 시작했고,"),
    ("and", 1497.1, "and the test is what will we see in the real economy in 2027.", "시험은 2027년 실물경제에서 무엇이 보이느냐입니다.")], 1501.4,
    "연준의 12월 기자회견입니다. 월스트리트저널 기자가 물었습니다. 식품과 에너지를 뺀 근원 물가가 크게 올라 왔는데, 왜 이렇게 됐느냐고요. 케빈 워시 연준 의장의 답입니다.",
    "입장: 물가는 너무 높지만 나빠지진 않았고, 시험은 2027년",
    "기 = 결론이 분명한 이름 있는 사람의 말로 연다 — 인상 당사자 본인의 물가 진단과 '시험은 2027년'", "첫 장면: 워시의 결론 발언(물가 진단 + 2027 시험)", 0)

bite("w_payroll", [
    ("Average", 268.2, "Average monthly payroll gains have been lower in recent months by historical standards,", "월평균 일자리 증가는 최근 몇 달 역사적 기준으로는 낮았지만,"),
    ("but", 273.6, "but I'd call that consistent with modest growth in the labor force.", "노동력의 완만한 증가와 맞는 수준이라고 봅니다.")], 277.9,
    "같은 날, 의장은 일자리에 대해서도 이렇게 말했습니다.",
    "입장: 일자리 증가는 낮지만 노동력 증가와 맞는 수준",
    "그와 부딪히는 사실 = 본인이 인정한 낮은 일자리 증가 — 올리는 쪽과 어긋나 보이는 사실을 같은 사람의 입으로",
    "질문의 긴장: 일자리는 낮다는 본인 인정", 0)

add({"type": "motionboard", "title": "질문 하나 — 그리고 먼저 답",
     "label": "FOMC 성명(2026.12.9) 12 대 0 · 목표 범위 4~4.25% · 의장 모두 발언 · 연준 경제전망요약(SEP) 2026.12.9 · 점 분포는 SEP 그림 2 · AI 투자 갈림과 '수요를 봤다'는 읽기는 이 채널의 해석(가설)",
     "els": {
         "w": {"kind": "person", "x": 330, "y": 470, "name": "케빈 워시", "role": "연준 의장"},
         "q": {"kind": "text", "x": 1160, "y": 270, "text": "일자리가 약한데 왜 올렸고, 어디서 멈추나?", "size": 56},
         "c1": {"kind": "card", "x": 900, "y": 500, "icon": "landmark", "label": "12 대 0 만장일치", "value": "4 ~ 4.25%", "w": 440},
         "c2": {"kind": "card", "x": 1400, "y": 500, "icon": "users", "label": "월 일자리 증가", "value": "의장도 '역사적으로 낮다'", "w": 440},
         "a1": {"kind": "card", "x": 900, "y": 790, "icon": "scale", "label": "본 것", "value": "사려는 힘 > 만들 힘?", "w": 440},
         "a2": {"kind": "card", "x": 1400, "y": 790, "icon": "target", "label": "멈추는 곳", "value": "내년 말 4.6% (중간값)", "w": 440}},
     "beats": [
         {"say": "이날 연준은 12 대 0, 만장일치로 금리를 올렸습니다. 일자리 증가는 의장 스스로 역사적으로 낮다고 했는데도요.",
          "do": ["c1", "c2"], "at": {"c1": "만장일치", "c2": "일자리"}},
         {"say": "그래서 이 영상의 질문은 하나입니다. 일자리가 약한데도 연준은 무엇을 보고 올렸고, 어디서 멈추는가.",
          "do": ["w", "q"], "at": {"w": "질문은", "q": "일자리가 약한데도"}},
         {"say": "먼저 답부터 말씀드리겠습니다. 우리의 해석으로는, 워시가 내세운 근거는 일자리 증가 숫자가 아니라 경제가 사려는 힘이 만들 수 있는 힘을 넘느냐였습니다. 멈추는 곳은 연준 점도표 중간값으로 내년 말 4.6%, 지금보다 두 번 더 오른 자리입니다. 다만 참가자 18명 중 8명은 세 번을 그렸고, 둘이 갈리는 곳은 AI 투자가 물가를 미는 힘으로 남느냐, 생산성이 되느냐입니다. 이것이 이 영상의 가설입니다.",
          "do": ["a1", "a2"], "at": {"a1": "사려는 힘이", "a2": "내년 말"},
          "hold": "열기의 답 박자 — 결론 문장을 끝까지 듣는 곳, 답 카드 둘은 이미 놓여 있음"}],
     "decide": D("explain", "motionboard", "열기의 마지막 — 질문 한 줄과 결론을 먼저(E6: 원음 바로 뒤 첫 내레이션에 영상의 질문), 이어지는 장에서 하나씩 근거를 대기 위한 지도",
                 "시청자가 질문·사실·결론을 한 화면에서 쥐고 1장으로 간다", None,
                 [("checklist", "목록은 질문과 사실, 결론의 위계가 안 보임"), ("bignum", "큰 숫자 하나로는 '약한 일자리 + 인상'의 긴장이 안 보임")])}, 0)

# ═════════════ 승 1 — 워시는 무엇을 보고 올렸나 ═════════════
add({"type": "chapter", "num": "1", "title": "워시가 본 것: 일자리가 아니라 수요", "icon": "scale", "look": "photo", "bg": "photo", "bg_src": "w_principle",
     "beats": [{"say": "먼저, 워시가 무엇을 기준으로 올렸는지부터 보겠습니다."}]}, 1)

bite("w_principle", [
    ("Among", 148.2, "Among these principles, I emphasized that monetary policy must do its part to ensure that the aggregate demand side of the economy is broadly consistent with aggregate supply.",
     "이 원칙 가운데 저는, 통화정책이 경제의 총수요 쪽이 총공급과 대체로 맞도록 제 몫을 해야 한다고 강조했습니다.")], 160.9,
    "기준은 올여름 잭슨홀에서 밝힌 원칙이라고 합니다. 의장은 오늘 그 핵심을 이렇게 다시 말했습니다.",
    "입장: 정책의 기준은 총수요와 총공급을 맞추는 것", "원리 먼저 — 올린 이유의 기준이 되는 한 문장을 본인 입으로", "잭슨홀 틀: 수요 ≈ 공급", 1)

add({"type": "motionboard", "title": "사려는 힘과 만들 수 있는 힘",
     "label": "의장 모두 발언(2026.12.9) · 수요·공급의 쉬운 설명은 이 채널의 풀이(그림은 크기 비교가 아니라 개념)",
     "els": {
         "d": {"kind": "card", "x": 600, "y": 300, "icon": "shopping-cart", "label": "사려는 힘 (수요)", "value": "소비 · 기업 투자", "w": 520},
         "s": {"kind": "card", "x": 1320, "y": 300, "icon": "factory", "label": "만들 수 있는 힘 (공급)", "value": "일할 사람 · 생산성", "w": 520},
         "bd": {"kind": "brush", "pts": [[600, 880], [600, 560]], "width": 70},
         "bs": {"kind": "brush", "pts": [[1320, 880], [1320, 700]], "width": 70},
         "gap": {"kind": "text", "x": 960, "y": 640, "text": "간격 = 물가 압력", "size": 48, "color": "red"}},
     "beats": [
         {"say": "무슨 뜻일까요. 나라 경제를 두 힘으로 나눠 보는 겁니다. 한쪽은 사려는 힘입니다. 소비와 기업 투자, 이를 수요라고 합니다. 다른 쪽은 만들 수 있는 힘입니다. 일할 사람과 생산성, 이를 공급이라고 합니다.",
          "do": ["d", "s"], "at": {"d": "사려는 힘입니다", "s": "만들 수 있는 힘입니다"}},
         {"say": "사려는 힘이 만들 수 있는 힘보다 크면, 물건이 모자라 값이 오릅니다. 워시의 기준은 이 간격을 줄이는 것입니다.",
          "do": ["bd", "bs", "gap"], "at": {"bd": "사려는 힘이", "bs": "만들 수 있는 힘보다", "gap": "간격"}}],
     "decide": D("explain", "motionboard", "낯선 말(총수요·총공급)을 일상 말(사려는 힘·만들 수 있는 힘)과 높이 다른 두 막대로 — 간격이 곧 물가 압력",
                 "비전공자가 '왜 일자리가 아니라 수요를 보나'의 뜻을 그림으로 잡는다", ["manual/README.md#3"],
                 [("cutaway3d", "구조·공간이 아니라 두 힘의 크기 차이"), ("compare", "숫자 표가 아니라 개념")])}, 1)

bite("w_capex", [
    ("Consumer", 181.9, "Consumer spending remains resilient, and business fixed investment continues to expand at a remarkable pace.", "소비는 탄탄하고, 기업 설비투자는 놀라운 속도로 늘고 있습니다."),
    ("While", 192.8, "While investment growth is relatively broad-based, the technology sector remains the largest driver.", "투자 증가는 비교적 넓게 퍼져 있지만, 가장 큰 동력은 여전히 기술 부문입니다.")], 199.8,
    "그럼 지금 사려는 힘은 어떻다고 보는 걸까요. 의장 모두 발언입니다.",
    "입장: 기업 설비투자가 놀라운 속도로 늘고, 기술 부문이 가장 큰 동력", "근거 — 수요가 강하다는 본인의 판단을 원본으로(기업 투자·기술 부문)", "수요 쪽 근거: 설비투자", 1)

add({"type": "compare", "title": "연준의 전망, 석 달 새 어떻게 달라졌나 (중간값)",
     "label": "연준 경제전망요약(SEP) 2026.9.16 vs 2026.12.9 · 중간값 · 정책금리는 해당 연말 목표 범위의 중간값(반올림) · 근원 PCE = 식품·에너지 뺀 물가",
     "cols": ["9월 전망", "12월 전망"], "row_h": 130,
     "rows": [{"label": "올해 성장률(GDP)", "a": "2.3%", "b": "2.9%"},
              {"label": "내년 근원 물가", "a": "2.5%", "b": "2.7%"},
              {"label": "내년 실업률", "a": "4.1%", "b": "4.2%"},
              {"label": "내년 말 정책금리", "a": "4.1%", "b": "4.6%"}],
     "beats": [
         {"say": "석 달 전 전망과 비교하겠습니다. 올해 성장률 전망은 2.3%에서 2.9%로 크게 올랐습니다.", "upto": 1},
         {"say": "내년 근원 물가 전망도 2.5%에서 2.7%로 올랐습니다.", "upto": 2},
         {"say": "그런데 내년 실업률 전망은 4.1%에서 4.2%로 거의 그대로입니다.", "upto": 3},
         {"say": "금리 전망이 4.1%에서 4.6%로 올라간 쪽에 무게를 싣는 건 일자리가 아니라 성장과 물가라는 그림입니다.", "upto": 4, "show_result": True}],
     "skin": "dark-doc",
     "decide": D("ratio", "compare", "석 달 전 vs 지금 같은 항목 네 줄 — '무엇이 바뀌어서 금리 전망이 올랐나'를 연준 자신의 숫자로",
                 "성장·물가는 올랐고 실업률은 그대로 — 올린 이유가 일자리가 아님을 숫자로", ["manual/README.md#3"],
                 [("bars", "항목이 넷이고 단위가 섞임(성장·물가·실업·금리)"), ("bignum", "숫자 하나로는 '무엇이 바뀌었나'가 안 보임")])}, 1)

bite("w_claims", [
    ("I", 2009.0, "I have long found that the best indicator of the underlying strength of the labor market is jobless claims.", "노동시장의 기저 강도를 보여 주는 가장 좋은 지표는 신규 실업수당 청구라고 오래전부터 봐 왔습니다."),
    ("The", 2020.5, "The four-week moving average usually tells us something, and so I rely on that.", "4주 평균은 보통 뭔가를 알려 주기 때문에 저는 그것에 의존합니다."),
    ("The", 2025.3, "The four-week moving average of jobless claims is about as good as it's been in a few generations.", "실업수당 청구 4주 평균은 몇 세대 만에 가장 좋은 수준입니다.")], 2030.9,
    "그렇다면 일자리는 어떻게 보는 걸까요. 의장은 월 일자리 숫자보다 먼저 보는 지표가 따로 있다고 했습니다.",
    "입장: 가장 좋은 노동시장 지표는 신규 실업수당 청구, 몇 세대 만에 가장 좋다", "근거 — 약한 일자리 증가에도 올린 이유 중 하나를 본인의 말로", "일자리 쪽: 해고가 늘지 않는다", 1)

add({"type": "motionboard", "title": "일자리가 조금 늘어도 실업률이 안 오르는 경우",
     "label": "의장 모두 발언·질의응답(2026.12.9) · 노동력 증가가 실제로 느린지는 이 채널이 노동력 통계로 확인하지 못함(BLS 접근 차단) — 의장의 판단으로만",
     "els": {
         "p": {"kind": "person", "x": 400, "y": 560, "name": "일하려는 사람", "role": "늘어나는 속도: 느림"},
         "j": {"kind": "card", "x": 1180, "y": 330, "icon": "briefcase", "label": "새 일자리", "value": "늘어나는 속도: 느림", "w": 520},
         "e": {"kind": "arrow", "from": "p", "to": "j"},
         "r": {"kind": "text", "x": 1000, "y": 620, "text": "실업률은 그대로 (내년 전망 4.1% → 4.2%)", "size": 46},
         "c": {"kind": "card", "x": 1400, "y": 850, "icon": "activity", "label": "먼저 보는 것", "value": "해고(실업수당 청구)가 늘지 않나", "w": 600}},
     "beats": [
         {"say": "일자리가 조금밖에 안 늘어도 실업률이 오르지 않는 경우가 있습니다. 일하려는 사람도 조금밖에 안 늘 때입니다. 의장은 지금이 그렇다고 봅니다.",
          "do": ["j", "p", "e", "r"], "at": {"j": "일자리가", "p": "일하려는 사람", "e": "일하려는 사람", "r": "의장은"}},
         {"say": "물론 이건 의장의 판단이고, 우리가 노동력 통계로 확인한 것은 아닙니다. 의장이 먼저 보는 것은 해고가 늘어나는지입니다. 그 지표가 몇 세대 만에 가장 좋다는 겁니다.",
          "do": ["c"], "at": {"c": "해고가"}}],
     "decide": D("explain", "motionboard", "'일자리가 약해도 괜찮다'는 말이 어떤 조건에서만 성립하는지 — 두 속도의 비교로",
                 "일자리 증가 숫자와 실업률이 따로 움직일 수 있다는 것, 그리고 그 전제가 의장의 판단임을 잡는다", ["manual/README.md#3"],
                 [("bars", "속도를 막대로 그리면 근거 없는 숫자가 필요함 — 개념 그림으로"), ("checklist", "조건과 결과의 흐름이 안 보임")])}, 1)

bite("w_error", [
    ("I", 2089.9, "I do know that on Wall Street there is anticipation for that monthly payroll number. I pay attention to it too.", "월가가 매달 나오는 일자리 숫자를 기다린다는 걸 압니다. 저도 봅니다."),
    ("That", 2099.2, "That number, when it's first announced, is accurate with a confidence interval of 95 percent, plus or minus 120,000.", "그 숫자는 처음 발표될 때 95% 신뢰구간으로 ±12만 명의 오차가 있습니다."),
    ("This", 2109.3, "This is why I would not be terribly focused on any one number.", "그래서 저는 숫자 하나에 크게 매이지 않습니다.")], 2112.8,
    "또 하나, 매달 나오는 일자리 숫자는 처음 발표될 때 꽤 틀릴 수 있다고, 의장은 이렇게 선을 그었습니다.",
    "입장: 월 일자리 숫자는 처음 발표 때 ±12만 명 오차, 하나에 매이지 않는다", "근거 — 일자리 숫자를 덜 믿는 이유를 본인의 숫자로(±12만 명)", "일자리 숫자의 오차", 1)

bite("w_breadth", [
    ("If", 320.2, "If I were to look at the 199 individual components of PCE price measures over the past 12 months, what do we find?", "지난 12개월 PCE 물가를 이루는 199개 품목을 하나하나 보면 무엇이 보일까요?"),
    ("Fifty", 329.6, "Fifty-two percent of those goods and services showed price increases above 3 percent.", "그 가운데 52%가 3%를 넘게 올랐습니다."),
    ("That", 335.5, "That is still well above the 32 percent level in the two decades that preceded the pandemic and its aftermath.", "팬데믹 이전 20년 동안은 32%였으니 훨씬 높습니다.")], 342.4,
    "이제 물가입니다. 연준이 물가 목표로 삼는 PCE 지수의 평균만으로는 모자란다고 보고, 의장은 평균 뒤를 열어 봤다고 합니다.",
    "입장: 3% 넘게 오른 품목이 절반이 넘는다", "근거 — 물가를 평균이 아니라 폭으로 보는 본인의 방식을 원본으로", "물가의 폭", 1)

add({"type": "bars", "title": "3% 넘게 오른 품목의 비중 (PCE 199개 품목)", "unit": "%", "emph": 1, "skin": "dark-doc",
     "label": "의장 모두 발언(2026.12.9) · 12개월 기준 · 팬데믹 이전 20년 평균 vs 최근 12개월",
     "items": [{"label": "팬데믹 이전 20년", "value": 32, "text": "32%", "t": "세 개 중 한 개"},
               {"label": "최근 12개월", "value": 52, "text": "52%", "t": "절반이 넘는"}],
     "beats": [
         {"say": "걸린 건 폭입니다. 몇몇 품목만 튀는 게 아니라, 절반이 넘는 품목이 3%를 넘게 올랐습니다. 팬데믹 이전 20년 동안은 세 개 중 한 개꼴이었습니다."},
         {"say": "6개월 기준으로는 조금 나아졌지만, 의장은 큰 의미를 두지 않는다고 했습니다. 물가가 분명히, 충분한 속도로 내려온다는 확신이 아직 없다는 뜻입니다.",
          "hold": "마무리 박자 — 의장의 판단 문장을 끝까지 듣는 곳, 두 막대는 이미 놓여 있음"}],
     "decide": D("ratio", "bars", "같은 단위(%) 두 값 — 절반 넘게 퍼진 물가를 길이 차이로 느끼게",
                 "평균 3.3% 뒤에 숨은 '폭'이 팬데믹 전보다 얼마나 넓은지", ["manual/README.md#3"],
                 [("compare", "항목이 하나(비중)라서 표보다 막대"), ("bignum", "큰 숫자 하나로는 32%와의 비교가 안 보임")],
                 "앞의 compare 는 석 달 전·지금의 네 항목 표, 여기는 같은 단위 두 값의 길이 비교 — 뜻이 다름")}, 1)

add({"type": "versus", "insight": True, "title": "같은 경제, 반대 결론 — 인상은 필요한가",
     "label": "워시: FOMC 기자회견 2026.12.9 · 켈리: CNBC 연준 결정 라이브 기사 'The case for the next rate hike'(제프 콕스, 2026.12.9) — \"growth without jobs\" · \"I don't think they've got much effect on the real economy anymore\" · 의견이며 사실이 아닙니다",
     "even": True,
     "left": {"value": "올려야 한다", "label": "케빈 워시 · 연준 의장", "icon": "landmark"},
     "right": {"value": "필요 없다", "label": "데이비드 켈리 · JP모건 자산운용", "icon": "briefcase"},
     "beats": [
         {"say": "미국 매체 CNBC의 보도는 두 번 더 인상과 트럼프 대통령의 반대를 제목으로 올렸습니다. 그런데 같은 기사 안에, 이 판단을 정면으로 반박한 사람이 있습니다."},
         {"question": "같은 성장률, 다른 읽기 — 이 성장은 금리가 눌러야 할 수요인가",
          "say": "JP모건 자산운용의 데이비드 켈리 전략가는 올릴 필요가 없다고 했습니다. 성장은 일자리 없는 성장이고, 금리는 이제 실물경제에 영향이 크지 않다는 겁니다."}],
     "decide": D("compare", "versus", "같은 대상(인상의 필요)을 겨눈 이름 있는 반대 결론 — 워시와 켈리를 같은 무게로(CNBC 기사 원문 확인, 영상 원본은 없음)",
                 "'올려야 한다'와 '필요 없다'가 같은 성장률을 다르게 읽는 데서 갈린다는 것", ["manual/templates/market-analysis.md#3"],
                 [("motionboard", "두 결론을 같은 무게·같은 틀로 놓는 데는 좌우 고정 틀"), ("bite", "켈리의 영상 원본을 못 찾음 — 기사 원문을 label 에")])}, 1)

# ═════════════ 승 2 — 어디서 멈추나 ═════════════
add({"type": "chapter", "num": "2", "title": "어디서 멈추나: 연준 점도표", "icon": "target", "look": "photo", "bg": "photo", "bg_src": "w_dots",
     "beats": [{"say": "워시가 든 이유는 성장과 물가의 폭이었습니다. 켈리 말대로 금리가 실물에 덜 닿는지는, 워시 본인도 2027년이 시험이라고 했습니다. 그럼 어디서 멈출까요. 연준 참가자들은 어디까지 오른다고 그렸을까요."}]}, 2)

bite("w_dots", [
    ("The", 129.6, "The median participant projects the appropriate federal funds rate to rise to 4.6 percent at the end of next year.", "중간값 참가자는 적정 정책금리가 내년 말 4.6%까지 오른다고 봅니다.")], 137.9,
    "의장은 본인은 점을 내지 않았다고 했습니다. 다만 동료들의 전망 요약을 이렇게 전했습니다.",
    "입장: 중간값으로 내년 말 정책금리 4.6%", "근거 — 멈추는 곳의 숫자를 의장 입으로(중간값 4.6%)", "점도표 중간값", 2)

add({"type": "bars", "title": "2027년 말 금리, 연준 참가자 18명의 점", "unit": "명", "emph": 1, "skin": "dark-doc",
     "label": "연준 경제전망요약(SEP) 2026.12.9 그림 2·3.E · 점 하나 = 참가자 한 명 · 현재 목표 범위 4~4.25%(중간 4.125%)",
     "items": [{"label": "세 번 더 올려 4.9%", "value": 8, "text": "8명", "t": "세 번"},
               {"label": "두 번 더 올려 4.6%", "value": 9, "text": "9명 (중간값)", "t": "두 번"},
               {"label": "두 번 내려 3.6%", "value": 1, "text": "1명", "t": "내려"}],
     "beats": [
         {"say": "점 하나가 참가자 한 명의 생각입니다. 내년 말 금리를 지금보다 두 번 더 올린 4.6%에 둔 사람이 9명, 세 번 더 올린 4.9%에 둔 사람이 8명, 오히려 내릴 거라고 본 사람이 1명입니다."}],
     "decide": D("ratio", "bars", "같은 단위(명) 세 칸 — 중간값이 9대 8로 아슬아슬하게 갈린다는 것을 길이로",
                 "'4.6%'라는 한 숫자 뒤의 갈림(9명 vs 8명)을 보게 한다", ["manual/README.md#3"],
                 [("compare", "항목이 아니라 분포"), ("versus", "맞대기는 뒤(닫기)에서 — 여기는 분포 먼저")],
                 "앞의 bars 는 두 값(비중), 여기는 세 칸의 분포 — 같은 막대지만 '분포'라서")}, 2)

add({"type": "compare", "title": "2027년 말 금리 점 — 석 달 새 (참가자 18명)",
     "label": "연준 경제전망요약(SEP) 2026.9.16·2026.12.9 그림 2·3.E · 분포 비교이며 개인별 이동이 아님 · 9월 인상 쪽 = 한 번 인상(4.375%) 8명, 인하 = 3.25~3.75% 4명",
     "cols": ["9월", "12월"], "row_h": 150,
     "rows": [{"label": "인상을 그린 사람", "a": "8명 (한 번)", "b": "17명 (두·세 번)"},
              {"label": "인하를 그린 사람", "a": "4명", "b": "1명"}],
     "beats": [
         {"say": "9월에는 내년에 금리가 오를 거라고 그린 사람이 18명 중 8명이었고, 그것도 한 번이었습니다.", "upto": 1},
         {"say": "12월엔 인상을 그린 사람이 17명이 됐고, 인하는 4명에서 1명으로 줄었습니다. 누가 생각을 바꿨는지는 알 수 없고, 분포만 비교한 것입니다.", "upto": 2, "show_result": True}],
     "skin": "dark-doc",
     "decide": D("ratio", "compare", "같은 18명의 석 달 전 vs 지금 — 점이 인상 쪽으로 쏠린 정도를 두 줄로",
                 "분포가 석 달 새 얼마나 바뀌었는지(8명 → 17명)", ["manual/README.md#3"],
                 [("bars", "시간 두 점이라 열 두 개의 표가 빠름"), ("versus", "맞대기는 닫기에서")],
                 "앞 bars 는 지금의 분포, 여기는 9월과 12월의 비교 — 뜻이 다름")}, 2)

add({"type": "bars", "title": "연준 중간값 경로 — 올랐다가 다시 내려옵니다 (9월엔 장기 3.2%)", "unit": "%", "emph": 1, "skin": "dark-doc",
     "label": "연준 경제전망요약(SEP) 2026.12.9 표 1 · 각 연말 정책금리 중간값(반올림) · 장기 = 연준이 보는 적정 금리 · 9월 장기 3.2%",
     "items": [{"label": "올해 말", "value": 4.1, "text": "4.1%", "t": "올해 말"},
               {"label": "2027 말", "value": 4.6, "text": "4.6%", "t": "내년 말"},
               {"label": "2028 말", "value": 4.1, "text": "4.1%", "t": "그다음 해"},
               {"label": "2029 말", "value": 3.6, "text": "3.6%", "t": "2029"},
               {"label": "장기", "value": 3.4, "text": "3.4%", "t": "길게 본"}],
     "beats": [
         {"say": "중간값 경로를 이어 보면, 올해 말 4.1%, 내년 말 4.6%, 그다음 해 4.1%, 2029년 3.6%입니다. 올리는 건 한동안이고 다시 내려온다는 그림입니다."},
         {"say": "그런데 길게 본 적정 금리는 9월 3.2%에서 3.4%로 올랐습니다. 내려오더라도 이전만큼 낮은 곳까지는 안 간다고 보는 사람이 늘었다는 뜻입니다."}],
     "decide": D("ratio", "bars", "한 줄 시간 순서 다섯 값 — '올랐다 내려오는 모양'을 막대 높이로",
                 "멈춘 뒤에는 내려오지만 바닥이 높아졌다는 것", ["manual/README.md#3"],
                 [("chart", "실제 가격 선이 아니라 전망 값"), ("compare", "두 열이 아니라 한 줄 경로")],
                 "앞 bars(분포)와 달리 시간 순서 — 같은 막대지만 경로")}, 2)

bite("w_jan", [
    ("We'll", 1150.3, "We'll apply the Jackson Hole standard when we meet seven, seven and a half weeks from now.", "7주, 7주 반 뒤 다음 회의에서도 잭슨홀 기준을 적용하겠습니다."),
    ("We'll", 1153.7, "We'll continue to evaluate what's happening.", "계속 상황을 평가하겠습니다.")], 1157.6,
    "다음 회의는 한 달 반쯤 뒤입니다. 의장은 이렇게 예고했습니다.",
    "입장: 다음 회의에도 같은 기준(잭슨홀)을 적용", "근거 — 다음 판가름이 언제인지를 의장 입으로", "다음 회의", 2)

# ═════════════ 전 — 같은 AI 투자, 두 얼굴 ═════════════
add({"type": "chapter", "num": "3", "title": "같은 AI 투자, 두 얼굴", "icon": "git-branch", "look": "photo", "bg": "photo", "bg_src": "w_prod",
     "beats": [{"say": "점이 두 번과 세 번으로 갈린 이유를 연준은 설명하지 않았습니다. 다만 의장은 투자를 사려는 힘으로도, 생산성을 만들 수 있는 힘으로도 말했습니다. 둘을 같은 AI 투자로 잇는 것은 우리의 해석입니다."}]}, 3)

bite("w_prod", [
    ("As", 1566.2, "As I look at what's happening in the economy, productivity has been moving up for the last couple of years.", "경제에서 벌어지는 일을 보면, 생산성은 최근 몇 해 동안 올라 왔습니다."),
    ("That's", 1573.5, "That's a trend that I expect, can't say with certainty, but I expect will continue.", "확신은 못 하지만, 이 추세가 이어지리라 기대합니다.")], 1579.9,
    "앞에서 의장은 기업 투자가 사려는 힘을 키운다고 했습니다. 다른 질문에서는 같은 경제를 생산성으로 설명했습니다.",
    "입장: 생산성이 올라 왔고 이어질 것으로 기대", "전의 첫 근거 — 같은 AI 경제를 공급 쪽(생산성)에서 본 본인의 말", "공급 쪽 발언: 생산성", 3)

bite("w_supply", [
    ("But", 1594.0, "But over the long term, I think there is a positive supply shock that is affecting the U.S. economy more than most of our trading partners.", "그러나 길게 보면, 대부분의 교역 상대국보다 미국 경제에 더 크게 작용하는 긍정적 공급 충격이 있다고 봅니다."),
    ("As", 1605.1, "As a result, potential GDP has moved up.", "그 결과 경제가 무리 없이 클 수 있는 한도, 잠재 GDP 가 올라갔습니다.")], 1607.6,
    "그리고 그 효과를 의장은 이렇게 불렀습니다.",
    "입장: 미국에는 긍정적 공급 충격이 있고 잠재 GDP 가 올랐다", "전의 두 번째 근거 — 공급 충격이라는 이름을 본인 입으로", "공급 쪽 발언: 긍정적 공급 충격", 3)

add({"type": "motionboard", "title": "같은 AI 투자, 두 가지로 읽힙니다",
     "label": "의장 모두 발언·질의응답(2026.12.9) · 장기 성장률 전망 2.0→2.2%, 장기 적정 금리 3.2→3.4%(SEP 9월·12월) · 두 갈래 구도는 이 채널의 가설 — 연준 문서에 참가자들이 이 때문에 갈렸다는 설명은 없음",
     "els": {
         "inv": {"kind": "card", "x": 960, "y": 280, "icon": "server", "label": "AI 투자 · 데이터센터", "value": "기업 설비투자 '놀라운 속도'", "w": 600},
         "dem": {"kind": "card", "x": 500, "y": 600, "icon": "shopping-cart", "label": "사려는 힘으로 남으면", "value": "물가를 밀어 세 번째 인상 (8명 쪽)", "w": 600},
         "sup": {"kind": "card", "x": 1420, "y": 600, "icon": "factory", "label": "만들 힘이 되면", "value": "생산성이 따라와 두 번에서 멈춤 (9명 쪽)", "w": 600},
         "a1": {"kind": "arrow", "from": "inv", "to": "dem", "label": "수요"},
         "a2": {"kind": "arrow", "from": "inv", "to": "sup", "label": "공급"},
         "b1": {"kind": "brush", "pts": [[260, 740], [740, 740]], "width": 16},
         "b2": {"kind": "brush", "pts": [[1180, 740], [1660, 740]], "width": 16},
         "f1": {"kind": "text", "x": 1420, "y": 860, "text": "연준 장기 성장률 전망 2.0% → 2.2%", "size": 40},
         "hyp": {"kind": "text", "x": 500, "y": 860, "text": "가설 · 갈린 이유는 연준이 밝히지 않음", "size": 40, "color": "red"}},
     "beats": [
         {"say": "여기서부터는 우리 가설입니다. 같은 AI 투자가 두 가지로 읽힙니다. 지금은 기업 투자가 놀라운 속도로 늘면서 사려는 힘을 키웁니다. 이쪽이 이어지면 물가가 안 내려오고, 세 번째 인상의 이유가 됩니다.",
          "do": ["inv", "a1", "dem", "b1"], "at": {"inv": "같은 AI 투자가", "a1": "사려는 힘을", "dem": "세 번째 인상", "b1": "세 번째 인상"}},
         {"say": "반대로 투자가 생산성으로 이어지면 만들 수 있는 힘이 커집니다. 이쪽이면 물가가 내려오고 두 번에서 멈출 수 있습니다. 연준 자신도 장기 성장률 전망을 2.0%에서 2.2%로 올렸습니다.",
          "do": ["a2", "sup", "b2", "f1"], "at": {"a2": "생산성으로", "sup": "두 번에서", "b2": "두 번에서", "f1": "장기 성장률"}},
         {"say": "다만 이 구도는 우리 가설입니다. 연준 참가자들이 이 때문에 갈렸다는 말은 어디에도 없습니다.",
          "do": ["hyp"], "at": {"hyp": "가설입니다"}},
         {"say": "의장은 이 장기 효과가 앞으로 몇 분기의 정책 결정과는 크게 상관없다고도 했습니다. 그래서 이 가설이 내년 점이 갈린 이유를 다 설명하지 못할 수도 있습니다.", "do": [{"hi": "f1"}]}],
     "decide": D("explain", "motionboard", "뒤집기 = '올리는 이유(수요)와 멈추는 이유(공급)가 같은 AI 투자'라는 한 고리를 갈래 그림으로 — 확인된 사실(의장의 두 발언·SEP 숫자)과 가설을 구분해 표시",
                 "점이 8명과 9명으로 갈릴 수 있는 한 가지 길을 가설로 가져간다", ["manual/templates/market-analysis.md#3"],
                 [("versus", "닫기에서 같은 틀로 쓸 것 — 여기는 갈래의 원인"), ("checklist", "원인과 결과의 갈래가 안 보임")])}, 3)

bite("w_credit", [
    ("is", 1770.6, "…in some of the sections of the economy where the credits are lower.", "…신용도가 낮은 일부 부문입니다."),
    ("Sections", 1777.4, "Sections of the economy like the build-out in data centers and the like.", "데이터센터 건설 같은 부문입니다."),
    ("There", 1784.3, "There, what are we seeing? We're seeing pretty tight conditions for some small subset of the sector. Pretty good conditions for the rest.", "거기서 무엇이 보이느냐면, 일부에는 꽤 조여진 조건이, 나머지에는 꽤 좋은 조건이 보입니다.")], 1793.6,
    "집값 질문에 답하다가 의장이 데이터센터 이야기를 꺼낸 대목입니다. 인상이 데이터센터에 닿는 한 길은 대출입니다.",
    "입장: 금융여건은 신용이 낮은 데이터센터 일부에서 조여졌다", "전의 확인된 사실 — 인상이 AI 투자에 닿는 길(신용)을 본인의 말로", "인상이 데이터센터에 닿는 곳: 낮은 신용", 3)

# ═════════════ 결 — 답 한 줄, 볼 것, 틀릴 경우 ═════════════
add({"type": "versus", "insight": True, "title": "갈리는 고리 — AI 투자는 수요인가, 공급인가",
     "label": "연준 경제전망요약(SEP) 2026.12.9 · 2027년 말 정책금리 점 · 갈리는 이유는 이 채널의 가설입니다",
     "even": True,
     "left": {"value": "세 번 더", "label": "참가자 8명 · 내년 말 4.9%", "icon": "trending-up"},
     "right": {"value": "두 번 더", "label": "참가자 9명 · 내년 말 4.6% (중간값)", "icon": "scale"},
     "beats": [
         {"say": "그래서 두 점을 나란히 놓겠습니다. 18명 중 8명은 내년에 세 번을, 9명은 두 번을 그렸습니다."},
         {"question": "갈리는 고리 — AI 투자는 수요인가, 공급인가",
          "say": "가설로 보면 둘이 갈리는 고리는 하나입니다. AI 투자가 물가를 미는 수요로 남느냐, 생산성이 되어 공급을 키우느냐입니다."}],
     "decide": D("compare", "versus", "닫기 = 같은 질문에 반대 결론 둘을 같은 무게로 — 점도표 8명 vs 9명",
                 "'내년 두 번 vs 세 번'과 갈림 고리(가설)를 가져간다", ["manual/templates/market-analysis.md#3"],
                 [("motionboard", "두 결론을 같은 무게·같은 틀로 놓는 데는 좌우 고정 틀")])}, 4)

add({"type": "checklist", "skin": "dark-doc", "g_skip": True, "title": "이 순서로 볼 것 넷", "x": 150, "text_w": 880,
     "label": "일정: 연준 FOMC 2027 일정(1월 26~27일·3월 16~17일, 3월은 점도표 갱신) · 한국 시간은 미국 14:00 결정 기준 +14시간 · 날짜는 공식 일정 · 투자 권유가 아닙니다",
     "pics": [{"t": "첫째", "kind": "lamps", "items": [
         {"t": "1월", "text": "1월 26~27일 회의", "icon": "landmark", "tag": "한국 1월 28일 새벽"},
         {"t": "3월", "text": "3월 새 점도표", "icon": "target", "tag": "한국 3월 18일 새벽"},
         {"t": "52%", "text": "3% 넘는 품목 비중", "icon": "activity", "tag": "52% 에서 내려오나"},
         {"t": "생산성", "text": "생산성 증가", "icon": "factory", "tag": "공급 쪽 근거"}]}],
     "rows": [{"label": "1월 26~27일 연준 회의", "state": "date", "t": "첫째", "label_full": "의장이 '잭슨홀 기준을 다시 적용'하겠다고 예고 — 결과는 한국 1월 28일 새벽"},
              {"label": "3월 16~17일 새 점도표", "state": "date", "t": "둘째", "label_full": "세 번 쪽 8명이 늘었나 줄었나가 갈림의 답"},
              {"label": "3% 넘게 오른 품목의 비중", "state": "date", "t": "셋째", "label_full": "52% 에서 내려오는지 — 의장이 보는 물가의 폭"},
              {"label": "생산성", "state": "date", "t": "넷째", "label_full": "의장이 공급 쪽 근거로 든 것 — 꺾이면 '두 번에서 멈춘다'는 그림이 약해짐"}],
     "beats": [
         {"say": "볼 것은 넷입니다. 첫째, 1월 26~27일 연준 회의입니다. 의장은 잭슨홀 기준, 곧 물가가 분명히 충분한 속도로 내려오는지를 이번에도 적용하겠다고 했습니다.", "upto": 1},
         {"say": "한국 시간으로는 1월 28일 새벽에 결과가 나옵니다. 둘째, 3월 16~17일 회의의 새 점도표입니다. 세 번 쪽 8명이 늘었는지 줄었는지가 답입니다.", "upto": 2},
         {"say": "셋째, 3%를 넘게 오른 품목의 비중입니다. 52%에서 내려오는지를 보면 됩니다.", "upto": 3},
         {"say": "넷째, 생산성입니다. 의장이 공급 쪽 근거로 든 것이라, 이게 꺾이면 두 번에서 멈춘다는 그림이 약해집니다.", "upto": 4}],
     "decide": D("say-vs-do", "checklist", "닫기 신호 — 날짜 있는 판가름 둘과 숫자 둘을 순서대로", "무엇이 나오면 누가 맞는지를 날짜로 가져간다", ["manual/README.md#3"],
                 [("bars", "항목마다 단위가 다름")])}, 4)

add({"type": "checklist", "skin": "dark-doc", "g_skip": True, "title": "틀리는 경우", "x": 150, "text_w": 880,
     "label": "의장 질의응답(2026.12.9) · 노동력 통계는 이 채널이 확인하지 못함(BLS 접근 차단) · 이 영상의 갈림 설명은 가설",
     "pics": [{"t": "틀리는", "kind": "cond", "tone": "warn", "if": ["만약", "실업수당 청구가 늘기 시작하면"], "then": ["그러면", "'일자리는 약해도 괜찮다'는 설명이 흔들림"], "note": "의장이 가장 믿는다던 지표"}],
     "rows": [{"label": "의장이 틀리면: 해고가 늘기 시작함", "state": "warn", "t": "첫째", "label_full": "실업수당 청구는 의장이 '가장 좋은 지표'라고 한 것 — 이게 늘면 낮은 일자리 증가를 노동력 탓으로 돌릴 수 없음"},
              {"label": "전제가 틀리면: 일하려는 사람이 안 느림", "state": "warn", "t": "둘째", "label_full": "노동력 증가가 느리다는 건 의장의 판단 — 우리가 확인하지 못함. 아니라면 낮은 일자리 증가는 진짜 약세"},
              {"label": "우리 가설이 틀리면: 갈림은 AI 때문이 아님", "state": "no", "t": "셋째", "label_full": "연준은 점이 갈린 이유를 밝히지 않았음 — 8명과 9명의 차이는 물가 경로 전망 등 다른 곳에 있을 수 있음"}],
     "beats": [
         {"say": "틀리는 경우도 적어 두겠습니다. 첫째, 의장이 가장 믿는다던 실업수당 청구가 늘기 시작하면, 일자리가 약해도 괜찮다는 설명이 흔들립니다. 둘째, 일하려는 사람이 생각보다 빠르게 늘고 있다면 낮은 일자리 증가는 진짜 약세입니다. 이건 우리가 확인하지 못했습니다.", "upto": 2},
         {"say": "셋째, 점이 갈린 이유가 AI 투자가 아닐 수 있습니다. 연준은 이유를 밝히지 않았고, 이 영상의 구도는 가설이라 갈림을 다 설명하지 못할 수도 있습니다.", "upto": 3}],
     "decide": D("say-vs-do", "checklist", "만약에 검수의 결과 — 결론을 가장 흔드는 셋을 한 장에", "어디까지가 확인이고 어디부터가 가정인지 분명히 한다", ["manual/README.md#3"],
                 [("bars", "숫자가 아니라 조건")], "앞 checklist 는 '볼 것', 여기는 '틀리는 경우'(cond 그림)")}, 4)

add({"type": "motionboard", "title": "한국 투자자에게 닿는 길 둘",
     "label": "의장 질의응답·모두 발언(2026.12.9) · 달러 약 5% 상승(무역가중, 9월 이후) · 환율 부담 경로는 일반적인 설명이고 이 영상의 확인 대상 아님 · 데이터센터 건설과 두 회사 수요의 연결은 가설 · 투자 권유가 아닙니다",
     "els": {
         "me": {"kind": "person", "x": 960, "y": 470, "name": "한국 투자자", "role": "반도체·미국 주식 보유"},
         "usd": {"kind": "card", "x": 480, "y": 330, "icon": "dollar-sign", "label": "달러", "value": "9월 이후 약 5% 상승 (의장)", "w": 560},
         "krw": {"kind": "card", "x": 480, "y": 700, "icon": "globe", "label": "한국 주식의 외국인", "value": "원화가 약하면 달러 수익이 줄어듦 (일반 경로)", "w": 600},
         "a1": {"kind": "arrow", "from": "usd", "to": "krw", "label": ""},
         "dc": {"kind": "card", "x": 1440, "y": 330, "icon": "server", "label": "데이터센터 건설 자금", "value": "신용 낮은 쪽은 이미 조여짐 (의장)", "w": 600},
         "mem": {"kind": "card", "x": 1440, "y": 700, "icon": "cpu", "label": "SK하이닉스 · 삼성전자", "value": "AI 메모리 수요는 건설이 이어지느냐에", "w": 600},
         "a2": {"kind": "arrow", "from": "dc", "to": "mem", "label": "가설"}},
     "beats": [
         {"say": "한국 투자자에게 이 이야기가 닿는 길은 둘입니다. 하나는 달러입니다. 의장은 9월 이후 달러가 교역 상대국 통화들에 비해 5% 가까이 올랐다고 했습니다. 달러가 강하면 원화는 약해지고, 외국인이 한국 주식에서 얻는 달러 수익이 줄어드는 것이 일반적인 경로입니다.",
          "do": ["me", "usd", "a1", "krw"], "at": {"me": "한국 투자자에게", "usd": "달러입니다", "krw": "원화는"}},
         {"say": "다른 하나는 데이터센터 자금입니다. 의장 말로는 신용이 낮은 쪽은 이미 꽤 조여졌습니다. 데이터센터 건설이 이어지느냐는 SK하이닉스와 삼성전자의 AI 메모리 수요와 이어져 있다는 것이 우리 가설이고, 세 번째 인상이 오면 이 자금이 더 비싸질 수 있습니다.",
          "do": ["dc", "a2", "mem"], "at": {"dc": "데이터센터 자금", "mem": "SK하이닉스"}}],
     "decide": D("explain", "motionboard", "끝은 한국 투자자의 종목으로 — 연준 말이 닿는 두 길(달러, 데이터센터 자금)을 투자 권유 없이",
                 "무엇을 보면 되는지만 가져간다", ["manual/README.md#3"],
                 [("checklist", "두 갈래의 원인-결과 흐름이 안 보임")], "앞 motionboard 와 달리 두 줄의 흐름(원인→결과) 둘을 나란히")}, 4)

add({"type": "outro", "title": "일자리가 아니라 수요를 봤다 — 멈추는 곳은 내년 4.6%, 갈림은 AI 투자가 수요냐 공급이냐 (해석)",
     "sub": "출처는 설명란에 · 투자 권유가 아닙니다", "dark": True,
     "beats": [
         {"say": "처음 질문으로 돌아가겠습니다. 일자리가 약한데도 연준은 무엇을 보고 올렸나. 우리의 해석으로는, 워시가 내세운 근거는 일자리 숫자가 아니라, 사려는 힘이 만들 힘을 넘는다는 것, 곧 센 성장과 넓게 오른 물가였습니다. 어디서 멈추나. 중간값으로는 내년 말 4.6%, 두 번 더입니다."},
         {"say": "다만 그 두 번이 확정은 아닙니다. 18명 중 8명은 세 번을 그렸고, 가설로는 그 갈림이 AI 투자가 수요로 남느냐 생산성이 되느냐에 달려 있습니다. 다음 확인은 1월 26~27일 회의입니다."}]}, 4)

REASON = {
    "map_causal": "인과 지도는 여러 고리가 이어지는 사슬용 — 이 장면은 한 가지(발언·표·갈래·정리)를 보이는 일이라 더 직접적인 화면을 고름",
    "card_type": "글자 카드는 설명이 아님(사용자 12-04·12-07) — 두 막대·사람·화살표가 먼저",
    "versus": "맞대기는 두 결론이 놓일 때 — 이 장면은 한 사람의 근거 발언 하나",
    "newspapers": "매체 제목 비교 화면은 제목이 본론일 때 — 여기는 이름 있는 사람의 반대 결론이 본론(기사는 출처 label)",
    "people": "인물 소개 화면은 이름표뿐이라 맞서는 숫자·결론이 안 보임",
    "bignum": "큰 숫자 카드 금지(11-26) — 근거는 자료, 뜻은 그림",
    "kb": "용어 풀이 카드는 글 — 그림이 먼저",
    "chart": "실제 가격 선이 아니라 전망·분포 값",
    "quote": "원본이 있어 본인 영상으로 — 글 카드는 원본이 없을 때만",
}
_ep = P / "02_script/edit_plan.json"
if _ep.exists():
    for _r in json.loads(_ep.read_text(encoding="utf-8")).get("scenes", []):
        _sc = next((x for x in scenes if x["id"] == _r.get("scene")), None)
        _rec = _r.get("recommended_scenes") or []
        if _sc and _sc.get("decide") and _rec and _sc["type"] not in _rec and _rec[0] not in [o["id"] for o in _sc["decide"]["over"]]:
            _sc["decide"]["over"].append({"id": _rec[0], "why_not": REASON.get(_rec[0], "이 장면이 하는 일과 맞지 않음 — 위 why 참고")})

spec = {
    "asof": "2026년 12월 10일",
    "opinion_tag": False,
    "title": "워시 연준 의장 \"인플레이션은 너무 높다\" — 일자리가 약한데 왜 올렸고, 어디서 멈추나",
    "brand": "market",
    "zoom": "off",
    "core_message": "연준은 12월 9일 12 대 0 으로 금리를 올려 4~4.25%로 만들었다. 의장 워시가 본 것은 월 일자리 숫자(본인도 역사적으로 낮다고 인정)가 아니라 수요가 공급을 넘는지 — 성장 전망 2.3→2.9%, 3% 넘게 오른 품목 52%. 중간값으로 멈추는 곳은 내년 말 4.6%(두 번 더)지만 참가자 18명 중 8명은 세 번을 그렸고, 이 채널의 가설은 그 갈림이 AI 투자가 수요로 남느냐 생산성이 되느냐라는 것이다. 다음 확인은 1월 26~27일 회의.",
    "question": "일자리가 약한데도 연준은 무엇을 보고 올렸고, 어디서 멈추나?",
    "logic": [
        "열기: 워시 '인플레이션은 너무 높다… 시험은 2027년'(원본) → 같은 날 '일자리 증가는 역사적으로 낮다'(원본) → 질문 + 결론 먼저",
        "1장 무엇을 보고: 잭슨홀 기준(수요≈공급) → 수요 근거(설비투자) → 석 달 전 전망 비교 → 일자리 쪽(실업수당 청구, ±12만 명 오차) → 물가의 폭(52% vs 32%) → 반대 결론(켈리 '올릴 필요 없다', CNBC 기사)",
        "2장 어디서 멈추나: 중간값 4.6% → 점 분포 9 vs 8 → 올랐다 내려오는 경로(장기 3.4%) → 1월 회의 예고",
        "전: 같은 AI 투자 두 얼굴 — 생산성·긍정적 공급 충격(원본) vs 설비투자 수요 → 데이터센터 낮은 신용에 이미 조임(원본)",
        "결: versus 8명 vs 9명 → 볼 것 넷 → 틀리는 경우 → 한국 투자자 → 답 한 줄"],
    "compare_to": [
        {"value": "12월 전망 올해 성장률 2.9%", "to": "9월 전망 2.3%"},
        {"value": "3% 넘게 오른 품목 52%", "to": "팬데믹 이전 20년 32%"},
        {"value": "2027년 말 금리 점: 4.6% 9명 · 4.9% 8명", "to": "9월엔 인상을 그린 사람 8명(한 번)"}],
    "analogies": [{"a": "사려는 힘 vs 만들 수 있는 힘", "b": "총수요 vs 총공급 — 간격이 물가 압력"}],
    "past_cases": [],
    "glossary": [
        {"term": "점도표", "plain": "연준 참가자 18명이 각자 '연말 금리가 어디일 것 같다'를 점으로 찍은 표"},
        {"term": "총수요 · 총공급", "plain": "나라 전체가 사려는 힘 · 만들 수 있는 힘"},
        {"term": "근원 물가(PCE)", "plain": "식품·에너지처럼 널뛰는 것을 뺀 물가"},
        {"term": "실업수당 청구", "plain": "해고돼 수당을 새로 신청한 사람 수 — 해고가 늘면 늘어남"},
        {"term": "무역가중 달러", "plain": "교역 비중을 반영한 달러의 평균 가치"},
        {"term": "신용 가산금리", "plain": "신용이 낮은 회사가 더 내야 하는 이자 차이"}],
    "package": {
        "title": "워시 연준 의장 \"인플레이션은 너무 높다\" — 일자리가 약한데 왜 올렸고, 어디서 멈추나",
        "title_options": [
            "워시 연준 의장 \"인플레이션은 너무 높다\" — 일자리가 약한데 왜 올렸고, 어디서 멈추나",
            "워시 \"시험은 2027년\" — 연준 점도표 9명 vs 8명, 내년 두 번이냐 세 번이냐",
            "연준 의장 워시가 일자리 대신 본 것 — 금리는 내년 4.6%에서 멈출까"],
        "title_why": ["이름 + 따옴표 결론(원본 확인된 말) + 질문", "이름 + 따옴표 + 갈림 숫자", "주어 + 반전 + 답의 숫자"],
        "thumb_test": ["A", "B", "C"],
        "tags": ["연준", "워시", "케빈 워시", "FOMC", "금리 인상", "점도표", "12월 FOMC", "인플레이션", "고용", "실업수당 청구",
                 "AI 투자", "데이터센터", "생산성", "달러", "SK하이닉스", "삼성전자", "미국 금리", "2027 금리"],
        "hashtags": ["연준", "워시", "FOMC"]},
    "footage": footage,
    "direction": {
        "pick": "hybrid-causal — 원본형: 인물 한 명의 말을 주어로, 장마다 원본 발언 → 의문 → 그림 설명, 전은 같은 사람의 두 발언",
        "over": [{"id": "docu", "why_not": "역사 사건용 — 이 편은 살아 있는 판단 해부"},
                 {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                 {"id": "moneycrew", "why_not": "원본 발언을 들려줘야 하는 편"}],
        "vocabulary": ["bite", "motionboard", "compare", "bars", "versus", "checklist", "chapter", "outro"],
        "refs": ["manual/templates/market-analysis.md", "manual/README.md#3"],
        "why": "질문이 '왜 올렸고 어디서 멈추나'라서, 올린 당사자의 말(왜)과 연준 점도표(어디서)를 같은 영상에서 맞대야 한다",
        "intent": "시청자는 워시의 판단 기준(수요 > 공급), 멈추는 곳(내년 4.6%, 9 vs 8), 갈림의 가설(AI 투자의 두 얼굴), 다음 확인(1월 26~27일)을 들고 간다"},
    "scenes": scenes,
}

(P / "02_script/hybrid.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
(P / "02_script/cuts.json").write_text(json.dumps(CUTS, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes", len(scenes), "bites", sum(s["type"] == "bite" for s in scenes),
      "warsh sec", round(sum(g["end"] - g["start"] for v in CUTS.values() for g in v), 1))
