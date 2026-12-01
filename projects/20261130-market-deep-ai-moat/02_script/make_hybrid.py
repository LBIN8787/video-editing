"""AI 시대 소프트웨어 해자 편 — hybrid.json 만들기 (2026-11-30).

실행: python projects/20261130-market-deep-ai-moat/02_script/make_hybrid.py
근거: 01_research/factsheet.md (F1~F17), assumptions.md (A1~A3), 02_script/intent.md·shotlist_kst.md
"""
import json
from pathlib import Path

P = Path(__file__).resolve().parent
OPN = "의견이며 사실이 아닙니다 · "

CREDIT = {
    "cisco": "Cisco 공식 채널 (YouTube) · 시스코 AI 서밋 2026.02.03(현지) · 2026.02.07 공개",
    "bg2": "Bg2 Pod 공식 채널 (YouTube) · 2024.12.12 공개(현지)",
    "df": "Salesforce 공식 채널 (YouTube) · 드림포스 2026 기조연설 · 2026.09.15(현지)",
    "nyt": "New York Times Events 공식 채널 (YouTube) · 뉴욕타임스 딜북 서밋 · 2026.11.19 공개(현지)",
}
URL = {
    "cisco": "https://www.youtube.com/watch?v=1zURUZtPAE0",
    "bg2": "https://www.youtube.com/watch?v=9NtsnzRFJ_o",
    "df": "https://www.youtube.com/watch?v=wYFt9NCYaVI",
    "nyt": "https://www.youtube.com/watch?v=MsZmV9wzEZ8",
}
TITLE = {
    "cisco": "The AI Factory: Infrastructure for Intelligence | Jensen Huang, CEO, NVIDIA",
    "bg2": "Satya Nadella | BG2 w/ Bill Gurley & Brad Gerstner",
    "df": "Dreamforce Main Keynote 2026",
    "nyt": "Satya Nadella on the New Algorithm",
}
DATE = {"cisco": "2026-02-03 (현지 행사)", "bg2": "2024-12-12 (현지)", "df": "2026-09-15 (현지)", "nyt": "2026-11-19 (현지)"}


def fo(key, src, who, start, end, rights):
    return key, {"file": f"{key}.mp4", "url": URL[src], "start": start, "end": end, "who": who, "rights": rights,
                 "credit": CREDIT[src], "title": TITLE[src], "date": DATE[src], "license": "인용 · 공식 채널"}


footage = dict([
    fo("jensen_illogical", "cisco", "젠슨 황", "27:30.5", "28:02.0", "official"),
    fo("jensen_tools", "cisco", "젠슨 황", "28:21.0", "29:26.0", "official"),
    fo("nadella_collapse", "bg2", "사티아 나델라", "46:48.5", "47:44.0", "broadcast"),
    fo("benioff_end", "df", "마크 베니오프", "14:44.5", "15:34.0", "official"),
    fo("nadella_scramble", "nyt", "사티아 나델라", "26:17.5", "26:38.0", "broadcast"),
])

JH_ROLE = "엔비디아 CEO"
SN_ROLE = "마이크로소프트 CEO"
MB_ROLE = "세일즈포스 CEO · 공동 창업자"

scenes = []


_old = [0]


def add(sc, ch):
    sc["chapter"] = ch
    sc["id"] = len(scenes) + 1
    if not sc.pop("_new", False):   # 1판 번호(OVER·DIFFERS 키) — 2판에서 새로 넣은 장면은 자기 over 를 가짐
        _old[0] += 1
        sc["_old"] = _old[0]
    scenes.append(sc)


# ───────────── 기 — 붙잡기 ─────────────
add({"type": "bite", "insight": True, "who": "젠슨 황", "role": JH_ROLE,
     "label": OPN + "시스코 AI 서밋 (2026.02.03 현지) · 입장: 낙관 — 소프트웨어는 대체되지 않는다",
     "clip": {"src": "jensen_illogical", "lang": "en", "cuts": [
         {"find": "Remember what software is. Software is a tool.", "ko": "소프트웨어가 무엇인지 떠올려 보세요. 소프트웨어는 도구입니다."},
         {"find": "There's this notion that the software industry is in decline and will be replaced by AI.", "ko": "소프트웨어 산업이 쇠퇴하고, AI 로 대체될 거라는 생각이 있습니다."},
         {"find": "You could tell because there's a whole bunch of software companies whose stock prices are under a lot of pressure. Because somehow AI is going to replace them.", "ko": "수많은 소프트웨어 회사의 주가가 큰 압박을 받는 걸 보면 알 수 있죠. AI 가 그들을 대신할 거라면서요."},
         {"find": "It is the most illogical thing in the world, and time will prove itself.", "ko": "세상에서 가장 비논리적인 생각입니다. 시간이 증명할 겁니다."}]},
     "beats": [{"say": "2026년 2월 3일, 미국 샌프란시스코. 소프트웨어 주식이 크게 무너지던 그 주에, 엔비디아의 젠슨 황 CEO는 시스코가 연 행사 무대에서 이렇게 말했습니다."}],
     "decide": {"situation": "said", "pick": "bite", "why": "기 = 실물로 신뢰를 먼저 (19 §4) — 결론이 분명한 이름 있는 사람의 목소리",
                "intent": "시청자는 '누구나 아는 사람이 강하게 단정했다'는 흥미와 신뢰로 붙잡힌다", "refs": ["manual/19-market-base.md#4", "manual/README.md#2-3-1"]}}, 0)

add({"type": "motionboard", "title": "그 주에 무슨 일이 있었나",
     "label": "패스트컴퍼니·DeepLearning.ai The Batch (앤트로픽 플러그인 1월 30일 현지) · 블룸버그 2026.02.04 'SaaSpocalypse'",
     "els": {
         "a": {"kind": "card", "x": 420, "y": 330, "icon": "bot", "label": "1월 30일 앤트로픽", "value": "AI 일꾼 도구 11개", "w": 470},
         "b": {"kind": "card", "x": 1500, "y": 330, "icon": "trending-down", "label": "2월 3~4일", "value": "소프트웨어 급락", "w": 470},
         "a1": {"kind": "arrow", "from": "a", "to": "b", "label": "대신할까?"},
         "t": {"kind": "text", "x": 960, "y": 690, "text": "해외 매체: 'SaaS 종말(SaaSpocalypse)'", "size": 58, "color": "red"}},
     "beats": [
         {"say": "나흘 전인 1월 30일, AI 회사 앤트로픽이 법률·재무처럼 사무실의 일을 직무별로 맡는 AI 도구 열한 개를 내놓았습니다.", "do": ["a"], "at": {"a": "1월 30일"}},
         {"say": "투자자들은 이 도구가 회사들이 돈을 내고 쓰던 업무용 소프트웨어를 대신할 거라고 보고 팔았고, 블룸버그 같은 해외 매체는 이 급락을 'SaaS 종말'이라는 이름으로 보도했습니다. 젠슨 황의 말은 바로 그 한가운데서 나온 겁니다.", "do": ["a1", "b", "t"], "at": {"b": "팔았고", "t": "SaaS 종말"}}],
     "decide": {"situation": "explain", "pick": "motionboard", "why": "황의 말이 무엇에 대한 반박인지(제품 출시 → 급락) 원인과 결과를 화살표 하나로",
                "intent": "황의 '가장 비논리적'이 어떤 공포에 대한 답이었는지 안다", "refs": ["manual/19-market-base.md#3"]}}, 0)

add({"type": "bite", "insight": True, "who": "사티아 나델라", "role": SN_ROLE,
     "label": OPN + "BG2 팟캐스트 (2024.12.12 공개) · 입장: 우려 — 업무 앱은 에이전트 시대에 무너진다",
     "clip": {"src": "nadella_collapse", "lang": "en", "cuts": [
         {"find": "The approach at least we are taking is, I think the notion that business applications exist, that's probably where they'll all collapse, right, in the agent era.", "ko": "적어도 저희가 택한 접근은 이렇습니다. 업무 앱이라는 게 따로 있다는 생각 자체가, 에이전트 시대에 아마 모두 무너질 겁니다."},
         {"find": "Because if you think about it, right, they are essentially CRUD databases with a bunch of business logic.", "ko": "생각해 보면 업무 앱은 본질적으로, 데이터를 넣고 읽고 고치고 지우는 데이터베이스에 업무 규칙을 잔뜩 얹은 것이거든요."},
         {"find": "The business logic is all going to these agents, and these agents are going to be multi-repo CRUD, right? So they're not going to discriminate between what the back end is.", "ko": "그 업무 규칙이 전부 에이전트로 갑니다. 에이전트는 여러 저장소를 넘나들며 데이터를 다루고, 뒤쪽이 무엇인지 가리지 않습니다."},
         {"find": "They're going to update multiple databases, and all the logic will be in the AI tier, so to speak.", "ko": "여러 데이터베이스를 한꺼번에 고치고, 모든 규칙은 이른바 AI 층에 있게 됩니다."},
         {"find": "And once the AI tier becomes the place where all the logic is, then people will start replacing the back ends.", "ko": "AI 층이 모든 규칙이 있는 곳이 되면, 사람들은 뒤쪽을 갈아 끼우기 시작할 겁니다."}]},
     "beats": [{"say": "그보다 앞서, 마이크로소프트의 사티아 나델라 CEO는 에이전트라는 같은 변화를 다른 각도에서 봤습니다. 2024년 말 한 팟캐스트에서, 자기 회사의 업무 앱 이야기로 시작해 업무 앱이라는 층이 어떻게 될지를 이렇게 말했습니다."}],
     "decide": {"situation": "said", "pick": "bite", "why": "기의 부딪힘 = 맞서는 결론의 원본 (19 §4) — 공격 논리 전체가 한 구간에",
                "intent": "같은 질문에 정반대로 말한 두 거물을 듣고 '누가 맞나'를 들고 간다", "refs": ["manual/19-market-base.md#4"]}}, 0)

