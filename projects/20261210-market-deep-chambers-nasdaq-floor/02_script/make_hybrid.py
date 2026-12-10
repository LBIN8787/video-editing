"""체임버스 편 — hybrid.json · cuts.json · 발언 구간 mp4 만들기 (2026-12-10, PC 제작 단계).

실행: python projects/20261210-market-deep-chambers-nasdaq-floor/02_script/make_hybrid.py
근거: 01_research/factsheet.md · 받아쓰기(faster-whisper small.en, 단어 시각) 04_assets/footage/_src/oBl7ZUyCUbU.tr.json · 워시는 같은 날 워시 편 폴더의 받아쓰기
원본: ① David Lin 방송(제3자, broadcast: 구간 20초·합 75초 이내) ② 연준 공식 유튜브 기자회견(public)
틀: 20261210-market-deep-warsh-hike-2027/02_script/make_hybrid.py (장면 필드 모양)
"""
import json
import subprocess
from pathlib import Path

P = Path(__file__).resolve().parents[1]
REPO = P.parents[1]
FD = P / "04_assets/footage"
SRC = FD / "_src"
WP = REPO / "projects/20261210-market-deep-warsh-hike-2027/04_assets/footage/_src"

CH = {"id": "oBl7ZUyCUbU", "file": SRC / "oBl7ZUyCUbU.mp4", "tr": SRC / "oBl7ZUyCUbU.tr.json",
      "who": "클렘 체임버스", "role": "투자 분석가", "rights": "broadcast",
      "credit": "David Lin 유튜브 채널 · 'Apocalyptic Crash': Markets Face 50% Downside… (2026.11.26 공개)",
      "title": "'Apocalyptic Crash': Markets Face 50% Downside, It's Not Over… | Clem Chambers | David Lin",
      "date": "2026-11-26 (현지 추수감사절)", "license": "제3자 방송(broadcast) · 구간 20초 이내 · 출처 표시"}
WS = {"id": "R5bWNkOOVY", "yt": "_R5bWNkOOVY", "file": WP / "R5bWNkOOVY.mp4", "tr": WP / "R5bWNkOOVY.tr.json",
      "who": "케빈 워시", "role": "연준(Fed) 의장", "rights": "public",
      "credit": "연준(Federal Reserve) 공식 유튜브 채널 · FOMC 기자회견 2026.12.09 (현지) · 미 연방정부 저작물",
      "title": "FOMC Press Conference, December 9, 2026", "date": "2026-12-09 (현지)",
      "license": "미 연방정부 저작물 · 공식 채널 · 출처 표시"}

_W = {}


def words(S):
    if S["id"] not in _W:
        _W[S["id"]] = [w for s in json.loads(S["tr"].read_text(encoding="utf-8")) for w in s["words"]]
    return _W[S["id"]]


def norm(x):
    return "".join(c for c in x.lower() if c.isalnum())


def t_of(S, first, near):
    c = [w for w in words(S) if abs(w["s"] - near) < 1.2 and norm(w["w"]) == norm(first)]
    if not c:
        c = [w for w in words(S) if abs(w["s"] - near) < 3.0 and norm(w["w"]).startswith(norm(first))]
    return min(c, key=lambda w: abs(w["s"] - near))["s"] if c else near


def end_of(S, hint):
    c = [w["e"] for w in words(S) if w["s"] < hint]
    return c[-1]


footage, CUTS, scenes = {}, {}, []


def jclip(S, key, subs, end_hint, maxlen):
    times = [t_of(S, f, n) for f, n, _, _ in subs]
    a, b = times[0], end_of(S, end_hint)
    pa, pb = max(0.0, a - 0.5), b + 0.5
    assert pb - pa <= maxlen, (key, pb - pa)
    footage[key] = {"file": f"{key}.mp4", "url": f"https://www.youtube.com/watch?v={S.get('yt', S['id'])}&t={int(pa)}",
                    "start": f"{int(pa // 60)}:{pa % 60:04.1f}", "end": f"{int(pb // 60)}:{pb % 60:04.1f}",
                    "who": S["who"], "rights": S["rights"], "credit": S["credit"], "title": S["title"],
                    "date": S["date"], "license": S["license"]}
    out = FD / f"{key}.mp4"
    if not out.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{pa:.2f}", "-i", str(S["file"]), "-t", f"{pb - pa:.2f}",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", str(out)], check=True)
    sub = [{"t": round(times[k] - a, 2), "en": en, "ko": ko} for k, (_, _, en, ko) in enumerate(subs)]
    return {"src": key, "lang": "en", "cuts": [{"find": u["en"], "ko": u["ko"]} for u in sub]}, \
        [{"key": sub[0]["en"], "start": round(a - pa, 2), "end": round(b - pa, 2), "score": 1, "subs": sub}], round(pb - pa, 1)


def add(sc, ch, cut=None):
    sc["chapter"] = ch
    sc["id"] = len(scenes) + 1
    scenes.append(sc)
    if cut:
        CUTS[str(sc["id"])] = cut


def D(situation, pick, why, intent, refs=None, over=(), differs=None):
    d = {"situation": situation, "pick": pick, "why": why, "intent": intent,
         "refs": refs or ["manual/templates/market-analysis.md#4"], "over": [{"id": a, "why_not": b} for a, b in over]}
    if differs:
        d["differs"] = differs
    return d


BITE_OVER = [("quote", "원본 영상이 있어 본인 목소리로 — 글 카드는 원본이 없을 때만"),
             ("motionboard", "설명 무대가 먼저 오면 내레이션이 주장을 대신 요약하게 됨 — 발언 → 의문 → 설명")]
LAB_C = "David Lin 방송 (2026.11.26 공개 · 방송이 말한 전날 = 11.25) · 의견이며 사실이 아닙니다 · "
LAB_W = "연준 공식 채널 · FOMC 기자회견 (2026.12.09 현지, 한국 12.10 04:30) · "
TOTAL_C = [0.0]


def bite(S, key, subs, end_hint, pre, label, why, intent, ch, maxlen=20.0, hold=None, vf=None):
    clip, cut, ln = jclip(S, key, subs, end_hint, maxlen)
    if S is CH:
        TOTAL_C[0] += ln
    lab = (LAB_C if S is CH else LAB_W) + label
    if S is CH:   # 분할 화면(진행자 왼쪽·체임버스 오른쪽·TDLR 로고)이면 체임버스 쪽만 잘라 위로, 전체 화면이면 그대로 줄여 — 아래는 우리 자막 자리
        clip["vf"] = vf or "crop=556:604:660:76,scale=-2:936,pad=1920:1080:(ow-iw)/2:0:color=0x15171c"
    add({"type": "bite", "insight": True, "who": S["who"], "role": S["role"], "label": lab,
         "clip": clip, "show_en": True, "beats": [dict({"say": pre}, **({"hold": hold} if hold else {}))],
         "decide": D("said", "bite", why, intent, None, BITE_OVER)}, ch, cut)


