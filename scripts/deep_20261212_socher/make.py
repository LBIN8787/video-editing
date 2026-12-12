# 심층 2026-12-12 — 소처(Recursive CEO) "3~4년 뒤면 엔비디아도 100배 빨라진다" · 빠르다는 칩, 고객이 사는 날에도 더 빠를까 (인사이트형)
# python scripts/deep_20261212_socher/make.py  → topic_brief.json · hybrid.json · cuts.json · narration.txt · 발언 구간 mp4
# 틀: manual/templates/market-analysis.md · 구성은 기승전결 · 원문 화면(zoomshot)은 쓰지 않음(발언 원본이 있음)
# 근거: 01_research/factsheet.md · 받아쓰기는 04_assets/footage/_src (faster-whisper small.en 전체 + medium.en 발언 구간, 단어 시각)
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ytflow.stages import hybrid  # noqa: E402,F401  (공용 함수 순서 — 템플릿 §0)

P = ROOT / "projects" / "20261212-market-deep-socher-chip-launch"
FD = P / "04_assets/footage"
SRC = FD / "_src"
OP = "의견이며 사실이 아닙니다"
VID = "YjTriVKrMnI"
CREDIT = "20VC with Harry Stebbings 공식 채널 (YouTube) · 2026.12.05 공개(현지) · 진행: 해리 스테빙스"
VTITLE = "How I lost BILLIONS missing out on Cursor & why new chip companies are UNINVESTABLE | Recursive CEO"
WHO, ROLE = "리처드 소처", "Recursive CEO · 유닷컴 공동창업자"
VF = "scale=1664:936,pad=1920:1080:128:0:color=0x15171c"   # 원본의 로고·협찬 띠가 있는 화면을 위로 줄여 아래를 우리 자막 자리로


# ---------------------------------------------------------------- 받아쓰기(단어 시각)
def _words():
    med = json.loads((SRC / f"{VID}.medium_ranges.json").read_text(encoding="utf-8"))
    mw = [w for s in med for w in s["words"]]
    sm = json.loads((SRC / f"{VID}.small.json").read_text(encoding="utf-8"))
    sw = [{"w": w[0], "s": w[1], "e": w[2]} for s in sm for w in s["w"]]
    return {"m": mw, "s": sw}


WORDS = _words()


def _norm(s):
    return "".join(c for c in s.lower() if c.isalnum())


def find(phrase, after=0.0, end=False, tr="m"):
    ws = [w for w in WORDS[tr] if w["s"] >= after - 0.01]
    target = _norm(phrase)
    for i in range(len(ws)):
        acc = ""
        for j in range(i, min(i + 70, len(ws))):
            acc += _norm(ws[j]["w"])
            if not target.startswith(acc):
                break
            if acc == target:
                return ws[j]["e"] if end else ws[i]["s"]
    raise SystemExit(f"받아쓰기에서 못 찾음({tr}): '{phrase}' (after {after})")


