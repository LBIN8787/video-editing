"""ASIC 편 — hybrid.json · cuts.json · 발언 구간 mp4 만들기 (2026-12-01, 2판: 소프트웨어 해자 편 틀).

실행: python projects/20261201-market-deep-asic/02_script/make_hybrid.py
틀: projects/20261130-market-deep-ai-moat (비공개 업로드본) — 맞서는 두 발언으로 열기 → 판돈 → 질문
    → 원리 → 한쪽 사슬·숫자 → 다른 쪽 사슬·숫자 → 중간 점검 → 뒤집기 → versus → 볼 날짜 → 틀릴 경우 → 내 계좌 → 닫기.
근거: 01_research/factsheet.md (§3·§9), 받아쓰기 04_assets/footage/_src/Hrbq66XqtCo.tr.json (faster-whisper small.en, 단어 시각)
뺀 것 (사용자 12-01): 젠슨 황 사임 이야기·발언 뒤 주가 비교 — ASIC 전망과 연결 근거가 없음 (factsheet §11).
혹 탄 원본: 브로드컴 IR 다시 듣기는 암호화 스트림이라 받지 않음 → 같은 주장을 한 CNBC·블룸버그 인터뷰 원본(12-02 사용자: 주제에 맞는 원본 영상이 있으면 그것으로).
제3자: 딜런 파텔(SemiAnalysis) 세쿼이아 인터뷰 — 칩 회사 밖의 분석가 (12-02 사용자: 딜런 파텔·제3자 좋음).
공식 사진은 CC BY-SA(금지 라이선스)라 쓰지 않고, 2장 표지는 구글 TPU v4 사진(CC BY 4.0).
"""
import json
import subprocess
from pathlib import Path

P = Path(__file__).resolve().parents[1]
FD = P / "04_assets/footage"
SRC = FD / "_src"
VID = "Hrbq66XqtCo"
OPN = "의견이며 사실이 아닙니다 · "

DW_CREDIT = "Dwarkesh Patel 공식 채널 (YouTube, Dwarkesh Podcast) · 2026.04.15 공개(현지)"
DW_TITLE = "Jensen Huang – Nvidia's moat, TPUs, ASICs, China (Dwarkesh Podcast)"
JH, JH_ROLE = "젠슨 황", "발언 당시 엔비디아 CEO"
HT, HT_ROLE = "혹 탄", "브로드컴 CEO"
DP, DP_ROLE = "딜런 파텔", "세미애널리시스 창업자 (반도체 조사 회사)"

# ── 받아쓰기 단어 → 문장 시각 ───────────────────────────────
W = [w for s in json.loads((SRC / f"{VID}.tr.json").read_text(encoding="utf-8")) for w in s["words"]]


def t_of(first: str, near: float, words=None) -> float:
    """near 초 근처에서 first 로 시작하는 단어의 시작 시각 (받아쓰기에 없으면 near 그대로)."""
    c = [w for w in (words or W) if abs(w["s"] - near) < 2.5 and w["w"].strip().lower().startswith(first.lower())]
    return min(c, key=lambda w: abs(w["s"] - near))["s"] if c else near


footage, cuts = {}, {}


# 다른 원본 (2026-12-02 사용자: 혹 탄은 주제에 맞는 원본 영상이 있으면 그것으로, 딜런 파텔·제3자도 좋음)
# 각 원본은 _src/<name>.mp4 (그 구간만 받은 파일, 영어 원음 — 자동 더빙 음성 아님) + <name>.tr.json (faster-whisper small.en)
# off = 받은 파일의 시작이 원본 영상에서 몇 초인지 (footage 의 start/end 는 원본 영상 기준으로 적음)
SOURCES = {
    "dw": {"vid": VID, "file": f"{VID}.webm", "off": 0.0, "who": JH, "credit": DW_CREDIT, "title": DW_TITLE, "date": "2026-04-15 (현지)"},
    "cnbc_tan": {"vid": "7r1mfWVFfqk", "file": "cnbc_tan.mp4", "off": 365.0, "who": HT,
                 "credit": "CNBC Television 공식 채널 (YouTube, Mad Money 짐 크레이머 인터뷰) · 2026.09.14 공개(현지)",
                 "title": "Broadcom CEO Hock Tan goes one-on-one with Jim Cramer", "date": "2026-09-14 (현지)",
                 # 방송 하단 자막 띠(MAD MONEY·티커)가 우리 이름 자막과 겹침 → 위 70% 만 잘라 키움 (12-02 프레임 검수)
                 "vf": "crop=1344:756:150:0,scale=1920:1080"},
    "bbg_tan": {"vid": "pYMsjVcvlAw", "file": "bbg_tan.mp4", "off": 600.0, "who": HT,
                "credit": "Bloomberg Tech 공식 채널 (YouTube) · 2026.06.05 공개(현지)",
                "title": "Broadcom CEO on the Biggest AI Chip Bets", "date": "2026-06-05 (현지)"},
    "seq_dylan_a": {"vid": "f6D_aiy8qyU", "file": "seq_dylan_a.mp4", "off": 2040.0, "who": "딜런 파텔",
                    "credit": "Sequoia Capital 공식 채널 (YouTube, Training Data) · 2026.06.30 공개(현지)",
                    "title": "Why Hardware-Software Co-Design Is AI's Real 100x: Dylan Patel of SemiAnalysis", "date": "2026-06-30 (현지)"},
    "seq_dylan_b": {"vid": "f6D_aiy8qyU", "file": "seq_dylan_b.mp4", "off": 2970.0, "who": "딜런 파텔",
                    "credit": "Sequoia Capital 공식 채널 (YouTube, Training Data) · 2026.06.30 공개(현지)",
                    "title": "Why Hardware-Software Co-Design Is AI's Real 100x: Dylan Patel of SemiAnalysis", "date": "2026-06-30 (현지)"},
}
_WORDS = {}


def words_of(src):
    if src == "dw":
        return W
    if src not in _WORDS:
        _WORDS[src] = [w for s in json.loads((SRC / f"{src}.tr.json").read_text(encoding="utf-8")) for w in s["words"]]
    return _WORDS[src]


def jclip(key, subs, end, ch_role=JH_ROLE, src="dw"):
    """subs = [(시작 단어, 근처 초, 원문, 번역)] · end = 마지막 단어 끝 초 (받은 파일 기준). 방송 인용: 한 구간 20초 이내."""
    S_ = SOURCES[src]
    times = [t_of(f, n, words_of(src)) for f, n, _, _ in subs]
    a, b = times[0], end
    assert b - a <= 20.5, (key, b - a)
    pa, pb = max(0.0, a - 0.5), b + 0.5
    oa, ob = pa + S_["off"], pb + S_["off"]
    footage[key] = {"file": f"{key}.mp4", "url": f"https://www.youtube.com/watch?v={S_['vid']}",
                    "start": f"{int(oa // 60)}:{oa % 60:04.1f}", "end": f"{int(ob // 60)}:{ob % 60:04.1f}",
                    "who": S_["who"], "rights": "broadcast", "credit": S_["credit"], "title": S_["title"], "date": S_["date"],
                    "license": "인용 · 공식 채널 · 한 구간 20초 이내"}
    out = FD / f"{key}.mp4"
    if not out.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{pa:.2f}", "-i", str(SRC / S_["file"]), "-t", f"{pb - pa:.2f}",
                        *(["-vf", S_["vf"]] if S_.get("vf") else []), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", str(out)], check=True)
    sub = [{"t": round(times[k] - a, 2), "en": en, "ko": ko} for k, (_, _, en, ko) in enumerate(subs)]
    return {"src": key, "lang": "en", "cuts": [{"find": u["en"], "ko": u["ko"]} for u in sub]}, \
        [{"key": sub[0]["en"], "start": round(a - pa, 2), "end": round(b - pa, 2), "score": 1, "subs": sub}]


footage["tpu_photo"] = {"file": "tpu_photo.mp4", "url": "https://commons.wikimedia.org/wiki/File:TPU_v4.png", "who": "",
                        "rights": "public", "credit": "구글 TPU v4 패키지(가운데 맞춤 칩 + HBM 4개) · Jouppi 외, arXiv 2304.01433 · CC BY 4.0 (Wikimedia Commons)",
                        "title": "TPU v4", "date": "2023", "license": "CC BY 4.0 — 출처 표시",
                        "note": "사진만 — raw/tpu_photo.jpg (장 표지 바탕)"}

scenes, CUTS = [], {}


def add(sc, ch, cut=None):
    sc["chapter"] = ch
    sc["id"] = len(scenes) + 1
    scenes.append(sc)
    if cut:
        CUTS[str(sc["id"])] = cut


def D(situation, pick, why, intent, refs=None, over=()):
    return {"situation": situation, "pick": pick, "why": why, "intent": intent,
            "refs": refs or ["manual/09-market-daily.md#5-00-1"], "over": [{"id": a, "why_not": b} for a, b in over]}


BITE_OVER = [("quote", "원본 영상이 있어 본인 목소리로 — 글 카드는 원본이 없을 때만"),
             ("motionboard", "설명 무대가 먼저 오면 내레이션이 주장을 대신 요약하게 됨 — 발언 → 의문 → 설명")]

