# 대본 v2(D2 통과 2026-12-03) → 02_script/hybrid.json 을 만든다. 실행: python projects/20261203-market-deep-ai-bottleneck/02_script/make_hybrid.py
import json
from pathlib import Path
P = Path(__file__).with_name("hybrid.json")
OP = "의견이며 사실이 아닙니다"
VF = "scale=1664:936,pad=1920:1080:128:0:color=0x15171c"


def dec(sit, pick, why, intent, over, differs=None):
    d = {"situation": sit, "pick": pick, "why": why, "intent": intent,
            "over": [{"id": a, "why_not": b} for a, b in over],
            "refs": ["manual/13-script.md#5-1", "manual/19-market-base.md"]}
    if differs:
        d["differs"] = differs
    return d


def card(x, y, icon, label, value, w):
    return {"kind": "card", "x": x, "y": y, "icon": icon, "label": label, "value": value, "w": w}


def text(x, y, t, size):
    return {"kind": "text", "x": x, "y": y, "text": t, "size": size}


S = []


def add(ch, s):
    s["chapter"] = ch
    s["id"] = len(S) + 1
    S.append(s)


def chapter(ch, num, title, icon, say):
    add(ch, {"type": "chapter", "num": num, "title": title, "icon": icon, "look": "photo", "bg": "photo",
             "beats": [{"say": say}]})


def bite(ch, src, who, role, label, cuts, say, d):
    add(ch, {"type": "bite", "insight": True, "label": OP + " · " + label, "who": who, "role": role,
             "clip": {"src": src, "lang": "en", "cuts": cuts, "vf": VF},
             "show_lower": False, "show_en": True, "beats": [{"say": say}], "decide": d})


BOXES = {"src_gev": [358, 376, 730, 29], "src_lite": [314, 376, 847, 58], "src_msft": [314, 376, 476, 30]}   # scripts/deep_20261203_ai_bottleneck/capture_docs.py 가 잰 값


def zoom(ch, src, label, flabel, say, d, insight=True):
    d.setdefault("differs", "같은 '말한 것' 상황이라도 영상 원본이 없고 글(녹취·공시)로 남은 원문 — 원문 화면 확대")
    add(ch, {"type": "zoomshot", "insight": insight, "clip": {"src": src, "start": 0}, "label": label,
             "focus": [{"beat": 0, "box": BOXES[src], "label": flabel}],
             "beats": [{"say": say}], "decide": d})


def mb(ch, label, title, els, beats, d):
    add(ch, {"type": "motionboard", "label": label, "title": title, "els": els, "beats": beats, "decide": d})


# ---------- 기 ----------
bite(0, "nadella_power", "사티아 나델라", "마이크로소프트 CEO · BG2 (2025.10.31)", "BG2 팟캐스트 (2025.10.31 공개)",
     [{"find": "and it's sort of the ability to get the builds done fast enough close to power", "ko": "그리고 전력 가까이에서 공사를 충분히 빨리 끝낼 수 있느냐의 문제입니다."},
      {"find": "So if you can't do that, you may actually have a bunch of chips sitting in inventory that I can't plug in", "ko": "그러지 못하면, 꽂을 수 없는 칩이 재고로 쌓여 있게 될 수도 있습니다."},
      {"find": "It's not a supply issue of chips. It's actually the fact that I don't have warm shells to plug into", "ko": "칩 공급 문제가 아닙니다. 꽂을 '웜 셸'이 없다는 겁니다."}],
     "칩이 모자란 게 아니라, 꽂을 데가 없다. AI 칩을 가장 많이 사는 회사 가운데 하나, 마이크로소프트의 CEO 사티아 나델라가 작년 10월 31일 한 팟캐스트에서 한 말입니다.",
     dec("conclusion", "bite", "기-1 결론 발언 — 영상이 따라갈 말을 본인 목소리로", "질문의 출발점을 그 말로 듣는다",
         [("quote", "원본 영상이 있으면 본인 목소리 (2026-11-27 사용자)"), ("motionboard", "설명이 먼저 오면 주장을 대신 요약하게 됨")]))
mb(0, "BG2 2025.10.31 나델라 · 루멘텀 4분기 콜(2026.08.11) · 마이크론 CNBC(2026.10.01) · 결론은 가설", "모두가 '모자란다'고 말한다",
   {"shell": card(960, 300, "building", "웜 셸 = 전기·냉각이 다 들어온 데이터센터 건물", "서버만 꽂으면 되는 곳", 900),
    "chip": card(960, 560, "cpu", "칩은 샀는데", "전기가 들어온 건물이 없다", 760),
    "m": card(480, 330, "memory-stick", "메모리 회사", "원하는 만큼 못 만든다", 560),
    "o": card(1440, 330, "zap", "광통신 부품 회사", "레이저 출하가 한참 밀렸다", 600),
    "q": text(960, 620, "질문: 모두 모자라다면, 가장 오래 막혀 있을 곳은?", 46),
    "a": text(960, 760, "결론 먼저(가설): 지금은 전력 — 다만 막히는 곳은 옮겨 다닌다", 38)},
   [{"say": "웜 셸은 전기와 냉각이 다 들어와서, 서버만 꽂으면 되는 데이터센터 건물을 말합니다. 그러니까 칩은 샀는데, 전기가 들어온 건물이 없다는 뜻입니다.",
     "do": ["shell", "chip"], "at": {"shell": "웜 셸은", "chip": "칩은 샀는데"}},
    {"say": "그런데 요즘은 다른 쪽 회사들도 저마다 모자란다고 말합니다. 메모리 회사는 고객이 원하는 만큼 만들지 못한다고 하고, 광통신 부품 회사는 레이저 출하가 한참 밀렸다고 합니다.",
     "do": [{"hide": "shell"}, {"hide": "chip"}, "m", "o"], "at": {"m": "메모리 회사는", "o": "광통신 부품"}},
    {"say": "그래서 이 영상의 질문은 이겁니다. 광통신, 칩 설계, 메모리, 전력. 모두 모자라다면, 가장 오래 막혀 있을 곳은 어디일까. 결론부터 말하면, 지금 고치는 데 가장 오래 걸리는 곳은 전력입니다. 다만 막히는 곳은 한 자리에 머물지 않고, 시간이 지나며 옮겨 다닙니다.",
     "do": ["q", "a"], "at": {"q": "모두 모자라다면", "a": "결론부터"}}],
   dec("conclusion", "motionboard", "용어(웜 셸) 풀이 → 모두가 모자란다 → 질문 하나·결론 먼저", "끝까지 들고 갈 질문 하나를 잡는다",
       [("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)"), ("checklist", "볼 날짜 목록은 결에서")],
       differs="같은 결론 자리라도 장면 1 은 본인 발언, 여기는 용어 풀이·질문·결론 먼저를 내레이션으로 정리"))