# ═════════════ 기 — 결론 발언으로 열기 ═════════════
bite(CH, "c_v", [
    ("I'm", 1746.3, "I'm suspecting we'll get a V-shaped bottom because it'll be an intervention.", "개입이 있을 테니 V자 바닥이 나올 거라고 짐작합니다."),
    ("And", 1749.9, "And if it isn't a V-shaped bottom, it will be a W-shaped bottom.", "V자가 아니면 W자 바닥이 되겠지요."),
    ("But", 1753.5, "But nonetheless, liquidity will be made available to stop assets cratering from here.", "어쨌든 자산이 여기서 더 무너지지 않게 유동성이 공급될 겁니다.")], 1759.5,
    "2026년 미국 추수감사절에 올라온 방송입니다. 투자 분석가 클렘 체임버스는 나스닥이 크게 흔들린 직후, 확률의 문제라 확신은 없다면서도 바닥이 어떤 모양일지 이렇게 말했습니다.",
    "입장: 개입이 오니 V자 바닥(아니면 W자), 유동성이 공급된다",
    "기 = 결론이 분명한 이름 있는 사람의 말로 연다 — 방송의 낙관 쪽 결론(V자 바닥)을 본인 목소리로", "첫 장면: 체임버스의 결론 발언(개입 → V자)", 0, hold="원음 앞 소개 한 문장 — 바로 발언이 이어지는 자리, 이 박자에 바꿀 화면 없음")

bite(CH, "c_hundred", [
    ("I", 1438.9, "I would say there's probably only 100 companies in the S&P 500 that would survive an environment where they couldn't borrow money.", "돈을 빌릴 수 없는 환경에서 살아남을 회사는 S&P 500 에서 아마 100곳뿐일 겁니다."),
    ("They'd", 1448.4, "They'd all go.", "나머지는 다 사라집니다.")], 1449.5,
    "같은 방송에서 그는 정반대 쪽 말도 했습니다. AI 데이터센터를 짓는 초대형 기업들, 영어로 하이퍼스케일러가 돈줄을 쥐는 문제를 말하던 중입니다.",
    "입장: 돈을 못 빌리는 환경이면 S&P 500 중 100곳만 산다(본인 어림)",
    "그와 부딪히는 말 = 같은 사람의 비관 쪽 결론 — 같은 방송 안에서 정반대로 읽히는 두 말을 연달아", "질문의 긴장: 같은 사람의 비관 발언", 0)

add({"type": "motionboard", "title": "한 사람, 두 말 — 갈림은 하나",
     "label": "체임버스: David Lin 방송 2026.11.26 · 100곳은 본인 어림이며 근거 제시 없음 · 연준 12.9 성명·기자회견은 이 영상 2장 · 아래 갈림길과 결론은 이 채널의 해석(가설)",
     "els": {
         "me": {"kind": "person", "x": 330, "y": 470, "name": "클렘 체임버스", "role": "투자 분석가"},
         "q": {"kind": "text", "x": 1180, "y": 200, "text": "당국이 돈줄을 채워 주나?", "size": 58},
         "v": {"kind": "card", "x": 900, "y": 420, "icon": "trending-up", "label": "채워 주면", "value": "V자 바닥", "w": 440},
         "f": {"kind": "card", "x": 1400, "y": 420, "icon": "lock", "label": "안 채워 주면", "value": "신용 경색 · 100곳만 생존", "w": 440},
         "a": {"kind": "card", "x": 1150, "y": 780, "icon": "target", "label": "12월 9일 연준", "value": "금융여건을 조여야 한다", "w": 700}},
     "beats": [
         {"say": "한 사람이 한 방송에서, 한쪽으로는 바닥이 V자일 거라 하고 다른 쪽으로는 100곳만 산다고 합니다. 모순처럼 들립니다.",
          "do": ["me", "v", "f"], "at": {"me": "한 사람이", "v": "V자일", "f": "100곳만"}},
         {"say": "이 영상의 질문은 하나입니다. 지금 나스닥이 흔들릴 때, 당국이 막아 줄 것을 믿어도 되는가.",
          "do": ["q"], "at": {"q": "질문은"}},
         {"say": "먼저 우리의 답부터 말씀드리겠습니다. 가설입니다. 지금까지 확인된 당국의 말로는, 나스닥이 빠졌다는 이유만으로 막아 줄 거라는 기대의 근거는 약합니다. 그의 두 말은 모순이 아니라 한 갈림길입니다. 당국이 돈줄을 채우면 V자, 안 채우면 돈 빌릴 곳이 말라 버리는 신용 경색입니다. 그런데 12월 9일 연준 의장은 오히려 금융여건, 곧 돈을 빌리고 투자하기 쉬운 정도를 조여야 한다고 했습니다.",
          "do": ["a"], "at": {"a": "12월 9일"},
          "hold": "열기의 답 박자 — 결론 문장을 끝까지 듣는 곳, 갈림길 두 카드는 이미 놓여 있음"}],
     "decide": D("explain", "motionboard", "열기의 마지막 — 질문 한 줄과 결론을 먼저, 이어지는 장에서 하나씩 근거를 대기 위한 지도(갈림길 두 카드 + 연준 한 줄)",
                 "시청자가 질문·갈림길·결론을 한 화면에서 쥐고 1장으로 간다", None,
                 [("checklist", "목록은 갈림길(채우나 안 채우나)의 갈래가 안 보임"), ("bignum", "큰 숫자 하나로는 두 말의 긴장이 안 보임")])}, 0)

# ═════════════ 승 1 — 그의 사슬: 돈은 줄 서서 받는다 ═════════════
add({"type": "chapter", "num": "1", "title": "그의 사슬: 돈은 줄 서서 받는다", "icon": "layers", "look": "photo", "bg": "photo", "bg_src": "c_queue",
     "beats": [{"say": "먼저, 체임버스가 이 두 말을 어떻게 한 줄로 잇는지부터 보겠습니다."}]}, 1)