# ───────────── 기 — 붙잡기 ─────────────
clip, cut = jclip("t_cnbc", [
    ("The", 25.54, "The algorithm guys, the data scientists who tell you the kind of workloads they need architected,", "알고리즘을 짜는 사람들, 데이터 과학자들이 어떤 작업을 돌려야 하는지 알려 주면,"),
    ("and", 32.4, "and you create a chip that matches the kind of workloads they need.", "그 작업에 꼭 맞는 칩을 만듭니다."),
    ("your", 38.5, "Your chip will perform anytime much better than a general purpose GPU.", "그 칩은 언제든 범용 GPU 보다 훨씬 낫습니다.")], 43.9, src="cnbc_tan")
add({"type": "bite", "insight": True, "who": HT, "role": HT_ROLE,
     "label": OPN + "CNBC 매드 머니 인터뷰 (2026.09.14 공개) · 입장: 맞춤 칩이 GPU 보다 낫다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "지난 9월, 브로드컴 실적 발표 뒤 한 방송 인터뷰. 최고 수준의 AI 모델을 만드는 회사와 칩을 함께 설계한다는 이야기를 하며, 혹 탄 CEO 는 이렇게 말했습니다."}],
     "decide": D("said", "bite", "기 = 결론이 분명한 이름 있는 사람의 말로 연다 — 실적 콜 다시 듣기는 암호화 스트림이라, 같은 주장을 한 방송 인터뷰 원본으로",
                 "'맞춤 칩이 GPU 보다 낫다'는 강한 주장을 본인 목소리로 먼저 듣는다", ["manual/19-market-base.md#4"], BITE_OVER)}, 0, cut)

add({"type": "motionboard", "title": "맞춤 칩이란, 그리고 얼마나 컸나",
     "label": "브로드컴 3분기 실적 콜(2026.09.02) — 2026 회계연도 AI 반도체 매출 약 580억 달러(실적 + 4분기 전망), 2027 회계연도 약 1,150억 달러는 회사 제시 목표",
     "els": {
         "a": {"kind": "card", "x": 480, "y": 330, "icon": "cpu", "label": "맞춤 칩 (ASIC)", "value": "한 회사의 AI 에 맞춘 칩", "w": 560},
         "b": {"kind": "card", "x": 1440, "y": 330, "icon": "trending-up", "label": "브로드컴 AI 반도체 매출 (올해)", "value": "약 580억 달러", "w": 560},
         "a1": {"kind": "arrow", "from": "a", "to": "b", "label": "설계를 돕고"},
         "t": {"kind": "text", "x": 960, "y": 700, "text": "1년 새 세 배 가까이 · 내년 목표 약 1,150억 달러 (회사 제시)", "size": 46}},
     "beats": [
         {"say": "맞춤 칩, ASIC 은 구글이나 오픈AI 같은 한 회사의 AI 에 맞춰 따로 만드는 칩입니다. 브로드컴은 그런 칩의 설계를 돕는 회사입니다.", "do": ["a"], "at": {"a": "맞춤 칩"}},
         {"say": "브로드컴의 AI 반도체 매출은 올해 약 580억 달러로 1년 전의 세 배 가까이 됐습니다. 최근 분기 기준으로 그 가운데 약 4분의 3 이 맞춤 칩이고, 나머지는 칩을 잇는 네트워크 장비입니다. 회사는 내년에 다시 두 배인 약 1,150억 달러를 목표로 제시했습니다. 혹 탄의 말은 이 숫자 위에서 나온 겁니다.",
          "do": ["a1", "b", "t"], "at": {"b": "580억", "t": "1,150억"}}],
     "decide": D("explain", "motionboard", "혹 탄의 말이 무엇에 대한 말인지(맞춤 칩 = 무엇, 얼마나 컸나)를 한 무대에",
                 "낯선 말 ASIC 을 한 줄로 알고, 주장의 무게(매출)를 본다", ["manual/19-market-base.md#3"])}, 0)

clip, cut = jclip("j_claims", [
    ("There", 2285.44, "There are always big claims.", "큰소리는 늘 있습니다."),
    ("And", 2286.82, "And look at the number of ASICs that have been cancelled.", "취소된 ASIC 이 얼마나 많은지 보십시오."),
    ("Just", 2289.86, "Just because you're going to build an ASIC, you still have to build something better than NVIDIA.",
     "ASIC 을 만든다고 끝이 아닙니다. 엔비디아보다 나은 걸 만들어야 합니다."),
    ("And", 2294.62, "And it's not that easy building something better than NVIDIA.", "엔비디아보다 나은 걸 만드는 건 그리 쉽지 않습니다.")], 2297.2)
add({"type": "bite", "insight": True, "who": JH, "role": JH_ROLE,
     "label": OPN + "Dwarkesh 팟캐스트 (2026.04.15 공개) · 입장: 맞춤 칩 회의 — 엔비디아보다 나은 걸 만들기는 어렵다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "반대쪽의 목소리도 있습니다. 올해 4월, 당시 엔비디아 CEO 였던 젠슨 황은 한 팟캐스트에서 맞춤 칩 바람을 두고 이렇게 말했습니다."}],
     "decide": D("said", "bite", "기의 부딪힘 = 맞서는 결론의 원본 — 한 주장 전체가 한 구간에", "같은 질문에 정반대로 말한 두 사람을 듣고 '누가 맞나'를 들고 간다",
                 ["manual/19-market-base.md#4"], BITE_OVER)}, 0, cut)

add({"type": "compare", "title": "속도는 브로드컴, 크기는 엔비디아 — 최근 분기 (둘 다 네트워크 장비 포함)",
     "label": "브로드컴 3분기 보도자료·콜 (2026.09.02, 5~7월 분기) — AI 반도체 매출(맞춤 칩 73% + 네트워킹) · 엔비디아 3분기 보도자료 (2026.11.17, 8~10월 분기) — 데이터센터 매출 · 회계 기간이 서로 다름",
     "cols": ["브로드컴 AI 반도체", "엔비디아 데이터센터"], "row_h": 140,
     "rows": [{"label": "최근 분기 매출", "a": "167억 달러", "b": "1,076억 달러"},
              {"label": "1년 전보다", "a": "3.2배 (+221%)", "b": "2.1배 (+110%)"},
              {"label": "다음 분기 회사 전망", "a": "217억 달러", "b": "1,300억 달러 (회사 전체)"}],
     "beats": [
         {"say": "두 사람의 말이 갈리는 지금, 숫자부터 보겠습니다. 맞춤 칩 설계 1위인 브로드컴을 맞춤 칩 쪽의 대표로 놓겠습니다. 브로드컴의 최근 분기 AI 반도체 매출은 167억 달러로, 1년 사이 3.2배가 됐습니다. 엔비디아의 데이터센터 매출은 1,076억 달러로 2.1배가 됐습니다. 두 숫자 모두 칩을 잇는 네트워크 장비가 들어 있습니다.", "upto": 2},
         {"say": "빨리 크는 쪽은 브로드컴입니다. 하지만 크기는 아직 여섯 배 넘게 차이 납니다. 다음 분기 전망도 브로드컴 AI 반도체 217억 달러, 엔비디아는 회사 전체 1,300억 달러입니다. 두 회사의 회계 기간은 서로 다릅니다.", "upto": 3, "show_result": True}],
     "skin": "dark-doc",
     "decide": D("ratio", "compare", "판돈을 주가가 아니라 매출로 — 'ASIC 이 GPU 자리를 빼앗나'에 직접 답하는 숫자는 두 회사의 매출 크기와 성장 속도 (사용자 12-01: 발언 뒤 주가 비교는 주제와 연결 근거 없음)",
                 "맞춤 칩은 빨리 크지만 아직 작다는 판돈을 숫자로", ["manual/19-market-base.md#10", "projects/20261201-market-deep-asic/01_research/factsheet.md"],
                 [("bars", "두 회사 × 세 항목이라 표 — 막대는 단위가 섞임"), ("bignum", "숫자 하나로는 속도와 크기가 동시에 안 보임")])}, 0)

