# 심층 2026-12-02 — 메흐로트라 "2027·28년은 더 빠듯" vs BNP 애커먼 "2027년 중반 균형": 메모리 호황은 언제 끝나나
# python scripts/deep_20261202_memory_peak/make.py  → 원본 구간 잘라 두기 · cuts.json · topic_brief.json · hybrid.json · edit.yaml · narration.txt
# 견본: scripts/deep_20261201_amodei/make.py 형식, 구성은 09 §5-00 기승전결 · §5-00-1(원본 전체 받아쓰기 → 주장 단위 구간)
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "projects" / "20261202-market-deep-memory-peak-2027"
FD = P / "04_assets/footage"
SRC = FD / "_src"
for d in ("01_research", "02_script", "05_edit"):
    (P / d).mkdir(parents=True, exist_ok=True)
BOX = json.loads((SRC / "doc_boxes.json").read_text(encoding="utf-8"))

TX_URL = "https://www.youtube.com/watch?v=-f_cCCYMwYw"
TX_TITLE = "Why AI Needs Memory: Micron's Sanjay Mehrotra and Scott DeBoer | TomorrowX Summit"
TX_CREDIT = "iConnections 공식 채널 (YouTube) · TomorrowX 서밋(오스틴) 대담, 진행 개빈 베이커 · 2026.11.20 공개"
CN_URL = "https://www.youtube.com/watch?v=i_BS-znnyYk"
CN_TITLE = "Micron 'delivered an exceptional quarter,' says CEO Sanjay Mehrotra"
CN_CREDIT = "CNBC Television 공식 채널 (YouTube) · Mad Money 2026.10.1"
CW = "Computerworld 2026.10.1 — 마이크론 4분기(FY26) 실적 발표 준비 원고 인용"
YH = "야후 파이낸스(구루포커스) 2026.11.25 — BNP 파리바 11.24(화) 노트 보도, 노트 원문은 유료"
MT = "머니투데이 영문 2026.11.18 — 골드만삭스 11.17 보고서 보도"
TF = "TrendForce 보도자료 2026.11.27"

# ---------------------------------------------------------------- 원본 구간 (전체 받아쓰기에서 주장 단위로)
CLIPS = {  # key: (원본, 시작초, 끝초, 받아쓰기)
    "mt_open": ("full_-f_cCCYMwYw.mp4", 149.5, 180.4, "tomorrowx_tr.json"),
    "baker_q": ("full_-f_cCCYMwYw.mp4", 516.6, 547.2, "tomorrowx_tr.json"),
    "mt_sca": ("full_-f_cCCYMwYw.mp4", 547.5, 580.2, "tomorrowx_tr.json"),
    "mt_exit": ("full_-f_cCCYMwYw.mp4", 1270.5, 1279.0, "tomorrowx_tr.json"),
    "mt_price": ("full_-f_cCCYMwYw.mp4", 615.9, 652.0, "tomorrowx_tr.json"),
    "mt_catch": ("full_-f_cCCYMwYw.mp4", 811.7, 833.4, "tomorrowx_tr.json"),
    "cnbc_sca": ("full_i_BS-znnyYk.mp4", 190.8, 226.9, "cnbc1001_tr.json"),
}


def mmss(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


for k, (f, a, b, _) in CLIPS.items():
    out = FD / f"{k}.mp4"
    if not out.exists():
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-i", str(SRC / f), "-t", str(round(b - a, 2)),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", str(out)], check=True)


def _norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def subs_for(key, pairs):
    """pairs: [(영어 문장, 한글)] → 구간 시작 기준 t 를 받아쓰기 단어 시각에서 찾음"""
    f, a, b, tr = CLIPS[key]
    W = [w for s in json.loads((SRC / tr).read_text(encoding="utf-8")) for w in s["words"] if a - 0.5 <= w[1] <= b and _norm(w[0])]
    toks = [_norm(w[0]) for w in W]
    out = []
    for en, ko in pairs:
        head = [_norm(x) for x in en.split()[:2]]
        head = [h for h in head if h]
        t = None
        for i in range(len(toks)):
            if toks[i:i + len(head)] == head and (not out or W[i][1] - a >= out[-1]["t"]):
                t = max(0.0, round(W[i][1] - a, 2))
                break
        if t is None:
            raise SystemExit(f"{key}: 못 찾음 — {en[:40]}")
        out.append({"t": t, "ko": ko, "en": en})
    out[0]["t"] = 0
    return out


SUBS = {
    "mt_open": [("Demand remains robust for our business. Supply continues to be tight.", "수요는 여전히 탄탄합니다. 공급은 계속 빠듯하고요."),
                ("Pricing environment is constructive for our business.", "가격 환경도 우리 사업에 우호적입니다."),
                ("You know, we have said before that calendar year 27 and 28 will be even tighter than 2026.", "앞서 말씀드렸듯, 2027년과 2028년은 2026년보다 더 빠듯할 겁니다."),
                ("75% of our 2027 is sold out. We are in discussions with customers now moving to 2028.", "2027년 물량의 75%는 이미 팔렸고, 고객과는 이제 2028년을 협의하고 있습니다.")],
    "baker_q": [("So coming to LTAs, my history, 27 years in semiconductor industry,", "장기공급계약 얘기를 해 보죠. 반도체 업계 27년 동안 제가 본 바로는,"),
                ("is every LTA, every take or pay agreement, every supply chain agreement, they've either been broken or they've ended up as an albatross around the company's necks.", "모든 장기계약, 모든 '안 가져가도 돈은 낸다'는 계약이 결국 깨지거나, 회사 목에 걸린 짐이 됐습니다."),
                ("Why is this time different?", "이번엔 왜 다를까요?"),
                ("And just to be clear, these are very dangerous words for semiconductor investor, but I do believe this time is different when it comes to these LTAs.", "분명히 해 두면, 반도체 투자자에게 아주 위험한 말이지만, 저는 이번 장기계약만큼은 다르다고 봅니다."),
                ("Why do you think it's different?", "왜 다르다고 보십니까?")],
    "mt_sca": [("So in the past, LTAs would be one-year agreements. They would be based on customer forecast.", "예전 장기계약은 1년짜리였습니다. 고객이 내놓은 전망에 기대고 있었죠."),
               ("And if that forecast changed, you know, you really did not have much options.", "그 전망이 바뀌면, 할 수 있는 게 별로 없었습니다."),
               ("All you could do at that point within that one-year timeframe is change the mix of the wafers.", "1년 안에서 할 수 있는 건 웨이퍼에 무엇을 만들지 바꾸는 것뿐이었죠."),
               ("SCAs are multi-year agreements. Many of these SCAs are five-year agreements with the customers.", "지금의 전략 고객 계약은 여러 해짜리입니다. 상당수가 5년 계약입니다."),
               ("And that is really important because five-year agreements give you that visibility into the demand.", "5년 계약이 중요한 건, 수요가 앞으로 어떻게 될지 보이게 해 주기 때문입니다.")],
    "mt_exit": [("As I told you, I mean, those agreements have take or pay. They have robust terms.", "말씀드렸듯이, 그 계약들에는 '안 가져가도 돈은 낸다'는 조항이 있고, 조건이 단단합니다."),
                ("We do not see customers being able to get out of it,", "고객이 거기서 빠져나갈 수 있다고 보지 않습니다.")],
    "mt_price": [("Of course, these SCAs also have take or pay, robust take or pay provisions.", "물론 이 계약들에는 단단한 '안 가져가도 돈은 낸다' 조항이 있습니다."),
                 ("SCAs have cash deposits and financial commitments by our customers.", "고객이 맡긴 현금 예치금과 금융 약정도 있고요."),
                 ("You know, the 26 SCAs that the company has signed", "지난 실적 발표 때 알린 26건의 계약에는"),
                 ("they have $32 billion of cash and financial commitments up front.", "미리 받은 현금과 금융 약정이 320억 달러 들어 있습니다."),
                 ("And of course, many of these also have pricing, bands or fixed pricing.", "그리고 상당수는 가격도 정해 둡니다. 가격 범위나 고정 가격으로요."),
                 ("And some of them don't have any pricing at all.", "그리고 일부는 가격 조건이 아예 없습니다.")],
    "mt_catch": [("I think we have said before that the demand overall is so strong", "앞서 말씀드렸지만, 전체 수요가 워낙 강해서"),
                 ("that we were not able to commit to that demand in the SCAs as much as customers wanted.", "고객이 원한 만큼 계약으로 약속해 줄 수가 없었습니다."),
                 ("And we don't see when supply catches up with demand despite our best efforts and large investments in bringing up new manufacturing capacity.", "그리고 새 생산 시설에 최선을 다해 큰돈을 넣고 있는데도, 공급이 언제 수요를 따라잡을지 보이지 않습니다.")],
    "cnbc_sca": [("Jim not only do we have more customers and customers wanting to do long-term supply agreements with us", "장기공급계약을 원하는 고객이 늘었을 뿐 아니라,"),
                 ("but customers are also even the customers where we have already strategic customer agreements in place they are bringing upsides to us for demand", "이미 계약을 맺은 고객들도 수요를 더 얹어 오고 있습니다."),
                 ("in fact we cannot fulfill the demand of our customers", "사실 고객의 수요를 다 채워 줄 수가 없습니다."),
                 ("customers are extending these agreements even now into 2031 time frame", "고객들은 지금 이 계약을 2031년 무렵까지 늘리고 있습니다."),
                 ("this gives us tremendous visibility certainty of demand", "덕분에 수요가 훨씬 잘 보이고 확실해집니다.")],
}
CUTS = {k: {"key": v[0][0], "start": 0.0, "end": round(CLIPS[k][2] - CLIPS[k][1], 2), "score": 0.95, "subs": subs_for(k, v)} for k, v in SUBS.items()}


def D(situation, pick, over, why, intent, refs=None, **kw):
    d = {"situation": situation, "pick": pick, "over": [{"id": a, "why_not": b} for a, b in over],
         "why": why, "intent": intent, "refs": refs or ["manual/09-market-daily.md#5-00-1"]}
    d.update(kw)
    return d