add({"type": "compare", "title": "열 달 뒤 주가 — 나스닥100 은 +5.8% / +5.5%",
     "label": "야후 파이낸스 종가 · 연초 = 2025.12.31 → 2026.11.27 · 황 발언 뒤 = 2026.02.03 → 2026.11.27 · IGV = 미국 소프트웨어 ETF · 서비스나우는 액면분할 반영",
     "cols": ["올해 들어", "황 발언(2/3) 뒤"], "row_h": 140,
     "rows": [{"label": "소프트웨어 묶음 (IGV)", "a": "−7.7%", "b": "+14.2%"},
              {"label": "서비스나우", "a": "−39.4%", "b": "−15.5%"},
              {"label": "어도비", "a": "−32.9%", "b": "−13.7%"},
              {"label": "세일즈포스", "a": "−25.2%", "b": "+0.9%"}],
     "beats": [
         {"say": "황의 말로부터 열 달. 올해 들어 11월 27일까지 미국 소프트웨어 묶음은 8% 가까이 내렸고, 서비스나우는 39%, 어도비는 33%, 세일즈포스는 25% 내렸습니다. 나스닥100 은 6% 가까이 올랐습니다.", "upto": 4},
         {"say": "그런데 황이 말한 2월 3일부터 재면, 소프트웨어 묶음은 오히려 14% 올랐습니다. 다만 서비스나우와 어도비는 그 뒤로도 14에서 16% 더 내렸습니다. 큰 하락의 상당 부분은 그의 말 이전에 나왔고, 시간은 아직 한쪽 손을 들어 주지 않았습니다.", "show_result": True}],
     "skin": "dark-doc",
     "decide": {"situation": "ratio", "pick": "compare", "why": "황의 '시간이 증명한다'에 대한 시장의 답을 두 기준(연초·발언일)으로 — 하나만 쓰면 발언 전 급락이 섞여 한쪽 편처럼 보임(Fable 검수)",
                "intent": "주가가 회사마다 갈렸고, 아직 판정이 안 났다는 판돈을 숫자로 확인", "refs": ["manual/19-market-base.md#10"]}}, 0)

add({"type": "motionboard", "title": "이 영상의 질문",
     "label": "모닝스타 해자 등급 재점검 2026.03 · 세일즈포스 IR 2026.11.10 공지 (12/2 현지 장 마감 뒤, 웹캐스트 오후 5시 ET)",
     "els": {
         "q": {"kind": "text", "x": 960, "y": 250, "text": "AI 시대, 소프트웨어 기업의 해자는 아직 있나?", "size": 66},
         "m": {"kind": "card", "x": 560, "y": 560, "icon": "hourglass", "label": "모닝스타의 답", "value": "남았다도, 사라졌다도 아니다", "w": 560},
         "d": {"kind": "card", "x": 1360, "y": 560, "icon": "calendar", "label": "첫 성적표", "value": "12월 3일 오전 7시", "w": 560},
         "s": {"kind": "text", "x": 1360, "y": 790, "text": "세일즈포스 3분기 실적 (한국 시간)", "size": 32, "color": "muted"}},
     "beats": [
         {"say": "그래서 이 영상의 질문은 하나입니다. AI 시대, 소프트웨어 기업의 해자는 아직 남아 있을까요.", "do": ["q"], "at": {"q": "질문은"}},
         {"say": "결론의 실마리는 투자 리서치 회사 모닝스타가 올해 3월 내놓은 판단에 있습니다. 그 답은 '남았다'도 '사라졌다'도 아니었습니다. 그 답이 무엇이었는지가 이 영상의 뼈대입니다.", "do": ["m"], "at": {"m": "모닝스타"}},
         {"say": "그리고 그 답을 숫자로 처음 확인할 날이 있습니다. 한국 시간 12월 3일 아침 7시, 세일즈포스의 3분기 실적입니다.", "do": ["d", "s"], "at": {"d": "12월 3일"}}],
     "decide": {"situation": "explain", "pick": "motionboard", "why": "기 = 질문 한 줄을 가장 크게 + 판돈(조건·날짜 카드 둘) (19 §4)",
                "intent": "끝까지 들고 갈 질문 하나, 결론 먼저(모닝스타), 판가름 날짜", "refs": ["manual/19-market-base.md#4", "manual/09-market-daily.md#5-00"]}}, 0)

# ───────────── 승 1 — 해자는 어디에 있었나 ─────────────
add({"type": "chapter", "num": "1", "title": "소프트웨어의 해자는 어디에 있었나", "icon": "shield", "look": "photo", "bg": "photo", "bg_src": "benioff_end",
     "beats": [{"say": "먼저, 소프트웨어 회사의 해자가 원래 어디에 있었는지부터 보겠습니다."}]}, 1)

add({"type": "bite", "_new": True, "insight": True, "who": "마크 베니오프", "role": MB_ROLE,
     "label": OPN + "드림포스 2026 기조연설 (2026.09.15 현지) · 입장: 낙관(자사) — 방어하는 쪽의 숫자",
     "clip": {"src": "benioff_end", "lang": "en", "cuts": [
         {"find": "In our second quarter, we just delivered 46.4 billion in revenue guidance, delivered another billion dollars in free cash flow, 14% CRPO growth.", "ko": "2분기에 연 매출 가이던스 464억 달러, 잉여현금흐름 10억 달러 추가, 계약 잔고 14% 성장을 냈습니다."},
         {"find": "Our lowest customer attrition ever, our longest customer contracts ever.", "ko": "고객 이탈은 역대 최저, 고객 계약 기간은 역대 최장입니다."}]},
     "beats": [{"say": "소프트웨어 회사가 스스로 내세우는 숫자부터 듣겠습니다. 세일즈포스의 마크 베니오프 CEO, 올해 9월 자기 회사 행사 무대입니다."}],
     "decide": {"situation": "said", "pick": "bite", "why": "1장 첫 문단의 근거 — 해자(고객이 떠나지 않고 길게 계약한다)를 당사자 원본으로 먼저, 세 겹 설명은 그 뒤 (README §2-7-1, 12-01 사용자)",
                "intent": "'해자'가 말이 아니라 실제 숫자(이탈 최저·계약 최장)로 먼저 들린다", "refs": ["manual/README.md#2-7-1"]},
     "_over": [("quote", "원본 영상이 있어 본인 목소리로 — 글 카드는 원본이 없을 때만 (README §2-7-1 근거 우선순위)"),
               ("compare", "숫자 표보다 당사자 발언이 더 구체적이고 지루하지 않음 — 발언이 먼저, 표는 3장에서")]}, 1)

add({"type": "motionboard", "title": "업무용 소프트웨어의 해자 — 세 겹",
     "label": "해설 · SaaS(서비스형 소프트웨어) 회사의 일반적인 수익 구조",
     "els": {
         "a": {"kind": "card", "x": 380, "y": 360, "icon": "users", "label": "① 좌석", "value": "직원 수 × 월 요금", "w": 470},
         "b": {"kind": "card", "x": 960, "y": 360, "icon": "database", "label": "② 데이터", "value": "고객 기록이 안에", "w": 470},
         "c": {"kind": "card", "x": 1540, "y": 360, "icon": "monitor", "label": "③ 습관", "value": "일이 화면에 굳음", "w": 470},
         "e": {"kind": "text", "x": 960, "y": 700, "text": "→ 바꾸려면 비싸다 = 전환 비용", "size": 54}},
     "beats": [
         {"say": "고객이 역대 가장 적게 떠나고, 가장 길게 계약한다. 회사 말대로라면 이것이 해자가 일하는 모습입니다. 해자는 성 둘레에 판 물길이고, 투자에서는 경쟁자가 쉽게 넘어와 빼앗지 못하는 이익의 울타리를 말합니다."},
         {"say": "업무용 소프트웨어 회사의 울타리는 세 겹이었습니다. 첫째, 직원 한 명마다 매달 요금을 받는 좌석. 고객 회사가 커지면 직원이 늘고, 좌석도 따라 늘었습니다.", "do": ["a"], "at": {"a": "첫째"}},
         {"say": "둘째, 고객 기록과 거래 내역 같은 데이터가 그 소프트웨어 안에 쌓입니다. 셋째, 직원들이 날마다 그 화면으로 일하면서, 일하는 방식이 화면에 굳습니다.", "do": ["b", "c"], "at": {"b": "둘째", "c": "셋째"}},
         {"say": "그래서 한 번 들인 소프트웨어를 바꾸려면 데이터를 옮기고 직원을 다시 가르쳐야 했습니다. 이 바꾸는 비용, 전환 비용이 소프트웨어의 해자였습니다.", "do": ["e"], "at": {"e": "전환 비용"}}],
     "decide": {"situation": "explain", "pick": "motionboard", "why": "원리 장(이해시키기) — 세 겹을 한 무대에 두고, 뒤 장에서 같은 무대가 다시 돌아와 어느 겹이 깨지나를 보여 줌",
                "intent": "'해자'를 처음 듣는 시청자도 무엇이 깨질 수 있는지 셀 수 있게 된다", "refs": ["manual/19-market-base.md#3", "manual/09-market-daily.md#5-1"]}}, 1)