add({"type": "motionboard", "title": "이 영상의 질문",
     "label": "모건스탠리 조지프 무어 노트 (2026.11.30, Investing.com·TipRanks 보도 인용, 원문 미확인) · 브로드컴 IR 공지: 4분기 실적 12.09 수 미국 장 마감 뒤, 콜 오후 5시 ET",
     "els": {
         "q": {"kind": "text", "x": 960, "y": 250, "text": "맞춤 칩은 GPU 의 자리를 빼앗을까?", "size": 66},
         "m": {"kind": "card", "x": 560, "y": 560, "icon": "file-text", "label": "모건스탠리의 한 문장", "value": "'대결 구도는 믿지 않는다'", "w": 600},
         "d": {"kind": "card", "x": 1360, "y": 560, "icon": "calendar", "label": "다음 성적표", "value": "12월 10일 아침 (콜 7시)", "w": 560},
         "s": {"kind": "text", "x": 1360, "y": 790, "text": "브로드컴 4분기 실적 (한국 시간)", "size": 32, "color": "muted"}},
     "beats": [
         {"say": "그래서 이 영상의 질문은 하나입니다. 맞춤 칩은 GPU 의 자리를 빼앗는가.", "do": ["q"], "at": {"q": "질문은"}},
         {"say": "실마리는 11월 30일 반도체 최선호주, 곧 가장 먼저 추천하는 종목을 엔비디아에서 브로드컴으로 바꾼 모건스탠리의 노트에 있습니다. 그런데 그 노트에는, 맞춤 칩과 GPU 의 대결 구도를 딱히 믿지 않는다는 문장이 들어 있었습니다. 그 문장의 뜻이 이 영상의 뼈대입니다.", "do": ["m"], "at": {"m": "모건스탠리"}},
         {"say": "그리고 이 질문을 숫자로 다시 확인할 날이 있습니다. 한국 시간 12월 10일 아침, 브로드컴의 4분기 실적입니다. 설명회는 7시에 열립니다.", "do": ["d", "s"], "at": {"d": "12월 10일"}}],
     "decide": D("explain", "motionboard", "기 = 질문 한 줄 + 실마리 + 판가름 날짜 (19 §4)", "끝까지 들고 갈 질문 하나와 날짜",
                 ["manual/19-market-base.md#4", "manual/09-market-daily.md#5-00"], [("kinetic", "큰 글자 연출은 쓰지 않음 (11-27 사용자)")])}, 0)

# ───────────── 승 1 — 원리 ─────────────
add({"type": "chapter", "num": "1", "title": "칩은 왜 점점 좁아지나", "icon": "layers", "look": "photo", "bg": "photo", "bg_src": "j_prog",
     "beats": [{"say": "먼저, 맞춤 칩이 왜 생기는지부터 보겠습니다."}]}, 1)

add({"type": "motionboard", "title": "칩의 3단 사다리",
     "label": "해설 · 주방 비유는 해설 — CPU·GPU·ASIC 의 일반적 성격",
     "els": {
         "a": {"kind": "card", "x": 380, "y": 360, "icon": "user", "label": "CPU", "value": "셰프 몇 명 — 무엇이든", "w": 500},
         "b": {"kind": "card", "x": 960, "y": 360, "icon": "users", "label": "GPU", "value": "조리사 수천 명 — 같은 동작을 한꺼번에", "w": 520},
         "c": {"kind": "card", "x": 1540, "y": 360, "icon": "factory", "label": "ASIC", "value": "한 메뉴 전용 라인", "w": 500},
         "a1": {"kind": "arrow", "from": "a", "to": "b"},
         "a2": {"kind": "arrow", "from": "b", "to": "c"},
         "e": {"kind": "text", "x": 960, "y": 700, "text": "대가: 메뉴가 바뀌면 라인을 새로 깔아야 한다", "size": 50, "color": "red"}},
     "beats": [
         {"say": "주방으로 생각해 보겠습니다. CPU 는 무엇이든 할 줄 아는 셰프 몇 명입니다. 매번 다른 복잡한 요리에 강합니다.", "do": ["a"], "at": {"a": "셰프"}},
         {"say": "그런데 AI 는 숫자를 곱하고 더하는 같은 계산을 수십억 번 되풀이합니다. 그래서 같은 동작을 한꺼번에 해 주는 조리사 수천 명, GPU 가 AI 의 주방이 됐습니다.", "do": ["a1", "b"], "at": {"b": "조리사"}},
         {"say": "GPU 도 아직 어떤 메뉴든 받을 준비를 하고 있습니다. 한 메뉴만 하루 수억 그릇 판다면, 그 메뉴만 찍어내는 전용 라인이 더 쌉니다. 그게 맞춤 칩입니다.", "do": ["a2", "c"], "at": {"c": "전용 라인"}},
         {"say": "대가는 하나. 메뉴가 바뀌면 라인을 새로 깔아야 하고, 맞춤 칩은 설계에 보통 수년이 걸립니다.", "do": ["e"], "at": {"e": "메뉴가"}}],
     "decide": D("explain", "motionboard", "원리 장 — 비유 하나(주방)를 끝까지, 한 칸씩 등장해 인지부하를 줄임", "CPU·GPU·ASIC 차이를 한 그림으로",
                 ["manual/19-market-base.md#3"], [("checklist", "세 칩을 목록으로 두면 '좁아지는 흐름'이 안 보임")])}, 1)

add({"type": "motionboard", "title": "왜 하필 지금 — 학습에서 추론으로",
     "label": "해설 · 학습·추론 구분은 일반 설명 · 비트코인 채굴 장비 변천은 널리 알려진 역사",
     "els": {
         "l": {"kind": "card", "x": 560, "y": 330, "icon": "flask-conical", "label": "학습 = 시험 주방", "value": "요리법이 계속 바뀜 → GPU", "w": 600},
         "r": {"kind": "card", "x": 1360, "y": 330, "icon": "repeat", "label": "추론 = 대량 주문", "value": "같은 계산 반복 → 전용 칩", "w": 600},
         "h": {"kind": "text", "x": 960, "y": 620, "text": "비트코인: CPU → GPU → 전용 칩 (계산이 안 바뀜)", "size": 44},
         "k": {"kind": "text", "x": 960, "y": 740, "text": "AI 모델은 계속 바뀐다", "size": 52, "color": "red"}},
     "beats": [
         {"say": "왜 하필 지금인가. AI 칩이 하는 일은 둘입니다. 모델을 만드는 학습, 그리고 만든 모델로 매일 답을 내는 추론. 학습은 요리법을 계속 바꿔 보는 시험 주방이라 유연한 GPU 가 유리합니다.", "do": ["l"], "at": {"l": "학습"}},
         {"say": "그런데 AI 를 쓰는 사람이 늘수록, 같은 메뉴를 수억 그릇 내는 추론이 커집니다. 거기서는 전용 라인이 유리해집니다.", "do": ["r"], "at": {"r": "추론이"}},
         {"say": "처음 있는 일은 아닙니다. 비트코인 채굴도 CPU 에서 GPU 로, 다시 전용 칩으로 옮겨 갔고 전용 칩이 이겼습니다. 다만 비트코인의 계산은 바뀌지 않습니다. AI 모델은 계속 바뀝니다. 이 차이가 영상 끝까지 따라옵니다.",
          "do": ["h", "k"], "at": {"h": "비트코인", "k": "AI 모델은"}}],
     "decide": D("explain", "motionboard", "원리 2 — '왜 지금'을 학습/추론 대비로, 과거 사례 하나와 결정적 차이를 함께", "추론이 커질수록 전용 칩이 유리해진다는 것과 그 조건(계산이 안 바뀜)",
                 ["manual/19-market-base.md#3"], [("versus", "두 의견이 아니라 두 작업의 대비 — versus 는 결에서 한 번")])}, 1)

# ───────────── 승 2 — 맞춤 칩 쪽 ─────────────
add({"type": "chapter", "num": "2", "title": "맞춤 칩 쪽 — 혹 탄의 사슬", "icon": "cpu", "look": "photo", "bg": "photo", "bg_src": "tpu_photo",
     "beats": [{"say": "그럼 혹 탄은 무엇을 근거로 GPU 보다 낫다고 했는지 보겠습니다."}]}, 2)

add({"type": "motionboard", "title": "혹 탄의 사슬 — 내 모델에 맞추면",
     "label": "해석 · 혹 탄 발언(브로드컴 3분기 콜 2026.09.02)을 고리로 나눔 · '절반 비용'은 회사의 주장으로 제3자 검증 없음",
     "els": {
         "a": {"kind": "card", "x": 400, "y": 330, "icon": "brain", "label": "고객의 AI 모델", "w": 440},
         "b": {"kind": "card", "x": 1000, "y": 330, "icon": "cpu", "label": "그 모델에 맞춘 칩", "w": 460},
         "c": {"kind": "card", "x": 1560, "y": 330, "icon": "zap", "label": "같은 전기로 더 많이", "value": "회사 주장: 절반 비용", "w": 440},
         "a1": {"kind": "arrow", "from": "a", "to": "b"},
         "a2": {"kind": "arrow", "from": "b", "to": "c"},
         "n": {"kind": "text", "x": 960, "y": 700, "text": "조건: 고객이 크고, 같은 모델을 오래 돌릴 것", "size": 48, "color": "navy"}},
     "beats": [
         {"say": "그의 사슬은 이렇습니다. 고객 회사가 자기 AI 모델을 정하고, 브로드컴이 그 모델의 계산에 맞춰 칩을 함께 설계합니다.", "do": ["a", "a1", "b"], "at": {"b": "맞춰"}},
         {"say": "그러면 쓸데없는 회로가 빠지니, 같은 전기로 더 많은 계산을 합니다. 그는 오픈AI 와 만든 칩을 예로 들었고, 질문에 답하면서는 고객마다 GPU 의 절반 비용, 그보다도 싸다고 했습니다. 다만 이건 회사의 말이고, 밖에서 검증된 숫자는 아닙니다.", "do": ["a2", "c"], "at": {"c": "절반"}},
         {"say": "가설로 정리하면, 이 사슬이 서려면 조건이 둘입니다. 칩을 따로 만들 만큼 고객이 커야 하고, 같은 모델을 오래 돌려야 합니다.", "do": ["n"], "at": {"n": "조건"}}],
     "decide": D("explain", "motionboard", "발언 → 의문 → 설명: 혹 탄의 주장을 고리로 풀고, 주장과 검증된 숫자를 구분", "맞춤 칩이 이기는 조건(큰 고객·오래 같은 모델)을 안다",
                 ["manual/19-market-base.md#3"], [("map_causal", "고리가 셋뿐인 한 줄 흐름이라 무대 하나")])}, 2)