# ---------- 승-0 네 칸 ----------
chapter(1, "1", "네 칸 — AI 공장의 기계·작업대·컨베이어·전기", "factory", "먼저, 네 칸을 나눠 보겠습니다.")
mb(1, "해설 — 이 영상의 비유(업계 공식 분류 아님)", "AI 데이터센터 = 공장",
   {"chip": card(480, 300, "cpu", "칩 설계 = 일하는 기계", "GPU · 맞춤 칩(ASIC)", 620),
    "mem": card(1440, 300, "memory-stick", "메모리 = 기계 옆 작업대", "HBM: 재료를 빠르게 대 줌", 640),
    "opt": card(480, 560, "cable", "광통신 = 기계 사이 컨베이어", "빛으로 데이터를 나름", 620),
    "pwr": card(1440, 560, "zap", "전력 = 공장을 돌리는 전기", "발전기 · 변압기 · 전력망", 640),
    "rule": text(960, 800, "잣대 하나: 다시 넉넉해지기까지 몇 년? (대신할 것이 있으면 짧아짐)", 40)},
   [{"say": "AI 데이터센터를 공장이라고 생각해 보겠습니다. 칩 설계는 일을 하는 기계입니다. 엔비디아의 GPU, 그리고 구글 같은 회사가 자기 일에 맞춰 따로 주문하는 맞춤 칩, ASIC 이 여기에 있습니다. 메모리는 기계 바로 옆에서 재료를 빠르게 대 주는 작업대, HBM 입니다. 광통신은 기계와 기계를 잇는 컨베이어, 빛으로 데이터를 나르는 부품입니다. 그리고 전력. 공장을 돌리는 전기입니다.",
     "do": ["chip", "mem", "opt", "pwr"], "at": {"chip": "칩 설계는", "mem": "메모리는", "opt": "광통신은", "pwr": "그리고 전력"}},
    {"say": "이 영상에서는 막힌 정도를 하나로만 재 보겠습니다. 돈을 넣었을 때, 다시 넉넉해지기까지 몇 년이 걸리나. 다른 것으로 대신할 수 있으면 그 시간은 짧아집니다. 칸마다 이 시계를 하나씩 채워 보겠습니다.",
     "do": ["rule"], "at": {"rule": "몇 년이"}}],
   dec("structure", "motionboard", "13 §5-1: 쉬운 말 + 한 편 한 세계(공장) 비유 + 왜 중요한가", "네 칸의 역할을 공장 그림 하나로 기억한다",
       [("cutaway3d", "dc-rack 세트에는 전력 칸이 없어 네 칸을 한 장에 못 보임 — 위치는 다음 3D 로"), ("checklist", "목록이 아니라 역할의 관계")]))
add(1, {"type": "cutaway3d", "set": "dc-rack", "label": "개념 재현 · 배선과 비례 단순화",
        "titles": {"room": ["AI 공장 — 데이터센터 한 층"], "open": ["기계(GPU)와 작업대(메모리)는 서버 안에"], "optic": ["컨베이어 — 장과 장 사이는 빛"]},
        "beats": [{"say": "실제 데이터센터에서 보면, 기계와 작업대는 서버 안에 함께 붙어 있고, 컨베이어는 서버와 서버, 장과 장 사이를 잇습니다. 그리고 이 모든 것이 전기 위에서 돌아갑니다.",
                   "shot": [{"shot": "room"}, {"shot": "open", "at": "기계와 작업대"}, {"shot": "optic", "at": "컨베이어는"}]}],
        "decide": dec("structure", "cutaway3d", "13 §5-1 4번: 위치·연결은 보는 편이 빠름 — 비유(공장)를 실제 랙 위에", "비유가 실제 어디에 해당하는지 눈으로 잡는다",
                      [("motionboard", "카드로는 '어디에 붙어 있나'가 공간으로 안 보임")],
                      differs="앞 장면은 역할(무엇을 하나)의 비유, 여기는 위치(어디에 붙어 있나) — 위치는 3D")})

# ---------- 승-1 칩 설계 ----------
chapter(2, "2", "칩 설계 — 시계 1~2년", "cpu", "칩 설계부터 보겠습니다.")
add(2, {"type": "bars", "skin": "dark-doc", "unit": "억 달러",
        "label": "엔비디아 FY27 3분기 보도자료(2026.11.17) 데이터센터 매출 · 브로드컴 FY26 3분기 보도자료(2026.09.02) AI 반도체 매출(네트워킹 포함) · 각자 가장 최근 발표 분기",
        "title": "가장 최근 한 분기 — AI 칩 매출",
        "items": [{"label": "엔비디아 데이터센터", "value": 1076, "text": "1,076억 달러", "t": "1,076억"},
                  {"label": "브로드컴 AI 반도체 (맞춤 칩)", "value": 167, "text": "167억 달러", "t": "167억"}], "emph": 1,
        "beats": [{"say": "가장 최근 한 분기, 엔비디아의 데이터센터 매출은 1,076억 달러였습니다. 같은 무렵 맞춤 칩을 만드는 브로드컴의 AI 반도체 매출은 167억 달러. 엔비디아가 여섯 배쯤 큽니다."},
                  {"say": "이 숫자가 말하는 건 크기보다 '다른 길이 이미 있다'는 겁니다. 엔비디아 칩이 모자라면, 큰 고객은 맞춤 칩으로 일부를 돌릴 수 있고, 실제로 그렇게 하고 있습니다. 대신할 길이 있는 칸은 오래 막히지 않습니다. 칩 설계의 시계는 칩 한 세대, 1~2년입니다.",
                   "motion": [{"t": "1~2년", "do": "count", "id": "c1", "value": "시계 1~2년", "label": "칩 설계 — 대신할 회사 있음", "x": 1480, "y": 460, "w": 460, "h": 130, "fs": 26}]}],
        "decide": dec("ratio", "bars", "두 회사 크기를 같은 눈금으로, 뒤 박자에서 '다른 길이 있다'는 뜻으로", "칩 칸은 대신할 길이 있어 시계가 짧다는 것을 안다",
                      [("bignum", "숫자 하나로는 크기 차이가 안 보임 (11-26 사용자)")])})

