# 심층 2026-12-04 — 젠슨 황 상원 청문회 선서 "빼돌린다고 믿은 고객엔 팔지 않았다" — 그 말로 조사 위험은 줄었나 (원본형, 11/24 복귀 편의 '남은 조사' 심화)
# python scripts/deep_20261204_huang/make.py  → topic_brief.json · hybrid.json · cuts.json · narration.txt · 발언 구간 mp4
# 틀: manual/templates/market-analysis.md (v2) · 구성 09 §5-00 기승전결 · 형식 견본 scripts/deep_20261203_copper/make.py (도우미는 복사하지 않음 — 원문 확대는 공용 zoom_focus, 끝 화면은 엔진)
# 근거: 01_research/factsheet.md · 받아쓰기 04_assets/footage/_src/<id>.tr.json (faster-whisper small.en, 단어 시각)
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ytflow.stages import hybrid  # noqa: E402,F401  (공용 함수 순서 — 템플릿 §0)
from ytflow.stages.directions import zoom_focus  # noqa: E402

P = ROOT / "projects" / "20261204-market-deep-huang-senate-oath"
FD = P / "04_assets/footage"
SRC = FD / "_src"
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
        TR[vid] = [w for s in json.loads((SRC / f"{vid}.tr.json").read_text(encoding="utf-8")) for w in s["words"]]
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


def bite(key, vid, who, role, stance, intro, subs, last, why, intent, situation="said", vf=None):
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
    sub = [{"t": round(times[i] - a, 3), "ko": u[1], "en": u[2] if len(u) > 2 else en_between(vid, tt[i], tt[i + 1] + (0.05 if i < len(subs) - 1 else 0.0))}
           for i, u in enumerate(subs)]
    cut = [{"key": sub[0]["en"], "start": round(a - pa, 2), "end": round(b - pa, 2), "score": 1, "subs": sub}]
    s = {"type": "bite", "insight": True, "label": f"{OP} · {credit} · 입장: {stance}", "who": who, "role": role,
         "clip": {"src": key, "lang": "en", "cuts": [{"find": u["en"], "ko": u["ko"]} for u in sub]},
         "show_lower": False, "show_en": True,
         "beats": [{"say": intro}] if intro else [],
         "decide": D(situation, "bite", BITE_OVER, why, intent)}
    s["_cut"] = cut
    return s


def chapter(num, title, icon, say, src):
    return {"type": "chapter", "num": str(num), "title": title, "icon": icon, "look": "photo", "bg": "photo", "bg_src": src,
            "beats": [{"say": say}]}