add({"type": "checklist", "title": "맞춤 칩은 누가 사나 — 혹 탄이 밝힌 고객",
     "label": "브로드컴 3분기 콜(2026.09.02) 혹 탄 발언 — 기가와트 계획은 회사 발표 · 1GW ≈ 대형 원전 1기 출력(대략) · 구글 비중 40% 미만: 모건스탠리 노트 보도(2026.11.30, 원문 미확인)",
     "x": 150, "text_w": 1150, "skin": "dark-doc",
     "rows": [{"label": "앤트로픽: 2027년 최대 고객 예정 — 5GW → 2028년 10GW 계획", "state": "warn", "t": "앤트로픽"},
              {"label": "오픈AI: 2027년 1.3GW → 2028년 5GW+ 계획, 두 번째 고객", "state": "warn", "t": "오픈AI"},
              {"label": "구글 TPU: 해마다 수백억 달러어치", "state": "ok", "t": "구글"},
              {"label": "맞춤 칩 고객은 모두 6곳 — 소수에 몰림", "state": "warn", "t": "여섯"}],
     "beats": [
         {"say": "그 조건에 맞는 고객이 실제로 있는지 보겠습니다. 혹 탄의 말로는, 내년 최대 고객은 앤트로픽입니다. 앤트로픽 쪽 계획은 2027년 5기가와트, 2028년 10기가와트. 1기가와트는 대형 원자력 발전소 한 기의 출력과 비슷한 규모입니다.", "upto": 1},
         {"say": "두 번째는 오픈AI, 내년 1.3기가와트에서 2028년 5기가와트 넘게로 계획돼 있습니다. 그리고 구글은 해마다 수백억 달러어치 TPU 를 가져간다고 혹 탄은 말했습니다. 앤트로픽이 쓰는 칩도 구글이 설계한 이 TPU 입니다.", "upto": 3},
         {"say": "다만 고객은 모두 여섯 곳입니다. 칩을 따로 만들 만큼 큰 회사는 많지 않습니다. 모건스탠리는 가장 큰 고객인 구글의 비중도 내년엔 40% 아래일 것으로 봤습니다. 한 곳에 덜 몰리는 방향입니다.", "upto": 4}],
     "decide": D("say-vs-do", "checklist", "주장 다음의 확인 — 회사가 밝힌 고객을 한 줄씩, 쏠림은 warn", "맞춤 칩의 돈줄이 어디서, 얼마나 몰려 오는지",
                 ["manual/19-market-base.md#1-1"], [("bars", "고객별 금액이 공개되지 않아 막대를 그릴 수 없음")])}, 2)

add({"type": "bars", "title": "브로드컴 AI 반도체 매출 — 회사가 제시한 경로",
     "label": "브로드컴 3분기 콜(2026.09.02) — 2026 회계연도 약 580억 달러(실적 + 4분기 전망), 2027 약 1,150억·2028 약 2,300억은 회사 목표(분기마다 갱신 안 함) · 회계연도 11월 마감",
     "unit": "억 달러", "emph": 1, "skin": "dark-doc",
     "items": [{"label": "2026 회계연도", "value": 580, "text": "580억", "t": "580억"},
               {"label": "2027 회계연도 목표", "value": 1150, "text": "약 1,150억", "t": "1,150억"},
               {"label": "2028 회계연도 목표", "value": 2300, "text": "약 2,300억", "t": "2,300억"}],
     "beats": [
         {"say": "그래서 혹 탄은 해마다 두 배를 말합니다. 올해 약 580억 달러, 내년 약 1,150억 달러, 2028년 약 2,300억 달러. 내년 물량은 이미 확보했다고 했습니다."},
         {"say": "다만 이건 실적이 아니라 회사가 제시한 목표 경로입니다. 맞춤 칩 쪽의 숫자는 여기까지입니다. 이제 반대쪽을 보겠습니다."}],
     "decide": D("ratio", "bars", "같은 단위(억 달러) 세 해 — 두 배씩 크는 크기를 막대로, 목표임을 라벨로", "맞춤 칩 쪽이 말하는 미래의 크기",
                 ["manual/19-market-base.md#10"], [("compare", "한 회사 세 해라 표보다 막대")])}, 2)

# ───────────── 승 3 — GPU 쪽 ─────────────
add({"type": "chapter", "num": "3", "title": "GPU 쪽 — 젠슨 황의 사슬", "icon": "layers", "look": "photo", "bg": "photo", "bg_src": "j_prog",
     "beats": [{"say": "그럼 젠슨 황은 GPU 의 강점을 무엇이라고 봤는지 보겠습니다."}]}, 3)

clip, cut = jclip("j_prog", [
    ("And", 1301.1, "And so that's the advantage.", "그게 장점입니다."),
    ("It", 1302.8, "It allows for invention of new algorithms a lot more easily.", "새 알고리즘을 훨씬 쉽게 만들 수 있게 해 줍니다."),
    ("And", 1308.9, "And so because it's a programmable system,", "프로그램할 수 있는 시스템이기 때문입니다."),
    ("And", 1311.8, "and the ability to invent new algorithms is really what makes AI advance so quickly.",
     "그리고 새 알고리즘을 만들어 내는 능력이야말로, AI 를 이렇게 빨리 발전시키는 힘입니다.")], 1317.8)
add({"type": "bite", "insight": True, "who": JH, "role": JH_ROLE,
     "label": OPN + "Dwarkesh 팟캐스트 (2026.04.15 공개) · 입장: GPU — 프로그램할 수 있어서 새 알고리즘이 쉽다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "같은 인터뷰에서 그는 서로 다른 방식의 모델을 섞는 것 같은 새 구조를 예로 들며, 이렇게 말했습니다."}],
     "decide": D("said", "bite", "GPU 쪽 논리 전체를 본인 목소리로 — 혹 탄의 '내 모델에 맞추면'과 정면으로 맞서는 고리", "GPU 쪽의 근거가 '바뀌는 모델'이라는 걸 듣는다",
                 ["manual/19-market-base.md#3"], BITE_OVER)}, 3, cut)

add({"type": "motionboard", "title": "황의 사슬 — 모델이 바뀌면",
     "label": "해석 · 젠슨 황 Dwarkesh 발언(2026.04.15)을 고리로 나눔 — '어느 클라우드에나 있다'도 같은 인터뷰",
     "els": {
         "a": {"kind": "card", "x": 400, "y": 330, "icon": "settings", "label": "프로그램할 수 있는 칩", "w": 460},
         "b": {"kind": "card", "x": 1000, "y": 330, "icon": "lightbulb", "label": "새 알고리즘이 쉽다", "w": 440},
         "c": {"kind": "card", "x": 1560, "y": 330, "icon": "rocket", "label": "AI 가 빨리 바뀐다", "w": 440},
         "a1": {"kind": "arrow", "from": "a", "to": "b"},
         "a2": {"kind": "arrow", "from": "b", "to": "c"},
         "n": {"kind": "text", "x": 960, "y": 640, "text": "바뀔수록 수년 걸려 깐 전용 라인은 낡는다", "size": 48, "color": "red"},
         "m": {"kind": "text", "x": 960, "y": 770, "text": "그리고 GPU 는 누구나 빌려 쓴다 — 구글·아마존·MS·오라클 클라우드", "size": 38, "color": "muted"}},
     "beats": [
         {"say": "그의 사슬은 이렇습니다. GPU 는 프로그램할 수 있는 칩이라, 연구자가 새 계산법을 바로 시험해 볼 수 있습니다. 그래서 AI 가 빨리 바뀝니다.", "do": ["a", "a1", "b", "a2", "c"], "at": {"b": "새 계산법", "c": "빨리"}},
         {"say": "모델이 빨리 바뀌면, 수년 걸려 깐 전용 라인은 맞지 않게 될 수 있습니다. 앞에서 본 비트코인과의 차이가 바로 이 고리입니다.", "do": ["n"], "at": {"n": "수년"}},
         {"say": "그는 하나를 더 들었습니다. 맞춤 칩은 만든 회사가 직접 운영해야 하지만, GPU 는 누구나 사서 빌려줄 수 있어 구글과 아마존을 포함한 모든 클라우드에 있다는 겁니다.", "do": ["m"], "at": {"m": "모든 클라우드"}}],
     "decide": D("explain", "motionboard", "2장 혹 탄 사슬과 같은 왼쪽 → 오른쪽 틀 — 두 사슬이 어디서 갈리는지 비교되게", "GPU 가 이기는 조건(모델이 자주 바뀜·누구나 씀)을 안다",
                 ["manual/19-market-base.md#3"])}, 3)

