# 심층 2026-12-10 — 혹 탄 '2028년 AI 매출 2,300억 달러' ↔ 12/9 4분기 콜(부지 40곳·보증 15억→500억) (원본형)
# python scripts/deep_20261210_broadcom/make.py  → topic_brief.json · hybrid.json · cuts.json · narration.txt · 발언 구간 mp4
# 틀: manual/templates/market-analysis.md (v3) · 구성 09 §5-00 기승전결 · 원문 화면은 capture_docs.py(전사본 페이지 캡처) + 공용 zoom_focus
# 근거: 01_research/factsheet.md · 받아쓰기·원본 영상은 04_assets/footage/_src (faster-whisper small.en, 단어 시각)
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ytflow.stages import hybrid  # noqa: E402,F401  (공용 함수 순서 — 템플릿 §0)
from ytflow.stages.directions import zoom_focus  # noqa: E402

P = ROOT / "projects" / "20261210-market-deep-broadcom-ai-2028"
FD = P / "04_assets/footage"
SRC = FD / "_src"
OP = "의견이며 사실이 아닙니다"
VID = {
    "7r1mfWVFfqk": ("7r1mfWVFfqk", "CNBC Television 공식 채널 (YouTube, Mad Money 짐 크레이머 인터뷰) · 2026.09.14 공개(현지)",
                    "Broadcom CEO Hock Tan goes one-on-one with Jim Cramer", "2026-09-14 (현지)", "broadcast"),
    "pYMsjVcvlAw": ("pYMsjVcvlAw", "Bloomberg Tech 공식 채널 (YouTube) · 2026.06.05 공개(현지)",
                    "Broadcom CEO on the Biggest AI Chip Bets", "2026-06-05 (현지)", "broadcast"),
}
HT, HT_ROLE = "혹 탄", "브로드컴 CEO"
CNBC_VF = "scale=1664:936,pad=1920:1080:128:0:color=0x15171c"   # 방송 자체 이름 띠 — 화면을 위로 줄여 아래를 우리 자막 자리로 (skills/market-analysis-video §2)

TR = {}


def words(vid):
    if vid not in TR:
        TR[vid] = [w for s in json.loads((SRC / f"{vid}.tr.json").read_text(encoding="utf-8")) for w in s["words"]]
    return TR[vid]


def _norm(s):
    return "".join(c for c in s.lower() if c.isalnum())


def find(vid, phrase, after=0.0, end=False):
    ws = [w for w in words(vid) if w["s"] >= after - 0.01]
    target = _norm(phrase)
    for i in range(len(ws)):
        acc = ""
        for j in range(i, min(i + 60, len(ws))):
            acc += _norm(ws[j]["w"])
            if not target.startswith(acc):
                break
            if acc == target:
                return ws[j]["e"] if end else ws[i]["s"]
    raise SystemExit(f"받아쓰기에서 못 찾음: {vid} '{phrase}' (after {after})")


