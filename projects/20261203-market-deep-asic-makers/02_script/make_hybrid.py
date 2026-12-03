"""ASIC 2부작 1편 — 브로드컴 vs 마벨, 구글 TPU·아마존 트레이니엄은 누가 만드나 (2026-12-03)

실행: python projects/20261203-market-deep-asic-makers/02_script/get_sources.py   (원본 구간 받기 + 받아쓰기)
      python scripts/deep_20261203_asic_makers/capture_docs.py                 (공시·발표 원문 화면)
      python projects/20261203-market-deep-asic-makers/02_script/make_hybrid.py (hybrid.json · cuts.json · 발언 구간 mp4)
틀: projects/20261201-market-deep-asic/02_script/make_hybrid.py (12-02 사용자 통과본) — 기승전결 09 §5-00
근거: 01_research/factsheet.md · 의도: 02_script/intent.md
뺀 것: 브로드컴 8-K 원문 확대(SEC 가 자동 브라우저를 막음 — 우회하지 않음, 설명 장면 라벨에 출처),
       알칩의 트레이니엄3 수주설(원문 확인 실패), 구글의 앤트로픽 400억 투자(1차 미확인).
"""
import json
import re
import subprocess
from difflib import SequenceMatcher
from pathlib import Path

P = Path(__file__).resolve().parents[1]
FD = P / "04_assets/footage"
SRC = FD / "_src"
OPN = "의견이며 사실이 아닙니다 · "

HT, HT_ROLE = "혹 탄", "브로드컴 CEO"
MM, MM_ROLE = "맷 머피", "마벨 CEO"
MG, MG_ROLE = "맷 가먼", "AWS(아마존 클라우드) CEO · 12월 1일 리인벤트"

# name: 받은 구간 파일(_src/<name>.mp4, get_sources.py) — off = 그 파일의 시작이 원본 영상에서 몇 초인지
SOURCES = {
    "tan_cot": {"vf": "crop=1138:640:71:0,scale=1920:1080", "vid": "CaK1eNKF9nY", "off": 90.0, "who": HT, "rights": "broadcast", "max": 20.5,
                "credit": "Bloomberg Live 공식 채널 (YouTube) · 2026.06.05 공개(현지)", "title": "Broadcom CEO on the Biggest AI Chip Bets", "date": "2026-06-05 (현지)"},
    "tan_div": {"vf": "crop=1138:640:71:0,scale=1920:1080", "vid": "CaK1eNKF9nY", "off": 1030.0, "who": HT, "rights": "broadcast", "max": 20.5,
                "credit": "Bloomberg Live 공식 채널 (YouTube) · 2026.06.05 공개(현지)", "title": "Broadcom CEO on the Biggest AI Chip Bets", "date": "2026-06-05 (현지)"},
    "mm_next": {"vf": "crop=1067:600:107:0,scale=1920:1080", "vid": "KIz7svOhq4s", "off": 195.0, "who": MM, "rights": "company", "max": 60,
                "credit": "Marvell Technology 공식 채널 (YouTube, Six Five Summit 출연분) · 2026.09.14 공개(현지)", "title": "Marvell CEO Matt Murphy on the Next Wave of AI Infrastructure", "date": "2026-09-14 (현지)"},
    "mm_know": {"vf": "crop=1067:600:107:0,scale=1920:1080", "vid": "KIz7svOhq4s", "off": 915.0, "who": MM, "rights": "company", "max": 60,
                "credit": "Marvell Technology 공식 채널 (YouTube, Six Five Summit 출연분) · 2026.09.14 공개(현지)", "title": "Marvell CEO Matt Murphy on the Next Wave of AI Infrastructure", "date": "2026-09-14 (현지)"},
    "mm_attach": {"vf": "crop=1067:600:107:0,scale=1920:1080", "vid": "KIz7svOhq4s", "off": 1015.0, "who": MM, "rights": "company", "max": 60,
                  "credit": "Marvell Technology 공식 채널 (YouTube, Six Five Summit 출연분) · 2026.09.14 공개(현지)", "title": "Marvell CEO Matt Murphy on the Next Wave of AI Infrastructure", "date": "2026-09-14 (현지)"},
    "mm_zero": {"vf": "crop=1067:600:107:0,scale=1920:1080", "vid": "KIz7svOhq4s", "off": 1188.0, "who": MM, "rights": "company", "max": 60,
                "credit": "Marvell Technology 공식 채널 (YouTube, Six Five Summit 출연분) · 2026.09.14 공개(현지)", "title": "Marvell CEO Matt Murphy on the Next Wave of AI Infrastructure", "date": "2026-09-14 (현지)"},
    "gar_trn": {"vid": "Q4zmoZfJdEs", "off": 1715.0, "who": MG, "rights": "company", "max": 60,
                "credit": "Amazon Web Services 공식 채널 (YouTube, re:Invent 2026 CEO 키노트) · 2026.12.02 공개(현지)", "title": "AWS re:Invent 2026 - CEO Keynote with Matt Garman", "date": "2026-12-01 키노트 (현지)"},
    "mm_books": {"vf": "crop=871:490:200:0,scale=1920:1080", "vid": "8Lz9unzEW4g", "off": 25.0, "who": MM, "rights": "broadcast", "max": 20.5,
                 "credit": "CNBC Television 공식 채널 (YouTube, Mad Money) · 2025.12.10 공개(현지) — 1년 전 발언", "title": "'Those orders are in the books,' says Marvell CEO on lost business speculation", "date": "2025-12-10 (현지)"},
}
_W = {}


def words_of(src):
    if src not in _W:
        _W[src] = [w for s in json.loads((SRC / f"{src}.tr.json").read_text(encoding="utf-8")) for w in s["words"]]
    return _W[src]


def _n(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())


def find(words, text, after=0.0):
    """text 와 가장 비슷한 연속 단어 구간 (after 초 뒤에서) → (시작, 끝, 일치도)."""
    q = [_n(t) for t in text.split() if _n(t)]
    idx = [i for i, w in enumerate(words) if w["s"] >= after - 0.05]
    w = [_n(words[i]["w"]) for i in idx]
    best = (0.0, 0, 0)
    for size in range(max(1, len(q) - 3), len(q) + 4):
        for i in range(0, max(1, len(w) - size + 1)):
            sc = SequenceMatcher(None, q, w[i:i + size]).ratio()
            if sc > best[0]:
                best = (sc, i, i + size - 1)
    sc, i, j = best
    return words[idx[i]]["s"], words[idx[min(j, len(idx) - 1)]]["e"], sc


footage, cuts, LOW = {}, {}, []


def jclip(key, src, subs):
    """subs = [(원문 한 문장, 번역)] — 받아쓰기에서 문장 위치를 찾아 그 구간만 자른다. 방송 인용은 20초 이내, 회사 공식은 45초 이내."""
    S_ = SOURCES[src]
    W = words_of(src)
    spans, t = [], 0.0
    for en, _ in subs:
        a, b, sc = find(W, en, t)
        if sc < 0.6:
            LOW.append((key, en[:50], round(sc, 2)))
        spans.append((a, b))
        t = b
    a, b = spans[0][0], spans[-1][1]
    assert b - a <= S_["max"], (key, round(b - a, 1))
    pa, pb = max(0.0, a - 0.5), b + 0.5
    oa, ob = pa + S_["off"], pb + S_["off"]
    footage[key] = {"file": f"{key}.mp4", "url": f"https://www.youtube.com/watch?v={S_['vid']}",
                    "start": f"{int(oa // 60)}:{oa % 60:04.1f}", "end": f"{int(ob // 60)}:{ob % 60:04.1f}",
                    "who": S_["who"], "rights": S_["rights"], "credit": S_["credit"], "title": S_["title"], "date": S_["date"],
                    "license": "인용 · 공식 채널 · 한 구간 20초 이내" if S_["rights"] == "broadcast" else "회사 공식 채널 원본 · 출처 표시"}
    out = FD / f"{key}.mp4"
    if not out.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{pa:.2f}", "-i", str(SRC / f"{src}.mp4"), "-t", f"{pb - pa:.2f}",
                        "-vf", S_.get("vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2"),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", str(out)], check=True)
    sub = [{"t": round(s - a, 2), "en": en, "ko": ko} for (s, _), (en, ko) in zip(spans, subs)]
    return {"src": key, "lang": "en", "cuts": [{"find": u["en"], "ko": u["ko"]} for u in sub]}, \
        [{"key": sub[0]["en"], "start": round(a - pa, 2), "end": round(b - pa, 2), "score": 1, "subs": sub}]


DIFFERS = {10: "#2·#7 은 관계(누가 누구에게 맡기나)라 카드·화살표, 여기는 칩 안의 자리(어디에 있고 무슨 일)라 3D — 템플릿 §2 '쓴다' 1·2",
           24: "#2·#7 은 관계 카드, 여기는 보드 위 자리(본체 둘레)라 3D — 템플릿 §2 '쓴다' 1",
           27: "#2·#7 은 관계 카드, 여기는 전기 → 빛이 바뀌는 자리라 3D — 템플릿 §2 '쓴다' 1",
           18: "#4 는 두 회사 같은 항목을 맞대는 표(compare), 여기는 아마존이 직접 밝힌 숫자 한 줄을 원문 그대로 — 비교 대상이 아니라 1차 출처의 문장 자체가 근거라서",
           25: "#4 는 두 회사 비교 표, 여기는 한 회사 세 분기의 같은 단위 흐름이라 막대",
           32: "#29 은 말과 행동 두 덩어리를 나란히 맞대는 무대, 여기는 같은 무게의 확인 항목 셋을 날짜 기준으로 하나씩 — 맞대기가 아니라 목록",
           33: "#29 은 말과 행동 맞대기 무대, 여기는 서로 다른 반례 셋을 같은 무게로 — 목록"}
DOCS = {
    "src_mrvl_goog": ("https://investor.marvell.com/sec-filings/all-sec-filings/content/0001193125-26-356217/d412696d8k.htm",
                      "마벨 8-K 공시 (2026.08.19, 회사 IR 게시본) — 구글과의 맞춤 칩 계약·워런트 원문 일부 · 인용"),
    "src_mrvl_ip": ("https://investor.marvell.com/_assets/_66a7e50d71ac3b2b30ddb5dd8cbb4a38/marvell/db/3734/35446/presentation/2026_12_01_Marvell_Q3_FY27_financial_business_results_FINAL.pdf",
                    "마벨 3분기 FY27 실적 자료 p.6 (2026.12.01) · 인용"),
    "src_mrvl_lite": ("https://investor.marvell.com/sec-filings/all-sec-filings/content/0001193125-26-442714/d81187dex991.htm",
                      "마벨·루멘텀 합병 발표 보도자료 (8-K 첨부 99.1, 2026.11.02) 원문 일부 · 인용"),
    "src_aws_trn4": ("https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip", "아마존 발표 'Trainium3SR' (2026.12.01) 원문 일부 · 인용"),
    "src_aws_rate": ("https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip", "아마존 발표 'Trainium3SR' (2026.12.01) 원문 일부 · 인용"),
    "src_aws_bedrock": ("https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip", "아마존 발표 'Trainium3SR' (2026.12.01) 원문 일부 · 인용"),
    "src_tf_sell": ("https://www.trendforce.com/news/2026/11/30/news-amazon-reportedly-pushes-direct-ai-chip-sales-to-rival-nvidia-tsmc-3nm-capacity-could-pose-a-challenge/",
                    "트렌드포스 (2026.11.30, 블룸버그 11.29 보도 인용) 기사 원문 일부 · 인용"),
}
for k, (u, c) in DOCS.items():
    footage[k] = {"file": f"{k}.mp4", "url": u, "credit": c, "license": "인용 · 원문 일부", "rights": "quote", "cover": False}