clip, cut = jclip("j_anth", [
    ("It's", 2243.74, "It's not that there's an abundance of ASIC opportunities.", "ASIC 기회가 넘쳐나는 게 아닙니다."),
    ("There's", 2249.52, "There's only one Anthropic.", "앤트로픽은 하나뿐입니다.")], 2250.9)
add({"type": "bite", "insight": True, "who": JH, "role": JH_ROLE,
     "label": OPN + "Dwarkesh 팟캐스트 (2026.04.15 공개) · 입장: 맞춤 칩의 큰 고객은 앤트로픽 하나",
     "clip": clip, "show_en": True,
     "beats": [{"say": "그리고 그는 맞춤 칩의 고객 자체를 의심했습니다. 구글 TPU 가 크는 건 앤트로픽 덕분일 뿐이라며, 이렇게 말했습니다."}],
     "decide": D("said", "bite", "2장 고객 목록과 정면으로 부딪히는 짧은 한 마디", "같은 고객 숫자를 두고 두 사람이 다르게 읽는 것을 듣는다", ["manual/19-market-base.md#3"], BITE_OVER)}, 3, cut)

clip, cut = jclip("t_bbg", [
    ("it's", 40.88, "For them, it's a journey towards creating custom AI-accelerated silicon,", "고객들에게 이건 맞춤 AI 칩을 만들어 가는 여정입니다."),
    ("to", 47.46, "to optimize on the workload, to replace what is the de facto now, which tends to be Nvidia.", "자기 작업에 맞춰, 지금의 사실상 표준, 대개 엔비디아를 대신하려는 겁니다."),
    ("We", 57.16, "We do that, but we only have a few customers. To be exact, six.", "다만 그런 고객은 몇 곳뿐입니다. 정확히는 여섯 곳입니다.")], 61.3, ch_role=HT_ROLE, src="bbg_tan")
add({"type": "bite", "insight": True, "who": HT, "role": HT_ROLE,
     "label": OPN + "블룸버그 테크 인터뷰 (2026.06.05 공개) · 입장: 맞춤 칩 고객 여섯 곳이 엔비디아를 대신하려 한다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "두 달 뒤, 혹 탄의 셈은 달랐습니다. 6월 블룸버그 인터뷰에서 그는 고객을 이렇게 셌습니다."}],
     "decide": D("said", "bite", "'앤트로픽은 하나뿐'에 대한 상대의 답을 같은 원본 형식으로 바로 붙임 — 한쪽 목소리만 듣지 않게",
                 "같은 고객 숫자를 두고 두 사람이 하나와 여섯으로 다르게 센다는 것을 듣는다", ["manual/19-market-base.md#3"], BITE_OVER)}, 3, cut)

add({"type": "motionboard", "title": "중간 점검 — 누구 편인가",
     "label": "해석 · 💬 가설 · 젠슨 황 2026.04.15 → 혹 탄 블룸버그 2026.06.05 (고객 여섯 곳) → 브로드컴 3분기 콜 2026.09.02 (오픈AI 2위)",
     "els": {
         "l": {"kind": "card", "x": 560, "y": 360, "icon": "trending-up", "label": "성장 속도 · 고객 발표", "value": "맞춤 칩 쪽", "w": 560},
         "r": {"kind": "card", "x": 1360, "y": 360, "icon": "chart-bar", "label": "매출 크기", "value": "GPU 쪽", "w": 560},
         "s": {"kind": "card", "x": 960, "y": 690, "icon": "scale", "label": "둘 다 맞는 숫자", "value": "그런데 고객은 소수", "w": 560}},
     "beats": [
         {"say": "하나와 여섯. 그리고 9월 실적 발표에서 혹 탄은 오픈AI 가 두 번째로 큰 고객이 될 거라고까지 밝혔습니다. 다만 오픈AI 물량은 내년부터 들어갈 계획이고, 4월 인터뷰에서 젠슨 황은 오픈AI 가 대부분 엔비디아를 쓴다고 답했습니다. 성장 속도와 고객 발표는 맞춤 칩 편입니다.", "do": ["l"], "at": {"l": "오픈AI"}},
         {"say": "하지만 매출의 크기는 여전히 GPU 편이고, 맞춤 칩 고객이 칩을 따로 만들 만큼 큰 몇 곳에 몰려 있다는 그의 지적도 여전히 유효합니다.", "do": ["r", "s"], "at": {"r": "크기는", "s": "몰려"}},
         {"say": "그렇다면 남는 질문은, 맞춤 칩이 적어도 싸기는 한가입니다."}],
     "decide": D("explain", "motionboard", "승 끝의 중간 점검 저울 (19 §4) — 4월 발언 뒤 9월 숫자로 확인, 다음 의문으로 넘기는 다리", "어느 쪽 말이 어디까지 맞았는지 구분한다",
                 ["manual/19-market-base.md#4"], [("versus", "versus 는 결에서 한 번")])}, 3)

# ───────────── 전 — 정말 싼가, 그리고 뜻밖의 한 문장 ─────────────
add({"type": "chapter", "num": "4", "title": "정말 싼가 — 그리고 뜻밖의 한 문장", "icon": "receipt", "look": "photo", "bg": "photo", "bg_src": "j_margin",
     "beats": [{"say": "혹 탄은 절반 비용이라 했습니다. 젠슨 황의 생각은 달랐습니다."}]}, 4)

clip, cut = jclip("j_margin", [
    ("No", 2319.4, "No, no, no. Don't forget, even an ASIC margin is really quite high.", "아닙니다. 잊으면 안 됩니다. ASIC 마진도 꽤 높습니다."),
    ("Nvidia", 2324.4, "NVIDIA's margin is 70%, let's say. But an ASIC margin is 65%.", "엔비디아 마진을 70% 라고 하겠습니다. ASIC 마진은 65% 입니다."),
    ("What", 2329.7, "What are you really saving?", "그럼 실제로 무엇을 아끼는 겁니까?")], 2330.6)
add({"type": "bite", "insight": True, "who": JH, "role": JH_ROLE,
     "label": OPN + "Dwarkesh 팟캐스트 (2026.04.15 공개) · 입장: 맞춤 칩도 설계 회사가 마진을 가져간다 · 65% 는 그의 말, 근거 미제시",
     "clip": clip, "show_en": True,
     "beats": [{"say": "진행자가, 엔비디아가 70% 를 남기니 맞춤 칩은 성능이 조금 뒤져도 싸게 만들면 이득 아니냐고 묻자, 그는 이렇게 답했습니다."}],
     "decide": D("said", "bite", "전의 시작 — '절반 비용'에 정면으로 맞서는 원본", "값 논쟁도 두 사람의 말이 갈린다는 것을 듣는다", ["manual/19-market-base.md#4"], BITE_OVER)}, 4, cut)

add({"type": "motionboard", "title": "확인되는 숫자는 따로 있다",
     "label": "'절반 비용'·'ASIC 마진 65%'는 각 회사 경영진의 주장 · 브로드컴 총마진: 3분기 콜 CFO(4분기 약 73%, 1년 전 78%) · 출하량: Counterpoint · 금액: Omdia (2026.08)",
     "els": {
         "a": {"kind": "card", "x": 560, "y": 300, "icon": "percent", "label": "브로드컴 총마진 (회사 전망)", "value": "78% → 약 73%", "w": 600},
         "b": {"kind": "card", "x": 1360, "y": 300, "icon": "package", "label": "이유 (CFO)", "value": "맞춤 칩·메모리 비중 ↑", "w": 560},
         "c": {"kind": "text", "x": 960, "y": 600, "text": "2028년 맞춤 칩, 개수로 GPU 추월 (Counterpoint)", "size": 42},
         "d": {"kind": "text", "x": 960, "y": 720, "text": "금액으로는 GPU 우위 당분간 (Omdia)", "size": 42, "color": "red"}},
     "beats": [
         {"say": "먼저 짚을 점. 절반 비용도, 65% 마진도 각 회사 경영진의 말입니다. 밖에서 검증된 숫자가 아닙니다. 확인되는 숫자를 보겠습니다."},
         {"say": "브로드컴 재무책임자는 4분기 회사 전체 총마진을 약 73% 로 봤습니다. 1년 전엔 78% 였습니다. 이유는 맞춤 칩과, 거기 들어가는 메모리의 비중이 커진다는 것. 맞춤 칩은 매출을 크게 늘리지만 남는 비율은 조금 낮은 사업입니다.",
          "do": ["a", "b"], "at": {"a": "73%", "b": "메모리"}},
         {"say": "다만 가설로 보면, 비싼 메모리 값이 매출에 함께 잡히는 몫이 커진 탓도 있어서, 이 숫자만으로 고객이 절반 값에 산다는 증거가 되지는 않습니다. 그래서 정말 싼가에 대한 지금의 답은, 밖에서는 아직 확인할 수 없다입니다."},
         {"say": "하나 더 헷갈리기 쉬운 숫자. 조사기관 카운터포인트는 2028년 맞춤 칩이 데이터센터 GPU 를 출하 개수로 앞선다고 봅니다. 하지만 개수입니다. 옴디아는 GPU 값이 높고 오르고 있어, 금액으로는 GPU 우위가 당분간 이어진다고 봤습니다.",
          "do": ["c", "d"], "at": {"c": "카운터포인트", "d": "금액으로는"}}],
     "decide": D("explain", "motionboard", "주장과 확인된 숫자를 나눔 — 마진(사실)과 그 해석의 한계(비약 막기), 개수 vs 금액 착각", "'싸다'는 아직 확인 안 됐고, '추월'은 개수 기준이라는 것을 안다",
                 ["manual/13-script.md#4-1"])}, 4)

