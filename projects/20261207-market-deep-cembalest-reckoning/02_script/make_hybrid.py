# -*- coding: utf-8 -*-
"""hybrid.json + cuts.json 생성기 — 20261207-market-deep-cembalest-reckoning
원본 시각은 Drive 캐시의 받아 적기(small.en, 절대 초)에서 옮김. 다시 만들려면: python make_hybrid.py
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
DOAC = "https://www.youtube.com/watch?v=H09zz0PMOIQ"
GS = "https://www.youtube.com/watch?v=ijKv4HiYFr0"
PDF = "https://am.jpmorgan.com/content/dam/jpm-am-aem/global/en/insights/eye-on-the-market/ai-tracker-amv.pdf"
C_CREDIT = "The Diary Of A CEO 공식 채널 (YouTube) · 2026.12.03 공개(현지)"
C_TITLE = "He Made 12 Predictions, Most Came True: Prepare For The Great AI Reckoning! | Michael Cembalest"
G_CREDIT = "Goldman Sachs 공식 채널 (YouTube) · Goldman Sachs Exchanges · 2026.12.04 공개(현지, 녹화 11.24)"
G_TITLE = "The Importance of Staying Invested Through Market Cycles"
C_WHO, C_ROLE = "마이클 셈발레스트", "JP모건 자산운용 시장·투자전략 의장 · 38년 차 · 12월 3일 공개 인터뷰"
G_WHO, G_ROLE = "샤르민 모사바-라마니", "골드만삭스 자산관리 투자전략그룹 대표 · 1993년 입사, 올해 말 은퇴"
OP = "의견이며 사실이 아닙니다"

# ---------------------------------------------------------------- 원본 발언 (절대 초, 받아 적기 기준)
BITES = {
 "c_never": (DOAC, C_WHO, [[
   (274.4, 276.0, "I've been doing this for 38 years.", "저는 이 일을 38년 했습니다."),
   (276.4, 291.4, "I have never seen a sector go from being the most profitable companies in the entire market and financing everything they're doing with their own internally generated money, to all of a sudden financing it at the same pace, if not faster, with other people's money.",
    "시장 전체에서 가장 돈을 잘 버는 회사들이, 하는 일 전부를 스스로 번 돈으로 대다가, 갑자기 같은 속도로, 아니 더 빠르게 남의 돈으로 대는 걸 본 적이 없습니다."),
   (291.8, 296.0, "Because once your free cash flow goes down or negative, that means you're borrowing in the debt markets.",
    "잉여현금흐름이 줄거나 마이너스가 되면, 채권시장에서 빌린다는 뜻이기 때문입니다."),
 ]]),
 "g_stay": (GS, G_WHO, [[
   (451.5, 460.0, "And so one factor to keep in mind is the markets will go to the extreme. Markets can be irrational and markets are not efficient.",
    "기억할 것 하나는, 시장은 극단으로 간다는 겁니다. 시장은 비이성적일 수 있고, 효율적이지 않습니다."),
   (460.8, 470.2, "And so one has to recognize that that creates opportunities, but one should be very careful of taking advantage of these opportunities only if one can have high conviction.",
    "그게 기회를 만든다는 건 알아야 하지만, 그 기회를 잡는 건 확신이 높을 때만, 아주 조심해서 해야 합니다."),
   (471.1, 484.2, "Otherwise, just stay invested. And just like a very good physician, do not invade the body. Do not invade your portfolio and make changes unless one has very high conviction that one knows something that the market doesn't know.",
    "아니라면 그냥 투자를 유지하십시오. 좋은 의사가 몸에 함부로 칼을 대지 않듯이, 시장이 모르는 걸 내가 안다는 아주 높은 확신이 없다면 포트폴리오에 손대지 마십시오."),
 ], [
   (493.1, 494.3, "So don't panic, for example.", "그러니까, 겁먹지 말라는 뜻입니다."),
 ]]),
 "c_rail": (DOAC, C_WHO, [[
   (175.8, 184.5, "But right now, we're in the midst of a capital spending boom, the likes of which hasn't really occurred since the 1880s. This is now bigger than anything since the railroads.",
    "지금 우리는 1880년대 이후로 없던 설비투자 붐 한가운데 있습니다. 철도 이후로 이보다 큰 건 없었습니다."),
   (185.2, 201.3, "And as an investor, you have to pay very close attention to when that much capital gets mobilized and deployed on one thing. Because it tends to starve other sectors of capital. It tends to drive the cost of capital up for other sectors and industries.",
    "투자자라면 그만큼의 돈이 한 가지에 몰릴 때를 아주 주의해서 봐야 합니다. 다른 분야는 돈이 말라 가고, 다른 산업이 돈을 빌리는 값이 올라가기 때문입니다."),
   (201.3, 210.7, "And that has implications for everything. And it even has implications for the treasury. Because now the treasury has to compete with hyperscalers and the other big tech companies for money.",
    "그건 모든 것에 영향을 줍니다. 미국 재무부에도 영향을 줍니다. 이제 재무부가 하이퍼스케일러와 다른 빅테크와 돈을 두고 경쟁해야 하기 때문입니다."),
 ]]),
 "c_opm": (DOAC, C_WHO, [[
   (341.5, 352.3, "When they start using other people's money, first of all, it's driving up the cost of capital in the economy in ways that it wasn't doing before when they were using their own internally generated cash flow.",
    "남의 돈을 쓰기 시작하면, 우선 경제 전체에서 돈을 빌리는 값이 올라갑니다. 스스로 번 현금으로 할 때는 없던 일입니다."),
   (352.7, 367.3, "Google, Microsoft, Amazon, Meta, these are some of the most profitable companies in the history of corporate finance, which is one big way that this is different than the dot-com boom when it was the sock puppet and pets.com and a bunch of unprofitable companies.",
    "구글, 마이크로소프트, 아마존, 메타는 기업 금융 역사에서 손꼽히게 돈을 잘 버는 회사들입니다. 양말 인형 광고의 펫츠닷컴 같은, 돈 못 버는 회사들이던 닷컴 붐과 크게 다른 점입니다."),
   (369.8, 382.5, "But when they start using other people's money, the dynamic changes because now they're borrowing from pension plans. They're borrowing from insurance companies doing structured credit where they're trying to keep some of the stuff off balance sheet.",
    "그런데 남의 돈을 쓰기 시작하면 판이 바뀝니다. 연금에서 빌리고, 보험사에서 빌리고, 일부는 장부 밖에 두려는 구조화 금융을 합니다."),
 ], [
   (426.4, 443.2, "Debt markets bring out the worst in everyone. Because they try to hide things. They try to keep things off balance sheet. And every bad thing that I've ever seen at some point comes out of some kind of debt-related problem.",
    "빚 시장은 모두의 가장 나쁜 면을 끌어냅니다. 뭔가를 숨기려 하고, 장부 밖에 두려 하기 때문입니다. 제가 본 나쁜 일은 전부, 언젠가는 빚과 얽힌 문제에서 나왔습니다."),
 ]]),
 "c_dotcom": (DOAC, C_WHO, [[
   (3830.3, 3851.2, "The two longest recessions in the United States took place during this parallel era that we were talking about earlier of the railroads. The magnitude of the railroad spending is the only thing we've seen that's similar to what's going on now. And when the railroad spending stopped twice in the 1880s and 1890s and it just kind of seized up, you had the two longest recessions in the history of the United States.",
    "미국에서 가장 길었던 두 번의 경기 침체는, 앞서 말한 철도 시대에 있었습니다. 지금과 비슷한 크기의 투자는 철도뿐이었습니다. 1880년대와 1890년대에 철도 투자가 두 번 멈춰 서자, 미국 역사상 가장 긴 두 번의 침체가 왔습니다."),
   (3857.0, 3883.1, "I don't think the dot-com era is a good parallel because if people remember in 2001, 95% of all the fiber that was put in the ground was unlit. The data center vacancy rate right now is 1%. So we're not dealing with unused capital investments. It's just the speed of the thing and some of the other adjustments and debt consequences that are a problem.",
    "닷컴 시대는 좋은 비교가 아니라고 봅니다. 2001년에는 땅에 깐 광섬유의 95%가 놀고 있었습니다. 지금 데이터센터 공실률은 1%입니다. 안 쓰이는 투자를 다루는 게 아닙니다. 문제는 속도, 그리고 빚이 가져올 결과입니다."),
 ]]),
 "g_themes2": (GS, G_WHO, [[
   (372.4, 394.2, "As you mentioned, Allison, the two key themes are U.S. preeminence and stay invested. And the stay invested applies to U.S. equities. It's not an issue for all equities. We don't say, oh, stay invested in emerging markets. We actually say, be very cautious when investing in emerging markets and have very limited exposure. So it's stay invested in U.S. equities.",
    "말씀하신 대로 핵심 주제는 둘, 미국의 우위와 투자 유지입니다. 투자 유지는 미국 주식 이야기입니다. 모든 주식이 아닙니다. 신흥국에 머물라고는 하지 않습니다. 오히려 신흥국은 아주 조심해서, 아주 적게 담으라고 합니다. 그러니까 미국 주식에 머물라는 겁니다."),
  ], [
   (406.4, 414.1, "If we just look at the last several days, we've had huge moves in the market, including in the S&P 500.",
    "최근 며칠만 봐도 S&P 500을 포함해 시장이 크게 움직였습니다."),
  ], [
   (425.0, 437.9, "…a market cap of an asset base that was about, let's say, 67 trillion dollars at its peak in October and at its trough just under 60 trillion. That's a huge move.",
    "S&P 500 시가총액은 10월 정점에 67조 달러쯤, 저점에서 60조 달러 조금 아래였습니다. 엄청난 움직임입니다."),
   (438.3, 451.2, "What has changed that would explain that in the S&P 500 when you're thinking of phenomenal earnings in 2026 and pretty good, robust earnings in 2027 when we think of our outlook?",
    "2026년 이익은 놀라웠고 2027년도 꽤 탄탄하다고 보는데, 무엇이 바뀌었길래 이렇게 움직였을까요?"),
 ]]),
 "c_reckon2": (DOAC, C_WHO, [[
   (2177.4, 2209.5, "By 2031 or 2030, all of US federal government revenue will be consumed by entitlement spending and interest on the debt. A country can't just spend all of its money on entitlements and interest and expect everything to turn out okay. So there's going to have to be a reckoning of some kind with taxation and public spending before then.",
    "2030년이나 2031년이면 미국 연방정부 수입 전부가 의무 지출과 빚 이자로 나갑니다. 나라가 가진 돈을 전부 의무 지출과 이자에만 쓰면서 괜찮기를 바랄 수는 없습니다. 그러니 그 전에 세금과 공공 지출을 두고 어떤 식으로든 정산이 있어야 합니다."),
   (2209.7, 2228.2, "And the way that I think this plays out is you have to have a train wreck in the bond markets. So step one would be you start seeing interest rates drifting up, but not because of inflation, but because of a loss of buyers internationally and domestically.",
    "제가 보기엔 이렇게 흘러갑니다. 채권시장에서 열차 사고가 나야 합니다. 첫 단계는 금리가 슬금슬금 오르는 건데, 물가 때문이 아니라 나라 안팎에서 사 줄 사람이 줄어서입니다."),
 ], [
   (2365.6, 2373.8, "And so you'll start to see the Asian and Middle Eastern sovereign wealth funds slow down their rate of treasury purchases, because they're losing confidence in the U.S.",
    "그러면 아시아와 중동의 국부펀드들이 미국 국채 사는 속도를 늦추기 시작할 겁니다. 미국에 대한 믿음을 잃기 때문입니다."),
  ], [
   (2374.9, 2376.7, "There's no evidence this is happening right now.", "지금 그런 일이 벌어지고 있다는 증거는 없습니다."),
 ], [
   (2411.9, 2414.5, "Does AI change this picture?", "(진행자) AI가 이 그림을 바꿀까요?"),
   (2414.6, 2425.5, "That's the dream. The dream is that it unleashes a productivity boom that makes the economy grow on its own. I don't know.",
    "그게 꿈입니다. AI가 생산성 붐을 일으켜 경제가 스스로 크게 만드는 것. 저는 모르겠습니다."),
 ], [
   (2527.9, 2533.7, "You have a debt crisis. You have an equity market meltdown, and that will force the great reckoning.",
    "빚 위기가 오고, 주식시장이 무너지고, 그게 대정산을 강제할 겁니다."),
 ]]),
 "g_resil": (GS, G_WHO, [[
   (908.8, 953.2, "One of the investment themes that we have along with U.S. preeminence and staying invested is U.S. resilience. For 2026, the cover was U.S. resilient, resilient. And time and time again, we are surprised by the incredible resilience of the U.S. economy. The system of checks and balances, the rule of law, the fact that the pendulum is not allowed to swing too far. If it goes too far to the left, it swings back and goes too far to the right and then it swings back again.",
    "미국의 우위, 투자 유지와 함께 저희가 가진 주제가 미국의 회복력입니다. 2026년 전망 표지는 '미국, 회복력, 회복력'이었습니다. 미국 경제의 회복력에는 번번이 놀랍니다. 견제와 균형, 법치, 그리고 진자가 너무 멀리 가도록 두지 않는다는 것. 왼쪽으로 너무 가면 돌아오고, 오른쪽으로 너무 가면 또 돌아옵니다."),
 ], [
   (993.2, 1001.5, "Things aren't going to be that different. We actually say in our industry, the most dangerous words are this time is different, because it rarely is.",
    "크게 다르지 않을 겁니다. 저희 업계에선 가장 위험한 말이 '이번엔 다르다'라고 합니다. 거의 다르지 않기 때문입니다."),
 ]]),
}
# 받아 적기의 귀 착오를 원문 표기로 고침 (find 문장은 화면 영문 줄)
SUBS_FIX = {}

FOOT = {}
CUTS_ABS = {}
for key, (url, who, segs) in BITES.items():
    a = min(s[0][0] for s in segs) - 1.5
    b = max(s[-1][1] for s in segs) + 1.5
    a = round(max(0, a), 1)
    b = round(b, 1)
    def mmss(x):
        m, s = divmod(x, 60)
        return f"{int(m)}:{s:04.1f}" if m < 60 else f"{int(m // 60)}:{int(m % 60):02d}:{s:04.1f}"
    FOOT[key] = {"file": f"{key}.mp4", "url": url, "start": mmss(a), "end": mmss(b), "who": who,
                 "rights": "broadcast" if url == DOAC else "official",
                 "credit": C_CREDIT if url == DOAC else G_CREDIT,
                 "title": C_TITLE if url == DOAC else G_TITLE,
                 "date": "2026-12-03 (현지)" if url == DOAC else "2026-12-04 (현지, 녹화 11-24)"}
    CUTS_ABS[key] = (a, segs)

DOCS = {
 "doc_p04": ("JP모건 AI Tracker (2026.12) 4쪽 — 'AI era tech capex and the revenue needed to support it'", "2026-12"),
 "doc_p25": ("JP모건 AI Tracker (2026.12) 25쪽 — '…but in 2025, hyperscaler AI debt financing began to rise sharply'", "2026-12"),
 "doc_p28": ("JP모건 AI Tracker (2026.12) 28쪽 — 'Off balance sheet obligations'", "2026-12"),
 "doc_p24": ("JP모건 AI Tracker (2026.12) 24쪽 — 'Tech debt financing of capex still low vs dot com era…'", "2026-12"),
 "doc_p51": ("JP모건 AI Tracker (2026.12) 51쪽 — 'The earnings windfall for AI supply chain companies still dwarfs earnings benefits for AI adopters…'", "2026-12"),
 "doc_p50": ("JP모건 AI Tracker (2026.12) 50쪽 — 'How durable is token spending?'", "2026-12"),
}
for k, (t, d) in DOCS.items():
    FOOT[k] = {"file": f"{k}.mp4", "url": PDF, "who": "JP모건 자산운용 (마이클 셈발레스트)",
               "credit": "JP모건 자산운용 'Eye on the Market — AI Tracker' PDF 원문 화면 · 인용",
               "license": "인용 · 공개 보고서 일부", "rights": "quote", "cover": False, "title": t, "date": d}

BOX = {k: {b["frag"]: b["box"] for b in v["boxes"]} for k, v in json.loads((HERE / "doc_boxes.json").read_text(encoding="utf-8")).items()}


def pad(b, px=14, py=10):
    return [b[0] - px, b[1] - py, b[2] + 2 * px, b[3] + 2 * py]


def row(*frags, doc="doc_p04"):
    bs = [BOX[doc][f] for f in frags]
    x0 = min(b[0] for b in bs); y0 = min(b[1] for b in bs)
    x1 = max(b[0] + b[2] for b in bs); y1 = max(b[1] + b[3] for b in bs)
    return pad([x0, y0, x1 - x0, y1 - y0])


def zf(beat, frags, ko, doc="doc_p04", view=(900, 300)):
    """원문 확대 focus — ytflow.stages.directions.zoom_focus 와 같은 규칙 (여러 조각이면 합친 글자 상자)."""
    bs = [BOX[doc][f] for f in frags]
    x = min(b[0] for b in bs); y = min(b[1] for b in bs)
    w = max(b[0] + b[2] for b in bs) - x; h = max(b[1] + b[3] for b in bs) - y
    vw, vh = max(w + 120, view[0]), max(h + 80, view[1])
    cx, cy = x + w / 2, y + h / 2
    cam = [round(min(max(0, cx - vw / 2), 1920 - vw)), round(min(max(0, cy - vh / 2), 1080 - vh)), round(vw), round(vh)]
    return {"beat": beat, "box": cam, "mark": [x, y, w, h], "frag": " / ".join(frags), "ko": ko, "label": ko}


def bite(src, beats, label, role=None, who=None, dim=None, note=""):
    url, w, segs = BITES[src]
    cuts = [{"find": " ".join(s[2] for s in seg), "ko": " ".join(s[3] for s in seg)} for seg in segs]
    sc = {"type": "bite", "insight": True, "label": f"{OP} · {label}", "who": who or w,
          "role": role or (C_ROLE if url == DOAC else G_ROLE),
          "clip": {"src": src, "lang": "en", "cuts": cuts}, "beats": beats}
    if dim:
        sc["dim"] = dim
    sc["decide"] = {"situation": "said", "pick": "bite",
                    "over": [{"id": "quote", "why_not": "원본 영상이 있어 본인 목소리로 들려줄 수 있음 — 글 카드는 원본이 없을 때만"},
                             {"id": "card_type", "why_not": "카드로 줄이면 그 사람이 어떤 논리로 말하는지 안 보임 — 원본 영상이 있으면 영상 (2026-11-27 사용자)"}],
                    "why": note or f"{w}의 판단을 본인 목소리로 — 판단의 주인을 분명히",
                    "intent": "누가 무엇을 말했는지 원본으로 듣는다", "refs": ["manual/templates/market-analysis.md"]}
    return sc


def dec(sit, pick, over, why, intent, differs=None):
    d = {"situation": sit, "pick": pick, "over": [{"id": a, "why_not": b} for a, b in over], "why": why, "intent": intent,
         "refs": ["manual/templates/market-analysis.md"]}
    if differs:
        d["differs"] = differs
    return d


S = []
# ================================================================ 열기
S.append(bite("c_never", [{"say": "JP모건 자산운용에서 시장과 투자 전략을 맡은 의장, 마이클 셈발레스트. 이 일을 38년 했다는 그가, 미국 시각 12월 3일 공개된 인터뷰에서 이렇게 말합니다."}],
              "The Diary Of A CEO 인터뷰 (현지 12월 3일 공개) · 4분 31초",
              note="이 편의 축이 되는 그의 경고를 첫 화면에 본인 목소리로 — 결론이 아니라 '처음 본다'는 관찰"))
S.append(bite("g_stay", [{"say": "다음 날 공개된 골드만삭스 대담에서는 결이 다른 말이 나왔습니다. 골드만삭스에 33년 있으면서 투자전략그룹을 이끌어 온 샤르민 모사바-라마니입니다. 올해 말 은퇴합니다."}],
              "Goldman Sachs Exchanges (현지 12월 4일 공개, 11월 24일 녹화) · 7분 31초", dim=0.55,
              note="맞은편 판단을 같은 무게로, 같은 원본 형식으로 바로 이어 붙임"))
S.append({"type": "motionboard", "insight": True, "label": f"{OP} · 셈발레스트(DOAC 4:31) · 모사바-라마니(골드만 Exchanges 7:31) · 영상 제목 'Prepare For The Great AI Reckoning!'은 DOAC 채널이 붙인 것",
          "title": "같은 시장, 두 개의 답",
          "els": {"fcf": {"kind": "card", "x": 960, "y": 300, "icon": "banknote", "label": "잉여현금흐름 = 번 돈 − 투자에 쓴 돈", "value": "마이너스면 → 빌린다", "w": 900},
                  "p1": {"kind": "person", "x": 330, "y": 560, "w": 190, "name": "셈발레스트", "tone": "navy"},
                  "l": {"kind": "text", "x": 330, "y": 770, "text": "38년 동안 처음 본다", "size": 40},
                  "vs": {"kind": "text", "x": 960, "y": 580, "text": "vs", "size": 64},
                  "p2": {"kind": "person", "x": 1590, "y": 560, "w": 190, "name": "모사바-라마니", "tone": "red"},
                  "r": {"kind": "text", "x": 1590, "y": 770, "text": "확신 없으면 손대지 마라", "size": 40},
                  "q": {"kind": "text", "x": 960, "y": 870, "text": "'대정산'은 무엇을 정산하나?", "size": 52, "color": "red"}},
          "beats": [{"say": "첫 말에 나온 잉여현금흐름은, 번 돈에서 투자에 쓴 돈을 빼고 남는 현금입니다. 이게 마이너스면 모자란 만큼 빌려야 합니다.",
                     "do": ["fcf"], "at": {"fcf": "잉여현금흐름은"}},
                    {"say": "한 사람은 38년 동안 처음 보는 일이라고 하고, 한 사람은 시장이 모르는 걸 안다는 확신이 없으면 손대지 말라고 합니다.",
                     "do": [{"dim": "fcf"}, "p1", "l", "vs", "p2", "r"], "at": {"fcf": "한 사람은", "p1": "한 사람은", "l": "38년", "vs": "보는", "p2": "시장이", "r": "손대지"}},
                    {"say": "셈발레스트의 인터뷰에는 'AI 대정산에 대비하라'는 제목이 붙었습니다. 그가 정산된다고 본 것은 정확히 무엇일까요? 그의 말을 순서대로 따라가 보겠습니다.",
                     "do": [{"hi": "l"}, "q"], "at": {"l": "제목이", "q": "정확히"}}],
          "decide": dec("compare", "motionboard",
                        [("versus", "칩 편 형식(2026-12-08 사용자) — 열기의 맞대기는 설명 무대에서 용어 풀이 → 두 사람 → 질문 순서로 그려 감"),
                         ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                        "두 사람의 판단을 한 무대에 좌우로 놓고 이 영상의 질문을 던진다",
                        "시청자가 따라갈 질문(대정산은 무엇인가, 이번엔 다른가)을 안다")})

# ================================================================ 쌓기 1 — 크기
S.append({"type": "chapter", "num": "1", "title": "얼마나 큰가 — 그리고 누가 벌고 있나", "icon": "train-front", "look": "photo", "bg": "photo", "bg_src": "c_rail",
          "beats": [{"say": "먼저 그가 왜 이렇게 걱정하는지, 크기부터 보겠습니다."}]})
S.append(bite("c_rail", [{"say": "그는 지금의 AI 투자를 백몇십 년 전의 한 장면에 견줍니다. 말 속의 하이퍼스케일러는 초대형 데이터센터를 굴리는 빅테크를 말합니다."}],
              "The Diary Of A CEO 인터뷰 (현지 12월 3일 공개) · 2분 55초",
              note="크기에 대한 그의 판단(철도 이후 처음)과 그 결과(돈 경쟁)를 한 번에 — 숫자는 바로 뒤 원문 그래프로"))
S.append({"type": "bars", "unit": "",
          "label": "JP모건 AI Tracker (2026.12) 4쪽 표 'US capital spending booms' — Brookings, Van Nieuwerburgh (2026.9.25) · 기간 평균, GDP 대비 해마다 쓴 설비투자 · AI 는 2025~2032 전망 포함 · 배수는 직접 계산",
          "title": "경제 규모 대비 해마다 쓴 돈 — 미국 설비투자 붐", "emph": 5,
          "items": [{"label": "운하 1836~1841", "value": 0.66, "text": "0.66%", "t": "운하"},
                    {"label": "철도 1870~1890", "value": 2.24, "text": "2.24%", "t": "철도를"},
                    {"label": "전기화 1905~1925", "value": 0.5, "text": "0.5%", "t": "전기"},
                    {"label": "고속도로 1956~1973", "value": 1.13, "text": "1.13%", "t": "고속도로"},
                    {"label": "통신·광섬유 1996~2003", "value": 1.1, "text": "1.1%", "t": "광섬유는"},
                    {"label": "AI 구축 2025~2032", "value": 3.63, "text": "3.63%", "t": "구축은"}],
          "beats": [{"say": "근거는 그의 JP모건 보고서 'AI 트래커'에 있는 표입니다. 미국의 큰 설비투자 붐을 GDP 대비로 놓았습니다. 운하는 0.66%, 1870년부터 1890년까지 철도를 깔 때는 해마다 GDP의 2.24%를 썼습니다."},
                    {"say": "전기는 0.5%, 고속도로는 1.13%, 닷컴 시절 광섬유는 1.1%. 지금의 AI 구축은 3.63%로 가장 깁니다."},
                    {"say": "철도의 1.6배, 닷컴 광섬유의 3.3배입니다. 그가 '철도 이후 처음'이라고 한 게 이 크기입니다.",
                     "motion": [{"t": "1.6배", "do": "stat", "id": "m_x", "value": "철도의 약 1.6배 · 광섬유의 약 3.3배", "label": "직접 계산 (3.63 ÷ 2.24, 3.63 ÷ 1.10)", "x": 620, "y": 330, "fs": 42, "static": True}]},
                    {"say": "다만 하나는 짚어야 합니다. AI 막대에는 2032년까지 앞으로 쓸 계획이 들어 있습니다. 이미 쓴 돈만 잰 다른 막대들과는 성격이 조금 다릅니다.",
                     "motion": [{"t": "짚어야", "do": "stat", "id": "m_fut", "value": "AI 막대 = 2025~2032 전망 포함", "label": "원문 표의 기간", "x": 1000, "y": 430, "fs": 36, "static": True}]}],
          "decide": dec("compare", "bars",
                        [("bignum", "3.63% 하나로는 '얼마나 큰가'의 잣대가 안 보임 — 역사의 붐 다섯과 같은 눈금에"),
                         ("share", "전체 중 몫이 아니라 같은 단위(GDP 대비 %)의 길이 비교")],
                        "직접 계산 — 그가 든 크기를 역사의 다른 붐과 같은 눈금으로 (README v189: 숫자는 그래픽으로 크기 먼저)",
                        "AI 투자가 철도보다도 크다는 것을 눈으로 재고, 미래분이 섞였다는 단서도 안다",
                        differs="열기의 무대는 두 사람의 판단, 여기는 같은 단위의 숫자 여섯 — 길이로 재야 함")})
S.append({"type": "motionboard",
          "label": "JP모건 AI Tracker (2026.12) 4쪽 그래프 — Bridgewater BDO (2026.9.29), 중국 제외 세계, 해마다 추론 매출 · 그래프에서 읽은 값(약) · 배수는 직접 계산",
          "title": "AI가 벌어야 할 돈 vs 버는 돈 (해마다)",
          "els": {"q": {"kind": "text", "x": 960, "y": 250, "text": "이만큼 쓰면, 그만큼 벌고 있나?", "size": 50},
                  "l1": {"kind": "text", "x": 300, "y": 450, "text": "지금 (2026년 가을)", "size": 36},
                  "b1": {"kind": "brush", "pts": [[560, 450], [822, 450]], "width": 30},
                  "t1": {"kind": "text", "x": 1080, "y": 450, "text": "약 4,200억 달러", "size": 36},
                  "l2": {"kind": "text", "x": 300, "y": 620, "text": "필요 (2028년 말)", "size": 36},
                  "b2": {"kind": "brush", "pts": [[560, 620], [1660, 620]], "width": 30},
                  "t2": {"kind": "text", "x": 1110, "y": 545, "text": "약 1조 8천억 달러", "size": 36},
                  "m4": {"kind": "text", "x": 960, "y": 790, "text": "2년 남짓에 약 4.3배 (직접 계산)", "size": 46, "color": "red"}},
          "beats": [{"say": "이만큼 쓰면 그만큼 벌어야 합니다. 같은 쪽의 그래프는 AI를 실제로 돌려 받는 매출, 그러니까 추론 매출을 봅니다. 2026년 가을 기준 한 해 약 4,200억 달러입니다.",
                     "do": ["q", "l1", "b1", "t1"], "at": {"q": "이만큼", "l1": "2026년", "b1": "한 해", "t1": "4,200억"}},
                    {"say": "이 투자를 받치려면 2028년 말에는 한 해 1조 8천억 달러쯤이 필요하다는 추정입니다.",
                     "do": ["l2", "b2", "t2"], "at": {"l2": "2028년", "b2": "1조", "t2": "필요하다는"}},
                    {"say": "2년 남짓 만에 지금의 4배 넘게 벌어야 한다는 뜻입니다. 그럼 지금 AI로 버는 건 누구일까요?",
                     "do": [{"dim": "q"}, "m4"], "at": {"q": "2년", "m4": "4배"}}],
          "decide": dec("compare", "motionboard",
                        [("bars", "칩 편 형식(2026-12-08 사용자) — 질문 → 붓 선 길이로 두 값의 거리, 바로 앞 막대와 같은 틀이 이어지지 않게"),
                         ("bignum", "숫자 하나로는 '벌어야 할 돈과의 거리'가 안 보임")],
                        "쓰는 돈의 크기를 '벌어야 할 돈'으로 바꿔 두 선의 거리로",
                        "투자를 받치려면 매출이 얼마나 더 커져야 하는지 크기로 안다",
                        differs="앞 막대는 역사의 붐 여섯을 같은 눈금에, 여기는 같은 매출의 지금과 필요를 맞대 거리 하나를 보임")})

S.append({"type": "motionboard",
          "label": "JP모건 AI Tracker (2026.12) 51쪽 — Bloomberg, MIT FutureTech, JPMAM (2026년 2분기) · S&P 500, 12개월 이익 지수 2023.3=100 · 그래프에서 읽은 값(약) · 제목 '…although signs of adopter benefits are emerging'",
          "title": "AI로 버는 쪽 — 만드는 회사 vs 쓰는 회사",
          "els": {"q": {"kind": "text", "x": 960, "y": 240, "text": "지금 AI로 버는 건 누구?", "size": 50},
                  "base": {"kind": "text", "x": 960, "y": 320, "text": "S&P 500 이익 지수 (2023년 3월 = 100)", "size": 30},
                  "l1": {"kind": "text", "x": 330, "y": 430, "text": "만드는 쪽 55곳", "size": 36},
                  "b1": {"kind": "brush", "pts": [[640, 430], [1640, 430]], "width": 30},
                  "t1": {"kind": "text", "x": 1760, "y": 430, "text": "약 425", "size": 36},
                  "l2": {"kind": "text", "x": 330, "y": 570, "text": "많이·중간 쓰는 354곳", "size": 36},
                  "b2": {"kind": "brush", "pts": [[640, 570], [946, 570]], "width": 30},
                  "t2": {"kind": "text", "x": 1070, "y": 570, "text": "약 130", "size": 36},
                  "l3": {"kind": "text", "x": 330, "y": 710, "text": "적게 쓰는 87곳", "size": 36},
                  "b3": {"kind": "brush", "pts": [[640, 710], [864, 710]], "width": 30},
                  "t3": {"kind": "text", "x": 980, "y": 710, "text": "약 95", "size": 36},
                  "sig": {"kind": "text", "x": 960, "y": 850, "text": "51쪽 제목: '쓰는 쪽 이익 신호도 나타나기 시작'", "size": 38, "color": "red"}},
          "beats": [{"say": "그의 보고서는 S&P 500 기업을 AI를 만드는 쪽과 쓰는 쪽으로 나눠 이익을 비교했습니다. 2023년 3월을 100으로 놓으면, 칩과 장비, 전력처럼 AI를 만드는 쪽은 약 425입니다.",
                     "do": ["q", "base", "l1", "b1", "t1"], "at": {"q": "그의", "base": "2023년", "l1": "칩과", "b1": "만드는 쪽은", "t1": "425"}},
                    {"say": "AI를 많이, 또 중간쯤 쓰는 기업은 모두 약 130, 적게 쓰는 기업은 약 95입니다. 그는 인터뷰에서 쓰는 쪽 이익엔 아직 차이가 없다고 말합니다.",
                     "do": ["l2", "b2", "t2", "l3", "b3", "t3", {"hi": "b2"}], "at": {"l2": "많이", "b2": "중간쯤", "t2": "130", "l3": "적게", "b3": "적게", "t3": "95"}},
                    {"say": "공정하게 덧붙이면, 이 쪽의 제목은 쓰는 쪽의 이익 신호도 나타나기 시작했다고 적었습니다. 그 스스로도 '아직 이르다'는 단서를 답니다.",
                     "do": [{"dim": "q"}, "sig"], "at": {"q": "공정하게", "sig": "제목은"}}],
          "decide": dec("rank", "motionboard",
                        [("bars", "칩 편 형식(2026-12-08 사용자) — 질문 → 붓 선 셋의 길이, 문서 제목의 단서까지 한 무대에"),
                         ("chart", "원문은 선 그래프 — 지금의 높이 셋만 크게 놓아야 차이가 한눈에")],
                        "그의 의문(쓰는 쪽 이익이 안 보인다)을 이익 지수 셋의 길이로 — 문서 스스로 붙인 단서까지",
                        "AI로 지금 버는 쪽은 만드는 쪽이고, 쓰는 쪽은 이제 막 신호가 나온다는 것을 안다",
                        differs="앞 무대는 매출의 지금과 필요, 여기는 이익을 만드는 쪽과 쓰는 쪽으로 나눔")})
S.append({"type": "motionboard",
          "label": "JP모건 AI Tracker (2026.12) 50쪽 'How durable is token spending?' — 출처 Ramp (2026.10) · 기업 수 기준 · 그래프에서 읽은 값(약 80%·약 13%) · '투자받은 돈이 받치는 수요'는 그의 해석",
          "title": "AI 사용료는 누가 내나",
          "els": {"q0": {"kind": "text", "x": 960, "y": 250, "text": "지금 AI에 돈을 내는 쪽은 누구?", "size": 50},
                  "q": {"kind": "text", "x": 960, "y": 250, "text": "보고서의 질문: AI 사용료는 오래갈까?", "size": 50},
                  "c1": {"kind": "card", "x": 560, "y": 470, "icon": "zap", "label": "AI 가장 많이 쓰는 1%", "value": "약 80% 벤처 투자 받은 곳", "w": 640},
                  "u1": {"kind": "brush", "pts": [[300, 640], [820, 640]], "width": 14},
                  "c2": {"kind": "card", "x": 1380, "y": 470, "icon": "building-2", "label": "보통 기업", "value": "약 13%", "w": 480},
                  "p": {"kind": "text", "x": 960, "y": 790, "text": "투자받은 돈이 받치는 수요? — 그의 의문", "size": 44, "color": "red"}},
          "beats": [{"say": "그가 하나 더 묻는 건, 지금 AI에 돈을 내는 쪽이 누구냐입니다.", "do": ["q0"], "at": {"q0": "묻는"}},
                    {"say": "보고서는 이렇게 묻습니다. AI 사용료는 오래갈까?", "do": [{"hide": "q0"}, "q"], "at": {"q0": "보고서는", "q": "오래갈까"}},
                    {"say": "AI에 가장 많이 쓰는 상위 1% 기업 가운데 약 80%는 벤처 투자를 받은 스타트업입니다.", "do": ["c1", "u1"], "at": {"c1": "상위", "u1": "80%는"}},
                    {"say": "보통 기업에서는 그 몫이 약 13%입니다. 그는 지금의 AI 사용량이 일반 기업의 자연스러운 수요라기보다, 투자받은 돈이 받치는 수요라고 봅니다. 투자가 마르면 같이 줄 수 있다는 의문입니다. 크기와 버는 쪽의 이야기는 여기까지입니다.",
                     "do": ["c2", "p", {"dim": "q"}], "at": {"c2": "보통", "p": "투자받은", "q": "마르면"}}],
          "decide": dec("point", "motionboard",
                        [("zoomshot", "칩 편 형식(2026-12-08 사용자) — 원문 확대는 반전 근거에만, 의문 하나는 질문 → 두 카드 → 해석의 무대로"),
                         ("share", "몫 두 개보다 '누가 돈을 내나'의 대비가 핵심")],
                        "그의 의문(수요가 벤처 돈)을 보고서 숫자 둘의 대비로",
                        "AI 매출의 일부가 투자받은 돈에 기대고 있다는 의문을 숫자로 안다",
                        differs="앞 무대는 이익 지수, 여기는 돈을 내는 쪽의 몫")})

# ================================================================ 쌓기 2 — 돈의 출처
S.append({"type": "chapter", "num": "2", "title": "자기 돈에서 남의 돈으로", "icon": "landmark", "look": "photo", "bg": "photo", "bg_src": "c_opm",
          "beats": [{"say": "그런데 그가 38년 만에 처음 봤다는 건 크기가 아니었습니다. 돈이 어디서 오느냐였습니다."}]})
S.append(bite("c_opm", [{"say": "남의 돈을 쓰는 게 왜 문제인지, 그의 설명입니다."}],
              "The Diary Of A CEO 인터뷰 (현지 12월 3일 공개) · 5분 41초 · 7분 6초",
              note="그의 AI 경고의 핵심(남의 돈)과 그 스스로 인정한 차이(돈 잘 버는 회사)를 한 원본에서 — 한쪽만 자르지 않음"))
S.append({"type": "zoomshot", "insight": False, "clip": {"src": "doc_p25", "start": 0},
          "label": "원문: JP모건 AI Tracker (2026.12) 25쪽 — 출처 Bloomberg, JPMAM (2026.11.20) · 투자등급 회사채 + SPV, 모든 통화",
          "focus": [zf(0, ["but in 2025, hyperscaler AI debt financing began to rise sharply"], "2025년부터 AI 빚이 가파르게", doc="doc_p25"),
                    zf(1, ["AI buildout: new investment grade debt + SPVs"], "새로 낸 회사채 + 특수목적회사(SPV)", doc="doc_p25")],
          "beats": [{"say": "그 남의 돈이 얼마인지, 보고서의 다른 쪽입니다. 제목이 이렇습니다. 2025년, 하이퍼스케일러의 AI 빚이 가파르게 늘기 시작했다."},
                    {"say": "새로 낸 회사채, 그리고 그가 말한 장부 밖 구조화 금융의 한 방식인 특수목적회사, SPV로 끌어온 돈을 해마다 더한 그래프입니다. SPV는 빚을 본사 장부에서 떼어 두려고 따로 세운 회사입니다."}],
          "decide": dec("conclusion", "zoomshot",
                        [("bars", "크기는 바로 뒤 막대로 — 먼저 원문 제목"),
                         ("quote", "보고서 스스로 쓴 제목이 증거")],
                        "'남의 돈'이 그의 인상이 아니라 그가 낸 보고서의 그래프라는 것을 원문으로",
                        "빚이 2025년부터 늘었다는 것을 보고서 제목으로 본다")})
S.append({"type": "motionboard",
          "label": "JP모건 AI Tracker (2026.12) 25쪽 — Bloomberg, JPMAM (2026.11.20) · AI 구축용 새 투자등급 회사채 + SPV · 그래프에서 읽은 값(약) · 배수는 직접 계산",
          "title": "AI 짓느라 새로 끌어온 빚 (해마다)",
          "els": {"q": {"kind": "text", "x": 960, "y": 250, "text": "남의 돈, 얼마나 늘었나?", "size": 50},
                  "l1": {"kind": "text", "x": 330, "y": 420, "text": "2015~2024년 (해마다)", "size": 36},
                  "b1": {"kind": "brush", "pts": [[640, 420], [770, 420]], "width": 30},
                  "t1": {"kind": "text", "x": 1000, "y": 420, "text": "600억 달러 아래", "size": 36},
                  "l2": {"kind": "text", "x": 330, "y": 560, "text": "2025년", "size": 36},
                  "b2": {"kind": "brush", "pts": [[640, 560], [1111, 560]], "width": 30},
                  "t2": {"kind": "text", "x": 1340, "y": 560, "text": "약 2,180억 달러", "size": 36},
                  "l3": {"kind": "text", "x": 330, "y": 700, "text": "2026년 (11월 20일까지)", "size": 36},
                  "b3": {"kind": "brush", "pts": [[640, 700], [1640, 700]], "width": 30},
                  "t3": {"kind": "text", "x": 1400, "y": 635, "text": "약 4,630억 달러", "size": 36},
                  "m2": {"kind": "text", "x": 960, "y": 845, "text": "한 해 만에 약 2.1배 (직접 계산)", "size": 46, "color": "red"}},
          "beats": [{"say": "길이로 보면 이렇습니다. 그 전 10년은 해마다 600억 달러가 안 됐습니다.",
                     "do": ["q", "l1", "b1", "t1"], "at": {"q": "길이로", "l1": "그 전", "b1": "해마다", "t1": "600억"}},
                    {"say": "2025년에 약 2,180억 달러로 뛰었고, 2026년에는 11월 20일까지만 약 4,630억 달러입니다. 한 해 만에 두 배가 넘었습니다.",
                     "do": ["l2", "b2", "t2", "l3", "b3", "t3", {"dim": "q"}, "m2"], "at": {"l2": "2025년에", "b2": "2,180억", "t2": "뛰었고", "l3": "2026년에는", "b3": "11월", "t3": "4,630억", "q": "한 해", "m2": "두 배"}}],
          "decide": dec("change", "motionboard",
                        [("bars", "칩 편 형식(2026-12-08 사용자) — 원문 제목 바로 뒤 붓 선 셋의 길이로 '갑자기'를 그려 감"),
                         ("bignum", "4,630억 하나로는 '그 전과의 차이'가 안 보임")],
                        "빚의 크기를 그 전 10년과 같은 길이 눈금에 — 말보다 선이 먼저",
                        "남의 돈이 얼마나 갑자기 커졌는지 크기로 안다")})
S.append({"type": "motionboard",
          "label": "JP모건 AI Tracker (2026.12) 28쪽 'Off balance sheet obligations' — 출처 Bloomberg, 회사 공시, JPMAM (2026.11) · 마이크로소프트·구글·메타·아마존·오라클·엔비디아·앤트로픽 · 배수는 직접 계산",
          "title": "보이는 빚 vs 안 보이는 약속",
          "els": {"q": {"kind": "text", "x": 960, "y": 250, "text": "왜 '장부 밖'을 걱정하나?", "size": 50},
                  "l1": {"kind": "text", "x": 330, "y": 450, "text": "장부 안 (빚)", "size": 38},
                  "b1": {"kind": "brush", "pts": [[640, 450], [807, 450]], "width": 30},
                  "t1": {"kind": "text", "x": 1000, "y": 450, "text": "0.8조 달러", "size": 38},
                  "l2": {"kind": "text", "x": 330, "y": 600, "text": "장부 밖 (약속)", "size": 38},
                  "b2": {"kind": "brush", "pts": [[640, 600], [1640, 600]], "width": 30},
                  "t2": {"kind": "text", "x": 1140, "y": 535, "text": "4.8조 달러", "size": 38},
                  "e": {"kind": "text", "x": 960, "y": 710, "text": "임대료·장비·공사·보증 — 앞으로 쓰면서 낼 돈", "size": 34},
                  "m6": {"kind": "text", "x": 960, "y": 830, "text": "장부 안의 6배 (직접 계산)", "size": 46, "color": "red"}},
          "beats": [{"say": "그가 '장부 밖'을 걱정한 이유도 숫자로 있습니다. AI 큰손 일곱 곳이 진 약속 가운데, 장부 안의 빚은 0.8조 달러.",
                     "do": ["q", "l1", "b1", "t1"], "at": {"q": "걱정한", "l1": "장부 안의", "b1": "0.8조", "t1": "0.8조"}},
                    {"say": "장부 밖에 있는 약속, 그러니까 앞으로 낼 임대료, 사기로 한 장비와 공사, 보증과 그 밖의 투자 약속이 4.8조 달러입니다. 빚과 달리 앞으로 쓰면서 낼 돈이지만, 크기는 장부 안의 6배입니다.",
                     "do": ["l2", "e", "b2", "t2", {"dim": "q"}, "m6"], "at": {"l2": "장부 밖에", "e": "임대료", "b2": "4.8조", "t2": "4.8조", "q": "빚과", "m6": "6배"}}],
          "decide": dec("ratio", "motionboard",
                        [("zoomshot", "칩 편 형식(2026-12-08 사용자) — 원문 확대는 반전 근거(25·24쪽)에만, 여기는 두 값의 크기 차이를 선 길이로"),
                         ("share", "몫보다 '6배'라는 크기 차이가 핵심")],
                        "그의 말 '장부 밖에 두려 한다'를 보고서의 두 숫자로 맞댄다",
                        "보이는 빚보다 안 보이는 약속이 훨씬 크다는 것을 안다",
                        differs="앞 무대는 해마다 새 빚, 여기는 빚과 약속의 크기 비교")})
S.append({"type": "motionboard", "label": "해석 · 셈발레스트의 설명(DOAC 5:41~7:24)을 그림으로 옮김 · 가계 비유는 이 채널의 해석",
          "title": "왜 '남의 돈'이 다른가",
          "els": {"p1": {"kind": "person", "x": 170, "y": 330, "w": 210, "name": "월급으로", "tone": "navy"},
                  "p2": {"kind": "person", "x": 1750, "y": 330, "w": 210, "name": "대출로", "tone": "red"},
                  "a": {"kind": "card", "x": 520, "y": 330, "icon": "wallet", "label": "번 돈으로 짓기", "w": 380},
                  "b": {"kind": "card", "x": 1400, "y": 330, "icon": "landmark", "label": "빌린 돈으로 짓기", "w": 380},
                  "flow": {"kind": "brush", "pts": [[1400, 640], [1250, 700], [1050, 740]], "width": 14},
                  "ar": {"kind": "arrow", "from": "a", "to": "b"},
                  "e1": {"kind": "text", "x": 520, "y": 560, "text": "멈추면 그만", "size": 40},
                  "e2": {"kind": "text", "x": 1400, "y": 560, "text": "멈춰도 이자는 낸다", "size": 40, "color": "red"},
                  "e3": {"kind": "text", "x": 860, "y": 800, "text": "빌려준 쪽 = 연금·보험 (그의 말)", "size": 36},
                  "e4": {"kind": "text", "x": 860, "y": 880, "text": "문제가 회사 밖으로? — 이 채널의 해석", "size": 32, "color": "red"}},
          "beats": [{"say": "쉽게 말하면 이렇습니다. 월급으로 집을 고치던 사람은 형편이 나빠지면 공사를 멈추고 덜 쓰면 됩니다.", "do": ["p1", "a", "e1"], "at": {"p1": "월급으로", "a": "집을", "e1": "멈추고"}},
                    {"say": "대출로 고치기 시작하면, 공사를 멈춰도 이자는 계속 나갑니다.", "do": ["p2", "ar", "b", "e2"], "at": {"p2": "대출로", "b": "고치기", "e2": "이자는"}},
                    {"say": "그의 말로는, 빌려준 쪽은 연금과 보험사입니다. 그는 빚 시장이 뭔가를 숨기고 장부 밖에 두게 만든다고 봅니다. 그래서 문제가 생기면 회사 안에서 끝나지 않을 수 있다는 건, 이 채널의 해석입니다.", "do": ["flow", "e3", "e4"], "at": {"flow": "빌려준", "e3": "연금과", "e4": "그래서"}}],
          "decide": dec("explain", "motionboard",
                        [("checklist", "원리 설명이라 목록보다 두 경우의 맞대기와 흐름이 맞음"),
                         ("versus", "판단 맞대기가 아니라 구조 설명")],
                        "빚이 왜 다른지 원리를 숫자 없이 그림으로 (README v189: 카드는 설명이 아님 — 설명은 그림으로)",
                        "자기 돈과 남의 돈의 차이를 직관으로 안다")})

# ================================================================ 쌓기 3 — 닷컴과 같은가 (그가 든 반론)
S.append({"type": "chapter", "num": "3", "title": "그럼 닷컴 거품과 같은가", "icon": "scale", "look": "photo", "bg": "photo", "bg_src": "c_dotcom",
          "beats": [{"say": "여기까지 들으면 2000년 닷컴 거품이 떠오릅니다. 그런데 그는 스스로 그 비교에 선을 긋습니다."}]})
S.append(bite("c_dotcom", [{"say": "인터뷰가 한 시간쯤 지난 대목입니다. 그가 꼽는 비교 대상은 닷컴이 아니라 철도입니다."}],
              "The Diary Of A CEO 인터뷰 (현지 12월 3일 공개) · 1시간 3분 50초 · 공실률 1%는 그의 말 — 트래커 54쪽(JLL·datacenterHawk, 2026년 3분기)도 북미 공실률 낮음 · 광섬유 95%는 그의 말",
              note="그가 스스로 든 반론(닷컴과 다르다)과 진짜 걱정(속도·빚)을 한 원본으로 — 균형"))
S.append({"type": "zoomshot", "insight": False, "clip": {"src": "doc_p24", "start": 0},
          "label": "원문: JP모건 AI Tracker (2026.12) 24쪽 — 출처 FactSet, JPMAM (2026년 3분기) · 러셀 3000 미국 기술·통신 기업",
          "focus": [zf(0, ["Tech debt financing of capex still low vs dot com era"], "빚으로 짓는 몫은 아직 닷컴 때보다 낮다", doc="doc_p24"),
                    zf(1, ["Share of capex + dividends that are", "financed with debt rather than by"], "설비투자+배당 중 빚으로 댄 몫", doc="doc_p24")],
          "beats": [{"say": "그리고 그가 낸 보고서에도 그 균형이 있습니다. 이 쪽의 제목은, 기술 기업이 빚으로 짓는 몫은 아직 닷컴 때보다 낮다."},
                    {"say": "설비투자와 배당에 쓴 돈 가운데 번 돈이 아니라 빚으로 댄 몫을 그린 선입니다."}],
          "decide": dec("conclusion", "zoomshot",
                        [("quote", "반대 근거도 같은 보고서의 원문 제목이 가장 강한 증거"),
                         ("bars", "크기는 바로 뒤 막대로")],
                        "경고의 근거와 같은 보고서에서 나온 반대 근거를 원문으로 — 같은 무게",
                        "그의 보고서 스스로 '아직 닷컴보다 낮다'고 적었음을 본다",
                        differs="앞 원문 확대는 경고의 근거, 여기는 같은 보고서 안의 반대 근거")})
S.append({"type": "motionboard",
          "label": "JP모건 AI Tracker (2026.12) 24쪽 — FactSet, JPMAM (2026년 3분기) · 미국 기술·통신 기업 · 그래프에서 읽은 값(약) · 매출 대비 설비투자도 그래프 읽은 값",
          "title": "번 돈 대신 빚으로 댄 몫 — 닷컴 때 vs 지금",
          "els": {"l1": {"kind": "text", "x": 330, "y": 430, "text": "2001년 닷컴 정점", "size": 38},
                  "b1": {"kind": "brush", "pts": [[640, 430], [1640, 430]], "width": 30},
                  "t1": {"kind": "text", "x": 1140, "y": 365, "text": "약 52%", "size": 40},
                  "l2": {"kind": "text", "x": 330, "y": 580, "text": "지금 (2026년 3분기)", "size": 38},
                  "b2": {"kind": "brush", "pts": [[640, 580], [890, 580]], "width": 30},
                  "t2": {"kind": "text", "x": 1010, "y": 580, "text": "약 13%", "size": 40},
                  "e": {"kind": "text", "x": 960, "y": 720, "text": "아직은 대부분 번 돈으로 짓는다", "size": 42},
                  "cs": {"kind": "text", "x": 960, "y": 840, "text": "다만 매출 대비 설비투자는 닷컴 때보다 높다", "size": 40, "color": "red"}},
          "beats": [{"say": "2001년 닷컴 정점에는 그 몫이 절반이 넘는 약 52%였습니다. 지금은 약 13%입니다. 빚이 빠르게 늘고 있지만, 아직은 대부분 번 돈으로 짓고 있다는 뜻입니다.",
                     "do": ["l1", "b1", "t1", "l2", "b2", "t2", "e"], "at": {"l1": "2001년", "b1": "절반이", "t1": "52%", "l2": "지금은", "b2": "13%", "t2": "13%", "e": "대부분"}},
                    {"say": "다만 같은 그래프의 다른 선, 매출에 견준 설비투자는 이미 닷컴 때보다 높습니다. 버는 것에 비해 쓰는 건 그때보다 큽니다.",
                     "do": [{"dim": "e"}, "cs", {"hi": "b1"}], "at": {"e": "다만", "cs": "다른 선", "b1": "그때보다"}}],
          "decide": dec("compare", "motionboard",
                        [("bars", "칩 편 형식(2026-12-08 사용자) — 원문 제목 바로 뒤 두 시점을 붓 선 길이로, 같은 그래프의 다른 선(단서)까지 한 무대에"),
                         ("bignum", "13% 하나로는 '닷컴보다 낮다'의 잣대가 안 보임")],
                        "그의 경고에 대한 반대 근거를 같은 길이 눈금으로 — 지금은 닷컴의 4분의 1 수준",
                        "빚이 늘었지만 수준은 아직 닷컴보다 낮다는 균형을 크기로 안다",
                        differs="앞 빚 무대는 해마다 금액, 여기는 같은 지표의 두 시점(몫)")})
# ================================================================ 쌓기 4 — 반대편
S.append({"type": "chapter", "num": "4", "title": "다른 틀 — 골드만 '미국 주식에 머물러라'", "icon": "shield", "look": "photo", "bg": "photo", "bg_src": "g_themes2",
          "beats": [{"say": "이제 다른 쪽입니다. 모사바-라마니는 이 대담에서 AI를 따로 짚어 말하지 않았습니다. 대신 시장을 보는 틀을 말합니다."}]})
S.append(bite("g_themes2", [{"say": "골드만삭스의 고객 자산 전략은 두 가지 주제로 요약된다고 합니다."}],
              "Goldman Sachs Exchanges (현지 12월 4일 공개, 11월 24일 녹화) · 6분 12초~7분 30초 · 시가총액은 그녀의 말", dim=0.55,
              note="반대편의 판단(미국에 머물러라)과 그 근거의 틀(시장은 극단으로 간다)을 본인 목소리로, 첫 쪽과 같은 형식"))
S.append({"type": "motionboard", "insight": True,
          "label": f"{OP} · 모사바-라마니의 말 (골드만 Exchanges 6:46~7:16) — S&P 500 시가총액 · 차이는 직접 계산",
          "title": "그녀가 말한 '큰 움직임' — S&P 500 시가총액",
          "els": {"who": {"kind": "text", "x": 960, "y": 250, "text": "미국 500대 기업 몸값 합계 — 그녀의 말", "size": 44},
                  "l1": {"kind": "text", "x": 330, "y": 450, "text": "10월 정점", "size": 38},
                  "b1": {"kind": "brush", "pts": [[640, 450], [1640, 450]], "width": 30},
                  "t1": {"kind": "text", "x": 1140, "y": 385, "text": "약 67조 달러", "size": 38},
                  "l2": {"kind": "text", "x": 330, "y": 600, "text": "저점", "size": 38},
                  "b2": {"kind": "brush", "pts": [[640, 600], [1528, 600]], "width": 30},
                  "t2": {"kind": "text", "x": 1084, "y": 665, "text": "60조 달러 조금 아래", "size": 38},
                  "m": {"kind": "text", "x": 960, "y": 775, "text": "약 −7조 달러 · 약 −10% (직접 계산)", "size": 46, "color": "red"},
                  "e": {"kind": "text", "x": 960, "y": 865, "text": "공포·탐욕이 시장을 극단으로 — 이익 전망은 탄탄", "size": 36}},
          "beats": [{"say": "그녀가 말한 움직임의 크기입니다. 미국 500대 기업의 몸값 합계가 10월 정점에 약 67조 달러, 저점에서 60조 달러 조금 아래.",
                     "do": ["who", "l1", "b1", "t1", "l2", "b2", "t2"], "at": {"who": "미국", "l1": "10월", "b1": "정점에", "t1": "67조", "l2": "저점에서", "b2": "60조", "t2": "60조"}},
                    {"say": "10월 정점에서 저점까지 7조 달러 넘게, 10% 남짓이 빠진 움직임입니다. 그녀는 이 움직임을 공포와 탐욕이 시장을 극단으로 미는 예로 듭니다. 이익 전망은 탄탄한데 가격이 이만큼 흔들린다는 겁니다.",
                     "do": ["m", {"dim": "who"}, "e"], "at": {"m": "7조", "who": "그녀는", "e": "공포와"}}],
          "decide": dec("change", "motionboard",
                        [("bars", "칩 편 형식(2026-12-08 사용자) — 원본 발언 뒤 그녀의 두 숫자를 붓 선 길이로, 그녀의 해석까지 한 무대에"),
                         ("chart", "그녀가 준 건 두 점뿐 — 선을 그리면 없는 자료를 만든 셈")],
                        "그녀가 말한 '큰 움직임'의 크기를 그녀의 두 숫자로 — 설명 전에 크기 먼저",
                        "시장이 이익과 상관없이 얼마나 크게 흔들리는지 크기로 안다",
                        differs="앞 무대들은 보고서 숫자, 여기는 반대편 사람의 말에 나온 숫자")})
S.append({"type": "motionboard", "insight": True,
          "label": f"{OP} · 모사바-라마니 (골드만 Exchanges, 현지 12.4 공개) 6:12~8:13 · 14:07 그녀의 말 · 골드만 ISG 이익 전망 원문은 이번에 대조 못 함 · 마지막 줄은 이 채널의 해석",
          "title": "그녀의 논리 — 이익이 받치면 흔들림은 기회",
          "els": {"c1": {"kind": "card", "x": 260, "y": 400, "icon": "trending-up", "label": "이익이 받친다", "value": "2026 놀라움 · 2027 탄탄", "w": 380},
                  "c2": {"kind": "card", "x": 720, "y": 400, "icon": "trending-down", "label": "공포·탐욕", "value": "시장은 극단으로", "w": 380},
                  "c3": {"kind": "card", "x": 1180, "y": 400, "icon": "shield", "label": "확신 없으면", "value": "손대지 않기", "w": 380},
                  "c4": {"kind": "card", "x": 1640, "y": 400, "icon": "globe", "label": "미국 주식만", "value": "신흥국은 아주 조금", "w": 380},
                  "a1": {"kind": "arrow", "from": "c1", "to": "c2"}, "a2": {"kind": "arrow", "from": "c2", "to": "c3"}, "a3": {"kind": "arrow", "from": "c3", "to": "c4"},
                  "u": {"kind": "brush", "pts": [[1010, 570], [1350, 570]], "width": 12},
                  "q": {"kind": "text", "x": 960, "y": 720, "text": "'AI가 거품이냐'가 아니라 '지금 바꿀 만큼 확신이 있느냐'", "size": 40},
                  "tag": {"kind": "text", "x": 960, "y": 810, "text": "이 채널의 해석", "size": 32, "color": "red"}},
          "beats": [{"say": "그녀의 논리는 이렇게 이어집니다. 이익은 받치고 있다. 2026년 이익은 놀라웠고 2027년도 탄탄하다고 본다.",
                     "do": ["c1"], "at": {"c1": "이익은"}},
                    {"say": "그런데 공포와 탐욕이 시장을 극단으로 민다. 그러니 시장이 모르는 걸 안다는 확신이 없다면, 흔들릴 때 손대지 않는 게 낫다.",
                     "do": ["a1", "c2", "a2", "c3", "u"], "at": {"a1": "공포와", "c2": "공포와", "a2": "확신이", "c3": "확신이", "u": "손대지"}},
                    {"say": "그리고 이건 미국 주식에 대한 말입니다. 신흥국은 오히려 아주 적게 담으라고 합니다. 그녀의 틀로 옮기면 질문은 'AI가 거품이냐'가 아니라 '지금 바꿀 만큼 확신이 있느냐'가 됩니다. 이건 이 채널의 해석입니다.",
                     "do": ["a3", "c4", "q", "tag"], "at": {"a3": "미국", "c4": "미국", "q": "그녀의 틀로", "tag": "해석입니다"}}],
          "decide": dec("structure", "motionboard",
                        [("checklist", "칩 편 형식(2026-12-08 사용자) — 그녀의 고리 넷을 화살표로 이어 그려 가야 '그래서'의 사슬이 보임"),
                         ("versus", "맞대기는 갈림 장에서 — 여기는 한쪽 논리를 끝까지")],
                        "반대편의 논리를 셈발레스트와 같은 무게로, 고리마다 그녀의 말로",
                        "그녀가 '머물러라'라고 하는 이유의 사슬을 안다",
                        differs="앞 무대는 그녀가 말한 숫자의 크기, 여기는 그녀의 논리 순서")})

# ================================================================ 뒤집기 — 대정산은 AI 가 아니었다
S.append({"type": "chapter", "num": "5", "title": "뒤집기 — 그가 말한 '대정산'은 AI가 아니었다", "icon": "refresh-cw", "look": "photo", "bg": "photo", "bg_src": "c_reckon2",
          "beats": [{"say": "제목만 보면 AI 이야기로 읽힙니다. 이 인터뷰를 옮긴 해외 매체 스타트업허브도 'AI 설비투자 붐이 빚의 벽에 부딪힌다'는 제목으로 보도했습니다. 그런데 그가 '대정산'이라는 말을 실제로 쓴 곳은 인터뷰 중반, 미국 정부의 빚 이야기입니다."}]})
S.append(bite("c_reckon2", [{"say": "진행자가 미국의 빚을 묻자, 그는 이렇게 답합니다. 말 속의 의무 지출은 연금·의료처럼 법으로 정해져 자동으로 나가는 돈입니다."}],
              "The Diary Of A CEO 인터뷰 (현지 12월 3일 공개) · 36분 17초 · 39분 25초 · 40분 11초 · 42분 8초 · 정부 재정 숫자는 그의 말(원문 대조 못 함)",
              note="제목 단어 '대정산'이 실제로 나온 자리를 본인 목소리로 — 뒤집기의 증거는 원본"))
S.append({"type": "motionboard", "insight": True, "label": f"{OP} · 셈발레스트의 시나리오 (DOAC 36:17~42:14)를 그림으로 옮김 · 숫자는 모두 그의 말",
          "title": "그가 그린 대정산의 순서 — 정부의 빚",
          "els": {"a": {"kind": "card", "x": 300, "y": 300, "icon": "receipt", "label": "적자 GDP 5% 넘게 (호황인데도)", "w": 420},
                  "b": {"kind": "card", "x": 860, "y": 300, "icon": "trending-up", "label": "10년 국채 금리 1~1.5%p ↑", "w": 400},
                  "c": {"kind": "card", "x": 1400, "y": 300, "icon": "trending-down", "label": "주식 10~15% ↓", "w": 320},
                  "d": {"kind": "card", "x": 1400, "y": 600, "icon": "scale", "label": "빚 위기·주가 붕괴 → 세금·지출 대정산", "w": 560},
                  "a1": {"kind": "arrow", "from": "a", "to": "b"}, "a2": {"kind": "arrow", "from": "b", "to": "c"}, "a3": {"kind": "arrow", "from": "c", "to": "d"},
                  "e1": {"kind": "text", "x": 600, "y": 560, "text": "물가 때문이 아니라 '사 줄 사람'이 줄어서", "size": 34},
                  "fall": {"kind": "brush", "pts": [[1640, 230], [1700, 275], [1735, 262], [1810, 340]], "width": 12}},
          "beats": [{"say": "그의 순서를 그림으로 옮기면 이렇습니다. 시작은 경제가 커지는 중인데도 나라 적자가 GDP의 5%를 넘는다는 것.", "do": ["a"], "at": {"a": "시작은"}},
                    {"say": "그러다 해외 큰손들이 국채를 덜 사서, 물가 때문이 아니라 사 줄 사람이 줄어 10년 국채 금리가 1~1.5%포인트 오르면, 주식이 10~15% 떨어지는 첫 하락이 온다고 봅니다.", "do": ["a1", "b", "e1", "a2", "c", "fall"], "at": {"e1": "해외", "b": "10년", "c": "주식이", "fall": "떨어지는"}},
                    {"say": "그 뒤 빚 위기와 주식시장 붕괴가 세금과 지출을 고치게 만드는 것, 그게 그가 말한 대정산입니다.", "do": ["a3", "d"], "at": {"d": "대정산"}}],
          "decide": dec("cause", "motionboard",
                        [("map_causal", "고리가 넷뿐이고 순서가 한 줄 — 지도보다 무대가 가볍다"),
                         ("checklist", "순서가 있는 사슬이라 목록으로는 '무엇이 무엇을 부르나'가 안 보임")],
                        "그가 말로 한 시나리오를 한 줄 사슬로 — 숫자마다 '그의 말' 표시",
                        "대정산이 AI가 아니라 정부 빚의 이야기라는 것을 안다")})
S.append({"type": "motionboard", "insight": True,
          "label": f"{OP} · 셈발레스트의 말 (DOAC 1:47:37 · 1:49:29~1:50:37) — 연평균 주식 수익률 · '절반'(5.5~7%)은 그가 '잡아 두라'고 한 가정을 직접 계산 · 2027 은 S&P 500 분산 포트폴리오",
          "title": "그가 AI·주식에 내놓은 숫자 — '다 판다'가 아니라 '덜 번다'",
          "els": {"q": {"kind": "text", "x": 960, "y": 240, "text": "AI 주식 바구니 — 그의 말", "size": 44},
                  "s1": {"kind": "text", "x": 960, "y": 325, "text": "하락 전이었다면 '팔라' → 지금은 '2027년 적당한 수익'", "size": 36},
                  "l1": {"kind": "text", "x": 330, "y": 480, "text": "지난 몇 년 연평균", "size": 36},
                  "b1": {"kind": "brush", "pts": [[640, 480], [1640, 480]], "width": 30},
                  "t1": {"kind": "text", "x": 1140, "y": 420, "text": "11~14%", "size": 38},
                  "l2": {"kind": "text", "x": 330, "y": 610, "text": "앞으로 몇 년 '절반'", "size": 36},
                  "b2": {"kind": "brush", "pts": [[640, 610], [1140, 610]], "width": 30},
                  "t2": {"kind": "text", "x": 1330, "y": 610, "text": "약 5.5~7%", "size": 38},
                  "l3": {"kind": "text", "x": 330, "y": 740, "text": "2027년 S&P 500", "size": 36},
                  "b3": {"kind": "brush", "pts": [[640, 740], [1160, 740]], "width": 30},
                  "t3": {"kind": "text", "x": 1380, "y": 740, "text": "5~8% (잘 돼야)", "size": 38},
                  "pol": {"kind": "text", "x": 960, "y": 860, "text": "이유는 AI가 아니라 정치 — 그의 말", "size": 40, "color": "red"}},
          "beats": [{"say": "그럼 AI 주식에 대해서 그는 뭐라고 했을까요. AI 주식 바구니는 지난 두 달 사이의 일이 없었다면 '팔라'는 쪽이었을 거라고 했습니다. 그런데 크게 떨어진 지금은, 2027년엔 적당한 수익을 낼 거라고 봅니다.",
                     "do": ["q", "s1"], "at": {"q": "바구니는", "s1": "팔라"}},
                    {"say": "주식 전체로는, 지난 몇 년 해마다 11에서 14%를 벌었는데, 앞으로 몇 년은 그 절반쯤으로 잡아 두라고 합니다. 2027년 S&P 500은 5에서 8%면 운이 좋은 편이라고 했습니다.",
                     "do": [{"dim": "s1"}, "l1", "b1", "t1", "l2", "b2", "t2", "l3", "b3", "t3"],
                     "at": {"s1": "주식 전체로는", "l1": "지난", "b1": "11에서", "t1": "14%를", "l2": "앞으로", "b2": "절반쯤으로", "t2": "절반쯤으로", "l3": "2027년", "b3": "5에서", "t3": "8%면"}},
                    {"say": "그 이유도 AI가 아니라 정치를 듭니다. 지금 같은 속도로 자본 가진 쪽에 이익이 쌓이는 걸 정치가 두고 보지 않을 거라는 겁니다.",
                     "do": ["pol", {"hi": "b2"}], "at": {"pol": "정치를", "b2": "두고"}}],
          "decide": dec("metric", "motionboard",
                        [("bars", "칩 편 형식(2026-12-08 사용자) — 그의 말(AI 바구니) → 수익률 셋의 붓 선 → 이유(정치)를 한 무대에 이어 그림"),
                         ("bignum", "숫자 하나로는 '지난 몇 년보다 절반'의 크기가 안 보임")],
                        "그의 결론이 '폭락'이 아니라 '덜 번다'라는 것을 같은 길이 눈금으로",
                        "그의 처방이 '다 판다'가 아니라 '기대를 낮춰라'라는 것을 크기로 안다",
                        differs="앞 무대는 정부 빚 시나리오의 순서, 여기는 그가 말한 수익률 숫자 — 라벨에 '그의 말'")})

# ================================================================ 갈림
S.append({"type": "chapter", "num": "6", "title": "두 사람이 갈리는 곳 — 미국은 스스로 고칠까", "icon": "git-fork", "look": "photo", "bg": "photo", "bg_src": "g_resil",
          "beats": [{"say": "두 발언을 나란히 놓으면, 두 사람이 갈리는 곳은 AI가 아니라 미국이 문제를 스스로 고치는 나라냐로 보입니다. 이건 이 채널의 해석입니다."}]})
S.append(bite("g_resil", [{"say": "모사바-라마니는 빚을 직접 말하지 않았습니다. 다만 이란 전쟁이나 관세 같은 일을 묻자, 미국을 보는 틀을 이렇게 답합니다."}],
              "Goldman Sachs Exchanges (현지 12월 4일 공개, 11월 24일 녹화) · 15분 8초 · 16분 33초", dim=0.55,
              note="갈리는 곳(미국은 스스로 고치나)에 대한 반대편의 답과 '이번엔 다르다' 경고를 본인 목소리로"))
S.append({"type": "versus", "insight": True, "mid": "", "look": "quotes",
          "label": f"{OP} · 셈발레스트(DOAC 36:49~37:08, 42:07) · 모사바-라마니(골드만 Exchanges 15:37~15:46, 16:33)",
          "title": "미국은 스스로 고칠까 — 두 발언을 나란히 (해석)",
          "left": {"value": "사고가 나야 고친다", "label": "셈발레스트 · 채권시장 '열차 사고' 뒤 대정산", "icon": "train-front"},
          "right": {"value": "진자는 돌아온다", "label": "모사바-라마니 · 견제와 균형, 법치", "icon": "scale"},
          "beats": [{"say": "셈발레스트는 정부 빚을 두고, 채권시장에서 사고가 나야 정치가 움직인다고 봅니다. 사고가 먼저, 고침은 그 뒤입니다."},
                    {"say": "모사바-라마니는 큰일이 닥쳐도 견제와 균형이 진자를 너무 멀리 가게 두지 않는다고 봅니다. 그리고 '이번엔 다르다'는 말을 가장 위험한 말로 꼽습니다.",
                     "question": "사고가 먼저냐, 고침이 먼저냐"},
                    {"say": "다만 두 사람이 같은 질문에 정면으로 맞선 건 아닙니다. 그녀는 AI도 정부 빚도 말하지 않았고, 그도 빚 사고가 지금 온다고 하지 않았습니다. 그리고 그녀의 틀도 틀릴 수 있습니다. 이익이 받치지 못하는 해에 빚 문제가 겹치면, 진자가 돌아오기까지 오래 걸릴 수 있습니다. 이건 이 채널의 해석입니다."}],
          "decide": dec("compare", "versus",
                        [("checklist", "두 사람의 기본값을 좌우로 맞대야 '어디서 갈리나'가 보임"),
                         ("motionboard", "판단 맞대기라 무대보다 좌우 대칭")],
                        "두 사람이 실제로 갈리는 지점(미국의 자기 교정)을 좌우 대칭으로",
                        "둘의 차이가 AI 낙관·비관이 아니라 '미국이 스스로 고치나'의 기본값이라는 것을 안다",
                        differs="첫 맞대기는 질문을 여는 판, 여기는 갈리는 곳을 닫는 판")})

# ================================================================ 닫기
S.append({"type": "checklist", "x": 150, "text_w": 880,
          "label": "볼 신호 · 기준선은 JP모건 AI Tracker (2026.12) 24·25·51쪽(그래프 읽은 값) · 금리 시나리오는 셈발레스트의 말",
          "title": "그의 걱정이 현실이 되는지 알려 줄 신호 넷",
          "rows": [{"label": "해외 큰손 국채 매수 ↓ → 10년 금리 1~1.5%p ↑?", "state": "warn", "t": "해외", "label_full": "해외 큰손이 미국 국채 사기를 줄이나, 10년 국채 금리가 물가와 상관없이 1~1.5%p 뛰나 (그의 첫 단계 — 매수 감소는 지금 '증거 없음')"},
                   {"label": "AI 새 빚 — 2027년에도 2026년보다 더?", "state": "warn", "t": "빚", "label_full": "하이퍼스케일러 새 회사채+SPV — 2026년 약 4,630억 달러(11월 20일까지)보다 2027년에 더 늘어나나"},
                   {"label": "빚으로 댄 몫 — 약 13% → 52% 쪽으로?", "state": "warn", "t": "몫", "label_full": "설비투자+배당 중 빚의 몫 — 지금 약 13%, 닷컴 정점 약 52%"},
                   {"label": "쓰는 쪽 이익 — 약 130이 425를 따라가나", "state": "ok", "t": "쓰는 쪽", "label_full": "AI 쓰는 기업 이익 지수 약 130 vs 만드는 쪽 약 425 — 간격이 좁혀지나"}],
          "pics": [{"t": "해외", "kind": "lamps", "items": [
                       {"t": "해외", "text": "국채 사 줄 사람·금리", "icon": "landmark", "tag": "첫 단계"},
                       {"t": "빚이", "text": "AI 새 빚", "icon": "banknote", "tag": "2027년"},
                       {"t": "몫이", "text": "빚으로 댄 몫", "icon": "percent", "tag": "13% → 52%?"},
                       {"t": "따라오는지", "text": "쓰는 쪽 이익", "icon": "building-2", "tag": "130 → 425?"}]}],
          "beats": [{"say": "그의 걱정이 현실이 되는지는 숫자 넷으로 지켜볼 수 있습니다. 첫째, 해외 큰손들이 미국 국채 사기를 줄이는지, 그리고 10년 국채 금리가 물가와 상관없이 한꺼번에 1~1.5%포인트 뛰는지. 그가 그린 순서의 첫 단계이고, 국채 매수가 줄고 있다는 증거는 지금은 없다고 그 스스로 말한 곳입니다.", "upto": 1},
                    {"say": "둘째, AI를 짓느라 새로 끌어오는 빚이 2027년에도 2026년보다 더 늘어나는지. 셋째, 빚으로 댄 몫이 지금 약 13%에서 닷컴 때 52% 쪽으로 올라가는지.", "upto": 3},
                    {"say": "넷째, AI를 쓰는 기업의 이익이 만드는 쪽을 따라오는지입니다. 이게 따라오면 빚은 투자로 돌아오고, 셈발레스트의 걱정은 줄어듭니다.", "upto": 4}],
          "decide": dec("point", "checklist",
                        [("bars", "신호는 크기 비교가 아니라 지켜볼 목록 — 숫자는 앞 막대에서 이미 잼"),
                         ("kinetic", "기준선 숫자를 함께 남겨야 함")],
                        "판단마다 맞고 틀림을 가를 신호를 기준선 숫자와 함께",
                        "앞으로 무엇을 보면 그의 걱정이 현실이 되는지 숫자로 들고 간다",
                        differs="앞 무대(50쪽)는 의문 하나의 근거, 여기는 지켜볼 신호 넷의 목록 — 줄마다 기준선")})
S.append({"type": "outro", "title": "대정산은 AI가 아니라 빚 — 갈림은 '미국이 스스로 고치나'",
          "sub": "출처는 설명란에 · 투자 권유가 아닙니다",
          "beats": [{"say": "처음 질문으로 돌아가면, 셈발레스트가 말한 대정산은 AI가 아니라 미국 정부의 빚이었습니다. AI에 대해 그가 경고의 중심에 둔 건, 닷컴식 빈 투자가 아니라 돈의 출처가 남의 돈으로 바뀐 것과 그 속도입니다."},
                    {"say": "쓰는 쪽 이익이 따라오고 빚의 몫이 13% 근처에 머물면, 이 걱정은 줄어듭니다. 해외 큰손이 국채를 덜 사고 금리가 물가와 상관없이 뛰기 시작하면, 그가 그린 순서가 시작됩니다. 골드만 모사바-라마니의 틀은, 시장이 모르는 걸 안다는 높은 확신이 없다면 손대지 말라는 것입니다. 먼저 볼 신호는 10년 국채 금리입니다. 그가 그린 순서의 첫 단계이기 때문입니다."}]})

_ch = 0
for i, sc in enumerate(S, 1):
    sc["id"] = i
    if sc["type"] == "chapter":
        _ch = int(sc["num"])
    sc["chapter"] = _ch

# edit-plan 1순위를 쓰지 않은 장면 — 버린 이유 (decide)
ZB = "숫자 하나만 크게 띄우면 두 값의 거리·차이가 안 보임 — 붓 선 길이로"
KB = "사진 위 카메라 움직임으로는 숫자·논리가 안 보이고, 맞는 실사 사진도 없음"
EXTRA_OVER = {3: ("card_type", "카드 한 장으론 두 판단이 맞서는 모양이 안 보임 — 두 사람을 한 무대에"),
              9: ("bignum", ZB), 14: ("bignum", ZB),
              6: ("timeline", "시대 순서보다 '얼마나 큰가'가 핵심 — 같은 눈금의 막대 길이"),
              8: ("kb", KB), 12: ("kb", KB), 23: ("kb", KB), 27: ("kb", KB),
              15: ("map_causal", "고리가 둘뿐인 대비 — 인과 지도보다 두 경우 맞대기와 사람 둘이 직관적"),
              17: ("versus", "그가 스스로 든 반론이라 본인 목소리가 증거 — 맞대기는 장 6에서"),
              18: ("versus", "맞대기 전에 같은 보고서의 원문 제목이 근거"),
              26: ("bignum", "숫자 하나가 아니라 순서가 있는 사슬 — 무엇이 무엇을 부르는지 그림으로"),
              30: ("bite", "두 사람의 원본은 바로 앞(#25·#29)에서 이미 들었음 — 여기선 나란히 정리"),
              31: ("bignum", "신호가 넷이라 숫자 하나로 못 담음 — 줄마다 기준선")}
# 같은 장면에 둘째로 버린 대안 (edit-plan 1순위가 바뀐 장면, 2026-12-08 재생성)
EXTRA_OVER2 = {19: ("versus", "인물 둘의 맞대기가 아니라 시대 둘의 같은 비율 — 같은 눈금 위 붓 선 두 개라야 '4배'가 보임 (칩 편 형식)"),
               22: ("bignum", "67조와 60조 숫자 둘만 띄우면 '7조 모자람'이 안 보임 — 두 길이의 끝 차이로")}
for sc in S:
    for tbl in (EXTRA_OVER, EXTRA_OVER2):
        if sc["id"] in tbl and "decide" in sc:
            oid, why = tbl[sc["id"]]
            if all(o["id"] != oid for o in sc["decide"]["over"]):
                sc["decide"]["over"].append({"id": oid, "why_not": why})

# 화면을 일부러 멈추는 박자와 그 이유 (성적표: 멈출 이유가 있으면 hold)
ZOOM_HOLD = "원문 확대 — 카메라가 가리킨 원문 줄을 읽는 동안 화면을 멈춤"
HOLDS = {6: {3: "미래분이 섞였다는 단서를 띄운 채 그 뜻을 말하는 박자"},
         30: {2: "갈림을 정리하며 해석임을 밝히는 박자 — 좌우 판을 둔 채"}}
for sc in S:
    for k, why in HOLDS.get(sc["id"], {}).items():
        sc["beats"][k]["hold"] = why
    if sc["type"] == "zoomshot":
        for b in sc["beats"]:
            if b["say"].count(".") + b["say"].count("?") >= 2:
                b["hold"] = ZOOM_HOLD

PACKAGE = {
 "title": "JP모건의 'AI 대정산' 경고, 알고 보니 미국 나랏빚 얘기였다",
 "title_options": [
  "JP모건의 'AI 대정산' 경고, 알고 보니 미국 나랏빚 얘기였다",
  "JP모건 'AI 빅테크, 이제 빚으로 짓는다' vs 골드만 '그래도 미국에 머물러라'",
  "AI 거품 경고? JP모건 '대정산'의 진짜 뜻 — 골드만은 정반대"
 ],
 "title_why": ["회사명 + 퍼진 키워드('AI 대정산')를 앞 20자 안에 + 핵심 반전(AI 아니라 나랏빚) — 사용자 12-07 '직관적으로' 선택안", "회사 대 회사 결론 맞대기(빚으로 짓는다 vs 머물러라)", "상식 깨기형 질문 + 반대편"],
 "thumb_test": ["A", "B", "C"],
 "tags": ["마이클 셈발레스트", "셈발레스트", "JP모건", "AI 대정산", "AI 거품", "AI 설비투자", "하이퍼스케일러", "AI 빚", "골드만삭스",
          "샤르민 모사바-라마니", "미국 국채 금리", "10년 국채", "미국 재정적자", "닷컴 버블", "S&P 500", "미국 주식"],
 "hashtags": ["셈발레스트", "AI거품", "미국국채"],
 "thumbnails": [
  {"id": "A", "name": "인물 — 셈발레스트 + '대정산은 AI 이야기가 아니었다 — 나라 빚'", "layout": "photo", "photo_side": "full", "tone": "none", "no_ticker": True, "image": {"file": "05_edit/thumbnail_A.png"}, "file": "05_edit/thumbnail_A.png",
   "why": ["당사자 얼굴 + 다른 요약이 놓친 반전"]},
  {"id": "B", "name": "인물 — 셈발레스트 + 'AI 빅테크가 이제 남의 돈으로 짓는다'", "layout": "photo", "photo_side": "full", "tone": "none", "no_ticker": True, "image": {"file": "05_edit/thumbnail_B.png"}, "file": "05_edit/thumbnail_B.png",
   "why": ["당사자 얼굴 + 그가 38년 만에 처음 본 것(주어 포함)"]},
  {"id": "C", "name": "맞대기 — 셈발레스트 '처음 본다' vs 골드만 '손대지 마라' (글)", "layout": "photo", "photo_side": "full", "tone": "none", "no_ticker": True, "image": {"file": "05_edit/thumbnail_C.png"}, "file": "05_edit/thumbnail_C.png",
   "why": ["두 판단을 한 장에 — 두 화면의 얼굴을 붙이지 않고 글로"]}],
 "thumb_note": "확정 스타일(make_thumbs.py — 아이스먼 편에서)"
}

spec = {
 "package": PACKAGE,
 "asof": "2026년 12월 7일",
 "opinion_tag": False,
 "title": "셈발레스트 '대정산' vs 골드만 '머물러라' — 이번 AI 투자 붐은 다른가",
 "brand": "market",
 "zoom": "off",
 "core_message": "JP모건 셈발레스트가 38년 만에 처음 봤다는 건 AI 투자의 크기(GDP 3.63%, 철도 2.24%)보다 돈의 출처 — 자기 돈으로 짓던 빅테크가 빚(2026 약 4,630억 달러)과 장부 밖 약정(4.8조 달러)으로 옮겨 감. 다만 그의 보고서도 빚으로 댄 몫은 아직 닷컴 때보다 낮다(약 13% vs 52%)고 적었고, 그 스스로 닷컴과 다르다고 함. 제목의 '대정산'은 AI가 아니라 미국 정부 빚이고, 그 첫 단계(해외 큰손의 국채 매수 감소)는 지금은 증거가 없다고 그 스스로 말함. 골드만 모사바-라마니는 AI를 말하지 않고 '확신 없으면 손대지 마라·미국은 스스로 고친다'로 답함 — 둘이 갈리는 곳은 미국의 자기 교정.",
 "question": "JP모건 셈발레스트가 말한 '대정산'은 무엇을 정산하나 — 이번 AI 투자 붐은 정말 다른가",
 "logic": [
  "열기: 셈발레스트 '38년 동안 처음 본다 — 자기 돈에서 남의 돈으로'(원본) vs 모사바-라마니 '확신 없으면 손대지 마라'(원본) → 질문(대정산은 무엇인가) → 예고: 대정산은 AI가 아니었다",
  "1) 크기: '1880년대 철도 이후 처음'(원본) → 트래커 4쪽 표(원문) → 막대 여섯(AI 3.63% = 철도 1.6배) → 벌어야 할 돈 4,200억 → 1조 8천억",
  "2) 돈의 출처: '남의 돈'(원본, 닷컴과 다른 점 인정 포함) → 25쪽 제목(원문) → 빚 막대(2,180억 → 4,630억) → 28쪽 장부 밖 4.8조(원문) → 원리(번 돈 vs 빌린 돈)",
  "3) 닷컴과 같은가: 그 스스로 '닷컴 아님, 공실률 1%, 문제는 속도와 빚'(원본) → 24쪽 '아직 닷컴보다 낮다'(원문) → 52% vs 13% 막대 → 쓰는 쪽 이익 425 vs 130·95(단서 포함) → 벤처 돈 수요 80% vs 13%(원문)",
  "4) 반대편: 골드만 '미국 우위·머물러라·신흥국 조심'(원본) → 시가총액 67조 → 60조 弱(그녀의 말) → 그녀의 논리 목록",
  "뒤집기: 그가 '대정산'을 말한 자리(원본) — 정부 빚, 증거 없음, AI는 '꿈' → 시나리오 사슬 → 그의 AI 처방은 '덜 번다'(11~14% → 절반, 2027 5~8%)",
  "갈림: 모사바-라마니 '진자는 돌아온다·이번엔 다르다는 가장 위험한 말'(원본) → 맞대기: 사고가 먼저냐 고침이 먼저냐",
  "닫기: 신호 넷(10년 금리·새 빚·빚의 몫·쓰는 쪽 이익) → 답 한 줄"
 ],
 "compare_to": [
  {"value": "AI 구축 GDP 3.63% (2025~2032, 전망 포함)", "to": "철도 2.24% · 통신·광섬유 1.10% (같은 표)"},
  {"value": "AI 새 빚 2026 약 4,630억 달러", "to": "2015~2024 해마다 600억 달러 아래 (같은 그래프)"},
  {"value": "빚으로 댄 몫 지금 약 13%", "to": "2001 닷컴 정점 약 52% (같은 그래프)"},
  {"value": "장부 밖 약정 4.8조 달러", "to": "장부 안 0.8조 달러 (같은 쪽)"},
  {"value": "AI 공급망 이익 지수 약 425", "to": "AI 많이 쓰는 기업 약 130 · 적게 쓰는 기업 약 95"}
 ],
 "analogies": [
  {"a": "월급으로 집 고치기 vs 대출로 집 고치기", "b": "멈추면 덜 쓸 뿐 vs 멈춰도 이자는 나감 — 그가 '남의 돈'을 걱정하는 이유 (이 채널의 비유)"},
  {"a": "좋은 의사는 몸에 함부로 칼을 대지 않는다", "b": "확신 없으면 포트폴리오에 손대지 마라 — 모사바-라마니의 비유"}
 ],
 "past_cases": [
  {"case": "1870~1890 미국 철도 붐 — 투자가 두 번 멈추자 미국 역사상 가장 긴 두 번의 침체 (셈발레스트)", "lesson": "크기가 비슷한 유일한 과거는 철도 — 걱정은 거품보다 '멈출 때'"},
  {"case": "2001 닷컴 — 땅에 깐 광섬유 95%가 놀았음 (그의 말), 빚으로 댄 몫 약 52% (트래커 24쪽)", "lesson": "지금은 빈 데이터센터 1%(그의 말), 빚의 몫 약 13% — 같은 거품으로 보기 어렵다는 그 스스로의 반론"}
 ],
 "glossary": [
  {"term": "설비투자", "plain": "회사가 공장·데이터센터·장비처럼 오래 쓸 것에 쓰는 돈"},
  {"term": "GDP", "plain": "한 나라가 1년 동안 새로 만든 것의 값을 모두 더한 것 — 경제의 크기"},
  {"term": "하이퍼스케일러", "plain": "거대한 데이터센터를 가진 클라우드 회사 — 마이크로소프트·구글·아마존·메타 등"},
  {"term": "추론 매출", "plain": "다 만든 AI 를 사람들이 실제로 쓰면서 내는 돈"},
  {"term": "잉여현금흐름", "plain": "번 현금에서 투자로 쓴 돈을 빼고 남는 돈"},
  {"term": "SPV(특수목적회사)", "plain": "빚을 본사 장부에서 떼어 두려고 따로 세운 회사"},
  {"term": "장부 밖 약정", "plain": "빚으로 적히진 않지만 앞으로 내기로 한 돈 — 임대료·구매 약속·보증"},
  {"term": "벤처캐피털", "plain": "스타트업에 투자하는 돈 — 투자받은 회사는 그 돈으로 버팀"},
  {"term": "10년 국채 금리", "plain": "미국 정부가 10년 동안 돈을 빌릴 때 내는 이자율 — 모든 금리의 기준"}
 ],
 "footage": FOOT,
 "scenes": S,
 "direction": {
  "pick": "hybrid-causal — 원본 발언으로 판단을 듣고, 고리마다 그가 낸 보고서 원문(확대)과 크기 막대로 따지고, 원리는 설명 무대",
  "over": [{"id": "docu", "why_not": "레퍼런스 형식을 먼저 고른 다큐 판은 기각(v127) — 이 편은 두 사람의 목소리가 주인공"},
           {"id": "moneycrew", "why_not": "평면 인포그래픽만으로는 원본 발언 맞대기를 들려줄 수 없음"},
           {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용 — 이 편은 한 사람의 판단을 해부하는 심층"}],
  "vocabulary": ["bite", "versus", "chapter", "zoomshot", "bars", "motionboard", "checklist", "outro"],
  "refs": ["manual/templates/market-analysis.md"],
  "why": "질문이 '그의 말이 무슨 뜻이고 맞나'라서 말(원본)과 그 근거 문서(그의 보고서 원문)를 한 흐름에 맞대고, 숫자는 막대로 크기부터 잡는다 (README v189)",
  "intent": "시청자는 '대정산'의 원래 뜻(정부 빚)과 그의 AI 경고의 핵심(돈의 출처·속도), 반대편의 논리, 둘이 갈리는 곳을 알고, 볼 신호 넷을 들고 간다"
 }
}

(HERE / "hybrid.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# cuts.json — 받아 적기 절대 초 → 받은 구간 안의 상대 초 (bite 장면 id 별)
cuts = {}
for sc in S:
    if sc["type"] != "bite":
        continue
    a, segs = CUTS_ABS[sc["clip"]["src"]]
    out = []
    for seg in segs:
        st = seg[0][0] - 0.15
        en = seg[-1][1] + 0.3
        e = {"key": " ".join(s[2] for s in seg), "start": round(st - a, 2), "end": round(en - a, 2), "score": 1.0,
             "ko": " ".join(s[3] for s in seg)}
        if len(seg) > 1:
            e["subs"] = [{"t": round(s[0] - st, 2) if k else 0, "ko": s[3], "en": s[2]} for k, s in enumerate(seg)]
        out.append(e)
    cuts[str(sc["id"])] = out
(HERE / "cuts.json").write_text(json.dumps(cuts, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(S), "scenes ·", sum(1 for s in S if s["type"] == "bite"), "bites ·", len(FOOT), "footage")