add({"type": "compare", "_new": True, "title": "같은 소프트웨어, 정반대로 갈린 올해 주가 — 연초 → 11월 27일",
     "label": "야후 파이낸스 종가 2025.12.31 → 2026.11.27 · 데이터독 3분기 실적(2026.11.04) · 데이터브릭스 보도자료(2026.08.13, 비상장) · 주가에는 금리·성장 기대 등 다른 이유도 섞임",
     "cols": ["돈 받는 방식", "올해 주가"], "row_h": 118,
     "rows": [{"label": "어도비", "a": "사람마다 구독", "b": "−32.9%"},
              {"label": "서비스나우", "a": "사람 수(좌석)", "b": "−39.4%"},
              {"label": "세일즈포스", "a": "사람 수(좌석)", "b": "−25.2%"},
              {"label": "데이터독", "a": "지켜본 양", "b": "+21.9%"},
              {"label": "크라우드스트라이크", "a": "지키는 기기 수(구독)", "b": "+85.3%"}],
     "beats": [
         {"say": "그런데 같은 소프트웨어 회사인데도, 올해 주가는 정반대로 갈렸습니다. 앞에서 본 어도비, 서비스나우, 세일즈포스는 25에서 39% 내렸습니다.", "upto": 3},
         {"say": "반대로 데이터독은 22%, 보안 회사 크라우드스트라이크는 85% 올랐습니다. 비상장 데이터브릭스는 8월에 연 매출 규모 70억 달러, 1년 전보다 80% 넘게 늘었다고 밝혔습니다.", "upto": 5},
         {"say": "다만 데이터독처럼 쓴 만큼 받는 방식은 줄 때도 바로 줍니다. 데이터독은 3분기 매출이 35% 늘었지만, 가장 큰 고객이 사용량을 줄인 것으로 전해졌습니다. 그리고 주가에는 금리나 성장 기대 같은 다른 이유도 섞여 있습니다.", "show_result": True}],
     "skin": "dark-doc",
     "decide": {"situation": "ratio", "pick": "compare", "why": "1장 둘째 문단의 근거 — 같은 소프트웨어인데 주가가 정반대로 갈렸다는 숫자를 먼저, 왜 갈렸나(세 칸)는 그 뒤 설명 (README §2-7-1)",
                "intent": "좌석으로 받는 칸은 깎이고, 쓴 만큼 받는 칸은 올랐다는 갈림을 숫자로 확인 — 반대 근거(데이터독 큰 고객)도 함께",
                "refs": ["manual/19-market-base.md#10", "01_research/factsheet.md"]},
     "_over": [("journey", "edit-plan 1순위. 어디서 어디로의 이동이 아니라 다섯 회사의 돈 받는 방식·주가 비교라 표"),
               ("bars", "하락·상승이 섞여 음수 막대가 되고, '돈 받는 방식' 열을 막대에 담을 수 없음"),
               ("bignum", "숫자 하나로는 칸 사이의 갈림이 안 보임")]}, 1)

# 2판(12-01 사용자): 소프트웨어는 한 종류가 아니다 — 결과물 도구 / 기록·절차 / 운영·데이터 바탕
add({"type": "motionboard", "_new": True, "title": "이 영상의 회사들을 읽는 틀 — 세 칸",
     "label": "해설 · 애플리케이션 / 인프라(GICS 애플리케이션·시스템 소프트웨어, 분석가의 인프라 구분) 위에, 애플리케이션을 이 영상이 둘로 나눔(공식 분류 아님) · ② 는 무어(2011)의 '기록 시스템' · ③ 데이터독(관측)·데이터브릭스(데이터)·크라우드스트라이크(보안) · 크라우드스트라이크 '에이전트 신원 보호' 상품 발표 2026.09",
     "els": {
         "a": {"kind": "card", "x": 380, "y": 330, "icon": "file-text", "label": "① 앱: 결과물", "value": "어도비", "w": 500},
         "b": {"kind": "card", "x": 960, "y": 330, "icon": "clipboard-list", "label": "② 앱: 기록·절차", "value": "세일즈포스·서비스나우", "w": 560},
         "c": {"kind": "card", "x": 1540, "y": 330, "icon": "server", "label": "③ 인프라", "value": "데이터독·크라우드스트라이크", "w": 540},
         "ta": {"kind": "text", "x": 380, "y": 520, "text": "결과물은 파일로 떠난다", "size": 32, "color": "muted"},
         "tb": {"kind": "text", "x": 960, "y": 520, "text": "바꾸려면 일하는 방식을 통째로", "size": 32, "color": "muted"},
         "tc": {"kind": "text", "x": 1540, "y": 520, "text": "에이전트도 지킬 대상 (보안 회사 주장)", "size": 32, "color": "muted"},
         "e": {"kind": "text", "x": 960, "y": 760, "text": "앞의 세 겹 = 주로 ② 의 이야기", "size": 48}},
     "beats": [
         {"say": "왜 갈렸는지 읽는 틀을 하나 놓아 보겠습니다. 소프트웨어는 흔히 일을 직접 처리하는 애플리케이션과, 그 아래를 받치는 인프라로 나눕니다. 이 영상은 애플리케이션을 다시 둘로 나눠, 앞의 다섯 회사를 세 칸으로 봅니다. 업종 전용이나 결제로 버는 소프트웨어는 이 틀 밖에 있습니다."},
         {"say": "첫째 칸은 결과물을 만드는 도구입니다. 어도비의 포토샵처럼 한 사람이 그림이나 문서를 만들 때 쓰고, 결과물은 파일로 떠납니다.", "do": ["a", "ta"], "at": {"a": "첫째 칸", "ta": "파일로"}},
         {"say": "둘째 칸은 기록과 절차, 흔히 기록 시스템이라고 부르는 자리입니다. 세일즈포스나 서비스나우처럼 고객과 계약, 승인 내역이 몇 년씩 쌓이는 회사의 공용 장부라, 바꾸려면 일하는 방식을 통째로 옮겨야 합니다.", "do": ["b", "tb"], "at": {"b": "둘째 칸", "tb": "통째로"}},
         {"say": "셋째 칸은 인프라, 운영과 데이터와 보안의 바탕입니다. 데이터독은 서버와 앱을 지켜보고, 크라우드스트라이크 같은 보안 회사는 기기와 계정을 지킵니다. 크라우드스트라이크는 AI 에이전트도 지켜야 할 새 계정이라며 9월에 상품을 내놨습니다.", "do": ["c", "tc"], "at": {"c": "셋째 칸", "tc": "에이전트도"}},
         {"say": "앞의 표에서 내린 회사는 애플리케이션, 오른 회사는 인프라 쪽입니다. 다만 칸만으로 다 설명되지는 않습니다. 그리고 앞에서 본 세 겹의 해자는 주로 둘째 칸의 이야기입니다.", "do": [{"hi": "b"}, "e"], "at": {"e": "둘째 칸"}}],
     "decide": {"situation": "explain", "pick": "motionboard", "why": "앞 표(근거: 주가가 정반대로 갈림)가 남긴 '왜?'에 답하는 설명 — 세 칸을 한 무대에 나란히 (README §2-7-1)",
                "intent": "어도비와 세일즈포스가 왜 같은 '소프트웨어'인데 다르게 흔들리는지, 처음 듣는 시청자가 칸으로 구분할 수 있게",
                "refs": ["manual/19-market-base.md#3", "01_research/factsheet.md"]},
     "_over": [("journey", "edit-plan 1순위. 이동이 아니라 세 칸을 나란히 놓는 구분이라 지도·경로가 맞지 않음"),
               ("checklist", "세 칸은 같은 무게로 나란히 비교해야 해서 위아래 목록보다 좌우 세 카드"),
               ("compare", "아직 숫자가 없는 정의 단계 — 숫자 표는 공격 장 끝(#12)에서")]}, 1)

# ───────────── 승 2 — 공격 ─────────────
add({"type": "chapter", "num": "2", "title": "공격 — 규칙이 AI 층으로 가면", "icon": "bot", "look": "photo", "bg": "photo", "bg_src": "nadella_collapse",
     "beats": [{"say": "그렇다면 나델라의 말은 이 세 겹 가운데 어디를 겨눈 걸까요."}]}, 2)

add({"type": "motionboard", "title": "나델라의 사슬 — 어느 겹이 깨지나",
     "label": "해석 · 나델라 BG2 발언(2024.12.12)을 고리로 나눔 · 💬 어느 겹이 깨지는지는 가설",
     "els": {
         "a": {"kind": "card", "x": 380, "y": 300, "icon": "users", "label": "① 좌석", "w": 440},
         "b": {"kind": "card", "x": 960, "y": 300, "icon": "database", "label": "② 데이터", "w": 440},
         "c": {"kind": "card", "x": 1540, "y": 300, "icon": "monitor", "label": "③ 습관", "w": 440},
         "g": {"kind": "card", "x": 960, "y": 640, "icon": "bot", "label": "AI 층 (에이전트)", "value": "규칙이 여기로", "w": 520},
         "x1": {"kind": "arrow", "from": "g", "to": "a"},
         "x3": {"kind": "arrow", "from": "g", "to": "c"},
         "k": {"kind": "text", "x": 960, "y": 860, "text": "남는 것은 ② 데이터 — 나델라: 뒤쪽도 갈아 끼울 것", "size": 38, "color": "red"}},
     "beats": [
         {"say": "앞에서 들은 나델라의 말을 사슬로 놓으면 이렇습니다. 업무 앱은 결국 데이터를 넣고 읽고 고치는 창고에, 업무 규칙을 얹은 것이다. 그런데 그 규칙이 AI, 곧 사람 대신 일을 처리하는 에이전트 쪽으로 옮겨 간다.", "do": ["a", "b", "c", "g"], "at": {"g": "에이전트"}},
         {"say": "이 말을 세 겹에 대 보면 이렇습니다. 에이전트가 일을 하면 사람이 화면에 들어오지 않습니다. 좌석이 줄고, 화면에 굳은 습관도 의미가 약해집니다. 첫째와 셋째 겹이 흔들리는 겁니다.", "do": ["x1", {"swap": "a", "text": "① 좌석 — 흔들림"}, "x3", {"swap": "c", "text": "③ 습관 — 흔들림"}], "at": {"x1": "좌석이", "x3": "습관도"}},
         {"say": "남는 건 둘째, 데이터입니다. 그런데 나델라는 거기서 멈추지 않았습니다. 규칙이 다 AI 쪽에 있으면, 데이터가 담긴 뒤쪽 창고마저 갈아 끼우기 시작할 거라고 했습니다.", "do": [{"hi": "b"}, "k"], "at": {"k": "갈아 끼우기"}}],
     "decide": {"situation": "explain", "pick": "motionboard", "why": "1장 세 겹 무대가 그대로 돌아와 공격이 어느 겹을 치는지 — 대사의 동사(옮겨 간다·깨진다·남는다)를 화살표·흐림·강조가 연기",
                "intent": "공격 논리가 '좌석·습관'을 치고 '데이터'만 남긴다는 것을 눈으로", "refs": ["manual/19-market-base.md#3"],
                "differs": "1장은 세 겹을 세우는 원리, 여기는 같은 무대 위에서 AI 층이 두 겹을 깨는 동작"}}, 2)