def box(key, i):
    x, y, w, h = BOX[key]["boxes"][i]["box"]
    W_, H_ = max(w, 620), max(h, 100)
    cx, cy = x + w / 2, y + h / 2
    x0 = min(max(0, cx - W_ / 2), 1920 - W_)
    y0 = min(max(0, cy - H_ / 2), 1080 - H_)
    return [round(x0), round(y0), W_, H_]


BITE_OVER = [("card_type", "카드로 줄이면 그 사람이 어떤 논리로 말하는지 안 보임 — 원본 영상이 있으면 영상 (2026-11-27 사용자)"),
             ("quote", "원본 영상이 있어 본인 목소리로 — 글 카드는 원본이 없을 때만 (README §2-7)"),
             ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)"),
             ("motionboard", "설명이 먼저 오면 내레이션이 주장을 대신 요약하게 됨 (09 §5-00-1)")]


def bite(key, who, role, label, beats, why, intent, situation="said", show_lower=True):
    s = {"type": "bite", "insight": True, "label": label, "who": who, "role": role,
         "clip": {"src": key, "lang": "en", "cuts": [{"find": e, "ko": k} for e, k in SUBS[key]]},
         "beats": beats, "decide": D(situation, "bite", BITE_OVER, why, intent)}
    if not show_lower:
        s["show_lower"] = False
    return s