bite(CH, "c_queue", [
    ("You", 1528.0, "You ain't going to get any when you get to the front of the queue because it's all gone.", "줄 맨 앞에 가 봤자 이미 다 없어졌을 겁니다."),
    ("I'll", 1530.9, "I'll take the lot. You got money? I'll take it all.", "내가 다 가져가겠다, 돈 있느냐, 전부 가져가겠다는 겁니다."),
    ("And", 1534.7, "And that means extra money needs to be supplied. If it ain't supplied everybody behind them is going to die.", "그러니 돈이 추가로 공급돼야 합니다. 공급이 안 되면 그들 뒤에 선 모두가 죽습니다."),
    ("That's", 1542.3, "That's what's at risk, and therefore you get a massive crash because there's no money.", "그게 걸린 겁니다. 돈이 없으니 큰 폭락이 오는 겁니다.")], 1545.95,
    "그의 사슬은 줄 서기입니다. 돈을 빌리는 줄 맨 앞에는 AI 데이터센터를 짓는 초대형 기업들이 서 있다고 합니다. 그 줄 이야기의 끝은 이렇습니다.",
    "입장: 앞줄이 돈을 다 가져가면 뒷줄은 죽는다, 그래서 돈이 더 공급돼야 한다",
    "근거 — 두 말을 잇는 사슬의 핵심 고리를 본인의 말로(앞줄이 가져가면 뒷줄이 죽는다 → 그래서 공급)", "사슬의 핵심: 앞줄과 뒷줄", 1, vf="scale=1664:936,pad=1920:1080:128:0:color=0x15171c")

add({"type": "motionboard", "title": "돈을 빌리는 줄 — 앞줄이 가져가면 뒷줄 몫이 줄어듭니다",
     "label": "체임버스: David Lin 방송 2026.11.26 · 줄 비유와 '당국이 채우면' 갈래는 그의 설명을 쉽게 옮긴 것 · 100곳은 본인 어림이며 근거 제시 없음 · 하이퍼스케일러 = 대형 클라우드·AI 데이터센터 기업",
     "els": {
         "front": {"kind": "person", "x": 260, "y": 340, "name": "앞줄", "role": "초대형 AI 투자 기업"},
         "back": {"kind": "person", "x": 260, "y": 720, "name": "뒷줄", "role": "보통 기업"},
         "pool": {"kind": "card", "x": 1450, "y": 330, "icon": "dollar-sign", "label": "빌릴 수 있는 돈", "value": "한정돼 있다", "w": 520},
         "bp": {"kind": "brush", "pts": [[1190, 540], [1710, 540]], "width": 44},
         "a1": {"kind": "arrow", "from": "pool", "to": "front", "label": "먼저 가져감"},
         "a2": {"kind": "arrow", "from": "pool", "to": "back", "label": "남는 몫"},
         "v": {"kind": "card", "x": 860, "y": 790, "icon": "trending-up", "label": "당국이 돈을 더 채우면", "value": "뒷줄도 받아 V자 바닥", "w": 560},
         "f": {"kind": "card", "x": 1500, "y": 790, "icon": "lock", "label": "안 채우면", "value": "뒷줄 질식 · 그의 어림 '100곳'", "w": 560}},
     "beats": [
         {"say": "돈을 빌리는 줄이라고 생각하면 쉽습니다. 맨 앞에는 AI 데이터센터에 큰돈을 쏟는 초대형 기업들이 서 있고, 뒤에는 보통 기업들이 서 있습니다. 빌릴 수 있는 돈이 한정돼 있다면, 앞줄이 먼저 가져가는 만큼 뒷줄의 몫이 줄어듭니다.",
          "do": ["front", "back", "pool", "bp", "a1", "a2"], "at": {"front": "맨 앞에는", "back": "뒤에는", "pool": "한정돼", "bp": "한정돼", "a1": "먼저 가져가는", "a2": "뒷줄의 몫이"}},
         {"say": "그의 말을 이으면, 두 말은 한 문장이 됩니다. 당국이 돈을 더 채우면 뒷줄도 받아서 V자 바닥이 나오고, 채우지 않으면 뒷줄이 질식합니다. 100곳만 산다는 숫자는 그의 어림이고, 근거는 방송에서 나오지 않았습니다.",
          "do": ["v", "f"], "at": {"v": "채우면", "f": "채우지 않으면"}}],
     "decide": D("explain", "motionboard", "'두 말이 어떻게 이어지나'는 돈이 줄 서서 나뉘는 구조 — 말하는 동사(가져가고·남고·채우고)를 화살표와 카드의 등장으로",
                 "비전공자가 앞줄·뒷줄·당국의 한 장면으로 '왜 V자와 신용 경색이 한 갈림길인지'를 잡는다", ["manual/README.md#3"],
                 [("cutaway3d", "공간 구조가 아니라 몫이 나뉘는 관계"), ("checklist", "순서·흐름이 안 보임"), ("bars", "크기를 말할 숫자가 없음 — 개념 그림")])}, 1)

bite(CH, "c_half", [
    ("But", 1116.0, "But if it goes to the next leg, if America's going to give up and not fund the build out, it'll half.", "다음 하락 국면으로 가서 미국이 포기하고 건설 자금을 대지 않으면 반토막 납니다."),
    ("So", 1123.2, "So whatever 28 will go down to 14.", "그러니 28이 14가 되는 겁니다.")], 1126.0,
    "그가 말한 최악의 경우에는 숫자도 있습니다. 지금이 바닥인지 아직 중간인지를 따지다가 이렇게 말했습니다.",
    "입장: AI 건설 자금을 못 대면 나스닥은 반토막(28천 → 14천)",
    "근거 — 비관 가지의 숫자(반토막)를 본인 입으로, 크기 그림을 곁들이기 위한 발언", "비관 가지의 숫자: 반토막", 1, vf="scale=1664:936,pad=1920:1080:128:0:color=0x15171c")

