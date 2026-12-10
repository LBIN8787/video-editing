# 심층 2026-12-10 — 젠슨 황 선서(12/3) ↔ 엔비디아 10-Q·8-K(12/9) — 장부는 그 말을 어디까지 받쳐 주나 (원본형, 보류 편 20261204 를 이 편으로 다시 세움)
# python scripts/deep_20261210_nvidia10q/make.py  → topic_brief.json · hybrid.json · cuts.json · narration.txt · 발언 구간 mp4
# 틀: manual/templates/market-analysis.md (v3) · 구성 09 §5-00 기승전결 · 원문 화면은 capture_docs.py(10-Q 원문 — 사용자 브라우저로 열어 저장) + 공용 zoom_focus
# 근거: 01_research/factsheet.md · 받아쓰기·원본 영상은 보류 편 04_assets/footage/_src (같은 영상)
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ytflow.stages import hybrid  # noqa: E402,F401  (공용 함수 순서 — 템플릿 §0)
from ytflow.stages.directions import zoom_focus  # noqa: E402

P = ROOT / "projects" / "20261210-market-deep-nvidia-10q-vs-oath"
POLD = ROOT / "projects" / "20261204-market-deep-huang-senate-oath"   # 보류 편의 받아쓰기·원본 영상(확인된 자료)을 이어 받음
FD = P / "04_assets/footage"
SRC = FD / "_src"
SRCO = POLD / "04_assets/footage/_src"
OP = "의견이며 사실이 아닙니다"
HEARING = "미국 상원 은행위원회 공개 청문회 'Protecting America's AI Advantage: Oversight of U.S. Export Controls' (2026.12.03 미국 · 한국 12.04 0시)"
# 원본: (YouTube id, 출처, 원제, 날짜, 권리)
VID = {
    "tWgAXlvHMDQ": ("tWgAXlvHMDQ", "C-SPAN 공식 채널 (YouTube) · 2026.12.03 공개(현지)", "Nvidia CEO Jensen Huang Full Opening Statement", "2026-12-03 (현지)", "broadcast"),
    "4yGWoBwBmqY": ("4yGWoBwBmqY", "데이브 매코믹 상원의원 공식 채널 (YouTube) · 2026.12.03 공개(현지)",
                    "Senator McCormick Questions Nvidia CEO Jensen Huang at Senate Banking Committee Hearing", "2026-12-03 (현지)", "official"),
    "zGDoRuCPgt8": ("zGDoRuCPgt8", "엘리자베스 워런 상원의원 공식 채널 (YouTube) · 2026.12.03 공개(현지)",
                    "Warren Questions NVIDIA CEO Jensen Huang", "2026-12-03 (현지)", "official"),
    "gGH5KPjhCKo": ("gGH5KPjhCKo", "피트 리케츠 상원의원 공식 채널 (YouTube) · 2026.12.03 공개(현지)",
                    "Ricketts Presses Jensen Huang During Senate Banking Hearing", "2026-12-03 (현지)", "official"),
    "gTR78ho36j8": ("gTR78ho36j8", "PBS NewsHour 공식 채널 (YouTube) · 2026.12.03 공개(현지)",
                    "WATCH: Sen. Crapo questions Jensen Huang on AI chip smuggling to China", "2026-12-03 (현지)", "broadcast"),
    "IH5MEPCBOXY": ("IH5MEPCBOXY", "PBS NewsHour 공식 채널 (YouTube) · 2026.12.03 공개(현지)",
                    "WATCH: Sen. Alsobrooks questions Jensen Huang on SEC's investigation into Nvidia", "2026-12-03 (현지)", "broadcast"),
}
JH, JH_ROLE = "젠슨 황", "엔비디아 CEO · 선서 증언"
MC, MC_ROLE = "데이브 매코믹", "상원의원 (공화·펜실베이니아) · 은행위원회"
EW, EW_ROLE = "엘리자베스 워런", "상원의원 (민주·매사추세츠) · 은행위원회 간사"
PR, PR_ROLE = "피트 리케츠", "상원의원 (공화·네브래스카) · 은행위원회"

TR = {}


def words(vid):
    if vid not in TR:
        TR[vid] = [w for s in json.loads((SRCO / f"{vid}.tr.json").read_text(encoding="utf-8")) for w in s["words"]]
    return TR[vid]


def _norm(s):
    return "".join(c for c in s.lower() if c.isalnum())


def find(vid, phrase, after=0.0, end=False):
    """받아쓰기 단어에서 phrase 가 시작(또는 끝)하는 시각 — 글자만 비교(문장부호·공백 무시)."""
    ws = [w for w in words(vid) if w["s"] >= after]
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