add({"type": "checklist", "title": "모닝스타 3월 해자 재점검 — 132곳",
     "label": "모닝스타 'What AI Means for Software Companies' Moats'· 적정 주가(어도비 560→380·서비스나우 200→165·세일즈포스 300→280) · 2026 상반기 해자 상향(크라우드스트라이크·클라우드플레어) ·'Downgrading Ratings for Six Wide-Moat Software Companies' (2026.03) · 하향 수는 발표 시점에 따라 37~40",
     "x": 150, "text_w": 1150, "skin": "dark-doc",
     "rows": [{"label": "해자 등급 하향 약 40곳", "state": "warn", "t": "40곳"},
              {"label": "넓은 → 좁은 해자: 세일즈포스·서비스나우·어도비 등 6곳", "state": "warn", "t": "여섯"},
              {"label": "피해 가장 큰 곳: 좌석 요금·단순 업무 자동화", "state": "no", "t": "좌석 요금"},
              {"label": "가장 덜 깎인 곳: 네트워크 효과", "state": "ok", "t": "네트워크 효과"}],
     "beats": [
         {"say": "이 걱정을 등급으로 점검한 곳이 모닝스타입니다. 3월, 소프트웨어와 서비스, 데이터 회사 132곳의 해자 등급을 다시 매겼고, 약 40곳을 낮췄습니다. 그중 여섯 곳은 넓은 해자에서 좁은 해자로 내렸는데, 세일즈포스와 서비스나우, 어도비가 들어 있습니다.", "upto": 2},
         {"say": "가장 크게 깎인 곳은 사람 수만큼 좌석 요금을 받거나, 단순한 업무를 자동화해 주던 회사들이었습니다. 앞에서 본 첫째 겹, 좌석과 같은 자리입니다.", "upto": 3},
         {"say": "반대로 가장 덜 깎인 곳은 쓰는 사람이 많을수록 가치가 커지는 네트워크 효과를 가진 회사들이었습니다. 넓은 해자로 남은 회사의 절반이 이쪽이었습니다.", "upto": 4},
         {"say": "반대로 보안 회사 크라우드스트라이크의 해자 등급은 오히려 올렸습니다."}],
     "decide": {"situation": "say-vs-do", "pick": "checklist", "why": "제3의 기관이 공격 논리를 실제 등급으로 점검한 결과 — 원문 숫자를 한 줄씩",
                "intent": "공격 쪽 주장이 등급 하향으로 확인된 자리(좌석)와 버틴 자리(네트워크)를 구분", "refs": ["manual/19-market-base.md#1-1"]}}, 2)

# ───────────── 승 3 — 방어 ─────────────
add({"type": "chapter", "num": "3", "title": "방어 — AI 는 도구를 쓴다", "icon": "wrench", "look": "photo", "bg": "photo", "bg_src": "jensen_tools",
     "beats": [{"say": "그럼 젠슨 황은 무엇을 근거로 가장 비논리적이라고 했을까요. 그는 이렇게 설명합니다."}]}, 3)

add({"type": "bite", "insight": True, "who": "젠슨 황", "role": JH_ROLE,
     "label": OPN + "시스코 AI 서밋 (2026.02.03 현지) · 입장: 낙관 — AI 는 도구를 새로 만들지 않고 쓴다",
     "clip": {"src": "jensen_tools", "lang": "en", "cuts": [
         {"find": "If you were a humanoid robot, would you use a screwdriver or invent a new screwdriver?", "ko": "당신이 사람 모양 로봇이라면, 드라이버를 쓰겠습니까, 새 드라이버를 발명하겠습니까?"},
         {"find": "Would you use a hammer or invent a new hammer? Would you use a chainsaw or invent a new chainsaw?", "ko": "망치를 쓰겠습니까, 새 망치를 발명하겠습니까? 전기톱을 쓰겠습니까, 새 전기톱을 발명하겠습니까?"},
         {"find": "would you use tools or reinvent tools? The answer obviously is to use tools.", "ko": "도구를 쓰겠습니까, 도구를 다시 만들겠습니까? 답은 당연히 도구를 쓰는 겁니다."},
         {"find": "If you were an artificial general intelligence, would you use the tools like ServiceNow and SAP and Cadence and Synopsys, or would you reinvent a calculator?", "ko": "당신이 범용 인공지능이라면, 서비스나우나 SAP, 케이던스, 시놉시스 같은 도구를 쓰겠습니까, 아니면 계산기를 다시 발명하겠습니까?"},
         {"find": "Of course, you would just use a calculator. That's the reason why the latest breakthroughs in AI is what? Tool use.", "ko": "당연히 그냥 계산기를 쓰겠죠. 그래서 요즘 AI 의 가장 큰 발전이 뭡니까? 도구 사용입니다."}]},
     "beats": [{"say": "들어 보겠습니다."}],
     "decide": {"situation": "said", "pick": "bite", "why": "방어 논리 전체(비유 → 디지털 버전 → 도구 사용)가 한 구간에 — 주장 하나 전체 (README §2-7)",
                "intent": "방어 쪽의 논리를 본인 목소리로 끝까지 듣는다", "refs": ["manual/19-market-base.md#3"]}}, 3)

add({"type": "motionboard", "title": "황의 사슬 — AI 는 손님이 된다",
     "label": "해석 · 젠슨 황 시스코 AI 서밋(2026.02.03) 발언을 고리로 나눔 · 서비스나우 3분기 실적(2026.10) — 고객의 AI 사용량(생산 환경) 전년 대비 13배 넘게 (빌 맥더멋 CEO)",
     "els": {
         "g": {"kind": "card", "x": 400, "y": 330, "icon": "bot", "label": "AI 에이전트", "w": 420},
         "t": {"kind": "card", "x": 1000, "y": 330, "icon": "wrench", "label": "서비스나우·SAP", "value": "도구로 씀", "w": 460},
         "u": {"kind": "card", "x": 1560, "y": 330, "icon": "trending-up", "label": "쓰는 손이 늘면", "value": "사용량 ↑", "w": 420},
         "a1": {"kind": "arrow", "from": "g", "to": "t"},
         "a2": {"kind": "arrow", "from": "t", "to": "u"},
         "n": {"kind": "card", "x": 960, "y": 680, "icon": "repeat", "label": "서비스나우: 고객 AI 사용량", "value": "13배 넘게 (1년)", "w": 640}},
     "beats": [
         {"say": "황의 사슬은 이렇습니다. AI 에이전트는 일을 할 때 이미 있는 도구를 씁니다. 그가 직접 이름을 댄 서비스나우나 SAP 같은 업무 소프트웨어입니다.", "do": ["g", "a1", "t"], "at": {"t": "서비스나우"}},
         {"say": "그렇다면 AI 는 소프트웨어를 없애는 적이 아니라, 소프트웨어를 쓰는 새 손님이 됩니다. 손님이 늘면 도구를 쓰는 양은 늘어납니다.", "do": ["a2", "u"], "at": {"u": "손님이 늘면"}},
         {"say": "실제로 서비스나우의 빌 맥더멋 CEO는 10월 실적 발표에서, 고객들이 실제 업무에 쓰는 AI 사용량이 1년 사이 13배 넘게 늘었다고 밝혔습니다.", "do": ["n"], "at": {"n": "13배"}}],
     "decide": {"situation": "explain", "pick": "motionboard", "why": "황의 비유를 실제 고리(에이전트 → 도구 → 사용량)로 풀고, 회사가 밝힌 사용량 숫자로 받침",
                "intent": "방어 논리가 '손님'이라는 한 단어로 정리되고, 받치는 숫자를 본다", "refs": ["manual/19-market-base.md#3"],
                "differs": "2장 무대는 AI 가 겹을 깨는 그림, 여기는 AI 가 도구를 쓰는 흐름(왼쪽 → 오른쪽)"}}, 3)

add({"type": "compare", "title": "매출은 늘었다 — 최근 분기 (전년 대비)",
     "label": "서비스나우 3분기 보도자료 (2026.10, 7~9월) · 세일즈포스 2분기 보도자료 (2026.08.26 ET, 5~7월) · 이탈은 회사 표현",
     "cols": ["서비스나우", "세일즈포스"],
     "rows": [{"label": "구독 매출", "a": "39.9억 달러 +21%", "b": "108.2억 달러 +12%"},
              {"label": "앞으로 1년 계약 잔고 (cRPO)", "a": "136.5억 +20.5%", "b": "335억 +14%"},
              {"label": "회사가 밝힌 것", "a": "AI 목표 17억", "b": "이탈 역대 최저"}],
     "beats": [
         {"say": "그리고 숫자는 지금까지 방어 쪽입니다. 서비스나우의 7월부터 9월까지 구독 매출은 1년 전보다 21%, 세일즈포스의 5월부터 7월까지 구독 매출은 12% 늘었습니다.", "upto": 1},
         {"say": "앞으로 1년 안에 들어올 계약 잔고도 각각 20%, 14% 늘었습니다. 고객이 떠나기는커녕, 앞으로 쓸 계약을 더 쌓고 있다는 뜻입니다.", "upto": 2},
         {"say": "서비스나우는 올해 AI 계약 목표를 10억 달러에서 17억 달러로 올렸고, 앞에서 들은 베니오프의 이탈 역대 최저도 같은 방향입니다.", "upto": 3}],
     "skin": "dark-doc",
     "decide": {"situation": "ratio", "pick": "compare", "why": "두 회사의 같은 항목을 같은 줄에 — 방어 숫자를 한눈에 (승의 숫자 확인)",
                "intent": "'매출은 늘었다'를 회사 공시 숫자로 확인", "refs": ["manual/19-market-base.md#3"]}}, 3)