add({"type": "bars", "title": "나스닥 종합지수 — 그가 말한 바닥과 지금", "unit": "", "emph": 0, "skin": "dark-doc",
     "label": "체임버스 14,000(방송 2026.11.26, '28의 절반') · 11.25 마감 23,585.80: AP · 12.8 마감 24,026.10: AP · 위치 비교이며 예측이 아님",
     "items": [{"label": "그가 말한 반토막 바닥", "value": 14.0, "text": "14,000", "t": "14,000"},
               {"label": "11월 25일 마감", "value": 23.6, "text": "23,586", "t": "23,586"},
               {"label": "12월 8일 마감", "value": 24.0, "text": "24,026", "t": "24,026"}],
     "beats": [
         {"say": "그가 말한 14,000은 12월 8일 마감 24,026에서 40% 넘게 더 내려가야 닿는 자리입니다. 방송 전날 마감은 23,586이었습니다.", "upto": 2},
         {"say": "방송 뒤 지수는 그쪽으로 가지 않았고 오히려 약 2% 올랐습니다. 그리고 그의 말로도 이 가지는 당국이 돈을 대지 않을 때의 이야기입니다. 그러니 물음은 하나로 좁혀집니다. 당국이 정말 돈을 채우느냐입니다.", "upto": 3,
          "hold": "마무리 박자 — 세 막대의 거리를 눈으로 보며 다음 장의 물음으로 넘어가는 곳"}],
     "decide": D("ratio", "bars", "같은 단위(지수 포인트) 세 값 — 그의 바닥과 지금이 얼마나 먼지를 길이로(14,000 vs 24,026은 말로는 감이 안 옴)",
                 "50% 하방이 지금 자리에서 얼마나 먼 이야기인지를 눈으로 잡는다", ["manual/README.md#3"],
                 [("compare", "표는 거리를 못 보여 줌"), ("bignum", "큰 숫자 카드 금지 — 길이 비교로")])}, 1)

# ═════════════ 승 2 — 11월 25일, 정말 개입이었나 ═════════════
add({"type": "chapter", "num": "2", "title": "11월 25일, 정말 개입이었나", "icon": "search", "look": "photo", "bg": "photo", "bg_src": "c_v",
     "no_bite": "확인 장 — 근거는 방송 전날 마감 자료(AP·로이터)이고 체임버스의 말은 열기·1장에서 이미 들려줌",
     "beats": [{"say": "그는 방송 전날 오후의 급반등도 개입처럼 보였다고 했습니다. 그 하루를 확인해 보겠습니다."}]}, 2)

add({"type": "compare", "title": "11월 25일 오후 — 그가 본 것과 보도로 확인되는 것",
     "label": "체임버스: David Lin 방송 2026.11.26(방송이 말한 전날 오후 = 11.25 ET, '아닐 수도 있다'고도 말함) · AP 2026.11.25 마감 · 로이터 2026.11.26 · 연준 조치에 대한 언급은 두 기사 모두 없음 · 나스닥100 낙폭은 장중 한때",
     "cols": ["체임버스의 읽기", "확인되는 것"], "row_h": 150,
     "rows": [{"label": "무슨 일", "a": "갑자기 돌아섬", "b": "-4% 넘게→-0.6%"},
              {"label": "왜", "a": "개입처럼 보임", "b": "저가 매수 (로이터)"},
              {"label": "단서", "a": "본인도 '아닐 수도'", "b": "연준 조치 언급 없음"}],
     "beats": [
         {"say": "체임버스는 11월 25일 오후를 이렇게 읽었습니다. 죽어 가던 시장이 갑자기 돌아섰다는 것입니다.", "upto": 1},
         {"say": "그는 개입처럼 보였다고 했고, 본인도 아닐 수도 있다고 덧붙였습니다.", "upto": 2},
         {"say": "그날 마감을 다룬 로이터 보도는 저가 매수 세력이 낙폭을 줄였다고 썼습니다.", "upto": 2},
         {"say": "AP 기사는 AI 주식의 후퇴가 누그러져 회복했다고 썼습니다. 우리가 확인한 두 매체 기사에는 연준이 돈을 풀었다는 내용도, 개입이라는 말도 없었습니다.", "upto": 3, "show_result": True},
         {"say": "그러니 이미 개입이 시작됐다는 V자의 출발점은 확인되지 않습니다. 남는 물음은 앞으로 당국이 채우느냐입니다.", "upto": 3,
          "hold": "2장의 결론 문장 — 세 줄 표를 보며 끝까지 듣는 곳"}],
     "skin": "dark-doc",
     "decide": D("say-vs-do", "compare", "그의 읽기(말) vs 확인되는 것(자료) 세 줄 — 개입이라는 증거가 있나를 같은 표에서 맞댐",
                 "V자 바닥의 근거로 든 '개입'이 11월 25일에는 확인되지 않는다는 것", ["manual/README.md#3"],
                 [("versus", "두 사람의 결론이 아니라 읽기와 자료의 대조"), ("bars", "단위가 다른 서술")])}, 2)

# ═════════════ 승 3 — 12월 9일, 연준이 한 것 ═════════════
add({"type": "chapter", "num": "3", "title": "12월 9일, 연준이 한 것", "icon": "landmark", "look": "photo", "bg": "photo", "bg_src": "w_spread",
     "beats": [{"say": "그 물음에 당국 본인이 말과 행동을 낸 자리가 12월 9일, 한국 시간 10일 새벽의 연준 회의입니다."}]}, 3)

add({"type": "motionboard", "title": "12월 9일 연준 성명 — 방향은 인상",
     "label": "연준 성명 2026.12.9 14:00 ET(한국 12.10 04:00) · 12 대 0 · 목표 범위 4~4¼% · '충분한 지급준비금 유지' 문구는 성명 그대로 · 이 문구가 체임버스가 말한 유동성 공급을 뜻하는지는 방송에서 특정되지 않음",
     "els": {
         "p": {"kind": "person", "x": 240, "y": 420, "name": "연준", "role": "FOMC 위원 12명"},
         "c": {"kind": "card", "x": 800, "y": 330, "icon": "landmark", "label": "12 대 0", "value": "금리 0.25%p 인상 → 4 ~ 4¼%", "w": 560},
         "r": {"kind": "card", "x": 1500, "y": 330, "icon": "layers", "label": "성명의 또 한 줄", "value": "충분한 지급준비금 유지는 계속", "w": 560},
         "ar": {"kind": "arrow", "from": "p", "to": "c"},
         "q": {"kind": "text", "x": 1000, "y": 640, "text": "이 한 줄이 그가 말한 '유동성 공급'인지는 알 수 없음", "size": 44, "color": "red"},
         "d": {"kind": "text", "x": 1000, "y": 800, "text": "확실한 것: 방향은 인상 (4~4¼%)", "size": 50}},
     "beats": [
         {"say": "12월 9일 연준은 12 대 0, 만장일치로 금리를 올려 4에서 4와 4분의 1퍼센트로 만들었습니다.",
          "do": ["p", "ar", "c"], "at": {"p": "연준은", "ar": "만장일치", "c": "만장일치"}},
         {"say": "성명에는 지급준비금, 곧 은행들이 연준에 맡겨 두는 돈을 넉넉하게 유지하는 정책을 계속한다는 문장도 있습니다. 이것이 체임버스가 말한 돈을 채우는 일인지는 방송에서 특정되지 않아 알 수 없습니다. 확실한 것은 방향이 인상이라는 것입니다.",
          "do": ["r", "q", "d"], "at": {"r": "충분한", "q": "특정되지", "d": "확실한"}}],
     "decide": D("explain", "motionboard", "말과 행동을 맞대는 첫 칸 — 확인된 행동(인상)과 알 수 없는 것(지급준비금 문구의 뜻)을 구분해 표시",
                 "연준의 12월 9일 행동이 '개입'이었는지를 단정하지 않고 확인된 것만 가져간다", ["manual/README.md#3"],
                 [("zoomshot", "성명 원문 화면은 본론이 아니라 두 줄 — 구조(행동 vs 알 수 없음)가 본론"), ("checklist", "항목이 둘뿐")])}, 3)