BOX = {k: v for k, v in json.loads((SRC / "doc_boxes.json").read_text(encoding="utf-8")).items()} if (SRC / "doc_boxes.json").exists() else {}


def box(key, i, fallback):
    try:
        b = BOX[key]["boxes"][i]["box"]
        return b or fallback
    except (KeyError, IndexError, TypeError):
        return fallback


scenes, CUTS = [], {}


def add(sc, ch, cut=None):
    sc["chapter"] = ch
    sc["id"] = len(scenes) + 1
    scenes.append(sc)
    if cut:
        CUTS[str(sc["id"])] = cut


def D(situation, pick, why, intent, refs=None, over=()):
    return {"situation": situation, "pick": pick, "why": why, "intent": intent,
            "refs": refs or ["manual/09-market-daily.md#5-00"], "over": [{"id": a, "why_not": b} for a, b in over]}


BITE_OVER = [("quote", "원본 영상이 있어 본인 목소리로 — 글 카드는 원본이 없을 때만"),
             ("motionboard", "설명 무대가 먼저 오면 내레이션이 주장을 대신 요약하게 됨 — 발언 → 의문 → 설명")]
ZOOM_OVER = [("quote", "인용 카드가 아니라 원문 화면이 있음 (시장 채널: 원문 자료 확대)"),
             ("checklist", "원문 한 줄을 크게 — 목록이면 같은 세기로 지나감")]

# ───────────── 기 — 붙잡기 ─────────────
clip, cut = jclip("t_cot", "tan_cot", [
    ("But they basically they're working for Google to try to achieve customer-owned tooling", "그들은 구글이 칩을 직접 설계하도록 돕고 있습니다."),
    ("So we just compete against my own customer in a different part of it", "그러니 우리는 다른 영역에서 우리 고객과 경쟁하는 셈입니다."),
    ("and the whole idea is to be able to create differentiated product and technology That beats what they have", "핵심은 그들이 가진 것보다 나은, 차별화된 제품과 기술을 만드는 것입니다.")])
add({"type": "bite", "insight": True, "who": HT, "role": HT_ROLE,
     "label": OPN + "블룸버그 테크 행사 인터뷰 (2026.06.05 공개) · 입장: 구글이 직접 설계하려 해도, 우리가 더 잘 만들어 이긴다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "올해 6월, 블룸버그 행사 무대. 구글이 칩 설계를 점점 직접 하려는 게 밤잠을 설치게 하지 않느냐는 질문에, 구글 TPU 를 함께 만들어 온 브로드컴의 혹 탄 CEO 는 미디어텍 같은 작은 파트너들을 짚은 뒤 이렇게 말했습니다."}],
     "decide": D("said", "bite", "기-1 = 이름 있는 사람의 결론 발언 — 설계 파트너 1위의 CEO 가 '고객이 경쟁자가 된다'고 스스로 말한 장면이 흥미(뜻밖)와 신뢰(당사자)를 함께 줌",
                 "'고객이 직접 칩을 만들면?'이라는 영상 전체의 긴장을 본인 목소리로 먼저 듣는다", ["manual/09-market-daily.md#5-00"], BITE_OVER)}, 0, cut)

add({"type": "motionboard", "title": "고객이 경쟁자가 된다는 말",
     "label": "해설 · 혹 탄 발언(블룸버그 2026.06.05) · 구글 TPU 2014년부터 7세대 공동 설계: Tom's Hardware(2026.05.21) 보도 · 고객 자체 설계(COT) = 반도체 업계 용어",
     "els": {
         "g": {"kind": "card", "x": 480, "y": 330, "icon": "building-2", "label": "구글", "value": "TPU 를 주문하는 고객", "w": 540},
         "b": {"kind": "card", "x": 1440, "y": 330, "icon": "cpu", "label": "브로드컴", "value": "TPU 설계·공급 파트너", "w": 540},
         "a1": {"kind": "arrow", "from": "g", "to": "b", "label": "맡김"},
         "t": {"kind": "text", "x": 960, "y": 680, "text": "그런데 구글이 직접 설계를 배워 간다면?", "size": 54, "color": "red"}},
     "beats": [
         {"say": "구글의 AI 칩 TPU 는 구글이 혼자 만든 칩이 아닙니다. 보도에 따르면 브로드컴이 2014년부터 일곱 세대를 함께 설계해 왔습니다.", "do": ["g", "a1", "b"], "at": {"b": "브로드컴이"}},
         {"say": "혹 탄의 말은 그 고객이 설계를 점점 직접 하려 한다는 뜻입니다. 업계에선 이걸 고객 자체 설계라고 부릅니다. 그는 기술 업계에선 늘 있는 일이라며, 경쟁자보다 더 잘 설계해 고객의 기술을 앞서면 된다고 답했습니다. 자기 고객과도 경쟁하는 셈입니다.", "do": ["t"], "at": {"t": "직접"}}],
     "decide": D("explain", "motionboard", "발언 바로 뒤 낯선 구도(고객 = 경쟁자)를 그림 한 장으로 — 구글과 브로드컴의 관계부터", "혹 탄 말의 무게를 안다",
                 ["manual/09-market-daily.md#5-1"])}, 0)

add({"type": "zoomshot", "insight": True, "clip": {"src": "src_mrvl_goog", "start": 0},
     "label": "원문: 마벨 8-K 공시 (2026.08.19 제출, 회사 IR 게시본) — 7월 29일 구글과 상업 계약, 워런트 58,970,907주·행사가 206.58달러, 5억 달러마다 1/240 확정",
     "focus": [{"beat": 0, "box": [546, 336, 828, 74], "delay": 4.0, "label": "7월 29일 — 구글과 맞춤 칩 계약"},
               {"beat": 1, "box": [546, 376, 828, 36], "delay": 0.4, "label": "TPU 생태계에 붙는 칩"},
               {"beat": 2, "box": [546, 476, 828, 82], "delay": 0.4, "label": "약 5,900만 주 · 5억 달러마다 240분의 1 · 최대 1,200억 달러"}],
     "beats": [
         {"say": "그런데 그 인터뷰 뒤 두 달이 채 안 된 7월 29일, 구글의 맞춤 칩 파트너에 이름이 하나 더 올라옵니다. 마벨입니다. 마벨이 8월에 낸 공시에는 구글과 맞춤 반도체 개발 계약을 맺은 사실이 적혀 있습니다."},
         {"say": "무엇을 만드나. TPU 에 붙는 칩들이라고 적혀 있습니다. AI 의 답을 빨리 내는 보조 가속기, 저장장치를 다루는 칩, 네트워크 카드, 메모리를 잇는 칩 같은 것들입니다. TPU 본체가 아니라, 그 옆에 붙는 칩입니다. 생김새는 뒤에서 직접 열어 보겠습니다."},
         {"say": "그리고 마벨은 구글에 자기 주식 약 5,900만 주를 살 권리를 줬습니다. 구글이 마벨 맞춤 칩을 5억 달러어치 살 때마다 그 권리가 240분의 1씩 확정됩니다. 곱해 보면 최대 1,200억 달러어치를 사야 전부 확정되는 구조입니다. 다만 이건 한도이지 약속된 매출은 아닙니다."}],
     "decide": D("point", "zoomshot", "기-2 부딪힘 = 결론과 어긋나는 행동 하나 — 혹 탄이 말한 '작은 파트너'가 실제로 계약서에 등장한 1차 원문",
                 "고객이 실제로 파트너를 나누기 시작했다는 것을 공시 원문으로 본다", ["manual/09-market-daily.md#5-00"], ZOOM_OVER)}, 0)

add({"type": "compare", "title": "브로드컴 vs 마벨 — 최근 분기 (정의가 서로 다름)",
     "label": "브로드컴 3분기 FY26 보도자료(2026.09.02, 5~8월 분기) — AI 반도체 매출 · 마벨 3분기 FY27 실적 자료(2026.12.01, 8~10월 분기) — 데이터센터 매출(AI 외 포함) · 비GAAP 총마진 브로드컴은 이 채널 계산(221.9억/295.9억)",
     "cols": ["브로드컴 (AI 반도체)", "마벨 (데이터센터)"], "row_h": 140,
     "rows": [{"label": "최근 분기 매출", "a": "167억 달러", "b": "26.5억 달러"},
              {"label": "1년 전보다", "a": "+221%", "b": "+75%"},
              {"label": "비GAAP 총마진 (회사 전체)", "a": "약 75%", "b": "58.4%"}],
     "beats": [
         {"say": "두 회사의 크기부터 보겠습니다. 브로드컴의 최근 분기 AI 반도체 매출은 167억 달러, 1년 사이 세 배가 넘게 컸습니다. 마벨의 데이터센터 매출은 26.5억 달러, 75% 늘었습니다. 마벨 숫자에는 AI 가 아닌 것도 들어 있어 정의가 다르지만, 크기는 대략 여섯 배 차이입니다.", "upto": 2},
         {"say": "남기는 돈도 다릅니다. 만드는 데 든 돈을 빼고 남는 비율, 총마진이 브로드컴은 약 75%, 마벨은 58% 입니다. 다만 맞춤 칩만의 숫자가 아니라 회사 전체의 숫자입니다. 크기도, 남기는 비율도 브로드컴이 앞선 데서 출발합니다.", "upto": 3, "show_result": True}],
     "skin": "dark-doc",
     "decide": D("ratio", "compare", "기-4 판돈 — 두 회사의 크기·속도·남기는 비율을 한 표로, 정의 차이를 라벨과 말로", "브로드컴이 훨씬 크고 많이 남긴다는 출발선",
                 ["projects/20261203-market-deep-asic-makers/01_research/factsheet.md"], [("bars", "두 회사 × 세 항목이라 표 — 막대는 단위가 섞임")])}, 0)