# 2판(12-01 사용자): 왜 기록·절차는 바꾸기 어렵나 — 숫자가 아니라 원리·생태 논리로
add({"type": "motionboard", "_new": True, "title": "왜 기록·절차는 바꾸기 어렵나 — 원리",
     "label": "해설 · 모닝스타 소프트웨어 해자 보고서: 소프트웨어 해자의 주된 원천은 전환 비용(한 번 들이면 바꾸기 어렵다), 세일즈포스 해자 = 전환 비용·깔린 고객 기반 · 💬 아래 줄은 가설",
     "els": {
         "a": {"kind": "card", "x": 300, "y": 320, "icon": "clipboard-list", "label": "① 함께 믿는 장부", "value": "다 함께 옮겨야", "w": 400},
         "b": {"kind": "card", "x": 740, "y": 320, "icon": "shield", "label": "② 권한과 책임", "value": "누가 승인했나", "w": 400},
         "c": {"kind": "card", "x": 1180, "y": 320, "icon": "network", "label": "③ 둘레의 생태계", "value": "연결·전문 인력", "w": 400},
         "d": {"kind": "card", "x": 1620, "y": 320, "icon": "scale", "label": "④ 어긋난 손익", "value": "실패하면 멈출 수도", "w": 400},
         "k": {"kind": "text", "x": 960, "y": 620, "text": "에이전트가 건드리는 것: 화면·좌석 — 남는 것: 장부·권한·연결 (가설)", "size": 40, "color": "red"},
         "n": {"kind": "text", "x": 960, "y": 760, "text": "공격 쪽 답 — 나델라: 에이전트가 장부를 넘나들면 장부도 갈아 끼울 수 있다", "size": 32, "color": "muted"}},
     "beats": [
         {"say": "버티는 이유로 방어 쪽이 드는 원리는 넷입니다. 서비스나우 같은 기록·절차 회사의 경우입니다."},
         {"say": "첫째, 함께 믿는 장부입니다. 영업이 적은 계약을 재무가 받아 청구합니다. 여럿이 같은 것을 믿어야 쓸모가 있어서, 한 부서만 따로 바꾸기 어렵습니다.", "do": ["a"], "at": {"a": "첫째"}},
         {"say": "둘째, 권한과 책임입니다. 누가 언제 무엇을 승인했는지가 남아야 감사를 통과합니다.", "do": ["b"], "at": {"b": "둘째"}},
         {"say": "셋째, 둘레의 생태계입니다. 회계와 결제 시스템, 그것을 다루는 전문 인력이 이 장부에 이어져 있어, 바꾸면 그 연결을 모두 다시 이어야 합니다.", "do": ["c"], "at": {"c": "셋째"}},
         {"say": "넷째, 어긋난 손익입니다. 옮겨서 얻는 건 비용을 아끼는 것이지만, 실패하면 청구가 멈출 수 있습니다. 이 넷이 앞에서 본 전환 비용의 속입니다. 모닝스타는 이것을 소프트웨어 해자의 주된 원천으로 봅니다.", "do": ["d"], "at": {"d": "넷째"}},
         {"say": "가설로 보면, 이 넷은 에이전트가 와도 남고, 흔들리는 건 사람이 들어오던 화면과 좌석입니다. 다만 나델라는 에이전트가 장부를 넘나들면 장부끼리도 갈아 끼울 수 있다고 봤습니다.", "do": ["k", "n"], "at": {"k": "가설로", "n": "나델라는"}}],
     "decide": {"situation": "explain", "pick": "motionboard", "why": "매출 표(근거) 뒤의 설명 — 숫자가 버티는 이유를 원리 네 고리로, 끝에 공격 쪽 반론을 같은 무대에 (README §2-7-1)",
                "intent": "'대체되기 어렵다'를 숫자가 아니라 장부·권한·생태계·손익의 원리로 이해 — 그리고 그 원리가 어디서 깨질 수 있는지(나델라)까지",
                "refs": ["manual/19-market-base.md#1-1", "01_research/factsheet.md"]},
     "_over": [("bars", "edit-plan 1순위. 이 장면은 숫자가 아니라 원리 네 고리 — 숫자는 바로 앞 매출 표가 맡음(근거 → 설명)"),
               ("checklist", "네 고리는 상태(통과/경고)가 아니라 원리라서 목록 표시보다 나란한 카드 — 끝에 반론 한 줄을 같은 무대에"),
               ("versus", "versus 는 결에서 한 번만 (19 §4-1) — 여기서는 방어의 원리 설명이 중심, 반론은 한 줄")]}, 3)

add({"type": "motionboard", "title": "중간 점검 — 누구 편인가",
     "label": "가설 · 💬 (주가 야후 파이낸스, 매출 각 사 보도자료)",
     "els": {
         "l": {"kind": "card", "x": 560, "y": 380, "icon": "receipt", "label": "매출·계약·사용량", "value": "방어 쪽", "w": 560},
         "r": {"kind": "card", "x": 1360, "y": 380, "icon": "trending-down", "label": "주가", "value": "공격 쪽", "w": 560},
         "s": {"kind": "card", "x": 960, "y": 700, "icon": "scale", "label": "같은 회사, 다른 답", "w": 520}},
     "beats": [
         {"say": "여기서 이상한 점이 생깁니다. 매출과 계약, 사용량은 황의 편인데, 좌석 요금을 대표하는 이 회사들의 주가는 올해 들어 크게 깎인 채 돌아오지 못했습니다.", "do": ["l", "r"], "at": {"l": "매출과", "r": "주가는"}},
         {"say": "같은 회사를 두고 숫자와 가격이 서로 다른 답을 하고 있는 겁니다. 매출이 늘었는데, 왜 값은 깎였을까요.", "do": ["s"], "at": {"s": "다른 답"}}],
     "decide": {"situation": "explain", "pick": "motionboard", "why": "승 끝의 중간 점검 저울 (19 §4) — 전으로 넘기는 다리 문장",
                "intent": "두 숫자의 어긋남을 의문 하나로 만든다", "refs": ["manual/19-market-base.md#4"]}}, 3)

# ───────────── 전 — 매출은 늘었는데 왜 값은 깎였나 ─────────────
add({"type": "chapter", "num": "4", "title": "매출이 아니라 '기간'이 깎였다", "icon": "hourglass", "look": "photo", "bg": "photo", "bg_src": "jensen_illogical",
     "beats": [{"say": "그 답은 시장이 무엇을 깎았는지에 있습니다."}]}, 4)

add({"type": "bars", "title": "매출 1달러에 매기는 값 — 올해 초 = 100",
     "label": "가설 계산 — 주가 변화(2025.12.31 → 2026.11.27) ÷ 매출 성장(서비스나우 2026년 구독 가이던스 +21%, 세일즈포스 3분기 가이던스 +11~12%) · 회계 기간이 달라 대략 · 투자 권유 아님",
     "unit": "", "emph": 2, "skin": "dark-doc",
     "items": [{"label": "올해 초", "value": 100, "text": "100", "t": "올해 초"},
               {"label": "세일즈포스", "value": 67, "text": "약 67", "t": "3분의 2"},
               {"label": "서비스나우", "value": 50, "text": "약 50", "t": "절반"}],
     "beats": [
         {"say": "여기서부터는 가설입니다. 올해 초를 100으로 두고, 주가가 내린 만큼을 매출이 늘어난 만큼으로 나눠 보면, 시장이 매출 1달러에 매기는 값이 얼마나 바뀌었는지 대략 알 수 있습니다."},
         {"say": "세일즈포스는 약 3분의 2, 서비스나우는 약 절반으로 내려왔습니다. 시장은 매출을 깎은 게 아니라, 같은 매출에 매기는 값을 깎은 겁니다."}],
     "decide": {"situation": "ratio", "pick": "bars", "why": "전 = 가설 계산 막대('가설' 라벨, 19 §4) — 매출↑ 값↓를 한 숫자(배수 변화)로",
                "intent": "깎인 것이 매출이 아니라 '값을 매기는 배수'라는 것을 본다", "refs": ["manual/19-market-base.md#10", "01_research/assumptions.md#A2"]}}, 4)

add({"type": "motionboard", "title": "해자 = 초과이익이 몇 년 가나",
     "label": "모닝스타 2026.03 — 해자 유지 기간 가정 20년 → 10년 · 가설: 해마다 같은 초과이익, 할인율 10% (8%면 약 32%, 12%면 약 24% 줄어듦)",
     "els": {
         "a": {"kind": "card", "x": 520, "y": 320, "icon": "hourglass", "label": "해자 기간 (모닝스타)", "value": "20년 → 10년", "w": 560},
         "b": {"kind": "card", "x": 1400, "y": 320, "icon": "calculator", "label": "그 몫의 값 (가설)", "value": "약 4분의 1 ↓", "w": 520},
         "a1": {"kind": "arrow", "from": "a", "to": "b"},
         "t1": {"kind": "text", "x": 960, "y": 610, "text": "20년치 합 8.51 → 10년치 합 6.14", "size": 46},
         "t2": {"kind": "text", "x": 960, "y": 730, "text": "매출이 아니라 '얼마나 오래'를 깎았다", "size": 52, "color": "red"}},
     "beats": [
         {"say": "모닝스타가 3월에 한 일도 이 방향입니다. 어도비와 서비스나우, 세일즈포스의 적정 주가를 낮추면서, 해자가 버틸 기간을 20년에서 10년으로 줄인 것과 같은 선이라고 설명했습니다.", "do": ["a"], "at": {"a": "20년에서"}},
         {"say": "그게 얼마나 큰지 단순하게 계산해 보겠습니다. 해마다 같은 초과이익을 받는다고 치고, 할인율 10%로 20년 치를 지금 돈으로 더하면 8.51, 10년 치면 6.14입니다.", "do": ["t1"], "at": {"t1": "8.51"}},
         {"say": "해자에서 나오는 값이 4분의 1 남짓, 약 28% 줄어드는 겁니다. 해자 논쟁은 매출표가 아니라 시간표에서 벌어지고 있습니다.", "do": ["a1", "b", "t2"], "at": {"b": "4분의 1", "t2": "시간표"}},
         {"say": "다만 이 계산으로 설명되는 건 4분의 1 남짓이고, 실제 값은 그보다 더 깎였습니다. 기간 말고 다른 이유가 섞여 있을 수 있습니다."},
         {"say": "그렇다면 무엇이 해자를 짧게 만들고 있을까요. 실마리는, 'SaaS 종말'에 가장 크게 반박한 당사자의 말 안에 있습니다."}],
     "decide": {"situation": "explain", "pick": "motionboard", "why": "전의 원리 — '기간'이 값에 미치는 크기를 가정과 함께 한 무대에",
                "intent": "'해자가 짧아졌다'가 왜 매출이 늘어도 값을 깎는지 원리로 이해", "refs": ["01_research/assumptions.md#A1"]}}, 4)