bite(WS, "w_spread", [
    ("Spreads", 446.9, "Spreads on the lowest-rated corporate bonds have increased rather considerably.", "신용등급이 가장 낮은 회사채의 가산금리는 상당히 올랐습니다."),
    ("That", 451.6, "That is, the least capitalized firms are finding credit somewhat harder to come by.", "자본이 가장 약한 기업이 신용을 구하기가 다소 어려워졌다는 뜻입니다.")], 457.0,
    "기자회견 모두 발언에서 의장 케빈 워시는 9월 정책 이후 무엇이 변했는지를 짚었습니다. 회사가 돈을 빌릴 때 더 얹어 내는 이자, 가산금리 이야기입니다.",
    "입장: 9월 정책 이후 가장 신용이 낮은 회사채 가산금리가 상당히 올랐다, 자본이 약한 기업이 돈을 구하기 어렵다",
    "근거 — 체임버스의 '뒷줄이 먼저 아프다'와 닿는 사실을 연준 의장 본인의 말로", "연준 본인이 확인한 뒷줄의 신호", 3, 30.0)

add({"type": "motionboard", "title": "가산금리 — 신용이 약한 회사가 더 내는 이자",
     "label": "워시 모두 발언 2026.12.9: '10년물은 거의 변함없다, 신용 낮은 회사채 가산금리는 상당히 올랐다' · 가산금리 수준·변화폭 숫자는 이 채널이 확인하지 못함 · 신용등급 비유는 쉬운 풀이",
     "els": {
         "g": {"kind": "card", "x": 540, "y": 300, "icon": "shield-check", "label": "신용 좋은 회사", "value": "기준 금리에 조금만 얹어 빌림", "w": 640},
         "w": {"kind": "card", "x": 540, "y": 640, "icon": "alert-triangle", "label": "신용 낮은 회사", "value": "기준 금리 + 더 큰 이자 차이", "w": 640},
         "bg": {"kind": "brush", "pts": [[1000, 300], [1180, 300]], "width": 56, "color": "green"},
         "bw": {"kind": "brush", "pts": [[1000, 640], [1700, 640]], "width": 56},
         "t": {"kind": "text", "x": 1640, "y": 470, "text": "의장: '상당히' 커졌다", "size": 40},
         "n": {"kind": "text", "x": 1580, "y": 780, "text": "수준·폭 숫자는 확인 못 함", "size": 36, "color": "red"}},
     "beats": [
         {"say": "그림으로 보면 이렇습니다. 신용이 좋은 회사는 기준 금리에 조금만 얹어 돈을 빌리고, 신용이 약한 회사는 더 큰 이자 차이를 얹어 냅니다. 그 차이가 가산금리입니다.",
          "do": ["g", "w", "bg"], "at": {"g": "신용이 좋은", "w": "약한 회사는", "bg": "조금만"}},
         {"say": "의장 말로는 9월 정책 이후 장기 국채 금리는 거의 그대로인데, 신용이 가장 낮은 쪽의 이 차이는 상당히 커졌습니다. 약한 쪽 신용이 비싸졌다는 뜻입니다. 얼마나 커졌는지 숫자는 우리가 확인하지 못했습니다.",
          "do": ["bw", "t", "n"], "at": {"bw": "상당히", "t": "앞줄은", "n": "숫자는"}}],
     "decide": D("explain", "motionboard", "낯선 말(가산금리)을 두 회사의 이자 차이 두 막대로 — 앞줄은 그대로, 뒷줄만 비싸졌다는 그림",
                 "비전공자가 의장의 한 문장을 '약한 쪽 신용이 비싸졌다'로 이해한다", ["manual/README.md#3"],
                 [("bars", "수준·변화폭 숫자를 확인하지 못함 — 개념 그림"), ("kb", "용어 카드는 글 — 그림이 먼저")])}, 3)

bite(WS, "w_tighten", [
    ("What", 1761.3, "What we've got to do here is tighten financial conditions.", "우리가 여기서 해야 할 일은 금융여건을 조이는 것입니다."),
    ("And", 1764.8, "And I'll add, where we've been tightening financial conditions, as I mentioned in my prepared remarks, is in some of the sections of the economy where the credits are lower.", "모두 발언에서 말씀드렸듯이, 우리가 조여 온 곳은 신용이 낮은 일부 부문입니다."),
    ("Sections", 1777.4, "Sections of the economy like the build-out in data centers and the like.", "데이터센터 건설 같은 부문입니다."),
    ("There", 1784.3, "There, what are we seeing? We're seeing pretty tight conditions for some small subset of the sector. Pretty good conditions for the rest.", "거기서 보이는 건, 일부에는 꽤 조여진 조건이, 나머지에는 꽤 좋은 조건입니다.")], 1793.6,
    "질의응답에서 의장은 집값 질문에 답하다가, 조임이 어디에 닿고 있는지를 이렇게 말했습니다.",
    "입장: 해야 할 일은 금융여건을 조이는 것, 조임은 신용이 낮은 데이터센터 일부에 닿는다",
    "근거 — 당국의 의도(조임)와 닿는 곳(낮은 신용)을 본인의 입으로. 개입이 아니라 조임이 목표임을 확인", "연준 본인이 말한 조임의 도착지", 3, 36.0)

