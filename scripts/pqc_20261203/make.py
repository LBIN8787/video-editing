# 시장 채널 판 (시장 분석 템플릿 v2) — 앤트로픽 격자 암호 논문 vs NSA '즉시 전환' (2026-12-03)
# python scripts/pqc_20261203/make.py → topic_brief.json · hybrid.json
# 원문 화면: scripts/pqc_20261203/capture_docs.py (Tenable FAQ · Breaking Defense)
import json
import pathlib

from ytflow.stages import hybrid  # noqa: F401  (템플릿 §0: 공용 함수 경로)
from ytflow.stages.directions import zoom_focus

ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "projects" / "20261203-market-pqc-lattice"
FD = P / "04_assets/footage"
SRC = FD / "_src"
for d in ("01_research", "02_script", "05_edit"):
    (P / d).mkdir(parents=True, exist_ok=True)
BOX = json.loads((SRC / "doc_boxes.json").read_text(encoding="utf-8"))
T_URL = BOX["src_t_nopract"]["url"]
B_URL = BOX["src_bd_nsa"]["url"]
T_LAB = f"원문: Tenable 'Anthropic lattice cryptography FAQ' (2026.12.01) {T_URL}"
B_LAB = f"원문: Breaking Defense 'NSA urges immediate shift to post-quantum encryption' (2026.12.02, 12.03 갱신) {B_URL}"


def D(situation, pick, over, why, intent, refs=None, **kw):
    d = {"situation": situation, "pick": pick, "over": [{"id": a, "why_not": b} for a, b in over],
         "why": why, "intent": intent, "refs": refs or ["manual/templates/market-analysis.md"]}
    d.update(kw)
    return d


ZOOM_OVER = [("quote", "문장이 글로 남은 곳은 원문 화면 그대로 — 카드로 옮기면 '정말 그렇게 썼나'가 안 보임"),
             ("bite", "말한 영상 원본이 없음 — 기관 권고문·보도 원문이 증거"),
             ("kinetic", "큰 글자 연출은 쓰지 않음 (2026-11-27 사용자)")]


def zoom(key, label, foci, beats, why, intent, situation="said"):
    """foci: [(글자 번호, 박자 번호, 한글 뜻)] — 공용 zoom_focus 로만 (템플릿 §0)"""
    return {"type": "zoomshot", "insight": True, "clip": {"src": key, "start": 0}, "label": label,
            "focus": [zoom_focus(BOX[key], i, b, ko=ko) for i, b, ko in foci], "beats": beats,
            "decide": D(situation, "zoomshot", ZOOM_OVER, why, intent)}


def chapter(num, title, icon, say, src):
    return {"type": "chapter", "num": str(num), "title": title, "icon": icon, "look": "photo", "bg": "photo", "bg_src": src,
            "beats": [{"say": say}]}


import sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from scenes_v2 import build
S = build(zoom, chapter, D, B_LAB, T_LAB)
GFX = [s.pop("_gfx") for s in S if "_gfx" in s]

ch = 0
for i, s in enumerate(S, 1):
    if s["type"] == "chapter":
        ch = int(s["num"])
    s["id"] = i
    s["chapter"] = ch

DOCS = {k: (v["url"], "Tenable — Anthropic lattice cryptography FAQ" if k.startswith("src_t") else "Breaking Defense — NSA urges immediate shift to post-quantum encryption",
            "2026-12-01" if k.startswith("src_t") else "2026-12-02", "Tenable 블로그" if k.startswith("src_t") else "Breaking Defense") for k, v in BOX.items()}
footage = {k: {"file": f"{k}.mp4", "url": url, "who": who, "credit": f"{who} 원문 화면 · 인용", "license": "인용 · 공개 자료 일부",
               "rights": "quote", "cover": False, "title": title, "date": date} for k, (url, title, date, who) in DOCS.items()}
for k in GFX:
    footage[k] = {"file": f"{k}.mp4", "url": "", "who": "이 채널", "credit": "이 채널 제작 그래픽 (개념 재현)", "license": "자체 제작",
                  "rights": "own", "cover": False, "title": k, "date": "2026-12-03"}