add({"type": "bite", "insight": True, "who": "마크 베니오프", "role": MB_ROLE,
     "label": OPN + "드림포스 2026 기조연설 (2026.09.15 현지) · 입장: 낙관(자사) — 그러나 '사람에게 일을 시키는 소프트웨어'의 끝",
     "clip": {"src": "benioff_end", "lang": "en", "cuts": [
         {"find": "And then we've been hearing all this kind of crazy nonsense about the SaaSpocalypse, especially over the last 6 months. Hasn't it been wild?", "ko": "그리고 특히 지난 6개월 동안 'SaaS 종말'이라는 정신 나간 헛소리를 계속 들어 왔죠. 정말 요란하지 않았습니까?"},
         {"find": "But I think that we realized that SaaSpocalypse is not about the end of software, but it may be about the end of software that makes humans do all the work.", "ko": "그런데 저희가 깨달은 건, SaaS 종말이 소프트웨어의 끝이 아니라, 사람에게 일을 다 시키는 소프트웨어의 끝일지 모른다는 겁니다."},
         {"find": "And I think you're going to see that especially at the show.", "ko": "이번 행사에서 특히 그걸 보시게 될 겁니다."}]},
     "beats": [{"say": "다시 베니오프의 같은 무대입니다. 그는 'SaaS 종말' 이야기를 이렇게 받았습니다."}],
     "decide": {"situation": "said", "pick": "bite", "why": "전 = 확인된 뒤집기 한 번 — 방어하는 당사자가 좌석 모델의 끝을 스스로 말함 (원본이라 확인됨)",
                "intent": "'아, 방어하는 쪽도 좌석은 끝난다고 보는구나' — 진짜 쟁점이 드러남", "refs": ["manual/README.md#2-3-1", "manual/19-market-base.md#4"]}}, 4)

add({"type": "motionboard", "title": "공격도 방어도 같은 자리를 가리킨다",
     "label": "나델라 BG2 (2024.12.12) · 베니오프 드림포스 (2026.09.15) · 세일즈포스 2분기 보도자료 — 에이전트포스 ARR 에 Slackbot·Headless 360 포함(2분기부터 정의 변경) · 💬 아래 줄은 가설",
     "els": {
         "n": {"kind": "card", "x": 520, "y": 300, "icon": "bot", "label": "나델라", "value": "규칙이 AI 층으로", "w": 560},
         "m": {"kind": "card", "x": 1400, "y": 300, "icon": "users", "label": "베니오프", "value": "사람이 일하는 SW 의 끝", "w": 560},
         "c": {"kind": "text", "x": 960, "y": 560, "text": "흔들리는 것: ① 좌석 ③ 습관 — '사람 수만큼 받는 돈'", "size": 44},
         "h": {"kind": "text", "x": 960, "y": 670, "text": "세일즈포스도 '화면 없이 쓰는(Headless)' 상품을 집계에", "size": 38, "color": "muted"},
         "z": {"kind": "text", "x": 960, "y": 800, "text": "해자는 사라지는 게 아니라 옮겨 가는 중 (가설)", "size": 52, "color": "red"}},
     "beats": [
         {"say": "베니오프는 'SaaS 종말'을 헛소리라고 했지만, 끝나는 게 있을 수 있다고는 했습니다. 사람에게 일을 다 시키는 소프트웨어입니다. 나델라가 말한, 규칙이 사람의 화면에서 AI 쪽으로 옮겨 간다는 것과 겹치는 자리입니다.", "do": ["n", "m"], "at": {"m": "있을 수 있다고는"}},
         {"say": "세 겹에 대 보면 두 말은 같은 자리를 가리킵니다. 사람 수만큼 받는 좌석과, 화면에 굳은 습관입니다.", "do": ["c"], "at": {"c": "같은 자리를"}},
         {"say": "세일즈포스 스스로도 2분기부터 AI 매출 집계에, 화면 없이 다른 AI 가 데이터와 기능을 바로 꺼내 쓰는 상품을 넣었습니다.", "do": ["h"], "at": {"h": "화면 없이"}},
         {"say": "그래서 세워 볼 수 있는 가설은 이렇습니다. 해자는 사라지는 게 아니라 옮겨 가는 중이라는 겁니다. 사람의 좌석에서, 데이터와 AI 가 쓴 만큼의 사용량으로. 그리고 시장은 그 이사가 끝날 때까지의 시간을 깎고 있다는 겁니다.", "do": ["z"], "at": {"z": "옮겨 가는"}}],
     "decide": {"situation": "explain", "pick": "motionboard", "why": "전의 결론 — 두 사람의 원문을 한 무대에 놓아 겹치는 자리를 보여 주고, 해석은 해석으로 표시",
                "intent": "논쟁이 '있나 없나'가 아니라 '어디로, 얼마나 오래'라는 것을 가져간다", "refs": ["manual/19-market-base.md#1-1"]}}, 4)

# ───────────── 결 — 남기기 ─────────────
add({"type": "chapter", "num": "5", "title": "갈리는 한 점, 그리고 12월 3일", "icon": "split", "look": "photo", "bg": "photo", "bg_src": "nadella_scramble",
     "beats": [{"say": "그렇다면 나델라는 2년이 지난 지금 무엇이라고 말할까요. 올해 4월 실적 발표에서는, 업무 앱 고객들이 좌석 요금에서 '좌석 더하기 쓴 만큼'으로 옮겨 가는 새 흐름이 보인다고 했습니다. 그리고 11월 19일, 뉴욕타임스 대담에서 쇼핑 중개 회사들이 에이전트 때문에 사업 방식을 바꿔야 한다는 이야기를 하던 중, 그는 이렇게 덧붙였습니다."}]}, 5)

add({"type": "bite", "insight": True, "who": "사티아 나델라", "role": SN_ROLE,
     "label": OPN + "뉴욕타임스 딜북 서밋 대담 (2026.11.19 공개) · 쇼핑·광고 중개 회사 이야기 중 · 입장: 우려 — 사업 모델을 바꿔야 한다",
     "clip": {"src": "nadella_scramble", "lang": "en", "cuts": [
         {"find": "So I think this is going to be interesting. So that's why I think if you're a current aggregator in love,", "ko": "그래서 흥미로울 겁니다. 지금의 중개 회사가 자기 방식에 빠져 있다면,"},
         {"find": "it's kind of, by the way, it's the same thing that's happening in in other categories, right? Which is if you're in love with a particular business model, you have to kind of scramble.", "ko": "그런데 이건 다른 분야에서도 똑같이 벌어지는 일입니다. 특정 사업 모델에 빠져 있다면, 허둥지둥 바꿔야 합니다."}]},
     "beats": [{"say": "들어 보겠습니다."}],
     "decide": {"situation": "said", "pick": "bite", "why": "결 = 처음 사람의 말로 돌아옴 — 2년 뒤 '무너진다'가 '사업 모델을 바꿔야 한다'로",
                "intent": "공격 쪽도 지금은 '없어진다'보다 '바뀐다'에 가깝다는 것을 본인 목소리로", "refs": ["manual/19-market-base.md#4"]}}, 5)

add({"type": "versus", "insight": True, "title": "같은 그림, 갈리는 한 점 — 에이전트 아래에서 소프트웨어가 값을 지키나",
     "label": "나델라: BG2 2024.12.12 (46:49) · 2026.04.29 실적 콜(Microsoft IR 녹취: 좌석 → 좌석+사용량) · 젠슨 황: 시스코 AI 서밋 2026.02.03 (27:56) · 의견이며 사실이 아닙니다 · 둘 다 '에이전트가 기존 소프트웨어 위에서 일한다'는 그림은 같음",
     "even": True, "timed": True,
     "common": "출발점은 같다 — 에이전트가 기존 소프트웨어 위에서 일한다",
     "left": {"value": "앱 층은 무너진다", "then": "못 지키면 → 장부는 갈아 끼울 부품", "label": "나델라 · MS CEO (AI 층·업무 앱 판매)", "when": "BG2 · 2024.12", "icon": "bot"},
     "right": {"value": "도구로 남는다", "then": "지키면 → 쓰이는 양만큼 돈", "label": "황 · 엔비디아 CEO (칩 판매)", "when": "시스코 AI 서밋 · 2026.02", "icon": "wrench"},
     "beats": [
         {"say": "두 말을 나란히 놓으면 출발점은 같습니다. AI 에이전트가 기존 소프트웨어 위에서 일한다는 것입니다. 갈리는 건 그 다음입니다. 나델라는 규칙이 AI 층으로 가면 업무 앱이라는 층은 무너지고, 아래 장부도 갈아 끼울 수 있게 된다고 했습니다. 황은 소프트웨어는 도구라서, AI 가 그 도구를 쓰게 될 뿐이라고 했습니다.", "at": {"common": "출발점은", "left": "나델라는", "right": "황은"}},
         {"question": "갈리는 한 점 — 에이전트 아래에서 소프트웨어가 값을 지키나", "say": "가설로 보면, 갈리는 한 점은 이것입니다. 에이전트가 위에 앉은 뒤에도 아래 소프트웨어가 값을 지키느냐. 지키면 황의 그림대로 쓰이는 양만큼 돈이 늘고, 못 지키면 나델라의 말대로 장부는 갈아 끼울 수 있는 부품이 됩니다.", "at": {"q": "갈리는 한 점은", "rthen": "지키면 황의", "lthen": "못 지키면"}},
         {"say": "두 사람 다 자기 자리가 있습니다. 나델라는 AI 층을 파는 회사의 대표이자, 그 발언을 자기 회사 업무 앱 다이내믹스 이야기로 꺼냈습니다. 황에게 소프트웨어 회사는 칩을 사 주는 고객입니다. 그래서 누가 맞는지는 숫자로 봐야 합니다.", "at": {"lstake": "나델라는", "rstake": "황에게"}}],
     "decide": {"situation": "compare", "pick": "versus", "why": "결의 의견 정리 = 대조되는 두 의견 versus 한 장면 (19 §4-1) — 정면 반대가 아니라 같은 그림 위의 갈리는 한 점으로(대조 진위, 12-01 사용자)",
                "intent": "두 사람이 무엇에 동의하고 어디서 갈리나, 각자의 이해관계를 같은 무게로 가져간다", "refs": ["manual/19-market-base.md#4-1"]}}, 5)