def en_between(vid, a, b):
    return "".join(w["w"] for w in words(vid) if a - 0.05 <= w["s"] < b - 0.05).strip()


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
    """subs: [(시작 구절(받아쓰기), 한국어), ...] · last: 마지막 구절(그 끝까지) · after: 찾기 시작 초"""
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
        assert b - a <= 20.5, (key, round(b - a, 1), "방송사 원본은 한 장면 20초 이내 (09 §3-5)")
    pa, pb = max(0, a - 0.4), b + 0.5
    FOOT[key] = {"file": f"{key}.mp4", "url": f"https://www.youtube.com/watch?v={yid}&t={int(pa)}", "start": mmss(pa), "end": mmss(pb),
                 "who": who, "rights": rights, "credit": credit, "title": title, "date": date, "_a": pa, "_b": pb, "_vid": vid, "_vf": vf}
    tt = times + [b - 0.05]
    def _en(x):   # 받아쓰기 표기 정리: 고유명사 철자 (12/4 검수: 'mega speed' → Megaspeed)
        return x.replace("mega speed", "Megaspeed").replace("Mega speed", "Megaspeed").replace("Nvidia", "NVIDIA").replace("nvidia", "NVIDIA")
    sub = [{"t": round(times[i] - a, 3), "ko": u[1], "en": _en(u[2] if len(u) > 2 else en_between(vid, tt[i], tt[i + 1] + (0.05 if i < len(subs) - 1 else 0.0)))}
           for i, u in enumerate(subs)]
    cut = [{"key": sub[0]["en"], "start": round(a - pa, 2), "end": round(b - pa, 2), "score": 1, "subs": sub}]
    s = {"type": "bite", "insight": True, "label": f"{OP} · {credit} · 입장: {stance}", "who": who, "role": role,
         "clip": {"src": key, "lang": "en", "cuts": [{"find": u["en"], "ko": u["ko"]} for u in sub]},
         "show_lower": False, "show_en": True,
         "beats": [{"say": intro}] if intro else [],
         "decide": D(situation, "bite", BITE_OVER, why, intent)}
    s["_cut"] = cut
    if cue:   # 이름표·멈춘 화면: 말하는 사람이 보이는 때(발언 영상 기준 초) — 12/4 검수 지적(이름표가 다른 사람 위)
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
Q3 = "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm"
ZOOM_OVER = [("quote", "문장이 글로 남은 곳은 원문 화면 그대로 — 카드로 옮기면 '정말 그렇게 썼나'가 안 보임"),
             ("bignum", "숫자 하나로 줄이면 문장의 조건이 사라짐 (11-26 사용자: 큰 숫자 대신 실제 자료)"),
             ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")]
DOCS = {k: (Q3, t, "2026-12-09") for k, t in {
    "doc_mda": "NVIDIA Form 10-Q, 3Q FY2027 (2026.12.09 제출) — MD&A '황 사임·복직'",
    "doc_legal": "NVIDIA Form 10-Q, 3Q FY2027 (2026.12.09 제출) — Part II Item 1 Legal Proceedings",
    "doc_gov": "NVIDIA Form 10-Q, 3Q FY2027 (2026.12.09 제출) — 조사 범위 문단",
    "doc_item4": "NVIDIA Form 10-Q, 3Q FY2027 (2026.12.09 제출) — Item 4 Controls and Procedures",
    "doc_risk": "NVIDIA Form 10-Q, 3Q FY2027 (2026.12.09 제출) — Item 1A 위험 요인(수출 통제)",
    "doc_taiwan": "NVIDIA Form 10-Q, 3Q FY2027 (2026.12.09 제출) — 수출 통제 준수 검토(대만 납품)"}.items()}


def zoom(src, label, focus, beats, why, intent, situation="said"):
    for b_ in beats:
        b_.setdefault("hold", HOLD_DOC)
    return {"type": "zoomshot", "insight": True, "clip": {"src": src, "start": 0}, "label": label,
            "focus": focus, "beats": beats,
            "decide": D(situation, "zoomshot", ZOOM_OVER, why, intent, differs="말이 아니라 회사가 SEC 에 낸 문서 — 원문 화면 확대")}


def lbl(k):
    return f"원문: {DOCS[k][1]} {DOCS[k][0]}"


S = []
# ================================================================ 기(起)
S.append(bite("b_open", "tWgAXlvHMDQ", JH, JH_ROLE, "엔비디아는 빼돌린 고객에게 팔지 않았다",
              "미국 시간 12월 3일 아침, 한국 시간으로는 4일 자정, 상원 은행위원회. 선서하고 증인석에 앉은 젠슨 황은, 모두 진술에서 이렇게 말했습니다.",
              [("Let me be clear", "분명히 말씀드리겠습니다."),
               ("It is my belief that", "엔비디아는 수출이 통제된 칩을 팔지 않았다고 저는 믿습니다 —"),
               ("to", "중국으로 빼돌리고 있거나 빼돌릴 거라고 믿은 어떤 고객에게도.",
                "to any customer it believed was diverting or would divert chips to China."),
               ("Diversion is not acceptable", "빼돌리는 일은 받아들일 수 없고, 용납하지 않겠습니다.")],
              "will not be tolerated",
              "기-1 결론 발언 — 제목의 말을 본인 목소리로, 선서한 자리라는 무게(신뢰)와 '믿는다'라는 단어(흥미)가 한 문장에",
              "이 영상이 끝까지 따라갈 문장 하나 — 'believed' 가 들어간 선서 — 를 먼저 듣는다", situation="conclusion",
              vf="crop=1050:590:115:0,scale=1920:1080"))
S[-1]["date_note"] = "12월 3일 아침 · 4일 자정"   # 첫 박자에 말하는 날짜를 화면 데이터에도 둠(v27)
S.append(bite("b_nosys", "4yGWoBwBmqY", JH, JH_ROLE, "최종 사용자를 아는 체계는 없다",
              "같은 날, 싱가포르와 말레이시아의 클라우드를 빌려 쓰는 중국 고객이 제재 명단 기업이 아닌지 확인하는 체계가 있느냐는 물음에는, 이렇게 답했습니다.",
              [("no sir that's not what I said", "아닙니다, 제 말은 그게 아닙니다."),
               ("knowing the end users", "최종 사용자를 아는 건 아주 복잡한 문제입니다."),
               ("we don't have a system", "그걸 가능하게 하는 체계는 저희에게 없습니다.")],
              "enables that to happen",
              "기-2 부딪힘 — 선서한 사람이 같은 날 스스로 그은 한계. 뒤(전)에서 회사 장부의 같은 말과 맞대려고 먼저 듣게 함",
              "선서의 '믿음'과 '최종 사용자는 못 본다'가 한 사람의 입에서 나왔다는 것을 안다",
              cue={"still_at": 2.5, "lower_at": 1.7}))
S.append({"type": "motionboard", "title": "이 영상의 질문",
          "label": "11/24 이 채널 '돌아온 젠슨, 남은 조사' 편에서 이어짐 · 10-Q·8-K: 엔비디아 SEC 제출(2026.12.09) · 결론은 이 채널의 해석",
          "els": {"p": {"kind": "card", "x": 960, "y": 200, "icon": "calendar", "label": "11/24 이 채널", "value": "복귀로 되돌린 건 사임 할인뿐 — 조사는 그대로", "w": 900},
                  "k": {"kind": "text", "x": 960, "y": 380, "text": "12/3 선서 → 12/9 10-Q · 엿새", "size": 34, "color": "muted"},
                  "q": {"kind": "text", "x": 960, "y": 490, "text": "선서한 말을, 회사 장부는 어디까지 받쳐 주나?", "size": 58},
                  "a": {"kind": "card", "x": 560, "y": 690, "icon": "check", "label": "황 쪽에 실어 주는 것", "value": "복직의 근거 둘", "w": 640},
                  "b": {"kind": "card", "x": 1360, "y": 690, "icon": "alert-triangle", "label": "장부가 스스로 열어 둔 것", "value": "조사 · 통제 약점 · 대만 납품 검토", "w": 640},
                  "c": {"kind": "text", "x": 960, "y": 900, "text": "선서가 맞다/거짓이다는 판단은 장부에 없다 — 같은 말은 '판 뒤 추적이 어렵다' 하나", "size": 38}},
          "beats": [{"say": "지난 11월 24일, 저희는 젠슨 황의 복귀를 다루며, 복귀로 되돌린 건 사임 할인뿐이고 조사는 그대로 남았다고 정리했습니다.",
                     "do": ["p"], "at": {"p": "지난"}},
                    {"say": "그 뒤 황은 선서했고, 엿새 뒤인 12월 9일, 엔비디아는 분기 보고서 10-Q 를 냈습니다.",
                     "do": ["k"], "at": {"k": "엿새"}},
                    {"say": "그래서 이 영상의 질문은 하나입니다. 황이 선서한 말을 엔비디아가 직접 낸 장부는 어디까지 받쳐 주고, 황이 돌아온 지금 조사 위험은 줄었는가.",
                     "do": ["q"], "at": {"q": "질문은"}},
                    {"say": "결론부터 말씀드리면, 장부는 황의 선서가 맞다고도 거짓이라고도 하지 않습니다. 장부가 같은 말로 받쳐 주는 건 '판 뒤에는 추적이 어렵다'는 한계 하나이고, 황 쪽에 실어 주는 건 복직의 근거 둘입니다. 장부가 스스로 열어 둔 건 정부 조사와 통제 약점, 그리고 대만 납품 한 건의 검토입니다. 하나씩 보겠습니다.",
                     "do": ["c", "a", "b"], "at": {"c": "장부는", "a": "실어 주는", "b": "열어 둔"}}],
          "cards_only": CARDS_WHY,
          "decide": D("conclusion", "motionboard", [("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)"),
                                                     ("versus", "두 사람의 맞대기가 아니라 한 장부가 받쳐 주는 것 / 열어 둔 것")],
                      "기-3 질문 선언(제목과 같은 말) + 기-4 판돈(11/24 편 '조사는 그대로'를 이어 받음) + 결론 먼저(§5-00)",
                      "끝까지 들고 갈 질문 하나와, 답의 모양(받쳐 주는 것 / 열어 둔 것)을 먼저 잡는다", ["manual/09-market-daily.md#5-00"],
                      differs="#1·#2 는 선서한 사람의 말(원본), 여기는 그 말을 장부와 맞댈 질문과 답의 모양을 우리 말로 세우는 판")})

# ================================================================ 승 1 — 장부가 받쳐 주는 것
S.append(chapter(1, "장부가 황 쪽에 실어 주는 것", "check",
                 "먼저, 장부가 황 쪽에 실어 주는 것입니다. 이사회는 무엇을 근거로 황을 다시 불렀을까요.", "b_open",
                 no_bite="복직의 근거를 말한 영상 발언이 없음 — 이사회·백악관 보증은 회사 공시 문장으로만 남음(원본이 곧 10-Q 원문, 이 장의 본체)"))
mda = BOX["doc_mda"]
S.append(zoom("doc_mda", lbl("doc_mda"),
              [zoom_focus(mda, 0, 0, ko="이사회는 그의 솔직함과 이끌 능력에 만족했다"),
               zoom_focus(mda, 1, 1, ko="법률 대리인을 통해, 백악관 고위 직원의 보증을 받았다"),
               zoom_focus(mda, 2, 2, ko="황이 어떤 법을 어겼다는 증거가 없고, 국가안보 우려도 없을 것이라는 보증")],
              [{"say": "엔비디아는 분기 보고서에 복직의 이유를 직접 적었습니다. 11월 22일, 이사회는 황과 여러 차례 논의한 끝에 그의 솔직함과 이끌 능력에 만족한다며 복직시켰습니다. 11월 11일 사임을 받아들일 때 든 이유도 같은 단어, 관계를 두고 한 솔직하지 못함이었습니다."},
               {"say": "또 하나의 근거는 백악관입니다. 이사회는 법률 대리인을 통해, 백악관 고위 직원에게서 보증을 받았다고 적었습니다."},
               {"say": "미국 정부는 황이 어떤 법을 어겼다는 증거가 없고, 복직해도 국가안보 우려가 없을 거라는 내용입니다. 다만 이건 이사회가 전해 들은 보증입니다. 그리고 증거가 없다고 한 대상은 황 개인이고, 메가스피드나 다른 고객, 회사 전체에 대한 말은 이 문장에 없습니다."}],
              "승1 — 황 쪽을 받치는 근거를 회사 문장 그대로, 그 범위(황 개인)까지 같은 깊이로", "복직의 두 근거가 무엇이고 어디까지를 말하는지 문서로 본다"))
S.append({"type": "motionboard", "title": "복직의 조건 — 8-K",
          "label": "엔비디아 8-K (2026.12.09 제출, Item 5.02) · 금액은 회사 공시 그대로 · 핫라인 대상 임원 등 개인 사정은 다루지 않음",
          "els": {"a": {"kind": "card", "x": 480, "y": 330, "icon": "banknote", "label": "기본급", "value": "연 1달러", "w": 520},
                  "b": {"kind": "card", "x": 1440, "y": 330, "icon": "x-circle", "label": "2028 회계연도 끝까지", "value": "현금 성과급 없음", "w": 600},
                  "c": {"kind": "card", "x": 480, "y": 590, "icon": "slash", "label": "2028 회계연도 보상 결정에서", "value": "새 주식 보상 없음", "w": 600},
                  "d": {"kind": "card", "x": 1440, "y": 590, "icon": "undo-2", "label": "사임하며 반납한 미확정 주식", "value": "약 1.89억 달러", "w": 600},
                  "n": {"kind": "text", "x": 960, "y": 830, "text": "벌칙에 가까운 조건 — 위험이 줄었다는 뜻은 아니다", "size": 40, "color": "muted"}},
          "beats": [{"say": "복직에는 조건이 붙었습니다. 10-Q 와 같은 날 낸 수시 공시 8-K 에 따르면 황의 기본급은 연 1달러로 내려가고, 2028 회계연도가 끝날 때까지 현금 성과급을 받지 않으며, 그 보상 결정에서 새 주식도 받지 않습니다.",
                     "do": ["a", "b", "c"], "at": {"a": "기본급은", "b": "현금", "c": "새 주식도"}},
                    {"say": "사임하면서 반납한 미확정 주식은, 사임일 종가에 최대 성과를 가정하면 약 1억 8,900만 달러였습니다. 회사가 복직의 값을 이렇게 치르게 했다는 뜻이지, 조사 위험이 줄었다는 뜻은 아닙니다.",
                     "do": ["d", "n"], "at": {"d": "미확정", "n": "조사 위험이"}}],
          "cards_only": "조건 네 가지가 항목(글)이 본체 — 크기를 보일 값이 아니라 무엇을 포기했나의 목록",
          "decide": D("explain", "motionboard", [("bars", "금액 비교가 아니라 조건 네 가지의 나열 — 막대로 세울 값이 하나뿐"),
                                                  ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "승1 — 복직의 값(조건)을 카드 넷으로, 말하는 순간 하나씩", "복직이 공짜가 아니었다는 것과 그것이 조사 위험과는 별개라는 것을 안다")})

# ================================================================ 승 2 — 장부가 스스로 열어 둔 것
S.append(chapter(2, "장부가 스스로 열어 둔 것", "alert-triangle",
                 "다음은 같은 장부가 스스로 열어 둔 쪽입니다. 먼저 말과 날짜를 맞대어 보겠습니다.", "b_warren"))
S.append(bite("b_warren", "zGDoRuCPgt8", JH, JH_ROLE, "메가스피드는 빼돌리지 않았다고 믿는다",
              "엘리자베스 워런 의원은 메가스피드가 엔비디아의 가장 큰 고객 가운데 하나라고 했고, 황이 블룸버그 인터뷰에서 밀수의 증거는 없다고 한 말을 들며, 몇 개를 팔았고 그중 몇 개가 중국에 깔렸느냐고 물었습니다. 황의 답입니다.",
              [("How many chips did Nvidia sell", "(워런) 엔비디아는 메가스피드에 칩을 몇 개 팔았고, 그중 어떤 게 중국에 깔렸습니까?"),
               ("It was not a lie", "(황) 거짓말이 아니었습니다."),
               ("it is my belief that", "(황) 메가스피드가 칩을 중국으로 빼돌리지 않았다고, 저는 믿습니다.")],
              "diverted chips to China",
              "승2 의 시작 — 숫자를 물었는데 '믿는다'로 답한 장면을 질문과 답 한 호흡으로", "황의 근거가 숫자가 아니라 '믿음'이라는 것을 듣는다",
              cue={"still_at": 11.0, "lower_at": 9.3}))
S.append(bite("b_know", "gGH5KPjhCKo", JH, JH_ROLE, "판매 금지 전에 의심을 알았다고 믿는다",
              "피트 리케츠 의원은 엔비디아가 메가스피드를 판매 금지한 2025년 6월을 짚었습니다. 그 전에 빼돌림 의심을 알고 있었느냐는 물음입니다.",
              [("Before the June of 2025", "(리케츠) 2025년 6월 이전에, 메가스피드가 빼돌림 의심을 받고 있다는 걸 알고 계셨습니까?"),
               ("I believe so", "(황) 그렇다고 믿습니다."),
               ("To this day", "문제가 저희에게 전해졌을 때 저희는 현장 방문을 했고,"),
               ("I believe that even to this day", "저는 지금도 증거는 없다고 믿습니다.")],
              "we have no evidence",
              "승2 — 선서 증언 안의 날짜 하나: 판매 금지 전에 의심을 알았다는 본인 답. 'believed' 의 시점이 달력 위에서 읽히게 하는 재료",
              "황이 판매 금지(2025.06) 이전에 의심을 알았다고 본인 입으로 답한 것을 듣는다",
              cue={"still_at": 8.0, "lower_at": 6.3, "lower_hide": [[17.6, 19.3]]}))
S.append({"type": "checklist", "skin": "dark-doc", "g_skip": True,
          "label": "2025.05 황 '증거 없다'·2025.06 판매 금지: 청문회 발언(워런·리케츠 의원 인용, 황 본인 답) · 2025.12 대배심 소환장·2026.11.08~11.22: 10-Q 원문(MD&A·Legal Proceedings) · 선서 2026.12.03 · 10-Q 2026.12.09",
          "title": "말과 기록 — 날짜 순", "x": 150, "text_w": 880,
          "pics": [{"t": "2025.5", "kind": "pins", "range": [2025.0, 2027.0], "head": "말과 기록",
                    "ticks": [[2025.0, "2025"], [2026.0, "2026"], [2027.0, "2027"]],
                    "items": [{"t": "2025.5", "at": 2025.37, "name": "황", "say": "'증거 없다'", "side": "ok", "pos": "up", "w": 200},
                              {"t": "2025.6", "at": 2025.46, "name": "엔비디아", "say": "판매 금지", "side": "warn", "pos": "down", "w": 200},
                              {"t": "2025.12", "at": 2025.96, "name": "대배심", "say": "소환장", "side": "warn", "pos": "up", "w": 200},
                              {"t": "2026.11", "at": 2026.86, "name": "이사회", "say": "조사·사임·복직", "side": "warn", "pos": "down", "w": 240},
                              {"t": "2026.12", "at": 2026.94, "name": "선서·10-Q", "say": "12.3 · 12.9", "side": "ok", "pos": "up", "w": 220}]}],
          "rows": [{"label": "2025년 5월 — 황 '빼돌림 증거 없다'", "state": "ok", "t": "2025.5"},
                   {"label": "2025년 6월 — 메가스피드 판매 금지 (그 전 의심은 '알았다고 믿는다')", "state": "warn", "t": "2025.6"},
                   {"label": "2025년 12월 — 연방 검찰, 메가스피드 관련 대배심 소환장 (10-Q)", "state": "warn", "t": "2025.12"},
                   {"label": "2026년 11월 — 이사회 독립 조사 8일 · 사임 11일 · 복직 22일", "state": "warn", "t": "2026.11"},
                   {"label": "2026년 12월 — 선서 3일 · 10-Q 9일", "state": "ok", "t": "2026.12"}],
          "beats": [{"say": "날짜 순으로 놓아 보겠습니다. 2025년 5월, 황은 빼돌림의 증거는 없다고 공개적으로 말했습니다.", "upto": 1},
                    {"say": "6월에 엔비디아는 메가스피드를 판매 금지했습니다. 그런데 황은 청문회에서, 그 전에 의심을 알았다고 믿는다고 답했습니다.", "upto": 2},
                    {"say": "그리고 같은 해 12월, 연방 검찰이 엔비디아에 메가스피드 관련 대배심 소환장을 보냈습니다. 소환장은 자료를 요구하는 절차이지 위법의 판단은 아니지만, '증거 없다'는 말과 같은 해 안에 있었다는 점은 날짜가 보여 줍니다.", "upto": 3},
                    {"say": "올해 11월에는 이사회가 황과 메가스피드 전직 임원의 관계를 독립 조사하기 시작했고, 수출 규정 위반이 있었는지도 함께 봅니다. 그 사이 황은 사임했다가 복직했고, 12월 3일 선서, 엿새 뒤가 이 보고서입니다.", "upto": 5}],
          "decide": D("say-vs-do", "checklist", [("bars", "금액 크기가 아니라 날짜와 말의 순서가 핵심"),
                                                 ("motionboard", "말과 기록을 날짜에 꽂는 달력 핀이 '언제 무엇을 했나'를 보여 줌")],
                      "말 ↔ 행동 날짜 맞대기(03 §0-2) — 체크리스트 오른쪽은 그림 하나(달력 핀, 09 §5-00-1 8)", "'증거 없다'는 말과 소환장·조사·사임이 어떤 순서로 놓였는지 잡는다")})
lg = BOX["doc_legal"]
S.append(zoom("doc_legal", lbl("doc_legal"),
              [zoom_focus(lg, 0, 0, ko="2025년 12월, 연방 검찰이 메가스피드 관련 대배심 소환장을 보냈다"),
               zoom_focus(lg, 1, 1, ko="엔비디아는 문서와 정보를 정부에 제출했고, 후속 요청에도 협조하고 있다")],
              [{"say": "10-Q 법적 절차 항목의 문장입니다. 2025년 12월, 캘리포니아 북부 연방 검찰청이 엔비디아에 메가스피드와 관련 기관·개인에 대한 정보를 요구하는 대배심 소환장을 보냈다고 적었습니다."},
               {"say": "엔비디아는 문서와 정보를 정부에 냈고, 후속 요청에도 협조하고 있다고 덧붙였습니다. 협조는 회사의 태도이고, 조사의 결과는 아닙니다."}],
              "승2 — 날짜표의 소환장을 원문 문장으로 (부재·존재 주장은 원문으로, 3-0 ③)", "소환장이 회사 장부에 어떻게 적혀 있는지 본다"))
gv = BOX["doc_gov"]
S.append(zoom("doc_gov", lbl("doc_gov"),
              [zoom_focus(gv, 0, 0, ko="SEC, 법무부, 상무부, 여러 주 정부가 조사하고 있다"),
               zoom_focus(gv, 1, 1, ko="황의 관계·결정·행동, 회사의 내부 통제도 조사 대상")],
              [{"say": "그리고 같은 장부는 조사의 범위를 이렇게 적었습니다. 증권거래위원회, 법무부, 상무부, 그리고 여러 주 정부가 조사하고 있다고."},
               {"say": "대상에는 메가스피드와 다른 고객, 수출 통제 준수에 더해, 황의 관계와 결정과 행동, 그리고 회사의 내부 통제와 이사회의 결정, 공시가 들어 있습니다. 복직의 근거로 든 '증거 없다'는 전언과 나란히 놓아야 할 문장입니다."}],
              "승2 — 복직의 근거(승1)와 같은 장부에 적힌 조사 범위를 같은 깊이로 맞댐", "조사가 누구를 무엇에 대해 겨누는지 회사 문장으로 본다"))

# ================================================================ 승 3 — 통제
S.append(chapter(3, "통제가 안 맞았다", "file-text",
                 "세 번째는 장부가 가장 직접적으로 쓴 문장입니다. 회사의 공시 통제, 곧 알려야 할 일을 제때 모아 알리는 회사 안 절차가 효과적이지 않았다는 것입니다.", "b_nosys",
                 no_bite="통제 약점은 공시 문장이 본체이고 영상 발언이 없음 — 말(기·승2 의 원본)과 맞대는 쪽이 이 장"))
i4 = BOX["doc_item4"]
S.append(zoom("doc_item4", lbl("doc_item4"),
              [zoom_focus(i4, 0, 0, ko="공시 통제는 효과적이지 않았다"),
               zoom_focus(i4, 1, 1, ko="고위 경영진이 올바른 기조를 세우지 못했다"),
               zoom_focus(i4, 2, 2, ko="제보 핫라인 신고 결과가 필요한 사람에게 올라가지 않았다"),
               zoom_focus(i4, 3, 3, ko="1월 말 마감 회계연도 연차 보고서에 대한 감사인 PwC 의 통제 보고서를 더는 믿지 말 것")],
              [{"say": "Item 4, 통제 항목입니다. 황과 최고재무책임자는 회사의 공시 통제가 효과적이지 않았다고 결론 냈습니다. 선서 바로 다음 날 낸 지연 보고서에서 이미 알린 중대한 약점 때문입니다."},
               {"say": "약점의 첫째는, 윗선이 규칙을 지키는 분위기를 만들지 못했고, 이해 상충이 될 수 있는 관계를 규정대로 보고하지 않았다는 것입니다."},
               {"say": "둘째는 내부 제보 핫라인입니다. 이전 신고의 결과가 필요한 사람에게 올라가지 않았고, 언제 올려야 하는지 정한 규정도 없었다고 적었습니다."},
               {"say": "그래서 회사는 1월 말에 마감한 지난 회계연도 연차 보고서의 통제 평가와, 그에 대한 감사인 PwC 의 보고서를 더는 믿어서는 안 된다고 밝혔습니다."}],
              "승3 — '장부가 스스로 쓴 통제 실패'를 원문 문장 넷으로 (핫라인 대상 임원 개인 사정은 공시에 적힌 범위만)", "회사가 자기 통제를 어떻게 평가했는지 문서로 본다"))
S.append({"type": "motionboard", "title": "이 약점은 무엇이고, 무엇이 아닌가",
          "label": "해석 · 💬 가설 · 근거: 엔비디아 10-Q Item 4 원문 — '이전 재무제표의 오류로 이어지지 않았다'·'충분하지 않을 수 있다'",
          "els": {"exec": {"kind": "person", "x": 420, "y": 330, "name": "고위 경영진", "role": "관계를 알고 있는 사람"},
                  "fin": {"kind": "person", "x": 1500, "y": 330, "name": "재무·공시 담당", "role": "알려야 할지 판단하는 사람", "tone": "gray"},
                  "dsh": {"kind": "dashed", "pts": [[640, 330], [1280, 330]]},
                  "bn": {"kind": "ban", "x": 960, "y": 330, "r": 58},
                  "e": {"kind": "text", "x": 960, "y": 520, "text": "칩이 어디로 갔는지가 아니라, 회사 안의 보고 이야기", "size": 40, "color": "red"},
                  "b": {"kind": "card", "x": 400, "y": 690, "icon": "file-check", "label": "아닌 것", "value": "이전 재무제표의 오류로 이어지지 않았다고 회사가 적음", "w": 560},
                  "c": {"kind": "card", "x": 960, "y": 690, "icon": "shield", "label": "회사의 보완", "value": "최고준법책임자 신설 · 제보 절차 보강", "w": 560},
                  "d": {"kind": "card", "x": 1520, "y": 690, "icon": "help-circle", "label": "아직 모르는 것", "value": "독립 조사 결과 · 보완이 충분한지", "w": 560}},
          "beats": [{"say": "쉽게 말하면, 이 약점은 칩이 어디로 갔느냐가 아니라, 경영진이 누구와 어떤 관계인지가 재무와 공시를 맡은 사람들에게 닿지 않았다는 이야기입니다. 이사회가 조사하는 관계에는 황과 메가스피드 전직 임원의 관계가 들어 있고, 사임을 받아들일 때 든 솔직하지 못함과 같은 줄기입니다.",
                     "do": ["e", "exec", "fin", "dsh", "bn"], "at": {"e": "칩이", "exec": "경영진이", "fin": "재무와", "dsh": "닿지", "bn": "메가스피드"}},
                    {"say": "회사는 이 약점이 이전 재무제표의 오류로 이어지지는 않았다고 적었습니다. 이번 분기 숫자도 공정하게 표시됐다고 했습니다.",
                     "do": ["b"], "at": {"b": "이전"}},
                    {"say": "대신 최고준법책임자를 새로 두고 제보 절차를 보강하겠다고 했습니다. 하지만 이 조치가 충분하지 않을 수 있고, 조사가 끝나지 않아 다른 약점이 더 나올 수 있다는 문장도 함께 적었습니다.",
                     "do": ["c", "d"], "at": {"c": "최고준법책임자를", "d": "충분하지"}}],
          "decide": D("explain", "motionboard", [("checklist", "칸마다 종류가 달라(무엇·아닌 것·보완·모름) 목록 하나로는 '아닌 것'이 묻힘"),
                                                  ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "승3 — 뜻을 먼저(§3-0): 보고가 닿지 않았다는 약점을 사람 둘과 끊긴 선으로 그리고, 아닌 것·보완·모름을 카드로. 회사의 '오류 없음' 문장도 같은 무게로", "통제 약점이 수출 행선지와 다른 줄기(회사 안의 보고)라는 것과, 회사가 선을 어디에 긋는지를 안다")})

# ================================================================ 전(轉)
S.append(chapter(4, "선서와 부딪히는 곳은 어디인가", "scale",
                 "그런데 여기서 구분할 것이 있습니다. 장부가 문제 삼은 약점은, 황의 선서가 답한 물음과 같은 물음이 아닙니다. 그럼 선서가 답한 쪽에 대해서는, 장부가 뭐라고 쓸까요.", "b_conf"))
S.append(bite("b_conf", "4yGWoBwBmqY", JH, JH_ROLE, "고객을 안다 — 큰 확신, 다만 컴퓨터 안은 추적이 어렵다",
              "선서한 말을 한 번 더 듣겠습니다. 매코믹 의원이 블룸버그가 상하이 데이터센터에서 찾아낸 블랙웰 칩을 들며, 6개월 전엔 왜 그렇게 확신했느냐고 물었습니다. 황의 답입니다.",
              [("I still have great confidence", "엔비디아 칩이 빼돌려지고 있지 않다고, 저는 여전히 크게 확신합니다."),
               ("and the reason for that", "이유는 저희가 고객을 알고,"),
               ("and we don't sell", "빼돌리거나 빼돌릴 고객에게는 팔지 않기 때문입니다."),
               ("what is complicated", "복잡한 건, 저희 칩이 컴퓨터 안에 들어가고 나면 추적하기 어렵다는 겁니다.",
                "What is difficult for us is, once our chips go into computers, to track where the computers that contain our chips could be diverted — that is hard to track.")],
              "hard to track",
              "전-1 — 선서의 근거('고객을 안다')와 그 한계('컴퓨터 안은 추적 어려움')를 한 구간에서 듣고, 바로 뒤 위험 요인 문장과 맞댐", "선서가 '직접 고객'에 대한 말이고, 그 뒤는 본인도 어렵다고 한다는 것을 듣는다",
              cue={"still_at": 3.0, "lower_at": 1.8}))
rk = BOX["doc_risk"]
S.append(zoom("doc_risk", lbl("doc_risk"),
              [zoom_focus(rk, 0, 0, ko="판매한 뒤에는 제품을 물리적으로 통제하지 못한다"),
               zoom_focus(rk, 1, 1, ko="회사와 고객의 준법 조치가 모든 빼돌림과 위반을 막거나 찾아내지 못할 수 있다")],
              [{"say": "수출 통제 위험 요인의 한 대목입니다. 엔비디아는 판매한 뒤에는 제품을 물리적으로 통제하지 못하기 때문에, 고객과 파트너의 준법 프로그램에 기댈 수밖에 없다고 적었습니다."},
               {"say": "그리고 회사와 고객의 준법 조치가 빼돌림과 다른 위반을 모두 막거나 찾아내지는 못할 수 있다고 적었습니다. 황이 청문회에서 한 말, 최종 사용자를 아는 체계는 없다와 같은 이야기입니다. 이 대목에서 선서와 장부는 부딪히지 않습니다."}],
              "전-1 선서가 답한 쪽(수출·최종 사용자)에 대해 장부가 같은 말을 쓴다는 확인된 사실 — 부딪히지 않는다는 것도 근거", "선서와 장부가 수출 쪽에서는 같은 말을 한다는 것을 문서로 본다",
              situation="say-vs-do"))
tw = BOX["doc_taiwan"]
S.append(zoom("doc_taiwan", lbl("doc_taiwan"),
              [zoom_focus(tw, 0, 0, ko="대만으로 간 통제 대상 제품 납품 중, 한 고객이 관련된 건을 검토하고 있다"),
               zoom_focus(tw, 1, 1, ko="위반이었다면 자진 신고하고 벌금·제재를 받을 수 있다"),
               zoom_focus(tw, 2, 2, ko="벌금 가능성은 합리적으로 있고 중대할 수 있다")],
              [{"say": "그런데 같은 장부에 이런 문장이 있습니다. 엔비디아는 대만으로 간 통제 대상 제품 납품 가운데, 한 고객이 관련된 건을 직접 검토하고 있다고 적었습니다."},
               {"say": "위반이었다면 스스로 신고하겠다고, 그러면 벌금과 제재를 받을 수 있다고 했습니다."},
               {"say": "그 가능성은 합리적으로 있고 중대할 수 있지만, 초기라서 금액은 추정할 수 없다고 했습니다. 어느 고객인지는 적혀 있지 않습니다. 메가스피드와 같은 건인지, 청문회 질문과 이어지는지는 장부만으로는 알 수 없습니다."}],
              "전-2 확인된 뒤집기 — 선서한 날까지 의회에서 나오지 않은, 회사가 직접 검토 중인 수출 통제 건(8월 10-Q 에는 없던 문장). 어느 고객인지 모른다는 한계까지 말한다", "회사가 스스로 위반 가능성을 열어 둔 한 건이 있다는 것을 문서로 본다",
              situation="say-vs-do"))
S.append({"type": "versus", "insight": True, "mid": "",
          "label": "해석 · 💬 가설 · 선서·질의: 청문회(2026.12.03) · 약점·검토: 엔비디아 10-Q(2026.12.09)",
          "title": "두 물음은 다르다",
          "left": {"value": "알고 팔았나", "label": "황이 선서로 답한 물음", "icon": "gavel"},
          "right": {"value": "말했나, 올라갔나", "label": "장부가 스스로 문제 삼은 물음", "icon": "file-text"},
          "beats": [{"say": "정리하면 이렇습니다. 황이 선서로 답한 물음은 빼돌린다고 믿은 고객에게 팔았느냐였습니다. 이 물음에 장부는 맞다, 틀리다를 적지 않았고, 판 뒤에는 추적이 어렵다는 한계만 선서와 같은 말로 적었습니다. 대신 대만 납품 한 건을 새로 열어 두었습니다.",
                     "hold": "두 칸(황이 답한 물음 / 장부가 문제 삼은 물음)이 이미 놓여 있고 정리 문장을 끝까지 듣는 박자 — 갈리는 지점은 이 한 장면으로 기억"},
                    {"say": "장부가 스스로 효과적이지 않았다고 적은 것은 다른 물음입니다. 메가스피드 전직 임원과의 관계를 비롯해 경영진의 관계가 규정대로 보고됐느냐, 그 정보가 공시를 맡은 사람들에게 제때 닿았느냐입니다. 의원들이 끝에 물은 누가 언제 무엇을 알았느냐에 더 가까운 쪽은 오히려 이 물음입니다. 그렇다면 황이 돌아온 지금, 조사 위험은 줄었을까요.",
                     "question": "조사 위험은 줄었을까?",
                     "hold": "결론 문장을 끝까지 듣는 곳 — 두 칸은 이미 놓여 있음"}],
          "decide": D("compare", "versus", [("checklist", "같은 종류(무엇을 겨누나)의 두 물음이라 좌우 대칭"),
                                           ("map_causal", "갈래가 둘뿐 — 지도까지는 필요 없음")],
                      "전-3 갈리는 지점 — 12/4 검수 지적(결에 두 의견 versus 장면 없음). 같은 질문(무엇을 겨누나)을 이름 있는 쪽(의원·장부)으로", "선서가 답한 물음과 장부가 문제 삼은 물음이 다르다는 것을 한 장면으로 기억한다")})

# ================================================================ 결(結)
S.append(chapter(5, "답 — 그리고 무엇이 판가름하나", "flag",
                 "처음 질문으로 돌아가겠습니다. 선서한 말을 장부는 어디까지 받쳐 주나, 그리고 조사 위험은 줄었나.", "b_ricketts"))
S.append(bite("b_ricketts", "gGH5KPjhCKo", PR, PR_ROLE, "이사회를 불러 누가 언제 무엇을 알았는지",
              "앞에서 말한 그 물음, 누가 언제 무엇을 알았느냐를 의원들은 청문회 막바지에 기록으로 요구했습니다. 피트 리케츠 의원의 마지막 발언입니다.",
              [("And again, Mr. Chair", "위원장님, 다시 한번 권고합니다 —"),
               ("that we need to call in the board members", "이 일이 진행되는 동안 이사들이 무엇을 알고 있었는지 알아내려면, 이사들을 불러야 합니다."),
               ("to find out the truth of what is going on", "진실이 무엇인지, 칩들에 무슨 일이 있었는지 기록으로 확인하고,"),
               ("what happened to this diversion", "빼돌림에 무슨 일이 있었는지, 누가 언제 무엇을 알았는지 밝혀 책임을 물어야 합니다.")],
              "held accountable",
              "결 앞 — 의원 쪽의 다음 행동(기록 요구)을 본인 목소리로, 공식 채널 원본. 12/4 검수: 사생활 질문 직후 구간 대신 칩·'who knew what when' 구간", "의회가 다음에 무엇을 하려는지 듣는다"))
S.append({"type": "motionboard", "title": "답 — 줄었다고 말할 근거는 장부에 없다",
          "label": "답은 이 채널의 해석 · 근거: 엔비디아 10-Q·8-K(2026.12.09) · 투자 권유가 아닙니다",
          "els": {"c": {"kind": "card", "x": 960, "y": 300, "icon": "scale", "label": "선서한 믿음이 맞다 / 거짓이다 — 장부에는 둘 다 없다", "w": 960},
                  "s": {"kind": "text", "x": 960, "y": 470, "text": "선서와 장부가 같은 말을 하는 곳: '판 뒤에는 추적이 어렵다' 하나", "size": 36},
                  "y": {"kind": "card", "x": 500, "y": 670, "icon": "check", "label": "황 쪽에 실어 주는 것", "value": "이사회 판단 · '법 위반 증거 없다'는 전언", "w": 700},
                  "n": {"kind": "card", "x": 1420, "y": 670, "icon": "alert-triangle", "label": "열어 둔 것", "value": "정부 조사 · 소환장 · 통제 약점 · 대만 납품 검토", "w": 700},
                  "a1": {"kind": "arrow", "from": "c", "to": "y"}, "a2": {"kind": "arrow", "from": "c", "to": "n"},
                  "e": {"kind": "text", "x": 960, "y": 900, "text": "복직은 이사회의 결정, 조사는 정부가 정한다", "size": 42}},
          "beats": [{"say": "저희의 답은 이렇습니다. 장부는 황이 선서한 믿음을 맞다고도, 거짓이라고도 하지 않습니다.",
                     "do": ["c"], "at": {"c": "장부는"}},
                    {"say": "선서 가운데 장부가 같은 말로 받쳐 주는 건 '판 뒤에는 추적이 어렵다'는 한계 하나입니다. 황 개인 쪽에 실어 주는 건 복직의 근거 둘, 이사회의 판단과 백악관 직원이 전했다는 '법을 어겼다는 증거가 없다'는 말입니다.",
                     "do": ["s", "a1", "y"], "at": {"s": "한계", "a1": "실어", "y": "복직의"}},
                    {"say": "장부가 스스로 열어 둔 것은 더 많습니다. 증권거래위원회·법무부·상무부와 여러 주 정부의 조사, 대배심 소환장, 통제 약점과 지난 연차 보고서의 통제 평가를 더는 믿지 말라고 한 것, 그리고 대만 납품 한 건의 검토입니다.",
                     "do": ["a2", "n"], "at": {"a2": "열어", "n": "증권거래위원회"}},
                    {"say": "그래서 황이 돌아왔다는 사실이, 조사 위험이 줄었다는 근거가 되지는 않습니다. 복직은 이사회가 정한 일이고, 조사는 정부가 정합니다.",
                     "do": ["e"], "at": {"e": "그래서"}},
                    {"say": "그 조사의 대상에는 황에 관한 이사회의 결정도 들어 있습니다.", "do": [{"hi": "n"}]}],
          "cards_only": CARDS_WHY,
          "decide": D("conclusion", "motionboard", [("checklist", "답은 두 갈래 — 목록보다 갈래 그림"),
                                                     ("versus", "누가 이기나가 아니라 장부가 한 말의 두 칸")],
                      "결-1·결-2 처음 질문에 같은 말로 조건부 답 (§5-00 결)", "질문의 답이 '같은 말은 한계 하나, 황 쪽 둘, 열어 둔 것 넷'이라는 것과 복직 ≠ 위험 감소를 잡는다",
                      ["manual/09-market-daily.md#5-00"], differs="#3 은 질문과 결론 예고, 여기는 그 결론을 장부의 두 칸으로 닫는 답")})
WRONG = {"type": "motionboard", "insight": True, "title": "이 답이 틀릴 수 있는 곳, 그리고 내 계좌",
         "label": "틀리는 경우는 이 채널의 해석 · 엔비디아를 직접 가진 투자자 기준 · 투자 권유가 아닙니다",
         "els": {"y": {"kind": "card", "x": 500, "y": 330, "icon": "trending-down", "label": "이렇게 풀리면 위험이 빨리 줄어든다", "value": "독립 조사 위법 없음 + 대만 납품 건 위반 아님", "w": 840},
                 "n": {"kind": "card", "x": 1420, "y": 330, "icon": "trending-up", "label": "이렇게 번지면 복직과 상관없이 커진다", "value": "대배심·SEC 조사가 회사나 다른 임원 쪽으로", "w": 840},
                 "m": {"kind": "card", "x": 960, "y": 640, "icon": "wallet", "label": "내 엔비디아 계좌", "value": "'복귀 = 불확실성 끝'으로 읽기 전에, 다음 날짜와 문구를 본다", "w": 1000}},
         "beats": [{"say": "이 답이 틀릴 수 있는 곳도 적어 두겠습니다. 이사회 독립 조사가 황의 위법 없음으로 끝나고, 대만 납품 건도 위반이 아니라고 나오면, 조사 위험은 이 영상의 정리보다 빨리 줄어들 수 있습니다.",
                    "do": ["y"], "at": {"y": "독립 조사가"}},
                   {"say": "반대로 대배심과 증권거래위원회 조사가 회사나 다른 임원 쪽으로 번지면, 황의 복직과 상관없이 위험이 커집니다.",
                    "do": ["n"], "at": {"n": "반대로"}},
                   {"say": "엔비디아를 직접 가진 분이라면, 황이 돌아왔다는 소식을 불확실성이 끝났다는 신호로 읽기 전에, 이어서 볼 날짜 둘과 다음 분기 보고서의 조사 범위와 통제 문구가 어떻게 바뀌는지를 보시면 됩니다.",
                    "do": ["m"], "at": {"m": "엔비디아를"}}],
         "cards_only": "만약 → 그러면 두 갈래와 계좌 한 줄이 본체인 정리 글자판 (조건문을 문장으로 놓는 박자)",
         "decide": D("point", "motionboard", [("versus", "갈래가 둘 + 계좌 한 줄 — 좌우 맞대기로 못 담음"),
                                              ("checklist", "판가름 목록은 바로 뒤 한 장 — 여기는 조건 두 갈래")],
                     "결-4 우리 답의 약점(§5-0-1 만약에 검수) 양쪽 방향 + 계좌 고리(korea_tie: '황 복귀 = 불확실성 끝'으로 읽어도 되나의 기준. HBM·하이닉스·삼성은 10-Q 에 공급 약정 숫자가 없어 잇지 않음)",
                     "이 답이 어디서 틀릴 수 있는지, 내 계좌에서 무엇을 보면 되는지 안다", differs="바로 앞은 처음 질문에 대한 답, 여기는 그 답이 뒤집히는 조건")}
S.append(WRONG)  # 판가름(한 장) 바로 앞 — 끝 화면 앞 체크리스트는 한 장만
S.append({"type": "checklist", "skin": "dark-doc", "g_skip": True,
          "label": "12.10 하원 정보위 증언: 엔비디아 10-Q MD&A 가 예고 · 12.17 러트닉 상무장관 청문회: 청문회 구두 표결(안 나오면 소환장) · 날짜 미정 항목은 10-Q 에 날짜 없음",
          "title": "판가름 — 다음 기록", "x": 150, "text_w": 880,
          "pics": [{"t": "12.10", "kind": "pins", "range": [8.0, 20.0], "head": "12월 (미국 날짜)",
                    "ticks": [[10.0, "12.10"], [17.0, "12.17"]],
                    "items": [{"t": "12.10", "at": 10.0, "name": "황", "say": "하원 정보위 증언", "side": "warn", "pos": "up", "w": 250},
                              {"t": "12.17", "at": 17.0, "name": "상무장관", "say": "러트닉 청문회", "side": "warn", "pos": "down", "w": 250}]}],
          "rows": [{"label": "12월 10일 — 황, 하원 정보위원회 증언 (10-Q 가 예고)", "state": "date", "t": "12.10"},
                   {"label": "12월 17일 — 러트닉 상무장관 청문회 (안 나오면 소환장 의결)", "state": "date", "t": "12.17"},
                   {"label": "날짜 미정 — 이사회 독립 조사 결과", "state": "date", "t": "미정"},
                   {"label": "날짜 미정 — 대만 납품 건: 위반이면 자진 신고로", "state": "date", "t": "미정"}],
          "beats": [{"say": "다음 기록은 날짜가 있는 둘과, 없는 둘입니다. 10-Q 는 12월 10일, 황이 하원 정보위원회에서 다시 증언한다고 예고했습니다.", "upto": 1},
                    {"say": "12월 17일에는 러트닉 상무장관 청문회가 있고, 상원 은행위원회는 그가 나오지 않으면 소환장을 내기로 의결했습니다. 상무부 쪽 기록이 나올 자리입니다.", "upto": 2},
                    {"say": "날짜가 없는 신호도 둘입니다. 이사회 독립 조사의 결과, 그리고 대만 납품 건이 위반으로 판명돼 자진 신고로 이어지는지입니다.", "upto": 4}],
          "decide": D("point", "checklist", [("bars", "아직 나오지 않은 기록 — 크기로 세울 수 없음"),
                                             ("motionboard", "날짜가 핵심 — 달력 핀 그림 하나가 순서를 보여 줌")],
                      "결-3 판가름 날짜·문서 (§5-00 결) — 체크리스트 오른쪽은 그림 하나(달력 핀)", "다음 몇 주 동안 무엇이 답을 내놓는지 안다",
                      differs="바로 앞 #24 는 '틀리는 조건'(만약→그러면 글 판), 여기는 아직 오지 않은 날짜 둘과 미정 둘의 달력 — 같은 '볼 것'이라도 조건이 아니라 일정")})
S.append({"type": "outro", "title": "황은 돌아왔고, 조사는 장부가 열어 둔 채다 (해석)", "sub": "출처는 설명란에 · 투자 권유가 아닙니다",
          "beats": [{"say": "젠슨 황은 선서하고, 빼돌린다고 믿은 고객에게는 팔지 않았다고 했습니다. 엿새 뒤 엔비디아의 장부는, 그 말이 맞다고도 거짓이라고도 하지 않았습니다."},
                    {"say": "같은 말로 받친 건 판 뒤에는 추적이 어렵다는 한계 하나이고, 열어 둔 건 조사와 통제, 그리고 대만 납품 한 건입니다. 황이 돌아온 것과 조사 위험이 줄어든 것은, 별개의 이야기입니다."}]})

# ---------------------------------------------------------------- id·장·cuts
ch = 0
for i, s in enumerate(S, 1):
    if s["type"] == "chapter":
        ch = int(s["num"])
    s["id"] = i
    s["chapter"] = ch
    if "_cut" in s:
        CUTS[str(i)] = s.pop("_cut")

# 장면 종류가 edit-plan 추천과 다른 곳 — 버린 이유 (decisions.py: 1순위를 over 에)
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
       "timeline": "날짜가 핵심이라 달력 핀 그림 하나로", "split": "좌우 대칭이 아니라 한 줄기"}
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
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{f['_a']:.2f}", "-i", str(SRCO / f"{f['_vid']}.mp4"), "-t", f"{f['_b'] - f['_a']:.2f}",
                        "-vf", vf, "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-c:a", "aac", "-b:a", "160k",
                        "-movflags", "+faststart", str(out)], check=True)