# ---------- 승-2 광통신 ----------
chapter(3, "3", "광통신 — 시계 분기~1년", "cable", "다음은 광통신입니다.")
zoom(3, "src_lite", "원문: 루멘텀 FY26 4분기 실적 콜 녹취(2026.08.11, 모틀리풀) — " + OP, "'We are way behind' — 레이저 출하가 수요에 한참 뒤처짐",
     "광 부품 회사 루멘텀의 CEO 마이클 헐스턴은 8월 실적 발표에서, 빛 신호를 만드는 레이저의 출하가 고객 주문에 한참 뒤처져 있다고 했습니다. 주문은 있는데, 만들 수 있는 양이 못 따라간다는 뜻입니다.",
     dec("said", "zoomshot", "원본 영상이 없는 콜 발언 — 녹취 원문 화면", "광은 수요가 아니라 공급이 천장이라는 것을 원문으로", [("quote", "글로 남은 원문은 원문 화면 그대로")]))
mb(3, "코히런트 FY27 1분기 실적 콜(2026.11.04) · 짧은 거리 구리는 엔비디아 GTC 2025 '1~2m' · 시계는 가설", "광통신이 다시 넉넉해지는 두 길",
   {"fast": card(480, 360, "trending-up", "① 늘리는 속도가 빠르다", "코히런트: 레이저 재료 능력 1년 만에 ×2", 680),
    "cu": card(1440, 360, "cable", "② 대신할 것이 있다", "장 하나 안쪽 짧은 거리 = 구리선", 660),
    "clk": text(960, 720, "광통신 시계: 분기 ~ 1년 (가설)", 44)},
   [{"say": "그런데 광통신은 다시 넉넉해지는 길이 두 개 있습니다. 첫째, 늘리는 속도가 빠릅니다. 경쟁사 코히런트는 레이저 재료를 만드는 능력을 1년 만에 두 배로 늘렸다고 했습니다. 모자라긴 해도, 따라잡는 속도가 빠른 칸이라는 뜻입니다.",
     "do": ["fast"], "at": {"fast": "첫째"}},
    {"say": "둘째, 대신할 것이 있습니다. 서버를 쌓은 장 하나 안쪽처럼 짧은 거리는 아직 구리선이 빛 대신 데이터를 나릅니다. 그래서 광통신의 시계는 분기에서 1년 단위입니다.",
     "do": ["cu", "clk"], "at": {"cu": "둘째", "clk": "그래서"}}],
   dec("cause", "motionboard", "숫자 하나(×2) 뒤에 뜻 한 문장 — 2026-12-03 사용자 '숫자는 근거, 설명 보완'", "광은 급하지만 빨리 풀리는 칸이라는 것을 안다",
       [("bars", "비교할 두 크기가 아니라 두 갈래의 길"), ("cutaway3d", "구리/빛 거리 3D 는 12/03 편에서 씀 — 같은 컷 반복 피함")]))

# ---------- 승-3 메모리 ----------
chapter(4, "4", "메모리 — 시계 2~3년", "memory-stick", "세 번째, 메모리입니다.")
bite(4, "cnbc_sca", "산제이 메흐로트라", "마이크론 최고경영자 · CNBC (2026.10.1)", "CNBC Mad Money (2026.10.01)",
     [{"find": "in fact we cannot fulfill the demand of our customers", "ko": "사실 고객의 수요를 다 채워 줄 수가 없습니다."}],
     "마이크론의 CEO 산제이 메흐로트라는 9월 실적 발표 다음 날, 이렇게 말했습니다.",
     dec("said", "bite", "공급사 본인의 목소리", "메모리 칸의 '모자람'을 당사자 말로", [("quote", "원본 영상이 있음")]))
mb(4, "SK하이닉스 3분기 실적(2026.10.28) · 마이크론 FY26 4분기 준비 원고(2026.09.30) · 트렌드포스(2026.11.27) · 시계는 가설", "메모리가 오래 막히는 이유",
   {"lta": card(960, 280, "file-signature", "SK하이닉스: 2027·28년 생산의 절반 넘게 장기계약", "2년 뒤 물건의 절반 이상, 벌써 주인이 정해짐", 1100),
    "three": card(480, 330, "factory", "① 만드는 곳이 세 곳뿐", "SK하이닉스 · 삼성전자 · 마이크론", 640),
    "fab": card(1440, 330, "hammer", "② 크게 늘리려면 새 공장", "다 지어도 처음엔 적은 양", 620),
    "clk": text(960, 600, "메모리 시계: 2 ~ 3년 (가설)", 44),
    "tf": card(960, 800, "trending-down", "트렌드포스: 일반 D램 값, 2028년 초부터 내려갈 수도", "공급이 따라잡으면 값이 먼저 움직인다", 1100)},
   [{"say": "SK하이닉스도 10월, 2027년과 2028년에 만들 메모리의 절반 넘게를 이미 장기계약으로 묶었다고 밝혔습니다. 2년 뒤에 만들 물건의 절반 이상이 벌써 주인이 정해졌다는 뜻입니다.",
     "do": ["lta"], "at": {"lta": "SK하이닉스도"}},
    {"say": "메모리가 광통신보다 오래 막히는 이유는 두 가지입니다. 하나, 이 메모리를 만드는 회사는 SK하이닉스, 삼성전자, 마이크론 세 곳뿐이라 다른 데서 구할 수가 없습니다. 둘, 크게 늘리려면 새 공장을 지어야 하는데, 공장은 짓는 데도 오래 걸리고, 다 지은 뒤에도 처음에는 적은 양만 나옵니다. 마이크론도 새 공장이 첫 생산을 하고 몇 분기가 지나야 의미 있는 양이 된다고 했습니다. 그래서 메모리의 시계는 2~3년입니다.",
     "do": [{"hide": "lta"}, "three", "fab", "clk"], "at": {"three": "하나", "fab": "둘", "clk": "그래서"}},
    {"say": "다만 끝을 말하는 쪽도 있습니다. 시장조사업체 트렌드포스는 일반 D램 값이 2028년 초부터 내려갈 수 있다고 봤습니다. 공급이 따라잡기 시작하면 값이 먼저 움직인다는 뜻입니다.",
     "do": ["tf"], "at": {"tf": "트렌드포스는"}}],
   dec("cause", "motionboard", "원리 축(세 회사·새 공장) → 숫자 축, 반대 신호 한 줄 (19 §1-4·§1-1)", "메모리 시계 2~3년과 그 끝의 신호를 안다",
       [("checklist", "목록이 아니라 이유의 순서")]))