def mmss(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:04.1f}" if t >= 3600 else f"{int(t // 60)}:{t % 60:04.1f}"


CUTS, FOOT = {}, {}


def D(situation, pick, over, why, intent, refs=None, **kw):
    d = {"situation": situation, "pick": pick, "over": [{"id": a, "why_not": b} for a, b in over],
         "why": why, "intent": intent, "refs": refs or ["manual/templates/market-analysis.md"]}
    d.update(kw)
    return d


BITE_OVER = [("quote", "원본 영상이 있어 본인 목소리로 — 글 카드는 원본이 없을 때만 (2026-12-01 사용자)"),
             ("motionboard", "설명 무대가 먼저 오면 내레이션이 주장을 대신 요약하게 됨"),
             ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")]
CARDS_WHY = "정리·질문·답 한 줄이 본체인 글자판 — 동사를 연기할 사물이 아니라 조건과 결론을 문장으로 놓는 박자"


def bite(key, who, role, stance, intro, subs, last, why, intent, situation="said", first_tr="m"):
    """subs: [(시작 구절, 한국어, 영어[, 'm'|'s'(받아쓰기 종류)]), ...] · last: 마지막 구절(그 끝까지)"""
    after = 0.0
    times = []
    for u in subs:
        ph, tr = u[0], (u[3] if len(u) > 3 else "m")
        t = find(ph, after, tr=tr)
        times.append(t)
        after = t
    a = times[0]
    b = find(last, after, end=True, tr=(subs[-1][3] if len(subs[-1]) > 3 else "m"))
    # 진행자·다음 문장 소리가 끼지 않게(독립 검수 2026-12-12): 여유를 줄이고 구간별 한계를 둠
    A_MIN = {"k_chip": 42 * 60 + 49.4}
    B_MAX = {"k_chip": 44 * 60 + 14.3, "k_capex": 44 * 60 + 36.05, "k_compute": 20 * 60 + 30.1,
             "k_tokens": 39 * 60 + 49.9, "k_early": 22 * 60 + 16.1}
    a = max(a, A_MIN.get(key, 0))
    pa, pb = max(0, a - 0.05), min(b + 0.1, B_MAX.get(key, 1e9))
    if key == "k_data":  # 마지막 낱말까지 살림(진행자 질문은 30:14.12 시작)
        pb = 30 * 60 + 13.9
    b = min(b, pb)
    FOOT[key] = {"file": f"{key}.mp4", "url": f"https://www.youtube.com/watch?v={VID}&t={int(pa)}", "start": mmss(pa), "end": mmss(pb),
                 "who": who, "rights": "broadcast", "credit": CREDIT, "title": VTITLE, "date": "2026-12-05 (현지)", "_a": pa, "_b": pb, "_vf": VF}
    sub = [{"t": max(0.0, round(times[i] - a, 3)), "ko": u[1], "en": u[2]} for i, u in enumerate(subs)]
    cut = [{"key": sub[0]["en"], "start": round(a - pa, 2), "end": round(b - pa, 2), "score": 1, "subs": sub}]
    s = {"type": "bite", "insight": True, "label": f"{OP} · {CREDIT} · 입장: {stance}", "who": who, "role": role,
         "clip": {"src": key, "lang": "en", "cuts": [{"find": u["en"], "ko": u["ko"]} for u in sub]},
         "show_lower": False, "show_en": True,
         "beats": [{"say": intro}] if intro else [],
         "decide": D(situation, "bite", BITE_OVER, why, intent)}
    s["_cut"] = cut
    return s


def chapter(num, title, icon, say, src, no_bite=None):
    c = {"type": "chapter", "num": str(num), "title": title, "icon": icon, "look": "photo", "bg": "photo", "bg_src": src,
         "beats": [{"say": say}]}
    if no_bite:
        c["no_bite"] = no_bite
    return c


S = []
# ================================================================ 기(起) — 결론 발언
S.append(bite("k_chip", WHO, ROLE, "그런 칩 회사에는 투자하기 정말 어렵다 — 발표와 사는 날 사이가 멀다",
              "유닷컴을 세웠고 지금은 스스로 발전하는 인공지능을 만드는 리커시브의 CEO, 리처드 소처입니다. 12월 5일에 공개된 인터뷰에서, 엔비디아에 맞설 경쟁 칩이 나오겠느냐는 물음에 답하며 그런 칩 회사에 투자하지 않은 이유를 이렇게 설명했습니다.",
              [("We will, we will", "올 겁니다. 아직은 안 보이지만, 100% 옵니다.",
                "We will, we will. I don't think we see it yet, but 100% that will come."),
               ("Again, again, when there's that much energy", "그만큼 에너지가 몰린 분야에서는 그럴 수밖에 없으니까요.",
                "When there's that much energy in a space, it just makes sense."),
               ("Now, what I struggle with", "제가 어려워하는 점, 그래서 그런 칩 회사에 직접 투자하지 않은 이유는, 제안을 들어 보면 대개 이렇게 흘러가기 때문입니다.",
                "Now, what I struggle with, and why I haven't invested in any of those chip companies myself, is that when I hear the pitches, it goes something like this often."),
               ("And they say, oh, we're going to be", "엔비디아보다 100배, 심지어 1,000배 빠르다고 합니다.",
                "They say, oh, we're going to be 100x or even 1,000x faster than NVIDIA."),
               ("And I was like, OK, great", "좋다, 어떻게 하는지 같이 따져 보자고 합니다. 흥미롭게 들립니다.",
                "I was like, OK, great. Let's work through it. It sounds really interesting."),
               ("So then when do you think you'll have the first real prototype", "그럼 처음 제대로 된 시제품은 언제냐고 물으면, 12개월에서 18개월이라고 합니다.",
                "So when do you think you'll have the first real prototype? Oh, it's just like 12 to 18 months."),
               ("When you think you'll be able to manufacture them at scale", "대량 생산은 언제 되느냐고 물으면, 그다음 12개월에서 18개월이라고 합니다.",
                "When will you be able to manufacture them at scale? Oh, just 12, 18 months after that."),
               ("OK, then when do you think you'll have all the software", "그럼 소프트웨어는 언제냐. AI 덕에 더 빨라지고 CUDA도 예전만큼 높은 장벽은 아니겠지만, 계약까지 갖춰 AWS에서 수천 개를 늘려 달라고 하고 파이썬으로 쓸 수 있는 건 언제냐고 물으면, 또 12개월에서 18개월입니다.",
                "OK, then when will you have all the software, which will be faster thanks to AI, CUDA being less of a moat, and the contracts, so I can go on AWS, ramp thousands of these and use them with Python? Just 12, 18 months after that."),
               ("to which I then respond", "그러면 저는 이렇게 답합니다. 그런데 3~4년 뒤면 엔비디아도 지금의 엔비디아보다 100배 빨라져 있을 거라고요. 그래서 정말 정말 어렵습니다.",
                "To which I respond: yeah, but in three to four years NVIDIA is also 100x faster than NVIDIA is right now. And so it's just really, really hard.")],
              "really, really hard",
              "기-1 결론 발언 — 질문의 답이 되는 소처의 말을 본인 목소리로, 맨 앞에(제목의 따옴표 발언)",
              "이 영상이 끝까지 따라갈 질문(발표일의 속도 ↔ 고객이 사는 날)을 본인 말로 먼저 듣는다", situation="conclusion"))

S.append({"type": "checklist", "skin": "dark-doc", "g_skip": True, "x": 150, "text_w": 860,
          "title": "이 영상의 질문 — 발표일과 사는 날",
          "label": "소처 발언: 20VC 2026.12.05 · 투자 관계: 20VC 회차 소개(GV·엔비디아·AMD) · 12~18개월은 소처가 들었다는 일화이며 개발 평균이 아님 · 판단은 가설",
          "rows": [{"label": "이해관계 — 소처 회사에 엔비디아·AMD 투자", "state": "warn", "t": "투자했습니다"},
                   {"label": "질문 — 고객이 사는 날에도 더 빠를까", "state": "ok", "t": "질문은"},
                   {"label": "소처의 기준 — 시제품 → 대량 생산 → 소프트웨어·계약", "state": "ok", "t": "시제품"},
                   {"label": "12~18개월 = 그가 든 일화, 평균이 아님", "state": "warn", "t": "일화이지"}],
          "pics": [{"t": "발표일", "kind": "twocol", "left": "발표일에 보는 것", "right": "고객이 사는 날에 필요한 것", "lcolor": "#2E7D4F",
                    "items": [{"t": "속도", "side": "l", "text": "속도 숫자 (100배·1,000배)"},
                              {"t": "시제품", "side": "r", "text": "시제품"},
                              {"t": "대량", "side": "r", "text": "대량 생산"},
                              {"t": "소프트웨어와", "side": "r", "text": "소프트웨어·계약"}],
                    "verdict": {"t": "엔비디아도", "text": "비교 상대 = 그날의 엔비디아"}}],
          "beats": [{"say": "먼저 밝혀 둘 것이 있습니다. 20VC 소개에 따르면 소처의 회사에는 엔비디아와 AMD가 투자했습니다. 그의 말이 그 때문이라고 단정할 근거는 없지만, 엔비디아 경쟁자를 평가한 말이라는 전제는 두고 듣겠습니다.", "upto": 1},
                   {"say": "이 영상의 질문은 하나입니다. 엔비디아보다 빠르다는 칩은, 고객이 사는 날에도 더 빠를까. 소처가 제안자에게 묻는 것은 발표일의 속도가 아니라 시제품, 대량 생산, 소프트웨어와 계약이 갖춰지는 날입니다. 그 사이 엔비디아도 달립니다. 다만 12개월에서 18개월은 그가 든 일화이지 개발 평균이 아닙니다.", "upto": 4}],
          "decide": D("point", "checklist", [("bars", "숫자로 세울 값이 아직 없음 — 질문과 전제를 한눈에"), ("motionboard", "표 두 칸(발표일↔사는 날)이 한 그림 하나로 말해 줌")],
                      "기-3 질문 선언(제목과 같은 말) + 이해관계 공개 + 일화·평균 구분 — 체크리스트 오른쪽은 두 칸 표 그림 하나",
                      "시청자가 끝까지 들고 갈 질문과, 소처의 말이 어디까지인지를 안다")})

# ================================================================ 승 1 — 연산이 모자라다는 믿음(수요)
S.append(chapter(1, "새 칩은 왜 계속 나오나 — 연산이 모자라다는 믿음", "cpu",
                 "먼저, 새 칩 회사가 왜 계속 나오는지부터 보겠습니다. 소처는 칩 투자에는 조심스러워도, 연산이 모자라다는 데에는 확신이 있습니다.", "k_compute"))
S.append(bite("k_compute", WHO, ROLE, "큰 연산은 구하기 어렵다 · AI 인프라를 과잉으로 지었다고 하기엔 이르다",
              "진행자가 지금 연산을 구하기가 얼마나 어려우냐고 묻자, 소처는 이렇게 답했습니다.",
              [("It gets harder as you scale it", "규모를 키울수록 어려워집니다. 큰 덩어리의 연산은 흔하지 않으니까요.",
                "It gets harder as you scale it, because larger chunks of compute are just less common."),
               ("Like if you just need like 10 GPUs", "GPU가 열 장쯤 필요한 거면 사기도 쉽고 시간 단위로 빌릴 수도 있습니다. 하지만 큰 학습을 하고 재귀적 자기 개선 같은 걸 만들려면 더 어려워집니다.",
                "If you just need 10 GPUs, it's very easy to buy them. You can rent them hourly. But if you want big training runs and to build something like RSI, it gets harder."),
               ("Now, does it get harder over time", "시간이 지나면 더 어려워질까요? 앞으로 몇 해 동안은 오히려 쉬워질 거라 봅니다. 이 분야에 에너지가 그만큼 몰려 인프라를 많이 짓고 있으니까요. 그래서 거품을 걱정하는 사람도 있습니다.",
                "Does it get harder over time? I do think it will get easier over the next few years, because there's so much energy now in the space, a lot of built-out infrastructure. It's also why some people are worried about bubbles."),
               ("I think until we all run", "하지만 우리 모두가 에이전트를 다섯에서 여덟 개씩 늘 돌리기 전까지는 연산이 충분하지 않습니다. 수십억 명이 에이전트 다섯 개를 항상 돌릴 수 있다고 생각하면 거기서 한참 멀어서, AI 인프라를 완전히 과잉으로 지었다고 하기엔 한참 멀었다고 봅니다.",
                "I think until we all run five to eight agents constantly for ourselves, we don't have enough compute. Billions of people could run five agents at all times; we're nowhere close to having completely overbuilt AI infrastructure yet."),
               ("There's so many things you could have an agent", "에이전트가 할 수 있는 일은 정말 많습니다. 제가 미래를 예측하는 방법은 아주 단순한데, 놀랄 만큼 잘 맞아 왔습니다.",
                "There's so many things you could have an agent do. My trick for predicting the future is actually fairly simple, and it works surprisingly well.", "s"),
               ("you look at the goods and services", "아주 부유한 사람들이 누리는 상품과 서비스 가운데, 비싼 이유가 '지능'이 병목이라서인 것을 찾는 겁니다. 그러면 모두가 지금의 부자처럼 살고 싶어 할 테고, AI로 지능이 싸지면 그 서비스도 싸집니다.",
                "You look at the goods and services that really wealthy people have access to, especially those bottlenecked on intelligence for why they're so costly. Everyone will want to live the lives of the super wealthy, and with AI, intelligence gets cheaper, so those services get cheaper.", "s"),
               ("So what do wealthy people have access to", "부자들은 보통 사람이 아직 못 누리는 무엇을 누릴까요? 개인 비서가 그랬고, 개인 의료팀도 그렇습니다. 최고의 의사가 연구까지 해 주는 건 대부분 사람이 감당할 수 없지만, AI가 있으면 훨씬 더 많은 사람이 누릴 수 있습니다. 아이들의 개인 교사도 그렇습니다.",
                "What do wealthy people have access to that normal people don't yet? A personal assistant; a personal healthcare team, with the best doctors doing research for you. Most people can't afford that; with AI we'll all have much more access. Personal tutors for your kids too."),
               ("And just like, you know, a chess", "체스는 한때 지능의 정점이었지만 지금은 그냥 앱입니다. 사람들은 금방 익숙해집니다.",
                "Chess used to be the absolute pinnacle of intelligence. Now it's just an app. People will quickly get used to it.")],
              "People will quickly get used to it",
              "승1-1 수요 쪽 근거 — 소처가 '왜 연산이 모자라다고 보는가'(큰 덩어리·과잉 아님·부자의 서비스가 싸지는 수요)를 한 생각 그대로, 끊지 않고",
              "소처의 수요 전망(의견)이 어떤 논리인지를 본인 말로 듣는다"))
S.append({"type": "motionboard", "title": "작은 연산은 쉽고, 큰 연산은 어렵다",
          "label": "소처 발언(20VC 2026.12.05) 요약 · 칸 수는 크기 비교용 예시일 뿐 실제 개수가 아님 · 수요 전망은 소처의 의견",
          "els": {"la": {"kind": "text", "x": 520, "y": 210, "text": "GPU 열 장쯤", "size": 42},
                  "ta": {"kind": "tiles", "x": 520, "y": 330, "cols": 5, "rows": 2, "cell": 56, "gap": 8, "shape": "circle", "fill": "green"},
                  "ka": {"kind": "text", "x": 520, "y": 470, "text": "시간 단위로 빌릴 수 있음", "size": 32, "color": "muted"},
                  "lb": {"kind": "text", "x": 1330, "y": 210, "text": "큰 학습용 덩어리", "size": 42},
                  "tb": {"kind": "tiles", "x": 1330, "y": 420, "cols": 12, "rows": 5, "cell": 50, "gap": 8, "shape": "circle", "fill": "gray"},
                  "kb": {"kind": "text", "x": 1330, "y": 640, "text": "구하기 어려움 — 앞으로 지어지면 쉬워질 전망", "size": 32, "color": "muted"},
                  "n": {"kind": "text", "x": 960, "y": 780, "text": "그래도 '모두가 에이전트 5~8개'까지는 한참 남았다 (소처)", "size": 40}},
          "beats": [{"say": "소처의 말을 줄이면 이렇습니다. 작은 연산은 쉽게 빌리고, 큰 연산은 구하기 어렵습니다.",
                     "do": ["la", "ta", "ka", "lb", "tb", "kb"], "at": {"la": "작은", "ta": "작은", "ka": "빌리고", "lb": "큰", "tb": "큰", "kb": "어렵습니다"}},
                    {"say": "앞으로 몇 해는 인프라가 지어져 쉬워질 것으로 보지만, 모두가 에이전트를 늘 돌리려면 아직 한참 모자라다는 것이 그의 판단입니다.",
                     "do": [{"paint": "tb", "from": 0, "n": 38, "color": "gold"}, "n"], "at": {"tb": "지어져", "n": "모두가"}}],
          "decide": D("explain", "motionboard", [("bars", "개수 비교가 아니라 덩어리 크기와 채워지는 과정이 핵심"), ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "승1-2 큰 덩어리 연산이 드물다는 말을 칸의 크기로, '지어지면 쉬워진다'를 칸이 채워지는 동작으로",
                      "작은 연산과 큰 연산의 난도 차이, 그리고 소처의 '아직 모자람'을 한 그림으로 기억한다")})
S.append(bite("k_data", WHO, ROLE, "연산은 데이터보다 비싸고 구하기 어렵다",
              "연산이 병목이라는 말에, 진행자가 데이터가 연산보다 훨씬 중요하다고 한 손님도 있었다고 되묻자 소처는 이렇게 답했습니다.",
              [("I mean, you can actually now synthetically", "합성으로 데이터를 점점 더 만들 수 있게 됐습니다. 좋은 대형 오픈소스 모델에서 표본을 뽑으면 데이터가 생기니까, 연산이 곧 데이터이고 둘의 경계가 조금 흐려집니다.",
                "You can actually now synthetically create more and more data. If you have a very good large open-source model, you can sample from it and then you have more data. So compute equals more data, and the distinction breaks a little bit.", "s"),
               ("Now, it's also clear that the biggest companies", "또 큰 회사들은 이미 쓸 만한 인터넷 데이터 대부분을 긁어 갔습니다. 그래도 데이터는 중요합니다. 유닷컴에서 보면 에이전트는 가격, 통계, 구인, 뉴스처럼 계속 바뀌는 최신 정보를 계속 찾아야 하니까요.",
                "The biggest companies have crawled almost all of the Internet that is valuable. Data is still important: at You.com we see you still need up-to-date data, because things change all the time. Your agents need to search over more data to stay up to date."),
               ("So you're right, data is also very important", "맞습니다, 데이터도 아주 중요합니다. 하지만 데이터는 연산보다 싸다는 게 결론입니다. 인터넷 데이터는 꽤 싸게 많이 살 수 있지만, 연산은 그만큼 싸게 많이 사지 못합니다.",
                "So you're right, data is also very important, but it turns out data is just cheaper than compute. You can buy a lot of internet data for fairly cheap; you cannot buy a lot of compute for cheap.")],
              "you cannot buy a lot of compute",
              "승1-3 연산이 비싸고 귀한 재료라는 근거 — 데이터와 맞대어 본 소처의 판단",
              "연산이 왜 '사기 어려운 재료'인지 소처 본인 말로 듣는다"))
S.append(bite("k_tokens", WHO, ROLE, "리커시브는 사람보다 에이전트에 더 쓴다 — 상한을 못 둔다(자기 회사 사례)",
              "연산 값이 얼마나 커졌는지는 소처의 회사가 보여 줍니다. 진행자가 개발자 급여의 몇 퍼센트를 토큰에 쓰느냐고 묻자 그는 '100퍼센트를 한참 넘는다'고 답했고, 예산을 어떻게 짜고 상한은 두느냐는 물음에는 이렇게 말했습니다.",
              [("I think that makes sense for a lot of companies", "많은 회사에는 상한을 두는 게 맞을 겁니다. 하지만 저희는 스스로 발전하는 AI, RSI를 만들고 있고 팀이 아주 작습니다.",
                "I think that makes sense for a lot of companies. We're building recursive self-improvement. We have a very small team."),
               ("We were able to build the best model", "저희는 로컬 코딩 분야에서 가장 좋은 모델을, 아주 적은 인원으로 석 달 반 만에 만들었습니다. 그게 가능했던 건 AI가 도와줬기 때문입니다.",
                "We were able to build the best model in the local coding world within three and a half months with a very small set of people. The only way that was possible is because we had an AI helping us."),
               ("So for us, it's like the whole point", "저희에게 중요한 건 에이전트 수가 사람 수보다 많다는 겁니다. 그 최전선에 있다면 상한을 둘 수 없습니다. RSI에 상한을 두고 토큰을 너무 많이 쓰지 말라고 하면, RSI도 그만큼 쓸모없어지니까요.",
                "For us the whole point is that we have more agent counts than headcount. If you're at that frontier, you can't put caps on that. Imagine you had RSI and you cap it, don't use too many tokens: then your RSI is not going to be that useful either.")],
              "not going to be that useful either",
              "승1-4 연산 값이 사람 몫을 넘는 회사의 실제 사례 — 소처 자기 회사 한정(일반화 금지)",
              "연산 지출이 왜 상한 없이 커지는지, 그리고 그것이 소처 회사 이야기라는 범위를 안다"))
S.append({"type": "motionboard", "title": "소처 회사의 지출 — 사람보다 컴퓨팅",
          "label": "소처 발언(20VC) — '100%를 한참 넘는다'는 말뿐 정확한 비율은 밝히지 않음 · 칸은 크기 비교용 예시 · 소처 자기 회사 사례이며 산업 평균이 아님",
          "els": {"l1": {"kind": "text", "x": 420, "y": 270, "text": "개발자 급여 = 100%", "size": 40},
                  "t1": {"kind": "tiles", "x": 1250, "y": 270, "cols": 10, "rows": 1, "cell": 48, "gap": 8, "shape": "circle", "fill": "gray"},
                  "l2": {"kind": "text", "x": 420, "y": 420, "text": "토큰·에이전트 지출", "size": 40},
                  "t2": {"kind": "tiles", "x": 1380, "y": 420, "cols": 16, "rows": 1, "cell": 48, "gap": 8, "shape": "circle", "fill": "gold"},
                  "n": {"kind": "text", "x": 960, "y": 600, "text": "100%를 한참 넘는다 — 소처 회사의 사례일 뿐", "size": 42},
                  "g": {"kind": "text", "x": 960, "y": 730, "text": "연산 값이 이만큼 크니, 더 싸고 빠른 칩 제안이 줄을 선다 (가설)", "size": 36, "color": "muted"}},
          "beats": [{"say": "사람보다 컴퓨팅과 에이전트에 더 쓴다는 이야기입니다. 개발자 급여를 한 줄로 놓으면, 토큰 지출은 그 줄을 훨씬 넘습니다.",
                     "do": ["l1", "t1", "l2", "t2", {"paint": "t2", "from": 10, "n": 6, "color": "red"}], "at": {"l1": "사람보다", "t1": "급여를", "l2": "토큰", "t2": "토큰", }},
                    {"say": "다만 에이전트 수가 직원 수보다 많은 작은 팀, 소처 자기 회사의 사례입니다. 산업 평균으로 옮길 수는 없습니다.",
                     "do": ["n"], "at": {"n": "다만"}},
                    {"say": "그래도 연산 값이 이렇게 크기 때문에 더 싸고 빠른 칩의 제안이 줄을 선다는 것이 가설입니다. 소처는 그 제안을 어떻게 거를까요.",
                     "do": ["g"], "at": {"g": "연산"}}],
          "decide": D("explain", "motionboard", [("bars", "한 회사의 비율이 정확히 공개되지 않아 막대로 값을 세울 수 없음 — 칸으로 크기 감만"), ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "승1-5 '사람 몫 100%를 넘는 컴퓨팅'을 칸 두 줄로 크기 잡고, 범위 한계(자기 회사)를 같은 화면에서 밝힘",
                      "연산 값의 크기와 그 말의 범위를 함께 잡는다",
                      differs="앞 장면은 덩어리 크기(작은/큰), 여기는 지출 크기(사람/컴퓨팅) — 칸이 세는 것이 다름")})

# ================================================================ 승 2 — 발표일과 사는 날 사이
S.append(chapter(2, "발표일과 사는 날 사이 — 세 개의 관문", "clock",
                 "이제 소처가 칩 제안을 거르는 방법입니다. 발표일의 속도가 아니라, 고객이 실제로 쓰는 날을 묻습니다.", "k_early",
                 no_bite=None))
S.append({"type": "motionboard", "title": "소처의 세 질문 — 사는 날까지의 관문",
          "label": "소처 발언(20VC 2026.12.05) · 12~18개월은 소처가 제안자들에게 들었다는 일화이며 개발 평균이 아님 · 칸 6개 = 12~18개월(대략) · 단계가 겹치면 짧아질 수 있음",
          "els": {"a": {"kind": "card", "x": 330, "y": 260, "icon": "flask-conical", "label": "시제품", "w": 340},
                  "b": {"kind": "card", "x": 770, "y": 260, "icon": "factory", "label": "대량 생산", "w": 340},
                  "c": {"kind": "card", "x": 1210, "y": 260, "icon": "file-text", "label": "소프트웨어·계약", "w": 340},
                  "d": {"kind": "card", "x": 1650, "y": 260, "icon": "cloud", "label": "고객이 빌려 씀", "w": 340},
                  "g1": {"kind": "tiles", "x": 330, "y": 520, "cols": 6, "rows": 1, "cell": 40, "gap": 6, "shape": "circle", "fill": "gold"},
                  "g2": {"kind": "tiles", "x": 770, "y": 520, "cols": 6, "rows": 1, "cell": 40, "gap": 6, "shape": "circle", "fill": "gold"},
                  "g3": {"kind": "tiles", "x": 1210, "y": 520, "cols": 6, "rows": 1, "cell": 40, "gap": 6, "shape": "circle", "fill": "gold"},
                  "n": {"kind": "text", "x": 960, "y": 700, "text": "소처가 들은 답 — 단계마다 12~18개월 (일화, 평균 아님)", "size": 40}},
          "beats": [{"say": "소처가 제안자에게 던진 질문은 세 가지입니다. 첫 시제품은 언제인가, 대량 생산은 언제인가, 소프트웨어와 계약까지 갖춰 클라우드에서 빌려 쓰는 날은 언제인가.",
                     "do": ["a", "b", "c", "d"], "at": {"a": "시제품", "b": "대량", "c": "소프트웨어와", "d": "빌려"}},
                    {"say": "제안자의 답은 첫 단계가 12개월에서 18개월, 다음 단계도 같고, 마지막 단계도 같았다고 합니다.",
                     "do": ["g1", "g2", "g3"], "at": {"g1": "첫", "g2": "다음", "g3": "마지막"}},
                    {"say": "세 단계를 그대로 이으면 3년에서 4년 반이고, 소처가 말한 3~4년과 같은 크기입니다. 다만 일화이고, 단계가 겹치면 짧아질 수 있어서 개발 평균으로 읽으면 안 됩니다.",
                     "do": ["n"], "at": {"n": "일화이고"}}],
          "decide": D("explain", "motionboard", [("compare", "두 대상 비교가 아니라 한 줄로 이어지는 세 단계"), ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "승2-1 소처의 세 질문을 관문 세 개와 걸리는 시간(칸)으로 — 숫자 합산을 예측으로 쓰지 않도록 라벨·대사에 '일화'",
                      "발표일과 사는 날 사이에 세 개의 관문이 있다는 것, 그리고 12~18개월이 일화라는 것을 안다")})
S.append({"type": "bars", "title": "'N배 빠르다' — 사는 날에는 얼마나 남나 (소처의 가정을 그대로 넣은 가설 계산)", "skin": "dark-doc", "emph": 3, "unit": "배",
          "label": "소처 발언: 3~4년 뒤 엔비디아는 지금의 100배 빠름(그의 주장, 검증된 로드맵 아님) · 같은 일·같은 조건에서 잰 값일 때만 성립하는 계산 · 가설",
          "items": [{"label": "발표일 주장 100배", "value": 100, "text": "100배", "t": "100배"},
                    {"label": "사는 날 (엔비디아도 100배 빨라졌다면)", "value": 1, "text": "1배", "t": "1배"},
                    {"label": "발표일 주장 1,000배", "value": 1000, "text": "1,000배", "t": "1,000배"},
                    {"label": "사는 날 (엔비디아도 100배 빨라졌다면)", "value": 10, "text": "10배", "t": "10배"}],
          "beats": [{"say": "소처의 반박을 그대로 넣어 계산해 보겠습니다. 3~4년 뒤 엔비디아가 지금의 100배 빠르다면, 오늘 100배 빠르다는 칩은 사는 날 같은 속도가 됩니다. 1,000배라는 주장은 10배로 줄어듭니다.",
                     "hold": "막대 네 개가 서는 동안 계산 한 줄을 끝까지 듣는 박자 — 100배→1배, 1,000배→10배가 곧 화면"},
                    {"say": "엔비디아가 100배 빨라진다는 것은 소처의 주장이고, 같은 일을 같은 조건에서 잰 값일 때만 성립하는 계산입니다. 가설이고, 틀릴 수 있습니다.",
                     "hold": "한계 문장을 막대가 선 채로 듣는 박자"}],
          "decide": D("explain", "bars", [("motionboard", "같은 단위(배)의 값 넷을 한눈에 — 막대 높이가 곧 크기"), ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "승2-2 소처의 반박('엔비디아도 100배')을 숫자로 한 번 돌려 봄 — 가설 계산, 가정은 소처의 말 그대로",
                      "'N배 빠르다'가 사는 날에는 줄어들 수 있다는 크기를 잡는다",
                      differs="앞 장면은 세 개의 관문(시간 칸), 여기는 같은 배수가 줄어드는 크기(막대)")})
S.append(bite("k_early", WHO, ROLE, "시대를 앞선 창업자는 틀린 것과 같다 · 가치는 만드는 것보다 거두는 것이 중요하다(AI 서비스 투자 일반 원칙)",
              "소처는 같은 생각을 더 일반적인 투자 원칙으로도 말했습니다. 칩을 두고 한 말은 아니고, 유익한 AI 서비스가 모두 좋은 투자는 아니라는 지적에 대한 답입니다.",
              [("Not every, like, you know", "발명품이 재정적으로 성립하지 못한 이야기는 미래에도 가득합니다. 런던 과학 박물관에는 딱 맞는 때와 장소가 아니어서 사업이 안 된 증기기관과 발명품이 많았습니다. 니콜라 테슬라는 뛰어난 발명가였지만 사업가로는 에디슨만 못했죠.",
                "The future is full of stories of inventors whose inventions weren't financially viable. There are amazing steam engines and inventions at the Science Museum that weren't viable at the right time. Tesla was an amazing inventor but not as good an entrepreneur; Edison did much better."),
               ("So if you're an academic", "학자나 연구자가 시대를 앞서 있고 그 생각이 결국 옳다고 입증되면 선구자라 불리고 노벨상을 받을 수도 있습니다.",
                "If you're an academic and you're ahead of your time, and your ideas are proven right, you're called a visionary. You can win the Turing or Nobel Prize."),
               ("if you're an entrepreneur, a startup founder", "하지만 창업자가 시대를 앞서 있다면, 차라리 틀린 것과 다를 바 없습니다. 회사는 죽고 아무도 신경 쓰지 않습니다. 아이폰 전에도 그런 전화기는 여럿 있었지만 아무도 신경 쓰지 않죠.",
                "But if you're a startup founder and you're ahead of your time, you may as well have been wrong. Your company's dead, no one cares. Before the iPhone there were several phones like that. No one cares."),
               ("And so I do think you need to be very clear", "그래서 가치가 어디서 '만들어지는'지가 아니라 어디서 '거둬지는'지를 아주 분명히 해야 합니다. 가치 창출은 제로섬이 아니지만, 가치 포획은 제로섬인 경우가 더 많습니다.",
                "So you need to be very clear about where value is not created but captured. Value creation is not zero-sum; value capture is more often zero-sum.")],
              "more often zero sum",
              "승2-3 같은 사람의 일반 원칙 — '만든 날'이 아니라 '거둔 날'. 발표(만듦)와 사는 날(거둠)의 틈에 같은 논리를 적용하기 위한 근거 발언",
              "소처가 투자를 거를 때 쓰는 일반 원칙(시기를 앞선 것 ≠ 맞는 것)을 본인 말로 듣는다"))
S.append({"type": "motionboard", "title": "가치를 만든 날과 거둔 날",
          "label": "소처의 AI 서비스 투자 원칙을 칩 사업에 옮긴 것은 가설 · 칸 수는 두 날 사이의 길이를 나타내는 예시",
          "els": {"p": {"kind": "card", "x": 360, "y": 300, "icon": "zap", "label": "속도 발표", "value": "가치를 만든 날", "w": 380},
                  "gap": {"kind": "tiles", "x": 960, "y": 300, "cols": 14, "rows": 1, "cell": 40, "gap": 8, "shape": "circle", "fill": "gray"},
                  "q": {"kind": "card", "x": 1560, "y": 300, "icon": "shopping-cart", "label": "같은 일을 더 싸게 돌려 다시 주문", "value": "가치를 거둔 날", "w": 380},
                  "n": {"kind": "text", "x": 960, "y": 560, "text": "이 사이를 버티는 돈 = 설비투자", "size": 46},
                  "m": {"kind": "text", "x": 960, "y": 680, "text": "소처: 시대를 앞선 창업자는 '틀린 것과 같다'", "size": 38, "color": "muted"}},
          "beats": [{"say": "이 원칙을 칩에 옮기면 가설은 이렇습니다. 속도 발표는 가치를 만든 날이고, 가치를 거둔 날은 고객이 같은 일을 더 싸게 돌려 다시 주문하는 날입니다.",
                     "do": ["p", "q"], "at": {"p": "속도", "q": "고객이"}},
                    {"say": "두 날 사이를 버티는 돈이 설비투자입니다. 칩 사업은 그 사이가 길고 비쌉니다.",
                     "do": [{"paint": "gap", "from": 0, "n": 14, "color": "gold"}, "n"], "at": {"gap": "사이를", "n": "설비투자입니다"}}],
          "decide": D("explain", "motionboard", [("compare", "두 날이 좌우 대칭이 아니라 사이의 길이가 핵심"), ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "승2-4 일반 원칙을 칩에 옮긴 가설 — 만든 날과 거둔 날 사이 칸이 채워지는 동작(버티는 돈)",
                      "'발표 ≠ 사는 날'이 '만듦 ≠ 거둠'과 같은 모양임을 한 그림으로 잡는다",
                      differs="앞 장면은 시간의 칸(관문), 여기는 두 날 사이의 간격과 그 값")})

# ================================================================ 전(轉) — 사는 날을 앞당긴 쪽
S.append(chapter(3, "그런데 — 사는 날을 앞당긴 쪽도 있다", "scale",
                 "그런데 이 규칙에는 예외 후보가 있습니다. 소처는 하이퍼스케일러들이 계속 대안을 키울 거라고 했습니다. 이미 파는 길을 가진 쪽이 예외가 될 수 있는지가 가설입니다.", "k_capex"))
S.append(bite("k_capex", WHO, ROLE, "칩 사업은 자본이 아주 많이 든다 — 성공한 곳도 있지만 대형 클라우드가 대안을 키운다",
              "같은 답의 뒷부분입니다. 소처는 이 사업을 이렇게 평가하고, 예외도 인정했습니다.",
              [("It's such a CapEx intensive business", "자본 지출이 아주 많이 드는 사업이기도 합니다.",
                "It's such a CapEx intensive business and so on."),
               ("Now, clearly it's worked for some", "물론 일부에게는 통했습니다. 그록은 훌륭한 출구였죠. 그래도 저는 대체로 그 그림이 잘 안 그려집니다.",
                "Now, clearly it's worked for some, like Groq was an amazing exit. But I often don't quite see it."),
               ("But at the very least", "그래도 최소한 하이퍼스케일러들은 그 일에 힘을 쏟고 있고, 계속 선택지를 다양하게 하려 할 겁니다.",
                "But at the very least, the hyperscalers are working heavily on that, and so they will continue to try and add diversity.")],
              "add diversity",
              "전-1 소처의 단서(예외) — 자본이 많이 드는 사업이지만 성공한 곳이 있고 대형 클라우드가 대안을 키운다는 같은 사람의 말",
              "소처 본인이 '모두 안 된다'가 아니라 '어렵고 예외가 있다'고 말했다는 것을 듣는다", situation="said"))
S.append({"type": "checklist", "skin": "dark-doc", "g_skip": True, "x": 150, "text_w": 860,
          "title": "아마존 트레이니엄3 — 공개에서 정식 제공까지",
          "label": "아마존 re:Invent 2024.12.03(ET) 현장 기록 · AWS 정식 제공 공지 2025.12.02 · 아마존 발표 2026.12.01(ET) · 회사 자체 발표이며 엔비디아와의 동일 조건 비교가 아님",
          "rows": [{"label": "2024.12.03 트레이니엄3 공개 — 첫 인스턴스는 2025년 말 예상", "state": "ok", "t": "공개했고"},
                   {"label": "2025.12.02 EC2 Trn3 정식 제공 — Bedrock 은 이미 이 칩으로", "state": "ok", "t": "정식"},
                   {"label": "2026.12.01 3SR 제한적 프리뷰 — 용량은 단계적 추가", "state": "warn", "t": "3SR은"},
                   {"label": "트레이니엄4 — 2027년 하반기 제공 계획", "state": "warn", "t": "트레이니엄4는"}],
          "pics": [{"t": "공개했고", "kind": "pins", "range": [2024.75, 2028.0], "head": "트레이니엄3 → 3SR → 4 (미국 발표일)",
                    "ticks": [[2025.0, "2025"], [2026.0, "2026"], [2027.0, "2027"], [2028.0, "2028"]],
                    "items": [{"t": "공개했고", "at": 2024.92, "name": "트레이니엄3", "say": "공개", "side": "ok", "pos": "up", "w": 230},
                              {"t": "정식", "at": 2025.92, "name": "Trn3", "say": "정식 제공", "side": "ok", "pos": "down", "w": 230},
                              {"t": "3SR은", "at": 2026.92, "name": "3SR", "say": "제한적 프리뷰", "side": "warn", "pos": "up", "w": 230},
                              {"t": "트레이니엄4는", "at": 2027.75, "name": "트레이니엄4", "say": "2027 하반기 목표", "side": "warn", "pos": "down", "w": 250}]}],
          "beats": [{"say": "세 관문 가운데 마지막, 클라우드에서 빌려 쓰게 하는 길을 이미 가진 쪽이 있습니다. 칩을 설계하고 클라우드를 운영하고 고객도 가진 아마존입니다. 2024년 12월 트레이니엄3를 공개했고 첫 인스턴스는 2025년 말로 예상했는데, 2025년 12월 2일 정식 제공을 알렸습니다. 같은 때 Bedrock 서비스는 이미 이 칩으로 돌고 있다고도 밝혔습니다.", "upto": 2},
                   {"say": "지난 12월 1일 공개한 3SR은 제한적 프리뷰이고, 트레이니엄4는 2027년 하반기가 목표입니다. 다만 이 1년을 신생 회사의 출시 기간으로 읽으면 안 됩니다. 아마존은 앞 세대 칩과 클라우드, 고객이 이미 있었습니다.", "upto": 4,
                    "hold": "네 날짜가 이미 달력에 선 채 읽는 법(1년을 일반 규칙으로 옮기지 않기)을 끝까지 듣는 박자"}],
          "decide": D("point", "checklist", [("bars", "날짜가 핵심이고 기준이 달라 막대로 세울 수 없음"), ("motionboard", "네 날짜가 달력 핀 그림 하나로 순서를 보여 줌")],
                      "전-2 확인된 반례 — 파는 길(클라우드·고객)을 이미 가진 쪽은 공개→정식 제공이 1년(회사 발표). 달력 핀 하나로",
                      "예외 후보의 실제 날짜를 보고, 그 1년이 일반 규칙이 아님을 안다",
                      differs="앞의 체크리스트는 질문과 전제(두 칸 표), 여기는 날짜 사슬(달력 핀)")})
S.append({"type": "motionboard", "title": "칩을 사지 않고 쓰는 길 — 서비스 뒤에 있는 칩",
          "label": "아마존 2026.12.01 · 오픈AI 2026.01.14·02.12 · 그록 개발 문서·2025.12.24 및 2026.12.02 서한 · 모두 회사 자체 발표 · 계약 규모는 매출이 아님",
          "els": {"a": {"kind": "card", "x": 330, "y": 280, "icon": "cloud", "label": "아마존", "value": "클라우드 안에서", "w": 440},
                  "b": {"kind": "card", "x": 960, "y": 280, "icon": "code", "label": "오픈AI·세레브라스", "value": "코딩 모델 연구 프리뷰", "w": 440},
                  "c": {"kind": "card", "x": 1590, "y": 280, "icon": "plug", "label": "그록", "value": "API 호출", "w": 440},
                  "ta": {"kind": "tiles", "x": 330, "y": 520, "cols": 4, "rows": 1, "cell": 46, "gap": 8, "shape": "circle", "fill": "gold"},
                  "tb": {"kind": "tiles", "x": 960, "y": 520, "cols": 4, "rows": 1, "cell": 46, "gap": 8, "shape": "circle", "fill": "gray"},
                  "tc": {"kind": "tiles", "x": 1590, "y": 520, "cols": 4, "rows": 1, "cell": 46, "gap": 8, "shape": "circle", "fill": "gray"},
                  "k": {"kind": "text", "x": 960, "y": 650, "text": "칸 = 발표 · 일부 고객 제공 · 정식 · 반복 주문 확인 (공개 자료 기준)", "size": 30, "color": "muted"},
                  "n": {"kind": "text", "x": 960, "y": 750, "text": "마지막 칸 '반복 주문'은 공개 자료로 확인되지 않음", "size": 38}},
          "beats": [{"say": "세 길의 공통점은 고객이 칩을 사서 소프트웨어를 옮기지 않아도 된다는 점입니다. 아마존은 자기 클라우드 서비스 안에서, 그록은 API 호출로 칩의 속도를 팝니다. 오픈AI는 세레브라스에서 돌린 코딩 모델을 연구 프리뷰로 내놓았습니다.",
                     "do": ["a", "b", "c"], "at": {"a": "아마존은", "b": "오픈AI는", "c": "그록은"}},
                    {"say": "소처가 말한 세 번째 관문, 소프트웨어와 계약의 문턱이 낮아지는 길입니다. 하지만 이 길도 단계를 거칩니다. 오픈AI와 세레브라스는 올해 1월 14일 750메가와트를 발표하고 한 달쯤 뒤 연구 프리뷰를 냈지만, 용량은 2028년까지 단계적으로 들어옵니다.",
                     "do": [{"paint": "ta", "from": 0, "n": 3, "color": "gold"}, {"paint": "tb", "from": 0, "n": 2, "color": "gold"}, {"paint": "tc", "from": 0, "n": 2, "color": "gold"}],
                     "at": {"ta": "소프트웨어와", "tb": "오픈AI와", "tc": "연구"}},
                    {"say": "그록은 엔비디아와 비독점 기술 라이선스를 맺었고, 12월 서한에서는 2027년 엔비디아 시스템으로 확대하겠다고 했습니다. 경쟁과 협력이 한 회사 안에 같이 있습니다. 어느 쪽도 계약 규모가 곧 매출이라는 증거는 아닙니다.",
                     "do": ["k", "n"], "at": {"k": "엔비디아와", "n": "어느"}}],
          "decide": D("explain", "motionboard", [("compare", "세 길이 숫자 비교가 아니라 도달 단계가 다름 — 칸이 채워진 정도로"), ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "전-3 사는 날을 앞당기는 세 길(클라우드 안·서비스 한 기능·API) — 칸 4개(발표·일부 제공·정식·반복 주문) 중 어디까지 확인되는지",
                      "문턱이 낮아지는 길이 있어도 단계는 남고, '반복 주문'은 확인되지 않는다는 것을 안다",
                      differs="앞 장면은 아마존 하나의 날짜 사슬(달력), 여기는 세 길을 같은 칸 눈금으로")})
S.append({"type": "motionboard", "title": "속도 숫자는 무엇과 비교한 걸까",
          "label": "아마존 re:Invent 2024.12.03 · 아마존 발표 2026.12.01(ET) · 12월 1일 발표문에서 엔비디아·GPU 언급 없음(원문 확인) · 회사 자체 발표",
          "els": {"a": {"kind": "card", "x": 330, "y": 270, "icon": "chip", "label": "트레이니엄3", "value": "앞 세대 대비 4배", "w": 480},
                  "b": {"kind": "card", "x": 960, "y": 270, "icon": "message-square", "label": "3SR의 에르고", "value": "표준 속도의 약 5배", "w": 480},
                  "c": {"kind": "card", "x": 1590, "y": 270, "icon": "chip", "label": "트레이니엄4", "value": "트레이니엄3의 10배", "w": 480},
                  "x": {"kind": "card", "x": 960, "y": 640, "icon": "help-circle", "label": "엔비디아와 같은 모델·같은 조건", "value": "이 발표문에는 없음", "w": 760},
                  "n": {"kind": "text", "x": 960, "y": 850, "text": "발표된 속도만으로는 '엔비디아보다 빠르다'를 알 수 없다", "size": 40}},
          "cards_only": "서로 다른 기준의 배수를 한 눈금(막대)에 세우면 비교처럼 읽혀서 — 카드 셋과 빈 칸으로 '비교 상대가 모두 자기 자신'을 놓는 글자판",
          "beats": [{"say": "그러면 속도 숫자는 무엇과 비교한 걸까요. 2024년 트레이니엄3는 앞 세대의 4배라고 소개됐습니다. 이번 12월 1일에는 3SR에서 에르고라는 모델이 초당 최대 2,200토큰, 기존 표준 속도의 약 5배라고 했고, 트레이니엄4는 트레이니엄3의 10배 연산을 내세웠습니다.",
                     "do": ["a", "b", "c"], "at": {"a": "앞", "b": "에르고라는", "c": "트레이니엄4는"}},
                    {"say": "모두 자기 앞 세대나 자기 표준과의 비교입니다. 이 발표문에는 엔비디아와 같은 모델, 같은 조건에서 맞붙인 숫자가 없습니다.",
                     "do": ["x"], "at": {"x": "엔비디아와"}},
                    {"say": "아마존이 틀렸다는 말이 아니라, 발표된 속도 숫자만으로는 엔비디아보다 빠른지 알 수 없다는 말입니다.",
                     "do": ["n"], "at": {"n": "아마존이"}}],
          "decide": D("explain", "motionboard", [("bars", "서로 다른 기준의 배수를 한 눈금에 세우면 비교처럼 읽힘 — 카드 셋과 빈 칸으로"), ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "전-4 가장 약한 고리 시험 — 발표된 속도 숫자의 비교 상대가 모두 '자기 자신'이라는 것(원문 확인)",
                      "배수의 비교 상대를 확인하는 습관을 가져간다",
                      differs="앞 장면은 도달 단계(칸), 여기는 비교 상대(카드 셋 + 빈 칸)")})

# ================================================================ 결(結)
S.append(chapter(4, "답 — 그리고 무엇을 보면 되나", "flag",
                 "처음 질문으로 돌아가겠습니다. 엔비디아보다 빠르다는 칩은, 고객이 사는 날에도 더 빠를까.", "k_tokens",
                 no_bite="결론·판가름 정리 장 — 새 발언을 더하지 않고 앞 장의 발언·자료로 답함"))
S.append({"type": "motionboard", "title": "답 — 발표일의 속도가 아니라 사는 날의 비교",
          "label": "답은 가설 · 근거: 소처 발언(20VC 2026.12.05) · 아마존·오픈AI·그록 자체 발표 · 투자 권유가 아닙니다",
          "els": {"a": {"kind": "card", "x": 360, "y": 330, "icon": "zap", "label": "발표일", "value": "속도 숫자", "w": 360},
                  "b": {"kind": "card", "x": 760, "y": 330, "icon": "layers", "label": "관문", "value": "시제품·양산·소프트웨어·계약", "w": 360},
                  "c": {"kind": "card", "x": 1160, "y": 330, "icon": "calendar-check", "label": "사는 날", "value": "그날의 엔비디아와 비교", "w": 360},
                  "d": {"kind": "card", "x": 1560, "y": 330, "icon": "banknote", "label": "거둔 날", "value": "반복 주문", "w": 360},
                  "t": {"kind": "text", "x": 960, "y": 640, "text": "같은 조건의 비교값이 나오기 전까지, 속도 숫자는 발표일의 숫자 (가설)", "size": 42}},
          "beats": [{"say": "답은 이렇습니다. 소처의 가정대로라면 발표일의 배수는 사는 날 크게 줄어듭니다. 하지만 지금 공개된 자료만으로는 얼마나 빠른지 알 수 없습니다. 같은 일을 같은 조건에서, 고객이 사는 날의 엔비디아와 맞붙인 숫자가 나오기 전까지 속도는 발표일의 숫자입니다.",
                     "do": ["a", "b", "c", "d", "t"], "at": {"a": "속도는", "b": "같은", "c": "사는", "d": "발표일의", "t": "답은"}},
                    {"say": "파는 길을 이미 가진 아마존은 공개에서 정식 제공까지 1년이었지만, 그 1년이 신생 회사에도 통하는 규칙은 아닙니다.",
                     "do": [{"hi": "c"}], "at": {"c": "아마존은"},
                     "hold": "답 한 줄(t)을 그대로 두고 예외 한 문장을 듣는 마지막 박자"}],
          "cards_only": CARDS_WHY,
          "decide": D("conclusion", "motionboard", [("checklist", "답은 네 칸 + 한 줄 — 목록보다 한눈의 배치"), ("bars", "값을 세울 수 없는 조건부 답")],
                      "결-1 처음 질문에 조건부 한 줄 답(가설) — 발표일/관문/사는 날/거둔 날",
                      "질문의 답이 '같은 조건의 비교값이 나오기 전엔 발표일의 숫자'라는 것을 잡는다",
                      differs="#3·#16 은 질문·날짜, 여기는 그 질문에 닫는 답")})
S.append({"type": "motionboard", "insight": True, "title": "이 답이 틀릴 수 있는 곳, 그리고 기사를 읽는 법",
          "label": "틀리는 경우는 가설 · 한국 업체의 수주는 별도 계약으로만 확인 · 이 영상은 개별 종목을 추정하지 않음 · 투자 권유가 아닙니다",
          "els": {"y": {"kind": "card", "x": 480, "y": 270, "icon": "trending-up", "label": "이렇게 풀리면 더 빨리 쓰인다", "value": "양산과 소프트웨어가 겹쳐 진행", "w": 820},
                  "n": {"kind": "card", "x": 1440, "y": 270, "icon": "trending-down", "label": "이렇게 흔들리면 더 늦는다", "value": "계약만 있고 실제 이용률은 낮음", "w": 820},
                  "m": {"kind": "card", "x": 960, "y": 600, "icon": "newspaper", "label": "칩 발표 기사를 볼 때", "value": "시제품·양산·고객 사용 중 어느 단계인가", "w": 1100},
                  "z": {"kind": "text", "x": 960, "y": 800, "text": "계약 총액과 실제 가동분이 구분되는지", "size": 34, "color": "muted"}},
          "beats": [{"say": "이 답이 틀릴 수 있는 곳도 적어 두겠습니다. 양산과 소프트웨어가 겹쳐 진행되면 예상보다 빨리 쓰일 수 있고, 속도에 큰 가치를 두는 고객은 초기 비용을 감수할 수 있습니다.",
                     "do": ["y"], "at": {"y": "양산과"}},
                    {"say": "반대로 계약이 있어도 실제 이용률이 낮거나 도입이 미뤄지면, 당장 매출은 생기지 않습니다.",
                     "do": ["n"], "at": {"n": "반대로"}},
                    {"say": "그래서 칩 발표 기사를 볼 때는 숫자보다 단계를 먼저 보시면 됩니다. 시제품인지, 양산인지, 고객이 실제로 쓰는 단계인지, 그리고 계약 총액과 가동분이 나뉘어 있는지입니다.",
                     "do": ["m", "z"], "at": {"m": "단계를", "z": "가동분이"}}],
          "cards_only": "만약 → 그러면 두 갈래와 기사 읽는 법 한 줄이 본체인 정리 글자판 (조건문을 문장으로 놓는 박자)",
          "decide": D("point", "motionboard", [("versus", "갈래가 둘 + 읽는 법 — 좌우 맞대기로 못 담음"), ("checklist", "판가름 목록은 바로 뒤 한 장")],
                      "결-3 우리 답의 약점(만약에 검수) 양쪽 방향 + korea_tie(발주 일정을 보는 투자자가 기사에서 확인할 것, 개별 수주 추정 없음)",
                      "이 답이 어디서 틀릴 수 있는지, 기사를 어떻게 읽을지 안다",
                      differs="바로 앞은 처음 질문에 대한 답, 여기는 그 답이 뒤집히는 조건")})
S.append({"type": "checklist", "skin": "dark-doc", "g_skip": True, "x": 150, "text_w": 860,
          "title": "판가름 — 다음 기록",
          "label": "아마존 2026.12.01 발표 · 오픈AI 2026.01.14 발표 · 회사 계획 날짜이며 변경될 수 있음",
          "rows": [{"label": "3SR — 제한적 프리뷰의 접근 대상이 넓어지는지", "state": "date", "t": "3SR이"},
                   {"label": "트레이니엄4 — 2027년 하반기 제공 일정이 지켜지는지", "state": "date", "t": "트레이니엄4가"},
                   {"label": "세레브라스 750MW — 실제 가동분이 공개되는지", "state": "date", "t": "750메가와트"}],
          "pics": [{"t": "3SR이", "kind": "pins", "range": [2026.8, 2028.9], "head": "다음 기록 (회사 계획)",
                    "ticks": [[2027.0, "2027"], [2028.0, "2028"]],
                    "items": [{"t": "3SR이", "at": 2027.1, "name": "3SR", "say": "접근 확대?", "side": "warn", "pos": "up", "w": 240},
                              {"t": "트레이니엄4가", "at": 2027.75, "name": "트레이니엄4", "say": "2027 하반기", "side": "warn", "pos": "down", "w": 250},
                              {"t": "750메가와트", "at": 2028.5, "name": "세레브라스", "say": "2028까지 단계적", "side": "warn", "pos": "up", "w": 260}]}],
          "beats": [{"say": "판가름은 세 가지입니다. 3SR이 제한적 프리뷰에서 접근 대상을 넓히는지, 트레이니엄4가 2027년 하반기 일정을 지키는지, 세레브라스 750메가와트 가운데 실제로 가동한 양이 공개되는지입니다.", "upto": 3}],
          "decide": D("point", "checklist", [("bars", "아직 나오지 않은 기록 — 크기로 세울 수 없음"), ("motionboard", "날짜가 핵심 — 달력 핀 그림 하나가 순서를 보여 줌")],
                      "결-2 판가름 날짜·문서 — 체크리스트 오른쪽은 그림 하나(달력 핀)", "다음 몇 달 동안 무엇이 답을 내놓는지 안다",
                      differs="앞 체크리스트들은 질문 전제(두 칸)·지난 날짜 사슬, 여기는 아직 오지 않은 날짜")})
S.append({"type": "outro", "title": "속도 숫자는 발표일의 숫자 — 사는 날의 비교가 답을 낸다 (가설)", "sub": "출처는 설명란에 · 투자 권유가 아닙니다",
          "beats": [{"say": "엔비디아보다 빠르다는 칩이 고객이 사는 날에도 더 빠른지는, 같은 조건에서 그날의 엔비디아와 맞붙인 값이 나올 때까지 알 수 없습니다."},
                    {"say": "기사를 읽을 때는 속도보다 단계를 먼저 보세요. 시제품인지, 양산인지, 고객이 실제로 쓰는지입니다."}]})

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
       "kb": "용어 카드가 아니라 시간표·날짜·비교 상대 — 소처의 말과 공시의 날짜를 그림으로 풀어야 이해됨",
       "versus": "두 사람의 맞대기가 아니라 한 회사 발표 속 숫자의 비교 상대를 확인하는 장면 — 갈리는 두 쪽이 없음(억지 찬반 금지)",
       "map_causal": "인과 지도까지는 필요 없음 — 칸 몇 개와 날짜로 충분",
       "cutaway3d": "물리 구조가 아니라 시간표·말 — 맞는 3D 세트 없음 (템플릿 §2)",
       "card_type": "글 카드가 아니라 원본 목소리·그림으로", "journey": "장소 이동 이야기가 아님 — 날짜·조건",
       "kinetic": "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)", "bignum": "큰 숫자 대신 실제 자료·식 (11-26 사용자)",
       "checklist": "목록으로 두면 칸마다의 무게 차이가 안 보임", "quote": "원본 영상이 있어 글 카드는 쓰지 않음",
       "timeline": "날짜가 핵심이라 달력 핀 그림 하나로", "split": "좌우 대칭이 아니라 한 줄기", "compare": "두 대상의 숫자 비교가 아니라 한 줄기의 값",
       "share": "몫(비율)이 아니라 크기·개수를 칸으로", "motionboard": "설명 무대보다 원본이 근거로 먼저"}
_ep = P / "02_script/edit_plan.json"
if _ep.exists():
    _plan = json.loads(_ep.read_text(encoding="utf-8"))["scenes"]
    _by_no = {sc_.get("scene"): (sc_.get("recommended_scenes") or []) for sc_ in _plan}
    for s_ in S:
        rec_ = _by_no.get(s_["id"]) or []
        dc_ = s_.get("decide")
        if dc_ and rec_ and s_["type"] not in rec_ and rec_[0] not in [o["id"] for o in dc_["over"]]:
            dc_["over"].append({"id": rec_[0], "why_not": GEN.get(rec_[0], "이 박자가 하는 일에 맞는 장면으로 — 추천은 표면 모양만 봄")})

# 말하는 낱말(at)이 그 박자 대사에 있는지 확인 — 없으면 타이밍이 어긋남
for s in S:
    for k, b in enumerate(s.get("beats", [])):
        at = b.get("at") if isinstance(b.get("at"), dict) else {}
        for name, word in at.items():
            assert word in b["say"], (s["id"], k, name, word)
    for r in s.get("rows", []):
        pass

for k, f in FOOT.items():
    out = FD / f["file"]
    if not out.exists():
        vf = "scale=-2:min(1080\\,ih)" + ("," + f["_vf"] if f.get("_vf") else "")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{f['_a']:.2f}", "-i", str(SRC / f"{VID}.webm"), "-t", f"{f['_b'] - f['_a']:.2f}",
                        "-vf", vf, "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-c:a", "aac", "-b:a", "160k",
                        "-movflags", "+faststart", str(out)], check=True)
footage = {k: {x: y for x, y in f.items() if not x.startswith("_")} for k, f in FOOT.items()}

TITLE = "리처드 소처 \"3~4년 뒤면 엔비디아도 100배 빨라진다\" — 칩 스타트업이 넘어야 할 '고객이 사는 날'"
brief = {
    "desire": "AI 반도체 발표 기사를 볼 때 무엇을 믿고 무엇을 기다려야 하는지 알고 싶다",
    "trigger": "20VC 소처 인터뷰 2026-12-05(미국) · 아마존 트레이니엄3SR·트레이니엄4 발표 2026-12-01(미국)",
    "why_now": "12월 1일 아마존의 트레이니엄3SR(제한적 프리뷰)·트레이니엄4(2027 하반기) 발표와 12월 5일 20VC 소처 인터뷰 — 시제품 발표와 고객이 사는 날을 구분할 시점",
    "viewer_question": "엔비디아보다 빠르다는 칩은 고객이 사는 날에도 더 빠를까?",
    "question_type": "판단", "mood": ["궁금", "의심"],
    "topic": "소처의 투자 거절 이유 — 발표일 속도와 고객이 사는 날(시제품→양산→소프트웨어·계약) 사이의 틈, 그 사이 엔비디아도 달림. 가설 계산(1,000배→10배), 아마존·오픈AI·그록의 사는 날 단축 사례",
    "known": ["새 AI 칩 회사가 계속 나온다", "엔비디아 경쟁 제품이 발표된다"],
    "new_angle": "속도가 아니라 '사는 날' 기준 — 소처의 세 질문, 같은 사람의 가치 포획 원칙, 파는 길을 가진 쪽의 반례",
    "our_angle": "소처 원본(20VC) → 수요 근거 → 세 관문 → 가설 계산 → 일반 원칙 → 반례(아마존·오픈AI·그록) → 비교 상대 확인 → 조건부 답·판가름",
    "korea_tie": "반도체 공급망 발주 일정을 보는 투자자가 기사에서 확인할 것(단계·계약 총액과 가동분). 한국 업체 수주는 추정하지 않음",
    "driver": {"type": "인물", "why": "이름 있는 투자자·CEO 의 새 인터뷰(20VC 2026.12.05) 원본", "angle": "투자 제안 검증의 질문"},
    "score": {"desire": 3, "clarity": 3, "timeliness": 2, "demand": 2, "visuals": 2, "angle": 3},
    "demand_evidence": [{"kind": "video", "detail": "20VC 회차 제목 'new chip companies are uninvestable'", "url": "https://www.youtube.com/watch?v=YjTriVKrMnI"}],
    "visual_sources": ["20VC 공식 채널(원본 발언)", "아마존·오픈AI·그록 공식 발표"],
    "candidates": [{"topic": "소처 칩 투자 거절 이유 (선택)", "why": "클라우드 일감 12/12 13:18 · 사용자 승인"}],
    "audience": "AI 반도체 발표 뉴스를 보는 한국 개인 투자자",
}
(P / "01_research/topic_brief.json").write_text(json.dumps(brief, ensure_ascii=False, indent=1), encoding="utf-8")

H = {
    "asof": "2026년 12월 12일", "opinion_tag": False, "title": TITLE, "brand": "market", "zoom": "off",
    "core_message": "리처드 소처는 20VC(12월 5일)에서 엔비디아의 경쟁 칩 회사에 투자하지 않은 이유로 제안의 시간표를 든다: 첫 시제품, 대량 생산, 소프트웨어와 계약이 갖춰져 AWS에서 수천 개를 빌려 쓸 때까지 단계마다 12~18개월이라는 답을 들었고, 그 사이 엔비디아도 3~4년이면 지금의 100배 빨라진다는 것이다(그의 주장, 일화). 이 말을 그대로 넣은 가설 계산에서 '1,000배 빠르다'는 주장은 사는 날 10배로 줄고 '100배'는 사라진다. 소처는 연산이 모자라다는 확신과 칩 투자의 조심을 함께 말한다(회사에는 엔비디아·AMD 투자). 반례는 파는 길을 가진 쪽 — 아마존 트레이니엄3는 공개(2024.12) 뒤 1년 만에 정식 제공(2025.12), 오픈AI는 세레브라스 용량을 서비스 한 기능으로, 그록은 API 로 판다. 그러나 발표된 속도 숫자는 모두 자기 앞 세대·자기 표준과의 비교이고, 12월 1일 아마존 발표문에는 엔비디아와 같은 조건의 비교가 없다. 그래서 같은 조건 비교값이 나오기 전까지 속도 숫자는 발표일의 숫자다(가설).",
    "pronounce": {"AI": "에이아이", "AMD": "에이엠디", "GPU": "지피유", "CUDA": "쿠다", "RSI": "알에스아이", "API": "에이피아이", "AWS": "에이더블유에스",
                  "Bedrock": "베드록", "CapEx": "캡엑스", "SR": "에스알", "MW": "메가와트", "GV": "지브이", "20VC": "투웨니브이씨", "EC2": "이씨투"},
    "question": "엔비디아보다 빠르다는 칩은, 고객이 사는 날에도 더 빠를까?",
    "logic": [
        "기: 소처 원본 '3~4년 뒤면 엔비디아도 100배 빨라진다'(결론) → 이해관계 공개 + 질문 + 12~18개월은 일화",
        "승1) 수요: 연산은 큰 덩어리일수록 구하기 어렵다·과잉 아님(원본) → 칸 그림 → 연산은 데이터보다 비싸다(원본) → 자기 회사는 사람보다 에이전트에 더 쓴다(원본, 범위 한계)",
        "승2) 관문: 세 질문·세 번의 12~18개월(칸) → 가설 계산 1,000배→10배(막대) → 같은 사람의 가치 포획 원칙(원본) → 만든 날과 거둔 날",
        "전) 소처의 예외 인정(원본) → 아마존 트레이니엄3 공개→정식 1년(달력 핀) → 칩을 사지 않고 쓰는 세 길 → 속도 숫자의 비교 상대가 자기 자신(원문 확인)",
        "결) 조건부 답(가설) → 틀리는 곳·기사 읽는 법 → 판가름(3SR·트레이니엄4·세레브라스) → 답 한 줄"],
    "compare_to": [
        {"value": "발표일 주장 1,000배", "to": "엔비디아도 3~4년 뒤 100배 빨라졌다면 사는 날 10배 (소처의 가정, 가설 계산)"},
        {"value": "트레이니엄3 공개 2024.12.03 → 정식 제공 2025.12.02", "to": "364일 (아마존 자체 발표, 신생 회사의 출시 기간이 아님)"}],
    "analogies": [{"a": "발표일 vs 사는 날", "b": "요리 대회 시연 접시와 식당 메뉴 — 시연이 훌륭해도 매일 같은 맛으로 내놓을 수 있어야 손님이 다시 옴"}],
    "past_cases": [{"case": "이 채널 12/1 '맞춤 칩은 GPU 의 자리를 빼앗을까'·12/10 브로드컴 — 대형 업체의 맞춤 칩", "lesson": "그 편들은 공급 큰 회사 이야기, 이 편은 독립 스타트업의 판매 시점"}],
    "glossary": [
        {"term": "시제품·양산", "plain": "처음 작동하는 샘플 칩과, 같은 칩을 대량으로 만들어 내는 단계"},
        {"term": "CUDA", "plain": "엔비디아 칩에서 프로그램을 돌리는 소프트웨어 도구 — 많은 개발자가 익숙해서 바꾸기 어렵게 하는 방어막"},
        {"term": "API", "plain": "고객이 칩을 직접 사지 않고 인터넷으로 요청을 보내 결과만 받는 방식"},
        {"term": "RSI", "plain": "스스로 개선하는 AI(재귀적 자기 개선) — 소처 회사의 목표"},
        {"term": "설비투자", "plain": "공장·장비·데이터센터를 짓는 데 쓰는 큰돈"}],
    "package": {
        "title": TITLE,
        "title_options": [TITLE,
                          "소처가 칩 스타트업 제안을 거르는 세 가지 질문 — 시제품, 양산, 소프트웨어·계약",
                          "엔비디아보다 1,000배 빠른 칩, 사는 날엔 10배? — 소처의 계산(가설)"],
        "title_why": ["이름 + 따옴표 발언(20VC 원본 확인) + 질문(사는 날)", "소처가 던진 세 질문(발언 요지)", "소처의 가정을 넣은 가설 계산 + 질문"],
        "thumb_test": ["A", "B", "C"],
        "tags": ["리처드 소처", "소처", "Recursive", "20VC", "AI 칩", "엔비디아", "AI 반도체", "트레이니엄", "세레브라스", "그록", "AI 스타트업",
                 "미국 주식", "서학개미", "AI 인프라", "반도체 투자", "엔비디아 경쟁사"],
        "hashtags": ["소처", "엔비디아", "AI반도체"],
        "thumbnails": [{"id": k, "name": n, "layout": "composite", "file": f"05_edit/thumbnail_{k}.png", "why": [w], **ex} for k, n, w, ex in (
            ("A", "인물 — 소처 + '엔비디아도 100배'", "당사자 얼굴 + 주어 + 따옴표 주장",
             {"person": {"name": "리처드 소처", "role": "Recursive CEO"}, "top": "리처드 소처", "lines": ["\"엔비디아도", "100배 빨라진다\""]}),
            ("B", "인물 — 소처 + 세 질문", "투자 거절 이유의 모양",
             {"person": {"name": "리처드 소처", "role": "Recursive CEO"}, "top": "칩 투자 안 한 이유", "lines": ["시제품 · 양산", "소프트웨어"]}),
            ("C", "인물 — 소처 + 1,000배→10배", "가설 계산의 놀라움",
             {"person": {"name": "리처드 소처", "role": "Recursive CEO"}, "top": "\"1,000배 빠르다\"", "lines": ["사는 날엔", "10배?"]}))],
        "thumb_pick": "A", "thumb_pick_why": "제목 1번(소처 + 따옴표 발언)과 같은 사람·같은 말 — 썸네일은 한 사람 판",
        "thumb_note": "확정 스타일(Noto Sans KR Black·외곽선 없음·주어+주장 두 줄)"},
    "scenes": S, "footage": footage,
    "direction": {
        "pick": "hybrid-causal — 원본 발언(20VC 공식 채널) 중심, 크기는 칸·막대, 사진 장 표지, dark-doc",
        "over": [{"id": "docu", "why_not": "레퍼런스 형식을 먼저 고른 다큐 판은 기각(v127)"},
                 {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                 {"id": "cutaway3d", "why_not": "물리 구조가 아니라 시간표와 말 — 맞는 3D 세트 없음, 템플릿 §2 '쓰지 않는다: 사람의 판단·주장'"}],
        "vocabulary": ["bite", "chapter", "motionboard", "bars", "checklist", "outro"],
        "refs": ["manual/templates/market-analysis.md", "recipe:hybrid-causal"],
        "why": "질문이 '발표일 속도 ↔ 사는 날'이라 소처의 말(영상)을 중심에 두고, 그 말의 시간표를 칸·막대로 크기 잡고, 전에서 파는 길을 가진 쪽의 확인된 날짜로 뒤집는다",
        "intent": "시청자는 칩 발표 기사를 볼 때 단계(시제품·양산·고객 사용)와 비교 상대를 먼저 확인하는 법을 들고 간다"},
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
sp = sum(len(b["say"]) for s in S if s["type"] != "bite" for b in s.get("beats", []))
bi = sum(len(b["say"]) for s in S if s["type"] == "bite" for b in s.get("beats", []))
bs = round(sum(g["end"] - g["start"] for v in CUTS.values() for g in v), 1)
print(len(S), "장면 ·", sum(1 for s in S if s["type"] == "bite"), "발언 ·", bs, "초 · 설명 글자", sp, "· 발언 앞 내레이션 글자", bi)
for k, f in FOOT.items():
    print(k, f["rights"], round(f["_b"] - f["_a"], 1), "초", f["start"], "~", f["end"])
