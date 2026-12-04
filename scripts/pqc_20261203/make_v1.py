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


S = []
# ================================================================ 기
S.append(zoom("src_bd_nsa", B_LAB,
              [(0, 0, "(양자 내성 암호 전환을) 즉시 앞당기라"),
               (1, 1, "AI 최전선 회사들이 지금 쓰는 일부 암호의 보안에 영향을 주는 최근 발견을 미국 정부에 알려 왔다"),
               (2, 2, "적들은 이미 암호화된 정보를 모으고 있다 — 풀 능력이 생기면 열려고")],
              [{"say": "12월 2일, 미국 국가안보국 NSA가 권고를 냈습니다. 국가안보 시스템을 지키는 기관과 업체들에게, 양자 내성 암호로의 전환을 즉시 앞당기라는 겁니다."},
               {"say": "이유로 든 건 양자컴퓨터만이 아니었습니다. AI 회사들이, 지금 쓰는 일부 암호의 보안에 영향을 주는 발견을 정부에 알려 왔다는 겁니다."},
               {"say": "그리고 적들은 이미 암호문을 모으고 있다고 덧붙였습니다."}],
              "기-1 결론 장면: 가장 센 문장(즉시·AI·이미 수집)을 기관 원문으로", "무엇이 이 편의 사건인지 원문으로 본다", situation="conclusion"))
S.append(zoom("src_t_nopract", T_LAB,
              [(0, 0, "이 결과는 오늘의 보안 시스템에 실제 영향을 주지 않는다 (앤트로픽)")],
              [{"say": "그런데 그 이틀 전, 이 소동의 출발점으로 꼽힌 앤트로픽은 정반대처럼 들리는 말을 했습니다. 자신들이 AI로 찾은 새 암호 공격은, 오늘의 보안 시스템에 실제 영향이 없다고요."}],
              "기-2 맞서는 원문 — 같은 사건의 반대쪽 문장을 같은 무게로", "두 문장이 엇갈린다는 것을 본다", situation="compare"))
S.append({"type": "motionboard", "label": "앤트로픽 발표(2026.11.30)·NSA 권고(2026.12.02) — 결론은 이 채널의 해석",
          "title": "영향이 없다는데, 왜 '즉시'인가",
          "els": {"a": {"kind": "card", "x": 480, "y": 360, "icon": "cpu", "label": "앤트로픽 (11.30)", "value": "새 암호 공격 — 실제 영향 없음", "w": 660},
                  "b": {"kind": "card", "x": 1440, "y": 360, "icon": "shield", "label": "NSA (12.02)", "value": "새 암호로 즉시 옮겨라", "w": 660},
                  "e1": {"kind": "text", "x": 960, "y": 620, "text": "질문: 영향이 없다는 공격이 나왔는데, 왜 지금 당장?", "size": 44},
                  "e2": {"kind": "text", "x": 960, "y": 750, "text": "결론 먼저: 흔들린 건 새 자물쇠의 '이론', 급한 건 '옛 자물쇠'", "size": 40}},
          "beats": [{"say": "영향이 없다는 공격이 나왔는데, 왜 새 암호로 당장 옮기라는 걸까요.", "do": ["a", "b", "e1"], "at": {"a": "영향이", "b": "새 암호로", "e1": "걸까요"}},
                    {"say": "결론부터 말하면, 흔들린 건 새 자물쇠의 이론이고, 급해진 건 아직 옛 자물쇠를 쓰는 곳입니다.", "do": ["e2"], "at": {"e2": "결론부터"}}],
          "decide": D("question", "motionboard", [("versus", "두 기관을 좌우로 맞대면 '누가 맞나' 싸움처럼 보임 — 둘 다 맞는 이유가 답"),
                                                  ("kinetic", "큰 글자 연출은 쓰지 않음")],
                      "기-3 질문과 결론 먼저 (09 §5-00)", "이 편이 무엇을 풀지, 답이 무엇인지 처음에 안다")})

# ================================================================ 승1 — 원리
S.append(chapter(1, "자물쇠의 원리 — 무엇이 어렵길래 안전한가", "lock",
                 "먼저 이 자물쇠가 어떻게 작동하는지부터 보겠습니다.", "src_t_block"))