# ---------- 승-4 전력 ----------
chapter(5, "5", "전력 — 시계 길게는 6년", "zap", "마지막, 전력입니다.")
zoom(5, "src_gev", "원문: GE 버노바 3분기 보도자료(2026.10.28, 회사 뉴스룸 · 같은 글이 SEC 8-K) https://www.gevernova.com/news/ge-vernova-reports-strong-third-quarter-2026-financial-performance",
     "가스 터빈 줄(수주잔고+예약): 122GW",
     "발전소에 들어가는 가스 터빈을 만드는 GE 버노바입니다. 10월 말 실적에서, 지금 이 회사의 터빈을 기다리는 줄은 122기가와트라고 밝혔습니다.",
     dec("said", "zoomshot", "공시 원문이 근거 — 숫자를 원문 문장째", "줄 길이가 회사 공시라는 것을 본다", [("bignum", "큰 숫자 카드 대신 실제 자료 (11-26 사용자)")]), insight=False)
mb(5, "GE 버노바 3분기 보도자료(122GW·분기 출하 5GW) · 원전 1기 ≈ 1~1.4GW(APR1400·AP1000 사양) · 6년은 가설 계산(예약 포함, 가장 길게)", "터빈 줄 서기 (가설)",
   {"gw": card(960, 280, "atom", "1기가와트 ≈ 큰 원전 한 기", "122GW ≈ 원전 100기 안팎이 줄에", 1000),
    "out": card(960, 470, "truck", "지난 분기 실제 출하", "5GW (석 달에)", 700),
    "q": text(960, 660, "122 ÷ 석 달에 5 ≈ 마지막 사람은 6년쯤 (가설, 가장 길게)", 42),
    "n": text(960, 780, "예약 포함 · 출하 속도도 늘릴 계획 → 실제론 더 짧을 수 있음 — 그래도 '몇 년' 단위", 32)},
   [{"say": "1기가와트는 큰 원자력 발전소 한 기가 내는 전기와 비슷합니다. 그러니까 원전 100기 안팎의 전기를 만들 기계가 줄을 서 있는 셈입니다. 그런데 이 회사가 지난 분기에 실제로 내보낸 건 5기가와트였습니다.",
     "do": ["gw", "out"], "at": {"gw": "1기가와트는", "out": "실제로"}},
    {"say": "줄에 122가 서 있고, 석 달에 5씩 빠져나간다면, 마지막 사람은 6년쯤 기다립니다. 실제로는 아직 확정되지 않은 예약도 섞여 있고 만드는 속도도 늘릴 계획이라, 이건 가장 길게 잡은 가설입니다. 그래도 몇 분기가 아니라 몇 년 단위라는 건 분명합니다.",
     "do": ["q", "n"], "at": {"q": "줄에", "n": "실제로는"}}],
   dec("ratio", "motionboard", "낯선 단위(기가와트)를 원전으로 풀고 줄 서기 비유 하나로 계산 — 13 §5-1", "전력 시계가 '몇 년' 단위라는 것을 직관으로 잡는다",
       [("bars", "122 와 5 를 막대로 세우면 비율만 보이고 '기다리는 시간'이 안 보임"), ("afterline", "누적 추이가 아니라 줄과 빠져나가는 속도")],
       differs="같은 크기 비교라도 두 크기의 비교가 아니라 나눗셈(줄 ÷ 속도)의 뜻을 보이는 장면 — 줄 서기 비유"))
mb(5, "해설 · 변압기 납기는 우드매켄지 조사 보도(약 128주) · 허가·지역 동의는 일반 절차 설명", "전력이 돈으로 잘 풀리지 않는 세 가지",
   {"r1": card(960, 260, "plug-zap", "① 대신할 것이 없다", "다른 회사 칩은 있어도, 전기 없이 도는 칩은 없다", 1100),
    "r2": card(960, 480, "landmark", "② 허가와 지역 동의", "돈을 더 내도 절차는 빨라지지 않는다", 1100),
    "r3": card(960, 700, "box", "③ 큰 변압기도 (보도된 조사)", "주문하고 받기까지 2년 반쯤", 1100)},
   [{"say": "전력이 돈으로 잘 풀리지 않는 이유는 세 가지입니다. 하나, 전기는 다른 것으로 대신할 수 없습니다. 칩은 다른 회사 칩을 쓰면 되지만, 전기 없이 도는 칩은 없습니다. 둘, 발전소와 송전선은 허가와 지역의 동의를 받아야 해서, 돈을 더 낸다고 그 절차가 빨라지지 않습니다. 셋, 터빈만이 아닙니다. 전기를 데이터센터에 맞게 바꿔 주는 큰 변압기도, 보도된 조사로는 주문하고 받기까지 2년 반쯤 걸립니다.",
     "do": ["r1", "r2", "r3"], "at": {"r1": "하나", "r2": "둘", "r3": "셋"}}],
   dec("cause", "motionboard", "원리 축 — 숫자가 아니라 구조로 '왜 느린가' (19 §1-4)", "전력은 돈만으로 시간이 줄지 않는다는 것을 안다", [("checklist", "상태 점검이 아니라 이유 셋")]))