footage = {k: {x: y for x, y in f.items() if not x.startswith("_")} for k, f in FOOT.items()}
for k, (url, title, date) in DOCS.items():
    footage[k] = {"file": f"{k}.mp4", "url": url, "who": "엔비디아", "credit": "엔비디아 SEC 제출 문서 원문 화면 (EDGAR) · 인용",
                  "license": "인용 · 공개 공시 일부", "rights": "quote", "cover": False, "title": title, "date": date}

TITLE = "젠슨 황 \"빼돌린다고 믿은 고객엔 팔지 않았다\" — 엿새 뒤 엔비디아 장부는 그 말을 어디까지 받쳐 주나"
brief = {
    "brand": "market", "line": "ch-market-daily", "series": "이어 읽는 시장",
    "depth": "원본형 심층 — 선서 증언(12/3) ↔ 회사 자신의 10-Q·8-K(12/9) 맞대기. 보류 편(20261204)을 이 편으로 다시 세움 · 11/24 복귀 편의 '조사는 그대로' 심화",
    "hub_event": {"name": "엔비디아 10-Q·8-K 제출(황 복직 조건·통제 약점·조사 범위) — 황 상원 선서 엿새 뒤", "keyword": "엔비디아 10-Q · 젠슨 황 · 메가스피드 · 공시 통제 · 대배심 소환장",
                  "date": "2026-12-09 (미국)", "move": "", "source": Q3},
    "desire": "엔비디아를 가진 사람으로서, 황이 돌아왔다는 소식이 조사 위험이 줄었다는 뜻인지, 무엇을 보면 되는지 알고 싶다",
    "trigger": "엔비디아 10-Q 제출 2026-12-09(미국) · 황 선서 2026-12-03",
    "why_now": "선서(12/3)와 회사 장부(12/9)를 맞댈 수 있는 첫 시점 · 공시 +72시간 안",
    "viewer_question": "황이 선서하고 엿새 뒤 낸 엔비디아 장부는 그 말을 어디까지 받쳐 주나 — 황은 돌아왔는데 조사 위험은 줄었나",
    "question_type": "판단", "mood": ["의심", "궁금"],
    "topic": "장부는 선서를 맞다고도 거짓이라고도 하지 않는다. 받쳐 주는 건 복직의 근거 둘(이사회 판단·'법 위반 증거 없다'는 전언), 열어 둔 건 정부 조사·대배심 소환장·통제 약점(작년 연차 평가 철회)·대만 납품 한 건 검토",
    "known": ["황이 상원에서 선서 증언을 했다", "황이 11/22 복직했다", "엔비디아가 10-Q 를 늦게 냈다"],
    "new_angle": "선서의 'believed'(수출·직접 고객)와 장부가 스스로 문제 삼은 것(관계 보고·통제)은 다른 물음이다 — 수출 쪽에서는 선서와 장부가 같은 말(최종 사용자는 못 본다)을 하고, 새 열린 칸은 대만 납품 한 건의 검토·자진 신고 가능성",
    "our_angle": "선서(원본 2) → 받쳐 주는 것(10-Q·8-K 원문) → 열어 둔 것(소환장·조사 범위 원문) → 통제 약점 원문 → 전: 수출 쪽은 같은 말·대만 납품 한 건 → 결: 두 물음 맞대기·날짜",
    "korea_tie": "엔비디아를 직접 든 계좌 — '황 복귀 = 불확실성 끝'으로 읽기 전에 볼 날짜(12/10 하원 정보위·12/17 러트닉 청문회)와 다음 보고서의 조사·통제 문구. HBM·하이닉스·삼성은 10-Q 에 공급 약정 숫자가 없어 잇지 않음",
    "driver": {"type": "인물", "why": "이름 있는 CEO 의 선서 증언(공식 원본) + 회사 SEC 공시 원문", "angle": "말과 장부 맞대기"},
    "score": {"desire": 3, "clarity": 3, "timeliness": 3, "demand": 3, "visuals": 3, "angle": 3},
    "demand_evidence": [{"kind": "news", "detail": "엔비디아 10-Q 지연·통제 약점 보도 다수(The Next Web·SCMP·Finimize 등, 12/4~9)", "url": "https://thenextweb.com/news/nvidia-material-weaknesses-10-q-delay-puri-board-investigation"}],
    "visual_sources": ["C-SPAN 모두 진술", "매코믹·워런·리케츠 의원 공식 채널", "엔비디아 10-Q 원문(EDGAR)"],
    "candidates": [{"topic": "황 선서 ↔ 10-Q (선택)", "why": "클라우드 판단 10:42 '만듦' · 보류 편 20261204 를 이어 받음"}],
    "audience": "엔비디아를 직접 가진 한국 개인 투자자",
}
(P / "01_research/topic_brief.json").write_text(json.dumps(brief, ensure_ascii=False, indent=1), encoding="utf-8")