add({"type": "checklist", "title": "12월 3일 오전 7시 (한국) — 세일즈포스에서 볼 것 둘",
     "label": "세일즈포스 IR 2026.11.10 공지 (12/2 수 미국 장 마감 뒤, 웹캐스트 오후 5시 ET) · 가이던스는 2분기 보도자료 (2026.08.26) · 에이전트포스·사용량 요금 매출은 추적표(signal_watch)에서",
     "x": 150, "text_w": 1150, "skin": "dark-doc",
     "rows": [{"label": "매출 114.2억~115억 달러 (+11~12%) — 안인가 위인가", "state": "warn", "t": "114억"},
              {"label": "계약 잔고 cRPO +14% 를 지켰나", "state": "warn", "t": "14%"}],
     "beats": [
         {"say": "그 첫 숫자가 한국 시간 12월 3일 아침 7시, 세일즈포스 3분기 실적입니다. 볼 것은 둘입니다. 첫째, 매출이 회사 전망 114억에서 115억 달러 안에 들었나, 넘었나. 이 가운데 4%포인트 남짓은 인수한 인포매티카의 몫입니다.", "upto": 1},
         {"say": "둘째, 앞으로 1년 계약 잔고가 14% 성장을 지켰나. 고객이 갱신을 미루거나 줄이기 시작하면, 이 숫자에 먼저 나타날 수 있습니다. 좌석에서 쓴 만큼으로의 이사는 에이전트포스 매출로 함께 보면 됩니다. 다만 2분기부터 집계 기준이 넓어졌습니다.", "upto": 2}],
     "decide": {"situation": "say-vs-do", "pick": "checklist", "why": "결-3 판가름 — 날짜·숫자 기준선이 있는 줄 둘만 (README §2-9 ⑥ 끝은 목록이 아니라 정리로)",
                "intent": "12월 3일 아침 무엇을 보면 되는지 두 줄로 가져간다", "refs": ["manual/19-market-base.md#4", "manual/README.md"]}}, 5)

add({"type": "checklist", "title": "이 가설이 틀릴 수 있는 경우 둘",
     "label": "가설 · 💬 이 가설에 대한 반례 · 서비스나우 3분기 실적(AI 사용량 13배) · 맥킨지 'The state of AI in 2026'(2026.08, 응답자 1,719명, 2026.05~06)",
     "x": 150, "text_w": 1150, "skin": "dark-doc",
     "rows": [{"label": "AI 사용량이 좌석보다 빨리 커지면 — 기간을 너무 깎은 것", "state": "ok", "t": "사용량"},
              {"label": "고객이 사지 않고 직접 만들면 — 맥킨지: 32% 가 구매를 접음", "state": "no", "t": "32%"}],
     "beats": [
         {"say": "이 가설이 틀릴 수 있는 길도 양쪽으로 하나씩 있습니다. 하나, 황의 그림대로 AI 사용량이 좌석이 줄어드는 것보다 훨씬 빨리 커진다면, 시장이 기간을 너무 깎은 겁니다.", "upto": 1},
         {"say": "다른 하나는 반대쪽입니다. 맥킨지가 올해 5월부터 6월까지 1,719명에게 물었더니, 응답자의 32%가 에이전트 코딩 도구로 직접 만들 수 있어서 소프트웨어나 기능을 하나 이상 사지 않기로 했다고 답했습니다. 이 흐름이 고객 기록을 쌓는 장부까지 번지면, 남은 겹인 데이터의 해자도 약해집니다.", "upto": 2}],
     "decide": {"situation": "say-vs-do", "pick": "checklist", "why": "결의 약점 — 가설이 양쪽으로 틀리는 길을 같은 무게로 하나씩 (19 §1-1, README §2-9)",
                "intent": "가설을 가설로, 반대 방향의 위험도 함께 가져간다", "refs": ["manual/19-market-base.md#1-1"]}}, 5)

add({"type": "outro", "title": "해자는 남았다 — 좌석에서 옮겨 가는 중 (가설)", "sub": "출처는 설명란에 · 투자 권유가 아닙니다", "dark": True,
     "beats": [
         {"say": "처음으로 돌아가 보겠습니다. 젠슨 황은 시간이 증명할 거라고 했습니다. 열 달이 지난 지금, 시간은 절반쯤 답했습니다. 매출은 그의 편이었고, 주가는 칸마다 갈렸습니다."},
         {"say": "AI 시대, 소프트웨어의 해자는 남았을까요. 지금까지의 숫자로 세운 가설은 이렇습니다. 남아 있지만, 사람의 좌석에서 데이터와 쓴 만큼의 사용량으로 옮겨 가는 중이고, 시장은 그 이사가 끝날 때까지의 시간을 깎고 있다는 겁니다."},
         {"say": "그렇다면 내 소프트웨어 주식이 세 칸 가운데 어디에 서 있는지 짚어 보고, 둘째 칸의 첫 숫자는 12월 3일 아침에 확인해 볼 때가 아닐까요."}]}, 6)

# ── 버린 대안 (decide.over) — 장면마다 대사에서 판단 (05 §0-9, edit-plan 1순위가 다르면 그 이유) ──
BITE_OVER = [("quote", "원본 영상이 있어 본인 목소리로 — 글 카드는 원본이 없을 때만 (interview-first-long-bites)"),
             ("card_type", "카드로 줄이면 그 사람이 어떤 논리로 말하는지 안 보임"),
             ("motionboard", "설명 무대가 먼저 오면 내레이션이 주장을 대신 요약하게 됨 — 발언 → 의문 → 설명 순서 (19 §3-1)")]
OVER = {
 1: BITE_OVER,
 2: [("newspapers", "edit-plan 1순위. 블룸버그 기사는 유료 원문이라 화면 캡처를 쓰지 않음 — 이 박자의 동사는 '내놓았다 → 팔았다'(원인 → 결과)라 화살표 무대"),
     ("bignum", "급락 폭 숫자 하나는 #4 표에서 — 여기서는 무엇이 무엇을 불렀나가 핵심")],
 3: BITE_OVER,
 4: [("bignum", "edit-plan 1순위. 숫자 하나로는 두 기준(연초·발언일)과 회사별 갈림이 안 보임 — 갈렸다는 것 자체가 이 장면의 말"),
     ("bars", "하락·상승이 섞여 음수 막대가 되고, 두 기준을 한 막대에 못 담음")],
 5: [("bars", "edit-plan 1순위. 이 박자는 숫자 비교가 아니라 질문 한 줄 + 판돈 카드 둘 (19 §4 기)"),
     ("kinetic", "큰 글자가 튀어나오는 연출은 쓰지 않음 (11-27 사용자)")],
 7: [("bite", "edit-plan 1순위. 해자 원리는 누구의 발언이 아니라 해설 — 원본으로 대신할 사람의 말이 없음"),
     ("checklist", "세 겹을 목록으로 두면 다음 장에서 '같은 자리가 깨지는' 무대로 돌아올 수 없음")],
 9: [("journey", "edit-plan 1순위('경로' 상황). 지도 위 이동이 아니라 개념의 층(AI 층 → 세 겹)이라 지도는 맞지 않음"),
     ("map_causal", "인과 지도는 고리가 여럿일 때 — 여기는 #7 세 겹 무대가 그대로 돌아와 두 겹이 흐려지는 동작 하나")],
 10: [("journey", "edit-plan 1순위. 기관 보고서의 숫자 네 줄이라 이동 연출이 아님"),
      ("bars", "하향 수·회사 이름·피해 종류·버틴 종류가 섞여 같은 단위 막대가 안 됨 — 한 줄씩 상태(warn/no/ok)로")],
 12: BITE_OVER + [("bars", "edit-plan 1순위. 이 박자는 황 본인의 논리(도구 비유)를 듣는 자리 — 숫자 막대가 아니라 원본 발언(README §2-7-1 근거 우선순위)")],
 13: [("bars", "edit-plan 1순위. 이 장면의 말은 흐름(에이전트 → 도구 → 사용량)이고 숫자는 13배 하나뿐"),
      ("bignum", "13배 하나로는 '손님'이라는 고리가 안 보임 — 흐름 끝에 카드로")],
 14: [("bignum", "edit-plan 1순위. 두 회사 × 세 항목이라 숫자 하나로 줄일 수 없음"),
      ("bars", "회사마다 기간(7~9월 / 5~7월)과 단위가 달라 같은 막대에 세우면 비교가 틀어짐 — 표로")],
 15: [("bars", "edit-plan 1순위. 여기서는 새 숫자 없이 앞의 두 답(숫자 vs 가격)을 저울처럼 맞대는 다리 장면"),
      ("versus", "versus 는 결에서 두 사람의 결론에 한 번만 (19 §4-1) — 여기서 쓰면 결의 대비가 흐려짐")],
 17: [("compare", "#4·#14 는 원래 숫자를 보여 주는 표였고, 여기는 이 채널의 가설 계산 하나(100 → 67 → 50)를 크기로 느끼게 하는 자리 — 막대"),
      ("bignum", "'절반' 하나로는 세일즈포스와의 차이·기준 100 이 안 보임")],
 18: [("bars", "edit-plan 1순위. 8.51 → 6.14 두 숫자는 계산 과정의 일부 — 기간(20 → 10) → 값(4분의 1) 화살표가 원리"),
      ("share", "전체 중 몫이 아니라 두 기간의 합 비교라 몫 막대는 맞지 않음")],
 19: BITE_OVER,
 20: [("journey", "edit-plan 1순위. 이동이 아니라 두 사람의 말이 겹치는 자리를 한 무대에 두는 장면"),
      ("versus", "여기서는 대립이 아니라 겹침 — versus 는 #23 에서 갈리는 고리에")],
 22: BITE_OVER,
 23: [("map_causal", "edit-plan 1순위. 결에서 의견을 정리할 때는 대조되는 두 의견 versus 한 장면 (19 §4-1, 사용자 11-30)"),
      ("motionboard", "두 결론을 같은 무게·같은 틀로 놓는 데는 좌우 고정 틀이 맞음")],
 24: [("bars", "edit-plan 1순위. 아직 나오지 않은 숫자 넷이라 막대로 세울 값이 없음 — 볼 것 목록"),
      ("calendar", "날짜는 하나(12/3)라 달력 장면보다 체크리스트 머리에 날짜")],
 25: [("kb", "edit-plan 1순위(사진 켄 번스). 틀릴 경우는 조건 넷이라 한 장 사진이 맞지 않음"),
      ("motionboard", "같은 무게의 조건 넷을 한 줄씩 — 목록이 맞음")],
 26: [("bars", "회사마다 두 칸 몫이 공개되지 않아 숫자 막대를 그릴 수 없음 — 시청자가 자기 종목에 대 볼 틀"),
      ("checklist", "두 칸의 대비가 핵심이라 좌우 카드")],
}
DIFFERS = {17: "#4·#14 는 공시·종가 원래 숫자 표, 여기는 이 채널 가설 계산 하나를 크기로 — 같은 '비율' 상황이지만 숫자의 성격(사실 vs 가설)이 달라 막대"}
EXTRA_OVER = {19: [('bite', '원본 발언은 앞 장면이 맡았고, 여기는 그 근거를 받아 정리·설명하는 자리(README §2-7-1 근거 → 설명)')], 21: [('map_causal', '이 장면의 말(동사)에 고른 장면이 더 맞음')], 23: [('map_causal', '이 장면의 말(동사)에 고른 장면이 더 맞음')], 24: [('bars', '이 장면의 말은 숫자 비교가 아니라 원리·관계 — 숫자는 앞뒤 표·막대가 맡음')], 26: [('bars', '이 장면의 말은 숫자 비교가 아니라 원리·관계 — 숫자는 앞뒤 표·막대가 맡음')], 27: [('bite', '원본 발언은 앞 장면이 맡았고, 여기는 그 근거를 받아 정리·설명하는 자리(README §2-7-1 근거 → 설명)')]}
for sc in scenes:
    dc = sc.get("decide")
    if not dc:
        continue
    old = sc.pop("_old", None)
    dc["over"] = [{"id": a, "why_not": w} for a, w in (OVER.get(old, []) if old else sc.pop("_over", []))]
    dc["refs"] = ["projects/20261130-market-deep-ai-moat/" + r.split("#")[0] if r.startswith("01_research") else r for r in dc.get("refs", [])]
    for a_, w_ in EXTRA_OVER.get(sc["id"], []):
        if a_ not in [o["id"] for o in dc["over"]]:
            dc["over"].append({"id": a_, "why_not": "edit-plan 1순위. " + w_})
    if old in DIFFERS:
        dc["differs"] = DIFFERS[old]