zoom(5, "src_msft", "원문: 마이크로소프트 FY26 4분기 실적 콜 녹취(2026.07.29, 모틀리풀) — " + OP, "후드: 수요가 쓸 수 있는 용량보다 많다",
     "나델라의 말 이후 9개월, 올해 7월. 마이크로소프트의 CFO 에이미 후드도 실적 발표에서, 고객이 원하는 양이 아직 쓸 수 있는 용량보다 많다고 했습니다. 건물과 전기가 여전히 따라오지 못한다는 이야기입니다.",
     dec("said", "zoomshot", "옛 발언(2025-10)을 지금의 말(2026-07)로 이어 붙임 — README §2-13", "나델라의 말이 지금도 유효한지 원문으로", [("quote", "원문 화면이 있음")]))
add(5, {"type": "bars", "skin": "dark-doc", "unit": "년", "label": "가설 — 이 영상의 '다시 넉넉해지기까지' 시계(범위의 긴 쪽 막대) · 근거는 각 장", "title": "네 칸의 시계 (가설)",
        "items": [{"label": "칩 설계 — 대신할 회사 있음", "value": 2, "text": "1~2년", "t": "칩 설계"},
                  {"label": "광통신 — 짧은 거리는 구리", "value": 1, "text": "1년 안팎", "t": "광통신"},
                  {"label": "메모리 — 만드는 곳 셋", "value": 3, "text": "2~3년", "t": "메모리"},
                  {"label": "전력 — 대신할 것 없음", "value": 6, "text": "길게는 6년", "t": "전력"}], "emph": 3,
        "beats": [{"say": "지금까지 채운 시계를 나란히 놓으면 이렇습니다. 칩 설계 1~2년, 광통신 1년 안팎, 메모리 2~3년, 전력 길게는 6년. 가설로 보면, 지금 가장 단단한 병목은 전력입니다."},
                  {"say": "그리고 이건 다른 칸에도 영향을 줍니다. 공장 전체의 속도는 가장 느린 곳이 정하기 때문입니다. 전기가 들어온 건물이 없으면, 칩과 메모리를 아무리 많이 사도 나델라의 말처럼 창고에 쌓입니다."}],
        "decide": dec("ratio", "bars", "기억할 한 장면 — 새 정보 없이 앞에서 채운 시계 모아 보기", "네 칸의 순서를 한 장으로 기억한다", [("checklist", "길이의 비교는 같은 눈금 막대")])})

# ---------- 전 ----------
chapter(6, "6", "반대 — 전력은 풀린다, 2028~29년엔 장비", "rotate-ccw", "그런데 이 답에 정면으로 반대하는 사람이 있습니다.")
bite(6, "patel_power", "딜런 파텔", "세미애널리시스 창업자 · 드와르케시 팟캐스트 (2026.3.13)", "Dwarkesh Podcast (2026.03.13 공개)",
     [{"find": "Elon was the first to do this behind the meter gas and since then we've seen an explosion of different things that people are doing to get power", "ko": "일론이 처음으로 계량기 뒤에서 가스로 직접 발전하는 방식을 썼고, 그 뒤로 전력을 얻으려는 온갖 방법이 쏟아져 나왔습니다."},
      {"find": "they're not easy but people are going to be able to do them and the supply chains are just way more simple than chips", "ko": "쉽지는 않지만 사람들은 해낼 것이고, 그 공급망은 칩보다 훨씬 단순합니다."}],
     "반도체 분석 회사 세미애널리시스의 딜런 파텔입니다. 올해 3월, 드와르케시 팟캐스트에서 그는 두 가지를 말했습니다.",
     dec("said", "bite", "반대 시각을 본인 목소리로, 같은 무게(19 §1-1)", "반대편의 논리를 그 사람 말로 듣는다", [("quote", "원본 영상이 있음")]))
bite(6, "patel_asml", "딜런 파텔", "세미애널리시스 창업자 · 드와르케시 팟캐스트 (2026.3.13)", "Dwarkesh Podcast (2026.03.13 공개)",
     [{"find": "ultimately by 28 29 the bottleneck falls to the lowest rung on the supply chain which is ASML", "ko": "결국 2028~29년이면 병목은 공급망의 가장 낮은 단, 바로 ASML 로 떨어집니다."},
      {"find": "ASML makes the world's most complicated machine i.e. an EUV tool", "ko": "ASML 은 세상에서 가장 복잡한 기계, 그러니까 EUV 장비를 만듭니다."}], "",
     dec("said", "bite", "두 번째 주장(2028~29년 ASML)", "병목이 옮겨 간다는 그의 근거", [("quote", "원본 영상이 있음")]))
mb(6, "드와르케시 팟캐스트 장 제목(2026.03.13) · 야누스 헨더슨 'Data center power: why the key risk is under-delivery, not overbuild'(2026.11) — 전력 인프라 투자 운용사의 추산", "전력을 돌아가는 길",
   {"p1": card(480, 280, "zap", "파텔 ①", "미국의 전력은 풀린다", 600),
    "p2": card(1440, 280, "scan", "파텔 ② 2028~29년 가장 막히는 곳", "ASML — 칩을 찍는 장비", 660),
    "grid": card(480, 560, "utility-pole", "보통의 길", "전력망에 줄 서기", 560),
    "self": card(1440, 560, "flame", "돌아가는 길 = 자가 발전", "데이터센터 옆 가스 엔진·연료전지", 660),
    "ar": {"kind": "arrow", "from": "grid", "to": "self", "label": "건너뛰기"},
    "jh": text(960, 800, "야누스 헨더슨 추산: 2027년 새 데이터센터 두 곳 중 한 곳쯤", 38)},
   [{"say": "정리하면 이렇습니다. 전력은 풀린다. 2028~29년쯤 가장 막히는 곳은 ASML, 칩을 찍어 내는 장비를 만드는 네덜란드 회사다.",
     "do": ["p1", "p2"], "at": {"p1": "전력은", "p2": "2028~29년"}},
    {"say": "전력이 풀린다고 보는 근거는 돌아가는 길입니다. 전력망에 줄을 서는 대신, 데이터센터 바로 옆에 가스 엔진이나 연료전지를 놓고 전기를 직접 만드는 겁니다. 이걸 자가 발전이라고 합니다. 전력 인프라에 투자하는 운용사 야누스 헨더슨은, 2027년에 새로 들어설 데이터센터 두 곳 중 한 곳쯤은 이렇게 전기를 얻을 거라고 추산했습니다.",
     "do": [{"hide": "p1"}, {"hide": "p2"}, "grid", "self", "ar", "jh"], "at": {"grid": "전력망에", "self": "데이터센터 바로", "ar": "자가 발전", "jh": "야누스"}}],
   dec("cause", "motionboard", "반대 원리(돌아가는 길)를 용어 풀이와 함께 — 이해관계 밝힘", "전력 시계를 줄이는 길이 있다는 것을 안다",
       [("cutaway3d", "맞는 3D 세트 없음 — 두 갈래 길은 카드 + 화살표로 충분")]))