add({"type": "motionboard", "title": "이 영상의 질문",
     "label": "브로드컴 4분기 실적: 12.09 미국 장 마감 뒤, 콜 오후 5시 ET = 한국 12.10 오전 7시 · 2편(다음 영상): 메모리·광학·네트워크",
     "els": {
         "q": {"kind": "text", "x": 960, "y": 250, "text": "구글·아마존이 칩을 직접 만들면, 누가 버틸까?", "size": 62},
         "b": {"kind": "card", "x": 560, "y": 560, "icon": "cpu", "label": "브로드컴", "value": "칩 본체를 대신 만든다", "w": 560},
         "m": {"kind": "card", "x": 1360, "y": 560, "icon": "cable", "label": "마벨", "value": "칩 옆과 칩 사이", "w": 560},
         "d": {"kind": "text", "x": 960, "y": 820, "text": "첫 성적표: 12월 10일 아침 7시 (한국) — 브로드컴 4분기", "size": 36, "color": "muted"}},
     "beats": [
         {"say": "그래서 이 영상의 질문은 하나입니다. 구글과 아마존이 칩을 점점 직접 만들면, 브로드컴과 마벨 중 누가 버틸까.", "do": ["q"], "at": {"q": "질문은"}},
         {"say": "결론부터 말하면, 둘 다 고객이 혼자 못 하는 것만큼 남습니다. 다만 그게 무엇인지가 서로 다릅니다. 브로드컴은 칩 본체를 대신 만들어 주는 쪽이고, 마벨은 칩 옆과 칩 사이를 맡는 쪽입니다.", "do": ["b", "m"], "at": {"b": "브로드컴은", "m": "마벨은"}},
         {"say": "그 차이를 처음 확인할 날은 한국 시간 12월 10일 아침, 브로드컴의 4분기 실적입니다.", "do": ["d"], "at": {"d": "12월 10일"}}],
     "decide": D("explain", "motionboard", "기-3 질문 선언 + 결론 먼저(09 §5-00 '결론 먼저 → 왜') + 판가름 날짜", "끝까지 들고 갈 질문 하나와 답의 윤곽",
                 ["manual/09-market-daily.md#5-00"], [("kinetic", "큰 글자 연출은 쓰지 않음 (11-27 사용자)")])}, 0)

# ───────────── 승 1 — ASIC 은 누가 무엇을 만드나 ─────────────
add({"type": "chapter", "num": "1", "title": "ASIC 은 누가 무엇을 만드나", "icon": "layers", "look": "photo", "bg": "photo", "bg_src": "m_know",
     "beats": [{"say": "먼저, 맞춤 칩 ASIC 은 실제로 누가 무엇을 만드는지부터 보겠습니다."}]}, 1)

add({"type": "motionboard", "title": "식당으로 보면 — 메뉴, 주방, 공장",
     "label": "해설 · 비유는 해설 — 고객(구글·아마존)·설계 파트너(브로드컴·마벨·미디어텍)·생산(TSMC)의 일반적 역할 분담",
     "els": {
         "c": {"kind": "card", "x": 380, "y": 330, "icon": "chef-hat", "label": "메뉴 = 고객", "value": "무엇을 계산할지 (구글·아마존)", "w": 520},
         "p": {"kind": "card", "x": 960, "y": 330, "icon": "wrench", "label": "주방 시공 = 설계 파트너", "value": "배선·배관·설비 (브로드컴·마벨)", "w": 540},
         "f": {"kind": "card", "x": 1540, "y": 330, "icon": "factory", "label": "공장 = 생산", "value": "TSMC", "w": 460},
         "a1": {"kind": "arrow", "from": "c", "to": "p"},
         "a2": {"kind": "arrow", "from": "p", "to": "f"},
         "t": {"kind": "text", "x": 960, "y": 690, "text": "셰프가 주방 짓기까지 배우면, 시공사의 몫은?", "size": 50, "color": "red"}},
     "beats": [
         {"say": "먼저 ASIC 이라는 말부터. 엔비디아 GPU 가 누구나 사서 입는 기성복이라면, ASIC 은 한 회사 몸에 맞춰 지은 맞춤 정장 같은 칩입니다. 이 맞춤 칩을 만드는 과정은 식당으로 생각하면 쉽습니다. 메뉴, 곧 칩이 무엇을 계산할지는 고객이 정합니다. 구글과 아마존은 자기 AI 모델을 누구보다 잘 압니다.", "do": ["c"], "at": {"c": "메뉴"}},
         {"say": "하지만 메뉴만으로 주방이 서지 않습니다. 전선, 배관, 화구 같은 설비를 깔고 이어야 합니다. 이 시공을 맡는 게 브로드컴과 마벨 같은 설계 파트너입니다. 그리고 실제 칩을 찍어 내는 공장은 대만의 TSMC 입니다.", "do": ["a1", "p", "a2", "f"], "at": {"p": "시공", "f": "TSMC"}},
         {"say": "그렇다면 질문은 이렇게 바뀝니다. 셰프가 주방 짓는 법까지 배우면, 시공사의 몫은 얼마나 남는가.", "do": ["t"], "at": {"t": "배우면"}}],
     "decide": D("explain", "motionboard", "승-1 원리 — 비유 하나(식당)를 영상 끝까지, 세 역할이 한 칸씩 등장", "누가 무엇을 만드는지 한 그림으로",
                 ["manual/09-market-daily.md#5-1"], [("checklist", "세 역할을 목록으로 두면 '맡김의 흐름'이 안 보임")])}, 1)

clip, cut = jclip("m_know", "mm_know", [
    ("customers have found reasons why they believe for their own workloads which they know better than anyone else",
     "고객들은 자기 작업을, 누구보다 잘 알기 때문에 이유를 찾았습니다."),
    ("that for a portion of their fleet they see a lot of economic advantages and technical advantages and architectural advantages to doing some of that themselves.",
     "자기 서버 가운데 일부는 직접 만드는 쪽이 경제적으로도, 기술적으로도, 구조적으로도 낫다고 봅니다."),
    ("Now, the notion that custom is going to take over all of the market,", "다만 맞춤 칩이 시장 전체를 가져간다는 생각에는,"),
    ("I've been not of that opinion consistently for a long time. It will coexist.", "저는 오래전부터 줄곧 동의하지 않았습니다. 함께 가게 됩니다.")])
add({"type": "bite", "insight": True, "who": MM, "role": MM_ROLE,
     "label": OPN + "식스 파이브 서밋 인터뷰 (마벨 공식 채널, 2026.09.14 공개) · 입장: 맞춤 칩은 일부 — GPU 와 함께 간다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "마벨의 맷 머피 CEO 는 고객이 왜 직접 칩을 만드는지를 이렇게 설명했습니다."}],
     "decide": D("said", "bite", "고리 1의 발언(A) — 고객이 직접 만드는 이유를 맞춤 칩 파는 쪽 CEO 가 직접, 동시에 '다 가져가진 않는다'는 한계까지", "고객이 메뉴를 가장 잘 안다는 원리를 당사자 목소리로",
                 ["manual/09-market-daily.md#5-00"], BITE_OVER)}, 1, cut)

add({"type": "zoomshot", "insight": True, "clip": {"src": "src_mrvl_ip", "start": 0},
     "label": "원문: 마벨 3분기 FY27 실적 자료 p.6 (2026.12.01) — 'Custom XPU' + 'Custom XPU attach', 'Marvell IP: building blocks — Die-to-die I/O · SerDes · Dense SRAM · Custom HBM · Packaging · PIVR · Photonics'",
     "focus": [{"beat": 0, "box": [92, 228, 500, 450], "delay": 3.0, "label": "칩 본체 — AI 가속기"},
               {"beat": 1, "box": [680, 228, 1150, 450], "delay": 0.4, "label": "본체 옆에 붙는 칩"},
               {"beat": 2, "box": [92, 726, 1736, 190], "delay": 0.4, "label": "둘 다 받치는 몸통 기술 — SerDes · HBM · 패키징 · 광"}],
     "beats": [
         {"say": "마벨이 12월 1일 실적 자료에 그린 그림이 이 구조를 그대로 보여 줍니다. 왼쪽이 칩 본체, AI 가속기입니다. 구글의 TPU, 아마존의 트레이니엄이 여기에 해당합니다."},
         {"say": "오른쪽은 본체 옆에 붙는 칩들입니다. 서버를 네트워크에 잇는 카드, 칩과 칩을 잇는 연결, 메모리를 늘리는 칩, 보안과 관리를 맡는 보조 칩. 마벨은 이걸 XPU 어태치, 곧 붙는 칩이라고 부릅니다."},
         {"say": "그리고 맨 아래 줄이 핵심입니다. 본체와 붙는 칩을 둘 다 받치는 몸통 기술, 마벨이 자기 무기로 내세우는 목록입니다. SerDes, HBM, 패키징, 광. 이름만 들으면 어려우니, 칩 하나를 직접 열어 보겠습니다."}],
     "decide": D("point", "zoomshot", "승-1 확인 — 회사가 직접 그린 1차 자료에 '본체·붙는 칩·몸통 기술' 세 층이 다 있음, 영상의 기억할 한 장면", "ASIC 의 핵심이 칩 본체보다 그 아래 몸통 기술이라는 것을 원문으로",
                 ["manual/09-market-daily.md#5-00"], ZOOM_OVER)}, 1)

add({"type": "cutaway3d", "set": "asic-pkg", "insight": True,
     "label": "개념 재현 · 구조와 비례 단순화 — 특정 제품(TPU·트레이니엄)의 실제 배치가 아님 · 구성 요소는 마벨 3분기 FY27 실적 자료 p.6 '본체·붙는 칩·몸통 기술(SerDes·맞춤 HBM·패키징·광)'",
     "beats": [
         {"say": "AI 맞춤 칩 하나를 열면 대략 이런 모습입니다. 가운데가 계산을 하는 칩 본체, 양옆에 쌓인 것이 메모리, 아래 판이 이 모두를 받치는 기판입니다.", "shot": "pkg"},
         {"say": "앞의 식당으로 보면, 가운데 계산 회로가 메뉴입니다. 무엇을 어떤 순서로 계산할지, 이 부분은 구글과 아마존이 정합니다.", "shot": "brain", "at": "메뉴"},
         {"say": "나머지가 주방 시공, 곧 몸통 기술입니다. 세 가지만 보겠습니다.", "shot": "body", "at": "나머지"},
         {"say": "첫째, 칩 가장자리의 고속 회로 SerDes. 칩 안의 데이터를 칩 밖으로 아주 빠르게 내보내고 받는 회로입니다. 여기가 느리면 계산이 아무리 빨라도 결과가 다른 칩으로 늦게 넘어갑니다.", "shot": "serdes"},
         {"say": "둘째, HBM. 메모리 칩을 층층이 쌓아 칩 바로 옆에 붙인 고속 메모리입니다. 식당으로 치면 화구 바로 옆의 냉장고입니다. 재료가 가까이 있어야 요리가 멈추지 않습니다. 이걸 고객의 칩에 맞춰 붙이는 게 맞춤 HBM 입니다.", "shot": "hbm"},
         {"say": "셋째, 패키징. 계산 칩과 메모리를 인터포저라는 얇은 판 위에 나란히 올리고, 그 아래 기판까지 한 덩어리로 묶는 기술입니다. 칩과 메모리를 가깝게, 많은 선으로 이을수록 데이터가 빨리 오갑니다.", "shot": "explode"},
         {"say": "고객이 메뉴를 정해도 이 몸통까지 직접 하기는 어렵다는 것이 설계 회사들의 주장이고, ASIC 경쟁력을 가르는 자리도 바로 여기입니다."}],
     "decide": D("explain", "cutaway3d", "승-1 풀이 — 원문 목록(SerDes·HBM·패키징)을 칩 안의 자리로: 전문용어마다 쉬운 말 → 필요한 곳만 비유(HBM) → 3D 의 그 부분이 빛남 (2026-12-03 사용자 '전문용어엔 비유와 3D')",
                 "용어 이름이 아니라 '어디에 있고 무슨 일을 하나'를 눈으로 — 고객 몫(금색)과 파트너 몫(청록)이 한 칩 안에서 갈림",
                 ["manual/13-script.md#5-1", "manual/05-style-matching.md#0-10"],
                 [("motionboard", "카드 셋이면 이름만 남고 칩 안의 자리·관계가 안 보임"), ("zoomshot", "원문 확대는 앞 장면에서 했음 — 같은 목록을 글로 한 번 더")])}, 1)