add({"type": "motionboard", "title": "최선호주를 바꾼 사람의 한 문장",
     "label": "모건스탠리 조지프 무어 노트(2026.11.30) — TipRanks 'Broadcom Replaces Nvidia…'·Investing.com 보도 인용, 원문 미확인 · 엔비디아–Groq 비독점 기술 라이선스·인력 영입(2025.12, CNBC 등 보도)",
     "els": {
         "h": {"kind": "text", "x": 960, "y": 240, "text": "해외 매체 제목 (11.30): 브로드컴, 엔비디아 제치고 최선호주", "size": 38, "color": "muted"},
         "q": {"kind": "text", "x": 960, "y": 350, "text": "무어: \"ASIC 대 GPU 구도를 딱히 믿지는 않는다. 다만 TPU 는 분명 경쟁력이 있다\"", "size": 40},
         "r": {"kind": "card", "x": 960, "y": 570, "icon": "clipboard-list", "label": "보도된 이유 (브로드컴 쪽)", "value": "중국 위험 적음 · 고객 분산 · 이익 대비 낮은 값", "w": 1200},
         "g": {"kind": "text", "x": 960, "y": 820, "text": "반대로 엔비디아도: 추론 전용 칩 Groq(그록) 기술을 들여옴", "size": 40, "color": "red"}},
     "beats": [
         {"say": "최선호주가 브로드컴으로 바뀌었다는 소식만 들으면, 맞춤 칩이 이긴 것처럼 들립니다. 11월 30일 해외 매체 제목도 '브로드컴이 엔비디아를 제치고 최선호주가 됐다'는 식이었습니다. 그런데 정작 노트를 쓴 모건스탠리 반도체 애널리스트 조지프 무어는 이렇게 썼습니다. ASIC 대 GPU 구도를 딱히 믿지는 않는다. 다만 구글 TPU 는 분명 경쟁력이 있고, 적어도 점유율은 지킬 것이다. 원문이 아니라 보도로 전해진 문장입니다.",
          "do": ["h", "q"], "at": {"h": "최선호주가", "q": "이렇게 썼습니다"}},
         {"say": "그럼 브로드컴을 올린 이유는 무엇인가. 보도된 이유는 중국 관련 위험이 적다는 것, 고객이 구글 하나에 덜 몰린다는 것, 이익에 비해 값이 낮다는 것 같은, 칩 대결과는 다른 주식 쪽 이유였습니다. 엔비디아에 대한 긍정 의견, 비중확대도 그대로입니다.",
          "do": ["r"], "at": {"r": "중국"}},
         {"say": "반대쪽도 마찬가지입니다. 엔비디아는 작년 12월, 추론 전용 칩 회사 그록의 기술을 들여오고 창업자를 영입했습니다. 챗봇 그록과는 다른 회사입니다. GPU 회사도 전용 칩 쪽으로 걸어 들어오고 있는 겁니다.", "do": ["g"], "at": {"g": "그록"}}],
     "decide": D("explain", "motionboard", "전 = 확인된 뒤집기 한 번 — 맞춤 칩 편으로 읽히던 '최선호주 교체'가 사실은 대결 판정이 아님. 이유는 주식 쪽 이유 셋만 — 경영진 변화는 ASIC 전망과 연결 근거가 없어 뺌(사용자 12-01 기준), '같은'으로 전부가 아님을 표시",
                 "'톱픽 교체 = ASIC 승리'라는 착각을 바로잡고, 진짜 그림은 나눠 갖기임을 안다", ["manual/19-market-base.md#4", "manual/09-market-daily.md#5-00"])}, 4)

# ───────────── 결 — 남기기 ─────────────
add({"type": "chapter", "num": "5", "title": "갈리는 고리, 그리고 12월 10일", "icon": "split", "look": "photo", "bg": "photo", "bg_src": "j_claims",
     "beats": [{"say": "그렇다면 두 사람이 정확히 어디서 갈리는지 보겠습니다."}]}, 5)

clip, cut = jclip("d_codesign", [
    ("And", 15.06, "I could, with a straight face, argue that GPUs are way better than TPUs, or TPUs are way better than GPUs.", "GPU 가 TPU 보다 훨씬 낫다고도, TPU 가 GPU 보다 훨씬 낫다고도 저는 진지하게 주장할 수 있습니다."),
    ("But", 21.04, "But it comes down to hardware-software co-design.", "결국은 하드웨어와 소프트웨어를 함께 설계하느냐입니다."),
    ("So", 22.88, "The way OpenAI's models are headed, it would potentially be a terrible decision for them to use TPUs.", "오픈AI 모델이 가는 방향이면, TPU 를 쓰는 건 끔찍한 선택일 수 있습니다."),
    ("And", 28.14, "And the way Anthropic and Google's models are headed, it's potentially a terrible decision for them to train with GPUs.", "앤트로픽과 구글 모델이 가는 방향이면, GPU 로 학습하는 게 끔찍한 선택일 수 있습니다.")], 34.5, ch_role=DP_ROLE, src="seq_dylan_a")
add({"type": "bite", "insight": True, "who": DP, "role": DP_ROLE,
     "label": OPN + "세쿼이아 캐피털 Training Data 인터뷰 (2026.06.30 공개) · 칩 회사 밖의 분석가 · 입장: 어느 칩이 나은지는 모델 설계에 달렸다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "칩을 팔지 않는 사람의 말을 먼저 듣겠습니다. 반도체 조사 회사 세미애널리시스를 세운 분석가 딜런 파텔. 6월 한 투자사 인터뷰에서 이렇게 말했습니다."}],
     "decide": D("said", "bite", "결 앞에 이해관계가 없는 제3자 원본 — 두 CEO 의 말만으로 판정하지 않게, 갈리는 고리(모델)를 남의 목소리로 먼저",
                 "누가 맞나가 아니라 '어떤 모델이냐'에 달렸다는 것을 칩 회사 밖의 사람에게서 듣는다", ["manual/19-market-base.md#4-1"], BITE_OVER)}, 5, cut)

add({"type": "versus", "insight": True, "title": "갈리는 고리 — AI 모델은 얼마나 빨리 바뀌나",
     "label": "혹 탄: CNBC 매드 머니 2026.09.14 · 젠슨 황: Dwarkesh 팟캐스트 2026.04.15 · 의견이며 사실이 아닙니다",
     "even": True,
     "left": {"value": "맞춤 칩이 범용 GPU 보다 훨씬 낫다", "label": "혹 탄 · 브로드컴 CEO (맞춤 칩 설계)", "icon": "cpu"},
     "right": {"value": "엔비디아보다 낫기는 어렵다", "label": "젠슨 황 · 발언 당시 엔비디아 CEO (GPU)", "icon": "layers"},
     "beats": [
         {"say": "두 사람의 결론을 나란히 놓겠습니다. 혹 탄은 작업에 맞춰 만든 칩이 범용 GPU 보다 언제든 훨씬 낫다고 했고, 젠슨 황은 엔비디아보다 나은 걸 만들기는 쉽지 않다고 했습니다."},
         {"question": "갈리는 고리 — AI 모델은 얼마나 빨리 바뀌나",
          "say": "딜런 파텔의 말처럼 어느 칩이 나은지는 모델이 어디로 가느냐에 달려 있습니다. 그래서 가설로 보면, 둘이 갈리는 고리는 하나입니다. AI 모델이 얼마나 빨리 바뀌느냐. 같은 모델을 오래, 크게 돌리는 회사가 늘면 깔아 둔 전용 라인이 남고 맞춤 칩이 유리합니다. 모델이 자주 바뀌면 수년 걸려 깐 라인이 낡고, GPU 가 유리합니다."},
         {"say": "두 사람 다 자기 자리가 있습니다. 혹 탄은 맞춤 칩을 설계해 파는 회사의 대표이고, 젠슨 황은 GPU 를 파는 회사를 이끌었습니다. 그래서 누가 맞는지는 말이 아니라 숫자로 봐야 합니다."}],
     "decide": D("compare", "versus", "결의 의견 정리 = 대조되는 두 의견 versus 한 장면 (19 §4-1) — 같은 질문에 반대 결론, 각자의 이해관계를 같은 무게로",
                 "'어디서 갈리나'(모델 변화 속도)와 이해관계를 가져간다", ["manual/19-market-base.md#4-1"])}, 5)