spec = {
    "asof": "2026년 11월 30일",
    "opinion_tag": False,
    "title": "AI 에이전트 시대, 소프트웨어 해자는 남았나 — 젠슨 황과 나델라가 갈리는 한 지점",
    "brand": "market",
    "zoom": "off",
    "core_message": "AI 가 업무 소프트웨어를 대체하나를 두고 나델라는 '업무 앱은 에이전트 시대에 무너진다', 젠슨 황은 '가장 비논리적'이라 했다. 열 달 뒤 서비스나우·어도비·세일즈포스 주가는 25~39% 내렸지만 매출은 11~21% 늘었다 — 시장은 매출이 아니라 해자의 기간을 깎았고(모닝스타 20년 → 10년), 방어하는 베니오프도 '사람에게 일을 시키는 소프트웨어의 끝'을 인정했다. 해자는 사람의 좌석에서 데이터·사용량으로 옮겨 가는 중이고, 12월 3일 세일즈포스 실적이 첫 판가름이다.",
    "question": "AI 시대, 소프트웨어 기업의 해자는 아직 남아 있나 — 내 소프트웨어 주식은 무엇을 보면 되나?",
    "logic": [
        "여는 장면: 젠슨 황 '가장 비논리적'(원본, 2026.02.03) → 그 주에 무슨 일(앤트로픽 도구 → 급락) → 나델라 '업무 앱은 무너진다'(원본, 2024.12) → 열 달 뒤 주가 → 질문 + 결론 먼저(모닝스타: 남았지만 짧아졌다) + 12/3",
        "1) 해자의 세 겹: 좌석·데이터·습관 = 전환 비용",
        "2) 공격: 나델라의 사슬 — 규칙이 AI 층으로 → 좌석·습관이 깨지고 데이터만 남음 → 모닝스타 132곳 재점검(좌석 요금 피해 큼, 네트워크 효과 버팀)",
        "3) 방어: 황 '도구를 쓴다'(원본) → AI 는 손님, 서비스나우 사용량 13배 → 매출·계약 잔고 증가 → 중간 점검: 숫자는 방어, 주가는 공격",
        "4) 전: 매출 1달러의 값이 절반~3분의 2로(가설) → 모닝스타가 깎은 건 기간(20 → 10년, 약 4분의 1) → 베니오프 '사람에게 일을 시키는 소프트웨어의 끝'(원본) → 공격·방어 모두 좌석을 말함 → 해자는 옮겨 가는 중(해석)",
        "5) 결: 나델라 2년 뒤 '사업 모델을 바꿔야'(원본) → versus 손님인가 일을 가져가나 → 12/3 세일즈포스 볼 것 넷 → 틀릴 경우 셋 → 내 주식 두 칸 → 처음 말로 닫기"],
    "compare_to": [
        {"value": "서비스나우 주가 -39.4% (2025.12.31 → 2026.11.27)", "to": "같은 해 구독 매출 가이던스 +21%"},
        {"value": "세일즈포스 주가 -25.2%", "to": "3분기 매출 가이던스 +11~12%"},
        {"value": "모닝스타 해자 기간 10년", "to": "이전 가정 20년"},
        {"value": "나스닥100 +5.8%", "to": "IGV(소프트웨어 ETF) -7.7%"}],
    "analogies": [
        {"a": "성 둘레의 물길(해자)", "b": "경쟁자가 넘어와 빼앗지 못하는 이익의 울타리"},
        {"a": "드라이버를 쓸까, 새로 만들까", "b": "AI 가 기존 업무 소프트웨어를 도구로 쓴다는 황의 비유"},
        {"a": "이사 중인 해자", "b": "좌석에서 데이터·사용량으로 옮겨 가는 동안 시장이 그 기간을 깎음"}],
    "past_cases": [
        {"case": "2013년 어도비 — 한 번 팔던 프로그램을 달마다 받는 구독으로 바꾼 해, 매출이 전년보다 줄었다(10-K)", "lesson": "요금 방식을 바꾸는 동안 매출 공백이 생길 수 있다 — 좌석에서 사용량으로의 전환도 같은 위험"}],
    "glossary": [
        {"term": "해자", "plain": "경쟁자가 쉽게 빼앗지 못하는 이익의 울타리"},
        {"term": "SaaS", "plain": "인터넷으로 빌려 쓰고 달마다·사람마다 요금을 내는 업무용 소프트웨어"},
        {"term": "에이전트", "plain": "사람 대신 여러 프로그램을 오가며 일을 처리하는 AI"},
        {"term": "전환 비용", "plain": "쓰던 것을 다른 것으로 바꿀 때 드는 돈·시간·수고"},
        {"term": "cRPO", "plain": "앞으로 12개월 안에 매출이 될, 이미 계약된 금액"},
        {"term": "네트워크 효과", "plain": "쓰는 사람이 많을수록 서비스의 가치가 커지는 성질"}],
    "package": {
        "title": "AI 에이전트 시대, 소프트웨어 해자는 남았나 — 젠슨 황과 나델라가 갈리는 한 지점",
        "title_options": [
            "AI 에이전트 시대, 소프트웨어 해자는 남았나 — 젠슨 황과 나델라가 갈리는 한 지점",
            "서비스나우 −39%, 크라우드스트라이크 +85% — AI 는 어떤 소프트웨어를 흔드나",
            "베니오프도 인정한 'SaaS 의 끝' — 소프트웨어 해자는 어디로 옮겨 가나"],
        "title_why": ["주어 + 질문 + 두 인물 — 정면 대결이 아니라 갈리는 한 점 (19 §4-1 대조 진위, 12-01)", "주어 + 질문 + 칸마다 갈린 숫자 (titles-direct)", "당사자의 인정 = 전(轉)을 제목으로"],
        "thumb_test": ["A", "B", "C"],
        "tags": ["소프트웨어 해자", "SaaS 종말", "사스포칼립스", "SaaSpocalypse", "젠슨 황", "사티아 나델라", "마크 베니오프", "세일즈포스", "서비스나우",
                 "어도비", "AI 에이전트", "마이크로소프트", "모닝스타", "미국 주식", "소프트웨어 주식", "세일즈포스 실적", "AI 시대 투자", "경제적 해자"],
        "hashtags": ["소프트웨어해자", "세일즈포스", "젠슨황"]},
    "footage": footage,
    "direction": {
        "pick": "hybrid-causal — 대결형(19 §5): 같은 그림을 다른 자리에서 본 두 원본 발언으로 열고, 해자의 세 겹 무대가 장마다 돌아오며 어느 겹이 깨지나를 보여 주고, 전은 가설 계산 막대 + 당사자 원본",
        "over": [{"id": "docu", "why_not": "아카이브 다큐 형식은 역사 사건용 — 이 편은 살아 있는 CEO 들의 판단 대결"}, {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용 — 이 편은 질문 하나를 해부하는 심층"}, {"id": "moneycrew", "why_not": "평면 인포그래픽만으로는 원본 발언 맞대기를 들려줄 수 없음"}],
        "vocabulary": ["bite", "motionboard", "compare", "checklist", "bars", "versus", "chapter", "outro"],
        "refs": ["manual/19-market-base.md", "manual/09-market-daily.md#5-00", "projects/20261130-market-deep-ai-moat/02_script/intent.md"],
        "why": "질문이 '해자가 있나'라서 두 거물의 맞선 결론(원본)과 해자의 구조(세 겹 무대), 그리고 매출↑ 값↓라는 어긋남을 한 편 안에서 맞대야 한다",
        "intent": "시청자는 황·나델라·베니오프의 말을 본인 목소리로 듣고, 논쟁이 '있나 없나'가 아니라 '어떤 해자가 얼마나 오래'라는 것과 12월 3일 볼 숫자 둘을 들고 간다"},
    "scenes": scenes,
}

(P / "hybrid.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes", len(scenes), "footage", len(footage))