bite(WS, "w_stock", [
    ("When", 1018.6, "When I think about financial conditions, my first look isn't to what's happening in the stock market.", "금융여건을 생각할 때 제가 먼저 보는 것은 주식시장에서 벌어지는 일이 아닙니다."),
    ("I'm", 1024.1, "I'm looking at what's happening in the bond market, the foreign exchange markets. I'm also looking at commodity markets.", "채권시장과 외환시장을 봅니다. 상품시장도 봅니다."),
    ("So", 1039.5, "So I wouldn't describe myself as terribly focused on the equity markets per se.", "그래서 저 자신이 주식시장 자체에 크게 매여 있다고 하진 않겠습니다.")], 1042.0,
    "한 기자는 물가 목표를 위해 주가 하락이 필요한 조정이냐고 물었습니다. 의장은 주식시장이 무관하다고 말하고 싶지는 않다면서도, 이렇게 답했습니다.",
    "입장: 금융여건의 첫 번째 눈은 주식시장이 아니다, 주식시장에 크게 매여 있지 않다",
    "근거 — 체임버스 전제(나스닥이 빠지면 당국이 움직인다)를 겨누는 당국 본인의 말", "당국의 말: 주식은 첫 번째 눈이 아님", 3, 30.0)

# ═════════════ 전 — 같은 현상, 두 가지 읽기 ═════════════
add({"type": "chapter", "num": "4", "title": "당국이 직접 조여 온 곳", "icon": "git-branch", "look": "photo", "bg": "photo", "bg_src": "w_tighten",
     "no_bite": "전 — 앞 장에서 들은 두 사람의 말을 확인된 사실 하나로 모아 읽는 장, 새 발언 없음",
     "beats": [{"say": "여기서 확인된 사실 하나가 앞의 그림을 흔듭니다. 체임버스가 당국이 막으러 올 이유로 본 신용 조임을, 연준 의장은 당국이 직접 조여 온 결과라고 말했습니다."}]}, 4)

add({"type": "motionboard", "title": "약한 쪽 신용이 비싸졌다 — 두 가지 읽기",
     "label": "체임버스: David Lin 방송 2026.11.26 · 워시: FOMC 기자회견 2026.12.9('우리가 조여 온 곳은 신용이 낮은 부문, 데이터센터 건설 같은 곳' · '나머지는 꽤 좋은 조건') · 체임버스는 방송에서 가산금리를 말하지 않았음 — '그의 틀로 읽으면'은 이 채널의 해석(가설) · 갈림 고리도 가설",
     "els": {
         "ph": {"kind": "card", "x": 960, "y": 280, "icon": "alert-triangle", "label": "의장이 확인한 사실", "value": "신용이 약한 쪽의 돈이 비싸졌다", "w": 760},
         "c": {"kind": "person", "x": 330, "y": 690, "name": "클렘 체임버스", "role": "읽으면: 위기의 시작"},
         "w": {"kind": "person", "x": 1250, "y": 690, "name": "케빈 워시", "role": "말로는: 닿은 자리"},
         "a1": {"kind": "arrow", "from": "ph", "to": "c", "label": ""},
         "a2": {"kind": "arrow", "from": "ph", "to": "w", "label": ""},
         "k": {"kind": "text", "x": 960, "y": 900, "text": "갈리는 곳: 약한 쪽에서 멈추나, 우량한 쪽까지 번지나", "size": 46}},
     "beats": [
         {"say": "신용이 약한 쪽의 돈이 비싸졌다. 이것은 연준 의장이 직접 확인한 사실입니다.",
          "do": ["ph"], "at": {"ph": "비싸졌다"}},
         {"say": "의장은 그곳이 우리가 조여 온 곳이고, 데이터센터 건설 같은 신용 낮은 부문이며, 나머지는 꽤 좋은 조건이라고 했습니다.",
          "do": ["w", "a2"], "at": {"w": "의장은", "a2": "조여 온"}},
         {"say": "체임버스의 틀로 읽으면 이 비싸짐은 당국이 채워야 할 위기의 시작입니다. 의장의 말로는 당국이 조여 온 것이 닿은 자리입니다.",
          "do": ["c", "a1"], "at": {"c": "체임버스의", "a1": "위기의"}},
         {"say": "여기서부터는 우리 가설입니다. 둘이 갈리는 곳은 하나입니다. 이 비싸짐이 약한 쪽에서 멈추느냐, 우량한 쪽까지 번지느냐입니다.",
          "do": ["k"], "at": {"k": "하나입니다"}, "hold": "갈림 고리 한 문장 — 두 읽기가 이미 놓인 채 끝까지 듣는 곳"}],
     "decide": D("explain", "motionboard", "뒤집기 = 체임버스가 '당국이 막으러 올 이유'로 본 신용 조임을 의장은 '우리가 조여 온 결과'라고 말한다 — 확인된 사실(의장의 말)과 읽기(해석)를 카드·사람으로 분리, 갈림 고리는 가설로 표시",
                 "'두 말은 같은 갈림길'에서 한 걸음 나아가, 갈림을 가르는 관찰 지점(번지나 멈추나)을 가져간다", ["manual/templates/market-analysis.md#3"],
                 [("versus", "닫기에서 같은 틀로 쓸 것 — 여기는 한 사실이 두 갈래로 읽히는 구조"), ("checklist", "원인과 두 읽기의 갈래가 안 보임")])}, 4)

add({"type": "versus", "insight": True, "title": "당국은 주식을 위해 움직이나",
     "label": "체임버스: David Lin 방송 2026.11.26 · 워시: FOMC 기자회견 2026.12.9 · 발언 시점이 다름 · 의견이며 사실이 아닙니다 · 답은 이 채널의 가설",
     "even": True,
     "left": {"value": "개입이 오니 V자 바닥", "label": "클렘 체임버스 · 11월 26일", "icon": "trending-up"},
     "right": {"value": "금융여건을 조여야 한다", "label": "케빈 워시 연준 의장 · 12월 9일", "icon": "landmark"},
     "beats": [
         {"say": "처음 질문으로 돌아가겠습니다. 나스닥이 흔들릴 때 당국이 막아 줄 것을 믿어도 되는가. 우리의 답은 조건입니다. 신용이 비싸지는 곳이 약한 쪽에 머무는 동안은, 나스닥이 빠졌다는 이유만으로 막아 줄 거라는 기대의 근거는 약합니다. 그 비싸짐이 우량한 쪽까지 번지면 그때는 당국이 움직일 이유가 생깁니다. 다만 이것은 가설입니다.",
          "hold": "닫기의 조건 답 — 이 영상의 답 문장을 끝까지 듣는 곳, 두 결론 카드는 이미 놓여 있음"},
         {"question": "갈리는 고리 — 당국의 문턱은 주식인가, 신용인가",
          "say": "두 사람의 말을 나란히 놓으면, 체임버스는 개입이 와서 V자 바닥이 나온다고 했고, 워시는 금융여건을 조여야 하며 먼저 보는 것은 주식시장이 아니라고 했습니다."}],
     "decide": D("compare", "versus", "닫기 = 같은 대상(당국이 주식을 위해 움직이나)에 정반대 결론 둘을 같은 무게로 — 시점이 다름을 라벨로, 처음 질문에 조건으로 한 줄 답",
                 "'개입의 문턱이 주식이냐 신용이냐'를 가져간다", ["manual/templates/market-analysis.md#3"],
                 [("motionboard", "두 결론을 같은 무게·같은 틀로 놓는 데는 좌우 고정 틀")])}, 5)