clip, cut = jclip("d_pie", [
    ("And", 64.5, "And because the market has gotten so big, niches will be carved out.", "시장이 워낙 커져서, 틈새가 생길 겁니다."),
    ("And", 68.3, "And so that makes it possible for companies to have their niche and actually make money,", "그래서 회사들이 자기 틈새를 갖고 실제로 돈을 벌 수 있습니다."),
    ("even", 72.86, "even if the majority of the pie goes to NVIDIA and TPU and Trainium.", "파이의 대부분이 엔비디아와 TPU, 트레이니엄에 가더라도요.")], 76.6, ch_role=DP_ROLE, src="seq_dylan_b")
add({"type": "bite", "insight": True, "who": DP, "role": DP_ROLE,
     "label": OPN + "세쿼이아 캐피털 Training Data 인터뷰 (2026.06.30 공개) · 입장: 모두가 자기 맞춤 칩을 갖지만 파이의 대부분은 엔비디아·TPU·트레이니엄",
     "clip": clip, "show_en": True,
     "beats": [{"say": "그럼 판 전체는 어떤 모양이 될까. 같은 인터뷰에서 딜런 파텔은 큰 회사마다 자기 맞춤 칩에 수십억 달러씩 쓰게 될 거라면서도, 이렇게 내다봤습니다."}],
     "decide": D("said", "bite", "versus 바로 뒤, 답('나눠 갖는 중')과 같은 그림을 그린 제3자의 원본 — 결론을 내레이션의 주장만으로 두지 않고, 다음 '볼 숫자'로 넘기는 다리",
                 "빼앗기보다 나눠 갖는다는 그림을 칩 회사 밖의 사람 목소리로 확인한다", ["manual/19-market-base.md#4"], BITE_OVER)}, 5, cut)

add({"type": "checklist", "title": "12월 10일 아침 (한국, 콜 7시) — 브로드컴 4분기에서 볼 것 둘",
     "label": "브로드컴 IR 공지 (12.09 수 미국 장 마감 뒤 발표, 콜 오후 5시 ET = 한국 12.10 오전 7시) · 4분기 AI 반도체 매출 전망 217억 달러: 3분기 콜(2026.09.02) · 내년 경로·고객 수는 추적표(signal_watch)에서",
     "x": 150, "text_w": 1150, "skin": "dark-doc",
     "rows": [{"label": "4분기 AI 반도체 매출 — 회사 전망 217억 달러 대비", "state": "warn", "t": "217억"},
              {"label": "새 세대 맞춤 칩이 일정대로 나오나 — 바뀌는 모델을 따라가나", "state": "warn", "t": "새 세대"}],
     "beats": [
         {"say": "그 무게를 가늠할 첫 숫자가 한국 시간 12월 10일 아침, 브로드컴 4분기 실적입니다. 볼 것은 둘입니다. 첫째, 4분기 AI 반도체 매출이 회사 전망 217억 달러에 못 미쳤는지, 넘었는지.", "upto": 1},
         {"say": "둘째, 구글 TPU 와 오픈AI 칩의 새 세대가 일정대로 나오는지. 모델이 바뀌는 속도를 맞춤 칩이 따라가고 있는지, 갈리는 고리에 가장 가까운 신호입니다.", "upto": 2}],
     "decide": D("say-vs-do", "checklist", "결-3 판가름 — 날짜·숫자 기준선이 있는 줄 둘만 (README §2-9 ⑥ 끝은 목록이 아니라 정리로, 나머지는 signal_watch)", "12월 10일 아침 무엇을 보면 되는지 두 줄로",
                 ["manual/19-market-base.md#4", "manual/README.md"], [("bars", "아직 나오지 않은 숫자라 막대로 세울 값이 없음")])}, 5)

add({"type": "checklist", "title": "이 가설이 틀릴 수 있는 경우 둘",
     "label": "가설 · 💬 이 가설에 대한 반례 · 고객 쏠림: 브로드컴 3분기 콜(고객 여섯 곳) · 모델 구조 변화 속도: 갈리는 고리(#25)",
     "x": 150, "text_w": 1150, "skin": "dark-doc",
     "rows": [{"label": "큰 고객 한 곳이 바뀌면 — 맞춤 칩 쪽이 흔들림", "state": "warn", "t": "한 곳"},
              {"label": "모델 구조가 몇 년 그대로면 — GPU 쪽이 더 빨리 밀림", "state": "no", "t": "그대로"}],
     "beats": [
         {"say": "이 가설이 틀릴 수 있는 길도 양쪽으로 하나씩 있습니다. 하나, 맞춤 칩 고객은 소수라, 큰 고객 한 곳이 계획을 바꾸면 맞춤 칩 쪽 숫자가 크게 흔들립니다.", "upto": 1},
         {"say": "다른 하나는 반대쪽입니다. 모델 구조가 몇 년씩 그대로 간다면, GPU 쪽이 생각보다 빨리 밀릴 수 있습니다.", "upto": 2}],
     "decide": D("say-vs-do", "checklist", "결의 약점 — 양쪽 방향의 반례를 하나씩 같은 무게로 (19 §1-1, README §2-9)", "한쪽 편이 아닌 위험을 함께 가져간다", ["manual/19-market-base.md#1-1"])}, 5)

add({"type": "motionboard", "title": "한국 계좌와 이어지는 곳 — 메모리",
     "label": "해석 · 브로드컴 CFO(3분기 콜): 맞춤 칩의 메모리 비중 증가 · HBM 은 GPU·맞춤 칩 모두에 들어감 · 회사별 고객 비중은 1차 출처 미확보 · 투자 권유가 아닙니다",
     "els": {
         "l": {"kind": "card", "x": 560, "y": 340, "icon": "layers", "label": "GPU", "value": "옆에 HBM", "w": 520},
         "r": {"kind": "card", "x": 1360, "y": 340, "icon": "cpu", "label": "맞춤 칩", "value": "옆에도 HBM — 양이 늘어남", "w": 560},
         "q": {"kind": "text", "x": 960, "y": 680, "text": "누가 이기느냐보다, 칩 전체가 얼마나 늘어나느냐 (해석)", "size": 46}},
     "beats": [
         {"say": "한국 계좌와 이어지는 곳은 메모리입니다. 칩 옆에 쌓아 붙이는 고속 메모리, HBM 은 GPU 에도 맞춤 칩에도 들어갑니다. 브로드컴 재무책임자는 맞춤 칩에 들어가는 메모리 양이 늘고 있다고 했습니다.", "do": ["l", "r"], "at": {"l": "GPU 에도", "r": "맞춤 칩에도"}},
         {"say": "그래서 SK하이닉스와 삼성전자에겐 누가 이기느냐보다 칩 전체가 얼마나 늘어나느냐가 더 큰 변수라고 해석할 수 있습니다. 다만 회사마다 어느 고객에 얼마나 공급하는지는 다릅니다.", "do": ["q"], "at": {"q": "칩 전체"}}],
     "decide": D("explain", "motionboard", "결 — 내 계좌로 묶기 (09 §5-00), 해석임을 표시하고 회사별 비중은 말하지 않음", "한국 투자자가 볼 변수 하나를 가져간다",
                 ["manual/09-market-daily.md#5-00"], [("checklist", "두 칩의 같은 부품(HBM)을 나란히 두는 그림이 핵심")])}, 5)

add({"type": "outro", "title": "맞춤 칩은 빼앗기보다 나눠 갖는 중 — 어디까지는 모델이 얼마나 바뀌나에 달렸다 (해석)",
     "sub": "출처는 설명란에 · 투자 권유가 아닙니다", "dark": True,
     "beats": [
         {"say": "처음 질문으로 돌아가 보겠습니다. 맞춤 칩은 GPU 의 자리를 빼앗는가. 지금 숫자로 세운 가설은, 빼앗기보다 나눠 갖는 중이라는 겁니다. 브로드컴의 최근 분기 AI 반도체 매출은 1년 새 세 배 넘게 컸지만, 크기는 아직 엔비디아 데이터센터가 여섯 배 넘게 큽니다."},
         {"say": "어디까지 나눠 갖느냐는 AI 모델이 얼마나 빨리 바뀌느냐에 달려 있습니다. 덜 바뀌면 혹 탄 쪽에, 자주 바뀌면 젠슨 황 쪽에 무게가 실립니다."},
         {"say": "12월 10일 아침, 브로드컴의 새 세대 칩 일정과 고객 수가 그 무게를 어느 쪽으로 옮기는지 확인해 볼 일입니다."}]}, 6)