# ───────────── 승 2 — 구글 TPU ─────────────
add({"type": "chapter", "num": "2", "title": "구글 TPU — 본체와 주변을 나눠 맡기다", "icon": "cpu", "look": "photo", "bg": "photo", "bg_src": "t_div",
     "beats": [{"say": "그럼 구글은 TPU 를 실제로 어떻게 나눠 맡기고 있는지 보겠습니다."}]}, 2)

add({"type": "motionboard", "title": "구글 TPU — 누가 무엇을",
     "label": "브로드컴 8-K (2026.04.06): 미래 TPU 세대 개발·공급 장기계약 + 차세대 AI 랙용 네트워킹 등 부품 공급 '2031년까지', 앤트로픽 2027년부터 약 3.5GW · 마벨 8-K (2026.08.19): TPU 생태계에 붙는 칩 · 미디어텍: 비용 절감형 TPU 보도(SDxCentral·DigiTimes), 계약 미확인",
     "els": {
         "g": {"kind": "card", "x": 960, "y": 200, "icon": "building-2", "label": "구글 TPU", "w": 460},
         "b": {"kind": "card", "x": 400, "y": 520, "icon": "cpu", "label": "본체 + 랙 부품", "value": "브로드컴 — 2031년까지 공급 계약", "w": 560},
         "m": {"kind": "card", "x": 1000, "y": 520, "icon": "cable", "label": "옆에 붙는 칩", "value": "마벨 — 7월 계약", "w": 480},
         "k": {"kind": "card", "x": 1560, "y": 520, "icon": "badge-dollar-sign", "label": "값싼 변형", "value": "미디어텍 — 보도", "w": 440},
         "a1": {"kind": "arrow", "from": "g", "to": "b"},
         "a2": {"kind": "arrow", "from": "g", "to": "m"},
         "a3": {"kind": "arrow", "from": "g", "to": "k"},
         "t": {"kind": "text", "x": 960, "y": 820, "text": "앤트로픽: 2027년부터 브로드컴을 통해 약 3.5GW 의 TPU", "size": 40}},
     "beats": [
         {"say": "올해 4월, 브로드컴은 공시를 하나 냈습니다. 구글의 미래 TPU 세대를 개발하고 공급하는 장기계약, 그리고 구글의 차세대 AI 서버 랙에 들어갈 네트워크 장비 같은 부품을 2031년까지 공급하는 계약입니다. 본체는 여전히 브로드컴입니다.", "do": ["g", "a1", "b"], "at": {"b": "2031년"}},
         {"say": "같은 공시에는 앤트로픽이 2027년부터 브로드컴을 통해 약 3.5기가와트어치 TPU 를 쓴다는 내용도 있습니다. 대형 원자력 발전소 세 기 남짓의 전기를 먹는 규모입니다.", "do": ["t"], "at": {"t": "3.5기가와트"}},
         {"say": "그리고 7월, 본체 옆에 붙는 칩은 마벨에게 갔습니다. 여기에 대만의 미디어텍이 값싼 변형 TPU 를 맡는다는 보도도 있습니다. 계약서로 확인된 건 아닙니다. 구글은 한 회사에 다 맡기지 않고, 층마다 나눠 맡기는 중입니다.", "do": ["a2", "m", "a3", "k"], "at": {"m": "마벨에게", "k": "미디어텍"}}],
     "decide": D("explain", "motionboard", "고리 2 — 구글 하나를 두고 세 회사의 자리를 층 지도로 (확인된 계약 vs 보도 구분)", "구글이 본체는 묶고 주변은 나눈다는 것을 한 장으로",
                 ["manual/09-market-daily.md#5-1"], [("checklist", "세 회사가 같은 고객의 다른 층이라는 구조가 핵심 — 목록이면 층이 안 보임")])}, 2)

clip, cut = jclip("t_div", "tan_div", [
    ("five six of those divisions happen to be very important in creating AI chips and AI clusters.", "그 가운데 대여섯 개 사업부가 AI 칩과 AI 클러스터를 만드는 데 아주 중요합니다."),
    ("And one of them is networking as you say for switching switching gear and that's taking off like rocket.", "그중 하나가 말씀하신 네트워킹, 스위치 장비인데, 로켓처럼 날아오르고 있습니다.")])
add({"type": "bite", "insight": True, "who": HT, "role": HT_ROLE,
     "label": OPN + "블룸버그 테크 행사 인터뷰 (2026.06.05 공개) · 입장: 칩만이 아니라 칩을 잇는 장비까지 — 우리는 각 분야 1등",
     "clip": clip, "show_en": True,
     "beats": [{"say": "브로드컴이 본체를 지키는 힘은 어디서 올까. 같은 인터뷰에서 혹 탄은 자기 회사의 반도체 사업부 열일곱 개가 모두 각 분야 1등이라며, 그중 하나로 스위치를 꼽았습니다. 스위치는 서버 수천 대 사이에서 데이터를 알맞은 곳으로 보내 주는 장비입니다."}],
     "decide": D("said", "bite", "고리 2의 발언(A) — 본체를 지키는 힘(여러 몸통 기술 + 네트워킹)을 본인의 말로", "브로드컴의 경쟁력이 칩 하나가 아니라 칩과 칩을 잇는 장비까지라는 것",
                 ["manual/09-market-daily.md#5-00"], BITE_OVER)}, 2, cut)

clip, cut = jclip("t_nv", "tan_cot", [
    ("and as long as Nvidia keeps coming up generation after generation that is superb technology", "엔비디아가 세대마다 뛰어난 기술을 내놓는 한,"),
    ("Google has to create very Equivalent technology to match that and this way we come up", "구글도 그에 맞먹는 기술을 만들어야 합니다. 바로 거기서 우리가 나섭니다.")])
add({"type": "bite", "insight": True, "who": HT, "role": HT_ROLE,
     "label": OPN + "블룸버그 테크 행사 인터뷰 (2026.06.05 공개) · 입장: 엔비디아가 빨리 달리는 한, 구글은 우리가 필요하다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "그리고 앞의 대답은 이렇게 이어졌습니다. 이 모든 것의 진짜 경쟁자는 엔비디아 GPU 라며, 고객이 직접 하려 해도 브로드컴이 필요한 이유를 댔습니다."}],
     "decide": D("said", "bite", "혹 탄 논리의 핵심 고리 — 고객이 배워도 엔비디아 속도를 따라가려면 몸통 기술 1등이 필요하다", "브로드컴 쪽 판단의 근거(엔비디아의 속도)를 본인 목소리로",
                 ["manual/09-market-daily.md#5-00"], BITE_OVER)}, 2, cut)

# ───────────── 승 3 — 아마존 트레이니엄 ─────────────
add({"type": "chapter", "num": "3", "title": "아마존 트레이니엄 — 직접 만드는 쪽", "icon": "server", "look": "photo", "bg": "photo", "bg_src": "g_trn",
     "beats": [{"say": "아마존은 구글과 조금 다른 길을 걷고 있습니다."}]}, 3)

clip, cut = jclip("g_trn", "gar_trn", [
    ("And 6 years ago here at reinvent, we launched the very first AWS Trainium chip.", "6년 전 바로 이 리인벤트에서, 우리는 첫 번째 AWS 트레이니엄 칩을 내놨습니다."),
    ("Trainium is our dedicated AI chip purpose-built for training and inference.", "트레이니엄은 학습과 추론을 위해 만든 우리 전용 AI 칩입니다."),
    ("But these Trainium chips don't operate in isolation.", "하지만 트레이니엄 칩은 혼자 일하지 않습니다."),
    ("They're packed into dense, highly optimized ultra servers.", "촘촘하게 최적화된 울트라서버에 빽빽이 들어갑니다."),
    ("Basically, what you can effectively think of as a large number of physical servers that are all connected together.", "많은 서버를 하나로 이어 놓은 것이라고 보시면 됩니다.")])
add({"type": "bite", "insight": True, "who": MG, "role": MG_ROLE,
     "label": OPN + "AWS 리인벤트 2026 CEO 키노트 (AWS 공식 채널, 2026.12.01 현지) · 입장: 트레이니엄은 우리가 직접 만든 칩",
     "clip": clip, "show_en": True,
     "beats": [{"say": "미국 시간 12월 1일, 아마존 클라우드 AWS 의 연례 행사 리인벤트에서 맷 가먼 CEO 는 자기 칩을 이렇게 소개했습니다."}],
     "decide": D("said", "bite", "고리 3의 발언(A) — 직접 만드는 고객의 CEO 가 이틀 전 무대에서, '칩은 혼자 일하지 않는다'(연결 → 2편 복선)", "아마존이 칩을 '우리 칩'이라 부르는 장면",
                 ["manual/09-market-daily.md#5-00"], BITE_OVER)}, 3, cut)