S.append({"type": "motionboard", "label": "원리 설명 · RSA·타원곡선은 쇼어 알고리즘에 약함, ML-KEM 은 NIST FIPS 203(2024.08) — Tenable 정리 기준 · 단순화",
          "title": "공개키 암호 = 거꾸로 풀기 어려운 수학 문제 하나",
          "els": {"a": {"kind": "card", "x": 420, "y": 290, "icon": "key", "label": "RSA", "value": "큰 수를 두 소수로 쪼개기", "w": 560},
                  "b": {"kind": "card", "x": 1500, "y": 290, "icon": "key", "label": "타원곡선 암호", "value": "곡선 위 셈을 거꾸로", "w": 560},
                  "c": {"kind": "card", "x": 560, "y": 640, "icon": "atom", "label": "큰 양자컴퓨터 + 쇼어 알고리즘", "value": "둘 다 풂 (아직 없음)", "w": 640},
                  "d": {"kind": "card", "x": 1400, "y": 640, "icon": "lock", "label": "새 자물쇠 ML-KEM (2024 표준)", "value": "격자 문제에 기댐", "w": 640},
                  "a1": {"kind": "arrow", "from": "a", "to": "c"}, "a2": {"kind": "arrow", "from": "b", "to": "c"}, "a3": {"kind": "arrow", "from": "c", "to": "d"}},
          "beats": [{"say": "인터넷 접속을 잠그는 공개키 암호는, 거꾸로 풀기 아주 어려운 수학 문제 하나에 기댑니다. RSA는 큰 수를 두 소수로 쪼개기 어렵다는 것, 타원곡선 암호는 곡선 위의 셈을 거꾸로 하기 어렵다는 것입니다.",
                     "do": ["a", "b"], "at": {"a": "RSA는", "b": "타원곡선"}},
                    {"say": "그런데 충분히 큰 양자컴퓨터가 생기면, 쇼어 알고리즘이 둘 다 풉니다. 그래서 미국 표준기관은 2024년, 양자컴퓨터로도 어렵다고 보는 격자 문제에 기댄 새 자물쇠, ML-KEM을 표준으로 정했습니다.",
                     "do": ["a1", "a2", "c", "a3", "d"], "at": {"c": "양자컴퓨터가", "d": "새 자물쇠"}}],
          "decide": D("explain", "motionboard", [("zoomshot", "원리는 원문 한 문장으로 안 잡힘 — 고리 셋(옛 자물쇠 → 약점 → 새 자물쇠)을 화살표로"),
                                                  ("cutaway3d", "공간 구조가 아니라 수학 문제의 관계 — 맞는 3D 세트 없음(§2 쓰지 않는다)")],
                      "§2-1 원리 사슬 1~2고리: 무엇이 병목(풀기 어려운 문제) → 옛 자물쇠의 한계(쇼어)", "왜 새 자물쇠가 필요했는지 안다",
                      ["manual/templates/market-analysis.md#2-1"])})
S.append({"type": "motionboard", "label": "원리 설명 · 격자 문제(가장 가까운 점 찾기)는 단순화 · ML-KEM-768 = 256칸 블록 3개: FIPS 203",
          "title": "격자 문제 — 흔들어 놓은 점의 원래 자리 찾기",
          "els": {"a": {"kind": "card", "x": 480, "y": 330, "icon": "layers", "label": "2차원 격자", "value": "눈으로도 찾음", "w": 600},
                  "b": {"kind": "card", "x": 1440, "y": 330, "icon": "layers", "label": "수백 차원 격자", "value": "양자컴퓨터로도 어렵다고 봄", "w": 640},
                  "a1": {"kind": "arrow", "from": "a", "to": "b"},
                  "e1": {"kind": "text", "x": 960, "y": 640, "text": "새 표준은 격자를 256칸짜리 블록으로 짓는다", "size": 42},
                  "e2": {"kind": "text", "x": 960, "y": 760, "text": "더 단단하게 = 블록 '수'를 늘림 (블록 크기는 256 그대로)", "size": 38}},
          "beats": [{"say": "격자는 점이 규칙적으로 깔린 공간입니다. 한 점을 살짝 흔들어 놓고 원래 자리를 찾으라고 하면, 2차원에서는 눈으로도 찾습니다. 하지만 차원이 수백 개가 되면, 가장 가까운 점을 찾는 일이 양자컴퓨터로도 매우 어렵다고 여겨집니다.",
                     "do": ["a", "a1", "b"], "at": {"a": "2차원", "b": "수백"}},
                    {"say": "새 표준은 이 격자를 256칸짜리 블록으로 짓고, 더 단단하게 만들 때는 블록의 크기가 아니라 수를 늘립니다. 이 점이 뒤에서 중요해집니다.",
                     "do": ["e1", "e2"], "at": {"e1": "256칸", "e2": "수를"}}],
          "decide": D("explain", "motionboard", [("bars", "크기 비교가 아니라 문제의 모양"),
                                                  ("zoomshot", "원문은 블록 256 을 한 문장으로만 — 다음 장면에서 근거로 씀")],
                      "§2-1 원리 사슬 3고리: 새 자물쇠의 장점이 어디서 오나 (차원)와 구조(256칸 블록)", "격자 문제가 무엇이고, 표준이 블록 수로 강해진다는 것을 안다",
                      ["manual/templates/market-analysis.md#2-1"])})