ZOOM_OVER = [("quote", "문장이 글로 남은 곳은 원문 화면 그대로 — 카드로 옮기면 '정말 그렇게 썼나'가 안 보임"),
             ("bignum", "숫자 하나로 줄이면 문장의 조건이 사라짐 (11-26 사용자: 큰 숫자 대신 실제 자료)"),
             ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")]


def zoom(src, label, focus, beats, why, intent, situation="said"):
    return {"type": "zoomshot", "insight": True, "clip": {"src": src, "start": 0}, "label": label,
            "focus": focus, "beats": beats, "decide": D(situation, "zoomshot", ZOOM_OVER, why, intent)}


def chapter(num, title, icon, say, src):
    return {"type": "chapter", "num": str(num), "title": title, "icon": icon, "look": "photo", "bg": "photo", "bg_src": src,
            "beats": [{"say": say}]}


MEH = "산제이 메흐로트라"
MEH_ROLE = "마이크론 최고경영자 · TomorrowX 서밋 (2026.11, 오스틴)"
OPN = "의견이며 사실이 아닙니다"

S = []
# ================================================================ 기(起)
S.append(bite("mt_open", MEH, MEH_ROLE, f"{OPN} · 마이크론 CEO (공급자) · 입장: 낙관 — 2027·28년은 더 빠듯",
              [{"say": "11월 중순, 미국 오스틴의 한 투자 행사. 지난 한 달 주가가 크게 흔들렸는데 수요가 달라졌느냐는 질문에, 마이크론 최고경영자 산제이 메흐로트라는 이렇게 답했습니다."}],
              "기-1 결론 발언 — 제목의 말('2027·28년 더 빠듯')을 본인 목소리로, 주장과 근거(75%·2028 협의)까지",
              "경영진의 결론과 그 근거를 첫 30초 안에 듣는다", situation="conclusion"))
S.append({"type": "motionboard", "label": f"BNP: {YH} · 메흐로트라: TomorrowX 서밋(영상 11.20 공개) · 결론은 이 채널의 해석",
          "title": "같은 메모리, 다른 시계",
          "els": {"a": {"kind": "card", "x": 480, "y": 320, "icon": "factory", "label": "마이크론 CEO (11월 중순)", "value": "2027·28년 더 빠듯", "w": 560},
                  "b": {"kind": "card", "x": 1440, "y": 320, "icon": "landmark", "label": "BNP 파리바 칼 애커먼 (11.24)", "value": "빠르면 2027년 중반 균형", "w": 600},
                  "a1": {"kind": "arrow", "from": "a", "to": "b", "label": "며칠 뒤"},
                  "e1": {"kind": "text", "x": 960, "y": 560, "text": "질문: 메모리 호황은 언제 끝나나 — 누가 맞나?", "size": 42},
                  "e2": {"kind": "text", "x": 960, "y": 700, "text": "결론 먼저: 경영진은 '묶인 물량'을, 월가는 '새 공장과 값'을 본다", "size": 36},
                  "e3": {"kind": "text", "x": 960, "y": 800, "text": "첫 판가름: 12월 17일(미국) 마이크론 실적", "size": 34}},
          "beats": [{"say": "그런데 며칠 뒤, 월가에서 정반대 판단이 나왔습니다. BNP 파리바의 반도체 분석가 칼 애커먼이 마이크론 투자의견을 낮추고 목표가를 1,700달러에서 775달러로, 절반 아래로 깎았습니다. 메모리 수급이 빠르면 2027년 중반에 맞춰질 수 있다는 이유였습니다.",
                     "do": ["a", "a1", "b"], "at": {"b": "애커먼이"}},
                    {"say": "그래서 이 영상의 질문은 하나입니다. 메모리 호황은 언제 끝날까요. 회사는 2028년까지 더 빠듯하다고 하고, 월가는 2027년 중반이라고 합니다. 누구 말이 맞을까요.",
                     "do": ["e1"], "at": {"e1": "질문은"}},
                    {"say": "결론부터 말씀드리면, 두 사람은 같은 메모리를 보면서 서로 다른 숫자를 보고 있습니다. 경영진은 이미 고객과 묶어 둔 물량을, 월가는 새로 지어지는 공장과 그때의 값을 봅니다. 그리고 그 둘을 함께 가늠해 볼 수 있는 첫 자리가 12월 17일, 마이크론 실적 발표입니다.",
                     "do": ["e2", "e3"], "at": {"e2": "결론부터", "e3": "12월 17일"}}],
          "decide": D("conclusion", "motionboard", [("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)"),
                                                     ("versus", "맞대기 한 장으로는 질문·결론 한 줄이 함께 못 들어감 — 두 카드 + 질문 + 결론"),
                                                     ("quote", "애커먼은 원본 영상이 없어 인용 카드로 따로 세우면 기가 길어짐 — 13번 원문 화면에서 다시")],
                      "§5-00 기-2 부딪힘 + 기-3 질문 + 결론 먼저 — 첫 1분 안에", "누가 어느 쪽이고, 영상이 무엇을 답할지 안다",
                      ["manual/09-market-daily.md#5-00"])})
S.append({"type": "bars", "skin": "dark-doc", "unit": "달러",
          "label": "마이크론(MU) 나스닥 종가 — 야후 파이낸스 · 6.25 1,213.56달러(올해 최고 종가) · 11.20 594.51달러(하반기 최저 종가) · 11.25 601.25달러(BNP 강등 다음 날) · 12.1 731.58달러 · SK하이닉스 6.25 장중 2,987,000원 → 11.25 1,030,000원 (야후) · 시세 선 장면은 최근 60거래일만 그려 6월이 빠져 막대로",
          "title": "마이크론 주가 — 6월 고점에서 반토막, 그리고 반등 (종가, 달러)", "emph": 1,
          "items": [{"label": "6월 25일 (올해 최고)", "value": 1213.56, "text": "1,213", "t": "6월"},
                    {"label": "11월 25일 (강등 다음 날)", "value": 601.25, "text": "601", "t": "11월 25일"},
                    {"label": "12월 1일", "value": 731.58, "text": "731", "t": "731달러로"}],
          "beats": [{"say": "이 질문에 걸린 돈은 작지 않습니다. 마이크론 주가는 6월 25일 1,213달러에서 11월 25일 601달러까지, 다섯 달 만에 절반이 됐습니다.",
                     "motion": [{"t": "절반이", "do": "stat", "id": "m_half", "value": "−50%", "label": "6.25 → 11.25 종가", "x": 900, "y": 250, "fs": 48, "static": True}]},
                    {"say": "그리고 12월 1일에는 731달러로, 11월 25일보다 22% 다시 올랐습니다. SK하이닉스도 6월 장중 고점의 3분의 1 수준까지 내려왔습니다. 그래서 시청자들이 묻습니다. 75%가 팔렸다는데 주가는 왜 이런가.",
                     "motion": [{"t": "22%", "do": "stat", "id": "m_back", "value": "+22%", "label": "11.25 → 12.1 종가", "x": 900, "y": 410, "fs": 44, "static": True}]}],
          "decide": D("explain", "bars", [("chart", "시세 선 장면은 최근 60거래일만 그려 6월 고점이 빠짐 — 세 날짜의 종가를 같은 눈금 막대로"),
                                          ("bignum", "숫자 하나만 띄우면 '고점 논쟁'의 판돈이 안 보임 (11-26 사용자)")],
                      "§5-00 기-4 판돈 — 시청자 질문 장부의 실제 의문('75% 팔렸다는데 주가는?')과 주가의 크기", "이 질문에 무엇이 걸렸는지 안다",
                      ["manual/09-market-daily.md#5-00"])})
# ================================================================ 승 1 — 경영진의 장부
S.append(chapter(1, "경영진의 장부 — 무엇이 묶였나", "file-text",
                 "먼저 경영진은 무엇을 보고 더 빠듯하다고 할까요. 그가 근거로 드는 건 장부, 고객과 이미 맺은 계약입니다.", "cnbc_sca"))
S.append(bite("cnbc_sca", MEH, "마이크론 최고경영자 · CNBC (2026.10.1)", f"{OPN} · 4분기 실적 발표(9.30) 다음 날 · 방송 화면 줄여 아래를 자막 자리로",
              [{"say": "4분기 실적 발표 다음 날, CNBC에 나온 그는 계약이 왜 늘었느냐는 질문에 이렇게 말했습니다."}],
              "고리 1의 주장(수요를 다 못 채운다·2031년까지 연장)을 본인 목소리로", "경영진 장부의 내용(연장·추가 수요)을 듣는다", show_lower=False))
S[-1]["clip"]["vf"] = "scale=1664:936,pad=1920:1080:128:0:color=0x15171c"
S.append(zoom("src_cw", f"원문: {CW} — 메흐로트라 준비 원고 문장 그대로",
              [{"beat": 0, "box": box("src_cw", 0), "label": "2027·28년 수급, 2026년보다 훨씬 빠듯"},
               {"beat": 1, "box": box("src_cw", 1), "label": "균형이 언제 올지 보이지 않는다"},
               {"beat": 2, "box": box("src_cw", 2), "label": "업계 전반에 새 클린룸이 계획돼 있는데도"}],
              [{"say": "그 전날 실적 발표 원고에 그는 이렇게 적었습니다. 메모리와 저장장치 수급이 2027년과 2028년에는 2026년보다 훨씬 빠듯할 것으로 본다."},
               {"say": "그리고, 수요와 공급이 언제 다시 균형을 찾을지 보이지 않는다."},
               {"say": "이 문장을 전한 기사는 단서를 하나 붙였습니다. 업계 전반에 새 클린룸, 그러니까 새 공장 공간이 계획돼 있는데도 그렇다는 겁니다. 이 단서는 뒤에서 다시 보겠습니다."}],
              "고리 1의 결론을 원고 원문으로 — 그리고 전(轉)의 씨앗(새 클린룸)을 여기서 심어 둠", "경영진의 결론이 말뿐 아니라 실적 원고에 적힌 문장이라는 것을 안다"))
S.append({"type": "motionboard", "label": "75% — TomorrowX 서밋 본인 발언('75% of our 2027 is sold out') · Computerworld(원고 인용 'committed more than 75%', take-or-pay) · 고객 요구가 더 많았다: TomorrowX 서밋 같은 대담",
          "title": "'75% 팔렸다'의 뜻",
          "els": {"c1": {"kind": "card", "x": 560, "y": 330, "icon": "lock", "label": "2027년 생산의 75% 이상", "value": "고객이 가져가기로 약정", "w": 620},
                  "c2": {"kind": "card", "x": 1380, "y": 330, "icon": "circle-dashed", "label": "나머지 25% 이하", "value": "아직 안 정함", "w": 520},
                  "e1": {"kind": "text", "x": 960, "y": 560, "text": "'완판'(100%)이 아니다 — 해지된 게 아니라 처음부터 75%", "size": 36},
                  "e2": {"kind": "text", "x": 960, "y": 680, "text": "약정 상당 부분 = 안 가져가도 돈은 낸다(take-or-pay) · 고객이 원한 물량은 이보다 많았다(본인 말)", "size": 32}},
          "beats": [{"say": "여기서 시청자 질문 하나를 짚고 가겠습니다. 다른 채널 댓글에서 '2027년 물량 완판이라더니 75%면, 그새 계약이 해지됐다는 거냐'는 질문이 있었습니다. 그렇지 않습니다. 그가 말한 건 처음부터, 2027년 생산의 75% 이상을 고객과 약정했다는 것이고,",
                     "do": ["c1", "c2"], "at": {"c1": "75%", "c2": "약정했다"}},
                    {"say": "'완판'은 그걸 줄여 부른 말입니다. 나머지 25% 이하는 아직 정하지 않은 물량입니다.",
                     "do": ["e1"], "at": {"e1": "완판"}},
                    {"say": "그리고 그 약정 상당 부분은, 고객이 물건을 덜 가져가도 정한 돈은 내는 방식입니다. 그리고 그의 말로는, 고객이 원한 물량은 오히려 회사가 약속해 줄 수 있는 것보다 많았습니다.",
                     "do": ["e2"], "at": {"e2": "상당"}}],
          "decide": D("explain", "motionboard", [("bignum", "75% 하나만 띄우면 '나머지 25%'와 약정의 뜻이 안 보임"),
                                                 ("checklist", "몫과 뜻 — 목록보다 두 덩어리의 그림"),
                                                 ("bars", "같은 단위 비교가 아니라 전체 중 몫")],
                      "시청자 질문 🌀('완판이라더니 75%?', 장부 12-02)에 답 — 고리 1의 낯선 숫자를 쉬운 말로 (§5-00-1 3)",
                      "75%가 해지가 아니라 처음부터의 약정 비율이라는 것을 안다", ["manual/09-market-daily.md#3-0-4"])})
S.append(bite("baker_q", "개빈 베이커", "아트레이디스 최고투자책임자 · TomorrowX 서밋 진행", f"{OPN} · 같은 대담의 질문자 (투자자)",
              [{"say": "그런데 같은 무대의 질문자가 먼저 의심을 꺼냈습니다. 투자회사 아트레이디스의 개빈 베이커입니다."}],
              "고리 1의 의문(장기계약은 늘 깨졌다)을 시청자 대신 묻는 이름 있는 사람의 목소리로", "장기계약이 왜 의심받는지 안다"))
S.append(bite("mt_sca", MEH, MEH_ROLE, f"{OPN} · 베이커의 질문에 대한 답",
              [{"say": "메흐로트라의 답입니다."}],
              "의문에 대한 당사자의 답 — 예전 1년 계약 vs 지금 5년 계약", "왜 이번 계약이 다르다고 하는지 그의 논리로 듣는다"))
S.append(bite("mt_exit", MEH, MEH_ROLE, f"{OPN} · 같은 대담 뒷부분, 계약에서 빠져나갈 수 있느냐는 질문으로 돌아와",
              [{"say": "그리고 대담 뒷부분, 앞서 나온 질문, 고객이 계약에서 빠져나가려 하면 어떻게 하느냐로 스스로 돌아와 이렇게 못 박았습니다."}],
              "시청자 질문 ❓('계약을 깰 수 있나')에 당사자의 짧은 답", "경영진은 계약이 깨지지 않는다고 본다는 것을 안다"))
S.append({"type": "motionboard", "label": "예전·지금 비교는 메흐로트라 TomorrowX 서밋 발언 정리 · 현금 예치금·금융 약정 320억 달러는 같은 대담(26건) · 의견이며 사실이 아닙니다",
          "title": "예전 장기계약 vs 지금의 계약",
          "els": {"l": {"kind": "card", "x": 520, "y": 330, "icon": "calendar", "label": "예전: 1년 · 고객 전망", "value": "전망 바뀌면 끝", "w": 560},
                  "r": {"kind": "card", "x": 1400, "y": 330, "icon": "calendar-range", "label": "지금: 상당수 5년 · 2031년 무렵까지", "value": "안 가져가도 돈은 냄", "w": 600},
                  "a1": {"kind": "arrow", "from": "l", "to": "r", "label": "바뀐 것"},
                  "e1": {"kind": "text", "x": 960, "y": 580, "text": "경영진의 시계: 이미 묶인 물량 → 2027·28년 더 빠듯", "size": 38},
                  "e2": {"kind": "text", "x": 960, "y": 700, "text": "남는 질문: 그럼 월가는 무엇을 보고 2027년 중반이라 하나?", "size": 34}},
          "beats": [{"say": "정리하면 이렇습니다. 예전 장기계약은 1년짜리라, 고객의 전망이 바뀌면 그걸로 끝이었습니다. 지금 계약은 상당수가 5년이고 2031년 무렵까지 늘어나고 있으며, 덜 가져가도 돈은 내는 조항이 붙어 있다는 겁니다.",
                     "do": ["l", "a1", "r"], "at": {"l": "예전", "r": "상당수가"}},
                    {"say": "경영진의 시계는 이 장부에 맞춰져 있습니다. 이미 묶인 물량을 보면, 2027년과 28년은 더 빠듯합니다.",
                     "do": ["e1"], "at": {"e1": "시계는"}},
                    {"say": "그렇다면 월가는 같은 장부를 보고도 왜 2027년 중반이라고 할까요.", "do": ["e2"], "at": {"e2": "월가는"}}],
          "decide": D("explain", "motionboard", [("versus", "숫자 맞대기가 아니라 계약의 성격 비교 + 고리 1의 결론 한 줄"),
                                                 ("checklist", "세 원본을 다시 목록으로 세우면 들은 말의 반복"),
                                                 ("bars", "크기로 세울 숫자가 아님")],
                      "고리 1을 결론 한 줄로 닫고 다음 고리를 부르는 다리 문장 (§5-00 승 7)", "경영진의 근거가 '계약 장부'라는 것을 한 장으로 잡는다",
                      ["manual/09-market-daily.md#5-00"])})

# ================================================================ 승 2 — 월가의 계산
S.append(chapter(2, "월가의 계산 — 왜 2027년 중반인가", "landmark",
                 "이번엔 반대편입니다. 월가는 장부가 아니라, 공장이 늘어나는 속도를 봅니다.", "baker_q"))
S.append(zoom("src_bnp", f"원문: {YH} — 노트 문장은 매체의 요약",
              [{"beat": 0, "box": box("src_bnp", 0), "label": "아웃퍼폼 → 중립"},
               {"beat": 1, "box": box("src_bnp", 2), "label": "목표가 1,700 → 775달러"},
               {"beat": 2, "box": box("src_bnp", 1), "label": "수급 균형, 빠르면 2027년 중반 (앞서 2028년 중반)"}],
              [{"say": "11월 24일 BNP 파리바의 보고서를 전한 기사입니다. 애커먼은 마이크론 투자의견을 아웃퍼폼에서 중립으로 내렸고,"},
               {"say": "목표가를 1,700달러에서 775달러로 깎았습니다."},
               {"say": "이유는 이 문장입니다. D램과 낸드의 수급이 빠르면 2027년 중반에 균형을 찾을 수 있다. 앞서 BNP가 본 2028년 중반보다 1년 이르고, 그러면 평균 판매가가 내려갈 수 있다는 겁니다. 보고서 원문은 유료라, 이 채널은 매체의 요약으로 확인했습니다."}],
              "고리 2의 주인공 판단 — 원본 영상이 없어(본인 출연 영상 못 찾음) 보도 원문 화면", "월가 쪽 결론과 시점이 '2027년 중반'이라는 것을 원문으로 본다"))
S.append({"type": "motionboard", "label": f"{YH} — 애커먼이 든 이유(매체 요약) · 사슬 정리는 이 채널 · 의견이며 사실이 아닙니다",
          "title": "애커먼의 사슬",
          "els": {"c1": {"kind": "card", "x": 330, "y": 330, "icon": "factory", "label": "① 업계 증설이 빨라진다", "w": 400},
                  "c2": {"kind": "card", "x": 800, "y": 330, "icon": "trending-down", "label": "② 수요 쪽도 덜 쓴다", "w": 400},
                  "c3": {"kind": "card", "x": 1270, "y": 330, "icon": "scale", "label": "③ 2027년 중반 균형", "w": 400},
                  "c4": {"kind": "card", "x": 1690, "y": 330, "icon": "tag", "label": "④ 판매가 하락", "w": 320},
                  "a1": {"kind": "arrow", "from": "c1", "to": "c3"}, "a2": {"kind": "arrow", "from": "c2", "to": "c3"}, "a3": {"kind": "arrow", "from": "c3", "to": "c4"},
                  "e1": {"kind": "text", "x": 960, "y": 600, "text": "엔비디아 베라 루빈 울트라의 HBM 양 축소 · PC·스마트폰 출하 2026·27년 감소", "size": 30},
                  "e2": {"kind": "text", "x": 960, "y": 720, "text": "AI 지출 중 메모리·저장장치 몫: 2027년 40% 정점 → 2030년 27%", "size": 34}},
          "beats": [{"say": "그의 사슬은 이렇습니다. 첫째, 메모리 회사들이 공장을 예상보다 빨리 늘리고 있다.", "do": ["c1"], "at": {"c1": "첫째"}},
                    {"say": "둘째, 수요 쪽에서도 덜 쓰는 신호가 있다. 엔비디아가 준비 중인 칩 베라 루빈 울트라에 들어가는 고대역폭 메모리 양이 줄고, PC와 스마트폰 출하는 2026년과 27년에 줄어든다는 겁니다.",
                     "do": ["c2", "e1"], "at": {"c2": "둘째", "e1": "베라"}},
                    {"say": "그래서 셋째, 2027년 중반이면 공급이 수요를 따라잡고, 넷째, 메모리 값이 내려간다. 화면 아래에는 그가 본 AI 지출 속 메모리 몫의 전망을 적어 두었습니다.",
                     "do": ["a1", "a2", "c3", "a3", "c4", "e2"], "at": {"c3": "셋째", "c4": "넷째", "e2": "화면"}}],
          "decide": D("explain", "motionboard", [("checklist", "고리가 앞 고리를 부르는 사슬 — 목록으로 세우면 '그래서'가 안 보임"),
                                                 ("zoomshot", "원문은 바로 앞 장면 — 여기는 이유 넷을 한 사슬로"),
                                                 ("bars", "40%→27% 하나로는 사슬의 다른 고리가 빠짐")],
                      "주장을 옮기지 말고 해부 — 애커먼의 논리 사슬(09 §1)", "월가 쪽 결론이 '공급 속도 + 수요 약화'에서 나온다는 것을 안다",
                      ["manual/09-market-daily.md#5-0"])})
S.append(zoom("src_tf", f"원문: {TF} — 'Limited Demand Visibility … Heighten Risk of DRAM Contract Price Declines in 2028'",
              [{"beat": 0, "box": box("src_tf", 0), "label": "기본: 2028년 1분기부터 계약가 하락"},
               {"beat": 1, "box": box("src_tf", 1), "label": "비관: 2027년 4분기부터 하락"}],
              [{"say": "둘 사이에 제3자도 있습니다. 대만 시장조사업체 트렌드포스는 11월 27일, 일반 D램 계약가의 오름폭이 2027년 내내 줄고, 2028년 1분기부터 모든 제품에서 내려간다고 봤습니다."},
               {"say": "더 나쁜 경우엔 2027년 4분기부터라고 했습니다. 중국 클라우드 회사들이 4분기 초부터 서버 메모리 주문을 줄였다는 것도 이유로 들었습니다."}],
              "같은 질문에 대한 제3자(시장조사) 판단 — 두 사람 사이 어디쯤인지", "월가와 경영진 사이에 시장조사의 시계가 있다는 것을 안다", situation="point"))
S.append({"type": "bars", "skin": "dark-doc", "unit": "",
          "label": "애커먼: 야후 보도(11.25) · 트렌드포스 11.27 보도자료 · 메흐로트라: 원고 '2027·28년 더 빠듯, 균형 시점 안 보임' — '2028년 뒤'는 이 채널의 읽기 · 막대 = 2026년 12월부터 개월 수(가설 환산)",
          "title": "세 개의 시계 — 수급 균형·계약가 하락·빠듯함 (지금부터 몇 달 뒤)", "emph": 0,
          "items": [{"label": "BNP 애커먼 — 수급 균형", "value": 7, "text": "2027년 중반", "t": "애커먼"},
                    {"label": "트렌드포스 비관 — 계약가 하락", "value": 10, "text": "2027년 4분기", "t": "비관"},
                    {"label": "트렌드포스 기본 — 계약가 하락", "value": 13, "text": "2028년 1분기", "t": "기본"},
                    {"label": "메흐로트라 — 2028년까지 더 빠듯", "value": 25, "text": "2028년까지 +", "t": "메흐로트라"}],
          "beats": [{"say": "세 시계를 한 줄에 놓아 보겠습니다. 애커먼은 2027년 중반, 지금부터 일곱 달쯤 뒤입니다. 트렌드포스는 나쁜 경우 2027년 4분기, 기본은 2028년 1분기."},
                    {"say": "메흐로트라는 2028년까지 더 빠듯하다고 했으니, 그의 시계로는 적어도 2028년까지입니다. 가장 이른 쪽과 늦은 쪽은 1년 넘게 벌어집니다."},
                    {"say": "지금까지를 한 줄로 정리하면, 경영진은 묶인 장부를 보고 적어도 2028년까지를, 월가는 늘어나는 공장을 보고 2027년 중반을 말합니다."}],
          "decide": D("compare", "bars", [("versus", "시계가 넷 — 좌우 둘로 못 담음"),
                                          ("timeline", "날짜 점만 찍으면 '얼마나 멀리 떨어졌나'가 약함 — 같은 눈금(개월)의 길이로"),
                                          ("checklist", "크기 차이가 뜻 — 목록보다 막대")],
                      "§5-00 승 중간 점검 한 줄 — 판의 기울기(시계 넷)를 같은 눈금에", "누가 얼마나 다른 시점을 말하는지 한눈에 본다",
                      ["manual/09-market-daily.md#5-00"])})
S.append(zoom("src_gs", f"원문: {MT} — 골드만삭스 존 권, 보고서 원문은 유료",
              [{"beat": 0, "box": box("src_gs", 2), "label": "반도체 지수 6월 고점 대비 −54%, 이익 전망은 오히려 올랐다"},
               {"beat": 1, "box": box("src_gs", 0), "label": "지금 주가 = 2027년 이익 전망 70% 삭감을 반영"},
               {"beat": 2, "box": box("src_gs", 1), "label": "이 정도 비관은 지나치다"}],
              [{"say": "월가가 모두 애커먼 편인 것도 아닙니다. 골드만삭스의 존 권은 11월 17일 보고서에서, 한국 반도체 지수가 6월 고점에서 54% 빠지는 동안 이익 전망은 오히려 올랐다고 짚었습니다."},
               {"say": "그리고 지금 메모리 주가는 2027년 이익 전망이 70% 깎이는 경우를 반영한 값이라고 계산했습니다."},
               {"say": "메모리 회사들이 2029년까지 물량이 팔렸다고 밝힌 걸 보면, 이 정도 비관은 지나치다는 판단입니다. 시장은 이미 애커먼보다도 어두운 쪽을 값에 넣었을 수 있다는 반론입니다."}],
              "애커먼 쪽에 대한 같은 무게의 반론(애널리스트 ↔ 애널리스트) — 주가가 이미 깐 것", "주가가 이미 큰 비관을 반영했다는 반대 판단을 안다"))
S[-1]["beats"][2]["say"] = "메모리 회사들이 2029년까지 물량이 팔렸다고 밝힌 걸 보면, 이 정도 비관은 지나치다는 판단입니다. 골드만의 근거도 결국 묶인 물량입니다. 경영진과 같은 쪽을 보고 있는 겁니다."

# ================================================================ 전(轉)
S.append(chapter(3, "뒤집기 — 75%가 지켜 주지 않는 것", "repeat",
                 "그럼 누가 맞을까요. 실마리는 의외로 메흐로트라 자신의 말 안에 있습니다. 계약이 왜 단단한지 설명하던 그는, 이렇게 덧붙였습니다.", "mt_price"))
S.append(bite("mt_price", MEH, MEH_ROLE, f"{OPN} · 같은 대담, 계약 조건을 설명하며",
              [{"say": "다시 오스틴의 무대입니다."}],
              "전-1 '그런데' — 말 속의 단서(일부 계약엔 가격 조건이 없다)를 본인 목소리로", "75% 약정이 값까지 묶는 건 아니라는 것을 그의 입으로 듣는다", situation="say-vs-do"))
S.append(zoom("src_cw_price", f"원문: {CW} — 원고 인용",
              [{"beat": 0, "box": box("src_cw_price", 0), "label": "2027년 생산 75% 넘게 약정"},
               {"beat": 1, "box": box("src_cw_price", 1), "label": "새 계약의 값은 지금의 시장 조건에 맞춰 (더 높게)"}],
              [{"say": "실적 원고를 전한 같은 기사에도 단서가 있습니다. 2027년 생산의 75% 넘게 약정했다는 대목과 함께,"},
               {"say": "가격이 걸린 새 계약 논의는, 지금의 시장 조건과 전망에 맞춰 더 높은 값으로 협상하고 있다고 적었습니다. 값이 시장 조건을 따른다는 뜻입니다."}],
              "말 속의 단서를 원고 원문으로 확인 — 값은 시장 조건을 따라감", "약정이 묶는 건 물량이고, 값은 계약마다 다르다는 것을 원문으로 본다", situation="say-vs-do"))
S.append({"type": "motionboard", "label": "여기서부터는 가설 — 메흐로트라 발언(일부 계약은 가격 조건 없음, 새 계약 값은 시장 조건으로) + 애커먼 '판매가 하락' 을 맞댄 이 채널의 해석",
          "title": "두 사람은 다른 숫자를 본다",
          "els": {"q": {"kind": "card", "x": 520, "y": 320, "icon": "package", "label": "물량 — 얼마나 가져가나", "value": "경영진: 75% 묶임", "w": 600},
                  "p": {"kind": "card", "x": 1400, "y": 320, "icon": "tag", "label": "값 — 얼마에 파나", "value": "월가: 균형 오면 하락", "w": 600},
                  "e1": {"kind": "text", "x": 960, "y": 560, "text": "계약의 값: 고정 · 범위 · 조건 없음 — 비중은 밝히지 않음 (확인 범위)", "size": 34},
                  "e2": {"kind": "text", "x": 960, "y": 680, "text": "물량이 묶여도, 일부 물량의 값은 시장을 따라 내려갈 수 있다", "size": 38},
                  "e3": {"kind": "text", "x": 960, "y": 800, "text": "→ 75%와 값 하락은 함께 맞을 수 있다 · 균형 시점은 하나만 맞는다", "size": 36}},
          "beats": [{"say": "여기서부터는 저희 해석입니다. 경영진이 말하는 75%는 물량, 그러니까 고객이 얼마나 가져가느냐입니다. 애커먼이 말하는 건 값, 얼마에 파느냐입니다.",
                     "do": ["q", "p"], "at": {"q": "물량", "p": "값"}},
                    {"say": "그리고 메흐로트라 스스로, 계약의 값은 고정이거나 범위가 있거나, 아예 조건이 없는 것도 있다고 했습니다. 어느 쪽이 얼마나 되는지는, 저희가 확인한 발언과 기사에는 나오지 않습니다.",
                     "do": ["e1"], "at": {"e1": "고정이거나"}},
                    {"say": "그렇다면 물량이 묶여 있어도, 가격 조건이 없는 계약과 아직 정하지 않은 물량, 새로 맺을 계약의 값은 수급이 풀리면 시장을 따라 내려갈 수 있습니다. 75%가 팔렸다는 말과 값이 내려간다는 말은 함께 맞을 수 있는 겁니다. 다만 수급이 언제 맞느냐는, 두 사람의 시계가 함께 맞을 수는 없습니다.",
                     "do": ["e2", "e3"], "at": {"e2": "물량이", "e3": "함께"}}],
          "decide": D("say-vs-do", "motionboard", [("versus", "누가 이기나의 맞대기가 아니라 '서로 다른 숫자'를 나란히 — 둘 다 맞을 수 있음까지"),
                                                   ("checklist", "두 축의 대비가 뜻 — 목록보다 두 카드"),
                                                   ("bars", "계약 값 조건의 비중이 공개되지 않아 크기로 못 그림")],
                      "전-2 ④ 우리 가설(가설 표시) + ③ — 물량과 값을 가르면 두 주장이 부딪히지 않음", "질문이 '누가 맞나'에서 '무엇을 보고 있나'로 바뀐다",
                      ["manual/09-market-daily.md#5-00"])})
S.append(bite("mt_catch", MEH, MEH_ROLE, f"{OPN} · 같은 대담 — 새 공장에 대해",
              [{"say": "그럼 값을 정할 공급, 새 공장은 어떨까요. 그는 이렇게 말했습니다."}],
              "갈리는 고리(새 공장)에 대한 당사자의 말 — '큰돈을 넣는데도 언제 따라잡을지 안 보인다'", "경영진도 새 공장에 큰돈을 넣고 있다는 것을 그의 입으로 듣는다"))
S.append(zoom("src_cw_ramp", f"원문: {CW} — 원고 인용",
              [{"beat": 0, "box": box("src_cw_ramp", 0), "label": "새 공장은 물량을 늘리는 데 시간이 걸리고"},
               {"beat": 1, "box": box("src_cw_ramp", 1), "label": "첫 생산 뒤 몇 분기가 지나서야 의미 있는 양"}],
              [{"say": "원고에도 이렇게 적었습니다. 새 D램과 낸드 공장은 물량을 늘리는 데 시간이 걸리고,"},
               {"say": "첫 생산을 하고 나서 몇 분기가 지나야 비로소 의미 있는 양이 된다."}],
              "전-3 갈리는 고리의 원문 — '새 공장 = 첫 생산 뒤 몇 분기'", "경영진의 시계가 '첫 생산'이 아니라 '의미 있는 양'에 맞춰져 있다는 것을 원문으로 본다", situation="point"))
S.append({"type": "motionboard", "label": "아이다호 첫 공장 첫 웨이퍼 2027년 중반: 회사 계획 보도(크립토브리핑 2026.7.9, 회사 원문 못 엶 — 앞서 계획은 2027년 하반기) · '몇 분기 뒤': 원고(Computerworld) · 겹침은 이 채널의 해석",
          "title": "갈리는 곳 — 새 공장의 '몇 분기'",
          "els": {"t1": {"kind": "card", "x": 420, "y": 330, "icon": "factory", "label": "2027년 중반", "value": "새 공장 첫 웨이퍼 (보도)", "w": 520},
                  "t2": {"kind": "card", "x": 1500, "y": 330, "icon": "boxes", "label": "+ 몇 분기", "value": "의미 있는 물량", "w": 480},
                  "a1": {"kind": "arrow", "from": "t1", "to": "t2", "label": "몇 분기"},
                  "e1": {"kind": "text", "x": 420, "y": 560, "text": "애커먼: 이때 균형", "size": 36},
                  "e2": {"kind": "text", "x": 1500, "y": 560, "text": "메흐로트라: 이 뒤에야", "size": 36},
                  "e3": {"kind": "text", "x": 960, "y": 740, "text": "공급 쪽 갈림: 새 공장이 첫 생산에서 '의미 있는 양'까지 걸리는 시간 · 수요 쪽: 고객이 사는 속도", "size": 34}},
          "beats": [{"say": "여기서 날짜 하나가 겹칩니다. 마이크론이 미국 아이다호에 짓는 새 공장은, 한 보도에 따르면 회사가 2027년 중반 첫 웨이퍼, 그러니까 첫 생산을 계획하고 있습니다. 앞서는 2027년 하반기였던 일정입니다. 애커먼이 균형을 말한 때와 겹칩니다.",
                     "do": ["t1", "e1"], "at": {"t1": "아이다호", "e1": "애커먼이"}},
                    {"say": "메흐로트라의 말대로라면, 그 공장이 시장을 바꿀 만한 양이 되는 건 그로부터 몇 분기 뒤입니다.",
                     "do": ["a1", "t2", "e2"], "at": {"t2": "몇 분기", "e2": "메흐로트라의"}},
                    {"say": "결국 공급 쪽에서 갈리는 건, 업계의 새 공장이 첫 생산에서 의미 있는 양이 되기까지 몇 분기가 걸리느냐입니다. 마이크론 아이다호 공장도, 다른 회사들의 새 공장도 마찬가지입니다. 그리고 수요 쪽에는, 고객이 얼마나 오래 지금 속도로 사 주느냐가 남아 있습니다.",
                     "do": ["e3"], "at": {"e3": "공급 쪽"}}],
          "decide": D("explain", "motionboard", [("timeline", "점 두 개와 그 사이 '몇 분기'가 뜻 — 카드 둘 + 화살표로 충분"),
                                                 ("map_causal", "갈래가 아니라 한 줄의 시차"),
                                                 ("bars", "'몇 분기'는 숫자로 공개되지 않아 길이로 못 그림")],
                      "전-3 갈리는 고리를 한 장면으로 — 인과의 그 고리만 밝게 (§5-00)", "누가 맞는지가 '새 공장의 몇 분기'에 달렸다는 것을 안다",
                      ["manual/09-market-daily.md#5-00"])})

# ================================================================ 결(結)
S.append(chapter(4, "그래서 언제 끝나나", "eye",
                 "처음 질문으로 돌아가겠습니다. 메모리 호황은 언제 끝날까요.", "mt_open"))
S.append({"type": "motionboard", "label": "답(조건)은 이 채널의 해석 — 애커먼: 야후 보도 · 메흐로트라: 원고·서밋 · 몇 분기: 원고(Computerworld)",
          "title": "답 — 새 공장에 달렸다",
          "els": {"q": {"kind": "card", "x": 960, "y": 250, "icon": "factory", "label": "새 공장의 물량", "value": "첫 생산 → 의미 있는 양", "w": 600},
                  "l": {"kind": "card", "x": 520, "y": 560, "icon": "fast-forward", "label": "2027년 안에 빨리 늘면", "value": "애커먼: 2027년 중반", "w": 560},
                  "r": {"kind": "card", "x": 1400, "y": 560, "icon": "hourglass", "label": "몇 분기씩 더디면", "value": "메흐로트라: 2028년까지", "w": 560},
                  "a1": {"kind": "arrow", "from": "q", "to": "l"}, "a2": {"kind": "arrow", "from": "q", "to": "r"},
                  "e1": {"kind": "text", "x": 960, "y": 790, "text": "고객이 사는 속도가 꺾이면 → 시계는 앞당겨진다", "size": 36},
                  "e2": {"kind": "text", "x": 960, "y": 900, "text": "약정 물량은 남아도, 가격이 묶이지 않은 몫의 값은 시장을 따라간다", "size": 32}},
          "beats": [{"say": "답은 새 공장에 달려 있습니다.", "do": ["q"], "at": {"q": "새 공장"}},
                    {"say": "새 공장의 물량이 2027년 안에 빨리 늘면 애커먼의 2027년 중반이, 첫 생산 뒤 몇 분기씩 더디면 메흐로트라의 2028년까지가 맞습니다.",
                     "do": ["a1", "l", "a2", "r"], "at": {"l": "빨리", "r": "더디면"}},
                    {"say": "고객이 사는 속도가 꺾이면 그 시계는 앞당겨집니다. 물량 약정은 그사이에도 남지만, 가격이 묶이지 않은 몫의 값은 그때 시장을 따라갑니다.",
                     "do": ["e1", "e2"], "at": {"e1": "꺾이면", "e2": "약정은"}}],
          "decide": D("conclusion", "motionboard", [("checklist", "답은 조건 하나에서 갈라지는 두 갈래 — 목록보다 갈래 그림"),
                                                     ("versus", "누가 이기나가 아니라 조건에 따라 누가 맞나"),
                                                     ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")],
                      "결-1·결-2 — 처음 질문에 조건으로 답하고 갈래마다 이유 (§5-00 결)", "질문의 답이 '새 공장의 몇 분기'라는 조건이라는 것을 그림으로 잡는다",
                      ["manual/09-market-daily.md#5-00"],
                      differs="2번은 질문과 결론 예고, 여기는 그 결론을 조건 두 갈래로 닫는 답 — 같은 설명 무대로 처음과 끝을 맞춤")})
S.append({"type": "checklist", "skin": "dark-doc", "g_skip": True,
          "label": "1분기 가이던스: 마이크론 9.30 실적 발표(매출 615억±15억 달러·총이익률 약 86.25%) · 실적일 12.17(미국, 보도 기준 — 한국 12.18 아침) · 무엇을 묻고 답하는지는 이 채널이 고른 것",
          "title": "12월 17일, 먼저 볼 것", "x": 150, "text_w": 880,
          "pics": [{"t": "매출", "kind": "lamps", "items": [{"t": "매출", "text": "1분기 매출 615억±15억", "icon": "receipt", "tag": "장부"},
                                                          {"t": "75%", "text": "2027 약정 비율·2028 계약", "icon": "lock", "tag": "물량"},
                                                          {"t": "값", "text": "새 계약의 값 조건", "icon": "tag", "tag": "값"},
                                                          {"t": "공장", "text": "새 공장 첫 생산·투자 일정", "icon": "factory", "tag": "몇 분기"}]}],
          "rows": [{"label": "1분기 매출이 가이던스(615억±15억 달러) 안인가", "state": "ok", "t": "매출"},
                   {"label": "2027 약정이 75%보다 늘었나, 2028 계약은 얼마나", "state": "ok", "t": "75%"},
                   {"label": "새 계약의 값 — 고정·범위가 늘었나, 값 하락 언급은", "state": "warn", "t": "값"},
                   {"label": "아이다호 첫 생산 시점·설비투자 — 당겨졌나 늦춰졌나", "state": "warn", "t": "공장"}],
          "beats": [{"say": "첫 판가름은 12월 17일, 한국 시각으로 18일 아침 마이크론 실적입니다. 먼저 실적 숫자입니다. 회사가 9월에 내놓은 1분기 매출 가이던스는 615억 달러, 위아래 15억 달러입니다. 그 안에 들어오는지가 첫 번째.", "upto": 1},
                    {"say": "두 번째는 물량, 2027년 약정이 75%보다 늘었는지와 2028년 계약이 얼마나 진행됐는지입니다. 이건 경영진 쪽 시계를 확인합니다.", "upto": 2},
                    {"say": "세 번째는 값, 새 계약에서 고정 가격이나 가격 범위가 늘었는지, 값이 꺾인다는 말이 나오는지. 네 번째는 새 공장의 첫 생산 시점과 투자 일정이 당겨졌는지입니다. 이 둘은 월가 쪽 시계를 확인합니다.", "upto": 4}],
          "decide": D("point", "checklist", [("versus", "볼 것이 넷 — 좌우 맞대기로 못 담음"),
                                             ("bars", "아직 나오지 않은 것 — 날짜와 볼 곳의 목록"),
                                             ("motionboard", "볼 것 넷이 말할 때 하나씩 켜지는 신호 그림이 뜻에 맞음")],
                      "결-3 판가름 날짜 하나 + 볼 숫자는 한 장 (§5-00 결)", "12월 17일에 무엇을 보면 누구의 시계가 맞는지 안다")})
S.append({"type": "checklist", "skin": "dark-doc", "g_skip": True, "insight": True,
          "label": "틀리는 경우는 이 채널의 해석 · 중국 클라우드 주문 축소: 트렌드포스 11.27 · SK하이닉스 2027·28 생산능력 50%+ LTA: 회사 3분기 실적 발표(10.28) · 투자 권유가 아닙니다",
          "title": "틀리는 경우, 그리고 내 계좌", "x": 150, "text_w": 880,
          "pics": [{"t": "고객", "kind": "cond", "tone": "warn", "if": ["cloud", "고객이 투자를 줄이면"], "then": ["lock", "약정도 재협상 압력"],
                    "note": "트렌드포스: 중국 클라우드 4분기 초 주문 축소"}],
          "rows": [{"label": "고객이 데이터센터 투자를 줄이면 — 약정에도 재협상 압력", "state": "warn", "t": "고객"},
                   {"label": "12월 17일 하나로 2027년 중반을 판가름할 순 없음 — 방향만", "state": "warn", "t": "방향"},
                   {"label": "SK하이닉스: 2027·28 생산능력 절반 이상 장기계약 — 같은 질문(물량 vs 값)", "state": "ok", "t": "하이닉스"}],
          "beats": [{"say": "이 그림이 틀릴 수 있는 곳도 적어 두겠습니다. 가장 큰 건 고객입니다. 트렌드포스는 중국 클라우드 회사들이 이미 서버 메모리 주문을 줄였다고 했습니다. 고객이 데이터센터 투자를 줄이면, 5년 약정도 재협상 압력을 받을 수 있습니다.", "upto": 1},
                    {"say": "그리고 12월 17일 실적 하나로 2027년 중반을 판가름할 수는 없습니다. 실적이 보여 주는 건 방향입니다.", "upto": 2},
                    {"say": "SK하이닉스나 삼성전자를 가진 분이라면, 같은 질문이 그대로 적용됩니다. SK하이닉스는 10월, 2027년과 28년 생산능력의 절반 이상을 장기계약으로 확보했다고 밝혔습니다. 물량은 묶였다는 신호입니다. 남은 건 값, 그 계약들이 값까지 묶었느냐입니다.", "upto": 3}],
          "decide": D("point", "checklist", [("versus", "갈래가 셋 — 좌우 맞대기로 못 담음"),
                                             ("bars", "조건과 결과 — 크기로 세울 숫자가 없음"),
                                             ("motionboard", "만약 → 그러면 한 칸 그림 + 목록이 조건을 나눠 보여 줌")],
                      "결-4 우리 그림의 약점 + 한국 계좌 고리(이야기가 실제로 이어짐 — 같은 장기계약 구조, 회사 발표)", "이 답이 어디서 틀릴 수 있는지, 내 하이닉스·삼성에서 무엇을 보면 되는지 안다",
                      differs="바로 앞 장면은 앞으로 나올 신호(켜지는 카드), 여기는 조건 → 결과(만약 → 그러면)")})
S.append({"type": "outro", "title": "75%는 묶였다 — 끝을 정하는 건 새 공장이 올 때의 값", "sub": "출처는 설명란에 · 투자 권유가 아닙니다",
          "beats": [{"say": "메모리 호황은 언제 끝날까요. 경영진의 말대로 2027년 물량의 4분의 3 이상은 묶였습니다. 하지만 저희가 보기에 끝을 정하는 건 물량보다 값이고, 그 값은 새 공장이 의미 있는 양을 내기 시작하는 때와 고객이 사는 속도가 만나는 곳에서 정해집니다."},
                    {"say": "그 첫 단서가 나오는 날이 12월 17일입니다."}]})

ch = 0
for i, s in enumerate(S, 1):
    if s["type"] == "chapter":
        ch = int(s["num"])
    s["id"] = i
    s["chapter"] = ch

DIFF = {
    2: "1번은 그의 결론(본인 목소리), 여기는 맞서는 판단 + 질문 + 결론 한 줄 — 원본이 없는 애커먼을 같은 화면에 세워야 해서 설명 무대",
    6: "5번은 방송에서 한 말(목소리), 여기는 실적 원고에 적힌 문장 — 글로 남은 증거는 원문 화면",
    7: "3번은 주가 세 날짜의 크기(막대), 여기는 '75%'라는 몫의 뜻 — 두 덩어리 그림",
    11: "3번은 주가 막대, 여기는 들은 세 원본을 예전 vs 지금 계약의 성격으로 정리하는 그림",
    13: "애커먼은 본인 출연 영상을 찾지 못해(팩트시트 영상 소스) 보도 원문 화면",
    14: "3번은 주가 막대, 여기는 애커먼의 이유 넷이 결론을 부르는 사슬",
    17: "골드만 보고서는 영상이 없는 글 — 보도 원문 화면",
    20: "19번은 그가 무대에서 한 말(목소리), 여기는 같은 단서가 실적 원고에도 적혀 있다는 글 원문",
    21: "19·20번은 원본 증거, 여기는 그 단서로 물량 vs 값을 가르는 이 채널의 가설 그림",
    24: "3번은 주가 막대, 여기는 같은 새 공장의 두 시점(첫 웨이퍼 → 몇 분기 뒤)을 잇는 그림",
    27: "15번은 제3자 원문, 여기는 앞으로 나올 신호 넷의 목록",
}
for s_ in S:
    if s_["id"] in DIFF and s_.get("decide"):
        s_["decide"]["differs"] = DIFF[s_["id"]]

ADD = {
    2: ("kb", "지식 카드 한 장으로는 맞서는 두 판단·질문·결론 줄이 함께 안 들어감"),
    5: ("bars", "추천이 틀림 — 본인 목소리로 들을 주장(장부 내용), 크기로 세울 숫자가 아님"),
    6: ("bars", "추천이 틀림 — 숫자가 아니라 원고 문장이 증거"),
    11: ("kb", "지식 카드는 한 개념 풀이 — 여기는 예전 vs 지금 두 계약의 대비 + 고리 결론"),
    13: ("journey", "추천이 틀림 — 장소 이동이 아니라 보고서 문장"),
    14: ("kb", "카드 한 장으로는 이유 넷이 결론을 부르는 사슬이 안 보임"),
    15: ("bars", "추천이 틀림 — 시점 문장이 증거, 크기 비교는 16번 막대에서"),
    16: ("kb", "시점 넷의 거리 비교 — 카드보다 같은 눈금의 막대"),
    20: ("bars", "추천이 틀림 — 원고 문장이 증거"),
    23: ("bars", "추천이 틀림 — '몇 분기'는 숫자로 공개되지 않은 원고 문장"),
    21: ("bignum", "75% 하나만 띄우면 물량과 값이 다른 숫자라는 대비가 사라짐"),
    26: ("bars", "추천이 틀림 — 조건에 따른 두 갈래, 크기로 세울 숫자가 없음"),
    28: ("cutaway3d", "추천이 틀림 — 기계 구조가 아니라 조건과 계좌의 목록"),
}
for s_ in S:
    if s_["id"] in ADD and s_.get("decide"):
        a, b = ADD[s_["id"]]
        s_["decide"]["over"].append({"id": a, "why_not": b})

cuts = {}
for s in S:
    if s["type"] == "bite":
        cuts[str(s["id"])] = [CUTS[s["clip"]["src"]]]
(P / "02_script/cuts.json").write_text(json.dumps(cuts, ensure_ascii=False, indent=1), encoding="utf-8")

footage = {}
for k, (f, a, b, _) in CLIPS.items():
    tx = f.endswith("-f_cCCYMwYw.mp4")
    footage[k] = {"file": f"{k}.mp4", "url": TX_URL if tx else CN_URL, "start": mmss(a), "end": mmss(b),
                  "who": "개빈 베이커" if k == "baker_q" else MEH, "rights": "broadcast",
                  "credit": TX_CREDIT if tx else CN_CREDIT, "title": TX_TITLE if tx else CN_TITLE,
                  "date": "2026-11-20 공개(현지, 서밋 11월 중순)" if tx else "2026-10-01 (현지)"}
DOCS = {"src_cw": (CW, "https://computerworld.com/article/4229635/memory-squeeze-set-to-tighten-through-2028-micron-says-3.html", "Memory squeeze set to tighten through 2028, Micron says", "2026-10-01"),
        "src_cw_ramp": (CW, "https://computerworld.com/article/4229635/memory-squeeze-set-to-tighten-through-2028-micron-says-3.html", "Memory squeeze set to tighten through 2028, Micron says", "2026-10-01"),
        "src_cw_price": (CW, "https://computerworld.com/article/4229635/memory-squeeze-set-to-tighten-through-2028-micron-says-3.html", "Memory squeeze set to tighten through 2028, Micron says", "2026-10-01"),
        "src_bnp": (YH, "https://finance.yahoo.com/markets/stocks/articles/micron-stock-just-got-brutal-114708173.html", "Micron Stock Just Got a Brutal Downgrade -- BNP Paribas Slashes Price Target 54%", "2026-11-25"),
        "src_gs": (MT, "https://www.mt.co.kr/en/stock/2026/11/18/2026111813420114599", "Goldman Sachs cuts KOSPI target to 7,500 from 12,000; What changed?", "2026-11-18"),
        "src_tf": (TF, "https://www.trendforce.com/presscenter/news/20261127-13327.html", "Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028", "2026-11-27")}
for k, (who, url, title, date) in DOCS.items():
    footage[k] = {"file": f"{k}.mp4", "url": url, "who": who.split(" ")[0], "credit": f"{who} 원문 화면 · 인용",
                  "license": "인용 · 공개 자료 일부", "rights": "quote", "cover": False, "title": title, "date": date}

TITLE = "마이크론 CEO \"2027·28년은 더 빠듯\" vs 월가 \"2027년 중반 균형\" — 메모리 호황, 언제 끝나나"
brief = {
    "brand": "market", "line": "ch-market-daily", "series": "이어 읽는 시장",
    "depth": "쌓임형 인사이트 맞대기 — 경영진 판단(메흐로트라, 원본 발언 6구간) ↔ 애널리스트 판단(애커먼) + 반론(골드만 권) + 제3자(트렌드포스)",
    "hub_event": {"name": "BNP 애커먼 마이크론 강등(11/24) vs 메흐로트라 '2027·28 더 빠듯'(9/30 원고·11월 서밋) — 12/17 실적 전 고점 논쟁",
                  "keyword": "메모리 고점 · 마이크론 · 2027 피크아웃 · 장기계약 · SK하이닉스",
                  "date": "2026-11-24 (현지)", "move": "MU 6/25 1,213.56 → 11/25 601.25 → 12/1 731.58달러", "source": "https://finance.yahoo.com/markets/stocks/articles/micron-stock-just-got-brutal-114708173.html"},
    "desire": "메모리 호황이 언제 끝나는지, 경영진과 월가 중 누구 말을 믿어야 하는지 근거로 알고 싶다 (하이닉스·삼성·마이크론 보유)",
    "trigger": "12/1 마이크론 +5.96%·하이닉스 자사주 속도 두 배로 고점 논쟁 재점화, 12/17 마이크론 실적",
    "why_now": "핫 키워드: '메모리 고점·2027 피크아웃' (11/25 BNP 강등 보도, 국내 매체 다수) · 12/17 마이크론 실적 · 시청자 질문 '75% 팔렸다는데?'(12-02 장부) · 우리 채널 메모리 줄기 편(11/22) 이어짐",
    "viewer_question": "마이크론 CEO 는 2027·28년이 더 빠듯하다는데 월가는 왜 2027년 중반 균형이라 하나 — 메모리 호황은 언제 끝나나",
    "question_type": "전망", "mood": ["궁금", "경계"],
    "topic": "경영진(메흐로트라)의 장부 근거(5년 계약·75% 약정)와 월가(애커먼)의 공급 속도 근거를 해부하고, 둘이 물량 vs 값이라는 다른 숫자를 보며, 갈리는 고리가 새 공장의 '첫 생산 뒤 몇 분기'임을 보여 줌",
    "known": ["메모리 값이 올랐다", "마이크론 목표가가 반토막 났다", "2027년 물량 75%가 팔렸다"],
    "new_angle": "75% 약정은 물량이지 값이 아니다(본인: 일부 계약은 가격 조건 없음) — 경영진은 물량을, 월가는 값을 보고 있어 둘 다 맞을 수 있다. 갈리는 건 새 공장(아이다호 2027 중반 첫 웨이퍼, 보도)이 의미 있는 양이 되는 '몇 분기'",
    "our_angle": "본인 발언 6구간(서밋·CNBC) + 원고·보도 원문 확대 → 75%의 뜻(시청자 질문) → 애커먼 사슬 → 세 시계 → 골드만 반론 → 전: 가격 조건 없는 계약 + 물량 vs 값 → 새 공장 몇 분기 → 12/17 볼 것",
    "korea_tie": "SK하이닉스·삼성전자 보유 계좌 — 하이닉스도 2027·28 생산능력 50%+ LTA(10/28 회사 발표), 같은 질문(물량 vs 값)",
    "driver": {"type": "인물", "why": "이름 있는 CEO 의 원본 발언 + 이름 있는 애널리스트 두 명의 맞서는 판단 + 시장조사 보도자료", "angle": "주장 해부 + 말 속의 단서 + 판가름 날짜"},
    "visual_sources": ["TomorrowX 서밋 공식 영상(iConnections)", "CNBC Television 공식", "Computerworld·야후·머니투데이 원문", "트렌드포스 보도자료", "야후 종가"],
    "candidates": [{"topic": "메모리 고점 2027 (선택)", "why": "판단 단계(12-02 08:40) '만듦'"},
                   {"topic": "#15 마벨 머피", "why": "11/28 광학 편과 같은 줄기, 맞서는 판단 없음 — 지켜봄"},
                   {"topic": "#1 차마스 vs 셰리든", "why": "AI 빚 축 반복·셰리든 반복 — 지켜봄"}],
    "audience": "SK하이닉스·삼성전자·마이크론을 가진 한국 개인 투자자",
    "score": {"desire": 3, "clarity": 3, "timeliness": 3, "demand": 3, "visuals": 3, "angle": 3},
    "demand_evidence": [{"kind": "news", "detail": "BNP 강등·목표가 반토막 보도(11/25), 국내 '메모리 고점' 기사 다수", "url": "https://finance.yahoo.com/markets/stocks/articles/micron-stock-just-got-brutal-114708173.html"},
                        {"kind": "youtube", "detail": "다른 채널 메모리 편 댓글 '75% 팔렸다는데'·'계약 깰 수 있나'(시청자 질문 장부 12-02)", "url": TX_URL}],
}
(P / "01_research/topic_brief.json").write_text(json.dumps(brief, ensure_ascii=False, indent=1), encoding="utf-8")

H = {
    "asof": "2026년 12월 1일",
    "opinion_tag": False,
    "title": TITLE,
    "brand": "market",
    "zoom": "off",
    "core_message": "마이크론 CEO 메흐로트라는 9/30 원고와 11월 서밋에서 2027·28년 수급이 2026년보다 훨씬 빠듯하고 균형 시점이 안 보인다고 했다(2027 생산 75%+ 약정, 5년 take-or-pay 계약). BNP 애커먼은 11/24 업계 증설 가속·수요 약화로 빠르면 2027년 중반 균형 → 판매가 하락을 이유로 목표가를 1,700→775달러로 낮췄다. 골드만 권은 주가가 이미 2027 이익 70% 삭감을 반영했다고 반박, 트렌드포스는 계약가 하락을 2028년 1분기(비관 2027년 4분기)로 본다. 두 판단은 다른 숫자를 본다 — 경영진은 물량(약정), 월가는 값(본인 말로 일부 계약은 가격 조건이 없다). 갈리는 건 새 공장(아이다호 첫 웨이퍼 2027년 중반, 보도)이 첫 생산 뒤 의미 있는 양이 되기까지의 '몇 분기'. 첫 판가름은 12/17 마이크론 실적(가이던스 615억±15억, 약정 비율, 값 조건, 새 공장 일정).",
    "question": "마이크론 CEO 는 2027·28년이 더 빠듯하다는데, 월가는 왜 2027년 중반 균형이라 하나 — 메모리 호황은 언제 끝나나",
    "logic": [
        "기: 메흐로트라 결론 발언 → 며칠 뒤 BNP 애커먼 강등 → 질문 → 결론 먼저(물량 vs 공장·값, 12/17) → 판돈(MU 반토막·반등)",
        "승1) 경영진의 장부: CNBC 발언(수요 못 채움·2031 연장) → 원고 원문(훨씬 빠듯·균형 안 보임·새 클린룸 단서) → 75%의 뜻(시청자 질문) → 베이커의 의심 → 5년 계약의 답 → 못 빠져나간다 → 정리",
        "승2) 월가의 계산: BNP 원문 → 애커먼 사슬 → 트렌드포스 → 세 시계(중간 점검) → 골드만 반론(70%)",
        "전) 메흐로트라 '일부 계약은 가격 조건 없음' + 원고 '새 계약 값은 시장 조건' → 물량 vs 값(둘 다 맞을 수 있다, 가설) → '큰돈을 넣는데도 안 보인다' → 원고 '첫 생산 뒤 몇 분기' → 갈리는 고리 = 새 공장의 몇 분기",
        "결) 조건부 답 → 12/17 볼 것 넷 → 틀리는 경우·하이닉스 → 답 한 줄"],
    "compare_to": [
        {"value": "2027년 생산 약정 75%+", "to": "'완판'(100%)이 아님 — 나머지 25% 이하는 미정, 고객 요구는 그보다 많았음(본인)"},
        {"value": "BNP 목표가 775달러", "to": "직전 1,700달러의 절반 이하(−54%), 12/1 종가 731.58달러"},
        {"value": "애커먼 균형 2027년 중반", "to": "BNP 이전 전망 2028년 중반보다 1년 이름 · 트렌드포스 기본 2028년 1분기"}],
    "analogies": [
        {"a": "take-or-pay 약정", "b": "헬스장 연간 회원권 — 덜 가도 돈은 냄(물량은 묶이지만, 다음 해 회비는 그때 정함)"},
        {"a": "새 공장의 '몇 분기'", "b": "새 식당 개업일 vs 손님이 꽉 차는 날 — 문을 연 날과 매출이 붙는 날은 다르다"},
        {"a": "물량 vs 값", "b": "배추 밭떼기 계약 — 얼마나 가져갈지는 정했어도 값을 정하지 않았으면 시세를 따른다"}],
    "past_cases": [
        {"case": "베이커: '27년 동안 모든 장기계약은 깨지거나 회사 목에 걸린 짐이 됐다'(서밋)", "lesson": "예전 1년 계약은 고객 전망이 바뀌면 끝 — 이번엔 5년·선불이라는 게 경영진의 반론"}],
    "glossary": [
        {"term": "장기공급계약(LTA)·전략 고객 계약(SCA)", "plain": "몇 년 치 메모리를 미리 사고팔기로 한 계약 — 마이크론은 다년 계약을 SCA 라 부름"},
        {"term": "take-or-pay", "plain": "약정한 물량을 덜 가져가도 정한 돈은 내는 조건"},
        {"term": "수급 균형", "plain": "공급과 수요가 맞아 값이 더 오르지 않는 상태 — 그 뒤엔 값이 내려가기 쉬움"},
        {"term": "클린룸", "plain": "반도체를 만드는 먼지 없는 공장 공간 — 장비를 채워야 생산"},
        {"term": "웨이퍼", "plain": "칩을 찍어 내는 둥근 실리콘 판 — '첫 웨이퍼'는 새 공장의 첫 생산"},
        {"term": "가이던스", "plain": "회사가 미리 내놓은 다음 분기 실적 전망"},
        {"term": "HBM(고대역폭 메모리)", "plain": "AI 칩 옆에 쌓아 붙이는 빠른 메모리"}],
    "package": {
        "title": TITLE,
        "title_options": [
            TITLE,
            "메흐로트라 \"75%는 팔렸다\" — 그런데 월가는 왜 목표가를 반토막 냈나",
            "\"2028년까지 빠듯\" vs \"2027년 중반 균형\" — 마이크론 실적 12월 17일, 하이닉스·삼성은?"],
        "title_why": ["이름(직함) + 따옴표 발언(원고 'much tighter in calendar 2027 and 2028') + 맞서는 판단 + 질문 (09 §5-00·ops E3)",
                      "본인 목소리 발언('75% of our 2027 is sold out', 서밋) + 반전 숫자(1,700→775)",
                      "두 따옴표 맞대기 + 판가름 날짜 + 한국 계좌"],
        "thumb_test": ["A", "B", "C"],
        "tags": ["마이크론", "메모리 고점", "SK하이닉스", "삼성전자", "산제이 메흐로트라", "Micron", "MU", "D램", "HBM", "메모리 반도체",
                 "반도체 주식", "장기공급계약", "BNP파리바", "골드만삭스", "트렌드포스", "메모리 슈퍼사이클", "마이크론 실적", "미국 주식", "피크아웃"],
        "hashtags": ["마이크론", "메모리반도체", "SK하이닉스"],
        "thumbnails": [{"id": k, "name": n, "layout": "composite", "file": f"05_edit/thumbnail_{k}.png", "why": [w], **ex} for k, n, w, ex in (
            ("A", "인물 — 메흐로트라 + '2027·28년 더 빠듯' + 월가 '2027 중반'", "당사자 얼굴 + 원문 발언 + 맞서는 판단 (제목 1번과 같은 말)", {"person": {"name": "산제이 메흐로트라", "role": "마이크론 CEO"}, "top": "마이크론 CEO \"더 빠듯\"", "lines": ["월가는 \"2027 중반\"", "누가 맞나"]}),
            ("B", "인물 — 메흐로트라 + '75% 팔렸다는데 목표가 반토막'", "본인 발언 + 반전 숫자", {"person": {"name": "산제이 메흐로트라", "role": "마이크론 CEO"}, "top": "\"75%는 팔렸다\"", "lines": ["그런데 목표가", "1,700→775달러"]}),
            ("C", "인물 — 메흐로트라 + '메모리 호황 언제 끝나나'", "영상의 질문 한 줄 + 판가름 날짜", {"person": {"name": "산제이 메흐로트라", "role": "마이크론 CEO"}, "top": "메모리 호황", "lines": ["언제 끝나나", "12월 17일"]}))],
        "thumb_pick": "A",
        "thumb_pick_why": "제목 1번(이름 + 따옴표 '더 빠듯' vs '2027 중반')과 같은 말 — ops/next E3",
        "thumb_note": "확정 스타일(Noto Sans KR Black·외곽선 없음·주어+주장 두 줄) — 02_script/make_thumbs.py · 사진: 서밋 원본 정지 화면"},
    "scenes": S,
    "footage": footage,
    "direction": {
        "pick": "hybrid-causal — 원본 발언(서밋·CNBC) 중심, 원고·보도는 원문 확대(zoomshot), 해설은 문장을 연기하는 설명 무대, 사진 장 표지, dark-doc",
        "over": [{"id": "docu", "why_not": "레퍼런스 형식을 먼저 고른 다큐 판은 기각(v127) — 이 편은 두 사람의 판단 맞대기"},
                 {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                 {"id": "moneycrew", "why_not": "평면 인포그래픽만으로는 본인 목소리·원문 증거를 못 보임"}],
        "vocabulary": ["bite", "zoomshot", "motionboard", "chapter", "bars", "chart", "checklist", "outro"],
        "refs": ["manual/09-market-daily.md#5-00", "manual/09-market-daily.md#5-00-1", "recipe:hybrid-causal"],
        "why": "질문이 '누가 맞나(언제 끝나나)'라서, 경영진은 본인 목소리로·월가는 원문으로 같은 깊이로 세우고, 전에서 말 속의 단서(가격 조건 없는 계약)로 두 판단이 다른 숫자를 본다는 것을 보여야 한다",
        "intent": "시청자는 경영진=물량, 월가=값이고 갈리는 건 새 공장의 '몇 분기'라는 것, 그리고 12/17 에 볼 네 가지를 들고 간다"},
}
(P / "02_script/hybrid.json").write_text(json.dumps(H, ensure_ascii=False, indent=1), encoding="utf-8")
(P / "edit.yaml").write_text("# 심층 (market) — 메모리 고점 2027: 메흐로트라 vs BNP 애커먼 (2026-12-02, 판단 → PC 제작)\nedit:\n  style: hybrid\n  style_ref: hybrid\n  family: source\nchannel: ch-market-daily\nformat: longform\n", encoding="utf-8")
nar = []
for s in S:
    for b in s.get("beats", []):
        nar.append(f"[{s['id']} {s['type']}] {b['say']}")
    if s["type"] == "bite":
        for e, k in SUBS[s["clip"]["src"]]:
            nar.append(f"[{s['id']} bite {s['who']}] {k}  ({e})")
(P / "02_script/narration.txt").write_text("\n".join(nar), encoding="utf-8")
print(len(S), "장면 ·", sum(len(b["say"]) for s in S for b in s.get("beats", [])), "자 · 원본", sum(c[2] - c[1] for c in CLIPS.values()), "초")