TITLE = "NSA \"즉시 바꿔라\" — AI가 흔든 암호, 영향 없다는데 왜 서두르나"
brief = {
    "brand": "market", "line": "ch-market-daily", "series": "이어 읽는 시장", "depth": "시험작 — AI·보안 실시간 소식을 시장 채널 템플릿으로 (채널 적합성 검토용)",
    "hub_event": {"name": "앤트로픽 격자 암호 논문 4편(11.30) · NSA '양자 내성 암호 전환 즉시 가속' 권고(12.02)", "keyword": "포스트 양자 암호 · ML-KEM · NSA · 앤트로픽",
                  "date": "2026-11-30 ~ 12-02 (미국)", "move": "확인된 주가 반응 없음 (검색으로 찾지 못함)", "source": B_URL},
    "desire": "AI 가 암호를 깼다는 말이 사실인지, 내 돈·내 정보에 무슨 일이 생기는지 알고 싶다",
    "trigger": "NSA '즉시' 권고 + 앤트로픽 '실제 영향 없음'이 같은 주에 엇갈림",
    "why_now": "핫 키워드: NSA 권고·앤트로픽 격자 논문·클라우드플레어 CEO 'RSA·타원곡선' (출처: Breaking Defense 12.02, Tenable 12.01)",
    "viewer_question": "AI 가 찾은 공격이 영향이 없다는데, 왜 정부는 '즉시' 바꾸라고 하나",
    "question_type": "원리·전망", "mood": ["궁금", "불안"],
    "topic": "앤트로픽의 격자 공격(새 자물쇠, 이론) vs NSA·프린스의 경고(옛 자물쇠, 시간)",
    "known": ["AI 가 암호를 깼다는 소문", "양자컴퓨터가 암호를 깬다"],
    "new_angle": "흔들린 건 새 자물쇠의 이론이고, 급한 건 옛 자물쇠 — 두 말이 엇갈리는 게 아니라 다른 자물쇠를 가리킨다",
    "our_angle": "원문(NSA·앤트로픽) 엇갈림 → 원리 사슬(풀기 어려운 문제 → 쇼어 → 격자) → 영향 없는 이유(블록 256·2^840) → 반전(프린스: RSA·타원곡선) → 시간(모스카) → 하이브리드",
    "korea_tie": "한국 종목과 공시로 확인된 관계 없음 — 주가 고리가 약함(채널 적합성 검토의 근거)",
    "driver": {"type": "사건", "why": "기관 권고문·보도 원문·논문 정리", "angle": "엇갈림 해부 + 원리"},
    "audience": "AI·보안 소식을 듣고 불안한 일반인, 클라우드·보안주를 보는 투자자",
}
(P / "01_research/topic_brief.json").write_text(json.dumps(brief, ensure_ascii=False, indent=1), encoding="utf-8")