# ================================================================ 승2 — AI 가 찾은 공격
S.append(chapter(2, "AI가 찾은 공격 — 이론으로는 빠르지만", "cpu",
                 "11월 30일, 앤트로픽이 이 격자를 공격하는 새 양자 알고리즘을 담은 논문 네 편을 냈습니다. 아직 공개하지 않은 클로드 모델로 찾았다고 했습니다.", "src_t_nopract"))
S.append(zoom("src_t_block", T_LAB,
              [(1, 0, "ML-KEM·ML-DSA 는 격자를 정해진 크기(256)의 블록으로 짓는다"),
               (0, 1, "비교하자면, 관측 가능한 우주의 원자는 대략 (2의 266제곱 개)")],
              [{"say": "이론으로는 지금까지 알려진 공격보다 빠릅니다. 하지만 이 알고리즘은 블록 하나가 클수록 유리해지는데, 표준의 블록은 256칸으로 고정돼 있습니다. 표준이 설계된 방식에서는 이득을 보지 못하는 겁니다."},
               {"say": "규모도 비현실적입니다. 논문의 한 예시에서, 알고리즘의 한 단계에만 양자 상태 사본이 2의 840제곱 개 필요합니다. 관측 가능한 우주의 원자는 2의 266제곱 개쯤입니다."}],
              "승2 근거 — '실제 영향 없음'의 이유 둘(블록 고정·규모)을 원문으로", "왜 영향이 없다는지 원문 문장으로 본다", situation="said"))
S.append({"type": "bars", "skin": "dark-doc", "unit": "제곱",
          "label": "논문 예시(랭크 1,024 격자) — Tenable 정리 · 막대 길이는 2의 지수 · 실제 차이는 2의 574제곱 배(이 채널 계산)",
          "title": "한 단계에 필요한 사본 vs 우주의 원자 (2의 몇 제곱)",
          "items": [{"label": "관측 가능한 우주의 원자", "value": 266, "text": "2의 266제곱", "t": "원자"},
                    {"label": "새 알고리즘 한 단계의 양자 상태 사본", "value": 840, "text": "2의 840제곱", "t": "사본"}],
          "emph": 1,
          "beats": [{"say": "같은 눈금에 놓으면 이렇습니다. 막대 길이는 2의 몇 제곱인지입니다. 한 칸이 늘 때마다 두 배이니, 두 막대의 차이는 2의 574제곱 배. 우주의 원자를 모두 써도 한 단계를 못 밟는다는 뜻입니다."}],
          "decide": D("ratio", "bars", [("bignum", "숫자 하나로는 '얼마나 비현실적인가'가 안 보임 — 우주와 같은 눈금 (11-26: 큰 숫자 대신)"),
                                        ("motionboard", "크기 비교는 제 모양 그래프로 (docs/68 E8)")],
                      "직접 계산 — 원문 두 숫자를 같은 눈금으로", "실제 영향이 없다는 말을 크기로 느낀다",
                      ["docs/68-explainer-docu-benchmark.md"])})
S.append(zoom("src_t_improve", T_LAB,
              [(0, 0, "이 공격이 가까운 미래에 개선될 거라고 보는 게 합리적이다 (검토 암호학자 모임)")],
              [{"say": "다만 논문을 미리 검토한 암호학자 모임은 단서를 달았습니다. 이 공격은 머지않아 개선될 거라고 보는 게 합리적이라고요. 관건은 그 개선이 실제 표준을 깨는 비용까지 낮추느냐입니다."}],
              "승2 단서 — 안심만 하지 않도록 검토자의 경고를 같은 원문에서", "새 자물쇠도 '영원히 안전'은 아니라는 것을 안다", situation="said"))

# ================================================================ 전 — 왜 '즉시'인가
S.append(chapter(3, "그런데 왜 '즉시'인가 — 급한 건 옛 자물쇠", "clock",
                 "그렇다면 NSA는 왜 서두를까요. 같은 날 나온 정부의 다른 성명과, 브리핑을 받았다는 기업인의 말에 단서가 있습니다.", "src_bd_prince"))