add({"type": "zoomshot", "insight": True, "clip": {"src": "src_aws_trn4", "start": 0},
     "label": "원문: 아마존 'Trainium3SR' 발표 (2026.12.01) — 트레이니엄4는 트레이니엄3 대비 연산 10배·메모리 대역폭 5배·메모리 용량 2배, 2027년 하반기 · 설계: 아마존 자회사 안나푸르나 랩스",
     "focus": [{"beat": 0, "box": [570, 372, 800, 40], "delay": 3.0, "label": "2015년 인수 안나푸르나 설계 · 트레이니엄4 연산 10배 · 대역폭 5배 · 2027년 하반기 (회사 목표)"}],
     "beats": [
         {"say": "트레이니엄은 아마존이 2015년에 산 이스라엘 칩 회사, 안나푸르나 랩스가 설계합니다. 이번에 아마존은 다음 세대 트레이니엄4 가 지금 세대보다 연산은 10배, 메모리 대역폭, 곧 칩과 메모리 사이 길의 폭은 5배가 된다는 목표를 내놨습니다. 2027년 하반기 목표입니다."},
         {"say": "눈여겨볼 건 숫자 순서입니다. 연산을 10배로 늘리려면 메모리와 연결도 함께 늘어야 합니다. 칩 하나의 성능보다 그 주변이 따라오느냐가 관건이라는 뜻입니다. 이 이야기는 2편에서 자세히 하겠습니다."}],
     "decide": D("point", "zoomshot", "고리 3 확인 — 회사 발표 원문의 한 줄(연산·메모리 배수)", "직접 설계하는 고객의 속도와, 연산만으로 안 된다는 단서", ["manual/09-market-daily.md#3-5"], ZOOM_OVER)}, 3)

add({"type": "zoomshot", "insight": True, "clip": {"src": "src_aws_rate", "start": 0},
     "label": "원문: 아마존 'Trainium3SR' 발표 (2026.12.01) — 트레이니엄·그래비톤·나이트로를 합친 자체 칩 사업 '2026년 2분기 연 250억 달러 매출 속도 돌파', 3분기 세 자릿수 성장 · 트레이니엄만 따로는 공개 안 함",
     "focus": [{"beat": 0, "box": [546, 335, 826, 106], "delay": 3.0, "label": "자체 칩 — 연 250억 달러 속도 (2분기)"}],
     "beats": [
         {"say": "크기도 작지 않습니다. 아마존은 트레이니엄과 서버용 칩 그래비톤, 네트워크 칩 나이트로를 합친 자체 칩 사업이 올해 2분기에 연 250억 달러 매출 속도를 넘었다고 밝혔습니다."},
         {"say": "트레이니엄만 따로 떼어 공개하진 않았지만, 단순 비교로 마벨 회사 전체의 1년 매출보다 큰 칩 사업을, 고객인 아마존이 직접 굴리고 있는 셈입니다."}],
     "decide": D("ratio", "zoomshot", "고리 3 크기 — 고객의 자체 칩 사업 규모를 원문으로, 비교 기준(마벨 매출)과 함께", "고객이 이미 큰 칩 회사라는 것",
                 ["manual/09-market-daily.md#3-5"], ZOOM_OVER)}, 3)

clip, cut = jclip("m_books", "mm_books", [
    ("And it was actually a year ago when I was on your show. We had just announced that", "1년 전 이 방송에 나왔을 때 막 발표했습니다."),
    ("which was to buy a custom products from us. Networking products.", "우리에게서 맞춤 칩과 네트워크 제품을 사는 계약입니다.")])
add({"type": "bite", "insight": True, "who": MM, "role": MM_ROLE,
     "label": OPN + "CNBC 매드 머니 (2025.12.10 공개 — 1년 전 발언) · 입장: 아마존 일감을 잃었다는 보도는 틀렸다, 주문은 장부에 있다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "그럼 아마존 안에서 마벨의 자리는 어디일까. 1년 전, 마벨이 큰 일감을 잃었다는 보도가 나오자 머피는 주문은 이미 장부에 있다며 반박했습니다. 그리고 미국 큰 클라우드 회사 모두와 깊은 관계가 있다며, 그중 AWS 와 맺은 계약을 이렇게 설명했습니다."}],
     "decide": D("said", "bite", "고리 3의 맞서는 쪽(B) — 직접 만드는 고객 안에서도 파트너가 남는 자리(맞춤 칩 + 네트워킹)를 당사자가 직접, 날짜가 1년 전임을 라벨에", "아마존 안의 마벨 자리를 본인 말로",
                 ["manual/09-market-daily.md#5-00"], BITE_OVER)}, 3, cut)

add({"type": "zoomshot", "insight": True, "clip": {"src": "src_tf_sell", "start": 0},
     "label": "원문: 트렌드포스 (2026.11.30) — 블룸버그(11.29) 인용: 외부 고객 직접 판매 준비, 완제품 시스템 첫 출하 2027년 말 예상 · 재시 CEO 3분기 콜(10.29) '2027년 후반부터 AWS 밖에서도' — SBS Biz 2026.10.30 보도 인용(영어 원문 녹취 미확인)",
     "focus": [{"beat": 0, "box": [368, 376, 744, 56], "delay": 3.0, "label": "10월 29일 재시 CEO · 11월 29일 블룸버그 — 외부 고객에게 직접 판매"},
               {"beat": 1, "box": [368, 485, 744, 32], "delay": 0.4, "label": "완제품 첫 출하 2027년 말 (보도)"}],
     "beats": [
         {"say": "그리고 아마존은 한 걸음 더 나갑니다. 국내 매체 보도에 따르면 앤디 재시 CEO 는 미국 시간 10월 29일 실적 발표에서, 고객 요청이 이어져 2027년 후반부터 트레이니엄을 AWS 밖에서도 쓸 수 있게 하겠다고 밝혔습니다. 11월 29일 블룸버그는 아마존이 이미 다른 회사 데이터센터에서 트레이니엄을 시험하고 있다고 전했습니다."},
         {"say": "완제품 시스템의 첫 출하는 2027년 말로 예상된다는 보도입니다. 칩을 맡기던 고객이, 칩을 파는 회사가 되려는 것입니다."}],
     "decide": D("point", "zoomshot", "고리 3의 끝 — 고객이 판매자가 되는 신호를 보도 원문으로 (보도임을 라벨·말로)", "'셰프가 식당 체인을 차린다'는 변화",
                 ["manual/09-market-daily.md#3-5"], ZOOM_OVER)}, 3)

add({"type": "motionboard", "title": "중간 점검 — 지금까지",
     "label": "해석 · 위 공시·발표·보도를 묶은 이 채널의 정리",
     "els": {
         "b": {"kind": "card", "x": 560, "y": 330, "icon": "cpu", "label": "브로드컴", "value": "본체를 묶었다 — 2031년까지, 고객 6곳", "w": 640},
         "m": {"kind": "card", "x": 1360, "y": 330, "icon": "cable", "label": "마벨", "value": "본체 옆과 사이 — 구글(공시)·아마존(본인 발언)", "w": 640},
         "c": {"kind": "text", "x": 960, "y": 640, "text": "고객은 점점 칩 회사가 된다 — 구글은 나눠 맡기고, 아마존은 판다", "size": 44, "color": "red"}},
     "beats": [
         {"say": "여기까지 정리하겠습니다. 브로드컴은 구글 TPU 의 본체를 2031년까지 묶어 뒀고, 맞춤 칩 고객이 여섯 곳입니다. 크기의 힘입니다.", "do": ["b"], "at": {"b": "브로드컴은"}},
         {"say": "마벨은 본체 옆과 칩 사이에서, 구글과는 공시로 확인된 계약을 맺었고, 아마존에도 맞춤 칩과 네트워크 제품을 판다고 밝혔습니다. 넓이의 힘입니다.", "do": ["m"], "at": {"m": "마벨은"}},
         {"say": "그리고 고객은 점점 칩 회사가 되고 있습니다. 구글은 나눠 맡기고, 아마존은 팔려고 합니다.", "do": ["c"], "at": {"c": "고객은"}}],
     "decide": D("explain", "motionboard", "승 중간 점검 한 줄 — 고리 셋이 지난 뒤 판의 기울기", "두 회사의 자리(크기 vs 넓이)를 잡는다", ["manual/09-market-daily.md#5-00"])}, 3)

# ───────────── 승 4 — 마벨의 답 ─────────────
add({"type": "chapter", "num": "4", "title": "마벨의 답 — 칩 옆, 그리고 빛", "icon": "cable", "look": "photo", "bg": "photo", "bg_src": "m_attach",
     "beats": [{"say": "그럼 본체의 크기에서 밀리는 마벨은 어디서 버티는지 보겠습니다."}]}, 4)

clip, cut = jclip("m_attach", "mm_attach", [
    ("But there's another category that we basically called out and defined ourselves, which we called XPU Attach,", "그런데 우리가 직접 이름 붙인 범주가 하나 더 있습니다. XPU 어태치, 붙는 칩입니다."),
    ("which is all of the key custom silicon components around the XPU, which some of those, Daniel, are memory expansion.", "AI 칩 주변의 핵심 맞춤 칩 전부를 말합니다. 메모리 확장 칩이 그 예입니다."),
    ("But also, we see the next or the network interface products also being customized, security products. I can go on and on.", "네트워크 연결 제품도, 보안 제품도 맞춤으로 바뀌고 있습니다. 끝도 없습니다."),
    ("And so that whole category, which was looked at is, oh, maybe that's just too small. It's too nascent.", "이 범주 전체를 두고 너무 작다, 너무 이르다고들 했습니다."),
    ("Our design wind momentum here is significant.", "하지만 여기서 우리가 따낸 설계 수주는 상당합니다."),
    ("And if you think about these different ecosystems that have now developed, the TPU ecosystem, the Tranium ecosystem, the MTIA ecosystem, there's several of these now.", "이제 생겨난 생태계들을 보시면, TPU 생태계, 트레이니엄 생태계, MTIA 생태계, 여럿이 있습니다."),
    ("And by the way, we also do XPU Attach, which can work with somebody else's custom XPU, or a merchant GPU, by the way.", "그리고 우리 붙는 칩은 다른 회사의 맞춤 칩에도, 시중 GPU 에도 붙습니다.")])
add({"type": "bite", "insight": True, "who": MM, "role": MM_ROLE,
     "label": OPN + "식스 파이브 서밋 인터뷰 (마벨 공식 채널, 2026.09.14 공개) · 입장: 본체만 보지 마라 — 붙는 칩 시장이 따로 있다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "머피는 사람들이 칩 본체만 이야기할 때, 다른 곳을 가리켰습니다."}],
     "decide": D("said", "bite", "고리 4의 발언(A) — 마벨이 본체 대신 고른 자리를 본인이 정의하는 장면, TPU·트레이니엄·MTIA 를 한 문장에", "마벨의 경쟁력 = 여러 고객의 '옆자리'",
                 ["manual/09-market-daily.md#5-00"], BITE_OVER)}, 4, cut)