add({"type": "checklist", "skin": "dark-doc", "g_skip": True, "title": "볼 것 — 그리고 이 답이 틀리는 경우", "x": 150, "text_w": 880,
     "label": "일정: 연준 FOMC 2027 일정(1월 26~27일, 날짜는 잠정) · 한국 시간은 미국 14:00 결정 기준 +14시간 · 가산금리는 공개 시세로 직접 확인 가능 · 투자 권유가 아닙니다",
     "pics": [{"t": "볼", "kind": "lamps", "items": [
         {"t": "번짐", "text": "신용 낮은 회사채 이자 차이", "icon": "alert-triangle", "tag": "우량으로 번지나"},
         {"t": "1월", "text": "1월 26~27일 연준 회의", "icon": "landmark", "tag": "한국 1월 28일 새벽"},
         {"t": "틀림", "text": "이 답이 틀리는 경우", "icon": "shield-check", "tag": "말이 바뀌면"}]}],
     "rows": [{"label": "볼 것: 낮은 신용의 이자 차이가 좋은 신용 쪽으로 번지나", "state": "date", "t": "번지는지", "label_full": "의장이 상당히 올랐다고 한 이자 차이가 신용 좋은 회사채 쪽으로 번지면 체임버스의 가지, 약한 쪽에서 멈추면 의장이 말한 조임에 가까움"},
              {"label": "첫 판가름: 1월 26~27일 연준 회의", "state": "date", "t": "1월", "label_full": "결과는 한국 1월 28일 새벽 — 신용 스트레스를 이유로 말이 바뀌나"},
              {"label": "이 답이 틀리는 경우", "state": "warn", "t": "틀리는", "label_full": "폭락 앞에서 신용과 상관없이 당국의 말이 바뀌거나, 성명의 지급준비금 문구가 그가 말한 돈 공급으로 드러날 때 — 우리가 확인한 말은 12월 9일까지"}],
     "beats": [
         {"say": "볼 것은 하나입니다. 의장이 상당히 올랐다고 한 신용 낮은 회사채의 이자 차이가 신용 좋은 쪽으로 번지는지입니다.", "upto": 1},
         {"say": "번지면 체임버스의 가지에, 약한 쪽에서 멈추면 의장이 말한 조임에 가깝습니다. 첫 판가름은 1월 26~27일 연준 회의, 한국 시간 1월 28일 새벽입니다.", "upto": 2},
         {"say": "이 답이 틀리는 경우는, 폭락 앞에서 신용과 상관없이 당국의 말이 바뀌거나, 성명의 지급준비금 문구가 그가 말한 돈 공급으로 드러날 때입니다.", "upto": 3}],
     "decide": D("say-vs-do", "checklist", "닫기 신호 — 볼 것 하나와 첫 판가름 날짜, 틀리는 경우를 한 장에(체크리스트는 끝에 한 장만)", "나스닥 숫자가 아니라 신용과 연준의 말을 보는 기준을 가져간다", ["manual/README.md#3"],
                 [("bars", "항목마다 단위가 다름")], "앞의 compare(11월 25일)는 그의 읽기 대 확인된 자료, 여기는 앞으로 무엇을 보면 어느 가지인지의 관찰 지점 — 같은 '말 대 행동'이어도 과거 확인 vs 앞으로의 신호")}, 5)

add({"type": "outro", "title": "나스닥이 몇 % 빠졌느냐보다, 약한 쪽 이자 차이가 번지느냐 (해석)",
     "sub": "출처는 설명란에 · 투자 권유가 아닙니다", "dark": True,
     "beats": [
         {"say": "나스닥이 몇 퍼센트 빠졌느냐보다, 이 이자 차이가 번지느냐입니다. 우리가 확인한 자료 안에서는, 나스닥 반토막을 가리키는 신호는 아직 없습니다. 다음 확인은 1월 26~27일 연준 회의입니다."}]}, 5)

REASON = {
    "map_causal": "인과 지도는 여러 고리가 이어지는 사슬용 — 이 장면은 한 가지(발언·표·갈래·정리)를 보이는 일이라 더 직접적인 화면을 고름",
    "card_type": "글자 카드는 설명이 아님(사용자 12-04·12-07) — 사람·화살표·카드의 등장이 먼저",
    "versus": "맞대기는 두 결론이 놓일 때 — 이 장면은 한 가지를 보이는 일",
    "newspapers": "매체 제목 비교 화면은 제목이 본론일 때 — 여기는 이름 있는 사람의 발언이 본론",
    "people": "인물 소개 화면은 이름표뿐이라 맞서는 숫자·결론이 안 보임",
    "bignum": "큰 숫자 카드 금지(11-26) — 근거는 자료, 뜻은 그림",
    "kb": "용어 풀이 카드는 글 — 그림이 먼저",
    "chart": "실제 가격 선이 아니라 전망·개념 값",
    "quote": "원본이 있어 본인 영상으로 — 글 카드는 원본이 없을 때만",
}
_ep = P / "02_script/edit_plan.json"
if _ep.exists():
    for _r in json.loads(_ep.read_text(encoding="utf-8")).get("scenes", []):
        _sc = next((x for x in scenes if x["id"] == _r.get("scene")), None)
        _rec = _r.get("recommended_scenes") or []
        if _sc and _sc.get("decide") and _rec and _sc["type"] not in _rec and _rec[0] not in [o["id"] for o in _sc["decide"]["over"]]:
            _sc["decide"]["over"].append({"id": _rec[0], "why_not": REASON.get(_rec[0], "이 장면이 하는 일과 맞지 않음 — 위 why 참고")})