mb(6, "유틸리티다이브 보도(2026.10.28~29, GE 버노바 3분기 콜) — 보도", "터빈 줄의 다른 면 (보도)",
   {"slow": card(480, 330, "trending-down", "줄이 길어지는 속도", "올해 들어 느려짐 (보도)", 600),
    "who": card(1440, 330, "users", "줄 선 고객 대부분", "전통 전력회사 (보도)", 600),
    "now": card(480, 640, "building", "나델라 — 지금", "전기가 들어온 건물", 560),
    "later": card(1440, 640, "scan", "파텔 — 2028~29년", "칩을 찍는 장비", 560),
    "ar": {"kind": "arrow", "from": "now", "to": "later", "label": "하나가 풀리면 다음 칸"}},
   [{"say": "GE 버노바의 줄에도 다른 면이 있습니다. 줄은 길지만, 올해 들어 줄이 길어지는 속도는 느려졌다고 보도됐습니다. 그리고 줄을 선 고객의 대부분은 데이터센터가 아니라 전통적인 전력회사라는 보도도 있습니다. 데이터센터가 터빈을 다 쥐고 있는 건 아니라는 뜻입니다.",
     "do": ["slow", "who"], "at": {"slow": "속도는", "who": "고객의"}},
    {"say": "그러면 두 사람은 맞서는 걸까요. 다른 때를 보고 있습니다. 나델라는 지금, 전기가 들어온 건물을 말합니다. 파텔은 2028~29년, 칩을 찍는 장비를 말합니다. 하나가 풀리면, 그다음으로 느린 곳이 새 병목이 됩니다.",
     "do": [{"hide": "slow"}, {"hide": "who"}, "now", "later", "ar"], "at": {"now": "나델라는", "later": "파텔은", "ar": "하나가 풀리면"}}],
   dec("compare", "motionboard", "전(轉) — 두 말이 다른 시점을 가리킨다는 정리", "병목은 옮겨 다닌다는 것을 안다", [("versus", "맞대기는 결에서 한 번")],
       differs="결의 versus 와 같은 비교 상황이지만 여기는 보도 두 줄 + 시점 차이(지금 vs 2028~29)의 정리 — 맞대기는 결에서 한 번만"))

# ---------- 결 ----------
add(7, {"type": "versus", "insight": True, "mid": "vs", "label": "BG2 2025.10.31 · Dwarkesh Podcast 2026.03.13 장 제목 원문 · " + OP,
        "left": {"value": "칩이 아니라, 꽂을 곳이 없다", "label": "사티아 나델라 · 마이크로소프트 CEO (2025.10.31)", "icon": "plug"},
        "right": {"value": "전력은 풀린다, 2028~29년의 벽은 장비", "label": "딜런 파텔 · 세미애널리시스 (2026.3.13)", "icon": "scan"},
        "beats": [{"say": "그래서 물어야 할 건 '어디가 모자라나'가 아니라 '다시 넉넉해지기까지 몇 년이 걸리나'입니다. 한쪽은 나델라. 칩이 아니라, 꽂을 곳이 없다. 다른 쪽은 파텔. 전력은 풀린다, 2028~29년의 벽은 장비다. 둘을 가르는 건, 자가 발전이 얼마나 빨리 늘어나느냐입니다."}],
        "decide": dec("compare", "versus", "결의 의견 정리는 대조되는 두 의견 versus (19 §4-1)", "누가 맞나가 아니라 무엇이 가르나를 가져간다", [("checklist", "두 시각의 맞대기")],
                      differs="전의 motionboard 는 보도·시점 정리, 결은 두 사람 주장을 따옴표 큰 말로 한 번 맞대기 (19 §4-1)")})
mb(7, "가설 — 틀리는 경우 · 병목 ≠ 주가(마이크론 6월 고점 대비 11월 말 반 토막 후 반등, 야후 종가)", "가설이 틀린다면 · 그리고 주가는 다른 질문",
   {"w1": card(480, 300, "flame", "틀리면 보일 것 ①", "자가 발전으로 줄 건너뛰기", 600),
    "w2": card(1440, 300, "pause", "틀리면 보일 것 ②", "터빈 줄이 더 길어지지 않음", 600),
    "st": card(960, 620, "line-chart", "병목이 단단하다 ≠ 주가가 오른다", "마이크론: '2028년까지 모자람' 속에서도 6월 고점 → 반 토막 → 반등", 1200),
    "h": text(960, 820, "가설: 주가는 '얼마나 모자라나'보다 '언제 풀리나'에 대한 기대에 먼저 움직인다", 34)},
   [{"say": "전력이 가장 단단하다는 가설이 틀린다면, 이런 게 보일 겁니다. 데이터센터가 자기 발전기로 전력망의 줄을 건너뛰고, 터빈을 기다리는 줄이 더 이상 길어지지 않는 것입니다.",
     "do": ["w1", "w2"], "at": {"w1": "자기 발전기로", "w2": "터빈을"}},
    {"say": "마지막으로 하나 나눠 둘 것이 있습니다. 병목이 단단하다는 것과, 그 회사 주가가 오른다는 건 다른 이야기입니다. 메모리는 2028년까지 모자랄 거라는 말이 나오는 동안에도, 마이크론 주가는 6월 고점에서 반 토막이 났다가 다시 올랐습니다. 가설로 보면, 주가는 지금 얼마나 모자라냐보다 언제 풀릴 것이냐에 대한 기대에 먼저 움직입니다.",
     "do": [{"hide": "w1"}, {"hide": "w2"}, "st", "h"], "at": {"st": "병목이 단단하다는", "h": "가설로 보면"}}],
   dec("conclusion", "motionboard", "틀리는 경우 + 병목과 주가 분리 (투자 권유 없음)", "가설의 반증 조건과 주가는 다른 질문임을 안다", [("checklist", "볼 날짜는 다음 장면")]))