add({"type": "cutaway3d", "set": "asic-pkg", "insight": True,
     "label": "개념 재현 · 배치와 비례 단순화 — 붙는 칩 넷은 마벨 실적 자료 p.6 'Custom XPU attach'(Smart NICs·Scale-up fabrics·Memory(CXL)·Co-processors)",
     "beats": [
         {"say": "그가 말하는 붙는 칩을 보드 위에 놓으면 이렇습니다. 본체 둘레로 서버를 네트워크에 잇는 칩, 칩끼리 잇는 연결 칩, 메모리를 늘리는 칩, 보안과 관리를 맡는 보조 칩이 붙습니다.", "shot": "attach"},
         {"say": "본체가 누구 것이든 이 칩들은 따로 필요합니다. 머피가 다른 회사 칩에도 붙는다고 한 이유입니다."}],
     "decide": D("explain", "cutaway3d", "고리 4 풀이 — '붙는 칩'이라는 말을 보드 위 자리로 (비유 없이 그림으로 — 12-03 사용자 '쓸데없는 비유 자제')",
                 "마벨의 자리가 본체 '옆'이라는 것을 눈으로 — 본체가 누구 것이든 붙는다",
                 ["manual/13-script.md#5-1", "manual/05-style-matching.md#0-10"], [("motionboard", "카드 넷이면 '본체 둘레'라는 자리가 안 보임")])}, 4)

add({"type": "bars", "title": "마벨 데이터센터 매출 — 분기 (FY28 회사 전망 약 220억 달러, +80%)",
     "label": "마벨 3분기 FY27 실적 자료 (2026.12.01) — 3분기 FY26 15.18억 → 2분기 FY27 21.72억 → 3분기 FY27 26.50억 달러 · 4분기 회사 전체 매출 전망 39억, FY28 약 220억(+80%) · 맞춤 사업 FY28 '2배 넘게' (회사 전망)",
     "unit": "억 달러", "emph": 2, "skin": "dark-doc",
     "items": [{"label": "1년 전 분기", "value": 15.18, "text": "15.2억", "t": "15억"},
               {"label": "지난 분기", "value": 21.72, "text": "21.7억", "t": "이번 분기"},
               {"label": "이번 분기", "value": 26.50, "text": "26.5억", "t": "26억"}],
     "beats": [
         {"say": "숫자로 보면 이 전략은 지금까지 통하고 있습니다. 마벨의 데이터센터 매출은 1년 전 15억 달러에서 이번 분기 26억 5천만 달러가 됐습니다."},
         {"say": "회사는 내년 회계연도 매출을 약 220억 달러, 80% 성장으로 제시했고, 맞춤 칩 사업은 두 배 넘게 큰다고 내다봤습니다. 실적이 아니라 회사의 전망입니다."}],
     "decide": D("ratio", "bars", "고리 4 확인 — 같은 단위 세 분기를 막대로, 전망은 말과 라벨로 구분", "마벨 전략이 숫자로 통하는지",
                 ["manual/09-market-daily.md#5-00"], [("compare", "한 회사 세 분기의 같은 단위라 표보다 막대")])}, 4)

add({"type": "zoomshot", "insight": True, "clip": {"src": "src_mrvl_lite", "start": 0},
     "label": "원문: 마벨·루멘텀 합병 발표 (2026.11.02, 8-K 첨부 99.1) — 전부 주식, 루멘텀 1주당 마벨 4.5주, 기업가치 약 1,150억 달러, 마감 2028년 상반기 예정(주주·규제 승인 필요)",
     "focus": [{"beat": 0, "box": box("src_mrvl_lite", 1, [546, 355, 823, 126]), "delay": 3.0, "label": "11월 2일 발표 · 루멘텀 — 약 1,150억 달러, 전부 주식 · 마감 2028년 상반기 예정"},
               {"beat": 1, "box": [546, 745, 826, 60], "delay": 0.4, "label": "머피: 광 연결로의 근본적 구조 전환"}],
     "beats": [
         {"say": "그리고 11월 2일, 마벨은 훨씬 큰 베팅을 했습니다. 광통신 부품 회사 루멘텀을 약 1,150억 달러에 사기로 했습니다. 현금이 아니라 전부 주식으로, 마감은 2028년 상반기 예정입니다."},
         {"say": "머피의 표현으로는, AI 인프라가 빛으로 잇는 쪽으로 근본적인 구조 전환을 겪고 있습니다. 칩 본체 대신, 칩과 칩 사이를 잇는 빛에 회사를 건 셈입니다."}],
     "decide": D("point", "zoomshot", "고리 4의 끝 — 말(붙는 칩·연결)과 행동(1,150억 인수)이 맞는지 원문으로", "마벨이 '사이'에 회사를 걸었다는 것", ["manual/09-market-daily.md#5-00"], ZOOM_OVER)}, 4)

add({"type": "cutaway3d", "set": "asic-pkg", "insight": True,
     "label": "개념 재현 · 배치와 비례 단순화 — 실제 광 부품의 위치·모양은 제품마다 다름",
     "beats": [
         {"say": "빛이 어디서 생기는지 보면, 칩에서 나온 전기 신호가 보드 끝의 광 부품에서 빛으로 바뀌어 광섬유로 나갑니다.", "shot": "optic"},
         {"say": "구리 전화선과 광케이블 인터넷의 차이처럼, 빛은 같은 선으로 더 멀리, 더 많이 실어 나릅니다. 루멘텀은 이 빛을 만드는 레이저 같은 광 부품 회사입니다. 왜 지금 빛이 이렇게 중요해졌는지는 2편에서 보겠습니다."}],
     "decide": D("explain", "cutaway3d", "고리 4 끝 풀이 — '광'이라는 말을 전기 → 빛 바뀌는 자리로, 비유(구리 전화선 vs 광케이블)",
                 "루멘텀 인수가 칩 '사이'에 건 것이라는 걸 눈으로", ["manual/13-script.md#5-1", "manual/05-style-matching.md#0-10"],
                 [("zoomshot", "원문은 앞 장면 — 여기는 그 말의 뜻")])}, 4)

# ───────────── 전 — 뒤집기 ─────────────
add({"type": "chapter", "num": "5", "title": "그런데 — 말과 행동", "icon": "split", "look": "photo", "bg": "photo", "bg_src": "t_cot",
     "beats": [{"say": "그런데 여기서 처음 장면으로 돌아가 보겠습니다."}]}, 5)

add({"type": "motionboard", "title": "혹 탄의 말 vs 고객의 행동",
     "label": "해석 · 혹 탄 발언(블룸버그 2026.06.05) · 브로드컴 8-K(2026.04.06) · 마벨 8-K(2026.08.19) · 아마존 발표(2026.12.01) · 재시 3분기 콜(10.29, SBS Biz 보도) · 블룸버그 보도(2026.11.29) · 가설 표시",
     "els": {
         "s": {"kind": "card", "x": 480, "y": 300, "icon": "message-circle", "label": "혹 탄의 말", "value": "고객 자체 설계는 작은 파트너와 — 우리가 더 잘 만든다", "w": 640},
         "d": {"kind": "card", "x": 1440, "y": 300, "icon": "file-text", "label": "고객의 행동", "value": "구글: 본체는 묶고 주변은 나눔 / 아마존: 직접 설계 + 2027 후반 외부 판매 계획", "w": 680},
         "k": {"kind": "text", "x": 960, "y": 620, "text": "갈리는 고리: 고객이 몸통 기술을 얼마나 빨리 배우나", "size": 52, "color": "red"},
         "h": {"kind": "text", "x": 960, "y": 760, "text": "(가설 · 이 채널의 해석)", "size": 30, "color": "muted"}},
     "beats": [
         {"say": "혹 탄은 고객의 직접 설계를 작은 파트너와의 일로 말했습니다. 하지만 고객의 행동은 그보다 큽니다. 구글은 4월에 본체를 브로드컴에 2031년까지 묶어 뒀지만, 7월에는 주변을 마벨에 최대 1,200억 달러 한도로 나눴습니다. 아마존은 아예 직접 설계하고, 2027년 후반부터는 바깥에 팔겠다고 합니다.", "do": ["s", "d"], "at": {"s": "혹 탄은", "d": "행동"}},
         {"say": "그래서 질문은 누가 더 많이 파느냐에서, 다른 것으로 바뀝니다. 고객이 몸통 기술을 얼마나 빨리 배우느냐. 메뉴를 정하던 셰프가 배관까지 직접 깔 수 있게 되면, 본체를 대신 만들어 주는 자리부터 흔들립니다. 반대로 배관 일이 너무 어렵고 빨리 바뀌면, 시공사의 자리는 단단해집니다. 이 채널의 가설입니다.", "do": ["k", "h"], "at": {"k": "배우느냐"}}],
     "decide": D("say-vs-do", "motionboard", "전-2 ① 말과 행동 — 혹 탄의 말과 고객(구글·아마존)의 공시·발표를 나란히, 전-3 갈리는 고리 한 줄", "'누가 크냐'에서 '고객이 얼마나 빨리 배우나'로 질문이 바뀌는 순간",
                 ["manual/09-market-daily.md#5-00"], [("versus", "두 사람의 의견이 아니라 말과 행동의 대조 — versus 는 결에서 한 번")])}, 5)

# ───────────── 결 — 닫기 ─────────────
clip, cut = jclip("m_zero", "mm_zero", [
    ("there was a point in time, I think that's gone away, but where it was viewed like there's three sockets. It's a one or a zero.",
     "한때는, 이제는 사라졌다고 보지만, 자리가 셋뿐이고 1 아니면 0 이라고 여겨졌습니다."),
    ("If you don't have if you have one, you're great. If you don't have one, you you've lost.", "하나를 따면 대성공, 못 따면 진 것이라고 여겼습니다.")])
add({"type": "bite", "insight": True, "who": MM, "role": MM_ROLE,
     "label": OPN + "식스 파이브 서밋 인터뷰 (마벨 공식 채널, 2026.09.14 공개) · 입장: 맞춤 칩은 한 자리 뺏기 게임이 아니다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "그 고리 위에서 두 CEO 의 판단은 갈립니다. 머피는 맞춤 칩 판을 보는 흔한 시선을 이렇게 짚었습니다."}],
     "decide": D("said", "bite", "결 versus 앞의 맞서는 결론(B) 원본 — '본체 한 자리 승패' 시선을 정면으로 부정", "혹 탄 쪽(본체 승부)과 머피 쪽(넓은 자리)이 맞서는 것을 본인 목소리로",
                 ["manual/09-market-daily.md#5-00"], BITE_OVER)}, 6, cut)