TITLE = '체임버스 "개입이 올 테니 V자 바닥" — 그런데 연준은 금리를 올렸다, 나스닥은 누가 막아 주나'
spec = {
    "asof": "2026년 12월 10일",
    "opinion_tag": False,
    "title": TITLE,
    "brand": "market",
    "zoom": "off",
    "core_message": "체임버스(11월 26일 방송)의 'V자 바닥(개입)'과 '100곳만 산다(신용 경색)'는 모순이 아니라 한 갈림길 — 당국이 돈줄을 채우나 — 의 두 가지다. 그가 개입의 근거로 든 11월 25일 오후 반등은 개입이라는 증거가 없고(로이터: 저가 매수), 12월 9일 연준은 12 대 0 으로 올렸다. 의장 워시는 '금융여건을 조여야 한다·주식시장이 첫 번째 눈은 아니다'라고 했고, 신용이 가장 낮은 회사채 가산금리가 상당히 올랐다고 확인했다(체임버스의 틀로 읽으면 뒷줄 신호 — 이 채널의 해석). 가설: 당국 개입의 문턱은 주식이 아니라 신용일 가능성이 크다. 볼 것은 약한 쪽 이자 차이가 우량한 쪽으로 번지는지와 1월 26~27일 연준의 말.",
    "question": "나스닥이 흔들릴 때, 당국이 막아 줄 것을 믿어도 되는가?",
    "logic": [
        "열기: 체임버스 'V자 바닥(개입)'(원본) → 같은 방송 '100곳만 산다'(원본) → 질문 + 결론(갈림길) 먼저",
        "1장 그의 사슬: 줄 서서 받는 돈(원본 + 앞줄·뒷줄 그림) → 반토막 14,000(원본) → 지금 24,026 과의 거리(막대)",
        "2장 11월 25일 정말 개입이었나: 그의 읽기 vs 확인되는 것(AP·로이터)",
        "3장 12월 9일 연준: 성명(인상·지급준비금 문구) → 워시 '약한 신용 가산금리 상당히 올랐다'(원본) + 가산금리 그림 → '조여야 한다·데이터센터 낮은 신용'(원본) → '주식이 첫 눈 아님'(원본)",
        "전: 체임버스가 당국이 막으러 올 이유로 본 신용 조임을 의장은 당국이 직접 조여 온 결과로 말한다 — 갈림 고리는 번지나 멈추나",
        "결: 질문 한 줄 조건 답 + versus(개입 vs 조임) → 볼 것 하나·첫 판가름 날짜·틀리는 경우(체크리스트 한 장) → 마지막 화면"],
    "compare_to": [
        {"value": "그가 말한 반토막 바닥 14,000", "to": "12월 8일 나스닥 마감 24,026 (약 42% 위)"},
        {"value": "11월 25일 장중 낙폭 4% 넘게", "to": "마감 -0.6% (23,586)"}],
    "analogies": [{"a": "돈을 빌리는 줄 — 앞줄·뒷줄", "b": "하이퍼스케일러 · 보통 기업"}],
    "past_cases": [],
    "glossary": [
        {"term": "하이퍼스케일러", "plain": "AI 데이터센터에 큰돈을 쏟는 초대형 클라우드·AI 기업"},
        {"term": "가산금리", "plain": "신용이 낮은 회사가 기준 금리 위에 더 내는 이자 차이"},
        {"term": "V자 바닥", "plain": "빠르게 떨어졌다 빠르게 되돌아오는 바닥 모양"},
        {"term": "신용 경색", "plain": "돈을 빌리기가 어려워져 기업이 버티기 힘든 상태"},
        {"term": "지급준비금", "plain": "은행이 중앙은행에 맡겨 둔 돈 — 충분히 유지한다는 것은 은행 시스템의 돈이 마르지 않게 한다는 뜻"}],
    "package": {
        "title": TITLE,
        "title_options": [
            TITLE,
            '체임버스 "100곳만 산다" vs 연준 워시 "주식은 첫 눈이 아니다" — 나스닥 하방의 문턱은 어디',
            "나스닥이 빠지면 당국이 막아 줄까 — 연준 의장의 말과 이자 차이로 확인한 것"],
        "title_why": ["이름 + 따옴표 발언(원본 확인된 말) + 반전 + 질문", "이름 + 따옴표 두 말의 맞대기", "주어 + 질문 + 답의 재료"],
        "thumb_test": ["A", "B", "C"],
        "tags": ["클렘 체임버스", "나스닥", "나스닥 하락", "V자 반등", "연준", "워시", "금리 인상", "신용 경색", "하이퍼스케일러", "AI 버블",
                 "AI 투자", "데이터센터", "가산금리", "회사채", "FOMC", "12월 FOMC", "미국 증시", "주식 시황", "미국 주식"],
        "hashtags": ["나스닥", "연준", "체임버스"]},
    "footage": footage,
    "direction": {
        "pick": "hybrid-causal — 원본형: 한 사람의 두 말을 한 사슬로 잇고, 연준 원문(말·성명)으로 전제를 확인, 전은 같은 사실의 두 읽기",
        "over": [{"id": "docu", "why_not": "역사 사건용 — 이 편은 살아 있는 판단 해부"},
                 {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                 {"id": "moneycrew", "why_not": "원본 발언을 들려줘야 하는 편"}],
        "vocabulary": ["bite", "motionboard", "compare", "bars", "versus", "checklist", "chapter", "outro"],
        "refs": ["manual/templates/market-analysis.md", "manual/README.md#3"],
        "why": "질문이 '당국이 막아 줄 것을 믿어도 되나'라서, 그 전제를 건 사람의 말(방송)과 전제를 가진 당국의 말·행동(연준 12/9)을 한 영상에서 맞대야 한다",
        "intent": "시청자는 체임버스의 두 말이 한 갈림길이라는 것, 11월 25일 '개입'이 확인되지 않는다는 것, 연준 의장이 확인한 약한 쪽 신용의 비싸짐, 갈림을 가르는 관찰 지점(번지나), 다음 확인(1월 26~27일)을 들고 간다"},
    "scenes": scenes,
}

(P / "02_script/hybrid.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
(P / "02_script/cuts.json").write_text(json.dumps(CUTS, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes", len(scenes), "bites", sum(s["type"] == "bite" for s in scenes), "broadcast sec", round(TOTAL_C[0], 1))