add(7, {"type": "checklist", "insight": False, "skin": "dark-doc", "g_skip": True,
        "label": "브로드컴 IR 공지(12.09 장 마감 뒤 = 한국 12.10 아침) · 마이크론 FY27 1분기(12.17) · GE 버노바 4분기(1월 말 예정, 날짜 미공지)",
        "title": "앞으로 볼 날짜 셋", "x": 150, "text_w": 880,
        "rows": [{"label": "12월 10일 아침 — 브로드컴 실적: 칩을 대신할 길이 계속 넓어지나", "state": "warn", "t": "브로드컴"},
                 {"label": "12월 17일 — 마이크론 실적: '2028년까지 모자람'이 그대로인가", "state": "warn", "t": "마이크론"},
                 {"label": "1월 말 — GE 버노바 실적: 터빈 줄이 아직도 길어지나", "state": "warn", "t": "GE 버노바"}],
        "beats": [{"say": "앞으로 볼 날짜는 셋입니다. 12월 10일 아침, 브로드컴 실적. 칩을 대신할 길이 계속 넓어지는지. 12월 17일, 마이크론 실적. 메모리가 2028년까지 모자랄 거라는 말이 그대로인지. 그리고 1월 말, GE 버노바 실적. 터빈을 기다리는 줄이 아직도 길어지는지.", "upto": 3}],
        "decide": dec("point", "checklist", "결 — 판가름 날짜 (README §2-12 추적표)", "언제 무엇을 보면 되는지 가져간다", [("motionboard", "날짜 목록은 점검표가 읽기 쉬움")])})
add(7, {"type": "outro", "title": "가장 단단한 병목 = 가장 오래 고쳐야 하는 칸", "sub": "출처는 설명란에 · 투자 권유가 아닙니다",
        "beats": [{"say": "가장 단단한 병목은, 다시 넉넉해지기까지 가장 오래 걸리는 곳입니다. 지금은 전력. 그다음 질문은, 그 시계를 누가 먼저 줄이느냐입니다."}]})

WHY_PICK = {"bite": "원본 영상이 있는 본인 발언 — 그 사람의 목소리로",
            "zoomshot": "영상 원본이 없고 글(녹취·공시)로 남은 원문 — 원문 화면 확대",
            "motionboard": "발언이 아니라 뜻·이유를 내레이션으로 풀어 주는 자리",
            "bars": "같은 눈금으로 크기·길이를 견주는 자리",
            "cutaway3d": "위치·연결을 공간으로 보여야 하는 자리",
            "versus": "두 사람 주장을 한 번 맞대는 결의 자리",
            "checklist": "날짜·항목 목록"}
_last = {}
for sc in S:
    d = sc.get("decide")
    if not d:
        continue
    prev = _last.get(d["situation"])
    if prev and prev != d["pick"]:
        d["differs"] = f"같은 '{d['situation']}' 상황이라도 앞은 {prev}, 여기는 {WHY_PICK.get(d['pick'], d['pick'])}"
    _last.setdefault(d["situation"], d["pick"])

# edit-plan 1순위를 버린 이유 (decisions.py 규칙) — 추천은 낱말 맞추기라 틀릴 수 있음
_EP = P.with_name("edit_plan.json")
NOT_REC = {"cutaway3d": "추천이 틀림 — 위치·공간이 아니라 발언·숫자·이유가 이 장면의 내용 (맞는 3D 세트도 없음)",
           "mechanism": "추천이 틀림 — 작동 원리가 아니라 발언·숫자가 내용",
           "motionboard": "원본 발언·원문·같은 눈금 막대가 있어 설명 무대보다 근거를 직접",
           "bars": "같은 눈금으로 견줄 크기가 아니라 이유·발언",
           "zoomshot": "원문 화면이 아니라 뜻을 풀어 주는 자리"}
if _EP.exists():
    _rec = {e["scene"]: e.get("recommended_scenes") or [] for e in json.loads(_EP.read_text(encoding="utf-8")).get("scenes", [])}
    for sc in S:
        r = _rec.get(sc["id"])
        d = sc.get("decide")
        if not r or not d or r[0] == sc["type"]:
            continue
        if all(o["id"] != r[0] for o in d["over"]):
            d["over"].append({"id": r[0], "why_not": NOT_REC.get(r[0], "추천이 틀림 — 이 장면의 내용과 맞지 않음")})