BOX = json.loads((SRC / "doc_boxes.json").read_text(encoding="utf-8"))
ZOOM_OVER = [("quote", "문장이 글로 남은 곳은 원문 화면 그대로 — 카드로 옮기면 '정말 그렇게 썼나'가 안 보임"),
             ("bignum", "숫자 하나로 줄이면 문장의 조건이 사라짐 (11-26 사용자: 큰 숫자 대신 실제 자료)"),
             ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")]
DOCS = {"doc_k25": ("https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/nvda-20250126.htm",
                    "NVIDIA Form 10-K, fiscal year 2025 (2025.02.26 제출) — Note 16 Segment Information", "2025-02-26"),
        "doc_q2fy26": ("https://www.sec.gov/Archives/edgar/data/1045810/000104581025000209/nvda-20250727.htm",
                       "NVIDIA Form 10-Q, 2Q FY2026 (2025.08.27 제출) — 지역별 매출", "2025-08-27"),
        "doc_q3fy26": ("https://www.sec.gov/Archives/edgar/data/1045810/000104581025000230/nvda-20251026.htm",
                       "NVIDIA Form 10-Q, 3Q FY2026 (2025.11.19 제출) — 지역별 매출 기준 변경", "2025-11-19"),
        "doc_q2fy27": ("https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm",
                       "NVIDIA Form 10-Q, 2Q FY2027 (2026.08.26 제출) — 위험 요인", "2026-08-26")}


def zoom(src, label, focus, beats, why, intent, situation="said"):
    return {"type": "zoomshot", "insight": True, "clip": {"src": src, "start": 0}, "label": label,
            "focus": focus, "beats": beats,
            "decide": D(situation, "zoomshot", ZOOM_OVER, why, intent, differs="말이 아니라 회사가 SEC 에 낸 문서 — 원문 화면 확대")}


S = []
# ================================================================ 기(起)
S.append(bite("b_open", "tWgAXlvHMDQ", JH, JH_ROLE, "엔비디아는 빼돌린 고객에게 팔지 않았다",
              "미국 현지 시간 수요일 아침, 상원 은행위원회. 처음으로 공개 청문회에 선서하고 단독 증인으로 앉은 젠슨 황은, 모두 진술에서 이렇게 말했습니다.",
              [("Let me be clear", "분명히 말씀드리겠습니다."),
               ("It is my belief that", "엔비디아는 수출이 통제된 칩을 팔지 않았다고 저는 믿습니다 —"),
               # 받아쓰기가 이 구간 낱말을 빠뜨림(293~300초) — 문장은 C-SPAN·AP 자막과 대조한 원문 그대로
               ("to", "중국으로 빼돌리고 있거나 빼돌릴 거라고 믿은 어떤 고객에게도.",
                "to any customer it believed was diverting or would divert chips to China."),
               ("Diversion is not acceptable", "빼돌리는 일은 받아들일 수 없고, 용납하지 않겠습니다.")],
              "will not be tolerated",
              "기-1 결론 발언 — 제목의 말을 본인 목소리로, 선서한 자리라는 무게(신뢰)와 '믿는다'라는 단어(흥미)가 한 문장에",
              "이 영상이 끝까지 따라갈 문장 하나 — 'believed' 가 들어간 선서 — 를 먼저 듣는다", situation="conclusion",
              vf="crop=1050:590:115:0,scale=1920:1080"))   # C-SPAN 아래 자막 띠·로고를 잘라 냄 (템플릿 §1, 12-04 프레임 검수)
S.append(bite("b_conf", "4yGWoBwBmqY", JH, JH_ROLE, "엔비디아는 고객을 안다 — 큰 확신",
              "청문회가 세 시간 가까이 지났을 때, 데이브 매코믹 의원이 블룸버그가 상하이 데이터센터에서 찾아낸 블랙웰 칩을 들며, 6개월 전엔 왜 그렇게 확신했느냐고 물었습니다. 답은 이랬습니다.",
              [("I still have great confidence", "엔비디아 칩이 빼돌려지고 있지 않다고, 저는 여전히 크게 확신합니다."),
               ("and the reason for that", "이유는 저희가 고객을 알고,"),
               ("and we don't sell", "빼돌리거나 빼돌릴 고객에게는 팔지 않기 때문입니다."),
               ("what is complicated", "복잡한 건, 저희 칩이 컴퓨터 안에 들어가고 나면 추적하기 어렵다는 겁니다."),
               ("where the computers", "칩이 든 컴퓨터가 어디로 빼돌려지는지, 그건 따라가기 어렵습니다.")],
              "hard to track",
              "기-1 의 같은 말을 질문을 받은 자리에서 한 번 더 — 확신의 근거('고객을 안다')와 그 한계('컴퓨터 안에 들어가면')가 한 구간에",
              "황의 확신이 '직접 고객'에 걸려 있다는 것을 본인 입으로 듣는다"))
S.append(bite("b_nosys", "4yGWoBwBmqY", JH, JH_ROLE, "최종 사용자를 아는 체계는 없다",
              "그런데 몇 분 뒤, 싱가포르와 말레이시아의 클라우드를 빌려 쓰는 중국 고객이 제재 명단 기업이 아닌지 확인하는 체계가 있느냐는 물음에는, 이렇게 답했습니다.",
              [("no sir that's not what I said", "아닙니다, 제 말은 그게 아닙니다."),
               ("knowing the end users", "최종 사용자를 아는 건 아주 복잡한 문제입니다."),
               ("we don't have a system", "그걸 가능하게 하는 체계는 저희에게 없습니다.")],
              "enables that to happen",
              "기-2 부딪힘 — 맞서는 사람이 아니라 같은 사람의 두 문장('고객을 안다' vs '최종 사용자를 아는 체계는 없다')이 같은 질의 안에서",
              "확신과 한계가 어디서 갈리는지(직접 고객 / 최종 사용자) 궁금해진다"))
S.append({"type": "motionboard", "title": "이 영상의 질문",
          "label": "11/24 이 채널 '돌아온 젠슨, 남은 조사' 편에서 이어짐 · 결론은 이 채널의 해석 · 10-Q 기한: 분기 말(2026.10.25) + 40일 = 미국 12.04",
          "els": {"p": {"kind": "card", "x": 960, "y": 190, "icon": "calendar", "label": "11/24 이 채널", "value": "복귀로 되돌린 건 사임 할인뿐 — 조사는 그대로", "w": 900},
                  "q": {"kind": "text", "x": 960, "y": 370, "text": "선서한 그 말로, 엔비디아의 조사 위험은 줄었나?", "size": 58},
                  "a": {"kind": "card", "x": 560, "y": 580, "icon": "user", "label": "선서가 답한 것", "value": "빼돌린다고 '믿은' 고객에게 팔았나", "w": 640},
                  "b": {"kind": "card", "x": 1360, "y": 580, "icon": "map-pin", "label": "아직 남은 것", "value": "칩은 결국 어디로 갔나", "w": 640},
                  "c": {"kind": "text", "x": 960, "y": 820, "text": "결론 먼저: 선서는 앞의 물음에만 답했다 — 뒤의 물음은 다음 장부(10-Q)가 답한다", "size": 38}},
          "beats": [{"say": "지난 11월 24일, 저희는 젠슨 황의 복귀를 다루며, 복귀로 되돌린 건 사임 할인뿐이고 조사는 그대로 남았다고 정리했습니다. 이번 청문회는 바로 그 조사에 대해, 황 본인이 처음으로 선서하고 공개적으로 답한 기록입니다.",
                     "do": ["p", "q"], "at": {"p": "지난", "q": "조사에 대해"}},
                    {"say": "그래서 이 영상의 질문은 하나입니다. 선서한 그 말로, 엔비디아의 조사 위험은 줄었는가. 엔비디아를 가진 투자자에게는 하루 주가보다 이 물음이 더 오래 남습니다.",
                     "do": [{"hi": "q"}]},
                    {"say": "결론부터 말씀드리면, 선서가 답한 것은 빼돌린다고 믿은 고객에게 팔았느냐였습니다. 칩이 결국 어디로 갔느냐는 아직 기록으로 답이 나오지 않았고, 그 답은 엔비디아의 다음 분기 보고서가 먼저 내놓게 됩니다. 왜 그런지, 칩이 새는 길부터 보겠습니다.",
                     "do": ["a", "b", "c"], "at": {"a": "믿은 고객", "b": "어디로", "c": "다음 분기"}}],
          "decide": D("conclusion", "motionboard", [("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)"),
                                                     ("versus", "두 사람의 맞대기가 아니라 한 사람의 말이 답한 것 / 남은 것")],
                      "기-3 질문 선언(제목과 같은 말) + 기-4 판돈(11/24 편 '조사는 그대로'를 이어 받음) + 결론 먼저(§5-00)",
                      "끝까지 들고 갈 질문 하나와, 답의 모양(답한 것 / 남은 것)을 먼저 잡는다", ["manual/09-market-daily.md#5-00"],
                      differs="#1 은 결론을 본인 목소리로(원본), 여기는 그 결론이 답한 것·남은 것을 우리 말로 정리하는 질문판 — 같은 '결론' 상황이라도 화자가 다름")})

# ================================================================ 승(承) 1 — 원리: 칩은 어디서 새나
S.append(chapter(1, "칩은 어디서 새나", "link",
                 "먼저, 칩이 중국으로 넘어가는 길이 어떻게 생겼는지부터 보겠습니다.", "b_conf"))
S.append({"type": "motionboard", "title": "칩이 손을 바꾸는 길",
          "label": "해설 · 미국 수출 통제: 첨단 AI 칩은 중국(또는 중국 본사 기업)에 허가 없이 팔 수 없음 · 길의 단계는 일반적 공급망 · '원격 접속'은 매코믹 의원 질의(청문회)",
          "els": {"n": {"kind": "card", "x": 230, "y": 360, "icon": "cpu", "label": "엔비디아", "value": "칩을 판다", "w": 320},
                  "c": {"kind": "card", "x": 600, "y": 360, "icon": "building-2", "label": "① 직접 고객", "value": "청구서를 받는 곳", "w": 320},
                  "s": {"kind": "card", "x": 970, "y": 360, "icon": "server", "label": "② 서버 조립", "value": "칩이 컴퓨터 안으로", "w": 320},
                  "d": {"kind": "card", "x": 1340, "y": 360, "icon": "database", "label": "③ 데이터센터·클라우드", "value": "빌려주는 곳", "w": 320},
                  "u": {"kind": "card", "x": 1700, "y": 360, "icon": "users", "label": "④ 최종 사용자", "value": "원격으로도", "w": 300},
                  "a1": {"kind": "arrow", "from": "n", "to": "c"}, "a2": {"kind": "arrow", "from": "c", "to": "s"},
                  "a3": {"kind": "arrow", "from": "s", "to": "d"}, "a4": {"kind": "arrow", "from": "d", "to": "u"},
                  "o": {"kind": "text", "x": 600, "y": 590, "text": "엔비디아가 직접 거래하는 곳: ①", "size": 40},
                  "r": {"kind": "text", "x": 1340, "y": 590, "text": "새는 곳: ② ③ ④ 어디서든", "size": 40, "color": "red"},
                  "k": {"kind": "text", "x": 960, "y": 790, "text": "선서의 '믿은 고객' = ①", "size": 46}},
          "beats": [{"say": "미국은 가장 앞선 AI 칩을 중국으로 허가 없이 보내지 못하게 막고 있습니다. 수출 통제입니다. 그런데 엔비디아가 중국에 직접 팔지 않아도, 칩은 여러 번 손을 바꿉니다.",
                     "do": ["n"], "at": {"n": "AI 칩"}},
                    {"say": "엔비디아는 먼저 직접 고객에게 팝니다. 청구서를 받는 회사입니다. 그 칩은 서버 조립 회사에서 컴퓨터 안에 들어가고, 데이터센터와 클라우드로 가서, 마지막에 누군가가 씁니다. 클라우드라면 칩을 옮기지 않고 인터넷으로 빌려 쓸 수도 있습니다.",
                     "do": ["a1", "c", "a2", "s", "a3", "d", "a4", "u"], "at": {"c": "직접 고객", "s": "서버 조립", "d": "데이터센터", "u": "누군가가"}},
                    {"say": "엔비디아가 직접 거래하고 장부에 적는 건 첫 번째, 청구서를 받는 고객입니다. 칩이 중국으로 새는 일은 그 뒤 어느 단계에서든 생길 수 있습니다. 황이 선서한 '믿은 고객'은 이 첫 번째 고리에 대한 말입니다.",
                     "do": ["o", "r", "k", {"hi": "c"}], "at": {"o": "직접 보는", "r": "새는 일", "k": "선서한"}}],
          "decide": D("explain", "motionboard", [("cutaway3d", "구조가 아니라 '누가 어디까지 보나' — 손을 바꾸는 순서가 핵심이라 화살표 사슬, 맞는 3D 세트 없음(dc-rack·asic-pkg) · 템플릿 §2 '쓰지 않는다: 사람의 판단·주장'"),
                                                  ("checklist", "단계를 목록으로 두면 칩이 '흘러가는' 방향이 안 보임"),
                                                  ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "§2-1 원리 먼저 — 무엇이 병목(엔비디아가 볼 수 있는 곳은 첫 고리뿐)인지 사슬을 발언보다 먼저 세움. 단계마다 말할 때 하나씩 등장",
                      "칩이 새는 길과, 선서가 그 길의 어디에 대한 말인지 눈으로 잡는다", ["manual/templates/market-analysis.md#2-1", "manual/09-market-daily.md#5-0"])})
S.append(bite("b_leak", "gTR78ho36j8", JH, JH_ROLE, "새는 곳은 엔비디아가 아니라 그 뒤",
              "황도 같은 그림을 그렸습니다. 마이크 크레이포 의원이 문제는 공급망이냐고 묻자, 이렇게 답했습니다.",
              [("The leakages did not happen", "새는 일은 엔비디아가 칩을 중국으로 보내서 생긴 게 아닙니다."),
               ("It's somewhere down the road", "그 길 아래 어딘가, 저희 고객의 고객의 고객에서 생깁니다.")],
              "from our customer's customer's customer",
              "원리 사슬 바로 뒤 — 사람의 판단을 사슬의 고리(②~④)에 붙임 (§2-1)", "황 본인이 새는 곳을 '고객의 고객의 고객'으로 짚는다는 것을 듣는다"))
S.append({"type": "motionboard", "title": "황이 인정한 것, 그리고 내놓은 해법",
          "label": "청문회 발언: 황 'computers are being smuggled with our chips in it'(스콧 위원장 질의) · 법무부 2026년 3월 3명 기소(코르테스 마스토 의원 인용) · fleet intelligence(황 모두 진술·크레이포 질의)",
          "els": {"c": {"kind": "card", "x": 330, "y": 330, "icon": "building-2", "label": "① 직접 고객", "w": 380},
                  "x": {"kind": "card", "x": 960, "y": 330, "icon": "alert-triangle", "label": "②~④ 칩이 든 컴퓨터 밀수", "value": "황: '일어나고 있다고 믿는다'", "w": 620},
                  "j": {"kind": "text", "x": 960, "y": 520, "text": "법무부, 2026년 3월 3명 기소 (의원 인용)", "size": 36, "color": "red"},
                  "f": {"kind": "card", "x": 960, "y": 730, "icon": "crosshair", "label": "해법: 플릿 인텔리전스", "value": "칩의 신원·위치 확인 — 고객의 고객까지", "w": 760},
                  "n": {"kind": "text", "x": 960, "y": 900, "text": "황: '모두가 받아들이지는 않을 것'", "size": 34, "color": "muted"}},
          "beats": [{"say": "그리고 황은 새는 일 자체는 인정했습니다. 팀 스콧 위원장이 밀수가 일어나고 있다고 믿느냐고 묻자, 안타깝게도 칩이 든 컴퓨터가 밀수되고 있다고 믿는다고 답했습니다. 코르테스 마스토 의원은 올해 3월 법무부가 엔비디아 기술을 중국으로 빼돌린 혐의로 세 명을 기소한 일을 들었습니다.",
                     "do": ["c", "x", "j"], "at": {"x": "밀수되고", "j": "법무부가"}},
                    {"say": "황이 내놓은 해법은 플릿 인텔리전스라는 새 기술입니다. 고객의 고객 손에 있는 칩까지 그 칩이 무엇이고 어디 있는지 확인하는 기술이라고 했습니다. 다만 그는, 모든 고객이 받아들이지는 않을 거라고 덧붙였습니다. 뒤쪽 고리를 보는 눈은, 이제 막 만들어지는 중이라는 뜻입니다.",
                     "do": ["f", "n"], "at": {"f": "플릿", "n": "모든 고객이"}}],
          "decide": D("explain", "motionboard", [("checklist", "인정 → 해법이 같은 사슬 위의 다른 자리라 무대 하나에"),
                                                  ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "발언 → 의문('그럼 새는 걸 막을 수 있나') → 설명: 인정한 것(확인된 기소)과 해법(새 기술)의 한계를 같은 그림에",
                      "뒤쪽 고리는 지금 엔비디아도 다 볼 수 없다는 것을 안다", differs="#6 은 길 전체, 여기는 그 길의 뒤쪽에서 생긴 일과 해법")})

# ================================================================ 승 2 — 메가스피드
S.append(chapter(2, "메가스피드 — 믿음의 근거", "search",
                 "그렇다면 황이 믿은 근거는 무엇이었을까요. 청문회의 질문이 가장 많이 몰린 고객, 싱가포르 회사 메가스피드입니다.", "b_warren"))
S.append(bite("b_warren", "zGDoRuCPgt8", JH, JH_ROLE, "메가스피드는 빼돌리지 않았다고 믿는다",
              "워런 의원은 황이 두 달 전 블룸버그 인터뷰에서 밀수의 증거는 없다, 칩이 깔린 곳을 하나하나 셌다고 한 말을 들며, 그 말이 거짓이었는지, 아니면 지금 숫자로 말하라고 했습니다.",
              [("How many chips did Nvidia sell", "(워런) 엔비디아는 메가스피드에 칩을 몇 개 팔았고, 그중 어떤 게 중국에 깔렸습니까?"),
               ("It was not a lie", "(황) 거짓말이 아니었습니다."),
               ("it is my belief that", "(황) 메가스피드가 칩을 중국으로 빼돌리지 않았다고, 저는 믿습니다.")],
              "diverted chips to China",
              "승 2 의 시작 — 숫자를 물었는데 '믿는다'로 답한 장면을 질문과 답 한 호흡으로", "황의 근거가 숫자가 아니라 '믿음'이라는 것을 듣는다"))
S.append({"type": "checklist", "skin": "dark-doc", "g_skip": True,
          "label": "청문회 발언 기준: 상무부 2024 조사·2025.05 기록 요청(라운즈·코르테스 마스토 의원) · 2025.06 판매 금지·'상자'(황) · 메가스피드 매입 46억 달러 이상(의원 인용, 블룸버그) · 133억 달러: 로이터 2026.12.01 — 계약·보증금·대출이 겹친 금액, 최종 사용자·중국 도착 여부는 기록에 없음",
          "title": "메가스피드 — 날짜 순 기록", "x": 150, "text_w": 880,
          "pics": [{"t": "2024", "kind": "pins", "range": [2024.0, 2027.0], "head": "말과 기록",
                    "ticks": [[2024.0, "2024"], [2025.0, "2025"], [2026.0, "2026"]],
                    "items": [{"t": "2024", "at": 2024.4, "name": "상무부", "say": "조사 시작", "side": "warn"},
                              {"t": "5월", "at": 2025.37, "name": "황", "say": "'증거 없다'", "side": "ok", "w": 220},
                              {"t": "판매 금지", "at": 2025.45, "name": "엔비디아", "say": "판매 금지", "side": "warn", "w": 220},
                              {"t": "133억", "at": 2026.92, "name": "로이터", "say": "133억 기록", "side": "warn", "w": 220}]}],
          "rows": [{"label": "2024년 — 상무부, 메가스피드 조사 시작", "state": "warn", "t": "2024"},
                   {"label": "2025년 5월 — 상무부 기록 요청 · 황 '빼돌림 증거 없다'", "state": "warn", "t": "5월"},
                   {"label": "2025년 6월 — 엔비디아, 판매 금지 (상자를 못 열게 함)", "state": "ok", "t": "판매 금지"},
                   {"label": "2026년 12월 1일 — 로이터: 내부 기록 계약 133억 달러", "state": "warn", "t": "133억"}],
          "beats": [{"say": "날짜 순으로 놓아 보겠습니다. 의원들에 따르면 미국 상무부는 2024년에 이미 메가스피드를 조사하기 시작했습니다.", "upto": 1},
                    {"say": "2025년 5월, 상무부는 엔비디아에 메가스피드와의 거래 기록을 요청했습니다. 같은 달 황은 빼돌림의 증거는 없다고 공개적으로 말했습니다.", "upto": 2},
                    {"say": "그리고 한 달 뒤, 엔비디아는 메가스피드를 판매 금지 목록에 올렸습니다. 황은 청문회에서, 데이터센터에 사람을 보냈는데 한 곳에서 상자를 열어 보지 못하게 했다고 이유를 댔습니다. 다만 그 이유를 안 건 최근이라고 했습니다.", "upto": 3},
                    {"say": "청문회 이틀 전, 로이터는 메가스피드의 내부 기록에 엔비디아 하드웨어 관련 계약이 133억 달러어치 있다고 보도했습니다. 다만 이 금액은 계약과 보증금, 대출이 겹친 숫자이고, 칩이 실제로 중국에 갔는지는 그 기록에도 없습니다. 황은 메가스피드의 계열사들을 언론 보도로 알아 가는 중이라고 했습니다.", "upto": 4}],
          "decide": D("say-vs-do", "checklist", [("bars", "금액 크기가 아니라 날짜와 말의 순서가 핵심"),
                                                 ("motionboard", "말과 기록을 날짜에 꽂는 달력 핀이 '언제 무엇을 알았나'를 보여 줌")],
                      "말 ↔ 행동 날짜 맞대기(03 §0-2) — 체크리스트 오른쪽은 그림 하나(달력 핀, 09 §5-00-1 8)", "'증거 없다'는 말과 조사·판매 금지가 몇 주 사이였다는 것을 잡는다")})

# ================================================================ 승 3 — 장부의 싱가포르
S.append(chapter(3, "장부에 적힌 싱가포르", "file-text",
                 "말 다음은 장부입니다. 엔비디아가 투자자에게 낸 보고서에는 싱가포르가 어떻게 적혀 있을까요.", "doc_k25"))
k25 = BOX["doc_k25"]
S.append(zoom("doc_k25", f"원문: {DOCS['doc_k25'][1]} {DOCS['doc_k25'][0]}",
              [zoom_focus(k25, 0, 0, ko="싱가포르 청구 매출 237억 달러 (2025 회계연도, 전체의 18%)"),
               zoom_focus(k25, 1, 1, ko="고객들이 싱가포르로 청구서를 모을 뿐, 제품은 거의 언제나 다른 곳으로 배송됩니다"),
               zoom_focus(k25, 2, 2, ko="싱가포르로 실제 배송된 것은 2025 회계연도 전체 매출의 2% 미만")],
              [{"say": "작년 2월에 낸 연차 보고서입니다. 지역별 매출 표에서 싱가포르는 237억 달러, 전체 매출의 18% 였습니다."},
               {"say": "회사는 바로 아래 각주에 이렇게 적었습니다. 고객들이 싱가포르로 청구서를 모을 뿐, 제품은 거의 언제나 다른 곳으로 배송된다."},
               {"say": "그리고 싱가포르로 실제 배송된 건 전체 매출의 2% 가 안 된다고 덧붙였습니다."}],
              "승 3 의 증거 — 장부의 '싱가포르'가 청구서 주소라는 것을 회사 문장 그대로", "장부의 싱가포르는 칩의 행선지가 아니라 청구서 주소라는 것을 본다"))
S.append({"type": "bars", "title": "싱가포르로 청구된 매출 — 그리고 실제로 간 곳",
          "label": "엔비디아 10-K (2025.02.26) — 회계연도 1월 말 마감 · 실제 배송 2% 미만 = 전체 1,305억 달러 기준 26억 달러 미만 · 나머지 행선지는 공시에 없음 (가설 계산)",
          "unit": "억 달러", "emph": 2, "skin": "dark-doc",
          "items": [{"label": "2023 회계연도", "value": 23, "text": "23억", "t": "23억"},
                    {"label": "2024 회계연도", "value": 68, "text": "68억", "t": "68억"},
                    {"label": "2025 회계연도", "value": 237, "text": "237억", "t": "237억"}],
          "beats": [{"say": "숫자로 다시 보면, 싱가포르로 청구된 매출은 23억, 68억, 237억 달러로 2년 사이 열 배가 됐습니다. 매코믹 의원은 회사 전체보다 두 배 빠른 속도였다고 짚었습니다."}],
          "decide": D("ratio", "bars", [("compare", "한 지역의 세 해 — 같은 단위라 막대"), ("bignum", "숫자 하나로는 열 배가 안 보임")],
                      "직접 계산(가설) — 청구 237억 vs 실제 배송 26억 미만 → 210억 넘게 행선지가 장부 밖", "장부가 알려 주지 않는 크기를 숫자로 느낀다",
                      ["manual/09-market-daily.md#5-0"])})
q2 = BOX["doc_q2fy26"]
S.append(zoom("doc_q2fy26", f"원문: {DOCS['doc_q2fy26'][1]} {DOCS['doc_q2fy26'][0]}",
              [zoom_focus(q2, 1, 0, ko="싱가포르는 2026 회계연도 2분기 전체 매출의 22%"),
               zoom_focus(q2, 2, 1, ko="싱가포르로 청구된 수출 통제 대상 데이터센터 칩 매출의 99% 넘게는 미국에 본사를 둔 고객의 주문")],
              [{"say": "작년 8월 분기 보고서에서는 싱가포르가 분기 매출의 22% 까지 올라갔습니다."},
               {"say": "회사는 여기에 한 줄을 더했습니다. 싱가포르로 청구된 수출 통제 대상 칩 매출의 99% 넘게는 미국 고객의 주문이었다. 황 쪽 설명을 받치는 가장 구체적인 문장입니다. 다만 이것도 주문한 회사의 국적이지, 칩이 마지막에 어디 있는지는 아닙니다."}],
              "황 쪽을 받치는 근거를 같은 깊이로 — 회사가 직접 쓴 99% 문장과 그 한계", "황 쪽의 가장 강한 근거와 그 한계를 함께 본다"))
q3 = BOX["doc_q3fy26"]
S.append(zoom("doc_q3fy26", f"원문: {DOCS['doc_q3fy26'][1]} {DOCS['doc_q3fy26'][0]}",
              [zoom_focus(q3, 0, 0, ko="고객 본사 위치 기준 지역별 매출 — 싱가포르 줄이 없어짐"),
               zoom_focus(q3, 1, 1, ko="이전에는 고객의 청구지 기준으로 지역 매출을 보고했습니다"),
               zoom_focus(q3, 2, 2, ko="최종 고객과 배송지는 직접 고객의 본사 위치와 다를 수 있습니다")],
              [{"say": "그런데 바로 다음 분기, 작년 11월 보고서부터 표가 바뀝니다. 지역 매출을 청구지가 아니라 고객 본사 위치로 나눴고, 싱가포르 줄이 사라졌습니다."},
               {"say": "각주에는 이전엔 청구지 기준이었다고 적고, 본사 기준이 매출의 지역 모습을 더 잘 보여 준다고 설명했습니다."},
               {"say": "그리고 위에 이 문장이 남았습니다. 최종 고객과 배송지는 본사 위치와 다를 수 있다. 기준은 바뀌었지만, 칩의 마지막 행선지가 장부에 없다는 점은 그대로입니다."}],
              "올소브룩스 질의의 근거가 된 공시 변경을 원문으로 — 의원 주장(숨겼다)과 회사 설명(더 나은 공시)을 판정하지 않고 사실만", "공시 기준이 언제 어떻게 바뀌었는지 문서로 확인한다"))
S.append(bite("b_also", "IH5MEPCBOXY", JH, JH_ROLE, "공시를 바꾼 건 오해를 풀려고",
              "앤절라 올소브룩스 의원은 매출의 22% 를 차지하던 시장을 다음 보고서부터 알리지 않은 건 이상하다며, 투자자에게 중요한 정보가 아니냐고 물었습니다. 황의 답입니다.",
              [("we changed our disclosure", "저희는 바로 그런 오해를 풀려고 공시를 바꿨습니다."),
               ("Singapore is a small", "싱가포르는 작은 도시 국가입니다. 싱가포르가 저희 사업의 20% 일 수는 없습니다.")],
              "our company's business",
              "의원 쪽 의심에 대한 황의 직접 답 — 문서를 본 뒤에 들어야 무엇에 대한 답인지 잡힘", "공시 변경을 두고 황이 어떻게 설명하는지 본인 목소리로 듣는다",
              situation="said"))
S.append({"type": "motionboard", "title": "중간 점검 — 어디까지 맞나",
          "label": "해석 · 💬 가설 · 근거: 10-K(2025.02)·10-Q(2025.08·2025.11) 원문, 청문회 발언",
          "els": {"l": {"kind": "card", "x": 560, "y": 330, "icon": "check", "label": "황 쪽을 받치는 것", "value": "99% 미국 고객 주문 · 상무부보다 먼저 판매 금지", "w": 700},
                  "r": {"kind": "card", "x": 1360, "y": 330, "icon": "alert-triangle", "label": "의원 쪽을 받치는 것", "value": "청구 2년 10배 · 계열사는 보도로 · 추적 체계 없음", "w": 700},
                  "m": {"kind": "text", "x": 960, "y": 640, "text": "둘 다 맞을 수 있다 — 서로 다른 고리를 말하고 있어서", "size": 46},
                  "n": {"kind": "text", "x": 960, "y": 770, "text": "황 = ① 직접 고객 · 의원 = ②~④ 그 뒤", "size": 40}},
          "beats": [{"say": "여기까지를 정리하겠습니다. 황 쪽을 받치는 건, 싱가포르 청구 칩의 99% 넘게가 미국 고객 주문이라는 회사 문장, 그리고 상무부가 명단에 올리지 않은 사이 메가스피드를 먼저 판매 금지했다는 사실입니다. 황은 같은 질의에서, 그 22% 가운데 상당수는 행선지가 미국의 데이터센터라고도 했습니다.",
                     "do": ["l"], "at": {"l": "황 쪽을"}},
                    {"say": "의원 쪽을 받치는 건, 2년 새 열 배가 된 싱가포르 청구, 계열사를 보도로 알아 간다는 답, 그리고 최종 사용자를 아는 체계는 없다는 황 자신의 말입니다.",
                     "do": ["r"], "at": {"r": "의원 쪽을"}},
                    {"say": "두 쪽은 동시에 맞을 수 있습니다. 황은 첫 번째 고리, 직접 고객을 말하고, 의원들은 그 뒤의 고리를 말하고 있기 때문입니다. 그렇다면, 선서가 줄인 위험은 정확히 무엇일까요.",
                     "do": ["m", "n"], "at": {"m": "동시에", "n": "첫 번째 고리"}}],
          "decide": D("explain", "motionboard", [("versus", "versus 는 결이 아니라 여기서 쓰면 '누가 이겼나'로 읽힘 — 둘 다 맞을 수 있다는 게 요점"),
                                                  ("checklist", "두 쪽 근거를 좌우로 나란히 — 목록 하나로는 편이 안 보임")],
                      "승 끝 중간 점검(§5-00 승) — 판의 기울기를 잡게 하고 전으로 넘기는 다리", "두 쪽이 다른 고리를 말한다는 것을 잡는다",
                      ["manual/09-market-daily.md#5-00"])})

# ================================================================ 전(轉) — '믿었다' vs '알았든 몰랐든'
S.append(chapter(4, "'믿었다'와 '몰랐어도'", "scale",
                 "그런데 엔비디아가 작년 연차 보고서에도, 올해 분기 보고서에도 적어 온 문장 가운데, 이 선서와 나란히 놓아야 할 문장이 하나 있습니다.", "doc_q2fy27"))
q27 = BOX["doc_q2fy27"]
S.append(zoom("doc_q2fy27", f"원문: {DOCS['doc_q2fy27'][1]} {DOCS['doc_q2fy27'][0]}",
              [zoom_focus(q27, 0, 0, ko="만약 저희가 미국 수출 통제법을 위반한 것으로 드러나면"),
               zoom_focus(q27, 1, 1, ko="그 위반이 저희가 모르는 사이에 일어났더라도, 여러 처벌을 받을 수 있습니다")],
              [{"say": "올해 8월 분기 보고서의 위험 요인입니다. 만약 저희가 수출 통제법을 위반한 것으로 드러나면,"},
               {"say": "그 위반이 저희가 모르는 사이에 일어났더라도, 여러 처벌을 받을 수 있다. 엔비디아가 스스로 쓴 문장입니다."}],
              "전-1 '그런데' — 앞의 그림(믿음의 범위)을 흔드는 회사 자신의 문장을 증거 화면으로 바로", "처벌 위험의 기준이 '알았나'가 아니라는 것을 회사 문장으로 본다",
              situation="say-vs-do"))
S.append({"type": "motionboard", "title": "갈리는 고리 — '안다'의 범위",
          "label": "해석 · 💬 가설 · 선서: 황 모두 진술(2026.12.03) · 위험 요인: 엔비디아 10-Q(2026.08.26) · 위증은 선서 증언이 사실과 다를 때의 일반적 위험 — 판정 아님",
          "els": {"o": {"kind": "card", "x": 520, "y": 300, "icon": "user", "label": "선서의 기준", "value": "'믿은' 고객 — ① 직접 고객", "w": 700},
                  "p": {"kind": "card", "x": 1400, "y": 300, "icon": "gavel", "label": "처벌·공시의 기준", "value": "'몰랐어도' — 칩이 간 곳", "w": 700},
                  "d": {"kind": "text", "x": 960, "y": 540, "text": "선서가 줄인 것: '알고 팔았다'는 의심 — 대신 그 말에 책임을 짐", "size": 40},
                  "e": {"kind": "text", "x": 960, "y": 660, "text": "그대로인 것: 칩이 실제로 어디로 갔나", "size": 44, "color": "red"},
                  "f": {"kind": "text", "x": 960, "y": 800, "text": "앞으로 나올 기록이 선서와 어긋나면 → 그 자체가 새 위험", "size": 36, "color": "muted"}},
          "beats": [{"say": "두 문장을 나란히 놓겠습니다. 황의 선서는 믿은 고객, 곧 첫 번째 고리에 대한 말입니다. 회사의 위험 요인은, 몰랐더라도 처벌받을 수 있다고 적었습니다.",
                     "do": ["o", "p"], "at": {"o": "황의 선서는", "p": "위험 요인은"}},
                    {"say": "여기서부터는 저희의 해석입니다. 몰랐어도 처벌받을 수 있다면, 위험은 믿음이 아니라 칩이 실제로 어디로 갔느냐에 걸립니다. 선서가 줄인 것은 알면서 팔았다는 의심 쪽입니다. 거짓이면 위증 책임을 지는 자리에서 한 말이고, 이번 청문회에서도 엔비디아가 직접 빼돌렸다는 증거는 나오지 않았기 때문입니다.",
                     "do": ["d"], "at": {"d": "줄인 위험은"}},
                    {"say": "하지만 칩이 실제로 어디로 갔느냐는 그대로입니다. 그리고 선서한 말은 뒤에 나올 기록, 하원 녹취와 상무부 기록, 다음 분기 보고서와 어긋나면, 그 자체가 새로운 위험이 됩니다.",
                     "do": ["e", "f"], "at": {"e": "그대로", "f": "어긋나면"}}],
          "decide": D("explain", "motionboard", [("versus", "의견 대결이 아니라 같은 회사의 두 기준 — versus 는 사람의 판단 맞대기에"),
                                                  ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "전-3 갈리는 고리 한 장면 — 사슬의 ①과 ②~④가 선서의 기준과 처벌의 기준으로 갈림", "선서가 줄인 것과 남긴 것을 구분한다",
                      ["manual/09-market-daily.md#5-00"])})

# ================================================================ 결(結)
S.append(chapter(5, "답 — 그리고 무엇이 판가름하나", "flag",
                 "처음 질문으로 돌아가겠습니다. 선서한 그 말로, 엔비디아의 조사 위험은 줄었을까요.", "b_ricketts"))
S.append(bite("b_ricketts", "gGH5KPjhCKo", PR, PR_ROLE, "이사회를 불러 무엇을 알았는지 들어야",
              "의원들은 말 대신 기록을 요구했습니다. 피트 리케츠 의원은 위원장에게 이렇게 제안했습니다.",
              [("Mr. Chair, I suggest", "위원장님, 이사회 이사들에게 소환장을 보내 불러야 한다고 제안합니다."),
               ("to find out exactly", "이 일에 대해 그들이 정확히 무슨 말을 했는지, 무엇을 보고받았는지 확인하고,"),
               ("and get the truth", "이 일의 진실을 알아내야 합니다.")],
              "this matter",
              "결 앞 — 의원 쪽의 다음 행동(기록 요구)을 본인 목소리로, 공식 채널 원본", "의회가 다음에 무엇을 하려는지 듣는다", situation="said"))
S.append({"type": "motionboard", "title": "답 — 반은 줄었고, 반은 그대로",
          "label": "답은 이 채널의 해석 · 위원장 스콧 '소환장에 반대하지 않는다, 시기는 검토'(청문회) · 투자 권유가 아닙니다",
          "els": {"c": {"kind": "card", "x": 960, "y": 290, "icon": "check", "label": "'알고 팔았나' — 황이 선서로 책임을 짐", "w": 820},
                  "y": {"kind": "card", "x": 500, "y": 560, "icon": "trending-down", "label": "다음 기록이 선서와 맞으면", "value": "의심이 줄어드는 쪽", "w": 640},
                  "n": {"kind": "card", "x": 1420, "y": 560, "icon": "trending-up", "label": "어긋나면", "value": "조사에 위증 문제까지", "w": 640},
                  "a1": {"kind": "arrow", "from": "c", "to": "y"}, "a2": {"kind": "arrow", "from": "c", "to": "n"},
                  "e": {"kind": "text", "x": 960, "y": 800, "text": "'칩이 어디로 갔나' — 다음 분기 보고서가 먼저 답한다", "size": 40}},
          "beats": [{"say": "저희의 답은 이렇습니다. 조사 위험은 반만 줄었습니다. 알고 팔았느냐에 대해서는 황이 선서로 자기 이름을 걸었고, 그만큼은 줄었습니다.",
                     "do": ["c"], "at": {"c": "선서로"}},
                    {"say": "앞으로 나올 기록이 그 말과 맞으면 의심은 더 줄어드는 쪽으로 갑니다. 기록이 어긋나면, 조사는 수출 통제에 더해 선서한 말의 문제까지 커집니다. 의회는 이사회 소환장에 반대하지 않는다고 했고, 시기만 검토하겠다고 했습니다.",
                     "do": ["a1", "y", "a2", "n"], "at": {"y": "맞으면", "n": "어긋나면"}},
                    {"say": "그리고 칩이 결국 어디로 갔느냐는, 오늘의 말이 아니라 다음 장부가 먼저 답합니다.",
                     "do": ["e"], "at": {"e": "다음 장부"}}],
          "decide": D("conclusion", "motionboard", [("checklist", "답은 조건 두 갈래 — 목록보다 갈래 그림"),
                                                     ("versus", "누가 이기나가 아니라 기록에 따라 어느 쪽으로 가나")],
                      "결-1·결-2 처음 질문에 같은 말로 조건부 답 (§5-00 결)", "질문의 답이 '반은 줄고 반은 그대로'라는 것과 갈림길을 잡는다",
                      ["manual/09-market-daily.md#5-00"], differs="#4 는 질문과 결론 예고, 여기는 그 결론을 조건 두 갈래로 닫는 답")})
S.append({"type": "checklist", "skin": "dark-doc", "g_skip": True,
          "label": "3분기 10-Q: 분기 말 2026.10.25 + 40일 = 미국 12.04 기한, 한국 12.04 오전 EDGAR 기준 아직 제출 전 · 늦어진 이유(조사 관련 위험 요인 검토)는 UBS 노트 보도, 회사 확인 없음 · 동남아 매출 회계: 스콧 위원장 요구에 황 '제공하겠다' · 서면 질의 12.10 정오 마감, 답은 30일 안 · 러트닉 12.17(안 나오면 소환장, 위원회 구두 의결)",
          "title": "판가름 — 다음 기록 넷", "x": 150, "text_w": 880,
          "pics": [{"t": "10-Q", "kind": "pins", "range": [0.0, 42.0], "head": "12월 (미국 날짜)",
                    "ticks": [[4.0, "12.4"], [17.0, "12.17"], [38.0, "1월 초"]],
                    "items": [{"t": "10-Q", "at": 4.0, "name": "10-Q", "say": "위험 요인·지역 표", "side": "warn", "pos": "up", "w": 230},
                              {"t": "동남아", "at": 10.0, "name": "동남아 회계", "say": "날짜 미정", "side": "ok", "pos": "down", "w": 220},
                              {"t": "러트닉", "at": 17.0, "name": "상무장관", "say": "청문회", "side": "warn", "pos": "up", "w": 220},
                              {"t": "서면", "at": 38.0, "name": "황 서면 답", "say": "30일 안", "side": "ok", "pos": "down", "w": 220}]}],
          "rows": [{"label": "엔비디아 3분기 10-Q — 조사 관련 위험 요인, 지역 매출 표 (기한 미국 12.4)", "state": "date", "t": "10-Q"},
                   {"label": "싱가포르·말레이시아·동남아 매출과 출하 전체 회계 (스콧 위원장 요구, 날짜 미정)", "state": "date", "t": "동남아"},
                   {"label": "러트닉 상무장관 청문회 — 상무부 쪽 기록 (미국 12.17)", "state": "date", "t": "러트닉"},
                   {"label": "황의 서면 답 — 서면 질의 12.10 마감, 30일 안", "state": "date", "t": "서면"}],
          "beats": [{"say": "가장 먼저 답을 줄 기록은 엔비디아의 3분기 분기 보고서, 10-Q 입니다. 기한은 미국 시간 12월 4일이고, 한국 시간 4일 오전까지는 아직 제출되지 않았습니다. 늦어진 이유가 황에 대한 내부 조사와 관련된 위험 요인을 더할지 검토하느라는 보도가 있었지만, 회사가 확인한 설명은 아닙니다. 볼 것은 위험 요인 문구와 지역 매출 표입니다.", "upto": 1},
                    {"say": "둘째, 스콧 위원장이 요구한 싱가포르와 말레이시아, 동남아 매출과 출하의 전체 회계입니다. 황은 제공하겠다고 답했습니다. 칩이 어디로 갔느냐에 가장 가까운 자료입니다.", "upto": 2},
                    {"say": "셋째, 12월 17일 러트닉 상무장관 청문회. 위원회는 그가 나오지 않으면 소환장을 내기로 의결했습니다. 넷째, 황이 30일 안에 내야 하는 서면 답입니다.", "upto": 4}],
          "decide": D("point", "checklist", [("bars", "아직 나오지 않은 숫자 — 크기로 세울 수 없음"),
                                             ("motionboard", "날짜가 핵심 — 달력 핀 그림 하나가 순서를 보여 줌")],
                      "결-3 판가름 날짜·문서 (§5-00 결) — 체크리스트 오른쪽은 그림 하나(달력 핀)", "다음 몇 주 동안 무엇이 답을 내놓는지 안다")})
S.append({"type": "checklist", "skin": "dark-doc", "g_skip": True, "insight": True,
          "label": "틀리는 경우는 이 채널의 해석 · 엔비디아를 가진 투자자 기준 · 청문회 날 엔비디아 -0.76%(국내 마감 보도), 같은 날 필라델피아 반도체 지수 +3.90% · 투자 권유가 아닙니다",
          "title": "이 답이 틀릴 수 있는 곳, 그리고 내 계좌", "x": 150, "text_w": 880,
          "pics": [{"t": "더 자세히", "kind": "cond", "tone": "warn", "if": ["file-text", "새 장부가 행선지를 더 밝히면"], "then": ["scale", "어느 쪽이든 판이 기운다"],
                    "note": "지금은 청구지·본사만"}],
          "rows": [{"label": "10-Q 가 지역·고객을 더 자세히 밝히고 99% 가 다시 확인되면 — 의원 쪽 의심이 약해짐", "state": "ok", "t": "더 자세히"},
                   {"label": "하원 녹취·상무부 기록이 선서와 어긋나면 — 위험이 커짐", "state": "warn", "t": "하원"},
                   {"label": "내 엔비디아 계좌: 하루 주가보다 10-Q 위험 요인 문구", "state": "ok", "t": "엔비디아를"}],
          "beats": [{"say": "이 답이 틀릴 수 있는 곳도 적어 두겠습니다. 새 분기 보고서가 지역과 고객을 더 자세히 밝히고, 미국 고객 주문이 99% 라는 설명이 다시 확인되면, 의원 쪽 의심은 생각보다 빨리 약해질 수 있습니다.", "upto": 1},
                    {"say": "반대로, 공개될 하원 녹취나 상무부 기록이 선서와 어긋나면, 위험은 이 영상의 정리보다 커집니다.", "upto": 2},
                    {"say": "엔비디아를 가진 분이라면, 청문회 날 0.76% 내린 주가보다 볼 것은 따로 있습니다. 다음 분기 보고서의 위험 요인 문구에 조사 이야기가 어떻게 들어가는지, 그리고 지역 매출 표가 칩의 행선지를 얼마나 더 보여 주는지입니다.", "upto": 3}],
          "decide": D("point", "checklist", [("versus", "갈래가 셋 — 좌우 맞대기로 못 담음"),
                                             ("motionboard", "만약 → 그러면 한 칸 그림 + 목록이 조건을 나눠 보여 줌")],
                      "결-4 우리 답의 약점(§5-0-1 만약에 검수) 양쪽 방향 + 계좌 고리(DEEP_WATCH korea_tie — 엔비디아 직접 보유, HBM 은 청문회에 언급 없어 잇지 않음)",
                      "이 답이 어디서 틀릴 수 있는지, 내 계좌에서 무엇을 보면 되는지 안다", differs="바로 앞은 다가올 기록의 날짜, 여기는 그 기록이 어느 쪽으로 나올 때의 조건")})
S.append({"type": "outro", "title": "조사 위험은 반만 줄었다 — '알고 팔았나'는 선서로, '어디로 갔나'는 다음 장부가", "sub": "출처는 설명란에 · 투자 권유가 아닙니다",
          "beats": [{"say": "젠슨 황은 선서하고, 빼돌린다고 믿은 고객에게는 팔지 않았다고 했습니다. 그 말은 첫 번째 고리, 직접 고객에 대한 답입니다."},
                    {"say": "조사 위험은, 알고 팔았느냐 쪽만 줄었습니다. 칩이 결국 어디로 갔느냐는, 아직 기록으로 답이 나오지 않았습니다. 그 답은 오늘의 말이 아니라, 다음 장부가 먼저 내놓을 겁니다."}]})

CALC = {"type": "motionboard", "title": "계산 — 청구된 237억, 실제로 싱가포르에 간 것",
        "label": "가설 계산 · 엔비디아 10-K (2025.02.26): 2025 회계연도 전체 매출 1,304.97억 달러, 싱가포르 청구 236.84억 달러, '싱가포르로 배송은 전체의 2% 미만' · 나머지 행선지는 공시에 없음",
        "els": {"a": {"kind": "card", "x": 480, "y": 330, "icon": "file-text", "label": "싱가포르로 청구", "value": "237억 달러", "w": 560},
                "b": {"kind": "card", "x": 1440, "y": 330, "icon": "map-pin", "label": "싱가포르로 실제 배송", "value": "26억 달러 미만 (전체의 2%)", "w": 600},
                "m": {"kind": "text", "x": 960, "y": 330, "text": "−", "size": 90},
                "r": {"kind": "card", "x": 960, "y": 620, "icon": "alert-triangle", "label": "다른 곳으로 간 것 — 적어도", "value": "210억 달러", "w": 640},
                "q": {"kind": "text", "x": 960, "y": 850, "text": "어디로? — 이 보고서에는 적혀 있지 않다", "size": 44, "color": "red"}},
        "beats": [{"say": "여기서부터는 저희의 계산입니다. 싱가포르로 청구된 돈은 237억 달러. 2025 회계연도 전체 매출 1,305억 달러의 2% 는 26억 달러입니다.",
                   "do": ["a", "m", "b"], "at": {"a": "237억", "b": "26억"}},
                  {"say": "그러니 싱가포르로 청구된 237억 달러 가운데 적어도 210억 달러어치는 다른 곳으로 갔습니다. 그곳이 어디인지는, 이 보고서에 적혀 있지 않습니다.",
                   "do": ["r", "q"], "at": {"r": "210억", "q": "어디인지"}}],
        "decide": D("ratio", "motionboard", [("bars", "막대는 바로 앞 #14 에서 크기를 보였음 — 여기는 빼기(청구 − 배송)의 식"),
                                           ("bignum", "숫자 하나로는 '청구 vs 배송'의 차이가 안 보임 (11-26 사용자: 큰 숫자 대신)"),
                                           ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자) — 빼기 식을 카드로")],
                    "직접 계산(가설) — 말로만 하던 빼기를 화면이 따라 연기 (12-04 프레임 검수: #14 둘째 박자에 화면이 멈춤)",
                    "장부의 싱가포르 가운데 적어도 210억 달러의 행선지가 장부 밖이라는 것을 식으로 본다", ["manual/09-market-daily.md#5-0"],
                    differs="#14 는 세 해의 크기(같은 단위 막대), 여기는 한 해 안의 빼기(청구 − 배송) — 같은 '비율' 상황이라도 보여 줄 것이 식")}
# ---------------------------------------------------------------- id·장·cuts
ch = 0
for i, s in enumerate(S, 1):
    if s["type"] == "chapter":
        ch = int(s["num"])
    s["id"] = i
    s["chapter"] = ch
    if "_cut" in s:
        CUTS[str(i)] = s.pop("_cut")

# 새 장면은 빈 번호로 끼움 (장면 번호를 밀지 않음 — 바뀐 장면만 렌더, market-analysis-video 스킬 §4)
CALC.update({"id": len(S) + 1, "chapter": 3})
S.insert(next(i for i, s_ in enumerate(S) if s_["type"] == "bars") + 1, CALC)


# edit-plan 추천과 다른 장면 — 버린 이유 (decisions.py: 1순위를 over 에)
REC_WHY = {28: ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자) — 빼기 식을 카드로"),
           1: ("kb", "지식 카드가 아니라 선서한 문장을 본인 목소리로 — 이 편의 출발점(09 §5-00 기-1)"),
           2: ("cutaway3d", "물리 구조가 아니라 본인 발언 — 원본이 주인공 (템플릿 §2 '쓰지 않는다: 사람의 판단·주장')"),
           3: ("motionboard", "같은 사람의 두 문장이 부딪히는 게 핵심 — 설명 무대는 #6 에서 원리를 세울 때"),
           4: ("map_causal", "인과 지도는 #6 사슬에서 — 여기는 질문 한 줄과 답의 모양 두 칸"),
           7: ("motionboard", "새는 곳을 황 본인 목소리로 — 무대는 바로 앞 #6"),
           8: ("bite", "인정 발언(스콧 질의)·기소(의원 인용)는 방송사 원본 합계 60초 기준(09 §3-5) 안에 못 넣어 무대에 인용으로"),
           11: ("kb", "용어 카드가 아니라 날짜에 꽂는 말과 기록 — 달력 핀"),
           15: ("bars", "막대로 줄이면 '회사가 이렇게 썼다'는 문장이 사라짐 — 크기는 #14 막대에서"),
           16: ("bars", "기준이 바뀐 사실은 문장 — 막대로 못 보임"),
           17: ("bars", "황의 설명은 숫자가 아니라 말 — 원본"),
           18: ("card_type", "카드 한 장이 아니라 양쪽 근거를 좌우로 같은 무게"),
           20: ("bars", "숫자가 아니라 위험 요인 문장 — 원문 확대"),
           21: ("bars", "숫자가 아니라 두 기준의 맞대기"),
           24: ("journey", "장소 이동이 아니라 조건 두 갈래"),
           26: ("bars", "아직 나오지 않은 기록의 조건 — 크기로 세울 수 없음")}
_ep = P / "02_script/edit_plan.json"
if _ep.exists():
    _plan = json.loads(_ep.read_text(encoding="utf-8"))["scenes"]
    _recs = {S[i]["id"]: (sc_.get("recommended_scenes") or []) for i, sc_ in enumerate(_plan) if i < len(S) and sc_.get("type") == S[i]["type"]}
    for s_ in S:
        dc_, rec_ = s_.get("decide"), _recs.get(s_["id"]) or []
        if dc_ and rec_ and s_["type"] not in rec_ and rec_[0] not in [o["id"] for o in dc_["over"]]:
            assert s_["id"] in REC_WHY and REC_WHY[s_["id"]][0] == rec_[0], (s_["id"], rec_[0])
            dc_["over"].append({"id": rec_[0], "why_not": REC_WHY[s_["id"]][1]})
    # check 는 추천을 '목록 위치'로 맞춤 — 빈 번호로 끼운 #28 뒤 장면은 한 칸 밀린 추천을 받음 → 그 추천도 버린 이유를 적음
    GEN = {"bars": "숫자 크기가 아니라 말·문장·조건이 중심 — 막대로 세울 값이 없음",
           "card_type": "글 카드 한 장이 아니라 원본 목소리·좌우 근거로",
           "journey": "장소 이동 이야기가 아님 — 날짜·조건",
           "kinetic": "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)",
           "bignum": "큰 숫자 대신 실제 자료·식 (11-26 사용자)",
           "versus": "두 의견 맞대기가 아니라 한쪽의 말·문서",
           "kb": "용어 카드가 아니라 사람의 말·문서",
           "motionboard": "설명 무대보다 원본·원문이 근거로 먼저"}
    _by_no = {sc_.get("scene"): (sc_.get("recommended_scenes") or []) for sc_ in _plan}
    for s_ in S:
        rec_ = _by_no.get(s_["id"]) or []
        dc_ = s_.get("decide")
        if dc_ and rec_ and s_["type"] not in rec_ and rec_[0] not in [o["id"] for o in dc_["over"]] and rec_[0] in GEN:
            dc_["over"].append({"id": rec_[0], "why_not": GEN[rec_[0]]})

for k, f in FOOT.items():
    out = FD / f["file"]
    if not out.exists():
        vf = "scale=-2:min(1080\\,ih)" + ("," + f["_vf"] if f.get("_vf") else "")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{f['_a']:.2f}", "-i", str(SRC / f"{f['_vid']}.mp4"), "-t", f"{f['_b'] - f['_a']:.2f}",
                        "-vf", vf, "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-c:a", "aac", "-b:a", "160k",
                        "-movflags", "+faststart", str(out)], check=True)
footage = {k: {x: y for x, y in f.items() if not x.startswith("_")} for k, f in FOOT.items()}
for k, (url, title, date) in DOCS.items():
    footage[k] = {"file": f"{k}.mp4", "url": url, "who": "엔비디아", "credit": "엔비디아 SEC 제출 문서 원문 화면 (EDGAR) · 인용",
                  "license": "인용 · 공개 공시 일부", "rights": "quote", "cover": False, "title": title, "date": date}

TITLE = "젠슨 황 \"빼돌린다고 믿은 고객엔 팔지 않았다\" — 선서한 그 말로, 조사 위험은 줄었나"
brief = {
    "brand": "market", "line": "ch-market-daily", "series": "이어 읽는 시장",
    "depth": "원본형 심층 — 상원 청문회 선서 증언을 문답 단위로 해부 + 말과 장부(10-K·10-Q) 맞대기 · 11/24 복귀 편의 '남은 조사' 심화",
    "hub_event": {"name": "젠슨 황, 상원 은행위원회 공개 청문회 단독 증인 선서 증언 (수출 통제 감독)", "keyword": "젠슨 황 청문회 · 엔비디아 · 메가스피드 · 싱가포르 매출 · 수출 통제",
                  "date": "2026-12-03 10:00 ET (한국 12-04 00:00)", "move": "엔비디아 -0.76% (필라델피아 반도체 +3.90% 날, 국내 마감 보도)",
                  "source": "https://www.youtube.com/watch?v=d-jQsrSTNhY"},
    "desire": "엔비디아를 가진 사람으로서, 청문회가 끝난 지금 조사 위험이 줄었는지 커졌는지, 무엇을 보면 되는지 알고 싶다",
    "trigger": "황 상원 공개 청문회 선서 증언 (한국 12/4 0시) · 3분기 10-Q 기한 미국 12/4",
    "why_now": "핫 키워드: 젠슨 황 청문회(12/3 현지, 국내외 주요 매체 제목) · 원본 공개 +72시간 안 · 우리 채널 11/24 '조사는 그대로' 편의 이어 받기",
    "viewer_question": "젠슨 황이 선서하고 '빼돌린 고객엔 팔지 않았다'고 했다 — 그럼 엔비디아 조사 위험은 줄었나",
    "question_type": "판단", "mood": ["의심", "궁금"],
    "topic": "황의 선서('believed')는 직접 고객에 대한 말이고, 회사 10-Q 위험 요인은 '알지 못한 위반도 처벌'이며, 장부의 싱가포르는 청구서 주소일 뿐 행선지가 아니다 → 선서는 '고의' 의심을 줄였지만 '행선지' 물음은 다음 장부가 답한다",
    "known": ["젠슨 황이 청문회에서 사생활·스파이 의혹 질문을 받았다", "칩이 밀수되고 있다고 인정했다", "엔비디아 주가가 약세였다"],
    "new_angle": "선서의 'believed' 한 단어와 회사 10-Q 의 'even if … without our knowledge' 의 거리 — 그리고 싱가포르 청구 237억 달러 중 210억 달러 넘게의 행선지는 장부에 없다는 것(10-K 의 '배송 2% 미만')",
    "our_angle": "원본 발언(황 셋·워런·리케츠·크레이포·올소브룩스) → 칩이 손을 바꾸는 사슬(원리) → 메가스피드 날짜표 → 10-K·10-Q 원문 확대·직접 계산 → 전: 위험 요인 문장 → 조건부 답 → 판가름 넷",
    "korea_tie": "엔비디아를 직접 든 국내 계좌 — 하루 주가보다 3분기 10-Q 의 위험 요인 문구·지역 표 (HBM 은 청문회 언급 없어 잇지 않음)",
    "driver": {"type": "인물", "why": "이름 있는 CEO 의 첫 공개 선서 증언(공식 원본) + 의원 공식 채널 + 회사 SEC 공시 원문", "angle": "문답 해부 + 말과 장부 맞대기 + 직접 계산"},
    "score": {"desire": 3, "clarity": 3, "timeliness": 3, "demand": 3, "visuals": 3, "angle": 3},
    "demand_evidence": [{"kind": "news", "detail": "청문회 생중계·요약이 국내외 주요 매체·유튜브 방송사 채널에 다수(AP·CNBC·WSJ·CNN·PBS, 12/3)", "url": "https://www.youtube.com/watch?v=d-jQsrSTNhY"},
                        {"kind": "channel", "detail": "우리 채널 11/24 '돌아온 젠슨, 남은 조사' 편의 이어 받기", "url": ""}],
    "visual_sources": ["C-SPAN 모두 진술", "매코믹·워런·리케츠 의원 공식 채널", "PBS NewsHour 크레이포·올소브룩스 질의", "엔비디아 10-K·10-Q 원문(EDGAR)"],
    "candidates": [{"topic": "황 청문회 선서 (선택)", "why": "클라우드 판단 06:55 '만듦', PC 에서 원본 확인"},
                   {"topic": "코스피 6일 연속 상승 사건형", "why_not": "이름 있는 사람의 원본 없음"}],
    "audience": "엔비디아를 직접 가진 한국 개인 투자자, 미국 AI 반도체를 보는 사람",
}
(P / "01_research/topic_brief.json").write_text(json.dumps(brief, ensure_ascii=False, indent=1), encoding="utf-8")

H = {
    "asof": "2026년 12월 4일",
    "opinion_tag": False,
    "title": TITLE,
    "brand": "market",
    "zoom": "off",
    "core_message": "젠슨 황은 12/3(미국) 상원 청문회에서 선서하고 '빼돌린다고 믿은 고객에게는 팔지 않았다'고 했지만, 같은 질의에서 '최종 사용자를 아는 체계는 없다'고 했다. 그의 말은 칩이 손을 바꾸는 길의 첫 고리(직접 고객)에 대한 것이고, 엔비디아 10-K 는 싱가포르 청구 237억 달러 가운데 싱가포르로 실제 배송된 건 전체 매출의 2% 미만이라고 적었으며, 10-Q 위험 요인은 '모르는 사이의 위반도 처벌받을 수 있다'고 쓴다. 그래서 선서는 '알고 팔았다'는 의심을 줄였지만(그 말에 책임을 짐) '칩이 어디로 갔나'는 그대로이고, 그 답은 3분기 10-Q(기한 미국 12/4)·동남아 매출 회계·12/17 러트닉 청문회가 먼저 내놓는다(이 채널의 해석).",
    "question": "젠슨 황의 선서 '빼돌린다고 믿은 고객엔 팔지 않았다' — 그 말로 엔비디아의 조사 위험은 줄었나?",
    "logic": [
        "기: 황 모두 진술 선서(원본) → '큰 확신 — 고객을 안다'(원본) → '최종 사용자를 아는 체계는 없다'(원본) → 질문 + 11/24 편 이어 받기 + 결론 먼저",
        "승1) 원리: 칩이 손을 바꾸는 사슬(직접 고객 → 서버 → 데이터센터·클라우드 → 최종 사용자) → 황 '고객의 고객의 고객'(원본) → 인정한 밀수·법무부 기소·플릿 인텔리전스",
        "승2) 메가스피드: 워런 '몇 개 팔았나' → 황 '거짓 아니다, 믿는다'(원본) → 날짜표(2024 조사·2025.05 '증거 없다'·2025.06 판매 금지·로이터 133억)",
        "승3) 장부: 10-K 싱가포르 237억·'청구서만, 배송은 2% 미만'(원문) → 계산 210억+ 행선지 장부 밖 → 10-Q 22%·'99% 미국 고객'(원문) → 10-Q 본사 기준 변경(원문) → 황 '오해를 풀려고'(원본) → 중간 점검",
        "전) 10-Q 위험 요인 '모르는 사이의 위반도'(원문) → 갈리는 고리: 선서의 기준(믿음·①) vs 처벌의 기준(몰랐어도·행선지)",
        "결) 리케츠 '이사회 소환'(원본) → 답(반은 줄고 반은 그대로, 조건 두 갈래) → 판가름 넷(10-Q·동남아 회계·러트닉·서면 답) → 틀리는 경우·내 계좌 → 답 한 줄"],
    "compare_to": [
        {"value": "싱가포르 청구 매출 237억 달러 (2025 회계연도)", "to": "2년 전 23억 달러 — 열 배"},
        {"value": "싱가포르로 실제 배송 2% 미만 (26억 달러 미만)", "to": "청구 237억 달러 — 210억 달러 넘게 다른 곳으로"},
        {"value": "싱가포르 청구 22% (2026 회계연도 2분기)", "to": "다음 분기부터 본사 기준으로 바꿔 싱가포르 줄 없음"},
        {"value": "청문회 날 엔비디아 -0.76%", "to": "필라델피아 반도체 지수 +3.90%"}],
    "analogies": [
        {"a": "칩이 손을 바꾸는 길", "b": "택배의 '보내는 사람·받는 사람'만 아는 판매자 — 받은 사람이 다시 누구에게 넘겼는지는 모름"},
        {"a": "장부의 싱가포르", "b": "청구서를 받는 주소 — 물건이 놓인 곳이 아님"}],
    "past_cases": [
        {"case": "법무부 2026년 3월 — 엔비디아 기술을 중국으로 빼돌린 혐의 3명 기소 (청문회에서 의원 인용)", "lesson": "회사 밖 뒤쪽 고리의 누수는 이미 기소된 사실"},
        {"case": "엔비디아 2025년 11월 공시 기준 변경 — 청구지 → 본사 위치", "lesson": "같은 매출도 기준에 따라 '싱가포르'가 보였다 사라짐"}],
    "glossary": [
        {"term": "수출 통제", "plain": "미국 정부가 첨단 AI 칩 같은 물건을 특정 나라에 허가 없이 팔지 못하게 막는 규칙"},
        {"term": "빼돌림 (diversion)", "plain": "허가된 곳에 판 물건이 중간에서 금지된 곳으로 넘어가는 일"},
        {"term": "선서 증언", "plain": "거짓이면 처벌받는다는 조건으로 의회에서 하는 진술"},
        {"term": "10-K · 10-Q", "plain": "미국 상장사가 SEC 에 내는 연차 보고서 · 분기 보고서"},
        {"term": "청구지", "plain": "청구서(인보이스)를 받는 곳 — 물건이 실제로 가는 곳과 다를 수 있음"},
        {"term": "위험 요인", "plain": "보고서에 회사가 스스로 적는 '이런 일이 생기면 사업이 다칠 수 있다'는 목록"},
        {"term": "플릿 인텔리전스", "plain": "엔비디아가 밝힌 새 기술 — 고객의 고객 손에 있는 칩까지 신원과 위치를 확인"}],
    "package": {
        "title": TITLE,
        "title_options": [
            TITLE,
            "젠슨 황 \"최종 사용자를 아는 체계는 없다\" — 선서 증언과 엔비디아 장부의 싱가포르 237억 달러",
            "엔비디아 청문회, 진짜 봐야 할 한 문장 — '모르는 사이의 위반도 처벌' (10-Q)"],
        "title_why": ["이름 + 따옴표 발언(원본 그대로, 모두 진술) + 영상의 질문 (09 §5-00·docs/63 1번)",
                      "같은 사람의 맞서는 말 + 장부 숫자", "주어 + 전(轉)의 회사 문장"],
        "thumb_test": ["A", "B", "C"],
        "tags": ["젠슨 황", "엔비디아", "젠슨 황 청문회", "상원 청문회", "엔비디아 청문회", "메가스피드", "수출 통제", "칩 밀수",
                 "싱가포르 매출", "엔비디아 10-Q", "엘리자베스 워런", "AI 반도체", "엔비디아 주가", "미국 주식", "서학개미", "블랙웰", "엔비디아 조사"],
        "hashtags": ["엔비디아", "젠슨황", "청문회"],
        "thumbnails": [{"id": k, "name": n, "layout": "composite", "file": f"05_edit/thumbnail_{k}.png", "why": [w], **ex} for k, n, w, ex in (
            ("A", "인물 — 황 + '믿은 고객엔 안 팔았다'", "당사자 얼굴 + 주어 + 선서한 말 (제목 1번과 같은 말)",
             {"person": {"name": "젠슨 황", "role": "엔비디아 CEO"}, "top": "젠슨 황 선서", "lines": ["\"믿은 고객엔", "안 팔았다\""]}),
            ("B", "인물 — 황 + '체계는 없다'", "같은 사람의 맞서는 말",
             {"person": {"name": "젠슨 황", "role": "엔비디아 CEO"}, "top": "젠슨 황", "lines": ["\"최종 사용자 아는", "체계는 없다\""]}),
            ("C", "인물 — 황 + 싱가포르 237억", "장부 숫자 하나",
             {"person": {"name": "젠슨 황", "role": "엔비디아 CEO"}, "top": "엔비디아 장부", "lines": ["싱가포르 237억 달러", "어디로 갔나"]}))],
        "thumb_pick": "A",
        "thumb_pick_why": "제목 1번(황 + 따옴표 선서)과 같은 사람·같은 말 — 썸네일은 한 사람 판(12-03 사용자 메모리)",
        "thumb_note": "확정 스타일(Noto Sans KR Black·외곽선 없음·주어+주장 두 줄)"},
    "scenes": S,
    "footage": footage,
    "direction": {
        "pick": "hybrid-causal — 원본 발언(의원 공식 채널·C-SPAN·PBS) 중심, 원리는 칩이 손을 바꾸는 사슬 무대, 증거는 SEC 원문 확대(zoom_focus), 사진 장 표지, dark-doc",
        "over": [{"id": "docu", "why_not": "레퍼런스 형식을 먼저 고른 다큐 판은 기각(v127) — 이 편은 선서한 말과 장부가 주인공"},
                 {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                 {"id": "cutaway3d", "why_not": "물리 구조가 아니라 '누가 어디까지 보나'의 사슬 — 맞는 3D 세트 없음, 템플릿 §2 '쓰지 않는다: 사람의 판단·주장'"}],
        "vocabulary": ["bite", "chapter", "motionboard", "zoomshot", "bars", "checklist", "outro"],
        "refs": ["manual/templates/market-analysis.md", "manual/09-market-daily.md#5-00", "manual/09-market-daily.md#5-00-1", "recipe:hybrid-causal"],
        "why": "질문이 '선서로 위험이 줄었나'라서 말(원본 발언)과 장부(SEC 원문)를 같은 사슬 위에 놓고, 전에서 회사 자신의 위험 요인 문장으로 두 기준을 갈라야 한다",
        "intent": "시청자는 선서가 '직접 고객'에 대한 말이라는 것, 장부의 싱가포르는 청구서 주소라는 것, 그리고 판가름할 다음 기록 넷을 들고 간다"},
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