def mmss(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:04.1f}" if t >= 3600 else f"{int(t // 60)}:{t % 60:04.1f}"


CUTS, FOOT = {}, {}


def D(situation, pick, over, why, intent, refs=None, **kw):
    d = {"situation": situation, "pick": pick, "over": [{"id": a, "why_not": b} for a, b in over],
         "why": why, "intent": intent, "refs": refs or ["manual/09-market-daily.md#5-00-1"]}
    d.update(kw)
    return d


BITE_OVER = [("quote", "원본 영상이 있어 본인 목소리로 — 글 카드는 원본이 없을 때만 (2026-11-27 사용자)"),
             ("motionboard", "설명 무대가 먼저 오면 내레이션이 주장을 대신 요약하게 됨 (09 §5-00-1)"),
             ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")]


def bite(key, vid, who, role, stance, intro, subs, last, why, intent, situation="said", vf=None, cue=None):
    """subs: [(시작 구절(받아쓰기), 한국어[, 영어 자막]), ...] · last: 마지막 구절(그 끝까지)"""
    yid, credit, title, date, rights = VID[vid]
    after = 0.0
    times = []
    for ph, *_ in subs:
        t = find(vid, ph, after)
        times.append(t)
        after = t
    a = times[0]
    b = find(vid, last, after, end=True)
    if rights == "broadcast":
        assert b - a <= 70, (key, round(b - a, 1), "한 생각이 끝나는 자리까지 — 상한 없음(템플릿 §5 4-0), 70초는 오타 방지용")
    pa, pb = max(0, a - 0.4), b + 0.5
    FOOT[key] = {"file": f"{key}.mp4", "url": f"https://www.youtube.com/watch?v={yid}&t={int(pa)}", "start": mmss(pa), "end": mmss(pb),
                 "who": who, "rights": rights, "credit": credit, "title": title, "date": date, "_a": pa, "_b": pb, "_vid": vid, "_vf": vf}
    tt = times + [b - 0.05]

    def _en(x):
        return x.replace("Broadcom", "Broadcom")
    sub = []
    for i, u in enumerate(subs):
        en = u[2] if len(u) > 2 else "".join(w["w"] for w in words(vid) if tt[i] - 0.05 <= w["s"] < tt[i + 1] + (0.05 if i < len(subs) - 1 else 0.0) - 0.05).strip()
        sub.append({"t": round(times[i] - a, 3), "ko": u[1], "en": _en(en)})
    cut = [{"key": sub[0]["en"], "start": round(a - pa, 2), "end": round(b - pa, 2), "score": 1, "subs": sub}]
    s = {"type": "bite", "insight": True, "label": f"{OP} · {credit} · 입장: {stance}", "who": who, "role": role,
         "clip": {"src": key, "lang": "en", "cuts": [{"find": u["en"], "ko": u["ko"]} for u in sub]},
         "show_lower": False, "show_en": True,
         "beats": [{"say": intro}] if intro else [],
         "decide": D(situation, "bite", BITE_OVER, why, intent)}
    s["_cut"] = cut
    if cue:
        s.update(cue)
    return s


def chapter(num, title, icon, say, src, no_bite=None):
    c = {"type": "chapter", "num": str(num), "title": title, "icon": icon, "look": "photo", "bg": "photo", "bg_src": src,
         "beats": [{"say": say}]}
    if no_bite:
        c["no_bite"] = no_bite
    return c


HOLD_DOC = "원문 문장을 끝까지 읽는 동안 그 문장 테두리와 뜻 판을 그대로 둠 — 화면이 곧 원문(템플릿 §5 주장 하나 전체)"
CARDS_WHY = "정리·질문·답 한 줄이 본체인 글자판 — 동사를 연기할 사물이 아니라 조건과 결론을 문장으로 놓는 박자"
BOX = json.loads((SRC / "doc_boxes.json").read_text(encoding="utf-8"))
Q4 = "https://stockanalysis.com/stocks/avgo/transcripts/742996-q4-2026/"
Q3 = "https://www.fool.com/earnings/call-transcripts/2026/09/09/broadcom-avgo-q3-2026-earnings-call-transcript/"
ZOOM_OVER = [("quote", "문장이 글로 남은 곳은 원문 화면 그대로 — 카드로 옮기면 '정말 그렇게 말했나'가 안 보임"),
             ("bignum", "숫자 하나로 줄이면 문장의 조건이 사라짐 (11-26 사용자: 큰 숫자 대신 실제 자료)"),
             ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")]
T4 = "브로드컴 4분기 실적 콜 전사본(2026.12.09 미국 · Quartr, stockanalysis.com 게재) — 음성 재확인 안 됨"
T3 = "브로드컴 3분기 실적 콜 전사본(2026.09.02 미국 · Motley Fool 게재) — 음성 재확인 안 됨"
DOCS = {k: (u, t, d) for k, (u, t, d) in {
    "doc_q4_moore": (Q4, T4 + " — 모건스탠리 질문·혹 탄 답", "2026-12-09"),
    "doc_q4_haircut": (Q4, T4 + " — BNP파리바 질문 답 중 '깎는' 대목", "2026-12-09"),
    "doc_q4_rvg": (Q4, T4 + " — 재무 책임자 보증 노출", "2026-12-09"),
    "doc_q4_crutch": (Q4, T4 + " — BofA 질문·혹 탄 답", "2026-12-09"),
    "doc_q4_nope": (Q4, T4 + " — TD 카우언 질문·혹 탄 답", "2026-12-09"),
    "doc_q4_guide": (Q4, T4 + " — 혹 탄 준비 발언", "2026-12-09"),
    "doc_q3_230": (Q3, T3 + " — 혹 탄 준비 발언", "2026-09-02")}.items()}


def zoom(src, label, focus, beats, why, intent, situation="said"):
    for b_ in beats:
        b_.setdefault("hold", HOLD_DOC)
    return {"type": "zoomshot", "insight": True, "clip": {"src": src, "start": 0}, "label": label,
            "focus": focus, "beats": beats,
            "decide": D(situation, "zoomshot", ZOOM_OVER, why, intent, differs="말이 아니라 글로 남은 전사본 — 원문 화면 확대(음성은 못 구해 전사본 화면이 근거)")}


def lbl(k):
    return f"원문: {DOCS[k][1]} {DOCS[k][0]}"


S = []
# ================================================================ 기(起)
S.append(bite("b_230", "7r1mfWVFfqk", HT, HT_ROLE, "2028년 AI 매출만으로 2,300억 달러",
              "브로드컴 CEO 혹 탄은 9월 CNBC 매드 머니에서 2028년 숫자를 이렇게 말했습니다.",
              [("custom AI accelerators", "여섯 고객에게 공급하는 맞춤 AI 가속기와, 그와 함께 가는 네트워킹입니다.",
                "custom AI accelerators we are providing for six customers, the networking that goes hand in hand."),
               ("we are chip company", "저희는 칩 회사입니다. 그 칩이 고객의 인프라에 들어갑니다.",
                "We are a chip company. We sell those chips that go into their infrastructure."),
               ("we believe we will", "2028년에, 이 제품들만으로 2,300억 달러에 이를 것으로 믿습니다.",
                "We believe we will hit $230 billion alone for those products in '28.")],
              "products in 28",
              "기-1 결론 발언 — 제목의 숫자(2028 AI 매출 2,300억 달러)를 본인 목소리로, 믿을 만한 사람(CEO)의 입으로 첫 30초 안에",
              "이 영상이 끝까지 따라갈 숫자 하나를 본인 말로 먼저 듣는다", situation="conclusion", vf=CNBC_VF))
S.append(bite("b_durable", "7r1mfWVFfqk", HT, HT_ROLE, "AI 컴퓨팅 수요는 아주 강하고 오래 간다",
              "같은 인터뷰에서 크레이머가, AI 둔화 논쟁 속에서 '앞으로 2년 3,500억 달러'라는 전망을 흔들 만한 일이 있었느냐고 묻자, 탄은 이렇게 답했습니다.",
              [("we see the demand", "저희는 AI 개발과 최상위 AI 모델이 쓰는 컴퓨팅 인프라 수요가,"),
               ("inference for the products", "그 모델이 세상에 내놓는 제품의 추론 수요까지,"),
               ("continuing to be very strong", "계속 아주 강하고, 아주 오래 갈 거라고 믿습니다.",
                "continuing to be very strong and I believe very durable.")],
              "very durable",
              "기-2 부딪힘 — 낙관의 이유가 '수요'라는 것. 이 말(durable)을 12월 콜에서 애널리스트가 그대로 되물음 — 뒤(승)에서 같은 단어로 맞댐",
              "'오래 간다(durable)'는 말이 이 영상의 시험 대상이라는 것을 듣는다", vf=CNBC_VF))
S.append({"type": "motionboard", "title": "이 영상의 질문",
          "label": "4분기 콜: 브로드컴 12/9(미국) 전사본 · 3분기 콜 9/2(미국) · 결론은 이 채널의 해석 · 전사본은 음성 재확인 전",
          "els": {"p": {"kind": "card", "x": 960, "y": 210, "icon": "trending-up", "label": "12월 9일 — 2027 AI 매출 전망", "value": "1,150억 → 1,250억 달러", "w": 900},
                  "n": {"kind": "text", "x": 960, "y": 400, "text": "2028년 2,300억 달러는 — 이 콜에서 다시 말하지 않았다", "size": 40, "color": "muted"},
                  "q": {"kind": "text", "x": 960, "y": 520, "text": "내 주식이 기대는 2,300억 달러는 무엇 위에 서 있고, 어느 고리가 꺾이면 줄어드나?", "size": 52},
                  "a": {"kind": "card", "x": 360, "y": 730, "icon": "users", "label": "고객 계획", "value": "회사 발표", "w": 360},
                  "b": {"kind": "card", "x": 760, "y": 730, "icon": "building-2", "label": "부지", "value": "40곳 중 약 60%", "w": 360},
                  "c": {"kind": "card", "x": 1160, "y": 730, "icon": "package", "label": "공급", "value": "확보했다고 함", "w": 360},
                  "d": {"kind": "card", "x": 1560, "y": 730, "icon": "banknote", "label": "돈 (가장 약함)", "value": "보증 15억→약 500억", "w": 360}},
          "beats": [{"say": "앞의 두 발언의 뜻은 하나입니다. 2028년 2,300억 달러는 'AI 컴퓨팅 수요가 아주 강하고 오래 간다'는 믿음 위에 놓인 숫자라는 것. 그리고 미국 시각 12월 9일, 브로드컴은 4분기 실적에서 2027년 AI 매출 전망을 1,150억에서 1,250억 달러로 올렸습니다.",
                     "do": ["p"], "at": {"p": "12월"}},
                    {"say": "그런데 2028년 2,300억 달러는, 탄이 이 콜에서 직접 다시 말하지 않았습니다. 다시 확인해 달라는 질문에는 답하지 않겠다고 했습니다.",
                     "do": ["n"], "at": {"n": "2,300억"}},
                    {"say": "브로드컴이나 AI 반도체를 들고 계시다면, 질문은 하나입니다. 내 주식이 기대고 있는 이 2,300억 달러는 무엇 위에 서 있고, 어느 고리가 꺾이면 줄어드는가.",
                     "do": ["q"], "at": {"q": "질문은"},
                     "hold": "질문 한 줄을 끝까지 듣는 박자 — 앞 문장은 보유자에게 건네는 말, 뒤 문장이 질문 본문"},
                    {"say": "답부터 말씀드립니다. 숫자를 받치는 고리는 넷입니다. 고객의 계획, 데이터센터 부지, 칩 공급, 그리고 돈.",
                     "do": ["a", "b", "c", "d"], "at": {"a": "고객의", "b": "부지", "c": "공급", "d": "돈"},
                     "hold": "앞 두 문장은 네 고리를 세기 위한 예고 — 넷이 하나씩 놓이는 것이 변화"},
                    {"say": "앞의 셋은 회사가 점검하는 쪽이고, 가장 약한 건 돈입니다. 두 고객이 빌려 쓰는 설비 값의 일부를 브로드컴이 보증하고, 그 보증은 15억 달러에서 약 500억 달러로 커질 전망입니다.",
                     "do": [{"hi": "d"}], "at": {"d": "가장"},
                     "hold": "네 고리 중 돈 하나에 시선을 모은 채 보증 숫자까지 듣는 결론 박자(강조는 한 곳)"},
                    {"say": "여기서부터의 판단은 저희 해석입니다. 이제 네 고리를 하나씩 풀겠습니다. 마지막에는 숫자가 아니라, 보증 줄 하나를 언제 어떻게 보면 되는지 말씀드립니다.",
                     "hold": "해석 표시 한 번과 다음 장 예고 — 화면은 앞 박자의 네 고리를 그대로 두고 듣는 마디"}],
          "cards_only": CARDS_WHY,
          "decide": D("conclusion", "motionboard", [("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)"),
                                                     ("versus", "두 사람의 맞대기가 아니라 한 숫자를 받치는 네 고리")],
                      "기-3 질문 선언(제목과 같은 말) + 기-4 판돈(2027 상향·2028 침묵) + 결론 먼저(§5-00)",
                      "끝까지 들고 갈 질문 하나와, 답의 모양(네 고리 중 가장 약한 건 돈)을 먼저 잡는다", ["manual/09-market-daily.md#5-00"],
                      differs="#1·#2 는 탄의 말(원본), 여기는 그 말을 4분기 콜과 맞댈 질문과 답의 모양을 우리 말로 세우는 판")})

# ================================================================ 승 1 — 고객 계획과 부지
S.append(chapter(1, "숫자가 서 있는 땅 — 고객 계획과 부지", "map-pin",
                 "먼저, 이 숫자가 서 있는 땅입니다. 2,300억 달러는 어떤 고객의, 어떤 데이터센터를 가정한 숫자일까요.", "b_230",
                 no_bite="이 장의 근거는 콜 전사본(원문 화면) — 4분기 콜 음성은 구하지 못함(IR 접근 거부·중계 미게시), 같은 사람의 영상 발언은 기·2장에 둠"))
q3 = BOX["doc_q3_230"]
S.append(zoom("doc_q3_230", lbl("doc_q3_230"),
              [zoom_focus(q3, 0, 0, ko="2028 회계연도 AI 반도체 매출 성장에 대한 '시야(line of sight)'가 있다"),
               zoom_focus(q3, 1, 1, ko="다시 두 배가 되어 2,300억 달러에 이른다"),
               zoom_focus(q3, 2, 2, ko="여기서도 이 전망을 댈 공급은 이미 확보했다"),
               {"beat": 3, "out": True}],
              [{"say": "9월 3분기 콜 전사본입니다. 탄은 2028 회계연도 AI 반도체 매출 성장에 대해, '시야가 있다'고 했습니다."},
               {"say": "그 시야가 가리키는 곳이 다시 두 배, 2,300억 달러입니다."},
               {"say": "그리고 이 숫자를 댈 공급은 이미 확보했다고 덧붙였습니다. 시야가 있다는 말은 주문이 들어왔다는 말과 다릅니다."},
               {"say": "12월 콜에서 재무 책임자는 앞으로 두 해 물량의 웨이퍼와 메모리를 미리 돈을 내고 잡아 두지만, 그 돈은 고객이 맡긴 선금이 대부분 메운다고 했습니다."}],
              "승1 — 숫자가 처음 나온 문장을 원문 그대로. '시야'라는 낱말의 무게(계약이 아님을 확인한 범위)까지", "2,300억이 '보인다'는 말에서 나왔다는 것을 문서로 본다"))
S.append({"type": "motionboard", "title": "고객의 계획 — 해마다 새로 까는 전기량",
          "label": "브로드컴 3분기 콜(2026.09.02) 혹 탄 발언 — 기가와트 계획은 회사 발표(고객 계약 여부 미확인) · 1기가와트 ≈ 대형 원전 1기 출력(대략) · 칸 하나 = 1기가와트",
          "els": {"l1": {"kind": "text", "x": 250, "y": 270, "text": "앤트로픽 2026", "size": 34},
                  "t1": {"kind": "tiles", "x": 660, "y": 270, "cols": 1, "rows": 1, "cell": 46, "gap": 8, "shape": "circle", "fill": "gold"},
                  "l2": {"kind": "text", "x": 250, "y": 390, "text": "앤트로픽 2027", "size": 34},
                  "t2": {"kind": "tiles", "x": 805, "y": 390, "cols": 5, "rows": 1, "cell": 46, "gap": 8, "shape": "circle", "fill": "gold"},
                  "l3": {"kind": "text", "x": 250, "y": 510, "text": "앤트로픽 2028 (추가)", "size": 34},
                  "t3": {"kind": "tiles", "x": 1015, "y": 510, "cols": 10, "rows": 1, "cell": 46, "gap": 8, "shape": "circle", "fill": "gold"},
                  "l4": {"kind": "text", "x": 250, "y": 630, "text": "오픈AI 2028 (5 이상)", "size": 34},
                  "t4": {"kind": "tiles", "x": 805, "y": 630, "cols": 5, "rows": 1, "cell": 46, "gap": 8, "shape": "circle", "fill": "blue"},
                  "l5": {"kind": "text", "x": 250, "y": 750, "text": "메타 2028까지", "size": 34},
                  "t5": {"kind": "tiles", "x": 700, "y": 750, "cols": 3, "rows": 1, "cell": 46, "gap": 8, "shape": "circle", "fill": "green"}},
          "beats": [{"say": "탄이 3분기 콜에서 밝힌 고객의 계획입니다. 앤트로픽은 올해 1기가와트, 내년에 5기가와트, 2028년에는 거기에 10기가와트를 더 깐다는 계획입니다. 1기가와트는 대형 원전 한 기가 내는 전기 정도입니다.",
                     "do": ["l1", "t1", "l2", "t2", "l3", "t3"], "at": {"l1": "올해", "t1": "1기가와트", "l2": "내년에", "t2": "5기가와트", "l3": "2028년에는", "t3": "10기가와트를"}},
                    {"say": "오픈AI 는 2028년 5기가와트 이상, 메타는 2028년까지 3기가와트가 '보인다'고 했습니다. 모두 회사가 밝힌 계획입니다.",
                     "do": ["l4", "t4", "l5", "t5"], "at": {"l4": "오픈AI", "t4": "5기가와트", "l5": "메타는", "t5": "3기가와트가"}}],
          "decide": D("explain", "motionboard", [("bars", "같은 단위(기가와트)이지만 해마다 새로 까는 양을 한 칸씩 세는 그림이 크기를 더 쉽게 잡음"),
                                                  ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "승1 — 고객의 계획이 얼마만큼인가를 칸(1칸=1기가와트)으로 — 숫자만 말하면 '그게 얼마냐'가 안 잡힘(§3-0)",
                      "앤트로픽 한 곳의 2028년 계획이 올해의 10배라는 크기를 잡는다")})
mo = BOX["doc_q4_moore"]
S.append(zoom("doc_q4_moore", lbl("doc_q4_moore"),
              [zoom_focus(mo, 0, 0, ko="정치 위험, 자금 위험, 부지·전력·건물 위험이 있다"),
               zoom_focus(mo, 1, 1, ko="그런데 왜 이렇게 오래 간다고 보나"),
               zoom_focus(mo, 2, 2, ko="2028년 부지는 약 40곳으로 추정한다"),
               zoom_focus(mo, 3, 3, ko="그중 대략 60% 가 선다고 판단한다")],
              [{"say": "12월 9일 콜의 전사본입니다. 모건스탠리의 조지프 무어가 물었습니다. 정치 위험도 있고, 자금 위험도 있고, 부지 위험도 있는데,"},
               {"say": "어떻게 이 전망을 그렇게 멀리까지 내놓느냐고. 왜 그렇게 오래 간다고 보느냐고. 앞서 탄이 CNBC에서 쓴 '오래 간다'가 이번엔 질문으로 돌아왔습니다."},
               {"say": "탄은 2027년 부지는 대부분 확정됐다고 답한 뒤, 2028년을 이렇게 말했습니다. 부지는 약 40곳이고, 40곳이 모두 서지는 않을 걸로 본다고."},
               {"say": "판단으로는 대략 60%가 선다고."}],
              "승1 — 애널리스트의 위험 열거(정치·자금·부지)와 탄의 답을 원문 그대로. 같은 단어 durable 로 되물은 대목", "'오래 간다'를 어떻게 따지는지, 그 근거가 40곳·60%라는 것을 문서로 본다"))
S.append({"type": "motionboard", "title": "2028년 부지 40곳 — 약 60%가 선다는 가정",
          "label": "4분기 콜 전사본 혹 탄 답변(⚠️ 음성 재확인 전) · 부지 수와 매출이 정확히 비례한다는 설명은 콜에 없음 · 칸 하나 = 부지 한 곳",
          "els": {"t": {"kind": "tiles", "x": 700, "y": 490, "cols": 8, "rows": 5, "cell": 64, "gap": 10, "shape": "circle", "fill": "gray"},
                  "k": {"kind": "text", "x": 1470, "y": 330, "text": "2028년 데이터센터 부지 약 40곳", "size": 40},
                  "m": {"kind": "card", "x": 1470, "y": 560, "icon": "building-2", "label": "탄이 보는 2028년에 서는 곳", "value": "약 60% — 스물네 곳 안팎", "w": 640},
                  "n": {"kind": "text", "x": 1470, "y": 790, "text": "탄의 판단: '모두 선다'가 아니라 '약 60%' — 2,300억에 깔렸는지는 우리가 읽은 것", "size": 34, "color": "muted"}},
          "beats": [{"say": "40곳을 그림으로 놓아 보겠습니다. 칸 하나가 데이터센터 부지 한 곳입니다.",
                     "do": ["t", "k"], "at": {"t": "그림으로", "k": "40곳을"}},
                    {"say": "탄의 말대로라면 이 가운데 약 60%, 스물네 곳 안팎이 2028년에 선다는 가정입니다.",
                     "do": [{"paint": "t", "from": 0, "n": 24, "color": "gold"}, "m"], "at": {"m": "60%"}},
                    {"say": "이건 매출이 60%라는 말이 아닙니다. 부지 수와 매출이 그대로 비례한다는 설명은 콜에 없었습니다.",
                     "do": [{"hi": "m"}], "at": {"m": "매출이"}},
                    {"say": "다만 탄은 2028년 전망을 '모든 부지가 선다'가 아니라 '대략 60%'로 판단한다고 했습니다. 탄이 2028년을 '말한 대로'라고 했으니, 이 60% 판단은 9월의 2,300억에 이미 들어 있는 셈입니다.",
                     "do": ["n"], "at": {"n": "다만"}}],
          "decide": D("explain", "motionboard", [("bars", "개수(40곳 중 24곳)를 막대 높이로 보이면 '곳'이 아니라 '크기'로 읽힘"),
                                                  ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "승1 — 40곳·60%를 칸 40개로, 말하는 순간 24칸이 채워짐(숫자를 그림으로 크기 잡기 §3-0)", "40곳 중 약 24곳이라는 크기와, 이 60%가 매출이 아니라 부지 이야기라는 것을 안다",
                      differs="앞 장면은 계획(기가와트), 여기는 그 계획을 받는 부지가 얼마나 서나 — 같은 칸 그림이라도 단위가 다름")})
hc = BOX["doc_q4_haircut"]
S.append(zoom("doc_q4_haircut", lbl("doc_q4_haircut"),
              [zoom_focus(hc, 0, 0, ko="부지·공급·고객의 설치 능력을 보고, 거기서 '깎는' 판단을 한다"),
               zoom_focus(hc, 1, 1, ko="더 현실적이고 달성 가능한 수준으로 낮춘다")],
              [{"say": "이 숫자가 어떻게 정해졌는지는, BNP파리바 칼 애커먼의 질문에 대한 답에 있습니다. 2028년 전망이 이미 자금이 확정된 사업들로 뒷받침되느냐, 40곳이 다 서려면 직접 금융을 늘리느냐는 물음이었습니다. 탄은 먼저 자금 지원은 신중하게 하고 있고 이건 바뀔 것이라고 했습니다. 그리고 숫자는 이렇게 정한다고 했습니다. 공급망과 고객의 배치 능력, 부지가 단계마다 어디까지 왔는지를 보고,"},
               {"say": "그 판단에서 깎아, 더 현실적이고 달성할 수 있는 수준으로 낮춘다고. 탄이 깎는 기준으로 든 것은 공급망, 고객의 배치 능력, 부지였습니다. 그러니 숫자가 흔들린다면, 그 기준에 들지 않은 곳을 봐야 합니다."}],
              "승1 — 'haircut'(깎음)이 숫자를 정하는 방법이라는 본인 말을 원문으로. 적용 범위의 한계도 같이", "2,300억이 이미 깎은 숫자라는 근거와 그 한계를 문서로 본다"))

# ================================================================ 승 2 — 돈
S.append(chapter(2, "돈 — 누가 값을 치르나", "banknote",
                 "깎는 기준에 들지 않은 곳, 바로 돈입니다. 칩을 사고 데이터센터를 짓는 값을 누가 치를까요. 탄은 9월 CNBC 에서 이 이야기를 직접 했습니다.", "b_poor"))
S.append(bite("b_poor", "7r1mfWVFfqk", HT, HT_ROLE, "고객 두 곳은 현금은 약하고 기업 가치는 높다 — 그래서 금융 파트너를 끌어온다",
              "9월 당시, 크레이머가 오픈AI 나 앤트로픽이 상장하지 않으면 돈을 못 받을까 걱정되지 않느냐고 묻자, 탄은 고객 여섯 곳을 이야기하며 한 호흡으로 이렇게 답했습니다.",
              [("of the six", "여섯 곳 가운데 둘, 오픈AI 와 앤트로픽은",
                "Of the six, two — OpenAI and Anthropic —"),
               ("ones that are what i consider", "제가 보기에 현금 흐름은 약하지만,",
                "ones that are what I consider cash-flow poor,"),
               ("but they are valuation", "기업 가치는 높습니다. 기술이 뛰어나니까요.",
                "but they are valuation-rich because they have great technology."),
               ("and we are creating", "저희는 이들이 최상위 모델을 계속 키울 수 있게 아주 좋은 제품을 만들어 주고 있고,",
                "And we are creating very good products for these guys to enable them to continue to improve their frontier model development."),
               ("frontier model development", "이들이 지금까지 아주 성공적이었던 만큼,",
                "Given their performance, they have been very successful so far."),
               ("we are enabled", "그래서 이들을 위해 강한 금융 파트너를 끌어들이는 판을 만들고 있습니다.",
                "We are creating a platform by bringing in strong financial partners."),
               ("not your traditional", "전통적인 금융 쪽이 아니라, 이 회사들의 신용과 기회와 잠재력을 보고 신용을 내줄 의향이 있는 파트너입니다.",
                "Not your traditional finance partners, but partners willing to look at these companies and extend them credit.")],
              "extend them credit",
              "승2 시작 — 돈의 고리에서 가장 약한 곳(오픈AI·앤트로픽 = 현금 흐름 약함)과 그 답(금융 파트너를 끌어온다)을 한 생각 그대로, 끊지 않고 본인 입으로",
              "탄 스스로 두 고객의 약점을 '현금 흐름'이라 부르고, 그 구멍을 금융 파트너로 메운다는 한 생각을 듣는다", vf=CNBC_VF))
S.append(bite("b_partners", "7r1mfWVFfqk", HT, HT_ROLE, "금융 파트너는 찾기 어렵지 않다 — 두 곳의 수요는 아주 크다",
              "앞 발언의 뜻은, 두 고객의 현금이 약하다는 걸 탄 본인이 인정하고 그 구멍을 바깥 금융으로 메운다는 것입니다. 그 돈이 정말 들어오느냐는 크레이머의 물음에, 탄은 이렇게 답했습니다.",
              [("we're finding out", "이런 금융 파트너를 찾는 건 전혀 어렵지 않다는 걸 알고 있습니다.",
                "we're finding out that it's not difficult at all to find"),
               ("this kind of financial partners", "이 회사들의 인프라에 돈을 대려는 파트너가 들어옵니다,",
                "this kind of financial partners willing to come in and fund the infrastructure of these guys"),
               ("even as the demand", "이 두 곳의 수요가 앞으로 몇 해 동안 정말 크다는 점에서도 그렇습니다.",
                "even as the demand from these two guys is just huge over the next few years.")],
              "next few years",
              "승2 — 돈이 어디서 오는지의 답(금융 파트너)을 본인 말로. 이 낙관이 '파트너가 있다'에 있다는 것 — 뒤에서 브로드컴 자신의 보증과 맞댐",
              "탄이 돈의 고리를 '금융 파트너가 있다'로 막는다는 것을 듣는다", vf=CNBC_VF))
S.append(bite("b_leap", "pYMsjVcvlAw", HT, HT_ROLE, "앤트로픽 지원은 믿음의 도약이었다",
              "6월 블룸버그 테크에서는 진행자가, 앤트로픽의 자금 조달 구조와, 수요가 안 따라줄 때 어떻게 막느냐고 물었습니다. 탄은 이 거래를 이렇게 불렀습니다.",
              [("a leap of faith that", "앤트로픽이, 그리고 코딩 도구로 기업을 공략하는 그들의 사업 모델이 차이를 만들어 낼 거라는 — 믿음의 도약이었습니다.",
                "a leap of faith that Anthropic and generative AI and Anthropic through its business model of addressing enterprises with code assistance, coding tools would make a difference."),
               ("we went in on that leap of faith", "저희는 그 믿음의 도약에 뛰어들었고, 지금까지는 큰 베팅이었다고 생각합니다.",
                "We went in on that leap of faith, and I guess to date, that was a great bet.")],
              "great bet",
              "승2 — 같은 사람이 돈을 대는 일을 '믿음의 도약'이라 부른 6월 원본. 9월의 '금융 파트너가 있다'와 같은 줄기, 다른 말씨",
              "탄이 이 거래를 스스로 '도약'이라고 불렀다는 것을 듣는다"))
cr = BOX["doc_q4_crutch"]
# 아리아 질문 줄 — 전사본 화면(doc_q4_crutch.png)에서 잰 글자 상자 (12-11 검수: 뜻 판이 말보다 앞서던 것을 질문 → 답 순서로)
CR_Q = {"boxes": [{"frag": "How sensitive do you think is their CapEx commitment based on their token pricing and", "box": [297, 188, 730, 32]}]}
S.append(zoom("doc_q4_crutch", lbl("doc_q4_crutch"),
              [zoom_focus(CR_Q, 0, 1, ko="두 회사의 투자 약속은 토큰 가격·매출에 얼마나 민감한가"),
               zoom_focus(cr, 0, 2, ko="보증으로 돕는 고객은 두 곳뿐이다"),
               zoom_focus(cr, 1, 3, ko="신중하게, 일부를 떠받치는 방식으로 컴퓨팅 수요를 돕는다"),
               zoom_focus(cr, 2, 4, ko="그들이 커지면 우리가 주는 버팀목에서 독립하길 기대한다")],
              [{"say": "앞의 세 발언의 뜻은, 두 고객의 돈이 약하다는 걸 탄도 알고, 그 빈자리를 바깥 금융과 '지금까지 맞은 베팅'이라는 믿음으로 메우고 있다는 것입니다. 이제 브로드컴 자신이 얼마나 받치는지, 12월 콜 원문으로 풀겠습니다."},
               {"say": "BofA 의 비벡 아리아는 이렇게 물었습니다. 최첨단 AI 회사 두 곳의 지출이 AI 서비스 가격이나 매출이 흔들릴 때 얼마나 민감하냐고."},
               {"say": "탄은 질문을 거꾸로 답하겠다며 시작했습니다. 우리가 떠받쳐 주는 고객은 두 곳뿐이고,"},
               {"say": "그것도 신중하게, 일부를 떠받치는 방식으로만 한다고."},
               {"say": "그리고 이렇게 덧붙였습니다. 이들이 커지면서, 우리가 주는 버팀목에서 독립하길 기대한다고."}],
              "승2 — 돈의 고리에서 브로드컴 자신의 몫(부분 보증)을 본인 말 원문으로. 9월의 '파트너'와 12월의 '버팀목'이 다른 말이라는 것까지", "돈의 고리의 한 칸을 브로드컴 자신이 맡고 있다는 것을 문서로 본다",
              situation="say-vs-do"))
rv = BOX["doc_q4_rvg"]
S.append(zoom("doc_q4_rvg", lbl("doc_q4_rvg"),
              [zoom_focus(rv, 0, 0, ko="보증 노출은 2026년 11월 1일 기준 15억 달러였다"),
               zoom_focus(rv, 1, 1, ko="2027 회계연도 말에는 약 500억 달러가 될 전망이다")],
              [{"say": "그 버팀목의 정체는 재무 책임자 에이미 투에너가 설명했습니다. 브로드컴은 두 고객에게 일종의 '값 지킴 약속'을 해 줬고, 이 약속에서 브로드컴은 돈을 빌려주는 쪽도 빌리는 쪽도 아니라고 재무 책임자가 말했습니다. 제한된 직접 대출과 임대는 따로 있다고도 했습니다. 고객이 빌린 컴퓨터 설비의 나중 값이 약속한 값 밑으로 떨어지면 그 차액을 메워 주는 것으로, 회사는 이를 잔존가치 보증이라고 부릅니다. 지금까지 맺은 건 두 건입니다. 보증으로 걸린 금액은 15억 달러였고,"},
               {"say": "2027 회계연도 말에는 약 500억 달러가 될 전망이라고 했습니다."}],
              "승2 — 보증 15억→약 500억을 재무 책임자의 문장 그대로(출처·기준일 포함). 보증이 무엇인지를 쉬운 말로 풀고 두 건뿐이라는 범위도", "보증이 무엇이고 얼마까지 커진다는 것을 문서로 본다",
              situation="say-vs-do"))
S.append({"type": "bars", "title": "보증 노출 — 15억에서 약 500억 달러로 (크기 비교)", "skin": "dark-doc", "emph": 1, "unit": "억 달러",
          "label": "브로드컴 4분기 콜 전사본(재무 책임자) — 노출 15억(2026.11.01)·약 500억(2027 회계연도 말 전망) · 잉여현금흐름 453억(지난 회계연도) · 기준 날짜가 서로 달라 크기를 가늠하는 용도",
          "items": [{"label": "보증 노출 (11월 1일)", "value": 15, "text": "15억", "t": "15억"},
                    {"label": "보증 노출 (2027 회계연도 말 전망)", "value": 500, "text": "약 500억", "t": "500억"},
                    {"label": "지난 회계연도 잉여현금흐름", "value": 453, "text": "453억", "t": "잉여현금흐름"}],
          "beats": [{"say": "이 보증을 크기로 놓아 보겠습니다. 15억 달러가, 한 해 뒤 약 500억 달러가 될 전망입니다. 보증은 두 고객 쪽에 설비가 깔리는 만큼 생기니, 500억은 그만큼 설비가 깔린다는 계획이기도 하고, 브로드컴이 나눠 지는 몫이 그만큼 커진다는 뜻이기도 합니다.",
                     "hold": "막대 두 개가 서는 동안 보증이 커지는 이유를 이어 듣는 박자(그림은 15억·500억 두 막대)"},
                    {"say": "500억은 한 해 쓰고 남긴 현금, 잉여현금흐름 453억보다 큽니다. 기준 날짜가 달라 정확한 비교는 아니고, 크기를 가늠하는 눈금입니다.",
                     "hold": "잉여현금흐름·현금 막대가 이 박자의 낱말(t)에 맞춰 자라는 동안 비교 문장을 끝까지 듣는 박자"},
                    {"say": "회사는 이 보증이 발동될 가능성은 낮고 발동돼도 금액은 아주 작을 걸로 본다고 했습니다. 보증은 5년 임대 기간 동안 줄어들고, 고객의 재무 상태와 설비 가치가 그 앞을 여러 겹으로 막고 있다고도 했습니다. 이 막대는 손실 예상이 아니라, 그 말이 틀릴 때의 상한입니다.",
                     "hold": "막대 넷이 모두 선 눈금을 그대로 둔 채, 회사 쪽 설명과 그 틀릴 경우의 크기를 같은 그림 위에서 듣는 박자(그림이 곧 눈금)"}],
          "decide": D("explain", "bars", [("motionboard", "같은 단위의 값 넷을 한눈에 — 막대 높이가 곧 크기"),
                                           ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "승2 — 15억→500억을 회사 자신의 현금 눈금(잉여현금흐름)과 나란히 — '얼마만큼인가'를 그림으로(§3-0). 회사 쪽 낙관(발동 가능성 낮음)도 같은 박자에", "보증 노출이 회사 현금과 견줄 크기까지 커진다는 것을 잡는다",
                      differs="장면 6·8 은 계획·부지를 칸으로 세는 설명 무대, 여기는 서로 다른 기준의 금액 넷을 같은 눈금에 세우는 막대 — 칸으로는 억 단위 비교가 안 됨")})

# ================================================================ 전(轉)
S.append(chapter(3, "그런데 — 2,300억을 다시 말하지 않았다", "scale",
                 "그런데 숫자 자체는 그대로일까요. 12월 콜에서 2027년 숫자는 올랐고, 2028년 숫자는 다시 말해지지 않았습니다.", "b_leap",
                 no_bite="이 장의 근거는 콜 전사본의 문장과 숫자 계산 — 4분기 콜 음성은 구하지 못함. 같은 사람의 영상 발언은 기·2장에 둠"))
S.append({"type": "bars", "title": "AI 반도체 매출 — 회사가 제시한 경로 (억 달러)", "skin": "dark-doc", "emph": 3,
          "unit": "",
          "label": "브로드컴 3분기 콜(9/2)·4분기 콜(12/9) — 2026 회계연도 580억(실적+전망) · 2027: 9월 1,150억 → 12월 1,250억 · 2028: 9월 2,300억, 12월엔 '말한 대로' · 2.0배→1.84배는 이 채널의 계산 · 회계연도 11월 마감",
          "items": [{"label": "2026 회계연도", "value": 580, "text": "580억", "t": "580억"},
                    {"label": "2027 회계연도 (9월 전망)", "value": 1150, "text": "1,150억", "t": "1,150억"},
                    {"label": "2027 회계연도 (12월 전망)", "value": 1250, "text": "1,250억", "t": "1,250억"},
                    {"label": "2028 회계연도 (9월 제시)", "value": 2300, "text": "2,300억", "t": "2,300억"}],
          "beats": [{"say": "9월에는 해마다 두 배였습니다. 올해 580억 달러에서 2027년 1,150억, 다시 2028년 2,300억. 두 번 다 두 배라서 '다시 두 배'라는 말이 붙었습니다."},
                    {"say": "그런데 12월에 2027년 전망이 1,250억 달러로 올랐습니다. 2028년이 9월 숫자 그대로라면, 1,250억에서 2,300억은 두 배에 못 미치는 약 1.84배입니다."},
                    {"say": "2028년이 그대로라면 두 배가 아니게 되고, 함께 올랐다면 회사가 그 말을 아낀 것입니다.",
                     "hold": "막대 넷이 선 경로를 그대로 두고 계산의 한계(철회 아님)를 끝까지 듣는 박자"}],
          "decide": D("explain", "bars", [("compare", "두 대상 비교가 아니라 한 줄기의 네 값 — 막대가 해마다의 크기를 이어 보임"),
                                           ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "전 — 확인된 뒤집기: 2027 상향으로 2028 '다시 두 배'가 1.84배가 됨(계산) — 두 사람의 결론이 아니라 한 회사의 두 시점", "2027이 올랐는데 2028이 같으면 '두 배'가 아니라는 것을 크기로 잡는다",
                      differs="앞 막대(보증)는 크기 눈금, 여기는 해마다의 경로 — 같은 bars 라도 하는 일이 다름")})
gd = BOX["doc_q4_guide"]
S.append(zoom("doc_q4_guide", lbl("doc_q4_guide"),
              [zoom_focus(gd, 1, 0, ko="2027 회계연도 AI 전망을 1,250억 달러로 올린다 (전엔 1,150억)"),
               zoom_focus(gd, 2, 1, ko="2028년에는 이 강한 흐름이 '앞서 제시한 것'에 맞춰 이어질 것이다"),
               zoom_focus(gd, 0, 2, ko="2028년에는 부지(LPS)가 충분하고도 남는다")],   # 12-11 검수: {"beat":1,"out"} 이 둘째 박자 확대를 덮어 원문이 안 읽혔음
              [{"say": "4분기 콜 첫머리 발표문입니다. 2027 회계연도 AI 전망을 1,250억 달러로 올린다고 했습니다."},
               {"say": "2028년에 대해서는, 이 강한 흐름이 앞서 제시한 것에 맞춰 이어질 것으로 본다는 한 문장이 전부였습니다. 숫자는 없습니다."},
               {"say": "같은 발언에서 2028년 부지는 '충분히 많다'고 했습니다. 충분하다는 말이 모두 쓴다는 뜻은 아니라는 건, 앞서 본 40곳과 60%가 보여 줍니다."}],
              "전 — 2028이 '말한 대로'로만 처리된 준비 발언 원문(숫자 없음)과 '부지 충분'의 의미를 앞 장과 이어", "2028 숫자가 이 콜에서 숫자로 다시 나오지 않았다는 것을 문서로 본다"))
nb = BOX["doc_q4_nope"]
S.append(zoom("doc_q4_nope", lbl("doc_q4_nope"),
              [zoom_focus(nb, 0, 0, ko="그 말은 2,300억 달러와 기가와트 숫자를 다시 확인한다는 뜻인가"),
               zoom_focus(nb, 1, 1, ko="그 질문엔 답하지 않겠다. 할 말은 여러 방식으로 했다"),
               {"beat": 2, "out": True}],
              [{"say": "그러면 그 '말한 대로'가 2,300억 달러와 기가와트 숫자를 그대로 다시 확인한다는 뜻이냐고, 아니면 그 숫자가 올라간 거냐고, TD 카우언의 조슈아 부찰터가 물었습니다."},
               {"say": "탄의 답입니다. 그 질문에는 답하지 않겠습니다. 할 말은 여러 방식으로 했습니다. 몇 번을 더 말해야 합니까."},
               {"say": "철회는 아닙니다. 하지만 숫자를 다시 말한 것도 아닙니다. 2,300억 달러라는 숫자는 질문에만 나오고, 탄의 입에서는 나오지 않았습니다."}],
              "전 — 2028 숫자를 다시 말해 달라는 정면 질문에 답을 거부한 대목을 원문으로(철회와 구분). 전사본 전체에서 탄의 답에 '230'이 없음을 확인", "다시 말하지 않았다는 사실을, 철회로 읽지 않고 정확히 안다",
              situation="say-vs-do"))
S.append({"type": "versus", "insight": True, "even": True, "title": "갈리는 고리 — 수요가 아니라 돈",
          "label": "혹 탄: CNBC 2026.09.14·4분기 콜 12/9 · 질문한 쪽: 모건스탠리·BofA·BNP파리바 애널리스트의 콜 질문(결론이 아니라 물음) · 의견이며 사실이 아닙니다",
          "left": {"value": "수요가 공급을 넘는다 — 숫자는 간다", "label": "혹 탄 · 브로드컴 CEO (칩을 파는 쪽)", "icon": "trending-up"},
          "right": {"value": "그 수요가 값을 치를 수 있나", "label": "콜에서 물은 쪽 · 정치·자금·부지 위험, AI 서비스 값이 꺾이면", "icon": "help-circle"},
          "beats": [{"say": "그러면 두 쪽은 어디서 갈릴까요. BofA 의 아리아가 2,300억 달러가 여전히 괜찮으냐고 묻자 탄은 '흐름이 강하고, 좋아 보인다'고만 답했습니다. 탄은 수요가 아주 강하고 오래 간다고 말합니다. 콜에서 물은 쪽도 수요가 없다고 하지 않습니다. 정치와 자금, 부지의 위험이 있는데도 그렇게 멀리까지 확신하느냐고 물었고, AI 서비스 가격이나 매출이 꺾이면 두 고객이 어떻게 하느냐고 물었습니다.",
                     "hold": "두 칸(수요가 크다 / 그 수요가 값을 치르나)이 이미 놓여 있고 정리 문장을 끝까지 듣는 박자"},
                    {"question": "갈리는 고리 — 수요가 아니라 돈",
                     "say": "둘이 갈리는 고리는 수요가 아니라 돈입니다. 수요가 커도, 그 수요를 값으로 바꿔 줄 두 고객의 지급 능력이 약하면 숫자는 줄어듭니다. 탄은 금융 파트너와 앞으로의 성장으로 이 고리를 막고, 물은 쪽은 그 고리가 얼마나 질기냐를 묻습니다. 두 쪽 모두 자기 자리가 있습니다. 탄은 이 칩을 파는 쪽이고, 애널리스트들은 숫자를 맞혀야 하는 쪽입니다.",
                     "hold": "결론 문장을 끝까지 듣는 곳 — 두 칸은 이미 놓여 있음"}],
          "decide": D("compare", "versus", [("checklist", "같은 종류(무엇이 약한가)의 두 쪽이라 좌우 대칭"),
                                           ("map_causal", "갈래가 둘뿐 — 지도까지는 필요 없음")],
                      "전-3 갈리는 지점 — 반대 시각을 같은 대상(2028 숫자의 지속성)에 겨누는 물음으로. 물은 쪽의 결론은 단정하지 않음(질문 ≠ 결론)", "두 쪽이 수요가 아니라 돈에서 갈린다는 것을 한 장면으로 기억한다")})

# ---- 발언 → 그날 주가 반응 → 연관 종목 (템플릿 §5 4-2)
_MK = "미국 12/10 종가 등락: Yahoo Finance 일봉(2026-12-11 조회) · 한국 12/10 종가(한국 장은 미국 급락보다 먼저 마감) · 원인을 단정하지 않음"
S.append({"type": "motionboard", "title": "콜 다음 날 — 시장이 읽은 것", "label": _MK,
          "els": {"h": {"kind": "text", "x": 960, "y": 170, "text": "12월 10일 미국 장 — 나스닥 -3.03% · 반도체 지수 -4.69%", "size": 42},
                  "a": {"kind": "card", "x": 360, "y": 380, "icon": "trending-up", "label": "브로드컴", "value": "+1.99%", "w": 360},
                  "b": {"kind": "card", "x": 760, "y": 380, "icon": "trending-down", "label": "마벨 (맞춤 칩 경쟁)", "value": "-5.66%", "w": 360},
                  "c": {"kind": "card", "x": 1160, "y": 380, "icon": "trending-down", "label": "AMD", "value": "-6.94%", "w": 360},
                  "d": {"kind": "card", "x": 1560, "y": 380, "icon": "trending-down", "label": "엔비디아", "value": "-5.46%", "w": 360},
                  "m": {"kind": "card", "x": 560, "y": 680, "icon": "trending-down", "label": "마이크론 (메모리)", "value": "-3.97%", "w": 360},
                  "k1": {"kind": "card", "x": 960, "y": 680, "icon": "trending-up", "label": "SK하이닉스 · 한국 12/10", "value": "+3.17%", "w": 360},
                  "k2": {"kind": "card", "x": 1360, "y": 680, "icon": "trending-up", "label": "삼성전자 · 한국 12/10", "value": "+2.47%", "w": 360},
                  "t": {"kind": "text", "x": 960, "y": 900, "text": "새 숫자는 2027 상향 — 2028 숫자는 새로 나오지 않았다", "size": 40}},
          "beats": [{"say": "그러면 시장은 이 콜을 어떻게 읽었을까요. 콜은 미국 12월 9일 장이 끝난 뒤였고, 12월 10일 미국 장이 첫 반응이었습니다. 이날 나스닥은 3.03%, 반도체 지수는 4.69% 빠졌습니다.",
                     "do": ["h"], "at": {"h": "나스닥은"}},
                    {"say": "그런데 브로드컴은 1.99% 올랐습니다. 같은 날 맞춤 칩에서 맞서는 마벨은 5.66%, AMD 는 6.94%, 엔비디아는 5.46% 내렸습니다.",
                     "do": ["a", "b", "c", "d"], "at": {"a": "브로드컴은", "b": "마벨은", "c": "AMD", "d": "엔비디아는"}},
                    {"say": "콜에서 새로 나온 숫자는 2027년 상향과 AI 매출 245% 증가였고, 2028년 숫자는 새로 나오지 않았습니다. 그러니 이 상승을 2,300억이 확인됐다는 신호로 읽을 수는 없습니다. 앞에 든 종목들이 빠질 때 브로드컴은 올랐다는 것까지가 이날의 사실입니다.", "hold": "세 문장이 한 판단(새 숫자 → 2028은 없음 → 신호로 못 읽음)이고 등락 칸은 이미 놓여 있음",
                     "do": ["t", {"hi": "a"}], "at": {"t": "시장이", "a": "시장이"}},
                    {"say": "미국 메모리 업체 마이크론도 3.97% 내렸습니다. 한국은 12월 10일 장이 이 급락보다 앞서 끝났고, SK하이닉스는 3.17%, 삼성전자는 2.47% 올랐습니다. 콜에 메모리 업체 이름은 없었지만, 재무 책임자는 2027·2028년 물량의 웨이퍼와 메모리를 미리 돈을 내고 잡는다고 했고, 그 선금은 고객이 맡긴 예치금이 대부분 메웁니다. 한국 메모리를 가진 분도 이 고객들의 돈줄을 같이 보게 됩니다.",
                     "do": ["m", "k1", "k2"], "at": {"m": "마이크론", "k1": "SK하이닉스는", "k2": "삼성전자는"},
                     "hold": "한국·메모리 세 칸을 놓은 채 선금 문장을 끝까지 듣는 박자"}],
          "cards_only": "등락률 일곱 개를 한 판에 놓는 표 — 부호가 있는 값이라 막대 크기 그림은 방향을 가리고, 종목별 한 칸이 본체",
          "decide": D("explain", "motionboard", [("bars", "상승·하락이 섞인 부호 있는 값이라 막대 높이로 놓으면 방향이 가려짐"),
                                                  ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "전→결 이음 — 발언 → 그날 주가 반응 → 연관 종목(맞춤 칩 경쟁사·메모리·한국 종목) (템플릿 §5 4-2). 말과 주가의 인과는 단정하지 않고 읽는 법만",
                      "콜 뒤 시장이 2028이 아니라 2027을 샀다는 것, 같은 날 연관 종목은 같이 빠졌다는 것을 안다", ["manual/templates/market-analysis.md#5"],
                      differs="앞은 말·원문, 여기는 시세 — 근거 종류가 다름")})

# ================================================================ 결(結)
S.append(chapter(4, "답 — 그리고 무엇이 판가름하나", "flag",
                 "처음 질문으로 돌아가겠습니다. 내 주식이 기대고 있는 이 2,300억 달러는 무엇 위에 서 있고, 어느 고리가 꺾이면 줄어드는가.", "b_durable",
                 no_bite="결론·판가름 정리 장 — 새 발언을 더하지 않고 앞 장의 발언·원문으로 답함"))
S.append({"type": "motionboard", "title": "답 — 보이는 선이지 주문서가 아니다",
          "label": "답은 이 채널의 해석(가설) · 근거: 3분기·4분기 콜 전사본(⚠️ 음성 재확인 전)·CNBC 9/14 · 투자 권유가 아닙니다",
          "els": {"c": {"kind": "card", "x": 960, "y": 330, "icon": "eye", "label": "2028년 2,300억 달러 — '보이는 선'이지 계약된 매출로 확인된 숫자가 아니다", "w": 1300},
                  "a": {"kind": "card", "x": 360, "y": 600, "icon": "users", "label": "고객 계획", "value": "회사 발표", "w": 360},
                  "b": {"kind": "card", "x": 760, "y": 600, "icon": "building-2", "label": "부지", "value": "40곳 중 약 60%", "w": 360},
                  "d": {"kind": "card", "x": 1160, "y": 600, "icon": "package", "label": "공급", "value": "확보했다고 함", "w": 360},
                  "e": {"kind": "card", "x": 1560, "y": 600, "icon": "banknote", "label": "돈 (가장 약해 보임)", "value": "보증 15억→약 500억", "w": 360},
                  "f": {"kind": "text", "x": 960, "y": 840, "text": "꺾인다면 수요보다 두 고객의 지급 능력일 가능성 (가설)", "size": 42}},
          "beats": [{"say": "답은, 2,300억 달러는 '보이는 선'이지 주문서가 아니라는 것입니다.",
                     "do": ["c"], "at": {"c": "답은"}},
                    {"say": "그 선은 네 고리 위에 있습니다. 고객의 계획은 회사가 발표한 것이고, 부지는 회사가 40곳 가운데 약 60%가 선다고 보는 쪽, 공급은 확보했다고 합니다.",
                     "do": ["a", "b", "d"], "at": {"a": "고객의", "b": "부지는", "d": "공급은"}},
                    {"say": "가장 약해 보이는 고리는 돈입니다. 오픈AI 와 앤트로픽은 탄 본인의 말로 현금 흐름이 약하고, 그 일부를 브로드컴의 보증이 받칩니다.",
                     "do": ["e"], "at": {"e": "돈입니다"}},
                    {"say": "이 보증이 15억 달러에서 약 500억 달러로 커질 전망입니다.",
                     "do": [{"hi": "e"}], "at": {"e": "15억"}},
                    {"say": "숫자가 꺾인다면, 그곳은 수요보다 돈일 가능성이 큽니다. 두 고객이 스스로 설 때까지, 브로드컴은 숫자를 받치는 쪽이면서 그 숫자의 위험을 나눠 지는 쪽이기도 합니다.",
                     "do": ["f"], "at": {"f": "수요가"},
                     "hold": "결론 한 줄(f)을 끝까지 듣는 마지막 박자 — 앞 두 문장은 같은 한 줄의 이유"}],
          "cards_only": CARDS_WHY,
          "decide": D("conclusion", "motionboard", [("checklist", "답은 네 고리 + 한 줄 — 목록보다 한눈의 배치"),
                                                     ("versus", "누가 이기나가 아니라 한 숫자를 받치는 네 고리")],
                      "결-1·결-2 처음 질문에 조건부 한 줄 답 (§5-00 결)", "질문의 답이 '네 고리 중 가장 약한 건 돈, 그 위에 브로드컴의 보증'이라는 것을 잡는다",
                      ["manual/09-market-daily.md#5-00"], differs="#3 은 질문과 결론 예고, 여기는 그 결론을 네 고리의 상태로 닫는 답")})
WRONG = {"type": "motionboard", "insight": True, "title": "이 답이 틀릴 수 있는 곳, 그리고 내 계좌",
         "label": "틀리는 경우는 이 채널의 해석 · 브로드컴 투자자 기준 · 투자 권유가 아닙니다",
         "els": {"y": {"kind": "card", "x": 500, "y": 280, "icon": "trending-up", "label": "이렇게 풀리면 숫자는 더 단단해진다", "value": "두 고객이 보증 없이 스스로 서고 자금을 조달", "w": 840},
                 "n": {"kind": "card", "x": 1420, "y": 280, "icon": "trending-down", "label": "이렇게 흔들리면 줄어든다", "value": "두 고객 지출이 꺾이거나 보증이 발동", "w": 840},
                 "m": {"kind": "card", "x": 960, "y": 560, "icon": "wallet", "label": "브로드컴을 가진 분", "value": "2,300억 숫자보다, 다음 보고서의 보증 노출 줄", "w": 1000}},
         "beats": [{"say": "이 답이 틀릴 수 있는 곳도 적어 두겠습니다. 앤트로픽의 상장은 이미 도움이 된다고 탄이 12월 콜에서 말했습니다. 두 고객이 자금 조달로 보증 없이 스스로 서면, 가장 약한 고리가 풀려 숫자는 더 단단해집니다. 탄이 기대하는 '버팀목에서의 독립'입니다.", "hold": "풀리는 조건 한 갈래를 설명하는 세 문장 — 칸은 이미 놓여 있음",
                    "do": ["y"], "at": {"y": "오픈AI"}},
                   {"say": "반대로 두 고객의 지출이 AI 서비스 가격이나 매출 둔화로 꺾이거나 보증이 발동하면, 수요가 있어도 숫자는 줄어듭니다.",
                    "do": ["n"], "at": {"n": "반대로"}},
                   {"say": "브로드컴이나 AI 반도체를 가진 분이 볼 것은 2,300억이라는 헤드라인이 아니라 보증 줄입니다. 500억 전망이 그대로인지와, AI 매출 260억 전망이 같이 맞는지입니다.",
                    "do": ["m"], "at": {"m": "브로드컴을"}}],
         "cards_only": "만약 → 그러면 두 갈래와 계좌 두 줄이 본체인 정리 글자판 (조건문을 문장으로 놓는 박자)",
         "decide": D("point", "motionboard", [("versus", "갈래가 둘 + 계좌 두 줄 — 좌우 맞대기로 못 담음"),
                                              ("checklist", "판가름 목록은 바로 뒤 한 장 — 여기는 조건 두 갈래")],
                     "결-4 우리 답의 약점(§5-0-1 만약에 검수) 양쪽 방향 + korea_tie(메모리 선지급은 #5 한 문장 — 업체 이름이 콜에 없어 잇지 않음)",
                     "이 답이 어디서 틀릴 수 있는지, 내 계좌에서 무엇을 보면 되는지 안다", differs="바로 앞은 처음 질문에 대한 답, 여기는 그 답이 뒤집히는 조건")}
S.append(WRONG)
S.append({"type": "checklist", "skin": "dark-doc", "g_skip": True,
          "label": "2027.03.03 미국 장 마감 후 1분기(FY27) 실적: 브로드컴 4분기 콜 마무리에서 예고",
          "title": "판가름 — 다음 기록", "x": 150, "text_w": 880,
          "pics": [{"t": "3.3", "kind": "pins", "range": [2026.8, 2027.35], "head": "다음 기록 (미국 날짜)",
                    "ticks": [[2026.94, "12.9"], [2027.17, "3.3"]],
                    "items": [{"t": "3.3", "at": 2027.17, "name": "브로드컴", "say": "1분기 실적", "side": "warn", "pos": "up", "w": 240}]}],
          "rows": [{"label": "3월 3일(미국) — 1분기 보고서", "state": "date"},
                   {"label": "볼 것: 보증 노출 · AI 매출 260억 달러", "state": "date"},
                   {"label": "매출 맞추고 500억 그대로 → 계획대로 (가설)", "state": "date"},
                   {"label": "매출 못 미치는데 보증만 늘면 → 무거워짐", "state": "date"},
                   {"label": "두 고객이 자금 끌어와 보증 줄면 → 풀림", "state": "date"}],
          "beats": [{"say": "답을 먼저 알려 줄 신호는 2027년 3월 3일 미국 장 마감 후 나오는 1분기 보고서입니다. 한국 시간으로는 3월 4일 아침입니다. 회사가 보증 노출과 500억 전망을 다시 밝히는지, AI 매출 260억 달러와 함께 보겠습니다.", "hold": "날짜·한국 시간·볼 것이 한 문장 흐름 — 달력 핀 한 장이 곧 화면", "upto": 2},
                    {"say": "AI 매출이 260억 달러 전망을 맞추고 500억 보증 전망이 그대로면, 설비가 계획대로 깔리고 있다는 쪽입니다. AI 매출은 못 미치는데 보증만 늘거나 500억 전망이 올라가면, 돈의 고리가 무거워지는 쪽입니다. 두 고객이 자금을 끌어와 보증이 줄면, 고리가 풀리는 쪽입니다.", "upto": 5, "hold": "읽는 법 세 갈래를 한 줄 판 위에서 이어 듣는 마지막 박자(갈래마다 줄을 따로 두면 판이 길어짐)"}],
          "decide": D("point", "checklist", [("bars", "아직 나오지 않은 기록 — 크기로 세울 수 없음"),
                                             ("motionboard", "날짜가 핵심 — 달력 핀 그림 하나가 순서를 보여 줌")],
                      "결-3 판가름 날짜·문서 (§5-00 결) — 체크리스트 오른쪽은 그림 하나(달력 핀)", "다음 몇 달 동안 무엇이 답을 내놓는지 안다",
                      differs="바로 앞은 '틀리는 조건'(만약→그러면 글 판), 여기는 아직 오지 않은 날짜 하나의 달력 — 조건이 아니라 일정")})
S.append({"type": "outro", "title": "2,300억 달러는 보이는 선 — 약한 고리는 돈일 가능성이 크다 (해석)", "sub": "출처는 설명란에 · 투자 권유가 아닙니다",
          "beats": [{"say": "혹 탄은 2028년 AI 매출 2,300억 달러가 보인다고 했고, 12월 콜에서도 그 흐름이 이어진다고 했지만, 숫자를 다시 말하지는 않았습니다."},
                    {"say": "회사는 2028년 부지 40곳 가운데 약 60%가 선다고 봤고, 가장 약한 고리는 두 고객의 돈입니다. 그 일부를 브로드컴의 보증이 받치고, 보증은 15억에서 약 500억 달러로 커질 전망입니다. 보인다는 건 시야이지 주문서가 아닙니다. 그 시야가 얼마나 단단한지는, 보증 노출을 다시 밝히는지와 AI 매출 260억 달러를 함께 보는 3월 3일 보고서가 먼저 알려 줍니다."}]})

S[0]["date_note"] = "9월 14일 · 3분기 — 열이틀 뒤"      # 첫 박자에 말하는 날짜를 화면 데이터에도 둠(v27)
S[6]["date_note"] = "12월 9일 콜"
S[8]["date_note"] = "2028년 · 40곳"
S[18]["date_note"] = "2028년 · 40곳 · 60%"

# ---------------------------------------------------------------- id·장·cuts
ch = 0
for i, s in enumerate(S, 1):
    if s["type"] == "chapter":
        ch = int(s["num"])
    s["id"] = i
    s["chapter"] = ch
    if "_cut" in s:
        CUTS[str(i)] = s.pop("_cut")

GEN = {"bars": "숫자 크기가 아니라 말·문장·조건이 중심 — 막대로 세울 값이 없음",
       "card_type": "글 카드 한 장이 아니라 원본 목소리·원문 확대·좌우 근거로",
       "journey": "장소 이동 이야기가 아님 — 날짜·조건",
       "kinetic": "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)",
       "bignum": "큰 숫자 대신 실제 자료·식 (11-26 사용자)",
       "versus": "두 의견 맞대기가 아니라 한쪽의 말·문서",
       "kb": "용어 카드가 아니라 사람의 말·문서",
       "motionboard": "설명 무대보다 원본·원문이 근거로 먼저",
       "map_causal": "인과 지도까지는 필요 없음 — 칸 몇 개로 충분",
       "cutaway3d": "물리 구조가 아니라 문서·말 — 맞는 3D 세트 없음 (템플릿 §2 '쓰지 않는다: 사람의 판단·주장')",
       "checklist": "목록으로 두면 칸마다의 무게 차이가 안 보임",
       "quote": "원본 영상·원문 화면이 있어 글 카드는 쓰지 않음",
       "timeline": "날짜가 핵심이라 달력 핀 그림 하나로", "split": "좌우 대칭이 아니라 한 줄기",
       "compare": "두 대상의 숫자 비교가 아니라 한 줄기의 값", "share": "몫(비율)이 아니라 크기·개수를 칸으로"}
_ep = P / "02_script/edit_plan.json"
if _ep.exists():
    _plan = json.loads(_ep.read_text(encoding="utf-8"))["scenes"]
    _by_no = {sc_.get("scene"): (sc_.get("recommended_scenes") or []) for sc_ in _plan}
    for s_ in S:
        rec_ = _by_no.get(s_["id"]) or []
        dc_ = s_.get("decide")
        if dc_ and rec_ and s_["type"] not in rec_ and rec_[0] not in [o["id"] for o in dc_["over"]]:
            dc_["over"].append({"id": rec_[0], "why_not": GEN.get(rec_[0], "이 박자가 하는 일에 맞는 장면으로 — 추천은 표면 모양만 봄")})

for k, f in FOOT.items():
    out = FD / f["file"]
    if not out.exists():
        vf = "scale=-2:min(1080\\,ih)" + ("," + f["_vf"] if f.get("_vf") else "")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{f['_a']:.2f}", "-i", str(SRC / f"{f['_vid']}.mp4"), "-t", f"{f['_b'] - f['_a']:.2f}",
                        "-vf", vf, "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-c:a", "aac", "-b:a", "160k",
                        "-movflags", "+faststart", str(out)], check=True)
footage = {k: {x: y for x, y in f.items() if not x.startswith("_")} for k, f in FOOT.items()}
for k, (url, title, date) in DOCS.items():
    footage[k] = {"file": f"{k}.mp4", "url": url, "who": "브로드컴", "credit": "브로드컴 실적 콜 전사본 화면(제3자 게재) · 인용",
                  "license": "인용 · 공개 전사본 일부", "rights": "quote", "cover": False, "title": title, "date": date}

TITLE = "혹 탄 \"2028년 AI 매출 2,300억 달러\" — 무엇 위에 서 있고, 어느 고리가 꺾이면 줄어드나"
brief = {
    "brand": "market", "line": "ch-market-daily", "series": "이어 읽는 시장",
    "depth": "원본형 심층 — 혹 탄 CEO 의 2028 AI 매출 2,300억 달러(9월 콜·CNBC) ↔ 12/9 4분기 콜 질의응답(부지 40곳·60%, 보증 15억→약 500억)",
    "hub_event": {"name": "브로드컴 4분기 실적·콜 — 2027 AI 전망 1,150억→1,250억, 2028 숫자는 다시 말하지 않음", "keyword": "브로드컴 · 혹 탄 · 2028 AI 매출 · 맞춤 칩 · 잔존가치 보증",
                  "date": "2026-12-09 (미국) · 한국 12-10 07:00", "move": "", "source": Q4},
    "desire": "브로드컴(과 AI 반도체)을 가진 사람으로서, 2028년 2,300억 달러가 어디까지 믿을 숫자이고 무엇을 보면 되는지 알고 싶다",
    "trigger": "브로드컴 4분기 콜 2026-12-09(미국)",
    "why_now": "4분기 콜이 나온 직후(+약 12시간) — 애널리스트가 2028 숫자의 근거를 직접 물은 첫 콜",
    "viewer_question": "혹 탄이 '보인다'고 한 2028년 2,300억 달러는 무엇 위에 서 있고, 어느 고리가 꺾이면 줄어드나",
    "question_type": "판단", "mood": ["궁금", "의심"],
    "topic": "2,300억은 '40곳 중 약 60%'를 깔고 깎은 숫자, 가장 약한 고리는 두 고객의 돈 — 그 일부를 브로드컴이 보증(15억→약 500억 달러). 2027 상향으로 2028 '다시 두 배'는 1.84배가 됨(계산)",
    "known": ["브로드컴이 2028 AI 매출 2,300억을 제시했다(9월)", "4분기에 2027 전망을 올렸다"],
    "new_angle": "숫자가 아니라 그 숫자를 받치는 고리 — 질의응답 안쪽의 40곳·60%·보증 노출·'답하지 않겠다'",
    "our_angle": "탄 원본(CNBC·Bloomberg) → 고객·부지 원문 → 돈(보증) 원문 → 전: 두 배가 1.84배·답 거부 → 결: 네 고리 답·판가름 날짜",
    "korea_tie": "삼성·SK하이닉스: 콜에서 확인된 관계는 '칩당 메모리 증가'와 '2027·2028 웨이퍼·메모리 선지급'뿐, 업체 이름은 없어 잇지 않음",
    "driver": {"type": "인물", "why": "이름 있는 CEO 의 발언(공식 인터뷰 영상) + 콜 질의응답 전사본", "angle": "숫자의 근거 해부"},
    "score": {"desire": 3, "clarity": 3, "timeliness": 3, "demand": 3, "visuals": 3, "angle": 3},
    "demand_evidence": [{"kind": "video", "detail": "해설 영상 다수(12/10): '2027 1,250억 상향, 2,300억은 말하지 않음'", "url": "https://www.youtube.com/watch?v=X79KuO8mT8Q"}],
    "visual_sources": ["CNBC Television 공식 채널", "Bloomberg Tech 공식 채널", "4분기·3분기 콜 전사본 화면"],
    "candidates": [{"topic": "혹 탄 2028 숫자 해부 (선택)", "why": "클라우드 일감 12/10 18:30 · 사용자 요청(PC 세션)"}],
    "audience": "브로드컴·AI 반도체를 가진 한국 개인 투자자",
}
(P / "01_research/topic_brief.json").write_text(json.dumps(brief, ensure_ascii=False, indent=1), encoding="utf-8")

H = {
    "asof": "2026년 12월 10일",
    "opinion_tag": False,
    "title": TITLE,
    "brand": "market",
    "zoom": "off",
    "core_message": "혹 탄은 9월 3분기 콜과 CNBC 에서 2028 회계연도 AI 매출이 다시 두 배가 되어 2,300억 달러에 이를 '시야가 있다'고 했다. 12월 9일 4분기 콜에서는 2027 전망을 1,150억에서 1,250억 달러로 올렸지만 2028은 '앞서 제시한 대로'라고만 했고, 숫자를 다시 확인해 달라는 질문에는 '답하지 않겠다'고 했다. 2028 숫자를 그대로 두면 '다시 두 배'는 약 1.84배가 된다(이 채널의 계산). 이 숫자의 근거로 탄이 직접 든 것은 고객 계획(기가와트), 2028년 부지 약 40곳 중 약 60%가 선다는 판단(이미 '깎은' 수준), 확보한 공급과 고객 선지급, 그리고 금융 파트너다. 가장 약해 보이는 고리는 돈이다 — 탄은 오픈AI·앤트로픽을 '현금 흐름은 약하고 기업 가치는 높다'고 불렀고, 브로드컴은 두 고객에 대해 잔존가치 보증을 서고 있으며 그 노출이 15억 달러에서 2027 회계연도 말 약 500억 달러로 커진다(재무 책임자 발언, 전사본 기준). 그래서 2,300억은 '보이는 선'이지 계약된 매출로 확인된 숫자가 아니다(이 채널의 해석).",
    "pronounce": {"AI": "에이아이", "AMD": "에이엠디", "CNBC": "씨엔비씨", "BofA": "뱅크 오브 아메리카", "BNP파리바": "비엔피파리바", "TD": "티디", "ARR": "에이알알", "GW": "기가와트"},
    "question": "혹 탄이 3분기 콜에서 '시야에 있다'고 한 2028년 AI 매출 2,300억 달러는 무엇 위에 서 있고, 어느 고리가 꺾이면 줄어드나?",
    "logic": [
        "기: 탄 CNBC '2028 AI 매출만으로 2,300억'(원본) → '아주 강하고 오래 간다'(원본) → 질문 + 12/9 콜의 침묵 + 결론 먼저(가장 약한 고리는 돈)",
        "승1) 고객·부지: 3분기 콜 원문('시야가 있다') → 고객 계획(기가와트 칸) → 4분기 무어 질문·40곳 60%(원문) → 40칸 중 24칸 → '깎는다'(원문)",
        "승2) 돈: 탄 CNBC '현금 흐름 약함·기업 가치 높음'(원본) → '금융 파트너 어렵지 않다'(원본) → 블룸버그 '믿음의 도약'(원본) → 4분기 '버팀목'(원문) → 보증 15억→약 500억(원문·막대)",
        "전) 두 배가 1.84배(막대) → 준비 발언 '말한 대로'(원문) → 부찰터 '답하지 않겠다'(원문) → 갈리는 고리 versus(수요가 아니라 돈)",
        "결) 답(네 고리, 약한 건 돈) → 틀리는 경우·내 계좌(메모리 선지급) → 판가름(3/3 1분기 실적·보증 노출) → 답 한 줄"],
    "compare_to": [
        {"value": "보증 노출 15억 달러 (2026.11.01)", "to": "약 500억 달러 (2027 회계연도 말 전망) — 지난 회계연도 잉여현금흐름 453억"},
        {"value": "2028 부지 약 40곳", "to": "탄이 보는 2028년 가동 약 60%"},
        {"value": "2027 전망 1,250억 → 2028 2,300억", "to": "약 1.84배 (9월엔 정확히 2.0배)"}],
    "analogies": [
        {"a": "잔존가치 보증", "b": "빌려 쓰는 설비의 나중 값이 약속 밑으로 떨어지면 그 차액을 대신 내 주겠다는 약속"}],
    "past_cases": [
        {"case": "이 채널 12/1 '맞춤 칩은 GPU 의 자리를 빼앗을까' — 같은 CEO, 같은 2,300억 경로", "lesson": "그 편은 칩 경쟁, 이 편은 숫자를 받치는 고리(돈)"}],
    "glossary": [
        {"term": "맞춤 칩(XPU)", "plain": "AI 회사가 자기 작업에 맞춰 브로드컴과 함께 설계한 AI 계산 칩"},
        {"term": "부지(LPS)", "plain": "땅·전력·건물 껍데기까지 갖춰져 AI 서버를 넣을 수 있는 데이터센터 자리"},
        {"term": "잔존가치 보증", "plain": "임대한 설비의 나중 값이 약속 밑으로 떨어지면 그 차액을 대신 메워 주겠다는 약속"},
        {"term": "기가와트", "plain": "전기 출력 단위 — 1기가와트는 대형 원전 한 기 정도(대략)"},
        {"term": "잉여현금흐름", "plain": "벌어들인 현금에서 설비 투자를 뺀, 회사가 자유롭게 쓸 수 있는 현금"}],
    "package": {
        "title": TITLE,
        "title_options": [
            TITLE,
            "브로드컴 \"부지 40곳 중 60%\" — 2,300억 달러 전망은 무엇 위에 서 있나",
            "브로드컴 AI 매출 전망의 가장 약한 고리 — 보증이 15억에서 500억 달러로"],
        "title_why": ["이름 + 따옴표 발언(CNBC·콜 원본 확인) + 12월 콜의 침묵 (09 §5-00·docs/63 1번)",
                      "탄의 12월 답변 숫자(40곳·60%) + 질문", "주어(브로드컴 AI 전망) + 약한 고리 + 보증 숫자 변화"],
        "thumb_test": ["A", "B", "C"],
        "tags": ["혹 탄", "브로드컴", "브로드컴 실적", "브로드컴 AI 매출", "AI 반도체", "맞춤 칩", "XPU", "앤트로픽", "오픈AI", "AVGO",
                 "미국 주식", "서학개미", "브로드컴 2028", "잔존가치 보증", "데이터센터", "SK하이닉스", "삼성전자"],
        "hashtags": ["브로드컴", "혹탄", "AI반도체"],
        "thumbnails": [{"id": k, "name": n, "layout": "composite", "file": f"05_edit/thumbnail_{k}.png", "why": [w], **ex} for k, n, w, ex in (
            ("A", "인물 — 탄 + '2,300억이 보인다'", "당사자 얼굴 + 주어 + 따옴표 숫자",
             {"person": {"name": "혹 탄", "role": "브로드컴 CEO"}, "top": "혹 탄", "lines": ["\"2028년", "2,300억 달러\""]}),
            ("B", "인물 — 탄 + '60%만 선다'", "12월 콜의 놀라운 한 줄",
             {"person": {"name": "혹 탄", "role": "브로드컴 CEO"}, "top": "부지 40곳 중", "lines": ["\"60%\"", "만 선다"]}),
            ("C", "인물 — 탄 + 보증 500억", "가장 약한 고리의 크기",
             {"person": {"name": "혹 탄", "role": "브로드컴 CEO"}, "top": "보증 15억 →", "lines": ["500억 달러", "가장 약한 고리"]}))],
        "thumb_pick": "A",
        "thumb_pick_why": "제목 1번(탄 + 따옴표 숫자)과 같은 사람·같은 말 — 썸네일은 한 사람 판",
        "thumb_note": "확정 스타일(Noto Sans KR Black·외곽선 없음·주어+주장 두 줄)"},
    "scenes": S,
    "footage": footage,
    "direction": {
        "pick": "hybrid-causal — 원본 발언(CNBC·Bloomberg 공식 채널) 중심, 증거는 콜 전사본 원문 확대(zoom_focus), 크기는 칸·막대, 사진 장 표지, dark-doc",
        "over": [{"id": "docu", "why_not": "레퍼런스 형식을 먼저 고른 다큐 판은 기각(v127) — 이 편은 한 사람의 숫자와 그 근거가 주인공"},
                 {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                 {"id": "cutaway3d", "why_not": "물리 구조가 아니라 말과 문서·숫자 — 맞는 3D 세트 없음, 템플릿 §2 '쓰지 않는다: 사람의 판단·주장'"}],
        "vocabulary": ["bite", "chapter", "motionboard", "zoomshot", "bars", "checklist", "versus", "outro"],
        "refs": ["manual/templates/market-analysis.md", "manual/09-market-daily.md#5-00", "manual/09-market-daily.md#5-00-1", "recipe:hybrid-causal"],
        "why": "질문이 '숫자를 받치는 고리가 무엇이고 어디가 약한가'라서 탄의 말(영상)과 콜 질의응답(원문)을 같은 판에 놓고, 전에서 숫자 자체의 변화(두 배→1.84배·답 거부)를 확인된 사실로 뒤집는다",
        "intent": "시청자는 네 고리(고객 계획·부지·공급·돈), 가장 약한 돈의 고리와 보증 크기, 볼 날짜(3/3)를 들고 간다"},
}
(P / "02_script/hybrid.json").write_text(json.dumps(H, ensure_ascii=False, indent=1), encoding="utf-8")
(P / "02_script/cuts.json").write_text(json.dumps(CUTS, ensure_ascii=False, indent=1), encoding="utf-8")
nar = []
for s in S:
    for b in s.get("beats", []):
        nar.append(f"[{s['id']} {s['type']}] {b['say']}")
    if s["type"] == "bite":
        for c in s["clip"]["cuts"]:
            nar.append(f"[{s['id']} bite {s['who']}] {c['ko']}  /  {c['find']}")
(P / "02_script/narration.txt").write_text("\n".join(nar), encoding="utf-8")
print(len(S), "장면 ·", sum(1 for s in S if s["type"] == "bite"), "발언 ·",
      round(sum(g["end"] - g["start"] for v in CUTS.values() for g in v), 1), "초 · 내레이션", sum(len(b["say"]) for s in S for b in s.get("beats", [])), "자")
for k, f in FOOT.items():
    print(k, f["rights"], round(f["_b"] - f["_a"], 1), "초")