U = "https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000162/gevpressrelease3q26.htm"
spec = {
    "asof": "2026년 12월 3일", "opinion_tag": False, "brand": "market", "zoom": "off",
    "title": "AI 인프라 가장 단단한 병목은? 광통신·칩·메모리·전력의 '시계'",
    "question": "광통신·칩 설계·메모리·전력 — AI 인프라에서 가장 오래 막혀 있을 곳은 어디인가",
    "core_message": "넷 다 모자라지만 단단함은 '다시 넉넉해지기까지 몇 년'이다. 칩 설계 1~2년(대신할 회사), 광통신 1년 안팎(빠른 증설·구리), 메모리 2~3년(세 회사·새 공장), 전력 길게는 6년(GE 버노바 터빈 줄 122GW·분기 출하 5GW, 가설) — 지금 가장 단단한 칸은 전력(가설). 다만 파텔은 '전력은 풀린다, 2028~29년엔 ASML'이라 보고, 자가 발전이 2027년 새 데이터센터의 절반쯤(야누스 헨더슨 추산) — 병목은 시간표를 따라 옮겨 다닌다.",
    "logic": ["모두 모자란다", "잣대: 다시 넉넉해지기까지 몇 년 + 대신할 것", "칩 1~2년 · 광 1년 안팎 · 메모리 2~3년 · 전력 길게는 6년(가설)",
              "가장 느린 칸이 전체 속도를 정한다", "반대: 자가 발전·2028~29년 장비 — 병목은 옮겨 다닌다", "판가름: 자가 발전 속도, 볼 날짜 셋"],
    "compare_to": {"122GW": "큰 원전 100기 안팎", "5GW": "지난 분기 실제 출하", "1,076억 달러": "브로드컴 167억 달러(여섯 배쯤)"},
    "analogies": [{"a": "AI 데이터센터 = 공장 (칩 = 기계, 메모리 = 작업대, 광통신 = 컨베이어, 전력 = 전기)", "to": "네 칸"},
                  {"a": "터빈 줄 서기", "to": "수주잔고 ÷ 출하 속도"}, {"a": "시계", "to": "다시 넉넉해지기까지 걸리는 시간"}],
    "past_cases": [{"case": "마이크론 주가 2026년 6월 고점 → 11월 말 반 토막 → 12월 초 반등", "lesson": "병목이 단단해도 주가는 '언제 풀리나'의 기대로 움직인다"}],
    "glossary": {"웜 셸": "전기·냉각이 다 들어와 서버만 꽂으면 되는 데이터센터 건물", "HBM": "칩 바로 옆에서 데이터를 빠르게 대 주는 메모리",
                 "ASIC": "고객이 자기 일에 맞춰 주문하는 맞춤 칩", "기가와트": "큰 원전 한 기가 내는 전기쯤", "장기계약": "몇 년 치 물량을 미리 약속한 계약",
                 "자가 발전": "전력망 대신 데이터센터 옆에서 전기를 직접 만드는 것", "ASML": "칩을 찍는 노광 장비를 만드는 네덜란드 회사"},
    "footage": {
        "nadella_power": {"file": "nadella_power.mp4", "url": "https://www.youtube.com/watch?v=Gnl833wXRz0", "start": "18:31.7", "end": "18:51.5", "who": "사티아 나델라", "rights": "broadcast",
                          "credit": "BG2 Pod 공식 채널 (YouTube) · 2025.10.31 'All things AI w/ Sam Altman & Satya Nadella'", "date": "2025-10-31"},
        "patel_power": {"file": "patel_power.mp4", "url": "https://youtu.be/mDG_Hx3BSUE", "start": "1:47:40.9", "end": "1:47:55.7", "who": "딜런 파텔", "rights": "broadcast",
                        "credit": "Dwarkesh Patel 공식 채널 (YouTube) · 2026.03.13 'Dylan Patel — Deep dive on the 3 big bottlenecks to scaling AI compute'", "date": "2026-03-13"},
        "patel_asml": {"file": "patel_asml.mp4", "url": "https://youtu.be/mDG_Hx3BSUE", "start": "0:37:03", "end": "0:37:22.3", "who": "딜런 파텔", "rights": "broadcast",
                       "credit": "Dwarkesh Patel 공식 채널 (YouTube) · 2026.03.13", "date": "2026-03-13"},
        "cnbc_sca": {"file": "cnbc_sca.mp4", "url": "https://www.youtube.com/watch?v=i_BS-znnyYk", "start": "3:25.8", "end": "3:30.6", "who": "산제이 메흐로트라", "rights": "broadcast",
                     "credit": "CNBC Television 공식 채널 (YouTube) · Mad Money 2026.10.1", "title": "Micron 'delivered an exceptional quarter,' says CEO Sanjay Mehrotra", "date": "2026-10-01 (현지)"},
        "src_gev": {"file": "src_gev.mp4", "url": "https://www.gevernova.com/news/ge-vernova-reports-strong-third-quarter-2026-financial-performance", "who": "GE 버노바", "credit": "GE Vernova 뉴스룸 3분기 보도자료 (2026.10.28, SEC 8-K 와 같은 글) 원문 화면", "license": "공시 원문", "rights": "quote", "cover": False},
        "src_lite": {"file": "src_lite.mp4", "url": "https://www.fool.com/earnings/call-transcripts/2026/08/18/lumentum-lite-q4-2026-earnings-call-transcript/", "who": "모틀리풀",
                     "credit": "모틀리풀 녹취 — 루멘텀 FY26 4분기 실적 콜(2026.08.11) 원문 화면 · 인용", "license": "인용 · 공개 자료 일부", "rights": "quote", "cover": False},
        "src_msft": {"file": "src_msft.mp4", "url": "https://www.fool.com/earnings/call-transcripts/2026/08/07/microsoft-msft-q4-2026-earnings-call-transcript/", "who": "모틀리풀",
                     "credit": "모틀리풀 녹취 — 마이크로소프트 FY26 4분기 실적 콜(2026.07.29) 원문 화면 · 인용", "license": "인용 · 공개 자료 일부", "rights": "quote", "cover": False}},
    "direction": {"pick": "hybrid-causal — 원본 발언(나델라·메흐로트라·파텔) 중심, 설명은 한 편 한 세계(공장) 비유의 설명 무대 + dc-rack 3D, 시계는 제 크기 막대, dark-doc",
                  "over": [{"id": "docu", "why_not": "레퍼런스 형식을 먼저 고른 다큐 판은 기각(v127) — 이 편은 판단(나델라 vs 파텔)이 주인공"},
                           {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                           {"id": "moneycrew", "why_not": "평면 인포그래픽만으로는 원본 발언을 들려줄 수 없음"}],
                  "vocabulary": ["bite", "chapter", "motionboard", "cutaway3d", "bars", "zoomshot", "versus", "checklist", "outro"],
                  "refs": ["manual/09-market-daily.md#5-00", "manual/13-script.md#5-1", "recipe:hybrid-causal"],
                  "why": "질문이 '어디가 가장 오래 막히나'라서 칸마다 같은 잣대(시계)로 채우고, 숫자는 하나씩 뜻과 함께(2026-12-03 사용자), 용어는 공장 비유 하나로(v178)",
                  "intent": "시청자는 네 칸의 시계 막대 한 장과, 그 순서가 시간이 지나며 바뀐다는 것(나델라 vs 파텔), 볼 날짜 셋을 가져간다"},
    "scenes": S}
P.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "scenes →", P)