add({"type": "versus", "insight": True, "title": "갈리는 고리 — 고객은 몸통 기술을 얼마나 빨리 배우나",
     "left": {"value": "더 잘 설계해 고객을 앞선다", "label": "혹 탄 · 브로드컴 CEO — 칩 본체", "icon": "cpu"},
     "right": {"value": "1 아니면 0 이 아니다 — 옆자리는 넓다", "label": "맷 머피 · 마벨 CEO — 칩 옆과 사이", "icon": "cable"},
     "beats": [
         {"say": "두 사람의 결론을 나란히 놓겠습니다. 혹 탄은 고객이 직접 하려 해도 더 좋은 기술로 이긴다고 했고, 머피는 본체 한 자리를 따느냐 못 따느냐의 게임이 아니라고 했습니다."},
         {"question": "갈리는 고리 — 고객은 몸통 기술을 얼마나 빨리 배우나",
          "say": "갈리는 곳은 하나입니다. 고객이 늦게 배우고 엔비디아가 계속 빨리 달리면, 본체를 대신 만드는 브로드컴의 크기가 오래 갑니다. 고객이 빨리 배우면 본체는 고객 손으로 넘어가고, 그래도 남는 건 옆과 사이, 곧 마벨 쪽 자리입니다."},
         {"say": "두 사람 다 자기 자리가 있습니다. 혹 탄은 본체를, 머피는 옆자리를 파는 회사의 대표입니다. 그래서 누가 맞는지는 말이 아니라 숫자로 봐야 합니다."}],
     "decide": D("compare", "versus", "결의 의견 정리 = 대조되는 두 의견 versus 한 장면 — 같은 질문에 다른 결론, 각자의 이해관계를 같은 무게로", "'어디서 갈리나'(고객의 학습 속도)를 가져간다",
                 ["manual/09-market-daily.md#5-00"])}, 6)

add({"type": "checklist", "title": "12월 10일 아침 7시 (한국) — 브로드컴 4분기에서 볼 것",
     "label": "브로드컴 4분기 실적: 12.09 미국 장 마감 뒤, 콜 오후 5시 ET = 한국 12.10 오전 7시 · 4분기 AI 반도체 전망 217억 달러·고객 6곳·2027 약 1,150억: 3분기 콜(2026.09.02) · 마벨 다음 실적 2027년 3월 예정",
     "x": 150, "text_w": 1150, "skin": "dark-doc",
     "rows": [{"label": "맞춤 칩 고객 수 — 여섯 곳에서 늘었나", "state": "warn", "t": "여섯"},
              {"label": "총마진 — 메모리 비중이 늘며 더 내려가나", "state": "warn", "t": "총마진"},
              {"label": "4분기 AI 반도체 217억 달러, 2027년 약 1,150억 경로", "state": "warn", "t": "217억"}],
     "beats": [
         {"say": "그 숫자를 처음 볼 날이 한국 시간 12월 10일 아침, 브로드컴의 4분기 실적입니다. 볼 것은 셋입니다. 첫째, 맞춤 칩 고객이 여섯 곳에서 늘었는지. 본체를 맡기는 고객이 늘면 브로드컴 쪽입니다.", "upto": 1},
         {"say": "둘째, 총마진. 브로드컴 재무책임자는 맞춤 칩에 들어가는 메모리가 늘며 마진을 낮춘다고 설명했습니다. 남기는 비율이 계속 내려가면, 본체를 대신 만드는 일의 값이 줄고 있다는 신호일 수 있습니다.", "upto": 2},
         {"say": "셋째, 4분기 AI 반도체 매출 217억 달러와 내년 약 1,150억 달러 경로를 지키는지입니다.", "upto": 3}],
     "decide": D("say-vs-do", "checklist", "결-3 판가름 — 날짜·기준선이 있는 줄만, 각 줄이 갈리는 고리의 어느 쪽인지 말로", "12월 10일 아침 무엇을 보면 되는지",
                 ["manual/09-market-daily.md#5-00"], [("bars", "아직 나오지 않은 숫자라 막대로 세울 값이 없음")])}, 6)

add({"type": "checklist", "title": "이 그림이 틀릴 수 있는 경우",
     "label": "가설 · 브로드컴 8-K: 앤트로픽 사용은 '사업 성과에 달림' · 마벨 FY2031 목표는 '5년 AI 투자 붐' 전제(인베스터 데이, Futurum 2026.10.09) · 아마존 외부 판매는 보도 · TSMC 물량은 누가 설계하든 공통 병목(디샌티스 발언 보도)",
     "x": 150, "text_w": 1150, "skin": "dark-doc",
     "rows": [{"label": "큰 고객 한 곳(앤트로픽·오픈AI)의 계획이 바뀌면 — 브로드컴이 크게 흔들림", "state": "warn", "t": "한 곳"},
              {"label": "AI 투자 붐이 꺾이면 — 넓게 퍼진 마벨도 함께", "state": "warn", "t": "꺾이면"},
              {"label": "공장(TSMC) 물량이 막히면 — 누가 설계하든 같이 막힘", "state": "no", "t": "TSMC"}],
     "beats": [
         {"say": "이 그림이 틀릴 수 있는 길도 있습니다. 하나, 브로드컴의 맞춤 칩 고객은 소수입니다. 앤트로픽이나 오픈AI 같은 큰 고객 한 곳이 계획을 바꾸면 크게 흔들립니다. 브로드컴 공시도 앤트로픽의 사용량이 그 회사의 사업 성과에 달려 있다고 적었습니다.", "upto": 1},
         {"say": "둘, 마벨의 큰 목표는 5년 동안 AI 투자 붐이 이어진다는 전제 위에 있습니다. 붐이 꺾이면 넓게 퍼진 자리도 함께 줄어듭니다.", "upto": 2},
         {"say": "셋, 칩을 누가 설계하든 첨단 공정은 사실상 TSMC 에 몰려 있습니다. 아마존도 TSMC 물량이 과제라고 했다는 보도가 있습니다. 거기가 막히면 모두가 같이 막힙니다.", "upto": 3}],
     "decide": D("say-vs-do", "checklist", "결-4 약점 — 양쪽 회사와 공통 병목에 반례를 하나씩", "한쪽 편이 아닌 위험을 함께", ["manual/09-market-daily.md#5-0-1"])}, 6)

clip, cut = jclip("m_next", "mm_next", [
    ("You know, you had the compute and that got all the attention", "처음엔 연산, 칩이 모든 관심을 받았습니다."),
    ("and then the memory and the storage has really been sort of a pronounced super cycle", "그다음은 메모리와 저장장치가 뚜렷한 슈퍼사이클을 맞았습니다."),
    ("But what's coming next and what we're in the middle of is now to the point the connectivity that needs to get unleashed", "하지만 다음에 올 것, 지금 우리가 한가운데 있는 것은 풀려나야 할 연결입니다.")])
add({"type": "bite", "insight": True, "who": MM, "role": MM_ROLE,
     "label": OPN + "식스 파이브 서밋 인터뷰 (마벨 공식 채널, 2026.09.14 공개) · 입장: 연산 → 메모리 → 다음은 연결",
     "clip": clip, "show_en": True,
     "beats": [{"say": "마지막으로, 남는 질문 하나. 머피는 AI 의 병목이 어디로 옮겨 가는지를 이렇게 말했습니다."}],
     "decide": D("said", "bite", "결-5 이어 뻗기 — 남은 '왜?'(왜 연결이 병목인가)를 본인 말로 2편에 넘김 (09 §3-0-5)", "2편(메모리·광학·네트워크)으로 자연스럽게",
                 ["manual/09-market-daily.md#3-0-5"], BITE_OVER)}, 6, cut)

add({"type": "outro", "title": "둘 다 '고객이 혼자 못 하는 것'만큼 남는다 — 브로드컴은 본체의 크기, 마벨은 옆과 사이의 넓이 (해석)",
     "sub": "2편: 왜 메모리·광학·네트워크가 먼저 바빠지나 · 출처는 설명란에 · 투자 권유가 아닙니다", "dark": True,
     "beats": [
         {"say": "처음 질문으로 돌아가 보겠습니다. 구글과 아마존이 칩을 직접 만들면, 누가 버틸까. 이 채널의 답은 이렇습니다. 둘 다 고객이 혼자 못 하는 것만큼 남습니다."},
         {"say": "고객이 몸통 기술을 늦게 배우면 본체를 쥔 브로드컴의 크기가 오래 가고, 빨리 배우면 옆과 사이를 쥔 마벨 쪽 자리가 더 단단해 보입니다. 12월 10일 아침, 브로드컴의 고객 수와 마진이 첫 신호입니다."},
         {"say": "그리고 둘 다 결국 같은 곳을 가리킵니다. 칩과 칩 사이, 그리고 칩 옆의 메모리. 다음 편에서는 ASIC 이 커질수록 왜 메모리와 광학, 네트워크가 먼저 바빠지는지를 칩 안에서 보겠습니다."}]}, 7)

KO = {
    ("src_mrvl_goog", 0): "7월 29일, 마벨과 구글이 구글용 맞춤 반도체 개발 상업 계약을 맺음",
    ("src_mrvl_goog", 1): "TPU 생태계에 붙는 맞춤 칩들 — 추론 가속기·저장장치 컨트롤러·네트워크 카드·메모리 연결 칩·메모리 옆 연산",
    ("src_mrvl_goog", 2): "나머지 주식은 구글의 맞춤 칩 구매 5억 달러마다 240번에 나눠 확정 (FY27 3분기 ~ FY33 말)",
    ("src_mrvl_ip", 0): "맞춤 XPU — AI 가속기, 곧 칩 본체",
    ("src_mrvl_ip", 1): "맞춤 XPU 어태치 — AI 서버의 핵심 부품: 네트워크 카드·칩끼리 잇는 연결·CXL 메모리 확장·보조 프로세서",
    ("src_mrvl_ip", 2): "마벨 IP: 본체와 붙는 칩을 만드는 재료 — 칩 사이 연결·SerDes(고속 신호)·고밀도 SRAM·맞춤 HBM",
    ("src_mrvl_ip", 3): "…패키징(여러 칩을 한 덩어리로)·전원 회로·광(빛으로 신호 보내기)",
    ("src_aws_trn4", 0): "트레이니엄4는 트레이니엄3보다 연산 10배 — 학습과 추론이 더 빨라짐",
    ("src_aws_rate", 0): "트레이니엄·그래비톤·나이트로를 합친 자체 칩 사업이 2026년 2분기 연 250억 달러 매출 속도를 넘었고, 3분기에도 세 자릿수 성장",
    ("src_tf_sell", 0): "아마존이 자체 AI 칩을 외부 고객에게 직접 팔 준비 — 블룸버그: AWS 가 짓지 않은 데이터센터에서 시험 중",
    ("src_tf_sell", 1): "바로 쓸 수 있는 트레이니엄 시스템을 팔 계획, 첫 출하는 2027년 말 예상",
    ("src_mrvl_lite", 0): "루멘텀 1주당 마벨 4.5주, 기업가치 약 1,150억 달러 — 전부 주식으로 사는 합병",
    ("src_mrvl_lite", 1): "머피: AI 인프라가 광 연결 쪽으로 근본적인 구조 전환을 겪고 있다, 한 세대에 한 번 오는 기회",
}
for sc in scenes:
    if sc["type"] == "zoomshot":
        for f in sc.get("focus", []):
            k = (sc["clip"]["src"], f["beat"])
            if k in KO:
                f["ko"] = KO[k]