H = {
    "asof": "2026년 12월 3일", "opinion_tag": False, "title": TITLE, "brand": "market", "zoom": "off",
    "core_message": "앤트로픽이 11/30 AI 로 찾은 격자 공격은 새 자물쇠(ML-KEM)를 이론으로만 흔들었다(블록 256 고정이라 이득 없음, 한 단계 2^840 사본 > 우주 원자 2^266). 그런데 NSA 는 12/2 '즉시' 전환을 권고했고 프린스는 'RSA·타원곡선은 전부'라고 했다 — 급한 건 옛 자물쇠, 이유는 지금 훔쳐 나중에 여는 시간(모스카). 답은 하이브리드(이미 브라우저 기본).",
    "question": "AI 가 찾은 공격이 영향이 없다는데, 왜 정부는 '즉시' 바꾸라고 하나",
    "logic": ["기: NSA '즉시'(원문) vs 앤트로픽 '영향 없음'(원문) → 질문 → 결론 먼저",
              "승1) 원리: 공개키 = 어려운 문제 → 쇼어가 RSA·타원곡선을 풂 → 격자 ML-KEM / 격자 문제와 256칸 블록",
              "승2) 앤트로픽 공격: 블록 고정·2^840(원문) → 같은 눈금 막대 → 검토자 '개선될 것'(원문)",
              "전) 정부 '당장 위협 아님'(원문) → 프린스 'RSA·타원곡선 전부'(원문) → 수집 후 해독·모스카",
              "결) 하이브리드가 이미 기본(원문) → 할 것·남은 물음 → 답 한 줄"],
    "compare_to": [{"value": "한 단계 양자 상태 사본 2의 840제곱", "to": "관측 가능한 우주의 원자 2의 266제곱"},
                   {"value": "ML-KEM 블록 256칸 고정", "to": "새 알고리즘은 블록이 클수록 유리"}],
    "analogies": [{"a": "공개키 암호", "b": "누구나 잠글 수 있고 열쇠 가진 사람만 여는 자물쇠"},
                  {"a": "하이브리드", "b": "문 하나에 자물쇠 두 개 — 하나가 뚫려도 다른 하나가 버팀"}],
    "past_cases": [{"case": "2024 NIST 가 ML-KEM 을 표준(FIPS 203)으로", "lesson": "양자컴퓨터 대비로 시작한 전환이 이번엔 AI 때문에 앞당겨짐"}],
    "glossary": [{"term": "공개키 암호", "plain": "모두가 아는 열쇠로 잠그고, 한 사람만 가진 열쇠로 여는 암호 — 인터넷 접속의 바탕"},
                 {"term": "양자 내성 암호(PQC)", "plain": "양자컴퓨터로도 풀기 어렵다고 보는 새 암호"},
                 {"term": "격자", "plain": "점이 규칙적으로 깔린 공간 — 수백 차원에서 가장 가까운 점 찾기가 어렵다"},
                 {"term": "하이브리드", "plain": "옛 방식과 새 방식을 함께 써서 둘 다 뚫려야 열리게 하는 것"}],
    "package": {"title": TITLE, "title_options": [TITLE, "앤트로픽 \"영향 없다\" vs NSA \"즉시\" — AI가 찾은 암호 공격의 진짜 뜻",
                                                   "AI가 암호를 깼다? 흔들린 건 새 자물쇠, 급한 건 옛 자물쇠"],
                "tags": ["NSA", "앤트로픽", "양자 내성 암호", "포스트 양자 암호", "ML-KEM", "격자 암호", "RSA", "클라우드플레어", "AI 보안", "양자컴퓨터"],
                "hashtags": ["AI보안", "양자내성암호", "NSA"]},
    "scenes": S, "footage": footage,
    "direction": {"pick": "hybrid-causal — 정보는 원문 확대·카드·체크리스트(시장 템플릿 v2), 원리·크기·시간은 2D·3D 그래픽 클립(footage) + 흰 끝 카드",
                  "over": [{"id": "bite", "why_not": "말한 영상 원본이 없음(권고문·보도·X 글) — 원문 확대가 증거"},
                           {"id": "cutaway3d", "why_not": "공간 구조가 아니라 수학 문제 — 맞는 3D 세트 없음(§2)"}],
                  "vocabulary": ["zoomshot", "motionboard", "chapter", "footage", "checklist", "outro"],
                  "refs": ["manual/templates/market-analysis.md", "manual/09-market-daily.md#5-00"],
                  "why": "질문이 '엇갈리는 두 문장'이라 원문을 같은 무게로 세우고, 원리 사슬로 두 문장이 다른 자물쇠를 가리킨다는 것을 보인다",
                  "intent": "시청자는 '새 자물쇠는 이론, 옛 자물쇠는 시간'과 하이브리드라는 답을 들고 간다"},
}
(P / "02_script/hybrid.json").write_text(json.dumps(H, ensure_ascii=False, indent=1), encoding="utf-8")
(P / "edit.yaml").write_text("# 시장 템플릿 시험작 — 앤트로픽 격자 논문 vs NSA 즉시 (2026-12-03)\nedit:\n  style: hybrid\n  style_ref: hybrid\n  family: source\nchannel: ch-market-daily\nformat: longform\n", encoding="utf-8")
print(len(S), "장면 · 내레이션", sum(len(b["say"]) for s in S for b in s.get("beats", [])), "자")