S.append(zoom("src_bd_public", B_LAB,
              [(0, 0, "최근 AI 발전은 그 암호에 당장의, 광범위한 위협은 아니다 (NSA·CISA·백악관 사이버국장실)")],
              [{"say": "NSA는 사이버보안청, 백악관 사이버국장실과 함께 낸 성명에서, 최근 AI 발전이 당장 광범위한 위협은 아니라고 했습니다. 다만 무엇이 발견됐는지는 밝히지 않았습니다."}],
              "전-1 정부의 두 번째 문장 — 일반 대중에게는 '당장은 아님'", "정부도 당장의 위협은 아니라고 했다는 것을 본다"))
S.append(zoom("src_bd_prince", B_LAB,
              [(0, 0, "RSA나 타원곡선 암호를 쓰는 건 전부 (해당된다고) 가정하라 (클라우드플레어 CEO 매슈 프린스)")],
              [{"say": "브리핑을 받았다는 클라우드플레어의 CEO 매슈 프린스는, 무엇이 문제냐는 질문에 이렇게 답했습니다. RSA나 타원곡선을 쓰는 건 전부 해당된다고 생각하라."}],
              "전-2 반전 고리 — 위험이 가리키는 곳은 새 자물쇠가 아니라 옛 자물쇠", "급한 곳이 옛 자물쇠라는 것을 이름 있는 사람의 말로 본다", situation="said"))
S.append({"type": "motionboard", "label": "수집 후 해독: NSA 권고 원문 · 모스카 부등식: Tenable 정리 · 마지막 한 줄은 이 채널의 해석",
          "title": "지금 훔쳐 두고, 나중에 연다",
          "els": {"a": {"kind": "card", "x": 480, "y": 330, "icon": "database", "label": "지금", "value": "옛 자물쇠 암호문을 모아 둠", "w": 620},
                  "b": {"kind": "card", "x": 1440, "y": 330, "icon": "hourglass", "label": "풀 수 있는 날", "value": "한꺼번에 열림", "w": 620},
                  "a1": {"kind": "arrow", "from": "a", "to": "b"},
                  "e1": {"kind": "text", "x": 960, "y": 620, "text": "비밀을 지킬 기간 + 옮기는 데 걸리는 시간 > 그날까지 남은 시간", "size": 40},
                  "e2": {"kind": "text", "x": 960, "y": 740, "text": "→ 이미 늦음 (암호학자 미셸 모스카)", "size": 40}},
          "beats": [{"say": "옛 자물쇠가 위험한 이유는 시간입니다. 지금 모아 둔 암호문은, 풀 수 있는 날이 오면 한꺼번에 열립니다.",
                     "do": ["a", "a1", "b"], "at": {"a": "지금", "b": "풀 수"}},
                    {"say": "암호학자 미셸 모스카의 계산대로, 비밀을 지켜야 할 기간에 옮기는 데 걸리는 시간을 더한 값이, 그날까지 남은 시간보다 길면 이미 늦은 겁니다. 그리고 AI는 그 남은 시간을 누구도 장담하지 못하게 만들었습니다.",
                     "do": ["e1", "e2"], "at": {"e1": "비밀을", "e2": "이미 늦은"}}],
          "decide": D("explain", "motionboard", [("checklist", "조건 셋의 관계(더하기·크다)가 목록으로는 안 보임"),
                                                  ("bars", "남은 시간을 아무도 모름 — 크기로 세울 수 없음")],
                      "§2-1 원리 사슬 4고리: 그래서 언제 무엇 — 급한 이유가 '시간'", "왜 '즉시'인지 계산으로 안다",
                      ["manual/templates/market-analysis.md#2-1"])})

# ================================================================ 결
S.append(zoom("src_t_default", T_LAB,
              [(0, 0, "ML-KEM 은 이미 주요 브라우저의 기본 양자 내성 키 교환이다 (대개 하이브리드)")],
              [{"say": "그래서 답은 자물쇠 두 개입니다. 옛 방식과 새 방식을 함께 걸어, 하나가 뚫려도 다른 하나가 버티게 하는 하이브리드. ML-KEM은 이미 주요 브라우저와 콘텐츠 전송망, OpenSSH에서 이렇게 기본으로 쓰이고 있습니다."}],
              "결-1 답의 근거 — 하이브리드가 이미 기본값이라는 원문", "답이 새로 만들 것이 아니라 이미 깔린 길이라는 것을 본다", situation="conclusion"))
