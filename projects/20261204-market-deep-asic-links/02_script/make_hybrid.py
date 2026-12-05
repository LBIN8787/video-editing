"""ASIC 2부작 2편 — 칩이 빨라질수록 왜 메모리가 먼저 모자라나: SRAM 칩(트레이니엄3SR)과 HBM4E (2026-12-04)

실행: python projects/20261204-market-deep-asic-links/02_script/get_sources.py   (원본 구간 받기 + 받아쓰기)
      python scripts/deep_20261204_asic_links/capture_docs.py                (발표·보도·논문 원문 화면)
      python projects/20261204-market-deep-asic-links/02_script/make_hybrid.py (hybrid.json · cuts.json · 발언 구간 mp4)
틀: 템플릿 manual/templates/market-analysis.md (견본 20261203-market-deep-asic-makers) — 기승전결 09 §5-00, 원리 먼저 템플릿 §2-1
근거: 01_research/factsheet.md · 의도: 02_script/intent.md
뺀 것: HBM 웨이퍼 '트레이드 비율 3배'(원문 문장 확인 못 함), 3SR 'SRAM 512GB'(아마존 발표에 없음),
       구리 → 빛의 물리(구리 벽 편 20261203-market-deep-copper-to-light 에서 다룸 — 이어 보기로).
"""
import json
import re
import subprocess
from difflib import SequenceMatcher
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from ytflow.stages import hybrid  # noqa: F401 — 공용 장면 등록 (템플릿 §0 대본 코드 규칙)
from ytflow.stages.directions import zoom_focus

P = Path(__file__).resolve().parents[1]
FD = P / "04_assets/footage"
SRC = FD / "_src"
OPN = "의견이며 사실이 아닙니다 · "

MG, MG_ROLE = "맷 가먼", "AWS(아마존 클라우드) CEO · 12월 1일 리인벤트 키노트"
MM, MM_ROLE = "맷 머피", "마벨 CEO"
DS, DS_ROLE = "피터 드산티스", "아마존 수석부사장 (AI 모델·자체 칩 담당) · 12월 1일 리인벤트 키노트"   # 12-04 바로잡음: 디코드·SRAM 구간은 가먼이 아니라 드산티스

AWS_KEY = {"vid": "Q4zmoZfJdEs", "who": MG, "rights": "company", "max": 60,
           "credit": "Amazon Web Services 공식 채널 (YouTube, re:Invent 2026 CEO 키노트) · 2026.12.02 공개(현지)",
           "title": "AWS re:Invent 2026 - CEO Keynote with Matt Garman", "date": "2026-12-01 키노트 (현지)"}