# ── 버린 대안이 비어 있는 장면 채우기 (05 §0-9) ──
OVER_FILL = {
    "motionboard": [("checklist", "목록으로 두면 고리(원인 → 결과)의 흐름이 안 보임 — 대사의 동사를 화살표·등장이 연기"),
                    ("kinetic", "큰 글자 연출은 쓰지 않음 (11-27 사용자)")],
    "checklist": [("motionboard", "같은 무게의 항목을 한 줄씩 — 흐름보다 목록이 맞음")],
    "bars": [("compare", "한 회사 세 분기의 같은 단위라 표보다 막대")],
    "compare": [("bars", "두 회사 × 여러 항목이라 표")],
    "versus": [("motionboard", "두 결론을 같은 무게·같은 틀로 놓는 데는 좌우 고정 틀")],
    "zoomshot": ZOOM_OVER,
}
for sc in scenes:
    dc = sc.get("decide")
    if dc and sc["id"] in DIFFERS:
        dc["differs"] = DIFFERS[sc["id"]]
    if dc and not dc.get("over"):
        dc["over"] = [{"id": a, "why_not": w} for a, w in OVER_FILL.get(dc["pick"], [("motionboard", "이 장면의 말에는 다른 종류가 맞지 않음")])]

spec = {
    "asof": "2026년 12월 3일",
    "opinion_tag": False,
    "title": "구글·아마존이 ASIC 을 직접 만들면, 브로드컴 vs 마벨 누가 버틸까 — TPU·트레이니엄",
    "brand": "market",
    "zoom": "off",
    "core_message": "ASIC(맞춤 칩)은 고객이 메뉴(무엇을 계산할지)를 정하고, 설계 파트너가 몸통 기술(SerDes·맞춤 HBM·패키징·광)을 깐다. 브로드컴은 구글 TPU 본체를 2031년까지 묶은 크기(분기 AI 167억 달러, 고객 6곳), 마벨은 칩 옆(붙는 칩)과 칩 사이(광, 루멘텀 1,150억)의 넓이로 버틴다. 구글은 층마다 나눠 맡기고 아마존은 직접 설계해 팔려 한다 — 갈리는 고리는 고객이 몸통 기술을 얼마나 빨리 배우나이고, 12월 10일 브로드컴 고객 수·마진이 첫 신호다.",
    "question": "구글·아마존이 칩을 직접 만들면, 브로드컴과 마벨 중 누가 버틸까?",
    "logic": [
        "기: 혹 탄 '우리는 고객과도 경쟁한다'(원본) → 고객 = 경쟁자 구도 → 두 달 뒤 구글-마벨 계약 원문 → 두 회사 크기·마진 표 → 질문 + 결론 윤곽 + 12/10",
        "1) 누가 무엇을: 식당 비유(메뉴·시공·공장) → 머피 '고객이 자기 일을 가장 잘 안다, 다 가져가진 않는다'(원본) → 마벨 자료 p.6 본체·붙는 칩·몸통 기술",
        "2) 구글 TPU: 층 지도(본체 브로드컴 2031·붙는 칩 마벨·변형 미디어텍 보도·앤트로픽 3.5GW) → 혹 탄 '사업부 1등, 네트워킹 로켓'(원본) → 혹 탄 '진짜 경쟁자는 엔비디아, 거기서 우리가'(원본)",
        "3) 아마존 트레이니엄: 가먼 '6년 전 첫 칩, 혼자 일하지 않는다'(원본) → 트레이니엄4 10배 원문 → 자체 칩 연 250억 원문 → 머피 '모든 클라우드와 깊은 관계, AWS 맞춤·네트워킹'(1년 전 원본) → 외부 판매 보도 원문 → 중간 점검",
        "4) 마벨의 답: 머피 '붙는 칩 — TPU·트레이니엄·MTIA'(원본) → 데이터센터 매출 막대 → 루멘텀 1,150억 원문",
        "전: 혹 탄의 말 vs 고객의 행동 → 갈리는 고리: 고객이 몸통 기술을 얼마나 빨리 배우나",
        "결: 머피 '1 아니면 0 이 아니다'(원본) → versus → 12/10 볼 것 셋 → 틀릴 경우 셋 → 머피 '다음은 연결'(원본) → 처음 질문으로 닫고 2편 예고"],
    "compare_to": [
        {"value": "브로드컴 AI 반도체 167억 달러 (3분기 FY26)", "to": "마벨 데이터센터 26.5억 달러 (3분기 FY27, 정의 다름)"},
        {"value": "브로드컴 비GAAP 총마진 약 75% (계산)", "to": "마벨 58.4%"},
        {"value": "아마존 자체 칩 사업 연 250억 달러 속도", "to": "마벨 FY28 회사 전체 매출 전망 약 220억 달러"},
        {"value": "구글-마벨 워런트 확정 한도 1,200억 달러 구매", "to": "5억 달러마다 1/240"}],
    "analogies": [
        {"a": "메뉴 · 주방 시공 · 공장", "b": "고객(구글·아마존) · 설계 파트너(브로드컴·마벨) · 생산(TSMC)"},
        {"a": "셰프가 배관까지 배우면", "b": "고객이 몸통 기술(SerDes·패키징)을 배우면"},
        {"a": "셰프가 식당 체인을 차린다", "b": "아마존이 트레이니엄을 바깥에 판다"},
        {"a": "기성복 vs 맞춤 정장", "b": "GPU vs ASIC"},
        {"a": "화구 옆 냉장고", "b": "HBM — 칩 바로 옆에 쌓은 고속 메모리"},
        {"a": "구리 전화선 vs 광케이블 인터넷", "b": "전기 신호 vs 빛"}],
    "past_cases": [
        {"case": "마벨 '아마존 일감 잃었다' 보도(2025-12) → 머피 '주문은 장부에 있다'", "lesson": "직접 설계하는 고객 안에서도 파트너의 자리는 본체 밖(맞춤·네트워킹·광)에 남았다"}],
    "glossary": [
        {"term": "ASIC (맞춤 칩)", "plain": "한 회사의 일에 맞춰 따로 설계한 칩"},
        {"term": "TPU", "plain": "구글의 AI 맞춤 칩 — 브로드컴과 함께 설계"},
        {"term": "트레이니엄", "plain": "아마존의 AI 맞춤 칩 — 자회사 안나푸르나가 설계"},
        {"term": "XPU 어태치 (붙는 칩)", "plain": "AI 칩 옆에 붙는 네트워크·메모리·관리용 맞춤 칩"},
        {"term": "SerDes", "plain": "칩 사이로 신호를 아주 빠르게 보내는 고속 회로"},
        {"term": "HBM", "plain": "칩 옆에 쌓아 붙이는 고속 메모리"},
        {"term": "패키징", "plain": "여러 칩을 한 덩어리로 묶는 기술"},
        {"term": "인터포저", "plain": "계산 칩과 HBM 을 나란히 올려 잇는 얇은 판"},
        {"term": "스위치", "plain": "서버 수천 대 사이에서 데이터를 알맞은 길로 보내는 장비"},
        {"term": "메모리 대역폭", "plain": "칩과 메모리 사이 길의 폭 — 한 번에 오가는 데이터 양"},
        {"term": "광 부품", "plain": "전기 신호를 빛으로 바꿔 광섬유로 보내는 부품"},
        {"term": "고객 자체 설계 (COT)", "plain": "고객이 칩 설계를 직접 하고 파트너에겐 일부만 맡기는 방식"},
        {"term": "워런트", "plain": "정해진 값에 주식을 살 수 있는 권리"},
        {"term": "총마진", "plain": "매출에서 만드는 데 든 돈을 빼고 남는 비율"}],
    "package": {
        "title": "구글·아마존이 ASIC 을 직접 만들면, 브로드컴 vs 마벨 누가 버틸까 — TPU·트레이니엄",
        "title_options": [
            "구글·아마존이 ASIC 을 직접 만들면, 브로드컴 vs 마벨 누가 버틸까 — TPU·트레이니엄",
            "혹 탄 \"우리는 고객과도 경쟁한다\" — 구글·아마존이 칩을 직접 만들면 브로드컴·마벨은?",
            "구글은 왜 마벨에도 칩을 맡겼나 — ASIC 시대, 두 설계 회사의 자리"],
        "title_why": ["질문(기-3)과 같은 말 + 핵심 용어 그대로(ASIC·TPU·트레이니엄) — Fable 12-03", "인물 + 따옴표 결론 + 질문", "주어 + 질문 + 뜻밖의 행동(구글-마벨 계약)"],
        "thumb_test": ["A", "B", "C"],
        "tags": ["ASIC", "브로드컴", "마벨", "혹 탄", "맷 머피", "구글 TPU", "TPU", "트레이니엄", "아마존", "AWS", "맞춤 칩", "XPU",
                 "루멘텀", "SerDes", "HBM", "AI 반도체", "브로드컴 실적", "마벨 실적", "SK하이닉스", "삼성전자"],
        "hashtags": ["ASIC", "브로드컴", "마벨"]},
    "footage": footage,
    "direction": {
        "pick": "hybrid-causal — 대결형(12-01 ASIC 편 틀): 맞서는 판단의 원본으로 열고, 고리마다 원본 → 원문 확대 → 설명, 전은 말과 행동",
        "over": [{"id": "docu", "why_not": "역사 사건용 — 이 편은 살아 있는 판단 대결"},
                 {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                 {"id": "moneycrew", "why_not": "평면 인포그래픽만으로는 원본 발언·공시 원문을 맞댈 수 없음"}],
        "vocabulary": ["bite", "motionboard", "zoomshot", "cutaway3d", "compare", "checklist", "bars", "versus", "chapter", "outro"],
        "refs": ["manual/09-market-daily.md#5-00", "manual/09-market-daily.md#3-0-5", "projects/20261201-market-deep-asic/02_script/make_hybrid.py"],
        "why": "질문이 '고객이 직접 만들면 누가 버티나'라서 두 설계 회사 CEO 의 판단(원본)과 고객(구글·아마존)의 실제 행동(공시·발표 원문)을 맞대야 한다",
        "intent": "시청자는 ASIC 의 핵심이 칩 본체보다 몸통 기술이라는 것, 브로드컴(본체의 크기)과 마벨(옆과 사이의 넓이)의 차이, 갈리는 고리(고객의 학습 속도)와 12월 10일 볼 것 셋을 들고 2편으로 간다"},
    "scenes": scenes,
}

(P / "02_script/hybrid.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
(P / "02_script/cuts.json").write_text(json.dumps(CUTS, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes", len(scenes), "bites", sum(s["type"] == "bite" for s in scenes),
      "bite sec", round(sum(g["end"] - g["start"] for v in CUTS.values() for g in v), 1))
for k, e, sc in LOW:
    print("  낮은 일치", k, sc, e)
