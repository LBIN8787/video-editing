"""칩 아키텍처의 미래 편 — 대본 초안(D2 전) → 02_script/hybrid.json

python projects/20261207-market-deep-chip-arch-future/02_script/make_hybrid.py

- 사실은 01_research/factsheet.md 의 확인·보도 줄에서만 (보도는 말에서도 '보도'). '재확인 필요' 줄은 쓰지 않음.
- 원본 발언은 dwarkesh.com 녹취로 '주장 하나 전체'까지 넓혀(12-07), 처음·끝 몇 단어(from/to)와 번역 자막(ko)만 적었습니다.
  PC 받아쓰기(python -m ytflow cut)가 이 단어로 초 구간을 찾습니다. 어림 길이는 clip.est_s.
- 원문 확대(zoomshot)의 상자는 원문 캡처 뒤 doc_boxes.json 이 생기면 directions.zoom_focus() 로 채웁니다(아래 _focus).
- 색·글꼴은 쓰지 않습니다(엔진이 적용, DESIGN.md).
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parent
DOC_BOXES = PROJ / "04_assets" / "footage" / "_src" / "doc_boxes.json"

POPE_A = "https://www.youtube.com/watch?v=xmkSf5IS-zw"  # 2026-04-29 (녹취 https://www.dwarkesh.com/p/reiner-pope)
POPE_B = "https://www.youtube.com/watch?v=oIk3R-sMX5o"  # 2026-05-22 (녹취 https://www.dwarkesh.com/p/reiner-pope-2)
JENSEN = "https://www.youtube.com/watch?v=Hrbq66XqtCo"  # 2026-04-15
INTEL = "https://www.youtube.com/watch?v=frYSOKvNiiE"   # 2026-10-22
DW = "Dwarkesh Patel 공식 채널 (YouTube·dwarkesh.com, Dwarkesh Podcast) · {d} 공개(현지)"


def foot(url, who, date, title, start="", end="", rights="broadcast", note=""):
    return {"file": "", "url": url, "start": start, "end": end, "who": who, "rights": rights,
            "credit": DW.format(d=date) if rights == "broadcast" else who, "title": title, "date": f"{date} (현지)",
            "license": "인용 · 공식 채널 · 한 구간 20초 안팎" if rights == "broadcast" else "회사 공식 자료 화면(캡처)",
            "note": note}


FOOTAGE = {
    "pope_cost": foot(POPE_B, "라이너 포프", "2026.05.22", "Reiner Pope – Chip design from the bottom up", "16:31",
                      note="장 시작 16:31 — 초 구간은 PC 받아쓰기(cut)로"),
    "pope_bigger": foot(POPE_B, "라이너 포프", "2026.05.22", "Reiner Pope – Chip design from the bottom up", "16:31",
                        note="장 시작 16:31 — pope_cost 와 같은 장, 다른 주장이라 구간을 나눔"),
    "pope_stack": foot(POPE_B, "라이너 포프", "2026.05.22", "Reiner Pope – Chip design from the bottom up", "26:10"),
    "pope_tapeout": foot(POPE_B, "라이너 포프", "2026.05.22", "Reiner Pope – Chip design from the bottom up", "51:51"),
    "pope_read": foot(POPE_A, "라이너 포프", "2026.04.29", "Reiner Pope – The math behind how LLMs are trained and served", "0:00",
                      note="첫 장(00:00:00) 안 — 초 구간은 받아쓰기로"),
    "pope_split": foot(POPE_A, "라이너 포프", "2026.04.29", "Reiner Pope – The math behind how LLMs are trained and served", "1:33:02"),
    "pope_rack": foot(POPE_A, "라이너 포프", "2026.04.29", "Reiner Pope – The math behind how LLMs are trained and served", "32:09"),
    "jh_prog": foot(JENSEN, "젠슨 황", "2026.04.15", "Jensen Huang – TPU competition (Dwarkesh Podcast)", "16:25",
                    note="장 시작 16:25 — 초 구간은 받아쓰기로"),
    "jh_groq": foot(JENSEN, "젠슨 황", "2026.04.15", "Jensen Huang – TPU competition (Dwarkesh Podcast)", "1:35:06"),
    "jh_tpw": foot(JENSEN, "젠슨 황", "2026.04.15", "Jensen Huang – TPU competition (Dwarkesh Podcast)", "16:25"),
    "in_osborn": foot(INTEL, "타일러 오스본", "2026.10.22", "Intel fab tour (Dwarkesh Podcast)", "45:35.5", "46:18.5",
                      note="12-06 칩 병목 편 in_i5 구간(43초) — 한 답 전체 그대로"),
    "in_auth": foot(INTEL, "크리스 오스", "2026.10.22", "Intel fab tour (Dwarkesh Podcast)", "22:42.5", "23:33.5",
                    note="12-06 칩 병목 편 in_i6 구간(51초) 안 — 'Thermals.' + 끝 문단(풀 수 있는 문제) 두 덩이"),
    "doc_cerebras": {"file": "", "url": "https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference",
                     "who": "엔비디아", "rights": "official", "credit": "엔비디아 보도자료 'Cerebras and NVIDIA Collaborate…' (2026.12.01, 현지)",
                     "title": "Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference", "date": "2026-12-01 (현지)",
                     "license": "회사 공식 자료 화면(캡처)", "note": "원문 캡처 → doc_boxes.json"},
    "doc_astera": {"file": "", "url": "https://www.sec.gov/Archives/edgar/data/0001736297/000173629726000044/q326exhibit991.htm",
                   "who": "아스테라랩스", "rights": "official", "credit": "아스테라랩스 3분기 실적 보도자료 (SEC 8-K 첨부 99.1, 2026.11.03, 현지)",
                   "title": "Astera Labs Q3 2026 results", "date": "2026-11-03 (현지)", "license": "공시 화면(캡처)", "note": "원문 캡처 → doc_boxes.json"},
    "doc_besi": {"file": "", "url": "https://www.besi.com/investor-relations/press-releases/details/be-semiconductor-industries-nv-announces-q3-2026-results/",
                 "who": "베시", "rights": "official", "credit": "베시(BE Semiconductor Industries) 3분기 실적 보도자료 (2026.10.22, 현지)",
                 "title": "Besi announces Q3 2026 results", "date": "2026-10-22 (현지)", "license": "회사 공식 자료 화면(캡처)",
                 "note": "원문 캡처 → doc_boxes.json"},
}


def dec(sit, pick, why, intent, over=(), differs=""):
    d = {"situation": sit, "pick": pick, "why": why, "intent": intent,
         "over": [{"id": i, "why_not": w} for i, w in over]}
    if differs:
        d["differs"] = differs
    return d


# 넓힌 구간의 어림 길이(초) — 단어 수 ÷ 2.5 (dwarkesh.com 녹취 기준, 12-07)
EST = {"pope_cost": 35, "pope_bigger": 24, "pope_stack": 28, "pope_tapeout": 41, "pope_read": 54, "pope_split": 14,
       "pope_rack": 48, "jh_prog": 38, "jh_tpw": 41, "jh_groq": 41, "in_osborn": 42, "in_auth": 22}


def bite(src, who, role, label, cuts, say, widen, why, intent):
    return {"type": "bite", "insight": True, "who": who, "role": role, "label": label,
            "clip": {"src": src, "lang": "en", "cuts": [c if isinstance(c, dict) else {"find": c[0], "ko": c[1]} for c in cuts], "est_s": EST.get(src, 0)},
            "show_en": True, "widen": widen, "beats": [{"say": say}],
            "decide": dec("said", "bite", why, intent,
                          [("quote", "본인 영상 원본이 있어 목소리로 — 인용 카드는 원본이 없을 때만"),
                           ("motionboard", "설명이 먼저 오면 내레이션이 주장을 대신 요약 — 발언 → 의문 → 설명")])}


def chapter(num, title, bg, say, icon="layers"):
    return {"type": "chapter", "num": str(num), "title": title, "icon": icon, "look": "photo", "bg": "photo",
            "bg_src": bg, "beats": [{"say": say}]}


# 설명 무대 요소 도우미 (좌표는 1920×1080, 자막 자리 925 위)
def card(x, y, icon, label, value="", w=300):
    e = {"kind": "card", "x": x, "y": y, "icon": icon, "label": label, "w": w}
    if value:
        e["value"] = value
    return e


def text(x, y, t, size=40, color="ink", pen=False):
    e = {"kind": "text", "x": x, "y": y, "text": t, "size": size, "color": color}
    if pen:
        e["pen"] = True
    return e


def bar(x0, x1, y, width=34):
    """붓 막대 — 길이가 곧 크기 (숫자는 옆 이름표)"""
    return {"kind": "brush", "pts": [[x0, y], [x1, y]], "width": width}


def rect(x, y, w, h, width=10):
    """붓 네모(칩·랙·건물 테두리)"""
    return {"kind": "brush", "pts": [[x, y], [x + w, y], [x + w, y + h], [x, y + h], [x, y]], "width": width, "dur": 0.9}


def path(pts, width=14, dur=0.9):
    return {"kind": "brush", "pts": pts, "width": width, "dur": dur}


def dashed(x0, y0, x1, y1):
    return {"kind": "dashed", "pts": [[x0, y0], [x1, y1]]}


def arrow(a, b, label="", color=""):
    e = {"kind": "arrow", "from": a, "to": b}
    if label:
        e["label"] = label
    if color:
        e["color"] = color
    return e


def comb(x0, y, n, step, h=40):
    """시간 줄 위 눈금(모델이 바뀐 횟수) — 한 붓으로"""
    pts = [[x0, y]]
    for i in range(n):
        x = x0 + (i + 1) * step
        pts += [[x - step / 2, y], [x - step / 2, y - h], [x - step / 2, y]]
    pts.append([x0 + (n + 1) * step, y])
    return {"kind": "brush", "pts": pts, "width": 8, "dur": 1.1}


def board(title, label, els, beats, d, cards_only=""):
    s = {"type": "motionboard", "title": title, "label": label, "els": els, "beats": beats, "decide": d}
    if cards_only:
        s["cards_only"] = cards_only
    return s


def B(say, do=None, at=None, hold=""):
    b = {"say": say}
    if do:
        b["do"] = do
    if at:
        b["at"] = at
    if hold:
        b["hold"] = hold
    return b


def _focus(key, items):
    """원문 확대 — doc_boxes.json 이 있으면 글자 상자로(zoom_focus), 없으면 찾을 글자(frag)만 남김."""
    boxes = json.loads(DOC_BOXES.read_text(encoding="utf-8")) if DOC_BOXES.exists() else {}
    out = []
    for i, it in enumerate(items):
        if it.get("out"):
            out.append(it)
            continue
        if key in boxes:
            from ytflow.stages.directions import zoom_focus
            f = zoom_focus(boxes[key], i, it["beat"], ko=it["ko"])
            f.update({k: it[k] for k in ("t", "label") if k in it})
            out.append(f)
        else:
            out.append(dict(it, box_todo="원문 캡처 뒤 doc_boxes.json 으로 채움"))
    return out


S = []

# ───────────────────────── 열기 ─────────────────────────
S.append(bite(
    "pope_cost", "라이너 포프", "MatX CEO · 전 구글 TPU 설계",
    "드와케시 팟캐스트 'Chip design from the bottom up' (2026.05.22 공개) · 의견",
    [{"from": "What I'm hinting at is that all of this work", "to": 'many, many times more expensive than the logic unit.', "ko": '레지스터 파일에서 연산 장치로 데이터를 옮기는 일이, 그것도 아주 작은 레지스터 파일인데도, 연산 장치 자체보다 몇 배나 더 비쌉니다.'},
     {"from": "In this circuit I've described, almost all of the cost,", "to": 'only a tiny fraction of the cost is in the logic unit itself.', "ko": '이 회로에서 비용의 거의 전부, 8분의 7은 레지스터 파일을 읽고 쓰는 데 들고, 연산 장치 자체에는 아주 작은 몫만 듭니다.'}],
    "구글에서 TPU 설계 일을 했고, 지금은 대형 언어 모델 전용 칩 회사 MatX 를 이끄는 라이너 포프. 올해 5월 드와케시 팟캐스트에서 이렇게 말했습니다.",
    "넓힘 완료(12-07, dwarkesh.com 녹취) — 처음·끝 단어(from/to)로 PC 받아쓰기에서 구간 찾기",
    "열기 = 이름 있는 사람의 결론 — '칩 모양은 옮기는 비용이 정한다'는 이 편의 원리를 본인 목소리로",
    "계산보다 옮기기가 비싸다는 한 문장을 먼저 귀로 듣는다"))

S.append(board(
    "옮기는 비용이 칩의 모양을 정한다",
    "라이너 포프, 드와케시 팟캐스트 2026.05.22 · 막대 길이는 크기를 보여 주는 예시(대략) · MatX: 회사 글 2026.02.24",
    {"chip": rect(250, 300, 760, 470),
     "calc": card(820, 540, "calculator", "계산기", w=260),
     "mem": card(440, 540, "warehouse", "저장소", w=260),
     "mv": arrow("mem", "calc", "옮기기", "red"),
     "b_mv": bar(1180, 1760, 420, 40), "t_mv": text(1470, 360, "옮기는 비용", 40, "red"),
     "b_c": bar(1180, 1300, 640, 40), "t_c": text(1470, 580, "계산하는 비용", 40),
     "note": text(1470, 730, "길이는 예시 · 대략", 30, "muted"),
     "matx": card(1470, 830, "microchip", "MatX — 대형 언어 모델 전용 칩", w=620)},
    [B("데이터를 계산하는 회로까지 실어 나르는 비용이, 계산 자체보다 몇 배나 비싸다는 말입니다.",
       ["chip", "mem", "calc", "mv"], {"mv": "실어 나르는"}),
     B("포프는 이 한 가지 비용이 칩의 모양을 정한다고 봅니다. 그래서 그의 회사는 한 가지 일, 대형 언어 모델만 잘 돌리는 칩을 만듭니다.",
       ["b_mv", "t_mv", "b_c", "t_c", "note", "matx"], {"b_mv": "한 가지 비용이", "matx": "그의 회사는"})],
    dec("explain", "motionboard", "포프의 문장이 무엇을 비교하는지(옮기기 vs 계산)를 사물과 막대로 바로 보여 줌",
        "'옮기는 비용'이 칩 안의 어느 길인지 눈으로 잡는다",
        [("checklist", "두 비용의 크기 차이는 글 목록이 아니라 막대 길이로")])))

S.append(bite(
    "jh_prog", "젠슨 황", "엔비디아 CEO",
    "드와케시 팟캐스트 (2026.04.15 공개) · 의견",
    [{"from": 'Matrix multiplies are an important part of AI,', "to": "new algorithms a lot more easily, because it's a programmable system.", "ko": '행렬 곱셈은 AI 의 중요한 부분이지만, 전부는 아닙니다. 새 어텐션 방식이나 하이브리드 SSM 같은 완전히 새로운 구조를 만들려면, 범용으로 프로그래밍할 수 있는 구조가 필요합니다. 확산과 자기회귀를 합친 모델을 만들 때도 마찬가지입니다. 저희는 상상할 수 있는 모든 것을 돌립니다. 그게 강점입니다. 프로그래밍할 수 있는 시스템이라 새 알고리즘을 훨씬 쉽게 만들어 낼 수 있습니다.'}],
    "반대쪽에는 엔비디아의 젠슨 황이 있습니다. 4월 같은 팟캐스트에서 TPU 가 엔비디아를 위협하느냐는 물음에 이렇게 답했습니다.",
    "넓힘 완료(12-07, dwarkesh.com 녹취) — 처음·끝 단어(from/to)로 PC 받아쓰기에서 구간 찾기",
    "열기의 부딪힘 = 같은 질문(어떤 칩이 이기나)에 반대 방향의 결론을 본인 목소리로 — 날짜(4월)를 밝힘",
    "특화(포프)와 범용(황)이라는 두 결론을 처음부터 귀로 맞댄다"))

S.append({
    "type": "zoomshot", "insight": False, "clip": {"src": "doc_cerebras", "start": 0},
    "label": "원문: 엔비디아 보도자료 'Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference' (2026.12.01, 현지) — 금액 미공개",
    "focus": _focus("doc_cerebras", [
        {"beat": 0, "frag": "separates prompt processing (prefill) from token generation (decode)",
         "ko": "질문 처리(프리필)와 답 생성(디코드)을 나눕니다", "label": "질문 읽기와 답 쓰기를 나눔", "t": "나눈다고"},
        {"beat": 1, "out": True, "t": "세레브라스라는"}]),
    "beats": [
        {"say": "그런데 12월 1일, 바로 그 엔비디아가 낸 발표입니다. AI 가 질문을 읽는 일과 답을 써 내는 일을 나눈다고 적었습니다."},
        {"say": "질문 읽기는 엔비디아의 GPU 랙이, 답 쓰기는 세레브라스라는 다른 회사의 칩이 맡습니다."}],
    "decide": dec("said", "zoomshot", "'범용'과 부딪히는 가장 새 사실(12-01)을 회사 원문 글자로 — 카드로 옮기면 정말 그렇게 썼나가 안 보임",
                  "범용을 말한 회사가 일을 나눠 바깥 특화 칩에 맡긴다는 것을 원문으로 본다",
                  [("quote", "글로 남은 원문이 있어 원문 화면 그대로"), ("bignum", "숫자가 아니라 문장이 증거")])})

S.append(board(
    "말과 행동 — 범용을 말한 회사가 일을 쪼갠다",
    "젠슨 황 발언: 드와케시 2026.04.15 · 그록 LPX 출하: 엔비디아 블로그(이안 벅) 2026.12.01 · 세레브라스 협력: 엔비디아 보도자료 2026.12.01",
    {"say": card(330, 420, "message-circle", "4월의 말", "범용 구조", w=340),
     "box": rect(640, 300, 560, 300),
     "cut": dashed(920, 290, 920, 610),
     "q": text(780, 450, "질문 읽기", 38), "a": text(1060, 450, "답 쓰기", 38, "red"),
     "lpx": card(1500, 360, "server", "그록 LPX 랙", "출하 중", w=380),
     "cbr": card(1500, 680, "microchip", "세레브라스 칩", "12월 1일 합류", w=380),
     "a1": arrow("a", "lpx"), "a2": arrow("a", "cbr")},
    [B("말은 범용인데, 행동은 일을 둘로 쪼개고 있습니다.", ["say", "box", "q", "a", "cut"], {"box": "행동은", "cut": "쪼개고"}),
     B("답 쓰는 칸에는 그록이라는 회사의 기술로 만든 랙이 이미 출하 중이라고 같은 날 밝혔고, 세레브라스까지 들어왔습니다.",
       ["lpx", "a1", "cbr", "a2"], {"lpx": "그록이라는", "cbr": "세레브라스까지"})],
    dec("say-vs-do", "motionboard", "말(범용)과 행동(나누기)을 한 판에 — 칩 네모를 점선으로 가르는 동작이 '쪼갠다'를 연기",
        "엔비디아가 답 쓰는 칸을 특화 칩(그록·세레브라스)에 내주고 있다는 것을 한눈에",
        [("versus", "맞대기 판은 닫기에서 한 번만 — 여기는 행동을 보여 주는 단계")])))

S.append(board(
    "질문 — AI 칩은 앞으로 어떻게 바뀌나, 누구의 매출이 커지나",
    "이 영상의 해석(가설) · 매체 프레임: 팩트시트 '매체 프레임' 표",
    {"qq": text(960, 215, "AI 칩은 어떻게 바뀌나 · 누구의 매출이 커지나", 50),
     "r_bld": rect(300, 300, 1320, 600, 8), "r_rack": rect(560, 400, 800, 420, 9), "r_chip": rect(830, 520, 260, 200, 11),
     "t_chip": text(960, 620, "칩 안", 40), "t_rack": text(960, 450, "칩 사이", 40), "t_bld": text(960, 345, "랙 둘레", 40),
     "news": card(1730, 560, "newspaper", "보도의 초점", "칩 수·분기 숫자", w=300)},
    [B("그래서 질문은 하나입니다. AI 칩은 앞으로 어떻게 바뀔까요. 그리고 그 길목에서 누구의 매출이 커질 수 있을까요?",
       ["qq", "r_chip", "t_chip"], {"r_chip": "어떻게 바뀔까요", "t_chip": "누구의 매출"}),
     B("기술 매체는 칩 사양을, 실적 기사는 분기 숫자를 주로 보도합니다. 둘을 잇는 실마리가 옮기는 비용입니다.",
       ["news", "r_rack", "t_rack"], {"news": "기술 매체는", "r_rack": "실마리가"}),
     B("이 원리를 따라가면 돈이 칩 안에서 칩 사이로, 다시 랙 둘레로 번지는 길이 보입니다. 이 영상의 해석, 가설입니다.",
       ["r_bld", "t_bld"], {"r_bld": "랙 둘레로"})],
    dec("question", "motionboard", "질문 한 줄 + 무엇이 걸렸나(돈이 번지는 자리)를 겹친 네모가 커지는 동작으로",
        "칩 안 → 칩 사이 → 랙 둘레라는 이 편의 지도를 처음에 잡는다",
        [("kinetic", "큰 글자 연출은 쓰지 않음(11-27)"), ("checklist", "순서 예고처럼 보임 — 지도 한 장으로")])))

# ───────────────────────── 쌓기 ① 왜 지금 모양인가 ─────────────────────────
S.append(chapter(1, "칩은 왜 지금 모양일까", "pope_bigger", "먼저 칩이 지금 모양이 된 이유부터 보겠습니다.", "cpu"))

S.append(bite(
    "pope_bigger", "라이너 포프", "MatX CEO · 전 구글 TPU 설계",
    "드와케시 팟캐스트 'Chip design from the bottom up' (2026.05.22 공개) · 의견",
    [{"from": "Think about how we're going to solve this problem.", "to": "while keeping this at the same size. That's the goal.", "ko": '이 문제를 어떻게 풀지 생각해 봅시다. 회로 면적 거의 전부를 정작 관심도 없고 프로그래머에게 보이지도 않는 일에 쓰고, 정말 중요한 일에는 면적이 얼마 안 갑니다. 이쪽은 어떻게든 키우고, 저쪽은 그대로 두는 것. 그게 목표입니다.'}],
    "포프는 칩을 설계할 때의 목표를 이렇게 정리합니다.",
    "넓힘 완료(12-07, dwarkesh.com 녹취) — 처음·끝 단어(from/to)로 PC 받아쓰기에서 구간 찾기",
    "장 1 의 근거 — 설계 목표를 본인이 한 문장으로", "설계 목표를 듣고 '이쪽·저쪽이 뭐지?'라는 의문이 생긴다"))

S.append(board(
    "이쪽은 키우고, 저쪽은 그대로 — 왜?",
    "라이너 포프, 드와케시 2026.05.22 '몇 배' 발언 · 막대 길이는 예시(대략)",
    {"mem": card(400, 480, "warehouse", "저장소", "숫자를 둔 곳", w=320),
     "calc": card(1000, 480, "calculator", "곱셈기", "계산하는 곳", w=320),
     "mv": arrow("mem", "calc", "실어 오기", "red"),
     "b_c": bar(1300, 1420, 400, 40), "t_c": text(1620, 400, "곱셈 한 번", 36),
     "b_mv": bar(1300, 1820, 560, 40), "t_mv": text(1560, 630, "숫자를 실어 오기", 36, "red"),
     "reuse": text(700, 760, "한 번 실어 오면 여러 번 쓴다", 44, "red", pen=True)},
    [B("여기서 이쪽은 계산하는 부분, 저쪽은 숫자를 실어 나르는 부분입니다. 왜 실어 나르는 쪽은 키우지 말라는 걸까요?",
       ["calc", "mem", "mv"], {"calc": "계산하는", "mv": "왜 실어"}),
     B("AI 계산은 대부분 숫자 표 두 개를 곱하는 행렬 곱셈입니다. 곱셈기 하나는 작고 싼데, 숫자를 가져오는 데는 그보다 몇 배의 에너지가 듭니다.",
       ["b_c", "t_c", "b_mv", "t_mv"], {"b_c": "곱셈기 하나는", "b_mv": "몇 배의"}),
     B("그래서 숫자를 한 번 실어 오면 최대한 여러 번 써먹는 칩이 이깁니다.", ["reuse"], {"reuse": "여러 번"})],
    dec("explain", "motionboard", "의문('왜 그대로?') → 설명: 실어 오는 화살표와 두 막대가 '옮기기가 더 비싸다'를 연기",
        "옮기는 쪽을 키우면 비싼 쪽이 커진다는 이유를 크기로 이해",
        [("cutaway3d", "칩 내부 3D 세트가 없음 — 2D 사물로 충분")])))

S.append(board(
    "바둑판처럼 깔고, 옆 칸으로 넘긴다 — 시스톨릭 어레이",
    "라이너 포프, 드와케시 2026.05.22 ('알려진 가장 효율적인 행렬 곱셈 회로', 'GPU 는 작은 TPU 를 칩 전체에 깐 것') · 개념 그림",
    {"g": rect(260, 330, 480, 480, 10),
     "g1": path([[420, 330], [420, 810]], 6), "g2": path([[580, 330], [580, 810]], 6),
     "g3": path([[260, 490], [740, 490]], 6), "g4": path([[260, 650], [740, 650]], 6),
     "flow": path([[200, 410], [340, 410], [500, 410], [660, 410], [660, 570], [500, 570], [340, 570], [340, 730], [500, 730], [660, 730]], 16, 1.6),
     "name": text(500, 270, "시스톨릭 어레이", 44, "red"),
     "tpu_box": rect(1000, 330, 360, 360, 9), "tpu1": rect(1030, 360, 140, 300, 7), "tpu2": rect(1190, 360, 140, 300, 7),
     "tpu": text(1180, 740, "TPU — 큰 바둑판 몇 개", 34),
     "gpu_box": rect(1440, 330, 360, 360, 9),
     "gpu_h": path([[1440, 420], [1800, 420], [1800, 510], [1440, 510], [1440, 600], [1800, 600]], 5, 1.0),
     "gpu_v": path([[1530, 330], [1530, 690], [1620, 690], [1620, 330], [1710, 330], [1710, 690]], 5, 1.0),
     "gpu": text(1620, 740, "GPU — 작은 바둑판 여러 개", 34),
     "goal": text(960, 860, "옮기는 길은 짧게 · 계산은 많이", 46, "red", pen=True)},
    [B("그 답이 계산기를 바둑판처럼 깔아 두고, 숫자가 한 번 들어오면 옆 칸으로 넘기며 계속 쓰는 구조입니다.",
       ["g", "g1", "g2", "g3", "g4", "flow"], {"g": "바둑판처럼", "flow": "옆 칸으로"}),
     B("이걸 시스톨릭 어레이라고 부르고, 포프는 알려진 가장 효율적인 행렬 곱셈 회로라고 말합니다.", ["name"], {"name": "시스톨릭"}),
     B("구글 TPU 는 큰 바둑판 몇 개를 넣은 칩이고, 포프의 표현으로 GPU 는 작은 TPU 를 칩 전체에 깐 것입니다.",
       ["tpu_box", "tpu1", "tpu2", "tpu", "gpu_box", "gpu_h", "gpu_v", "gpu"], {"tpu_box": "TPU 는", "gpu_box": "GPU 는"}),
     B("모양은 달라도 목표는 같습니다. 옮기는 길은 짧게, 계산은 많이.", ["goal"], {"goal": "옮기는 길은"})],
    dec("structure", "motionboard", "'옆 칸으로 넘긴다'를 붓 선이 칸을 지나가며 연기, TPU·GPU 는 같은 넓이 안 칸 크기·개수로",
        "시스톨릭 어레이라는 이름보다 '한 번 실어 와 여러 번 쓴다'는 모양을 먼저 본다",
        [("cutaway3d", "칩 안 3D 세트 없음"), ("compare", "표로는 '모양'이 안 보임")],
        differs="앞 판은 왜(비용), 이 판은 그래서 나온 모양(구조)")))

S.append(bite(
    "pope_stack", "라이너 포프", "MatX CEO · 전 구글 TPU 설계",
    "드와케시 팟캐스트 'Chip design from the bottom up' (2026.05.22 공개) · 의견",
    [{"from": 'This shows up all the way up and down the stack.', "to": 'but also in the size of the matrix.', "ko": "이 현상은 맨 아래부터 맨 위까지 모든 층에서 나타납니다. 지금 이건 맨 아래, 게이트 수준에 가깝습니다. 게이트에 더 가까운 예로 어떤 숫자 형식(정밀도)을 쓰느냐도 있습니다. 거기서도 같은 효과를 봤습니다. 연산기 정밀도에서도, 행렬 크기에서도 '제곱 대 선형'의 관계가 작동합니다."}],
    "그리고 포프는 이 원리가 칩 안에서 끝나지 않는다고 말합니다.",
    "넓힘 완료(12-07, dwarkesh.com 녹취) — 처음·끝 단어(from/to)로 PC 받아쓰기에서 구간 찾기",
    "장 1 → 장 2~5 를 잇는 근거 — 원리가 칩 밖으로 번진다는 말을 본인 목소리로",
    "다음 장들이 같은 원리의 되풀이라는 것을 듣는다"))

# ───────────────────────── 쌓기 ② 메모리 벽 ─────────────────────────
S.append(chapter(2, "메모리 벽 — 일을 나눌까, 한 칩에 섞을까", "pope_read",
                 "칩 안의 이 원리가 지금 가장 세게 부딪히는 곳은 메모리입니다.", "memory-stick"))

S.append(bite(
    "pope_read", "라이너 포프", "MatX CEO · 전 구글 TPU 설계",
    "드와케시 팟캐스트 'The math behind how LLMs are trained and served' (2026.04.29 공개) · 의견",
    [{"from": 'For a given hardware configuration', "to": "If I use all of my memory bandwidth, I can't do any better than that.", "ko": '하드웨어 구성이 정해지면 지연 시간에는 하한이 있습니다. 전체 매개변수를 메모리에서 칩으로 다 읽어 와야 하고, 그게 일정 시간이 걸리기 때문입니다. 메모리 대역폭을 다 써도 그보다 빨라질 수는 없습니다.'},
     {"from": 'When we look at memory, the other consideration is', "to": 'That tends to be 20 milliseconds on many different generations of HBM.', "ko": '메모리에서 또 하나 고려할 점은 가진 용량을 다 쓰고 싶다는 겁니다. 보통 그 용량은 전부 가중치나 KV 캐시를 담는 데 씁니다. 한 번 계산하는 동안 그 용량 전체를 칩으로 읽어 오고 싶은 것입니다. 즉 용량을 대역폭으로 나눈 값입니다. 그게 여러 세대의 HBM 에서 대체로 20밀리초가 나옵니다.'}],
    "포프는 4월 드와케시 팟캐스트에서, AI 가 답을 써 내는 동안 칩 안에서 무슨 일이 일어나는지를 이렇게 설명했습니다.",
    "넓힘 완료(12-07, dwarkesh.com 녹취) — 처음·끝 단어(from/to)로 PC 받아쓰기에서 구간 찾기",
    "장 2 의 근거 — 메모리 벽의 원인을 본인 목소리로", "'한 토큰마다 전부 읽는다'는 말에 '정말?'이 생긴다"))

S.append(board(
    "한 토큰마다 창고 전체를 실어 온다 — 메모리 벽",
    "라이너 포프, 드와케시 2026.04.29 ('매개변수 전부를 읽음', 'HBM 여러 세대에서 약 20ms', 'HBM 은 크게 좋아지지 않음') · 막대는 같은 길이로 비유",
    {"store": card(330, 420, "warehouse", "메모리(HBM)", "모델 전체", w=340),
     "calc": card(1590, 420, "calculator", "계산기", w=300),
     "road": path([[520, 420], [1420, 420]], 18, 0.8),
     "truck": card(640, 300, "truck", "한 토큰", w=220),
     "g1": bar(380, 860, 640, 28), "g2": bar(380, 860, 720, 28), "g3": bar(380, 860, 800, 28),
     "gt": text(1180, 720, "세대가 바뀌어도 약 20밀리초", 40, "red"),
     "kv": card(1240, 640, "files", "대화 메모(KV 캐시)", "짐이 커짐", w=420),
     "wall": {"kind": "ban", "x": 1290, "y": 420, "r": 70},
     "wt": text(1290, 300, "메모리 벽", 46, "red", pen=True)},
    [B("AI 는 답을 한 토큰씩, 대략 낱말 조각 하나씩 써 냅니다. 그때마다 모델 전체를 창고에서 계산기까지 실어 와야 합니다.",
       ["store", "calc", "truck", "road", {"move": "truck", "to": [1290, 300], "t": "실어 와야"}], {"truck": "한 토큰씩", "road": "모델 전체를"}),
     B("한 번에 약 20밀리초. 메모리 세대가 바뀌어도 크게 줄지 않았습니다.",
       ["g1", "g2", "g3", "gt"], {"g1": "20밀리초", "gt": "세대가"}),
     B("대화가 길어지면 짐이 더 커집니다. 앞에서 나눈 말을 기억해 두는 메모, KV 캐시까지 매번 실어 와야 하기 때문입니다.",
       ["kv"], {"kv": "짐이"}),
     B("포프는 HBM 이 앞으로도 크게 좋아지지 않는다고 봅니다. 계산기는 빨라지는데 길은 그대로인 것, 이걸 메모리 벽이라고 부릅니다.",
       ["wall", "wt"], {"wall": "좋아지지 않는다", "wt": "메모리 벽이라고"})],
    dec("explain", "motionboard", "'한 토큰마다 전부 실어 온다'를 트럭 왕복으로, '세대가 바뀌어도 비슷'을 같은 길이 막대 셋으로, 벽을 금지 표시로",
        "20밀리초라는 숫자보다 '매번 전부'와 '줄지 않는다'의 뜻을 그림으로 잡는다",
        [("bars", "세대별 정확한 값이 없어 같은 길이(비슷함)만 보여 줌 — 숫자 막대 판은 과함"),
         ("cutaway3d", "메모리 길은 3D 세트에 없음")])))

S.append(bite(
    "pope_split", "라이너 포프", "MatX CEO · 전 구글 TPU 설계",
    "드와케시 팟캐스트 'The math behind how LLMs are trained and served' (2026.04.29 공개) · 의견",
    [{"from": 'The result we want to work towards is that', "to": 'and decode is memory bandwidth-limited.', "ko": '우리가 도달하려는 결론은, 프리필은 계산이 한계이고 디코드는 메모리 대역폭이 한계라는 겁니다.'},
     {"from": "Length of the pass, when it's one,", "to": 'When it is bigger, that is prefill.', "ko": '한 번에 처리하는 길이가 1이면 디코드, 그보다 길면 프리필입니다.'}],
    "그래서 포프는 AI 가 답하는 일을 두 단계로 나눠 봅니다.",
    "넓힘 완료(12-07, dwarkesh.com 녹취) — 처음·끝 단어(from/to)로 PC 받아쓰기에서 구간 찾기",
    "나누기·섞기의 원인이 되는 두 단계를 본인 목소리로", "두 단계의 한계가 다르다는 것을 듣는다"))

S.append(board(
    "질문 읽기(프리필)와 답 쓰기(디코드)는 한계가 다르다",
    "라이너 포프, 드와케시 2026.04.29 · 막대는 어느 쪽이 바쁜지만 보여 주는 개념 그림",
    {"p1": {"kind": "person", "x": 450, "y": 420, "name": "프리필", "role": "질문 읽기 — 한꺼번에", "w": 230},
     "p2": {"kind": "person", "x": 1470, "y": 420, "name": "디코드", "role": "답 쓰기 — 한 토큰씩", "w": 230},
     "lc": bar(250, 650, 690, 30), "lct": text(450, 640, "계산 — 바쁨", 32, "red"),
     "lm": bar(250, 340, 790, 30), "lmt": text(450, 840, "메모리 길 — 한가", 32),
     "rc": bar(1270, 1360, 690, 30), "rct": text(1470, 640, "계산 — 한가", 32),
     "rm": bar(1270, 1670, 790, 30), "rmt": text(1470, 840, "메모리 길 — 막힘", 32, "red"),
     "idle": text(960, 560, "한 칩에 둘 다 맡기면, 한쪽은 놂", 40, "red", pen=True)},
    [B("프리필은 질문을 읽는 단계입니다. 질문 전체를 한꺼번에 계산하니, 계산기가 바쁘고 길은 한가합니다.",
       ["p1", "lc", "lct", "lm", "lmt"], {"lc": "계산기가 바쁘고", "lm": "길은 한가"}),
     B("디코드는 답을 쓰는 단계입니다. 한 토큰씩 쓰니 계산은 조금인데, 매번 창고를 오가야 해서 길이 막힙니다.",
       ["p2", "rc", "rct", "rm", "rmt"], {"rc": "계산은 조금", "rm": "길이 막힙니다"}),
     B("그래서 한 칩에 두 일을 다 맡기면, 어느 단계에서든 칩의 한쪽은 놀게 됩니다. 여기서 길이 둘로 갈립니다.",
       ["idle", {"dim": "p1", "t": "갈립니다"}], {"idle": "놀게"})],
    dec("explain", "motionboard", "두 단계를 두 사람으로, 바쁜 쪽·한가한 쪽을 막대 길이로 — '한계가 다르다'를 연기",
        "왜 일을 나누거나 섞는 길이 나오는지(한쪽이 논다)를 이해",
        [("compare", "표로는 '바쁨·한가'가 크기로 안 보임")])))

S.append(bite(
    "jh_groq", "젠슨 황", "엔비디아 CEO",
    "드와케시 팟캐스트 (2026.04.15 공개) · 의견",
    [{"from": 'For example, recently we added Groq, and', "to": 'even more productive than they are today, I would pay for it.', "ko": '예를 들어 최근 그록을 들였고, 그록을 저희 CUDA 생태계 안에 품을 겁니다. 지금 그러는 건 토큰의 가치가 크게 올라 토큰마다 값을 달리 매길 수 있게 됐기 때문입니다. 불과 2년 전만 해도 토큰은 공짜이거나 거의 돈이 안 됐습니다. 이제는 고객이 다양해졌고, 고객마다 원하는 답이 다릅니다. 예컨대 우리 소프트웨어 엔지니어에게 훨씬 빨리 응답하는 토큰을 줘서 생산성을 더 높일 수 있다면, 저는 기꺼이 돈을 내겠습니다.'}],
    "엔비디아의 답은 나누기 쪽입니다. 젠슨 황은 4월 인터뷰에서 그록의 기술을 들여온 이유를 이렇게 말했습니다.",
    "넓힘 완료(12-07, dwarkesh.com 녹취) — 처음·끝 단어(from/to)로 PC 받아쓰기에서 구간 찾기",
    "장 2 의 반대 시각 — 범용을 말한 사람이 나누기를 택한 말(같은 대상: 추론 칩 구조)",
    "범용 회사도 답 쓰는 칸은 특화 기술로 채운다는 것을 본인 말로"))

S.append(board(
    "두 길 — 칩 두 종류로 나누기 vs 한 칩에 섞기",
    "엔비디아·세레브라스 보도자료 2026.12.01 · 그록 LPX 출하: 엔비디아 블로그 2026.12.01 · MatX One: 회사 글 2026.02.24(SRAM 우선 + HBM, 쪼갤 수 있는 시스톨릭 어레이, 테이프아웃 1년 안) · 금액·출하 대수 미공개",
    {"h1": text(470, 250, "나누기", 50, "red"),
     "gb": card(280, 470, "server", "GB300 랙", "질문 읽기", w=300),
     "cs": card(660, 470, "microchip", "세레브라스", "답 쓰기", w=300),
     "ln": arrow("gb", "cs", "한 몸처럼 묶음"),
     "h2": text(1440, 250, "섞기", 50, "red"),
     "mx": rect(1150, 330, 580, 360, 10),
     "sram": card(1300, 470, "zap", "SRAM", "빠르고 작음", w=240),
     "hbm": card(1580, 470, "memory-stick", "HBM", "크고 느림", w=240),
     "mxt": text(1440, 650, "MatX One — 칩 하나", 36),
     "tape": text(1440, 760, "2월: 1년 안에 설계 완료 목표 · 출하 시점은 원문에 없음", 30, "muted"),
     "rev": dashed(200, 860, 1720, 860),
     "revt": text(960, 820, "이 길목의 매출 — 아직 숫자로 안 보임", 38, "red", pen=True),
     "nob": {"kind": "ban", "x": 1700, "y": 790, "r": 46}},
    [B("나누기는 질문 읽기를 엔비디아 GB300 랙에, 답 쓰기를 세레브라스 칩에 맡기고, 엔비디아 소프트웨어가 둘을 한 몸처럼 묶는 길입니다.",
       ["h1", "gb", "cs", "ln"], {"h1": "나누기는", "gb": "GB300", "ln": "한 몸처럼"}),
     B("섞기는 빠르지만 작은 SRAM 과, 크지만 느린 HBM 을 한 칩에 함께 넣는 길입니다. 포프의 MatX 가 이렇게 만들고, 계산 바둑판도 크게 작게 쪼개 쓴다고 밝혔습니다.",
       ["h2", "mx", "sram", "hbm", "mxt"], {"h2": "섞기는", "sram": "SRAM", "mxt": "쪼개 쓴다"}),
     B("MatX 는 지난 2월, 1년 안에 칩 설계를 마쳐 공장에 넘기겠다고 했습니다. 출하 시점은 회사 원문에 없습니다.",
       ["tape"], {"tape": "2월"}),
     B("이 길목의 매출은 누구에게 갈까요? 아직 숫자로는 안 보입니다. 엔비디아는 그록 랙 출하 대수도, 세레브라스와의 거래 금액도 밝히지 않았습니다.",
       ["rev", "revt", "nob"], {"rev": "누구에게", "revt": "숫자로는", "nob": "밝히지"})],
    dec("compare", "motionboard", "두 길을 왼쪽(칩 두 개 + 묶음 화살표)·오른쪽(네모 하나 안에 두 메모리)으로 — '나눈다·섞는다'를 배치가 연기, 매출 칸은 점선(아직 빈 칸)",
        "나누기 vs 섞기의 차이와, 이 고리는 아직 매출 숫자가 없다는 것(확인)을 함께",
        [("cutaway3d", "dc-rack 세트에 칩 내부 메모리 사물이 없음 — 이름표만 바꾸면 사실과 어긋날 수 있음"),
         ("versus", "결론 맞대기가 아니라 구조 두 가지의 차이")])))

# ───────────────────────── 쌓기 ③ 잇기 ─────────────────────────
S.append(chapter(3, "잇기 — 한 몸으로 묶는 단위가 칩에서 랙으로", "pope_rack",
                 "메모리 벽을 넘는 또 하나의 길은, 칩 여러 개를 한 몸처럼 묶는 것입니다.", "network"))

S.append(bite(
    "pope_rack", "라이너 포프", "MatX CEO · 전 구글 TPU 설계",
    "드와케시 팟캐스트 'The math behind how LLMs are trained and served' (2026.04.29 공개) · 의견",
    [{"from": 'This all-to-all pattern of communication that shows up', "to": 'driving towards larger and larger interconnect domains.', "ko": '이 전체 대 전체 통신 방식과 블랙웰 랙의 구성은 MoE 가 원하는 통신 방식에 딱 맞습니다. 그런데 랙 하나로는 느려서 두 개를 쓰려고 하면, 랙 경계가 생기고 두 랙의 모든 GPU 가 서로 직접 통신할 수 없게 됩니다. 랙과 랙 사이 통신이 큰 병목이 됩니다. 근본적으로, 랙 하나가 만들 수 있는 전문가 층의 크기를 정합니다. 그래서 연결 범위를 점점 더 크게 키우는 쪽으로 가고 있습니다.'}],
    "모델이 커지면 칩 하나에 다 들어가지 않습니다. 포프는 4월 인터뷰에서 그때 무엇이 크기를 정하는지 이렇게 말했습니다.",
    "넓힘 완료(12-07, dwarkesh.com 녹취) — 처음·끝 단어(from/to)로 PC 받아쓰기에서 구간 찾기",
    "장 3 의 근거 — '랙이 한계'를 본인 목소리로", "왜 하필 랙인가라는 의문"))

S.append({
    "type": "cutaway3d", "set": "dc-rack",
    "label": "개념 재현 · 배선과 비례 단순화 · 근거: 라이너 포프 드와케시 2026.04.29",
    "titles": {"room": ["데이터센터 — 랙이 줄지어 선 방"], "open": ["한 랙 안 — GPU 를 한 몸처럼 묶음"],
               "scale": ["묶는 수가 늘수록 — 연결이 더 중요해짐"]},
    "beats": [
        {"say": "랙은 GPU 를 여러 장 꽂아 둔, 사람 키만 한 장입니다. 데이터센터는 이런 장이 줄지어 선 방입니다.", "shot": "room"},
        {"say": "한 랙 안의 GPU 들은 빠른 연결로 묶여 컴퓨터 한 대처럼 일하고, 랙 밖으로 나가는 길은 그보다 느립니다.",
         "shot": [{"shot": "open", "at": "한 랙 안의"}]},
        {"say": "그래서 한 번에 묶을 수 있는 칩의 수가, 모델의 한 층을 얼마나 크게 만들 수 있는지를 정합니다.",
         "shot": [{"shot": "scale", "at": "묶을 수 있는"}]}],
    "decide": dec("structure", "cutaway3d", "'랙 안은 빠르고 랙 밖은 느리다'는 자리의 구분 — 통과 편이 쓴 dc-rack 3D(사용자가 인정한 자산)",
                  "랙이 어디고 무엇을 묶는지를 공간으로 본다",
                  [("motionboard", "글자 카드 둘로는 '랙 안·밖'이 자리로 안 보임 (12-03 사용자)")])})

S.append(board(
    "묶는 수는 칩보다 빨리 커진다",
    "라이너 포프, 드와케시 2026.04.29 (한 묶음의 GPU 수 호퍼→블랙웰 8배, GPU 하나의 메모리 대역폭 세대마다 1.5~2배) · 엔비디아 블로그 2026.12.03 (NVLink 지금 72개 → 1,000개 넘게 '계획', 샤이너 GTC 워싱턴 발언) · 젠슨 황 드와케시 2026.04.15 (중국 칩 이야기)",
    {"b1": bar(260, 420, 340, 34), "t1": text(1050, 340, "GPU 하나의 메모리 길 — 세대마다 1.5~2배", 34),
     "b8": bar(260, 900, 440, 34), "t8": text(1250, 440, "한 묶음의 GPU 수 — 호퍼→블랙웰 8배", 34, "red"),
     "b72": bar(260, 310, 600, 34), "t72": text(470, 560, "지금 72개", 34),
     "d1k": dashed(310, 600, 960, 600), "t1k": text(1250, 600, "1,000개 넘게 (계획)", 34, "red"),
     "one": text(700, 720, "“This is one computer.” — 길라드 샤이너, 엔비디아", 34, "muted"),
     "jh": {"kind": "person", "x": 1620, "y": 700, "name": "젠슨 황", "role": "4월 · 중국 칩 이야기", "w": 240}},
    [B("포프에 따르면 GPU 하나의 메모리 길은 세대마다 1.5배에서 2배 넓어지는데, 한 묶음으로 묶는 GPU 수는 호퍼에서 블랙웰로 8배가 됐습니다.",
       ["b1", "t1", "b8", "t8"], {"b1": "GPU 하나의", "b8": "한 묶음으로"}),
     B("엔비디아는 12월 3일 블로그에서, 지금 GPU 72개를 묶는 NVLink 를 1,000개 넘게까지 키울 계획이라고 적었습니다.",
       ["b72", "t72", "d1k", "t1k"], {"b72": "72개", "d1k": "1,000개"}),
     B("엔비디아 네트워킹 수석 부사장 길라드 샤이너는 이 묶음을 두고 컴퓨터 한 대라고 말했습니다.", ["one"], {"one": "컴퓨터 한 대"}),
     B("젠슨 황도 4월 인터뷰에서, 중국 칩을 두고 하나하나가 약해도 NVL72 처럼 묶으면 된다고 말했습니다.", ["jh"], {"jh": "젠슨 황도"})],
    dec("ratio", "motionboard", "남긴 숫자 둘(8배, 72→1,000+)을 막대 길이로 — GPU 하나의 메모리 길(짧은 막대)과 묶는 GPU 수(긴 막대)를 나란히, 계획은 점선",
        "'묶는 수가 칩보다 빨리 커진다'를 크기로 느낀다",
        [("bars", "두 비교(증가율·개수)가 단위가 달라 막대 판 하나에 못 넣음"),
         ("cutaway3d", "숫자 크기 비교는 3D 보다 막대가 빠름")],
        differs="앞 3D 는 자리(어디), 이 판은 크기(얼마나)")))

S.append({
    "type": "zoomshot", "insight": False, "clip": {"src": "doc_astera", "start": 0},
    "label": "원문: 아스테라랩스 3분기 실적 보도자료 (SEC 8-K 첨부, 2026.11.03, 현지) — 회사는 Scorpio X 를 '스케일업'이라 부르지 않음",
    "focus": _focus("doc_astera", [
        {"beat": 1, "frag": "led by volume production of the Scorpio X-Series 320-lane fabric switch",
         "ko": "320레인 패브릭 스위치 Scorpio X 의 양산이 이끌었습니다", "label": "320레인 연결 스위치 Scorpio X 양산", "t": "Scorpio X"}]),
    "beats": [
        {"say": "묶는 일의 길목에는, 엔비디아 바깥에서 칩들을 묶는 연결 스위치 칩을 파는 회사도 있습니다."},
        {"say": "아스테라랩스의 3분기 실적 자료를 보면, 가장 큰 제품군을 이끈 것이 320레인 연결 스위치 Scorpio X 의 양산이라고 적혀 있습니다."}],
    "decide": dec("said", "zoomshot", "길목 회사의 근거는 회사 원문 글자로 — 원문이 '스케일업'이라 부르지 않으니 우리도 '연결 스위치'로",
                  "묶는 길목에서 실제로 팔리는 제품을 원문으로 확인",
                  [("bignum", "숫자 하나보다 무엇이 팔렸나가 증거"), ("quote", "글로 남은 원문")])})

S.append(board(
    "칩을 잇는 길에 돈이 붙기 시작했다",
    "아스테라랩스 3분기 보도자료 (2026.11.03): 매출 5.849억 달러, 1년 전보다 +154% (≈2.5배) · 4분기 회사 전망 7.3~7.5억 달러 · 해석은 가설",
    {"prev": bar(300, 500, 420, 44), "tp": text(400, 360, "1년 전", 36),
     "now": bar(300, 808, 540, 44), "tn": text(1060, 540, "올해 3분기 — 약 2.5배", 38, "red"),
     "next": dashed(808, 660, 1000, 660), "tx": text(1250, 660, "4분기 회사 전망 — 더 큼", 34),
     "sx": card(1550, 380, "network", "연결 스위치", "가장 큰 제품군", w=380),
     "it": text(960, 820, "칩 하나보다 칩을 잇는 길에 — 해석(가설)", 40, "red", pen=True)},
    [B("이 회사의 3분기 매출은 1년 전의 약 2.5배가 됐습니다.", ["prev", "tp", "now", "tn", "sx"], {"now": "2.5배"}),
     B("회사의 4분기 전망은 그보다 더 큽니다. 칩 하나보다 칩을 잇는 길에 돈이 붙기 시작했다는 것이 이 영상의 해석입니다.",
       ["next", "tx", "it"], {"next": "4분기", "it": "칩을 잇는 길에"})],
    dec("ratio", "motionboard", "+154% 를 '1년 전 막대 대비 2.5배 길이'로 — 숫자는 이름표, 전망은 점선",
        "연결 스위치 회사의 성장 크기를 그림으로 느끼고, 해석과 사실을 나눠 듣는다",
        [("bars", "한 회사 두 시점이라 무대 위 막대 둘로 충분"), ("compare", "표는 크기가 안 보임")],
        differs="앞 판은 연결의 기술 크기, 이 판은 그 길목의 매출 크기")))

# ───────────────────────── 쌓기 ④ 쌓기 ─────────────────────────
S.append(chapter(4, "쌓기 — 옮기는 거리를 위로 줄인다", "in_osborn",
                 "옮기는 비용을 줄이는 가장 직접적인 방법은, 거리 자체를 줄이는 것입니다.", "layers-3"))

S.append(bite(
    "in_osborn", "타일러 오스본", "인텔 첨단 패키징 기술 개발 디렉터",
    "드와케시 팟캐스트 인텔 팹 견학 (2026.10.22 공개) · 의견",
    [{"from": 'Historically, like we were saying, 15 years ago', "to": 'That scalability has already been proven. So I see a long runway there.', "ko": '15년 전만 해도 1차 연결 간격(피치)은 130~150마이크로미터였습니다. 지금 양산에서는 포베로스로 25마이크로미터 간격을 씁니다. 여기서는 10마이크로미터 아래로 하고 있고, 이미 그보다 더 나아간 논문도 나와 있습니다. 패키징 분야 최대 학회는 매년 5월 열리는 IEEE ECTC 입니다. 올해 그 학회에서 0.45마이크로미터 간격 하이브리드 본딩 소자의 신뢰성 데이터가 발표됐습니다. 지금 양산 수준보다 밀도가 또 한 자릿수 높아지는 셈입니다. 그 확장성은 이미 입증됐습니다. 그래서 아직 갈 길이 한참 남았다고 봅니다.'}],
    "10월 드와케시의 인텔 공장 견학에서, 첨단 패키징 기술 개발 디렉터 타일러 오스본은 이렇게 말했습니다.",
    "넓힘 완료(12-07, dwarkesh.com 녹취) — 처음·끝 단어(from/to)로 PC 받아쓰기에서 구간 찾기",
    "장 4 의 근거 — 쌓기의 방향(간격이 좁아짐)을 공장 안에서 한 말로", "간격이 좁아지는 게 왜 중요한지 의문"))

S.append(board(
    "옆에 붙이면 먼 길, 위로 쌓으면 짧은 길",
    "개념 그림 · 칩 두 개를 옆에 붙이기 vs 위로 쌓기",
    {"ca": card(560, 640, "microchip", "칩 A", w=260),
     "cb": card(1140, 640, "microchip", "칩 B", w=260),
     "long": path([[700, 760], [850, 820], [1000, 760]], 14),
     "lt": text(850, 870, "옆으로 먼 길", 34, "red"),
     "short": path([[440, 560], [440, 470]], 14),
     "st": text(300, 515, "짧은 길", 34, "red")},
    [B("칩 두 개를 옆에 나란히 붙이면, 숫자는 옆으로 먼 길을 갑니다.", ["ca", "cb", "long", "lt"], {"long": "먼 길"}),
     B("위로 쌓으면 바로 아래층으로 내려가면 됩니다. 길이 짧아지는 만큼 옮기는 비용도 줄어듭니다.",
       [{"move": "cb", "to": [560, 400]}, {"hide": "long"}, {"hide": "lt"}, "short", "st"], {"short": "짧아지는"})],
    dec("explain", "motionboard", "칩 B 가 A 위로 올라가는 이동 자체가 '쌓는다'를, 붓 길의 길이가 '거리'를 연기",
        "쌓기가 왜 장 1 의 원리(옮기는 비용)와 같은 이야기인지 이해",
        [("studio3d", "stack 시안은 사물 개수용 — 옆→위 이동은 2D 이동이 더 분명")])))

S.append(board(
    "접점 간격이 좁아지면 같은 넓이에 길이 훨씬 많아진다",
    "타일러 오스본(인텔), 드와케시 2026.10.22: 15년 전 130~150µm → 양산 25µm → 연구 단계 10µm 미만 · 27배 = (130÷25)² 직접 계산(같은 넓이·바둑판 배치 가정, 대략)",
    {"p130": bar(300, 820, 330, 30), "t130": text(1150, 330, "15년 전 — 130~150마이크로미터", 34),
     "p25": bar(300, 400, 420, 30), "t25": text(1150, 420, "지금 양산 — 25", 34, "red"),
     "p10": bar(300, 340, 510, 30), "t10": text(1150, 510, "연구 단계 — 10 아래", 34),
     "sq1": rect(420, 600, 240, 240, 8), "dot": path([[530, 720], [550, 720]], 30, 0.3),
     "sq2": rect(1260, 600, 240, 240, 8),
     "hatch": path([[1270, 610], [1290, 830], [1310, 610], [1330, 830], [1350, 610], [1370, 830], [1390, 610], [1410, 830], [1430, 610], [1450, 830], [1470, 610], [1490, 830]], 6, 1.2),
     "t27": text(960, 720, "같은 넓이 접점 수 ≈ 27배", 40, "red"),
     "rw": text(960, 880, "갈 길이 길다 = 더 좁힐 여지가 크다", 36, "muted", pen=True)},
    [B("접점 간격은 15년 전 130에서 150마이크로미터, 지금 대량 생산은 25, 연구 단계는 10 아래입니다.",
       ["p130", "t130", "p25", "t25", "p10", "t10"], {"p130": "15년 전", "p25": "지금 대량", "p10": "10 아래"}),
     B("간격이 좁아질수록 같은 넓이에 훨씬 많은 길을 낼 수 있습니다. 130에서 25로만 좁혀도 같은 넓이의 접점 수는 대략 27배가 됩니다.",
       ["sq1", "dot", "sq2", "hatch", "t27"], {"sq1": "같은 넓이에", "t27": "27배"}),
     B("오스본이 갈 길이 길다고 한 건, 이 간격을 더 좁힐 여지가 크다는 뜻입니다.", ["rw"], {"rw": "더 좁힐"})],
    dec("ratio", "motionboard", "간격(줄어드는 막대 셋)과 그 결과(같은 넓이 안 점 하나 vs 빽빽한 줄)를 그림으로 — 27배는 직접 계산이라 '대략'",
        "마이크로미터 숫자보다 '같은 넓이에 길이 훨씬 많아진다'는 뜻을 잡는다",
        [("bars", "간격과 접점 수가 단위가 달라 한 막대 판에 못 넣음"), ("studio3d", "접점 밀도는 평면 격자가 더 분명")],
        differs="앞 판은 쌓는 이유(거리), 이 판은 쌓는 기술의 크기(간격)")))

S.append({
    "type": "zoomshot", "insight": False, "clip": {"src": "doc_besi", "start": 0},
    "label": "원문: 베시 3분기 실적 보도자료 (2026.10.22, 현지)",
    "focus": _focus("doc_besi", [
        {"beat": 1, "frag": "Exceeds 215 Systems", "ko": "(하이브리드 본딩 누적 수요) 215대를 넘습니다", "label": "누적 수요 215대 넘음", "t": "215대"}]),
    "beats": [
        {"say": "이렇게 촘촘한 접점으로 칩끼리 바로 붙이는 장비가 하이브리드 본딩 장비이고, 이걸 만드는 회사 가운데 하나가 베시입니다."},
        {"say": "베시는 10월 실적 발표에서 하이브리드 본딩 장비의 누적 수요가 215대를 넘는다고 적었습니다."}],
    "decide": dec("said", "zoomshot", "쌓기의 길목 회사 근거를 회사 원문 글자로", "장비 수요가 실제로 쌓이고 있다는 원문 확인",
                  [("bignum", "원문 화면이 증거 (11-26 사용자: 큰 숫자 대신 실제 자료)")])})

S.append(board(
    "쌓기의 매출 — 주문은 늘고, 들어오는 때는 고객이 정한다",
    "베시 3분기 보도자료 (2026.10.22): 하이브리드 본딩 1~9월 주문 > 2025년 전체의 2배 · 4분기 매출 3분기와 비슷(±5%), 일부 고객이 2027년 상반기 증설에 맞춰 납기 요청 · 해석은 가설",
    {"y25": bar(300, 560, 400, 44), "t25": text(430, 340, "작년 한 해 주문", 34),
     "y26": bar(300, 860, 520, 44), "t26": text(1150, 520, "올해 1~9월 — 두 배 넘게", 36, "red"),
     "cal": card(560, 720, "calendar", "4분기 매출", "3분기와 비슷", w=320),
     "shift": dashed(740, 720, 1260, 720),
     "c27": card(1420, 720, "calendar-days", "2027년 상반기", "고객 증설에 맞춤", w=360),
     "lag": text(960, 870, "주문 → 매출 사이에 시차 — 해석(가설)", 36, "red", pen=True)},
    [B("올해 1월부터 9월까지 받은 하이브리드 본딩 주문이, 작년 한 해 주문의 두 배를 넘었습니다.",
       ["y25", "t25", "y26", "t26"], {"y26": "두 배를"}),
     B("다만 4분기 매출은 3분기와 비슷할 거라고 했습니다. 일부 고객이 장비를 2027년 상반기 증설에 맞춰 달라고 했기 때문입니다.",
       ["cal", "shift", "c27"], {"cal": "4분기", "c27": "2027년"}),
     B("주문은 쌓이는데 매출이 잡히는 때는 고객의 공장 일정이 정합니다. 쌓기의 매출은 이런 시차를 두고 들어온다는 것이 이 영상의 해석입니다.",
       ["lag"], {"lag": "공장 일정"})],
    dec("ratio", "motionboard", "'두 배 넘게'를 막대 길이로, 납기 미룸을 달력이 점선을 따라 옮겨 가는 것으로",
        "주문 크기와 매출 시차를 함께 — 좋은 숫자만 보지 않게",
        [("compare", "두 시점 크기는 막대가 빠름"), ("checklist", "시차는 움직임으로")],
        differs="아스테라 판은 매출 크기, 이 판은 주문 크기 + 시차")))

# ───────────────────────── 쌓기 ⑤ 열과 전기 ─────────────────────────
S.append(chapter(5, "열과 전기 — 쌓고 묶은 끝의 한계", "in_auth",
                 "칩을 쌓고 랙으로 묶을수록, 마지막에 남는 문제가 있습니다.", "flame"))

S.append(bite(
    "in_auth", "크리스 오스", "인텔 양산 공정 개발 책임자",
    "드와케시 팟캐스트 인텔 팹 견학 (2026.10.22 공개) · 의견",
    [("Thermals.", "열입니다."),
     {"from": 'The question is, thermals', "to": 'problems that we can go solve.', "ko": '문제는 열, 특히 3D 구조 소자에서 그걸 어떻게 다루느냐입니다. 그래서 시스템 수준의 분석·시뮬레이션 도구가 필요합니다. 이제 막 들여다보기 시작해 아직 초기 단계입니다. 열은 한계 요인이고 앞으로도 그렇겠지만, 풀 수 있는 문제입니다.'}],
    "같은 인텔 견학에서, 양산 공정 개발 책임자 크리스 오스는 메모리 위에 칩을 쌓을 때 열이 근본 문제냐는 물음에 이렇게 답했습니다.",
    "넓힘 완료(12-07, dwarkesh.com 녹취) — 처음·끝 단어(from/to)로 PC 받아쓰기에서 구간 찾기",
    "장 5 의 근거 — 공정 책임자가 직접 '열이 한계'", "왜 열이 한계가 되는지 의문"))

S.append(board(
    "쌓고 묶을수록 열이 좁은 곳에 몰린다",
    "라이너 포프, 드와케시 2026.05.22 ('에너지 대부분은 비트를 뒤집는 데') · 그록 LPX 완전 액체 냉각: 보도(StorageReview, 2026.03) · 열 흐름은 개념 그림",
    {"c1": card(600, 700, "microchip", "칩", w=300), "c2": card(600, 560, "microchip", "칩", w=300),
     "heat": path([[520, 470], [550, 400], [520, 340], [550, 280]], 10, 0.8),
     "heat2": path([[680, 470], [710, 400], [680, 340], [710, 280]], 10, 0.8),
     "fl": card(960, 330, "flame", "열이 몰림", w=260),
     "pipe": path([[380, 820], [380, 480], [820, 480], [820, 820]], 18, 1.2),
     "drop": card(1380, 560, "droplets", "바람 대신 물로", w=340),
     "lpx": text(1380, 760, "그록 LPX 랙 — 완전 액체 냉각 (보도)", 32, "muted")},
    [B("포프의 말로는 칩이 쓰는 에너지는 대부분 0과 1을 뒤집는 데 듭니다. 그렇게 쓴 전기는 결국 열로 나옵니다.",
       ["c1", "c2", "heat", "heat2"], {"heat": "열로"}),
     B("오스는 풀 수 있는 문제라고 덧붙였지만, 칩을 위로 쌓고 촘촘히 묶을수록 좁은 곳에 열이 몰리고 빠져나갈 길은 좁아집니다.", ["fl"], {"fl": "열이 몰리고"}),
     B("그래서 랙은 바람 대신 물로 식히는 쪽으로 가고 있습니다. 엔비디아의 그록 랙도 완전 액체 냉각으로 설계됐다고 보도됐습니다.",
       ["pipe", "drop", "lpx"], {"pipe": "물로", "lpx": "그록 랙도"})],
    dec("explain", "motionboard", "쌓인 칩 위로 피어오르는 열 선, 칩을 감싸는 물길 — '몰린다·식힌다'를 연기",
        "쌓기 → 열 → 액체 냉각의 인과를 한 판에서",
        [("cutaway3d", "dc-rack 세트에 냉각 사물이 없음(세트 추가는 사용자 시안 뒤)")])))

S.append(bite(
    "jh_tpw", "젠슨 황", "엔비디아 CEO",
    "드와케시 팟캐스트 (2026.04.15 공개) · 의견",
    [{"from": "So that's the flywheel. That's the reason why,", "to": 'We are the highest tokens per watt architecture in the world.', "ko": '그게 바로 선순환입니다. 첫째, 달러당 성능이 뛰어나 토큰 원가가 가장 낮습니다. 둘째, 와트당 성능이 세계 최고입니다. 파트너가 1기가와트 데이터센터를 지었다면, 그곳은 최대한의 토큰, 곧 최대한의 매출을 내야 합니다. 토큰을 최대한 많이 만들어 그 데이터센터의 매출을 극대화해야 합니다. 저희는 와트당 토큰이 세계에서 가장 많은 구조입니다.'}],
    "전기가 모자라면 칩을 재는 잣대도 바뀝니다. 젠슨 황은 4월 인터뷰에서 이렇게 말했습니다.",
    "넓힘 완료(12-07, dwarkesh.com 녹취) — 처음·끝 단어(from/to)로 PC 받아쓰기에서 구간 찾기",
    "장 5 의 두 번째 근거 — 전력이 한정일 때의 잣대를 범용 쪽 당사자가", "와트당 토큰이 무슨 뜻인지 의문"))

S.append(board(
    "같은 전기로 얼마나 많은 답을 — 와트당 토큰",
    "엔비디아 블로그(이안 벅) 2026.12.01: 베라 루빈(월 1,000랙 넘게 출하 중)은 그레이스 블랙웰보다 메가와트당 토큰 10배 — 회사 주장 · 해석은 가설",
    {"plug": card(330, 450, "plug", "같은 전기", w=280),
     "def": text(1100, 300, "와트당 토큰 = 같은 전기로 써 내는 답의 양", 40),
     "old": bar(560, 620, 470, 40), "to": text(900, 470, "그레이스 블랙웰", 34),
     "new": bar(560, 1160, 590, 40), "tn": text(1480, 590, "베라 루빈 — 10배 (회사 주장)", 34, "red"),
     "out": text(960, 800, "칩 바깥 — 전기를 들이고 열을 빼는 일이 중요해짐 (가설)", 38, "red", pen=True)},
    [B("와트당 토큰은 같은 전기로 써 내는 답의 양입니다. 전기가 정해져 있으면 이 숫자가 곧 매출이라는 게 황의 말입니다.",
       ["plug", "def"], {"plug": "같은 전기로", "def": "정해져"}),
     B("엔비디아는 12월 1일, 이미 한 달에 랙 1,000개 넘게 출하 중인 베라 루빈이 앞 세대 그레이스 블랙웰보다 메가와트당 토큰을 10배 낸다고 밝혔습니다. 회사의 주장입니다.",
       ["old", "to", "new", "tn"], {"old": "그레이스", "new": "10배"}),
     B("그래서 칩 바깥에서는 전기를 어떻게 들이고 열을 어떻게 빼느냐가 점점 더 중요해집니다. 이 영상의 해석입니다.", ["out"], {"out": "칩 바깥"})],
    dec("ratio", "motionboard", "10배를 막대 열 배 길이로 — 숫자는 이름표, '회사 주장' 표시", "와트당 토큰의 뜻과 그 크기를 그림으로",
        [("bignum", "큰 숫자 카드 대신 크기 그림 (12-07)")])))

S.append(board(
    "전압을 높이면 구리선이 가늘어진다 — 800볼트 직류",
    "같은 전력 = 전압 × 전류 · 엔비디아 개발자 블로그 2025.05.20(07.31 갱신): 800V 직류 구조, 전력 파트너 이튼·슈나이더 일렉트릭·버티브",
    {"thick": bar(300, 1100, 380, 70), "tk": text(1450, 380, "낮은 전압 — 굵은 구리", 36),
     "thin": bar(300, 1100, 560, 16), "tt": text(1450, 560, "800볼트 직류 — 가는 구리", 36, "red"),
     "zap": card(700, 760, "zap", "랙에 800볼트 직류", w=420),
     "pt": text(1400, 760, "전력 장비 파트너 — 이튼 · 슈나이더 · 버티브", 30, "muted")},
    [B("같은 전력을 보낼 때 전압을 높이면, 흐르는 전류가 줄어 구리선이 가늘어도 됩니다.",
       ["thick", "tk", "thin", "tt"], {"thin": "전압을 높이면"}),
     B("엔비디아가 랙에 800볼트 직류 전기를 들이는 구조를 내놓고, 이튼과 슈나이더, 버티브 같은 전력 장비 회사를 파트너로 꼽은 이유입니다.",
       ["zap", "pt"], {"zap": "800볼트", "pt": "파트너로"})],
    dec("explain", "motionboard", "굵은 선 → 가는 선, 두께가 '전류가 준다'를 연기", "800V 직류가 왜 나오는지 원리로",
        [("cutaway3d", "전력 사물이 세트에 없음")])))

S.append(board(
    "전기와 냉각의 길목 — 버티브, 그리고 한국의 LS일렉트릭",
    "버티브 3분기 보도자료 (2026.10.28): 유기 주문 +100% 넘음, 800V·액체 냉각 비중은 미공개 · LS일렉트릭: LG유플러스와 베라 루빈용 800V 직류 실증 MOU(2026.07.21 보도), 3분기 북미 매출 분기 최대(2026.10.21 보도) — 엔비디아와 직접 계약 아님",
    {"vt": card(360, 330, "factory", "버티브", "전력·냉각 장비", w=320),
     "o1": bar(620, 820, 300, 40), "o1t": text(720, 250, "1년 전 주문", 30),
     "o2": bar(620, 1030, 380, 40), "o2t": text(1300, 380, "올해 3분기 — 두 배 넘게", 34, "red"),
     "unk": dashed(620, 460, 1500, 460), "ut": text(1060, 500, "이 가운데 800V·액체 냉각 몫 — 밝히지 않음", 32, "muted"),
     "ls": card(360, 720, "building-2", "LS일렉트릭", "한국", w=320),
     "mou": text(1060, 680, "LG유플러스와 베라 루빈용 800V 직류 실증 협약 (보도)", 32),
     "na": text(1060, 760, "3분기 북미 매출 분기 최대 (보도)", 32, "red")},
    [B("버티브의 3분기 유기 주문, 즉 인수한 회사 몫을 뺀 주문은 1년 전보다 두 배를 넘었습니다.",
       ["vt", "o1", "o1t", "o2", "o2t"], {"o2": "두 배를"}),
     B("다만 버티브는 이 가운데 800볼트나 액체 냉각이 얼마인지 밝히지 않았습니다. 그래서 구조 변화 덕분이라고 단정할 수는 없습니다.",
       ["unk", "ut"], {"unk": "밝히지"}),
     B("한국에서는 LS일렉트릭이 LG유플러스와 베라 루빈용 800볼트 직류 실증 협약을 맺었고, 3분기 북미 매출이 분기 최대였다고 보도됐습니다. 엔비디아와의 직접 계약은 아닙니다.",
       ["ls", "mou", "na"], {"ls": "LS일렉트릭이", "na": "북미"})],
    dec("ratio", "motionboard", "주문 두 배를 막대로, 미공개 몫은 빈 점선으로 — 숫자가 무엇을 말하고 무엇을 말하지 않는지 함께",
        "전력·냉각 길목의 크기와 한계(비중 미공개)를 함께 듣는다",
        [("compare", "회사 둘의 항목이 서로 달라 표가 안 맞음")],
        differs="와트당 토큰 판은 기술 크기, 이 판은 길목 회사 숫자")))

# ───────────────────────── 뒤집기 ─────────────────────────
S.append(chapter(6, "갈리는 곳 — 특화냐 범용이냐", "pope_tapeout",
                 "여기까지 보면 특화 칩의 시대가 오는 것처럼 들립니다. 그런데 특화를 말하는 쪽에서도 조건을 붙입니다.", "scale"))

S.append(bite(
    "pope_tapeout", "라이너 포프", "MatX CEO · 전 구글 TPU 설계",
    "드와케시 팟캐스트 'Chip design from the bottom up' (2026.05.22 공개) · 의견",
    [{"from": 'Anything you can express in an FPGA you can', "to": "You don't want to pay that tape-out cost every time.", "ko": 'FPGA 로 표현할 수 있는 건 맞춤 칩(ASIC)으로도 다 표현할 수 있습니다. ASIC 이 FPGA 보다 대략 10배 싸고 전력 효율도 좋습니다. 대신 첫 FPGA 는 1만 달러인데, 첫 ASIC 은 테이프아웃 전체가 필요해서 3천만 달러가 듭니다. FPGA 가 맞는 경우는 지연이 정해져 있고 빠르고 병렬성이 높아야 하는데, 할 일이 매달처럼 자주 바뀔 때입니다. 그때마다 테이프아웃 비용을 낼 수는 없으니까요.'}],
    "포프는 5월 인터뷰에서, 맞춤 칩(ASIC)과 다시 짜서 쓰는 칩(FPGA)을 견주며 이렇게 설명했습니다.",
    "넓힘 완료(12-07, dwarkesh.com 녹취) — 처음·끝 단어(from/to)로 PC 받아쓰기에서 구간 찾기",
    "뒤집기 — 특화를 말하는 쪽 스스로의 조건을 본인 목소리로", "특화가 늘 이기는 게 아니라는 것을 듣는다"))

S.append(board(
    "할 일이 굳었나, 자주 바뀌나",
    "라이너 포프, 드와케시 2026.05.22 (ASIC 테이프아웃 약 3천만 달러 vs FPGA) · 젠슨 황, 드와케시 2026.04.15 (알고리즘이 바뀌니 범용) · 둘을 잇는 것은 이 영상의 연결 · 눈금은 개념 그림",
    {"few": comb(260, 420, 2, 260), "tf": text(1250, 400, "몇 년씩 그대로 → 전용 칩이 싸고 빠름", 36),
     "many": comb(260, 640, 8, 80), "tm": text(1250, 620, "자주 바뀜 → 다시 짜는 유연한 칩이 나음", 36, "red"),
     "sc": card(960, 820, "scale", "같은 저울 — 얼마나 자주 바뀌나", w=640)},
    [B("칩을 새로 찍는 데는 한 번에 큰돈이 듭니다. 할 일이 몇 년씩 그대로라면 그 일만 하는 전용 칩이 싸고 빠릅니다.",
       ["few", "tf"], {"few": "큰돈이", "tf": "몇 년씩"}),
     B("할 일이 자주 바뀌면, 바뀔 때마다 새로 찍어야 하니 다시 짜서 쓸 수 있는 유연한 칩이 낫습니다.", ["many", "tm"], {"many": "자주 바뀌면"}),
     B("포프가 든 예는 FPGA 같은 다시 짜는 칩이지만, 기준은 젠슨 황이 범용을 말한 이유, 알고리즘이 계속 바뀐다는 것과 같은 저울 위에 있습니다. 이건 저희의 연결입니다.", ["sc"], {"sc": "같은 저울"})],
    dec("explain", "motionboard", "시간 줄 위 눈금 수(바뀐 횟수)가 '굳었나·자주 바뀌나'를 연기", "두 결론이 하나의 저울(변화 속도) 위에 있음을 본다",
        [("versus", "맞대기 전에 기준부터 — versus 는 다음 판")])))

S.append(board(
    "확인된 한 줄 — 나누는 선은 모델의 모양을 따라간다",
    "엔비디아·세레브라스 보도자료 2026.12.01: 2027년 베라 루빈 NVL72·CS-4/CS-5 로 확장, 어텐션–FFN 나누기 검토 · 모델 그림은 개념",
    {"l1": card(560, 330, "layers", "어텐션", w=300), "l2": card(560, 470, "layers", "FFN", w=300),
     "l3": card(560, 610, "layers", "어텐션", w=300), "l4": card(560, 750, "layers", "FFN", w=300),
     "now": dashed(300, 880, 820, 880), "nt": text(1250, 330, "지금: 질문 읽기 | 답 쓰기 사이를 나눔", 34),
     "cut": dashed(980, 300, 980, 820), "ct": text(1400, 470, "2027 검토: 어텐션 | FFN 사이도", 34, "red"),
     "mean": text(1400, 700, "모델 구조가 바뀌면 → 나누는 선도 다시", 36, "red", pen=True)},
    [B("12월 1일 발표에는 한 줄이 더 있습니다. 2027년에는 나누는 선을 모델 안쪽, 어텐션과 FFN 이라는 두 부품 사이에도 긋는 것을 검토한다는 겁니다.",
       ["l1", "l2", "l3", "l4", "now", "nt", "cut", "ct"], {"nt": "한 줄이", "cut": "어텐션과 FFN"}),
     B("칩을 어디서 나누느냐가 모델이 어떻게 생겼느냐를 따라간다는 뜻입니다. 모델 구조가 바뀌면, 나누는 선도, 그 칸에 맞춘 전용 칩도 다시 그려야 합니다.",
       ["mean", {"swap": "l2", "text": "새 부품?", "t": "구조가 바뀌면"}], {"mean": "따라간다"})],
    dec("turn", "motionboard", "뒤집기 = 확인된 사실 하나(12-01 원문) — 모델 층을 쌓고 점선이 층 사이로 옮겨 가는 동작이 '선이 모델을 따라간다'를 연기",
        "특화 칩의 칸은 모델 구조에 묶여 있다는 것을 사실로 본다",
        [("zoomshot", "이 문장의 영어 원문 글자를 팩트시트에 옮겨 두지 않음 — 원문 캡처 뒤 바꿀 수 있음")])))

S.append({
    "type": "versus", "insight": True, "title": "갈리는 가정 — 모델 구조는 얼마나 빨리 바뀌나",
    "label": "라이너 포프: 드와케시 2026.05.22 · 젠슨 황: 드와케시 2026.04.15 · 포프는 황을 직접 반박하지 않음 · 의견이며 사실이 아닙니다",
    "even": True,
    "left": {"value": "할 일이 굳으면 전용 칩이 싸고 빠르다", "label": "라이너 포프 · MatX CEO (5월 인터뷰)", "icon": "microchip"},
    "right": {"value": "알고리즘이 바뀌니 범용으로 프로그래밍할 수 있어야", "label": "젠슨 황 · 엔비디아 CEO (4월 인터뷰)", "icon": "cpu"},
    "beats": [
        {"say": "두 판단을 나란히 놓겠습니다. 포프가 황에게 직접 답한 말은 아니고, 각자 자기 답대로 칩을 만들고 있습니다."},
        {"question": "갈리는 가정 — 모델 구조는 얼마나 빨리 바뀌나",
         "say": "갈리는 가정은 모델 구조가 얼마나 빨리 바뀌느냐입니다. 몇 년씩 그대로면 포프 쪽에, 자주 바뀌면 황 쪽에 무게가 실린다는 것이 이 영상의 가설입니다."},
        {"say": "엔비디아가 답 쓰는 칸을 특화 칩에 내준 것도, 그 칸의 일만큼은 당분간 굳어 있다고 본 행동으로 읽을 수 있습니다. 이것도 해석입니다.",
         "hold": "맞대기 판 그대로 두고 해석 한 줄을 듣는 박자 — 새 그림을 띄우면 두 결론에서 눈이 떠남"}],
    "decide": dec("compare", "versus", "같은 질문에 반대 결론 둘을 같은 무게로 — 갈리는 가정을 질문 줄로",
                  "두 사람이 하나의 가정(모델 변화 속도)에서 갈린다는 것을 가져간다",
                  [("motionboard", "두 결론을 같은 틀·같은 무게로 놓는 데는 좌우 고정 판")])})

# ───────────────────────── 닫기 ─────────────────────────
S.append(board(
    "답 — 옮기는 거리를 줄이는 쪽으로, 돈은 칩 사이와 랙 둘레로",
    "이 영상의 해석(가설) · 근거: 아스테라랩스(2026.11.03)·베시(2026.10.22)·버티브(2026.10.28) 3분기 보도자료",
    {"road": path([[200, 420], [1720, 420]], 12, 1.2),
     "c1": card(330, 420, "split", "나누기", w=230), "c2": card(645, 420, "network", "묶기", w=230),
     "c3": card(960, 420, "layers-3", "쌓기", w=230), "c4": card(1275, 420, "droplets", "식히기", w=230),
     "c5": card(1590, 420, "zap", "전기", w=230),
     "mv": text(960, 600, "칩 안 → 칩 사이 → 랙 둘레", 42, "red"),
     "r1": text(460, 700, "묶는 스위치 — 아스테라랩스", 32), "r2": text(960, 760, "쌓는 장비 — 베시", 32),
     "r3": text(1460, 700, "전기·냉각 — 버티브 · LS일렉트릭(보도)", 32),
     "cond": text(960, 870, "칩 안쪽은 조건부 — 모델이 굳으면 전용, 자주 바뀌면 범용", 36, "red", pen=True)},
    [B("처음 질문으로 돌아가겠습니다. AI 칩은 앞으로 어떻게 바뀔까요?", ["road"], {"road": "어떻게"}),
     B("데이터를 옮기는 거리를 줄이는 쪽으로 바뀝니다. 일을 나누고, 랙으로 묶고, 위로 쌓고, 그 끝에서 열과 전기가 한계가 됩니다.",
       ["c1", "c2", "c3", "c4", "c5"], {"c1": "거리를", "c2": "랙으로", "c3": "위로 쌓고", "c4": "열과", "c5": "전기가"}),
     B("그래서 매출이 커질 수 있는 길목도 칩 사이와 랙 둘레로 번집니다. 묶는 스위치, 쌓는 장비, 전기와 냉각. 아스테라랩스와 베시, 버티브의 3분기 숫자가 그 방향을 가리킨다는 것이 이 영상의 가설입니다.",
       ["mv", "r1", "r2", "r3"], {"mv": "칩 사이와", "r1": "묶는 스위치", "r3": "아스테라랩스와"}),
     B("칩 안쪽을 누가 차지하느냐에는 조건이 붙습니다. 모델 구조가 굳으면 포프 같은 전용 칩에, 자주 바뀌면 엔비디아 같은 범용 칩에 무게가 실립니다.",
       ["cond"], {"cond": "조건이"})],
    dec("answer", "motionboard", "처음 질문에 조건 붙은 한 줄 답 — 다섯 고리를 한 줄 길 위의 다섯 사물로 다시 세우고, 길목 회사를 그 아래에",
        "답(옮기는 거리) + 길목(칩 사이·랙 둘레) + 조건(모델 변화 속도)을 들고 간다",
        [("checklist", "체크리스트 여러 장으로 끝내지 않음(11-29)"), ("kinetic", "큰 글자 연출 안 씀")])))

S.append({
    "type": "checklist", "title": "답을 먼저 알려 줄 신호 하나", "skin": "dark-doc", "x": 150, "text_w": 880,
    "label": "엔비디아·세레브라스 보도자료 (2026.12.01) — 2027년 확장·어텐션–FFN 나누기 '검토' · 틀릴 경우는 이 영상의 가설",
    "rows": [
        {"label": "2027년 엔비디아·세레브라스가 모델 안쪽(어텐션–FFN)까지 나눠 맡기나", "state": "warn", "t": "2027년"},
        {"label": "틀릴 경우: 메모리가 예상보다 크게 좋아져 나눌 이유가 줄어듦", "state": "ok", "t": "틀릴 수"}],
    "pics": [{"t": "2027년", "kind": "lamps", "items": [
        {"t": "2027년", "icon": "search", "text": "나누는 선이 모델 안쪽까지?", "tag": "신호", "side": "warn"},
        {"t": "틀릴 수", "icon": "memory-stick", "text": "메모리가 크게 좋아지면", "tag": "틀릴 경우"}]}],
    "beats": [
        {"say": "볼 신호는 하나, 2027년에 엔비디아와 세레브라스가 모델 안쪽까지 나눠 맡기는지입니다. 그러면 특화 칩의 칸이 늘어납니다.", "upto": 1},
        {"say": "반대로 이 판단이 틀릴 수 있는 곳은 메모리입니다. 포프의 예상과 달리 메모리가 크게 좋아지면, 일을 나눌 이유 자체가 줄어듭니다.", "upto": 2}],
    "decide": dec("signal", "checklist", "닫기의 신호는 한 장만 — 줄은 말할 때 하나씩, 그림은 꺼져 있던 신호 카드가 켜지는 lamps",
                  "다음에 무엇을 보면 답이 먼저 보이는지 하나만 들고 간다",
                  [("motionboard", "신호 줄은 한눈에 보기 판이 맞음")])})

S.append({"type": "outro", "title": "AI 칩은 옮기는 거리를 줄이는 쪽으로 — 돈은 칩 사이·랙 둘레로 번진다 (가설)",
          "sub": "출처는 설명란에 · 투자 권유가 아닙니다", "dark": True,
          "beats": [{"say": "칩의 모양을 정하는 건 계산이 아니라 옮기는 비용이었습니다. 그 비용을 줄이는 자리마다 새 길목이 생기고 있습니다."}]})

# 장·번호
ch = 0
for i, s in enumerate(S, 1):
    s["id"] = i
    if s["type"] == "chapter":
        ch = int(s["num"])
    s["chapter"] = ch

SPEC = {
    "asof": "2026년 12월 7일",
    "opinion_tag": False,
    "title": "라이너 포프 \"옮기는 비용이 계산보다 몇 배 비싸다\" — AI 칩은 앞으로 어떻게 바뀌나, 누구의 매출이 커지나",
    "brand": "market",
    "zoom": "off",
    "core_message": "AI 칩의 모양은 계산이 아니라 데이터를 옮기는 비용이 정한다(라이너 포프, 2026-05). 그래서 칩은 옮기는 거리를 줄이는 쪽으로 바뀐다 — 추론을 질문 읽기와 답 쓰기로 나누고(엔비디아·세레브라스 12-01), 묶는 단위를 랙으로 키우고(NVLink 72 → 1,000+ 계획), 위로 쌓고(접점 간격 130 → 25µm), 끝에서 열과 전기에 막힌다. 길목의 매출은 칩 사이와 랙 둘레로 번지는 중(아스테라 +154%, 베시 하이브리드 본딩 주문 2배+, 버티브 유기 주문 2배+ — 가설). 칩 안쪽을 전용(포프)과 범용(황) 중 누가 차지하느냐는 모델 구조가 얼마나 빨리 바뀌느냐에 달렸다.",
    "question": "AI 칩은 앞으로 어떻게 바뀌나 — 그 길목에서 누구의 매출이 커질 수 있나?",
    "logic": [
        "열기: 포프 '옮기는 비용이 계산보다 몇 배'(5월) → 황 '범용 구조'(4월) → 12-01 엔비디아가 일을 나눠 세레브라스에 맡김(원문) → 말과 행동 → 질문 + 돈이 번지는 지도",
        "① 왜 지금 모양: 계산은 키우고 옮기기는 그대로 → 시스톨릭 어레이·TPU/GPU → '모든 층에서'",
        "② 메모리 벽: 한 토큰마다 전부 실어 옴(20ms) → 프리필/디코드 → 황 '그록을 CUDA 안으로' → 나누기(엔비디아+세레브라스·그록) vs 섞기(MatX) — 매출 숫자는 아직 없음",
        "③ 잇기: '랙 하나가 층 크기를 정함' → 3D 랙 → 연결 8배·72→1,000+ → 아스테라 Scorpio X 원문·2.5배 / ④ 쌓기: 오스본 25µm → 옆 vs 위 → 간격·27배 → 베시 215대·주문 2배+·시차",
        "⑤ 열과 전기: 오스 '열은 한계' → 열이 몰림·액체 냉각 → 황 '와트당 토큰' → 10배(회사 주장) → 800V → 버티브·LS일렉트릭",
        "뒤집기·닫기: 포프 '테이프아웃 비용' → 굳었나·바뀌나 → 12-01 어텐션–FFN 나누기 검토(확인) → versus(모델 변화 속도) → 조건부 답 → 신호 하나 → 흰 끝 화면",
    ],
    "compare_to": [
        {"value": "한 묶음의 GPU 수 8배 (호퍼→블랙웰)", "to": "GPU 하나의 메모리 대역폭 세대마다 1.5~2배"},
        {"value": "NVLink 1,000개 넘게 (계획)", "to": "지금 72개"},
        {"value": "접점 간격 25µm (양산)", "to": "15년 전 130~150µm"},
        {"value": "아스테라랩스 3분기 매출 약 2.5배", "to": "1년 전"},
        {"value": "베시 하이브리드 본딩 1~9월 주문", "to": "2025년 한 해 주문의 2배 넘게"},
        {"value": "베라 루빈 메가와트당 토큰 10배 (회사 주장)", "to": "그레이스 블랙웰"},
    ],
    "analogies": [
        {"a": "창고에서 계산기까지 트럭 왕복", "b": "한 토큰마다 HBM 에서 모델 전체를 읽음"},
        {"a": "바둑판처럼 깐 계산기, 옆 칸으로 넘기기", "b": "시스톨릭 어레이"},
        {"a": "옆집 대신 위층", "b": "칩을 위로 쌓는 하이브리드 본딩"},
    ],
    "past_cases": [],
    "glossary": [
        {"term": "TPU", "plain": "구글이 만든 AI 전용 칩"},
        {"term": "GPU", "plain": "같은 계산을 한꺼번에 많이 하는 칩 — 지금 AI 계산의 중심(엔비디아)"},
        {"term": "행렬 곱셈", "plain": "숫자 표 두 개를 곱하는 계산 — AI 계산의 대부분"},
        {"term": "시스톨릭 어레이", "plain": "계산기를 바둑판처럼 깔고 숫자를 옆 칸으로 넘기며 쓰는 구조"},
        {"term": "토큰", "plain": "AI 가 한 번에 써 내는 낱말 조각"},
        {"term": "HBM", "plain": "칩 옆에 쌓아 붙인 큰 고속 메모리"},
        {"term": "SRAM", "plain": "칩 안에 있는 아주 빠르지만 작은 메모리"},
        {"term": "KV 캐시", "plain": "앞에서 나눈 대화를 기억해 두는 메모 — 대화가 길수록 커짐"},
        {"term": "메모리 벽", "plain": "계산은 빨라지는데 메모리에서 데이터를 가져오는 길이 따라오지 못하는 것"},
        {"term": "프리필 / 디코드", "plain": "질문을 한꺼번에 읽는 단계 / 답을 한 토큰씩 써 내는 단계"},
        {"term": "CUDA", "plain": "엔비디아 칩을 돌리는 소프트웨어 바탕"},
        {"term": "랙", "plain": "서버·GPU 를 꽂아 둔 사람 키만 한 장"},
        {"term": "NVLink / NVL72", "plain": "엔비디아 GPU 끼리 묶는 빠른 연결 / GPU 72개를 한 몸처럼 묶은 랙"},
        {"term": "전문가 층", "plain": "모델 안에서 일을 나눠 맡는 여러 '전문가' 부분이 모인 층"},
        {"term": "호퍼 / 블랙웰 / 베라 루빈", "plain": "엔비디아 GPU 세대 이름(앞 → 뒤)"},
        {"term": "접점 간격(피치)", "plain": "칩과 칩을 잇는 점 사이의 거리 — 좁을수록 같은 넓이에 길이 많음"},
        {"term": "하이브리드 본딩", "plain": "칩끼리 아주 촘촘한 접점으로 바로 붙이는 방식"},
        {"term": "포베로스", "plain": "인텔의 칩 쌓기 기술 이름"},
        {"term": "와트당 토큰", "plain": "같은 전기로 AI 가 써 내는 답의 양"},
        {"term": "800V 직류", "plain": "랙에 높은 전압의 직류로 전기를 보내 구리선을 줄이는 방식"},
        {"term": "유기 주문", "plain": "인수한 회사 몫을 뺀 주문"},
        {"term": "테이프아웃", "plain": "칩 설계를 끝내 공장에 넘기는 일 — 한 번에 큰 비용"},
        {"term": "어텐션 / FFN", "plain": "모델 안의 두 부품 — 앞뒤 말의 관계를 보는 부분 / 낱말마다 계산하는 부분"},
    ],
    "package": {
        "title": "AI 칩은 앞으로 어떻게 바뀌나 — 전 구글 TPU 설계자의 원리 하나로 본 길목",
        "title_options": [
            "AI 칩은 앞으로 어떻게 바뀌나 — 전 구글 TPU 설계자의 원리 하나로 본 길목",
            "라이너 포프 \"옮기는 비용이 계산보다 몇 배 비싸다\" — AI 칩의 다음 모양",
            "범용을 말한 엔비디아가 일을 쪼갰다 — AI 칩은 어디로 가나",
        ],
        "title_why": ["주어 + 질문(사용자 요청 그대로)", "인물 + 따옴표 결론", "말과 행동의 어긋남"],
        "_note": "D4 전 초안 — 썸네일 A/B/C 는 영상 통과 뒤",
    },
    "footage": FOOTAGE,
    "direction": {
        "pick": "hybrid-causal — 원리 하나(옮기는 비용)를 다섯 고리로 따라가는 구성, 장마다 근거(원본) → 의문 → 설명(동사를 연기하는 그래픽) → 확인(원문·숫자)",
        "over": [{"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                 {"id": "moneycrew", "why_not": "평면 인포그래픽만으로는 원본 발언 맞대기를 들려줄 수 없음"}],
        "vocabulary": ["bite", "motionboard", "zoomshot", "cutaway3d", "versus", "checklist", "chapter", "outro"],
        "refs": ["manual/templates/market-analysis.md", "DESIGN.md", "projects/20261201-market-deep-asic/02_script/hybrid.json"],
        "why": "질문이 '앞으로 어떻게 바뀌나 → 누구의 매출'이라 원리 → 구조 → 길목 회사 숫자 순서로, 두 사람의 엇갈린 판단은 뒤집기에서 하나의 가정으로 모음",
        "intent": "시청자는 '옮기는 비용' 하나로 다섯 변화를 이해하고, 길목(연결 스위치·접합 장비·전력·냉각)과 갈리는 조건(모델 변화 속도), 볼 신호 하나를 들고 간다",
    },
    "scenes": S,
}

if __name__ == "__main__":
    out = HERE / "hybrid.json"
    out.write_text(json.dumps(SPEC, ensure_ascii=False, indent=1), encoding="utf-8")
    n_say = sum(len(b.get("say", "")) for s in S for b in s.get("beats", []))
    print(f"{out} — 장면 {len(S)} · 내레이션 {n_say}자 · 원본 발언 {sum(1 for s in S if s['type'] == 'bite')}")