S.append({"type": "checklist", "skin": "dark-doc", "g_skip": True, "insight": True,
          "label": "검토 암호학자 모임 권고: Tenable 정리 · NSA 권고(2026.12.02) · 남은 물음은 이 채널의 정리 · 투자 권유가 아닙니다",
          "title": "그래서 무엇을 하나, 그리고 남은 물음", "x": 150, "text_w": 880,
          "pics": [{"t": "가장 높은", "kind": "lamps", "items": [{"t": "가장 높은", "text": "가장 높은 보안 단계", "icon": "shield-check", "tag": "권고"},
                                                              {"t": "갈아 끼울", "text": "갈아 끼우기 쉬운 구조", "icon": "key", "tag": "권고"},
                                                              {"t": "무엇인지", "text": "정부가 들은 '발견'", "icon": "triangle-alert", "tag": "미공개"}]}],
          "rows": [{"label": "쓸 수 있는 가장 높은 보안 단계를 고른다", "state": "ok", "t": "가장 높은"},
                   {"label": "알고리즘을 설정 하나로 갈아 끼울 수 있게 만든다", "state": "ok", "t": "갈아 끼울"},
                   {"label": "AI 회사들이 정부에 알린 '발견'이 무엇인지 — 아직 공개 안 됨", "state": "warn", "t": "무엇인지"}],
          "beats": [{"say": "검토 모임은 여기에 더해, 쓸 수 있는 가장 높은 보안 단계를 고르고, 알고리즘을 쉽게 갈아 끼울 수 있게 만들라고 권합니다.", "upto": 2},
                    {"say": "남은 물음은 하나입니다. AI 회사들이 정부에 알렸다는 발견이 무엇인지는, 아직 공개되지 않았습니다.", "upto": 3}],
          "decide": D("point", "checklist", [("versus", "할 일과 모르는 것 — 좌우 맞대기가 아님"),
                                             ("motionboard", "말할 때 하나씩 켜지는 목록이 뜻에 맞음")],
                      "결-2 할 것 + 틀릴 수 있는 곳(미공개 발견)", "무엇을 하면 되고, 무엇을 지켜봐야 하는지 안다")})
S.append({"type": "outro", "title": "흔들린 건 새 자물쇠의 이론, 급한 건 옛 자물쇠", "sub": "출처는 설명란에 · 투자 권유가 아닙니다",
          "beats": [{"say": "AI가 찾은 공격은 새 자물쇠를 실제로 열지 못했습니다. 하지만 같은 AI가, 옛 자물쇠를 바꿀 시간이 얼마나 남았는지는 아무도 장담하지 못하게 만들었습니다. 그래서 정부의 답은, 지금 옮기라는 겁니다."}]})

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
    "direction": {"pick": "hybrid-causal — 원문 확대(기관·보도) + 원리 설명 무대 + 제 크기 막대 + 체크리스트 + 흰 끝 카드 (시장 템플릿 v2)",
                  "over": [{"id": "bite", "why_not": "말한 영상 원본이 없음(권고문·보도·X 글) — 원문 확대가 증거"},
                           {"id": "cutaway3d", "why_not": "공간 구조가 아니라 수학 문제 — 맞는 3D 세트 없음(§2)"}],
                  "vocabulary": ["zoomshot", "motionboard", "chapter", "bars", "checklist", "outro"],
                  "refs": ["manual/templates/market-analysis.md", "manual/09-market-daily.md#5-00"],
                  "why": "질문이 '엇갈리는 두 문장'이라 원문을 같은 무게로 세우고, 원리 사슬로 두 문장이 다른 자물쇠를 가리킨다는 것을 보인다",
                  "intent": "시청자는 '새 자물쇠는 이론, 옛 자물쇠는 시간'과 하이브리드라는 답을 들고 간다"},
}
(P / "02_script/hybrid.json").write_text(json.dumps(H, ensure_ascii=False, indent=1), encoding="utf-8")
(P / "edit.yaml").write_text("# 시장 템플릿 시험작 — 앤트로픽 격자 논문 vs NSA 즉시 (2026-12-03)\nedit:\n  style: hybrid\n  style_ref: hybrid\n  family: source\nchannel: ch-market-daily\nformat: longform\n", encoding="utf-8")
print(len(S), "장면 · 내레이션", sum(len(b["say"]) for s in S for b in s.get("beats", [])), "자")