H = {
    "asof": "2026년 12월 10일",
    "opinion_tag": False,
    "title": TITLE,
    "brand": "market",
    "zoom": "off",
    "core_message": "젠슨 황은 12/3(미국) 상원 청문회에서 선서하고 '빼돌린다고 믿은 고객에게는 팔지 않았다'고 했고, 엿새 뒤(12/9) 엔비디아가 낸 10-Q·8-K 는 그 말을 맞다고도 거짓이라고도 쓰지 않았다. 장부가 받쳐 주는 것은 복직의 근거 둘(이사회가 솔직함·이끌 능력에 만족, 법률 대리인을 통해 받은 '황이 법을 어겼다는 증거 없다'는 백악관 직원의 보증)이고, 장부가 스스로 열어 둔 것은 SEC·법무부·상무부·주 정부 조사, 2025년 12월 대배심 소환장, 공시 통제 비효과(1월 말 마감 회계연도 연차 보고서의 통제 평가와 PwC 보고서를 더는 믿지 말라고 한 것), 대만 납품 한 건의 검토·자진 신고 가능성이다. 수출 쪽에서는 선서(최종 사용자를 아는 체계는 없다)와 장부(준법 조치가 모든 빼돌림을 막지 못할 수 있다)가 같은 말을 하고, 장부가 문제 삼은 것은 관계 보고·통제라는 다른 물음이다. 그래서 황의 복직이 조사 위험이 줄었다는 근거는 아니다(이 채널의 해석).",
    "pronounce": {"10-Q": "텐큐", "8-K": "에잇케이", "PwC": "피더블유씨"},   # 목소리에만(자막은 원래 표기) — README §8-2
    "question": "젠슨 황이 선서하고 엿새 뒤, 엔비디아가 직접 낸 장부는 그 말을 어디까지 받쳐 주나 — 황은 돌아왔는데 조사 위험은 줄었나?",
    "logic": [
        "기: 황 모두 진술 선서(원본) → '최종 사용자를 아는 체계는 없다'(원본) → 질문 + 11/24 편 이어 받기 + 결론 먼저",
        "승1) 받쳐 주는 것: 10-Q 복직 문단(이사회 판단·백악관 직원 보증, 범위=황 개인)·8-K 복직 조건",
        "승2) 열어 둔 것: 워런·리케츠 원본 → 말과 날짜(달력 핀) → 대배심 소환장(원문) → 조사 범위(원문)",
        "승3) 통제: 10-Q Item 4 원문(공시 통제 비효과·기조·핫라인·연차 보고서 철회) → 이 약점은 무엇이고 무엇이 아닌가",
        "전) 선서가 답한 쪽(수출)은 장부도 같은 말(위험 요인 원문) → 열린 칸: 대만 납품 한 건 검토·자진 신고(원문) → 두 물음 versus",
        "결) 리케츠 '누가 언제 무엇을 알았나'(원본) → 답(받쳐 주는 것 둘·열어 둔 것 넷, 복직≠위험 감소) → 판가름 날짜 → 틀리는 경우·내 계좌 → 답 한 줄"],
    "compare_to": [
        {"value": "황 선서(12/3) → 10-Q(12/9)", "to": "엿새"},
        {"value": "황 기본급 연 1달러 · 2028 회계연도 현금 성과급 없음", "to": "사임 때 반납한 미확정 주식 약 1.89억 달러"},
        {"value": "대배심 소환장 2025년 12월", "to": "황 '증거 없다' 2025년 5월 — 같은 해"}],
    "analogies": [
        {"a": "공시 통제 비효과", "b": "회사 안에서 누가 누구와 어떤 관계인지가 재무·공시 담당에게 닿지 않았다는 보고 체계의 문제 — 칩의 행선지 이야기가 아님"}],
    "past_cases": [
        {"case": "11/24 이 채널 '돌아온 젠슨, 남은 조사' — 복귀로 되돌린 건 사임 할인뿐", "lesson": "복직은 지배구조 결정이고 조사 위험과는 따로"}],
    "glossary": [
        {"term": "10-Q", "plain": "미국 상장사가 SEC 에 내는 분기 보고서"},
        {"term": "공시 통제", "plain": "회사가 투자자에게 알려야 할 정보가 제때 정확히 모이고 보고되게 하는 사내 장치"},
        {"term": "중대한 약점", "plain": "재무제표에 중대한 오류가 생겨도 제때 못 걸러낼 가능성이 있는 내부 통제의 결함"},
        {"term": "대배심 소환장", "plain": "연방 검찰이 대배심 절차에서 자료를 요구하는 법적 요구 — 위법의 판단은 아님"},
        {"term": "자진 신고", "plain": "위반 가능성을 회사가 먼저 정부에 알리는 것"},
        {"term": "8-K", "plain": "미국 상장사가 중요한 일이 생기면 수시로 내는 보고서"}],
    "package": {
        "title": TITLE,
        "title_options": [
            TITLE,
            "엔비디아 10-Q \"공시 통제는 효과적이지 않았다\" — 황은 돌아왔는데 조사 위험은 줄었나",
            "젠슨 황 복직 뒤, 엔비디아 장부가 스스로 열어 둔 것 — 소환장·통제 약점·대만 납품 검토"],
        "title_why": ["이름 + 따옴표 발언(선서 모두 진술 줄임, 원본 확인) + 영상의 질문 (09 §5-00·docs/63 1번)",
                      "회사 장부 문장(10-Q Item 4 원문의 한글 뜻) + 질문", "주어(황 복직) + 장부가 연 것 셋"],
        "thumb_test": ["A", "B", "C"],
        "tags": ["젠슨 황", "엔비디아", "엔비디아 10-Q", "젠슨 황 청문회", "젠슨 황 복직", "메가스피드", "공시 통제", "엔비디아 조사",
                 "대배심 소환장", "엔비디아 주가", "미국 주식", "서학개미", "수출 통제", "엔비디아 내부 통제", "AI 반도체", "엔비디아 공시"],
        "hashtags": ["엔비디아", "젠슨황", "10Q"],
        "thumbnails": [{"id": k, "name": n, "layout": "composite", "file": f"05_edit/thumbnail_{k}.png", "why": [w], **ex} for k, n, w, ex in (
            ("A", "인물 — 황 + '빼돌린다 믿은 고객엔 안 팔았다'", "당사자 얼굴 + 주어 + 선서한 말(뜻이 거꾸로 읽히지 않게 '빼돌린다' 포함)",
             {"person": {"name": "젠슨 황", "role": "엔비디아 CEO"}, "top": "젠슨 황 선서", "lines": ["\"빼돌린다 믿은", "고객엔 안 팔았다\""]}),
            ("B", "인물 — 황 + 장부 문장", "회사 장부의 문장 + 질문",
             {"person": {"name": "젠슨 황", "role": "엔비디아 CEO"}, "top": "엔비디아 10-Q", "lines": ["\"공시 통제는", "효과적이지 않았다\""]}),
            ("C", "인물 — 황 + '조사는 줄었나'", "복직과 조사 위험을 한 줄로",
             {"person": {"name": "젠슨 황", "role": "엔비디아 CEO"}, "top": "황 복직 뒤", "lines": ["조사 위험은", "줄었나"]}))],
        "thumb_pick": "A",
        "thumb_pick_why": "제목 1번(황 + 따옴표 선서)과 같은 사람·같은 말 — 썸네일은 한 사람 판(12-03 사용자 메모리)",
        "thumb_note": "확정 스타일(Noto Sans KR Black·외곽선 없음·주어+주장 두 줄)"},
    "scenes": S,
    "footage": footage,
    "direction": {
        "pick": "hybrid-causal — 원본 발언(의원 공식 채널·C-SPAN) 중심, 증거는 SEC 원문 확대(zoom_focus), 사진 장 표지, dark-doc",
        "over": [{"id": "docu", "why_not": "레퍼런스 형식을 먼저 고른 다큐 판은 기각(v127) — 이 편은 선서한 말과 장부가 주인공"},
                 {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                 {"id": "cutaway3d", "why_not": "물리 구조가 아니라 말과 문서 — 맞는 3D 세트 없음, 템플릿 §2 '쓰지 않는다: 사람의 판단·주장'"}],
        "vocabulary": ["bite", "chapter", "motionboard", "zoomshot", "checklist", "versus", "outro"],
        "refs": ["manual/templates/market-analysis.md", "manual/09-market-daily.md#5-00", "manual/09-market-daily.md#5-00-1", "recipe:hybrid-causal"],
        "why": "질문이 '선서한 말을 장부가 어디까지 받쳐 주나'라서 말(원본 발언)과 장부(SEC 원문)를 같은 판에 놓고, 전에서 두 물음이 다르다는 것을 장부 문장으로 갈라야 한다",
        "intent": "시청자는 복직의 근거 둘과 그 범위, 장부가 열어 둔 것들(소환장·조사 범위·통제 약점·대만 납품 한 건), 그리고 볼 날짜 둘을 들고 간다"},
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