SOURCES = {
    "gar_dec": dict(AWS_KEY, off=4710.0),
    "gar_trn4": dict(AWS_KEY, off=1845.0),
    "gar_wide1": dict(AWS_KEY, off=4500.0, who=DS, max=90),   # 75:00~85:00 드산티스 발표 구간 (인터뷰 길게, 12-04 사용자)
    "gar_wide2": dict(AWS_KEY, off=1700.0),                   # 28:20~33:20 가먼
    "mm_wide": {"vf": "crop=1067:600:107:0,scale=1920:1080", "vid": "KIz7svOhq4s", "off": 1260.0, "who": MM, "rights": "company", "max": 90,
                "credit": "Marvell Technology 공식 채널 (YouTube, Six Five Summit 출연분) · 2026.09.14 공개(현지)",
                "title": "Marvell CEO Matt Murphy on the Next Wave of AI Infrastructure", "date": "2026-09-14 (현지)"},
    "mm_gang": {"vf": "crop=1067:600:107:0,scale=1920:1080", "vid": "KIz7svOhq4s", "off": 1420.0, "who": MM, "rights": "company", "max": 60,
                "credit": "Marvell Technology 공식 채널 (YouTube, Six Five Summit 출연분) · 2026.09.14 공개(현지)",
                "title": "Marvell CEO Matt Murphy on the Next Wave of AI Infrastructure", "date": "2026-09-14 (현지)"},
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


DOCS = {
    "src_aws_decode": ("https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip", "아마존 발표 'Trainium3SR' (2026.12.01) 원문 일부 · 인용"),
    "src_aws_pair": ("https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip", "아마존 발표 'Trainium3SR' (2026.12.01) 원문 일부 · 인용"),
    "src_ked": ("https://www.kedglobal.com/korean-chipmakers/newsView/ked202612030015", "한국경제 KED Global (2026.12.03) 기사 제목·부제 · 인용"),
    "src_arxiv": ("https://arxiv.org/abs/2403.14123", "Gholami 외, 'AI and Memory Wall' (arXiv 2403.14123, 2024.03 · IEEE Micro) 초록 · 인용"),
}
for k, (u, c) in DOCS.items():
    footage[k] = {"file": f"{k}.mp4", "url": u, "credit": c, "license": "인용 · 원문 일부", "rights": "quote", "cover": False}
BOX = json.loads((SRC / "doc_boxes.json").read_text(encoding="utf-8"))


def zf(key, i, beat, ko, delay=0.4):
    """공용 zoom_focus (템플릿 §0) + 그 박자 안에서 몇 초 뒤에 다가갈지."""
    f = zoom_focus(BOX[key], i, beat, ko=ko)
    f["delay"] = delay
    return f


scenes, CUTS = [], {}


_OLD = [0]


def add(sc, ch, cut=None):
    _OLD[0] += 1   # 처음 대본의 장면 번호 (REC_OVER·DIFFERS 는 이 번호로) — 12-04 장면 셋을 빼면서
    if sc.pop("skip", False):
        return
    sc["_old"] = _OLD[0]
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
T3D = ["manual/templates/market-analysis.md#2", "manual/13-script.md#5-1"]

# ───────────── 기 — 붙잡기 ─────────────
clip, cut = jclip("ds_dec", "gar_wide1", [
    ("To understand that, I need to explain a bit about how inference works.", "그걸 이해하려면, AI 가 답을 내는 과정을 먼저 설명해야 합니다."),
    ("Inference is actually a couple of distinct workloads working in 10.", "답을 내는 일은 사실, 서로 다른 두 가지 일이 함께 돌아가는 것입니다."),
    ("The first workload is called pre-filled, and this is where the model reads the entire prompt and builds a working representation of the conversation.",
     "첫째는 프리필, 모델이 질문 전체를 읽고 대화를 머릿속에 정리하는 단계입니다."),
    ("Pre-fill is compute intensive, so it benefits from Tranium 3's high compute capacity.", "이 단계는 계산이 많이 들어서, 계산력이 큰 트레이니엄3 에 잘 맞습니다."),
    ("Now, once the pre-fill is done, the working memory gets handed off to a second workload.", "질문 읽기가 끝나면, 정리한 대화 기억을 두 번째 일로 넘깁니다."),
    ("This is called decode or token generation.", "이것을 디코드, 곧 글자(토큰)를 만들어 내는 단계라고 부릅니다."),
    ("And decode puts entirely different demands on the AI hardware.", "글자를 쓰는 이 단계는 칩에 전혀 다른 것을 요구합니다."),
    ("For every token that's generated, the model has to read the weights plus the conversational memory to generate the next token.",
     "글자를 하나 만들 때마다, 모델은 자기가 외운 숫자 전체와 대화 기억을 다시 읽어야 다음 글자를 만들 수 있습니다."),
    ("So decode speeds depend on how fast you can move data around in memory, not how much compute you have.",
     "그래서 글자 쓰는 속도는 계산 능력이 아니라, 메모리에서 데이터를 얼마나 빨리 옮기느냐에 달렸습니다."),
    ("You essentially go from being compute bound to memory bandwidth bound.", "계산이 아니라, 메모리에서 꺼내 오는 길의 넓이에 묶이게 됩니다."),
    ("That's why high-end chips like Tranium use HBM or high bandwidth memory.", "그래서 트레이니엄 같은 고급 칩은 HBM, 길이 아주 넓은 메모리를 씁니다."),
    ("HBM is much faster than traditional memory.", "HBM 은 일반 메모리보다 훨씬 빠릅니다."),
    ("But even the fastest HBM still limits how quickly you can generate tokens.", "하지만 가장 빠른 HBM 도, 글자를 만드는 속도를 여전히 막습니다.")])
add({"type": "bite", "insight": True, "who": DS, "role": DS_ROLE,
     "label": OPN + "AWS 리인벤트 2026 CEO 키노트 안 드산티스 발표 구간 (아마존 공식 채널, 2026.12.01 현지) · 입장: AI 의 답 속도는 계산이 아니라 메모리가 정한다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "12월 1일 라스베이거스, 아마존 클라우드의 연례 행사. 아마존에서 AI 모델과 자체 칩을 함께 맡은 피터 드산티스 수석부사장이, AI 가 답을 쓰는 순간 칩 안에서 무슨 일이 벌어지는지 직접 설명했습니다."}],
     "decide": D("said", "bite", "기-1 = 이름 있는 사람의 결론 발언을 길게 — 칩과 AI 모델을 함께 맡은 아마존 책임자가 '가장 빠른 HBM 도 한계'까지 스스로 설명하는 원본 (12-04 사용자: 인터뷰를 늘려 주장을 명확히)",
                 "'왜 메모리가 병목인가'라는 영상 전체의 원리를 본인 목소리로 끝까지 듣는다", ["manual/09-market-daily.md#5-00"], BITE_OVER)}, 0, cut)

add({"skip": True, "type": "motionboard", "title": "가먼의 말을 한 줄로",
     "label": "해설 · 가먼 키노트(2026.12.01) · 아마존 발표 'Trainium3SR'(2026.12.01) — 디코드(글자 생성)는 글자마다 모델 가중치를 메모리에서 모두 읽음",
     "els": {
         "a": {"kind": "card", "x": 500, "y": 300, "icon": "type", "label": "글자 하나를 쓸 때마다", "value": "모델 전체를 메모리에서 읽는다", "w": 620},
         "b": {"kind": "card", "x": 1420, "y": 300, "icon": "gauge", "label": "그래서 답 쓰는 속도는", "value": "계산이 아니라 메모리 길이 정한다", "w": 620},
         "a1": {"kind": "arrow", "from": "a", "to": "b"},
         "t": {"kind": "text", "x": 960, "y": 640, "text": "아마존의 답: 칩 안의 메모리(SRAM)로 글자를 쓰는 칩 — 트레이니엄3SR", "size": 50, "color": "red"}},
     "beats": [
         {"say": "그의 말을 한 줄로 줄이면 이렇습니다. AI 가 글자 하나를 쓸 때마다, 모델 전체를 메모리에서 한 번씩 읽어 와야 합니다.", "do": ["a"], "at": {"a": "글자 하나를"}},
         {"say": "그래서 답을 쓰는 속도는 계산이 아니라, 메모리에서 데이터를 얼마나 빨리 꺼내 오느냐가 정합니다. 칩 바로 옆에 붙인 가장 빠른 메모리, HBM 으로도 모자라다는 뜻입니다. 이 길의 넓이, 곧 1초에 꺼내 올 수 있는 양을 메모리 대역폭이라고 부릅니다.", "do": ["a1", "b"], "at": {"b": "속도는"}},
         {"say": "그래서 아마존이 이날 내놓은 답이 트레이니엄3SR 입니다. 이름 끝의 SR 은 SRAM, 칩 안에 넣는 메모리입니다. 글자를 쓰는 일을 HBM 대신 칩 안의 메모리에 맡긴 칩입니다.", "do": ["t"], "at": {"t": "트레이니엄3SR"}}],
     "decide": D("explain", "motionboard", "발언 바로 뒤 낯선 말(디코드·메모리 대역폭)을 원인 → 결과 두 칸으로 — 쉬운 말 먼저(13 §5-1)", "가먼 말의 뜻과 아마존의 답(SRAM 칩)을 잡는다",
                 ["manual/13-script.md#5-1"])}, 0)

add({"skip": True, "type": "zoomshot", "insight": True, "clip": {"src": "src_aws_decode", "start": 0},
     "label": "원문: 아마존 발표 'Trainium3SR' (2026.12.01) — 디코드는 글자마다 모델 가중치를 모두 읽음, 가장 빠른 HBM 도 글자 생성을 제한, 칩 안 메모리(SRAM)가 그 병목을 대부분 없앰",
     "focus": [zf("src_aws_decode", 0, 0, "가장 빠른 HBM 도 글자 생성을 제한한다 — 칩 안 메모리(SRAM)가 그 병목을 대부분 없앤다", 2.5)],
     "beats": [{"say": "아마존 발표문에도 그대로 적혀 있습니다. 가장 빠른 HBM 도 글자 생성을 제한하고, 칩 안 메모리인 SRAM 이 그 병목을 대부분 없앤다."}],
     "decide": D("point", "zoomshot", "기-1 의 근거 — 발언을 회사가 글로 다시 쓴 1차 원문", "말이 아니라 회사의 공식 문장임을 본다", ["manual/09-market-daily.md#5-00"], ZOOM_OVER)}, 0)

add({"type": "zoomshot", "insight": True, "clip": {"src": "src_ked", "start": 0},
     "label": "원문: 한국경제 KED Global (2026.12.03, 라스베이거스발) — AWS 고위 임원 발언으로 보도, 칩 이름은 본문에 없음 · 보도",
     "focus": [zf("src_ked", 0, 0, "아마존, 다음 AI 칩에 HBM4·HBM4E 를 싣기 위해 삼성전자·SK하이닉스와 협력", 3.5),
               zf("src_ked", 1, 1, "SRAM 이 AI 추론(답을 내는 일)에서 뜨면서, HBM 의 앞날은 한국 메모리 회사들이 성능·값으로 얼마나 싸우느냐에 달렸다")],
     "beats": [
         {"say": "그런데 이틀 뒤, 한국경제가 라스베이거스발로 이런 기사를 냅니다. 아마존이 다음 세대 AI 칩에 삼성전자와 SK하이닉스의 HBM4, HBM4E 를 싣기 위해 두 회사와 협력하고 있다. AWS 고위 임원이 한 말로 보도됐습니다."},
         {"say": "같은 기사의 부제는 이렇게 적었습니다. SRAM 이 AI 가 답을 내는 일, 곧 추론에서 뜨면서, HBM 의 앞날은 한국 메모리 회사들이 성능과 값으로 얼마나 싸우느냐에 달렸다."}],
     "decide": D("point", "zoomshot", "기-2 부딪힘 = 결론(HBM 의 한계 → SRAM 칩)과 어긋나는 행동 하나 — 같은 회사가 같은 주에 HBM 을 더 산다는 보도 원문",
                 "'HBM 이 밀려나나, 더 커지나'의 긴장을 원문으로", ["manual/09-market-daily.md#5-00"], ZOOM_OVER)}, 0)

add({"type": "motionboard", "title": "이 영상의 질문",
     "label": "마이크론 1분기 FY27 실적: 12.17 오후 2시 30분 MT(장 마감 뒤) = 한국 12.18 오전 6시 30분 · 결론은 이 채널의 해석",
     "els": {
         "q": {"kind": "text", "x": 960, "y": 230, "text": "AI 칩이 빨라질수록, 왜 메모리가 먼저 모자랄까?", "size": 60},
         "h": {"kind": "card", "x": 560, "y": 520, "icon": "database", "label": "HBM", "value": "큰 창고 — 긴 대화·큰 모델", "w": 560},
         "s": {"kind": "card", "x": 1360, "y": 520, "icon": "zap", "label": "SRAM", "value": "빠른 답 — 글자 쓰기", "w": 560},
         "c": {"kind": "text", "x": 960, "y": 730, "text": "병목은 옮겨 간다: 계산 → 메모리 → 연결", "size": 46, "color": "red"},
         "d": {"kind": "text", "x": 960, "y": 860, "text": "첫 숫자: 12월 18일 아침 (한국) — 마이크론 1분기", "size": 34, "color": "muted"}},
     "beats": [
         {"say": "HBM 의 한계를 말하며 SRAM 칩, 트레이니엄3SR 을 내놓은 회사가, 같은 주에 다음 칩에는 HBM 을 더 싣는다고 보도됐습니다. HBM 이 밀려나는지 알려면, 먼저 이것부터 알아야 합니다. 그래서 이 영상의 질문은 하나입니다. AI 칩이 빨라질수록, 왜 메모리가 먼저 모자랄까. 걸린 것은 HBM 을 만드는 SK하이닉스와 삼성전자입니다.", "do": ["q"], "at": {"q": "질문은"}},
         {"say": "결론부터 말하면, 병목은 사라지지 않고 자리를 옮깁니다. 계산에서 메모리로, 메모리에서 칩과 칩 사이의 연결로. SRAM 칩은 HBM 을 대신한다기보다 일을 나눠 갖고, 그만큼 연결을 더 바쁘게 만듭니다.", "do": ["h", "s", "c"], "at": {"h": "HBM 을", "s": "SRAM 칩은", "c": "연결을"}},
         {"say": "그 그림을 처음 숫자로 확인할 날은 한국 시간 12월 18일 아침, 마이크론의 실적입니다.", "do": ["d"], "at": {"d": "12월 18일"}}],
     "decide": D("explain", "motionboard", "기-3 질문 선언 + 결론 먼저(09 §5-00) + 기-4 판돈(한국 메모리 — HBM 이 곧 이야기라 자연스럽게) + 판가름 날짜", "끝까지 들고 갈 질문 하나와 답의 윤곽",
                 ["manual/09-market-daily.md#5-00"], [("kinetic", "큰 글자 연출은 쓰지 않음 (11-27 사용자)")])}, 0)

# ───────────── 승 1 — 왜 칩은 메모리를 기다리나 ─────────────
add({"type": "chapter", "num": "1", "title": "왜 칩은 메모리를 기다리나", "icon": "hourglass", "look": "photo", "bg": "photo", "bg_src": "ds_dec",
     "beats": [{"say": "먼저, 왜 그렇게 되는지부터 보겠습니다."}]}, 1)

add({"type": "cutaway3d", "set": "hbm-wall", "insight": True, "title": "AI 가 글자 하나를 쓸 때 칩 안에서 생기는 일",
     "label": "가설·단순 계산(이 채널) — 트레이니엄3: FP8 2.52 PFLOPS·HBM 4.9TB/s (AWS 2025.12) · 모델은 설명용 가정: 매개변수 700억 개·8비트 ≈ 70GB, 한 사람·대화 기억 제외 · 실제는 모델·배치·압축·칩 수에 따라 다름",
     "beats": [
         {"shot": "road", "say": "드산티스의 말을 그림으로 보겠습니다. 왼쪽은 AI 모델이 들어 있는 메모리, HBM 이고, 오른쪽은 계산을 하는 곳입니다. AI 는 글자 하나를 쓸 때마다, 모델 전체를 이 길로 계산하는 곳까지 실어 와야 합니다. 그가 말한 메모리 대역폭은 이 길의 넓이입니다."},
         {"shot": "fast", "say": "계산하는 곳은 아주 빠릅니다. 실어 온 것만 있으면 순식간에 끝냅니다."},
         {"shot": "starve", "say": "문제는 길이 좁다는 것입니다. 모델을 한 번 실어 오는 동안, 계산하는 곳은 할 일이 없어 기다립니다. 실어 오면 잠깐 일하고, 다시 기다립니다. 그래서 답을 쓰는 속도는 계산이 아니라 이 길이 정합니다."},
         {"shot": "count", "say": "숫자로는 한 번만 보겠습니다. 아마존의 지금 칩 하나로 설명용 모델을 돌린다고 단순하게 계산하면, 계산만 보면 1초에 1만 8천 글자를 쓸 수 있지만, 길 때문에 실제로는 1초에 약 70 글자입니다. 계산하는 곳은 대부분의 시간을 기다립니다."}],
          "decide": D("explain", "cutaway3d", "승-1 원리 사슬 1(무엇이 병목인가 — 템플릿 §2-1) — 숫자 없이 그림 먼저(13 §5-1): 메모리 → 좁은 길 → 계산하는 곳, 모델 덩어리가 천천히 지나는 동안 '기다리는 중', 닿을 때만 잠깐 '일하는 중', 시간 막대는 거의 회색 — 숫자(18,000 vs 70)는 끝에 한 번, 가설 표시", "'기다린다'가 비유가 아니라 숫자로 250배임을 본다",
                 ["manual/templates/market-analysis.md#2-1", "projects/20261204-market-deep-asic-links/01_research/factsheet.md"], [("compare", "숫자 표로는 '계산은 남는데 메모리 길이 막혀 기다린다'가 눈에 안 보임 (12-04 사용자: \"그래픽 활용해서 시각적으로\")"), ("bars", "1만 8천 vs 70 은 막대로 그리면 한쪽이 안 보임 — 두 칸 표에 숫자로")])}, 1)

add({"type": "cutaway3d", "set": "hbm-wall", "insight": True,
     "label": "개념 재현 · 구조와 비례 단순화 — 특정 제품의 실제 배치가 아님 · 디코드에서 계산이 메모리를 기다리는 원리: 아마존 발표(2026.12.01)·Gholami 외(2024)",
     "beats": [
         {"say": "칩 전체로 보면, 이렇게 계산이 메모리를 기다리는 현상을 메모리 벽이라고 부릅니다.", "shot": "wait"},
         {"say": "물론 실제로는 여러 사람의 질문을 묶어서, 한 번 읽어 온 모델을 여럿이 함께 씁니다. 그러면 기다림은 줄지만, 이번엔 사람마다의 대화 기억이 메모리를 채웁니다. 드산티스가 말한 대화 기억이 이것입니다. 길이 좁은 문제가, 창고가 좁은 문제로 이어집니다.", "shot": "batch"}],
     "decide": D("explain", "cutaway3d", "승-1 풀이 — '계산이 메모리를 기다린다'를 칩 안의 자리로: HBM → 칩 길에 데이터가 올 때만 계산 블록이 번쩍 (템플릿 §2 '쓴다' 1 — 어디에 있고 어떻게 이어지나)",
                 "메모리 벽을 글자가 아니라 눈으로", T3D, [("motionboard", "카드로는 '기다림'이 시간으로 안 보임")])}, 1)

add({"type": "zoomshot", "insight": True, "clip": {"src": "src_arxiv", "start": 0},
     "label": "원문: Gholami 외 'AI and Memory Wall' (arXiv 2403.14123, 2024.03 · IEEE Micro) — 20년 추세: 서버 최고 계산 2년마다 3.0배, D램 대역폭 1.6배, 연결 대역폭 1.4배 (그림 1: 6만 배·100배·30배)",
     "focus": [zf("src_arxiv", 0, 0, "지난 20년, 서버의 최고 계산 성능은 2년마다 3배 — 20년이면 6만 배 (2024 논문)", 3.0),
               zf("src_arxiv", 1, 1, "D램 대역폭과 칩 사이 연결 대역폭은 2년마다 1.6배, 1.4배 — 20년 동안 100배, 30배"),
               zf("src_arxiv", 2, 2, "그래서 계산이 아니라 메모리가 AI, 특히 서비스(추론)에서 주된 병목이 됐다")],
     "beats": [
         {"say": "이건 한 칩만의 일이 아닙니다. 2024년 미국 UC 버클리 연구진의 논문은 지난 20년을 이렇게 정리했습니다. 서버의 계산 성능은 20년 동안 6만 배 커졌습니다."},
         {"say": "그런데 같은 20년 동안 메모리 길은 100배, 칩과 칩을 잇는 연결은 30배 커졌습니다. 계산이 달리는 동안 길은 걸어온 셈입니다."},
         {"say": "그래서 연구진은 AI, 특히 답을 내는 서비스에서는 계산보다 메모리가 주된 병목이 됐다고 결론 내렸습니다. 셋 중 가장 느리게 큰 게 연결이라는 점도 기억해 두겠습니다. 뒤에서 다시 나옵니다."}],
     "decide": D("point", "zoomshot", "승-1 확인 — 한 칩의 계산을 20년 추세로 넓히는 1차 원문(논문 초록), 연결까지 셋의 순서를 한 번에", "병목의 순서(계산 > 메모리 > 연결)가 우연이 아니라 20년 추세임을",
                 ["manual/09-market-daily.md#5-00"], ZOOM_OVER)}, 1)

clip, cut = jclip("g_trn4b", "gar_wide2", [
    ("Last year, we announced Trainium 4, and the chip-level performance that we're seeing is actually higher than we projected last year.",
     "작년에 트레이니엄4 를 예고했는데, 지금 칩에서 보이는 성능은 작년 예상보다 오히려 높습니다."),
    ("Compared to Trainium 3, Trainium 4 will deliver 10 times higher FP4 compute, 5 times more memory bandwidth, and twice as much memory capacity,",
     "트레이니엄3 와 비교해 트레이니엄4 는 계산이 10배, 메모리 길이 5배, 메모리 용량이 2배가 됩니다."),
    ("all while being twice as power-efficient as Trainium 3.", "그러면서 전기 효율도 트레이니엄3 의 두 배입니다."),
    ("We expect Trainium 4 Ultra Servers to start landing in production in the second half of 2027.", "트레이니엄4 서버는 2027년 하반기부터 실제로 깔리기 시작할 것으로 봅니다.")])
add({"type": "bite", "insight": True, "who": MG, "role": MG_ROLE,
     "label": OPN + "AWS 리인벤트 2026 CEO 키노트 (아마존 공식 채널, 2026.12.01 현지) · 회사 목표 — 트레이니엄4 는 2027 하반기",
     "clip": clip, "show_en": True,
     "beats": [{"say": "다음 칩의 목표에서도 같은 순서가 보입니다. 같은 키노트에서 AWS 의 맷 가먼 CEO 는 다음 칩을 이렇게 소개했습니다."}],
     "decide": D("said", "bite", "승-1 의 현재형 근거 — 같은 CEO 가 다음 칩의 계산·메모리 길·용량 배수를 한 문장에", "20년 추세가 2027년 칩에서도 이어진다는 것을 당사자 목소리로",
                 ["manual/09-market-daily.md#5-00"], BITE_OVER)}, 1, cut)

add({"type": "bars", "title": "트레이니엄4 목표 — 트레이니엄3 대비 몇 배 (회사 목표, 2027 하반기)",
     "label": "아마존 발표·가먼 키노트 (2026.12.01) — FP4 계산 10배·메모리 대역폭 5배·메모리 용량 2배 · 계산은 FP4(더 거친 숫자 형식) 기준이라 같은 잣대 아님 · 실적이 아니라 목표",
     "unit": "배", "emph": 0, "skin": "dark-doc",
     "items": [{"label": "계산 (FP4)", "value": 10, "text": "10배", "t": "계산은"},
               {"label": "메모리 길 (대역폭)", "value": 5, "text": "5배", "t": "메모리 길은"},
               {"label": "메모리 용량", "value": 2, "text": "2배", "t": "용량은"}],
     "beats": [
         {"say": "계산은 10배, 메모리 길은 5배, 메모리 용량은 2배."},
         {"say": "계산 목표가 메모리 길 목표의 두 배입니다. 다만 계산은 더 가벼운 방식으로 센 숫자라, 그대로 견줄 수는 없습니다. 분명한 것은 계산을 늘리려면 메모리도 함께 크게 늘려야 한다는 점입니다. 그래서 칩 회사들은 메모리를 칩에 최대한 가까이 붙입니다. HBM 입니다."}],
     "decide": D("ratio", "bars", "승-1 확인 — 같은 단위(배수) 셋을 막대로, 목표·잣대 차이는 라벨과 말로", "다음 칩에서도 계산 > 메모리 길 > 용량 순서",
                 ["manual/09-market-daily.md#5-00"], [("compare", "한 칩의 같은 단위(배수) 셋이라 표보다 막대")])}, 1)

# ───────────── 승 2 — HBM: 왜 칩 옆에 쌓나, 어디까지 되나 ─────────────
add({"type": "chapter", "num": "2", "title": "HBM — 왜 칩 바로 옆에 쌓나", "icon": "layers", "look": "photo", "bg": "photo", "bg_src": "g_trn4b",
     "beats": [{"say": "그럼 HBM 은 어떻게 생겼고, 왜 칩 바로 옆에 붙는지 보겠습니다."}]}, 2)

add({"type": "cutaway3d", "set": "hbm-wall", "insight": True,
     "label": "개념 재현 · 구조와 비례 단순화 — HBM3E 1,024비트·HBM4 2,048비트(JEDEC HBM4 표준, 2025.04) · 맞춤 HBM: 마벨 실적 자료 'Custom HBM'(2026.12.01), 삼성 메타용 맞춤 HBM4E 보도(트렌드포스 2026.11.17)",
     "titles": {"lanes": [None, "칩 바로 옆, 1천~2천 가닥의 선"], "stack": [None, "D램 12층을 쌓고 수직으로 뚫다"]},
     "labels": {"TSV — 층을 뚫은 수직 통로": "층을 뚫은 수직 통로", "바닥 칩(베이스 다이)": "바닥 칩", "인터포저 위 선 — 스택 하나에 1,024~2,048 가닥": "칩과 메모리를 잇는 선 — 1천~2천 가닥", "앞뒤 둘레 — 칩 밖 연결(SerDes) 자리": "앞뒤 둘레 — 칩 밖으로 내보내는 회로 자리"},
     "beats": [
         {"say": "HBM 은 D램 칩을 아파트처럼 층층이 쌓은 메모리입니다. 지금 주력은 12층. 층마다 구멍을 뚫어 위아래를 수직 통로로 잇고, 맨 아래에는 신호를 정리하는 바닥 칩이 있습니다.", "shot": "stack"},
         {"say": "이렇게 쌓는 건 길을 넓히기 위해서입니다. HBM 한 묶음과 칩 사이에는 데이터 선이 1천 가닥, 새 HBM4 는 2천 가닥 넘게 깔립니다. 이렇게 촘촘한 선은 보통 기판에는 못 깔아서, 칩과 메모리를 얇은 실리콘 판 위에 바로 붙여 올립니다. HBM 이 칩 바로 옆에 붙는 이유입니다.", "shot": "lanes"},
         {"say": "그런데 한계가 있습니다. 위에서 보면 HBM 은 칩의 가장자리에 붙는데, 칩 밖으로 결과를 내보내는 회로도 같은 가장자리를 씁니다. 둘레는 정해져 있으니 메모리를 끝없이 붙일 수는 없습니다. 층을 더 쌓으면 열이 빠지기 어렵습니다.", "shot": "shore"},
         {"say": "그래서 메모리 회사는 다른 길도 엽니다. 맨 아래 바닥 칩을 고객의 칩에 맞춰 만드는 맞춤 HBM 입니다. 바닥 칩에는 고객이 원하는 회로를 담고, 위의 D램 층은 메모리 회사가 쌓습니다.", "shot": "base"}],
     "decide": D("explain", "cutaway3d", "승-2 원리 사슬 2(HBM 의 장점과 한계는 어디서 오나) — 처음 듣는 말 넷(TSV·바닥 다이·인터포저·맞춤 HBM)이 한 장에 몰리고, 칩 둘레라는 '자리'가 한계의 이유라 3D (템플릿 §2 '쓴다' 1·2·3: 고객 몫 바닥 다이 = 금색)",
                 "HBM 이 왜 칩 옆인지(선이 많아서), 왜 무한히 못 늘리나(둘레·높이), 맞춤이 어디서 생기나(바닥 다이)를 눈으로", T3D,
                 [("zoomshot", "표준 문서는 숫자만 — 자리(둘레)가 안 보임"), ("motionboard", "카드로는 층·선·둘레의 관계가 안 보임")])}, 2)

add({"type": "motionboard", "title": "HBM 은 누가 만드나 — 그리고 ASIC 이 끼어드는 자리",
     "label": "삼성 메타용 맞춤 HBM4E·2nm 바닥 다이: 트렌드포스(2026.11.17) 보도 · 마이크론 엔비디아와 맞춤 HBM4E: 4분기 FY26 콜 보도 · 아마존-삼성·SK하이닉스 HBM4·HBM4E: 한국경제(2026.12.03) 보도 · 마지막 줄은 이 채널의 해석",
     "els": {
         "m": {"kind": "card", "x": 960, "y": 290, "icon": "factory", "label": "D램 층을 쌓는 곳", "value": "SK하이닉스 · 삼성전자 · 마이크론", "w": 820},
         "c1": {"kind": "card", "x": 400, "y": 570, "icon": "cpu", "label": "메타", "value": "삼성과 맞춤 HBM4E (보도)", "w": 480},
         "c2": {"kind": "card", "x": 960, "y": 570, "icon": "cpu", "label": "엔비디아", "value": "마이크론과 맞춤 HBM4E (보도)", "w": 480},
         "c3": {"kind": "card", "x": 1520, "y": 570, "icon": "cpu", "label": "아마존", "value": "삼성·SK하이닉스 HBM4·4E (보도)", "w": 500},
         "t": {"kind": "text", "x": 960, "y": 810, "text": "칩이 맞춤이 될수록, 메모리도 고객과 같이 설계한다 (해석)", "size": 46, "color": "red"}},
     "beats": [
         {"say": "이 HBM 을 만드는 곳은 사실상 셋, SK하이닉스와 삼성전자, 그리고 미국의 마이크론입니다.", "do": ["m"], "at": {"m": "SK하이닉스와"}},
         {"say": "그리고 맞춤 칩, ASIC 이 커질수록 이 회사들의 일은 달라집니다. 칩이 고객 맞춤이면 바닥 칩도 그 칩에 맞춰야 합니다. 삼성전자는 메타용 맞춤 HBM4E 를 개발하고 있다는 보도가 나왔고, 마이크론은 엔비디아와 맞춤 HBM4E 를 만든다고 밝힌 것으로 보도됐습니다. 아마존도 다음 칩의 HBM 을 삼성, SK하이닉스와 함께한다고 보도됐습니다.", "do": ["c1", "c2", "c3"], "at": {"c1": "메타용", "c2": "엔비디아와", "c3": "아마존도"}},
         {"say": "이 채널의 해석으로는, 메모리가 더 이상 아무 칩에나 꽂는 부품이 아니라, 고객의 칩과 같이 설계하는 부품이 되어 간다는 뜻입니다. 메모리 길이 모자란 데 더해, ASIC 이 커질수록 메모리 회사가 바빠지는 또 하나의 이유입니다.", "do": ["t"], "at": {"t": "해석으로는"}}],
     "decide": D("explain", "motionboard", "승-2 확인 — 맞춤 HBM 이 실제 고객(메타·엔비디아·아마존)과 메모리 회사 셋의 관계로 어떻게 나타나나, 보도는 '보도'로", "한국 메모리 회사가 ASIC 과 이어지는 자리를 관계 한 장으로",
                 ["manual/09-market-daily.md#5-00"], [("checklist", "목록이면 '고객 ↔ 메모리 회사' 짝이 안 보임")])}, 2)

# ───────────── 전 — 뒤집기 ─────────────
add({"type": "chapter", "num": "3", "title": "그런데 — 칩 안의 메모리", "icon": "split", "look": "photo", "bg": "photo", "bg_src": "ds_dec",
     "beats": [{"say": "지금까지는 메모리를 칩 옆으로 당기는 이야기였습니다. 계산은 빨라지고, 메모리 길은 못 따라오고, 그래서 HBM 을 옆에 쌓지만 둘레와 높이에는 한계가 있습니다. 그런데 아마존은 한 걸음 더 갑니다. 글자 쓰기를 칩 안의 메모리로."}]}, 3)

clip, cut = jclip("ds_sram", "gar_wide1", [
    ("That's where SRAM or on-chip memory comes into play.", "그래서 SRAM, 곧 칩 안의 메모리가 등장합니다."),
    ("SRAM largely removes the memory access bottleneck, but SRAM costs more and takes up space on your chip.",
     "SRAM 은 메모리에서 꺼내 오는 병목을 대부분 없애 주지만, 더 비싸고 칩의 자리를 차지합니다."),
    ("So if you put too much SRAM on your chip, you end up compromising those other workloads like pre-fill or model training.",
     "그래서 칩에 SRAM 을 너무 많이 넣으면, 질문 읽기나 모델 학습 같은 다른 일을 희생하게 됩니다."),
    ("Now, Tranium 3 already has an immense amount of SRAM for an AI accelerator chip, and we used that SRAM to achieve those speeds that I mentioned to you a moment ago.",
     "트레이니엄3 에는 이미 AI 칩치고 아주 많은 SRAM 이 들어 있고, 앞서 말한 속도도 그 SRAM 으로 냈습니다."),
    ("But we asked ourselves, what if we had more SRAM? A lot more.", "그런데 우리는 물었습니다. SRAM 이 더 있다면? 훨씬 더."),
    ("And that's why we built Tranium 3 SR, a brand new Tranium instance with specialized SRAM-based AI chips.",
     "그래서 만든 것이 트레이니엄3SR, SRAM 을 중심으로 만든 AI 전용 칩을 쓴 새 트레이니엄입니다."),
    ("And this allows us to further optimize the token generation workload.", "이것으로 글자 쓰는 일을 더 빠르게 다듬을 수 있습니다."),
    ("Tranium 3 SR is built from specialized Annapurna hardware, including a new SRAM-based chip that works in conjunction with Tranium 3 to offload the decode phase of the inference workload.",
     "트레이니엄3SR 은 아마존 칩 팀(안나푸르나)이 만든 장비로, 새 SRAM 칩이 트레이니엄3 와 함께 일하며 글자 쓰는 단계를 넘겨받습니다."),
    ("And this allows us to speed up token generation significantly.", "그래서 글자를 훨씬 빨리 만들어 냅니다."),
    ("All of it runs on one fully integrated inference stack, two chips, one scale-out network, EFA, and one software development kit.",
     "이 모두가 하나로 묶인 구조 위에서 돕니다. 칩 둘, 칩을 잇는 네트워크 하나, 개발 도구 하나.")])
add({"type": "bite", "insight": True, "who": DS, "role": DS_ROLE,
     "label": OPN + "AWS 리인벤트 2026 CEO 키노트 안 드산티스 발표 구간 (아마존 공식 채널, 2026.12.01 현지) · 입장: SRAM 은 병목을 없애지만 비싸고 자리를 차지한다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "드산티스는 HBM 의 한계를 말한 바로 다음, 아마존의 답을 이렇게 내놓았습니다."}],
     "decide": D("said", "bite", "전-1 — 결론 발언의 바로 뒷부분: SRAM 의 장점과 대가를 같은 사람이 한 호흡에", "SRAM 이 공짜 해법이 아니라는 것을 당사자 목소리로",
                 ["manual/09-market-daily.md#5-00"], BITE_OVER)}, 3, cut)

add({"type": "cutaway3d", "set": "hbm-wall", "insight": True,
     "label": "개념 재현 · 구조와 비례 단순화 — SRAM 칩 수·배치는 그림일 뿐(아마존은 숫자를 밝히지 않음) · 트레이니엄3 가 프리필, SRAM 칩이 디코드: 아마존 발표(2026.12.01)",
     "beats": [
         {"say": "SRAM 은 계산 회로 바로 곁, 칩 안에 있는 메모리입니다. 칩 밖으로 나갈 필요가 없으니 훨씬 빠릅니다. 대신 칩 면적을 계산 회로와 나눠 써야 합니다. 게다가 SRAM 은 한 칸을 만드는 데 부품이 여섯 개 들고, D램은 둘이면 됩니다. 그래서 같은 자리에 담는 양이 훨씬 적습니다. 드산티스가 말한 '비싸고 자리를 차지한다'가 이것입니다.", "shot": "sram"},
         {"say": "원리대로라면 큰 모델은 SRAM 칩 하나에 다 담기 어렵고, 여러 칩에 조각내 나눠 담게 됩니다. 아마존은 칩 구성을 밝히지 않았습니다. 나눠 담으면 글자 하나를 쓸 때마다 조각들이 서로 결과를 주고받아야 합니다. 메모리를 기다리던 문제가, 칩과 칩 사이의 길을 기다리는 문제로 옮겨 갑니다.", "shot": "split"},
         {"say": "그래서 아마존도 드산티스의 말대로 이 칩을 혼자 두지 않았습니다. 질문 읽기는 HBM 을 단 트레이니엄3 가, 글자 쓰기는 SRAM 칩이 맡고, 둘을 네트워크 하나로 묶었습니다. SRAM 칩은 HBM 칩을 대신하는 게 아니라, 짝으로 일합니다."}],
     "decide": D("explain", "cutaway3d", "전 원리 사슬 3(SRAM 의 장점과 대가는 어디서 오나) — 칩 안 메모리 → 작다 → 나눠 담기 → 칩 사이 연결, '자리와 연결'이라 3D (템플릿 §2 '쓴다' 1)",
                 "SRAM 이 메모리 벽을 없애는 게 아니라 연결로 옮긴다는 것을 눈으로", T3D,
                 [("motionboard", "카드로는 '조각이 여러 칩에 퍼지고 그 사이가 바빠짐'이 안 보임")])}, 3)

add({"skip": True, "type": "zoomshot", "insight": True, "clip": {"src": "src_aws_pair", "start": 0},
     "label": "원문: 아마존 발표 'Trainium3SR' (2026.12.01) — SRAM 칩은 트레이니엄3 와 함께 일함, 트레이니엄3 가 프리필, 새 칩이 디코드, 칩 둘·고속 네트워크 하나·개발 도구 하나",
     "focus": [zf("src_aws_pair", 0, 0, "트레이니엄3 가 질문 읽기(프리필)를 맡고, 새 칩이 글자 쓰기(디코드)를 넘겨받는다", 2.0),
               zf("src_aws_pair", 1, 1, "칩 두 개, 고속 네트워크 하나, 개발 도구 하나로 묶은 통합 구조")],
     "beats": [
         {"say": "발표문 그대로입니다. 트레이니엄3 가 질문 읽기를 맡고, 새 칩이 글자 쓰기를 넘겨받는다."},
         {"say": "그리고 칩 두 개를 고속 네트워크 하나로 묶었다. SRAM 칩은 HBM 칩을 대신하는 게 아니라, 짝으로 일합니다."}],
     "decide": D("point", "zoomshot", "전-2 ③ 원리를 거꾸로 — SRAM 칩도 HBM 칩과 네트워크가 있어야 일한다는 1차 원문", "'SRAM 으로 글자를 쓰는 칩'이 실제로는 'HBM 칩과 짝'이라는 것",
                 ["manual/09-market-daily.md#5-00"], ZOOM_OVER)}, 3)

add({"type": "motionboard", "title": "아마존의 말과 행동",
     "label": "해석 · 리인벤트 키노트(드산티스·드산티스)·아마존 발표(2026.12.01) — 트레이니엄3SR·트레이니엄4 목표 · 한국경제(2026.12.03) 보도 — 다음 세대 AI 칩(이름은 본문에 없음)",
     "els": {
         "s": {"kind": "card", "x": 480, "y": 300, "icon": "message-circle", "label": "말 (12.01)", "value": "HBM 도 한계 → SRAM 으로 글자 쓰는 칩", "w": 660},
         "d": {"kind": "card", "x": 1440, "y": 300, "icon": "file-text", "label": "행동 (12.01~03)", "value": "메모리 길 5배·용량 2배 + HBM4·4E (보도)", "w": 700},
         "k": {"kind": "text", "x": 960, "y": 640, "text": "SRAM 은 HBM 을 대신하나, 일을 나눠 갖나", "size": 54, "color": "red"}},
     "beats": [
         {"say": "정리하면 이렇습니다. 아마존은 HBM 의 한계를 말하며 SRAM 으로 글자를 쓰는 칩을 내놓았습니다. 그런데 같은 날 밝힌 트레이니엄4 의 목표는 메모리 길 다섯 배, 용량 두 배입니다. 그리고 이틀 뒤, 다음 세대 칩의 HBM 을 삼성, SK하이닉스와 함께한다는 보도가 나왔습니다.", "do": ["s", "d"], "at": {"s": "한계를", "d": "같은 날"}},
         {"say": "그래서 질문은 'HBM 이 밀려나나'에서 이렇게 바뀝니다. SRAM 칩이 HBM 의 일을 빼앗는가, 아니면 일을 나눠 갖는가. 여기서 두 시각이 갈립니다.", "do": ["k"], "at": {"k": "빼앗는가"}}],
     "decide": D("say-vs-do", "motionboard", "전-2 ① 말과 행동 — 같은 회사의 같은 주 발표·보도를 나란히, 전-3 갈리는 고리 한 줄", "'HBM 이 끝나나'에서 '일을 어떻게 나누나'로 질문이 바뀌는 순간",
                 ["manual/09-market-daily.md#5-00"], [("versus", "한 회사의 말과 행동 대조 — 두 시각 versus 는 바로 다음 장면에서 한 번")])}, 3)

add({"type": "versus", "insight": True, "title": "갈리는 고리 — SRAM 칩이 '빠른 답'을 얼마나 가져가나",
     "label": "한국경제 기사 부제(2026.12.03) · SK하이닉스 1분기 실적 발표(2026.04.23, 다른 회사 SRAM 칩을 두고 한 말 · 보도)",
     "left": {"value": "HBM 의 앞날은 성능·값 경쟁에", "label": "한국경제 부제 (12.03) — 경쟁 압박", "icon": "newspaper"},
     "right": {"value": "SRAM 칩은 보완 — 하이브리드로", "label": "SK하이닉스 (04.23 실적 발표 · 보도) — 보완", "icon": "database"},
     "near": {"set": "hbm-wall", "shot": "near", "core": "계산", "sram": "SRAM — 칩 안: 가깝고 빠르지만 작다", "hbm": "HBM — 칩 옆: 크지만 조금 멀다"},
     "beats": [
         {"say": "두 시각이 가리키는 곳은 같습니다. 칩 안의 SRAM 은 계산 바로 옆이라 빠르지만, 담을 수 있는 양이 작습니다. 칩 옆의 HBM 은 조금 멀지만, 훨씬 많이 담습니다. 이 둘을 두고 해석이 갈립니다."},
         {"say": "국내 매체 한국경제는 기사 부제에서, SRAM 이 추론에서 뜨면서 HBM 의 앞날은 한국 회사들의 성능과 값 경쟁에 달렸다고 적었습니다. 반면 SK하이닉스는 아마존의 새 칩이 나오기 일곱 달 전인 4월 실적 발표에서, 다른 회사의 SRAM 칩을 두고 이렇게 말한 것으로 보도됐습니다. SRAM 칩은 빠르지만 용량이 작아 기존 구조를 대체하지 않고 보완한다. 빠른 답은 SRAM 칩이, 크고 복잡한 일은 HBM 을 단 칩이 맡는 하이브리드가 될 가능성이 높다고 봤습니다."},
         {"question": "갈리는 고리 — SRAM 칩이 '빠른 답'을 얼마나 가져가나",
          "say": "갈리는 곳은 하나입니다. AI 의 일 가운데 빠른 답, 곧 글자 쓰기가 얼마나 커지느냐. 대화가 길어지고 모델이 커질수록 큰 창고인 HBM 이 더 필요하고, 빠른 답 경쟁이 커질수록 SRAM 칩의 몫이 커집니다."},
         {"say": "다만 SK하이닉스는 HBM 을 파는 회사이고, 보완이라는 건 그 회사의 주장입니다. 지금 확인된 것은 아마존 스스로 두 칩을 짝으로 묶었다는 것까지입니다. 나머지는 숫자로 확인해야 합니다."}],
     "decide": D("compare", "versus", "전-3·두 시각 — 같은 질문(SRAM 이 HBM 을 대신하나)에 결론이 반대인 매체 vs 메모리 회사를 같은 무게로, 이해관계·시점을 말로", "'어디서 갈리나'(빠른 답의 몫)를 가져간다",
                 ["manual/09-market-daily.md#5-00"])}, 3)

clip, cut = jclip("m_gang2", "mm_wide", [
    ("But when I look going forward, the, the, the, the TAM opportunity is massive and the technological advancement right now is still early.",
     "앞을 보면, 시장 기회는 엄청나게 크고, 기술 발전은 아직 초기입니다."),
    ("I mean, the real big one is this is where the connectivity comes in guys, just to, just to kind of wrap this.", "정말 큰 건, 바로 여기서 연결이 들어옵니다."),
    ("You still haven't seen mass deployments of, of GPUs and AI accelerators scaled up.", "GPU 와 AI 칩을 크게 묶어 대량으로 까는 건 아직 보지 못했습니다."),
    ("You haven't seen it. It's, it's, you know, this is all in front of us.", "아직 안 왔습니다. 이건 전부 앞으로의 일입니다."),
    ("I mean, think about the compute and memory power that's going to get unlocked when you can gang up in daisy chain.",
     "칩들을 줄줄이 엮을 수 있게 되면 풀려날 계산과 메모리의 힘을 생각해 보십시오."),
    ("Now, you know, multiples of DPUs inside a rack, multiple racks and pods together scale across is one that we didn't really talk about, but that DCI application I talked about, which was just sending data traffic between data centers.",
     "랙 안의 여러 칩, 여러 랙과 묶음, 그리고 데이터센터와 데이터센터 사이까지 데이터를 주고받는 연결입니다."),
    ("You're going to be able to fairly soon, coherently connect up clusters in different data centers and have them operate as one.",
     "머지않아 서로 다른 데이터센터의 칩 묶음을 이어, 하나처럼 움직이게 할 수 있을 것입니다."),
    ("So this era of connectivity, I'm telling you, is going to unleash a whole new wave of innovation.", "그래서 이 연결의 시대가, 새로운 혁신의 물결을 풀어놓을 것입니다."),
    ("It's going to enable new use cases. It's going to enable costs to come down, performance to go up. None of this has happened yet.",
     "새로운 쓰임이 생기고, 값은 내려가고, 성능은 올라갑니다. 이 중 어느 것도 아직 일어나지 않았습니다.")])
add({"type": "bite", "insight": True, "who": MM, "role": MM_ROLE,
     "label": OPN + "식스 파이브 서밋 인터뷰 (마벨 공식 채널, 2026.09.14 공개) · 입장: 칩을 엮는 연결이 풀려야 계산·메모리가 풀린다",
     "clip": clip, "show_en": True,
     "beats": [{"say": "그리고 어느 쪽이든 더 바빠지는 곳이 하나 있습니다. 칩과 칩을 잇는 회사, 마벨의 맷 머피 CEO 는 지난 9월 인터뷰에서 이렇게 말했습니다."}],
     "decide": D("said", "bite", "승-4 끝 고리(연결) — 메모리 벽의 다음 장을 연결 회사 CEO 본인이, 1편 끝 발언(m_next)과 다른 구간", "병목이 메모리에서 연결로 옮겨 간다는 것을 당사자 목소리로",
                 ["manual/09-market-daily.md#3-0-5"], BITE_OVER)}, 4, cut)

add({"type": "motionboard", "title": "병목이 옮겨 가는 순서",
     "label": "해석 · 20년 추세: Gholami 외(2024) 계산 6만 배·메모리 길 100배·연결 30배",
     "els": {
         "c": {"kind": "card", "x": 330, "y": 330, "icon": "cpu", "label": "1. 계산", "value": "20년 6만 배", "w": 460},
         "m": {"kind": "card", "x": 960, "y": 330, "icon": "database", "label": "2. 메모리 (HBM·SRAM)", "value": "20년 100배", "w": 500},
         "n": {"kind": "card", "x": 1590, "y": 330, "icon": "cable", "label": "3. 연결 (칩·랙 사이)", "value": "20년 30배", "w": 480},
         "a1": {"kind": "arrow", "from": "c", "to": "m"},
         "a2": {"kind": "arrow", "from": "m", "to": "n"},
         "t": {"kind": "text", "x": 960, "y": 660, "text": "다음 병목 — 칩과 칩을 잇는 길", "size": 48, "color": "red"}},
     "beats": [
         {"say": "머피의 말은 메모리 벽의 다음 장입니다. 메모리를 칩 옆으로, 칩 안으로 당길수록 칩 하나에 담기는 양은 한정되고, 모델과 대화 기억은 여러 칩, 여러 랙에 나눠 담깁니다.", "do": ["c", "a1", "m"], "at": {"m": "메모리를"}},
         {"say": "그러면 칩 사이의 길이 다음 병목이 됩니다. 앞의 논문에서 셋 중 가장 느리게 큰 게 바로 이 연결이었습니다. 계산, 메모리, 그리고 연결. 1편 끝에서 머피가 말한 순서 그대로입니다. 다만 마벨은 연결을 파는 회사입니다.", "do": ["a2", "n"], "at": {"n": "연결이었습니다"}},
         {"say": "그래서 메모리 다음으로 지켜볼 곳은, 칩과 칩을 잇는 길입니다.", "do": ["t"], "at": {"t": "칩과 칩을"}}],
     "decide": D("explain", "motionboard", "승-4 다리 — 병목 셋의 순서를 화살표 하나로, 연결의 물리는 이 편에서 다루지 않음(구리 벽 편은 미공개 — 언급 안 함, 12-04 사용자)", "계산 → 메모리 → 연결 사슬 전체를 한 장에",
                 ["manual/templates/market-analysis.md#2-1", "manual/09-market-daily.md#3-0-5"], [("cutaway3d", "dc-rack 의 구리·빛은 구리 벽 편에서 이미 보여 줌 — 같은 샷 되풀이 안 함")])}, 4)

# ───────────── 결 — 닫기 ─────────────
add({"type": "motionboard", "title": "처음 질문으로 — 답은 조건으로",
     "label": "해석 · 원리: 아마존 발표·리인벤트 키노트(드산티스, 2026.12.01), Gholami 외(2024) · 두 시각: 한국경제(12.03)·SK하이닉스(04.23 보도)",
     "els": {
         "q": {"kind": "text", "x": 960, "y": 210, "text": "AI 칩이 빨라질수록, 왜 메모리가 먼저 모자랄까?", "size": 56},
         "h": {"kind": "card", "x": 560, "y": 480, "icon": "database", "label": "대화가 길어지고 모델이 커지면", "value": "큰 창고 HBM 의 자리가 커진다", "w": 620},
         "s": {"kind": "card", "x": 1380, "y": 480, "icon": "zap", "label": "빠른 답 경쟁이 커지면", "value": "SRAM 칩의 몫이 커진다", "w": 600},
         "c": {"kind": "text", "x": 960, "y": 740, "text": "어느 쪽이든 → 칩 사이 연결은 더 바빠진다", "size": 48, "color": "red"}},
     "beats": [
         {"say": "처음 질문으로 돌아가 보겠습니다. AI 칩이 빨라질수록, 왜 메모리가 먼저 모자랄까. 글자 하나마다 모델 전체를 읽어야 하는데, 지난 20년 계산은 6만 배, 메모리 길은 100배 커졌기 때문입니다.", "do": ["q"], "at": {"q": "처음 질문"}},
         {"say": "그래서 이 채널의 해석으로는, 답을 조건으로 말할 수 있습니다. HBM 을 큰 창고라고 본다면, 대화가 길어지고 모델이 커지는 한 그 자리는 커집니다. 빠른 답 경쟁이 커지면 SRAM 칩의 몫이 늘어납니다.", "do": ["h", "s"], "at": {"h": "대화가", "s": "빠른 답"}},
         {"say": "그리고 어느 쪽이든, 칩과 칩 사이의 연결은 더 바빠집니다.", "do": ["c"], "at": {"c": "어느 쪽이든"}}],
     "decide": D("explain", "motionboard", "결-1·2 — 기-3 질문을 같은 말로 다시 묻고 조건 두 갈래로 답, 갈래마다 원리에서 나온 이유", "처음 질문에 대한 답 한 장",
                 ["manual/09-market-daily.md#5-00"])}, 5)

add({"type": "checklist", "title": "12월 18일 아침 6시 30분 (한국) — 마이크론 1분기에서 볼 것",
     "label": "마이크론 1분기 FY27: 12.17 오후 2시 30분 MT 콜(장 마감 뒤) = 한국 12.18 오전 6시 30분 (회사 공지 2026.11.19) · '2027년 HBM 물량 대부분 계약·값 크게 오름'은 4분기 콜 경영진 발언 보도 · 트레이니엄3SR 증설은 아마존 '앞으로 몇 달'",
     "x": 150, "text_w": 1150, "skin": "dark-doc",
     "rows": [{"label": "HBM 매출 — 어떻게 말하나 (늘었나)", "state": "warn", "t": "HBM 매출"},
              {"label": "2027년 HBM 물량·값 계약 — '대부분 계약'이 유지되나", "state": "warn", "t": "2027년"},
              {"label": "맞춤 HBM4E — 고객과 일정", "state": "warn", "t": "맞춤"},
              {"label": "아마존 트레이니엄3SR — 몇 달 안에 얼마나 늘리나", "state": "warn", "t": "SRAM 칩을"}],
     "beats": [
         {"say": "그 답을 처음 숫자로 볼 날이 한국 시간 12월 18일 아침, 마이크론의 실적입니다. 볼 것은 셋입니다. 첫째, HBM 매출을 어떻게 말하는지, 지난 분기보다 늘었다고 하는지.", "upto": 1},
         {"say": "둘째, 내년 HBM 물량과 값. 마이크론 경영진은 지난 분기에 2027년 HBM 물량 대부분을 이미 계약했고 값도 크게 올랐다고 말한 것으로 보도됐습니다. 이 말이 유지되면 큰 창고 쪽 수요가 아직 단단하다는 뜻입니다.", "upto": 2},
         {"say": "셋째, 맞춤 HBM4E 의 고객과 일정. 그리고 하나 더, 아마존이 앞으로 몇 달 동안 SRAM 칩을 얼마나 늘리는지. 빠른 답 쪽의 몫을 보여 줄 신호입니다.", "upto": 4}],
     "decide": D("say-vs-do", "checklist", "결-3 판가름 — 날짜·기준선이 있는 줄만, 각 줄이 갈리는 고리(창고 vs 빠른 답)의 어느 쪽인지 말로", "12월 18일 아침 무엇을 보면 되는지",
                 ["manual/09-market-daily.md#5-00"], [("bars", "아직 나오지 않은 숫자라 막대로 세울 값이 없음")])}, 5)

add({"type": "checklist", "title": "이 그림이 틀릴 수 있는 경우",
     "label": "가설 · 아마존 CPTC: 시험에서 대화 기억(KV 캐시) 3.5배 축소(아마존 발표 2026.12.01) · SK하이닉스 '효율화는 메모리를 덜 쓰는 게 아니라 더 효율적으로 쓰는 것'(1분기 콜 보도) · HBM '3년 공급 초과'는 회사 주장",
     "x": 150, "text_w": 1150, "skin": "dark-doc",
     "rows": [{"label": "압축이 메모리를 크게 줄이면 — 창고 수요가 느려짐", "state": "warn", "t": "압축"},
              {"label": "SRAM 칩이 예상보다 빨리 크면 — HBM 은 창고 몫만", "state": "warn", "t": "SRAM 칩이"},
              {"label": "HBM 공급이 늘어 값이 내리면 — 수요와 이익은 다름", "state": "no", "t": "만드는 곳이"}],
     "beats": [
         {"say": "이 그림이 틀릴 수 있는 길도 있습니다. 하나, 압축이 메모리를 크게 줄이는 경우. 아마존은 같은 날 새 압축 기술로 대화 기억을 시험에서 3.5분의 1로 줄였다고 밝혔습니다. SK하이닉스는 4월에 이런 효율화가 메모리를 덜 쓰는 게 아니라 같은 메모리를 더 잘 쓰는 것이라고 말한 것으로 보도됐지만, 창고 수요가 생각보다 느리게 클 수 있습니다.", "upto": 1},
         {"say": "둘, SRAM 칩이 예상보다 빨리 커져 글자 쓰기 대부분을 가져가는 경우. 그러면 HBM 은 큰 창고 몫만 남습니다.", "upto": 2},
         {"say": "셋, 수요가 늘어도 HBM 을 만드는 곳이 늘어 값이 내려가는 경우. 수요와 메모리 회사의 이익은 다른 이야기입니다.", "upto": 3}],
     "decide": D("say-vs-do", "checklist", "결-4 약점 — 창고 쪽·빠른 답 쪽·값 쪽에 반례를 하나씩", "한쪽 편이 아닌 위험을 함께", ["manual/09-market-daily.md#5-0-1"])}, 5)

add({"type": "outro", "title": "병목은 계산 → 메모리 → 연결로 옮겨 간다 (해석)",
     "sub": "이어 보기: ASIC 1편 · 투자 권유가 아닙니다",
     "beats": [
         {"say": "정리하겠습니다. 칩이 빨라질수록 병목은 사라지지 않고 옮겨 갑니다. 계산에서 메모리로, 그리고 연결로."},
         {"say": "HBM 은 큰 창고로, SRAM 은 빠른 답으로 일을 나누고, 그 둘을 잇는 길이 다음 병목입니다. 12월 18일 아침, 마이크론의 HBM 숫자가 첫 신호입니다."}]}, 6)

# ── 같은 종류가 다시 나오는 장면: 왜 다른지 (05 §0-9) ──
# edit-plan 1순위를 쓰지 않은 이유 (decide MUST — 추천은 대본 낱말로만 맞춘 것이라 이 편과 어긋난 곳이 많음, 12-04)
REC_OVER = {
    1: ("cutaway3d", "기-1 은 이름 있는 사람의 결론 발언으로 연다(템플릿) — 3D 는 원리 장(#8·#13·#17)에서"),
    2: ("map_causal", "원인 → 결과 두 칸이면 충분 — 인과 지도는 고리가 셋 이상일 때"),
    3: ("cutaway3d", "여기는 근거(회사 원문)를 보여 주는 자리 — 원리 3D 는 #8 에서"),
    4: ("newspapers", "보도 한 건의 제목·부제를 확대해 읽는 자리 — 신문 여러 장을 겹칠 일이 아님"),
    7: ("map_causal", "인과 지도는 글·화살표라 '기다림'이 시간으로 안 보임 — 3D 로 덩어리가 좁은 길을 지나는 모습"),
    8: ("versus", "두 의견 맞대기가 아니라 칩 안의 '기다림'을 보여 주는 원리 장면"),
    9: ("cutaway3d", "20년 추세의 근거는 논문 원문 — 3D 는 바로 앞 #8 에서 했음"),
    11: ("map_causal", "같은 단위(배수) 셋의 크기 비교라 막대 — 인과가 아님"),
    14: ("newspapers", "보도 기사들이 아니라 회사와 고객의 짝(누가 누구와)을 보여 주는 관계도"),
    17: ("map_causal", "칩 안 SRAM 의 자리와 여러 칩에 나눠 담기는 공간 관계라 3D — 인과 지도 화살표로는 '어디에'가 안 보임"),
    18: ("cutaway3d", "'짝'은 아마존 원문 문장이 근거 — 3D 는 앞 #17 에서 했음"),
    19: ("newspapers", "한 회사의 말과 행동 두 덩어리를 맞대는 자리 — 신문 겹치기가 아님"),
    20: ("newspapers", "매체와 회사의 두 시각을 같은 무게로 — versus 가 맞음, 매체 원문은 #4 에서 확대"),
    23: ("map_causal", "같은 질문에 조건 두 갈래로 답하는 자리 — 인과 지도는 #22 의 병목 순서로 충분"),
    25: ("bite", "틀릴 경우 셋은 같은 무게의 목록 — 원본 발언은 이미 넷"),
}

DIFFERS = {
    7: "#2 는 가먼 발언을 원인 → 결과 한 줄로 줄여 두는 지도(카드), 여기는 '왜 기다리나'를 눈으로 이해시키는 설명 — 모델 덩어리가 좁은 길을 지나는 3D (템플릿 §2-2: 설명 = 그래픽)",
    24: "#19 는 말과 행동 두 덩어리를 맞대는 무대, 여기는 같은 무게의 확인 항목을 날짜 기준으로 하나씩 — 맞대기가 아니라 목록",
    11: "#7 은 칩 하나의 두 쪽(계산 vs 메모리)을 숫자 두 칸으로 맞대는 표, 여기는 다음 칩의 같은 단위(배수) 셋의 크기 비교라 막대",
    8: "#7 은 가까이서 '모델' 덩어리 하나가 좁은 길을 지나는 동안의 기다림(한 사람·샷 road~count), 여기는 칩 전체 선에서 데이터가 오는 모습과 묶어 읽기·대화 기억(여러 사람·샷 wait·batch) — 같은 세트 다른 샷",
    13: "#8 은 칩 전체에서 계산이 기다리는 모습, 여기는 HBM 안(층·TSV·선·둘레·바닥 다이) — 다른 샷만 (같은 샷 되풀이 안 함)",
    17: "#13 은 HBM 이 칩 옆에 붙는 구조, 여기는 메모리가 칩 안(SRAM)으로 들어가고 칩이 여러 개로 퍼지는 구조 — 다른 샷만",
    14: "#2·#5 는 원인 → 결과·질문 카드, 여기는 고객 ↔ 메모리 회사의 짝(누가 누구와)",
    19: "#14 는 관계 지도, 여기는 한 회사의 말과 행동 맞대기",
    22: "#19 는 말과 행동, 여기는 병목 셋의 순서(화살표 사슬)",
    23: "#5 는 질문 선언, 여기는 같은 질문에 대한 조건부 답",
    25: "#24 는 날짜가 있는 확인 항목, 여기는 서로 다른 반례 셋 — 목록",
    18: "#3 은 SRAM 이 병목을 없앤다는 문장, 여기는 SRAM 칩이 HBM 칩과 짝으로 일한다는 문장 — 같은 발표의 다른 곳",
}
OVER_FILL = {
    "motionboard": [("checklist", "목록으로 두면 고리(원인 → 결과)의 흐름이 안 보임 — 대사의 동사를 화살표·등장이 연기"),
                    ("kinetic", "큰 글자 연출은 쓰지 않음 (11-27 사용자)")],
    "checklist": [("motionboard", "같은 무게의 항목을 한 줄씩 — 흐름보다 목록이 맞음")],
    "bars": [("compare", "같은 단위 셋이라 표보다 막대")],
    "compare": [("bars", "두 칸 × 여러 항목이라 표")],
    "versus": [("motionboard", "두 결론을 같은 무게·같은 틀로 놓는 데는 좌우 고정 틀")],
    "zoomshot": ZOOM_OVER,
}
for sc in scenes:
    dc = sc.get("decide")
    if dc and sc["_old"] in DIFFERS:
        dc["differs"] = DIFFERS[sc["_old"]]
    if dc and sc["_old"] in REC_OVER:
        dc.setdefault("over", []).append({"id": REC_OVER[sc["_old"]][0], "why_not": REC_OVER[sc["_old"]][1]})
    if dc and not dc.get("over"):
        dc["over"] = [{"id": a, "why_not": w} for a, w in OVER_FILL.get(dc["pick"], [("motionboard", "이 장면의 말에는 다른 종류가 맞지 않음")])]

TITLE = "SRAM 칩 꺼낸 아마존 — 그런데 왜 다음 칩은 메모리를 5배 늘릴까"   # 12-04 사용자 선택: 제목 2번 · 썸네일 C
spec = {
    "asof": "2026년 12월 4일",
    "opinion_tag": False,
    "title": TITLE,
    "brand": "market",
    "zoom": "off",
    "core_message": "AI 는 글자 하나를 쓸 때마다 모델 전체를 메모리에서 읽는다 — 그래서 답 쓰는 속도는 계산이 아니라 메모리 길이 정한다(드산티스). 20년 동안 계산은 6만 배, 메모리 길은 100배, 칩 사이 연결은 30배 커졌다. 그래서 HBM 을 칩 바로 옆에 쌓지만(수천 가닥 선) 칩 둘레·높이의 한계가 있고, 바닥 다이를 고객 칩에 맞추는 맞춤 HBM 으로 메모리 회사가 ASIC 과 같이 설계하게 된다. 아마존의 SRAM 칩(트레이니엄3SR)은 HBM 칩과 짝으로 일하며, 같은 날 밝힌 트레이니엄4 목표는 메모리 길 5배·용량 2배이고, 이틀 뒤 다음 칩의 HBM4·4E 를 삼성·SK하이닉스와 함께한다는 보도가 나왔다. 병목은 계산 → 메모리 → 연결로 옮겨 가고, 첫 숫자는 12월 18일 마이크론이다.",
    "question": "AI 칩이 빨라질수록, 왜 메모리가 먼저 모자랄까?",
    "logic": [
        "기: 드산티스 추론 두 단계 → '가장 빠른 HBM 도 한계'(원본, 79초) → 이틀 뒤 삼성·SK하이닉스 HBM4·4E 보도 원문 → 질문 + 결론(병목은 옮겨 간다) + 12/18",
        "1) 왜 기다리나: 트레이니엄3 계산 1만 8천 글자 vs 메모리 길 70 글자(가설 계산) → 3D 메모리 벽 → 논문 20년 6만·100·30배 → 가먼 '트레이니엄4 계산 10·길 5·용량 2배'(원본) → 막대",
        "2) HBM: 3D 층·TSV → 선 1,024~2,048 가닥(인터포저) → 칩 둘레를 연결과 나눠 씀 → 맞춤 바닥 다이 → 메모리 회사 셋과 고객(메타·엔비디아·아마존)",
        "전: 드산티스 'SRAM 은 병목을 없애지만 비싸고 자리를 차지 → 트레이니엄3SR'(원본, 83초) → 3D SRAM → 나눠 담기 → 연결 → 아마존 원문 '트레이니엄3 가 프리필, 새 칩이 디코드, 네트워크 하나' → 말과 행동 → versus 한국경제(위협) vs SK하이닉스(보완)",
        "연결: 머피 '연결이 풀려야 계산·메모리가 풀린다'(원본) → 병목 순서 계산 → 메모리 → 연결",
        "결: 처음 질문 + 조건 두 갈래 → 12/18 마이크론 볼 것 → 틀릴 경우 셋 → 끝 화면"],
    "compare_to": [
        {"value": "계산으로 1초 약 18,000 글자 (가설)", "to": "메모리 길로 1초 약 70 글자 — 약 250배"},
        {"value": "20년 계산 6만 배", "to": "메모리 길 100배 · 연결 30배"},
        {"value": "트레이니엄4 계산 10배 (목표)", "to": "메모리 길 5배 · 용량 2배"},
        {"value": "HBM3E 스택당 선 1,024 가닥", "to": "HBM4 2,048 가닥"}],
    "analogies": [
        {"a": "길 (넓고 좁음)", "b": "메모리 대역폭 — 한 번에 오가는 데이터 양"},
        {"a": "창고 (크고 작음)", "b": "메모리 용량 — 모델과 대화 기억을 담는 양"},
        {"a": "아파트처럼 층층이", "b": "HBM — D램을 쌓고 수직 통로(TSV)로 잇는 구조"}],
    "past_cases": [
        {"case": "지난 20년 서버 하드웨어 (Gholami 외 2024): 계산 6만 배 vs 메모리 길 100배 vs 연결 30배", "lesson": "칩이 빨라질 때마다 병목은 계산 밖(메모리 → 연결)으로 옮겨 갔다"}],
    "glossary": [
        {"term": "HBM", "plain": "D램을 층층이 쌓아 칩 바로 옆에 붙인 고속 메모리"},
        {"term": "SRAM", "plain": "칩 안, 계산 회로 곁에 넣는 메모리 — 빠르지만 작음"},
        {"term": "메모리 대역폭", "plain": "칩과 메모리 사이 길의 폭 — 1초에 오가는 데이터 양"},
        {"term": "디코드 (글자 생성)", "plain": "AI 가 답을 한 글자(토큰)씩 써 내려가는 단계"},
        {"term": "프리필 (질문 읽기)", "plain": "AI 가 질문 전체를 읽고 대화의 작업 기억을 만드는 단계"},
        {"term": "대화 기억 (KV 캐시)", "plain": "지금까지의 대화를 담아 두는 메모리 — 사람마다 따로"},
        {"term": "TSV", "plain": "쌓은 D램 층을 위아래로 잇는 수직 통로"},
        {"term": "바닥 다이 (베이스 다이)", "plain": "HBM 맨 아래에서 신호를 정리하는 층 — HBM4E 부터 고객 맞춤"},
        {"term": "인터포저", "plain": "계산 칩과 HBM 을 나란히 올려 촘촘한 선으로 잇는 얇은 실리콘 판"},
        {"term": "ASIC (맞춤 칩)", "plain": "한 회사의 일에 맞춰 따로 설계한 칩"},
        {"term": "트레이니엄", "plain": "아마존의 AI 맞춤 칩"},
        {"term": "FP4·FP8", "plain": "계산에 쓰는 숫자 형식 — 숫자가 작을수록 거칠지만 빠름"}],
    "package": {
        "title": TITLE,
        "title_options": [
            TITLE,
            "아마존 칩 책임자 \"가장 빠른 HBM 도 한계\" — AI 칩이 빨라질수록 왜 메모리가 먼저 모자랄까",
            "AI 칩이 빨라질수록 HBM 이 먼저 모자란 이유 — 계산 → 메모리 → 연결"],
        "title_why": ["말과 행동의 엇갈림(SRAM 칩 vs 트레이니엄4 메모리 5·2배) + 질문 — 12-04 사용자 선택", "인물 + 따옴표 결론(원문 ✅) + 질문(기-3)과 같은 말 — 핵심 용어 그대로(HBM)", "질문 + 병목 순서"],
        "thumb_test": ["A", "B", "C"],
        "tags": ["HBM", "SRAM", "메모리 벽", "트레이니엄", "트레이니엄3SR", "트레이니엄4", "아마존", "AWS", "피터 드산티스", "맷 가먼", "SK하이닉스", "삼성전자", "마이크론",
                 "HBM4", "HBM4E", "맞춤 HBM", "ASIC", "AI 반도체", "마벨", "맷 머피", "AI 추론"],
        "hashtags": ["HBM", "SK하이닉스", "ASIC"]},
    "footage": footage,
    "direction": {
        "pick": "hybrid-causal — 원리 사슬형(템플릿 §2-1): 결론 발언(원본)으로 열고 계산 → 3D → 원문 → 원본으로 고리를 세운 뒤, 전은 같은 회사의 말과 행동, 결은 조건부 답",
        "over": [{"id": "docu", "why_not": "역사 사건용 — 이 편은 지금의 공학 원리와 회사 행동"},
                 {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"},
                 {"id": "moneycrew", "why_not": "평면 인포그래픽만으로는 원본 발언·원문·칩 안 구조를 맞댈 수 없음"}],
        "vocabulary": ["bite", "motionboard", "zoomshot", "cutaway3d", "compare", "checklist", "bars", "versus", "chapter", "outro"],
        "refs": ["manual/templates/market-analysis.md", "manual/09-market-daily.md#5-00", "manual/09-market-daily.md#3-0-5", "projects/20261203-market-deep-asic-makers/02_script/make_hybrid.py"],
        "why": "질문이 '왜 메모리가 먼저 모자라나'라서 원리 사슬(병목 → HBM 장단 → SRAM 장단 → 연결)을 칩 안 그림으로 세우고, 같은 회사의 말(SRAM)과 행동(HBM 더)을 맞대야 한다",
        "intent": "시청자는 글자 하나마다 모델 전체를 읽는다는 원리, HBM 이 칩 옆에 쌓이는 이유와 한계, SRAM 칩이 HBM 을 대신하기보다 일을 나누고 연결을 바쁘게 만든다는 것, 12월 18일 마이크론에서 볼 것을 들고 간다"},
    "scenes": scenes,
}

(P / "02_script/hybrid.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
(P / "02_script/cuts.json").write_text(json.dumps(CUTS, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes", len(scenes), "bites", sum(s["type"] == "bite" for s in scenes),
      "bite sec", round(sum(g["end"] - g["start"] for v in CUTS.values() for g in v), 1))
for k, e, sc in LOW:
    print("  낮은 일치", k, sc, e)