# ── 버린 대안이 비어 있는 장면 채우기 + 같은 상황 다른 선택의 이유 (05 §0-9) ──
OVER_FILL = {
    "motionboard": [("checklist", "목록으로 두면 고리(원인 → 결과)의 흐름이 안 보임 — 대사의 동사를 화살표·등장이 연기"),
                    ("kinetic", "큰 글자 연출은 쓰지 않음 (11-27 사용자)")],
    "checklist": [("motionboard", "같은 무게의 항목 넷을 한 줄씩 — 흐름보다 목록이 맞음")],
    "bars": [("compare", "한 회사 세 해의 같은 단위라 표보다 막대")],
    "compare": [("bars", "두 회사 × 여러 항목이라 표")],
    "versus": [("motionboard", "두 결론을 같은 무게·같은 틀로 놓는 데는 좌우 고정 틀")],
}
DIFFERS = {12: "#4 는 두 회사의 같은 항목을 맞대는 표(compare), 여기는 한 회사의 세 해 경로를 크기로 느끼게 하는 막대 — 같은 '비율' 상황이지만 비교 대상(회사 둘 vs 해 셋)이 달라서"}
for sc in scenes:
    dc = sc.get("decide")
    if not dc:
        continue
    if not dc.get("over"):
        dc["over"] = [{"id": a, "why_not": w} for a, w in OVER_FILL.get(dc["pick"], [("motionboard", "이 장면의 말에는 다른 종류가 맞지 않음")])]
    if sc["id"] in DIFFERS:
        dc["differs"] = DIFFERS[sc["id"]]

spec = {
    "asof": "2026년 12월 1일",
    "opinion_tag": False,
    "title": "혹 탄 \"GPU 보다 훨씬 낫다\" vs 젠슨 황 \"앤트로픽은 하나뿐\" — 맞춤 칩은 GPU 자리를 빼앗을까",
    "brand": "market",
    "zoom": "off",
    "core_message": "맞춤 칩(ASIC)은 브로드컴 AI 반도체 매출이 최근 분기 1년 새 3.2배로 빠르게 크지만 크기는 엔비디아 데이터센터의 6분의 1 수준이다. 혹 탄은 'GPU 보다 훨씬 낫다', 젠슨 황은 '엔비디아보다 낫기 어렵다'고 하고, 둘이 갈리는 고리는 'AI 모델이 얼마나 빨리 바뀌나'다. 브로드컴을 최선호주로 올린 모건스탠리도 대결 구도는 믿지 않는다고 했다 — 지금은 빼앗기보다 나눠 갖는 중이고, 12월 10일 브로드컴 실적이 다음 확인이다.",
    "question": "맞춤 칩(ASIC)은 GPU 의 자리를 빼앗을까 — 무엇을 보면 되나?",
    "logic": [
        "여는 장면: 혹 탄 '범용 GPU 보다 훨씬 낫다'(CNBC 원본) → 맞춤 칩이란·브로드컴 AI 매출 → 젠슨 황 '엔비디아보다 낫기 어렵다'(원본) → 속도 vs 크기 표 → 질문 + 모건스탠리의 한 문장 + 12/10",
        "1) 원리: CPU·GPU·ASIC 주방 사다리 → 학습에서 추론으로, 비트코인과의 차이",
        "2) 맞춤 칩 쪽: 혹 탄의 사슬(내 모델에 맞추면, 조건) → 고객 여섯 곳 → 회사 목표 경로",
        "3) GPU 쪽: 황 '프로그램할 수 있어 새 알고리즘이 쉽다'(원본) → 황의 사슬 → '앤트로픽은 하나뿐'(원본) → 혹 탄 '고객 여섯 곳'(블룸버그 원본) → 중간 점검",
        "4) 전: 황 '뭘 아끼나'(원본) → 확인되는 숫자(마진 78→73%, 개수 vs 금액) → 모건스탠리 '대결 구도는 믿지 않는다' + 엔비디아의 그록",
        "5) 결: 딜런 파텔 '모델 설계에 달렸다'(제3자 원본) → versus 모델이 얼마나 빨리 바뀌나 → 딜런 파텔 '파이의 대부분은 엔비디아·TPU·트레이니엄'(원본) → 12/10 브로드컴 볼 것 둘 → 틀릴 경우 둘 → 한국 계좌 HBM → 처음 질문으로 닫기"],
    "compare_to": [
        {"value": "브로드컴 AI 반도체 매출 167억 달러 (최근 분기)", "to": "엔비디아 데이터센터 매출 1,076억 달러 (최근 분기)"},
        {"value": "브로드컴 AI 매출 +221%", "to": "엔비디아 데이터센터 +110%"},
        {"value": "브로드컴 총마진 약 73% (4분기 전망)", "to": "1년 전 78%"},
        {"value": "2028년 맞춤 칩 출하 개수 GPU 추월 (Counterpoint)", "to": "금액은 GPU 우위 (Omdia)"}],
    "analogies": [
        {"a": "셰프 · 조리사 수천 명 · 전용 라인", "b": "CPU · GPU · ASIC"},
        {"a": "시험 주방 vs 대량 주문", "b": "학습 vs 추론"},
        {"a": "메뉴가 바뀌면 라인을 새로", "b": "모델이 바뀌면 맞춤 칩이 낡음"}],
    "past_cases": [
        {"case": "비트코인 채굴 — CPU → GPU → 채굴 전용 칩, 전용 칩이 이김", "lesson": "계산이 바뀌지 않을 때 전용 칩이 완승 — AI 는 모델이 바뀐다는 점이 다름"}],
    "glossary": [
        {"term": "ASIC (맞춤 칩)", "plain": "한 가지 일만 하도록 따로 설계한 칩"},
        {"term": "GPU", "plain": "같은 계산을 한꺼번에 많이 하는 칩 — 지금 AI 계산의 중심"},
        {"term": "TPU", "plain": "구글이 브로드컴과 함께 만든 AI 맞춤 칩"},
        {"term": "학습 / 추론", "plain": "AI 모델을 만드는 일 / 만든 모델로 답을 내는 일"},
        {"term": "총마진", "plain": "매출에서 만드는 데 든 돈을 빼고 남는 비율"},
        {"term": "HBM", "plain": "칩 옆에 쌓아 붙이는 고속 메모리"},
        {"term": "최선호주(톱픽)", "plain": "증권사가 업종에서 가장 먼저 추천하는 종목 — 다른 종목 매도 의견은 아님"}],
    "package": {
        "title": "ASIC 은 GPU 를 대체할까 — 브로드컴의 1년, 엔비디아의 석 달",   # 2026-12-02 사용자 승인: 제목 3번 + 썸네일 C
        "title_options": [
            "ASIC 은 GPU 를 대체할까 — 브로드컴의 1년, 엔비디아의 석 달",
            "혹 탄 \"GPU 보다 훨씬 낫다\" vs 젠슨 황 \"앤트로픽은 하나뿐\" — 맞춤 칩은 GPU 자리를 빼앗을까",
            "모건스탠리는 왜 엔비디아 대신 브로드컴을 골랐을까 — '대결 구도는 안 믿는다'"],
        "title_why": ["주어 + 질문 + 크기 비교 (사용자 승인)", "인물 대결형 + 이름 + 따옴표 결론", "주어 + 질문 + 뒤집기 문장"],
        "thumb_test": ["C"],
        "tags": ["ASIC", "맞춤 칩", "브로드컴", "혹 탄", "젠슨 황", "엔비디아", "GPU", "TPU", "구글 TPU", "모건스탠리", "AI 반도체",
                 "추론", "앤트로픽", "오픈AI", "HBM", "SK하이닉스", "삼성전자", "브로드컴 실적"],
        "hashtags": ["ASIC", "브로드컴", "엔비디아"]},
    "footage": footage,
    "direction": {
        "pick": "hybrid-causal — 대결형(19 §5, 소프트웨어 해자 편 틀): 맞서는 두 발언으로 열고, 양쪽 사슬을 같은 왼쪽→오른쪽 무대로, 전은 확인된 숫자 + 뒤집는 한 문장",
        "over": [{"id": "docu", "why_not": "역사 사건용 — 이 편은 살아 있는 판단 대결"},
                 {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                 {"id": "moneycrew", "why_not": "평면 인포그래픽만으로는 원본 발언 맞대기를 들려줄 수 없음"}],
        "vocabulary": ["bite", "motionboard", "compare", "checklist", "bars", "versus", "chapter", "outro"],
        "refs": ["manual/19-market-base.md", "manual/09-market-daily.md#5-00-1", "projects/20261130-market-deep-ai-moat/02_script/make_hybrid.py"],
        "why": "질문이 'ASIC 이 GPU 자리를 빼앗나'라서 두 당사자의 맞선 결론(원본)과 그 사슬, 그리고 속도 vs 크기라는 어긋남을 한 편 안에서 맞대야 한다",
        "intent": "시청자는 혹 탄과 젠슨 황, 그리고 칩 회사 밖의 분석가 딜런 파텔의 말을 듣고, 지금은 빼앗기보다 나눠 갖기이며 갈리는 고리가 '모델 변화 속도'라는 것과 12월 10일 볼 숫자 넷을 들고 간다"},
    "scenes": scenes,
}

(P / "02_script/hybrid.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
(P / "02_script/cuts.json").write_text(json.dumps(CUTS, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes", len(scenes), "bites", sum(s["type"] == "bite" for s in scenes),
      "jensen sec", round(sum(g["end"] - g["start"] for v in CUTS.values() for g in v), 1))
