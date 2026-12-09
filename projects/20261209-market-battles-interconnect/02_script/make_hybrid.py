# 연결 칩 '다섯 싸움' 편 — hybrid.json + script.md 생성 (이 파일이 대본의 원본. script.md 는 여기서 뽑음)
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from ytflow.stages.directions import zoom_focus
BOXES = json.loads((ROOT / "projects/20261209-market-battles-interconnect/04_assets/footage/_src/doc_boxes.json").read_text(encoding="utf-8"))["src_mrvl"]
HERE = pathlib.Path(__file__).parent
OUT = HERE / "hybrid.json"

def dec(sit, pick, why, intent, over, differs=None):
    d = {"situation": sit, "pick": pick, "why": why, "intent": intent, "refs": ["manual/templates/market-analysis.md#6"], "over": over}
    if differs: d["differs"] = differs
    return d

def card(x, y, label, value="", icon="cpu", w=520):
    return {"kind": "card", "x": x, "y": y, "icon": icon, "label": label, "value": value, "w": w}

CHBG = ["ch_rack", "ch_copper", "ch_room"]
def chapter(num, title, icon, say, why="원본 발언 영상 미확보 — 싸움 장"):
    return {"type": "chapter", "num": str(num), "title": title, "icon": icon, "look": "photo", "bg": "photo", "bg_src": CHBG[(int(num) - 1) % 3], "no_bite": why, "beats": [{"say": say}]}

scenes = []
add = scenes.append

# ───────── 열기 ─────────
tag = lambda y, t: {"kind": "text", "x": 360, "y": y, "text": t, "size": 34, "color": "gray"}
row = lambda y, t: {"kind": "text", "x": 1230, "y": y, "text": t, "size": 54, "color": "white"}
add({"type": "motionboard", "title": "AI 연결 시장 — 싸움 다섯 개",
 "open_reason": "아리스타·브로드컴·마벨 발언 원본 영상을 클라우드에서 못 받음(PC clip-fetch 필요) — 시청자가 가장 헷갈려 하는 '누가 누구와 싸우나'를 한 장 지도로 먼저 엶",
 "cards_only": "영상 전체의 지도 한 장 — 싸움 다섯 개를 한눈에 정리하는 열기 장면",
 "els": {"t": {"kind": "text", "x": 960, "y": 190, "text": "이름이 아니라 싸움으로 보면 다섯 개", "size": 62, "color": "red"},
         "a1": tag(360, "싸움 1 · 랙 안 규격"), "b1": row(360, "엔비디아 전용 대 개방 규격"),
         "a2": tag(500, "싸움 2 · 랙 안 전선"), "b2": row(500, "구리선 대 빛"),
         "a3": tag(640, "싸움 3 · 빛 놓는 자리"), "b3": row(640, "꽂는 부품 대 붙이는 부품"),
         "a4": tag(780, "싸움 4 · 랙 사이"), "b4": row(780, "엔비디아 전용 대 개방"),
         "a5": tag(920, "싸움 5 · 신호 처리 칩"), "b5": row(920, "신호 칩 있음 대 없음")},
 "beats": [
  {"say": "AI 연결 회사가 많아서 헷갈리는 것은 회사 이름으로 나눠 보기 때문입니다. 싸움으로 나누면 다섯 개뿐입니다.", "do": ["t"], "at": {"t": "헷갈리는"}},
  {"say": "메모리도 HBM, D램, 낸드로 나눠 보면 누가 어디서 이기는지 보입니다. 연결도 똑같습니다."},
  {"say": "첫째, 서버 선반 안에서 GPU끼리 어떤 말로 대화하느냐입니다. 둘째, 그 사이를 구리선으로 잇느냐 빛으로 잇느냐입니다.",
   "do": ["a1", "b1", "a2", "b2"], "at": {"a1": "첫째", "b1": "어떤 말로", "a2": "둘째", "b2": "구리선으로"}},
  {"say": "셋째, 빛 부품을 어디에 붙이느냐입니다. 넷째, 선반과 선반 사이를 어떤 네트워크로 잇느냐입니다.",
   "do": ["a3", "b3", "a4", "b4"], "at": {"a3": "셋째", "b3": "어디에 붙이느냐", "a4": "넷째", "b4": "어떤 네트워크로"}},
  {"say": "다섯째, 신호를 다듬는 칩이 계속 필요하냐입니다.", "do": ["a5", "b5"], "at": {"a5": "다섯째", "b5": "계속 필요"}}],
 "decide": dec("question", "motionboard", "열기 = 시청자가 못 따라가는 '누가 누구와 싸우나'를 한 장 지도로 — 말하는 순간 싸움이 한 줄씩 생김", "이름 나열이 아니라 싸움 다섯 개가 이 영상의 뼈대라는 것",
   [{"id": "bite", "why_not": "발언 원본 영상 미확보 — PC clip-fetch 뒤 교체"}, {"id": "checklist", "why_not": "줄이 아니라 '대 (맞섬)' 구조가 보여야 함"}])})

add({"type": "motionboard", "title": "오늘의 질문",
 "cards_only": "영상 전체의 질문 한 줄 — 정리·질문 장면",
 "els": {"q": {"kind": "text", "x": 960, "y": 440, "text": "이 다섯 싸움에서", "size": 84, "color": "white"},
         "q2": {"kind": "text", "x": 960, "y": 580, "text": "지금 누가 앞서고", "size": 66, "color": "red"},
         "q3": {"kind": "text", "x": 960, "y": 690, "text": "무엇을 보면 판세가 바뀌나", "size": 66, "color": "red"}},
 "beats": [{"say": "마벨이 구리선에 신호 칩을 넣은 AEC 케이블을 직접 팔겠다고 발표했습니다. 그래서 구리냐 빛이냐 싸움이 다시 화제입니다. 오늘의 질문은 하나입니다. 다섯 싸움에서 지금 누가 앞서고, 무엇을 보면 판세가 바뀌는지입니다.", "do": ["q", "q2", "q3"], "at": {"q": "오늘의 질문", "q2": "지금 누가", "q3": "무엇을 보면"}},
],
 "decide": dec("question", "motionboard", "질문 하나를 말하는 순간 글자로 놓음", "이 영상이 답할 질문을 못 박고, 싸움마다 무엇을 볼지 알린다", [{"id": "kinetic", "why_not": "큰 글자 연출 금지"}])})

# ───────── 싸움 1 : 랙 안 규격 ─────────
add(chapter(1, "싸움 1 — 랙 안 규격: 누구의 말로 GPU끼리 말하나", "swords",
            "랙은 서버를 쌓아 두는 냉장고만 한 선반입니다. 그 안의 GPU들이 하나의 큰 칩처럼 일하려면, 서로 쓰는 말이 같아야 합니다."))

add({"type": "cutaway3d", "set": "dc-rack",
 "label": "개념 재현 · 배선·비례 단순화",
 "titles": {"room": ["데이터센터 — 연결이 두 종류"], "open": ["랙 안 — GPU끼리 대화"], "scaleout": ["랙 사이 — 선반끼리 대화"]},
 "beats": [{"say": "데이터센터에는 연결이 두 종류 있습니다.", "shot": [{"shot": "room", "at": "연결이"}]},
  {"say": "하나는 선반 한 대 안에서 GPU끼리 잇는 연결입니다.", "shot": [{"shot": "open", "at": "선반 한 대"}]},
  {"say": "다른 하나는 선반과 선반 사이를 잇는 네트워크입니다. 첫 두 싸움은 안쪽, 넷째 싸움은 바깥쪽 이야기입니다.", "shot": [{"shot": "scaleout", "at": "선반과 선반"}]}],
 "decide": dec("structure", "cutaway3d", "선반 안과 선반 사이를 공간으로 — 비전공자가 '어디 이야기인지' 먼저 보게", "싸움이 일어나는 자리 두 곳", [{"id": "motionboard", "why_not": "글자 카드로는 안과 밖의 자리가 안 보임"}], "랙 안 규격 싸움의 자리를 보이는 장면")})

add({"type": "versus", "insight": True, "title": "랙 안 규격 — 양쪽 주장",
 "label": "NVLink: 엔비디아 · 이더넷: 브로드컴·아리스타 · 의견이며 사실이 아닙니다",
 "even": True,
 "left": {"value": "이미 되고 있다", "label": "NVLink — 엔비디아 전용 규격", "icon": "cpu"},
 "right": {"value": "한 기술로 간다", "label": "이더넷 — 누구나 쓰는 개방 규격", "icon": "network"},
 "beats": [
  {"say": "NVLink는 엔비디아가 GPU끼리 말하라고 만든 전용 규격입니다. 이 쪽 주장은 이미 대량으로 쓰이고 있다는 것입니다."},
  {"question": "랙 안도 이더넷으로 갈 수 있나", "say": "이더넷은 선반 사이에서 이미 쓰는 개방 규격입니다. 이 쪽 주장은 안쪽도 이더넷이면 한 기술로 통일되고, 한 회사에 묶이지 않는다는 것입니다."},
  {"say": "UALink 같은 다른 개방 규격도 있지만, 지금 나온 제품은 결국 이더넷 위에 얹은 것입니다. 그래서 이 싸움은 엔비디아 대 이더넷으로 보시면 됩니다."}],
 "decide": dec("compare", "versus", "같은 대상(랙 안 규격)에 대한 반대 결론 둘 — 이해관계 함께", "양쪽 주장이 무엇인지 같은 무게로", [{"id": "motionboard", "why_not": "두 결론을 같은 무게로 놓는 틀이 versus"}])})

add({"type": "compare", "skin": "dark-doc", "title": "랙 안 규격 점수판",
 "label": "브로드컴 3분기 콜(2026.09.02) · AMD Advancing AI 2026 · 아리스타 3분기 콜(2026.11.03) 보도 · 앞 편 factcheck.md A-9·A-10",
 "cols": ["NVLink (엔비디아)", "이더넷 쪽"],
 "row_h": 200,
 "rows": [{"label": "지금", "a": "대량 출하 중", "b": "첫 제품이 막 나옴"},
          {"label": "본격 시작", "a": "이미", "b": "시범 2027 · 양산 2028"}],
 "beats": [{"say": "점수판을 보겠습니다. 지금 선반 규모로 대량 출하되는 것은 NVLink입니다. 이더넷 쪽은 첫 제품이 막 나오기 시작했습니다.", "upto": 1},
  {"say": "이더넷 쪽 본격 시작은 시범이 2027년, 양산이 2028년입니다.", "upto": 2, "show_result": True}],
 "decide": dec("compare", "compare", "세 진영의 '지금'과 '일정'을 같은 항목으로 — 출하 대 약속을 한눈에", "누가 어디까지 왔나", [{"id": "bars", "why_not": "숫자가 아니라 상태"}, {"id": "checklist", "why_not": "세 진영 × 두 항목은 표"}])})

add({"type": "motionboard", "title": "이기면 누가 득, 지면 누가 손해",
 "cards_only": "이긴 쪽에 따라 누가 득을 보는지 한눈에 정리하는 장면 — 득·손 정리",
 "els": {"nv": card(480, 340, "NVLink 가 이기면", "엔비디아가 계속 다 묶어 판다", "cpu", 700),
         "et": card(1440, 340, "이더넷이 이기면", "스위치·장비 회사들이 그 자리에 들어온다", "network", 700),
         "mv": card(960, 640, "마벨", "신호 정리 부품 — 어느 쪽이 이겨도 판다", "repeat", 760),
         "sg": {"kind": "text", "x": 960, "y": 880, "text": "볼 신호: 이더넷 선반이 2027년에 시범을 넘어 물량이 되나", "size": 44, "color": "red"}},
 "beats": [{"say": "NVLink가 이기면 엔비디아가 지금처럼 GPU와 연결을 묶어 팝니다.", "do": ["nv"], "at": {"nv": "NVLink가 이기면"}},
  {"say": "이더넷이 이기면 스위치와 장비 회사들이 그 자리에 들어옵니다.", "do": ["et"], "at": {"et": "이더넷이 이기면"}},
  {"say": "마벨은 신호 정리 부품을 팔아서, 어느 쪽이 이겨도 팔립니다.", "do": ["mv"], "at": {"mv": "마벨"}},
  {"say": "볼 신호는 하나입니다. 이더넷 선반이 2027년에 시범을 넘어 물량으로 나오느냐입니다. 득실은 우리 해석입니다.", "do": ["sg"], "at": {"sg": "볼 신호"}}],
 "decide": dec("structure", "motionboard", "득·손을 이긴 쪽별로 한 장에 — 하나씩 생김", "누가 어디서 득을 보나, 그리고 마벨은 어느 쪽이든", [{"id": "checklist", "why_not": "줄 나열이 아니라 '이기면 → 누구'의 관계"}])})

# ───────── 싸움 2 : 랙 안 전선 ─────────
add(chapter(2, "싸움 2 — 랙 안 전선: 구리냐 빛이냐", "cable",
            "이번에는 선반 안의 전선입니다. 지금은 대부분 구리선입니다."))

add({"type": "cutaway3d", "set": "dc-rack",
 "label": "개념 재현 · 배선·비례 단순화 · 구리 주류 전망은 브로드컴 예측(보도) · 엔비디아 레이저 회사 투자 2026.03.02 엔비디아 뉴스룸",
 "titles": {"copper": ["랙 안 GPU 사이 — 지금 대부분 구리"], "optic": ["빛 — 멀리, 빠르게"], "future": ["빛이 랙 안까지 들어온다면"]},
 "beats": [{"say": "구리 쪽 주장은 싸고 전기를 덜 먹는다는 것입니다. 그래서 짧은 거리는 앞으로도 구리가 주류일 거라고 브로드컴이 예측한다는 매체 보도가 있습니다.", "shot": [{"shot": "copper", "at": "구리 쪽"}]},
  {"say": "문제는 속도입니다. 속도가 오를수록 구리선으로 신호가 갈 수 있는 거리가 짧아집니다.", "shot": [{"shot": "copper", "at": "속도가 오를수록"}]},
  {"say": "빛 쪽 주장은 거리와 속도에 한계가 없다는 것입니다. 대신 레이저 부품이 모자라서, 엔비디아가 레이저 회사들에 큰돈을 투자했습니다.", "shot": [{"shot": "optic", "at": "빛 쪽"}, {"shot": "future", "at": "엔비디아가"}]}],
 "decide": dec("structure", "cutaway3d", "구리 선과 빛이 놓이는 자리를 공간으로 — 3D 세트 dc-rack(사용자가 인정한 자산)", "구리가 어디까지고 빛이 어디부터인지",
   [{"id": "motionboard", "why_not": "글자 카드로는 랙 안 배선의 자리가 안 보임"}], "앞 편은 '세 길'의 이름, 이번엔 구리→빛 전환이라는 한 싸움")})

add({"type": "bars", "skin": "dark-doc", "title": "속도가 두 배가 되면 구리선이 닿는 거리 (마벨 AEC 케이블)", "unit": "미터", "emph": 2,
 "label": "마벨 12/8 보도자료(2026.12.08) — 800G 9m · 1.6T 6m (25AWG), 회사 주장·샘플링 중 · 확장 기능 값(12m·9m)은 말하지 않음 · 독립 측정 아님",
 "items": [{"label": "지금 속도 케이블", "value": 9, "text": "9m", "t": "9미터"},
           {"label": "속도 두 배 케이블", "value": 6, "text": "6m", "t": "6미터"}],
 "beats": [{"say": "마벨이 이번에 낸 자료가 이 문제를 그대로 보여 줍니다."},
  {"say": "지금 속도의 케이블은 9미터까지 닿습니다."},
  {"say": "속도를 두 배로 올리면 6미터로 줄어듭니다. 마벨이 내세우는 수치입니다.", "hold": "회사 주장이라는 단서를 말로 못 박는 문장"}],
 "decide": dec("ratio", "bars", "같은 단위(미터) 네 값 — 속도가 오르면 거리가 줄어드는 크기를 막대로, 회사 주장임을 라벨로", "구리가 왜 한계에 닿는지 크기로 안다", [{"id": "bignum", "why_not": "한 숫자로는 속도 대 거리의 줄어듦이 안 보임"}])})

add({"type": "zoomshot", "insight": True,
 "clip": {"src": "src_mrvl", "start": 0},
 "label": "원문: 마벨 보도자료 'Marvell Introduces Industry-leading Active Electrical Cable Product Line…' (2026.12.08) · 마벨 AEC DSP 첫 발표 2022.03.02 · https://investor.marvell.com",
 "focus": [zoom_focus(BOXES, 0, 1, ko="마벨이 오늘 '마벨 AEC(활성 구리 케이블) 제품군'을 발표했다"),
           zoom_focus(BOXES, 1, 2, ko="현재 샘플 공급 중이며 정식 출시는 2027년 1분기 예상")],
 "beats": [{"say": "마벨이 이번에 처음 이 시장에 들어온 것은 아닙니다. 이미 2022년부터 이 케이블 안에 들어가는 신호 칩을 팔았습니다.", "hold": "원문 화면이 처음 놓이는 도입 문장"},
  {"say": "이번에 달라진 것은 칩만 파는 회사에서 케이블 완제품까지 파는 회사로 넓어졌다는 점입니다.", "hold": "카메라가 발표 문장으로 다가가는 박자"},
  {"say": "지금은 샘플을 내보내는 중이고, 정식 출시는 2027년 1분기로 예상합니다.", "hold": "카메라가 출시 일정으로 옮겨 가는 박자"}],
 "decide": dec("said", "zoomshot", "마벨이 케이블을 직접 판다는 발표 문장을 원문 화면 그대로", "'정말 이렇게 발표했나' — 칩에서 케이블로 넓어졌다는 정정을 원문으로", [{"id": "quote", "why_not": "원문 화면이 있어 카드로 옮기지 않음"}])})

add({"type": "motionboard", "title": "구리 자리에 있는 회사 셋 — 무엇을 파나",
 "label": "크레도 2분기 FY27(2026.12.01) · 마벨 3분기 FY27(2026.12.01) · 아스테라랩스 3분기(2026.11) · 11.17 크레도–마벨 특허 분쟁 합의(조건 비공개)",
 "cards_only": "세 회사가 무엇을 파는지 나란히 놓는 장면 — 이름보다 '파는 물건'이 핵심, 숫자 없음",
 "els": {"cr": card(360, 400, "크레도", "AEC 케이블을 먼저 키움", "cable", 520),
         "mv": card(960, 400, "마벨", "신호 칩에서 케이블까지 확장", "network", 520),
         "as": card(1560, 400, "아스테라랩스", "케이블이 아니라 신호 정리 칩", "repeat", 520)},
 "beats": [{"say": "그러면 케이블을 먼저 키운 크레도와 직접 부딪힙니다. 두 회사는 11월에 특허 분쟁을 합의로 정리했고, 조건은 공개되지 않았습니다.", "do": ["cr", "mv"], "at": {"cr": "크레도", "mv": "두 회사는"}},
  {"say": "아스테라랩스는 케이블이 아니라 신호를 정리하는 칩으로 같은 자리에 들어 있습니다.", "do": ["as"], "at": {"as": "아스테라랩스는"}}],
 "decide": dec("structure", "motionboard", "구리 자리 세 회사를 '파는 물건'으로 나란히 — 비교 표는 두 칸까지라 카드 셋으로", "비슷해 보이는 세 회사가 무엇이 다른지", [{"id": "compare", "why_not": "비교 표는 두 칸까지만 그려져 세 회사를 못 담음"}])})

add({"type": "motionboard", "title": "구리가 이기면, 빛이 이기면",
 "cards_only": "이긴 쪽에 따라 누가 득을 보는지 한눈에 정리하는 장면 — 득·손 정리",
 "els": {"cu": card(480, 340, "구리가 버티면", "케이블·신호 칩 회사가 득", "cable", 700),
         "li": card(1440, 340, "빛이 일찍 오면", "레이저·광 부품 회사가 득", "zap", 700),
         "mv": card(960, 640, "마벨은 양쪽", "케이블도 팔고, 레이저 회사 루멘텀도 사기로 함", "network", 800),
         "sg": {"kind": "text", "x": 960, "y": 880, "text": "볼 신호: 다음 속도에서도 구리가 선반 안을 버티나", "size": 44, "color": "red"}},
 "beats": [{"say": "구리가 버티면 케이블과 신호 칩을 파는 회사들이 득을 봅니다.", "do": ["cu"], "at": {"cu": "구리가 버티면"}},
  {"say": "빛이 일찍 오면 레이저와 광 부품 회사들이 득을 봅니다.", "do": ["li"], "at": {"li": "빛이 일찍 오면"}},
  {"say": "마벨은 케이블을 팔면서 11월에는 레이저 회사 루멘텀 인수에도 합의해, 양쪽에 걸었습니다.", "do": ["mv"], "at": {"mv": "마벨은"}},
  {"say": "볼 신호는 다음 속도 세대에서도 구리가 선반 안을 버티느냐입니다. 득실은 우리 해석입니다.", "do": ["sg"], "at": {"sg": "볼 신호"}}],
 "decide": dec("structure", "motionboard", "득·손을 이긴 쪽별로 — 마벨이 양쪽에 있다는 점이 핵심", "누가 득이고, 한 회사가 양쪽에 서 있는 곳이 어딘지", [{"id": "bars", "why_not": "숫자가 아니라 관계"}], "앞 싸움의 득·손 장면과 같은 틀이지만 마벨이 두 번째로 등장 — 한 회사가 여러 싸움에 서 있다는 점을 보이려는 의도")})

# ───────── 싸움 3 : 빛을 어디에 꽂나 ─────────
add(chapter(3, "싸움 3 — 빛을 어디에 놓나: 꽂는 모듈 대 CPO", "plug",
            "빛으로 가기로 해도 싸움이 남습니다. 빛을 만들고 받는 광 부품을 어디에 두느냐입니다."))

add({"type": "motionboard", "title": "광 부품을 어디에 두나",
 "label": "CPO: 광 부품을 스위치 칩 바로 옆에 붙이는 방식 · 엔비디아·브로드컴 설명 · 그림은 개념도",
 "els": {"c1": card(360, 340, "스위치 칩", "", "cpu", 360), "m1": card(1560, 340, "꽂는 광 모듈", "", "plug", 360),
         "p1": {"kind": "brush", "pts": [[560, 340], [1360, 340]], "width": 22},
         "n1": {"kind": "text", "x": 960, "y": 450, "text": "전기 신호가 판 위를 먼 길로 지나감", "size": 40, "color": "white"},
         "c2": card(360, 700, "스위치 칩", "", "cpu", 360), "m2": card(760, 700, "광 부품", "", "zap", 280),
         "p2": {"kind": "brush", "pts": [[545, 700], [610, 700]], "width": 22},
         "n2": {"kind": "text", "x": 1330, "y": 700, "text": "CPO — 길이 짧아져 전기를 덜 먹는다는 주장", "size": 40, "color": "green"}},
 "beats": [{"say": "지금 방식은 스위치 칩 앞면에 광 모듈을 꽂아 쓰는 것입니다. 고장 나면 모듈만 갈면 됩니다.", "do": ["c1", "m1", "p1", "n1"], "at": {"c1": "스위치 칩", "m1": "광 모듈", "p1": "꽂아", "n1": "고장"}},
  {"say": "CPO는 광 부품을 아예 칩 바로 옆에 붙이는 방식입니다. 신호가 가는 길이 짧아져 전기를 덜 먹는다는 것이 엔비디아와 브로드컴의 주장입니다.", "do": ["c2", "m2", "p2", "n2"], "at": {"c2": "CPO", "m2": "광 부품", "p2": "바로 옆", "n2": "전기를 덜"}}],
 "decide": dec("structure", "motionboard", "광 부품의 자리를 칩과 모듈 사이 거리로 — 길이가 곧 설명", "꽂는 방식과 CPO의 차이는 '신호가 가는 길의 길이'라는 직관", [{"id": "kb", "why_not": "용어 풀이 카드는 글 — 길이는 그림이 빠름"}, {"id": "cutaway3d", "why_not": "세트에 CPO 샷이 없어 새로 만들 이유가 없는 단순한 거리 비교"}])})

add({"type": "compare", "skin": "dark-doc", "title": "광 놓는 자리 점수판",
 "label": "Dell'Oro AI 백엔드 네트워크 2분기 2026(2026.09.03) · 엔비디아 Spectrum-X 이더넷 포토닉스 페이지('full production', 회사 설명) · 브로드컴 Tomahawk 6-Davisson 얼리 액세스 · 실제 출하 물량은 미확인",
 "cols": ["꽂는 모듈", "CPO"],
 "row_h": 220,
 "rows": [{"label": "지금", "a": "출하·매출 대부분", "b": "일부 고객에게 먼저 나감"},
          {"label": "확인된 것", "a": "외부 집계", "b": "회사 설명뿐"}],
 "beats": [{"say": "점수판은 아직 꽂는 쪽입니다. 시장조사기관 델오로 집계에서 출하와 매출의 대부분이 꽂는 모듈 방식입니다.", "upto": 1},
  {"say": "CPO는 엔비디아가 양산 단계라고 밝혔고, 브로드컴 제품도 일부 고객에게 먼저 나가고 있습니다. 다만 실제 물량은 확인되지 않았습니다.", "upto": 2, "show_result": True}],
 "decide": dec("compare", "compare", "두 방식의 '지금'과 '다음'을 같은 항목으로 — 이미 쓰는 것과 막 시작한 것", "CPO가 얼마나 왔나", [{"id": "bars", "why_not": "물량 숫자가 확인된 게 없음"}], "싸움 1 점수판과 같은 틀이지만 두 칸(꽂는 모듈·CPO)")})

add({"type": "bars", "skin": "dark-doc", "title": "스위치 포트 하나가 먹는 전기 (엔비디아 주장)", "unit": "와트", "emph": 1,
 "label": "엔비디아 Spectrum-X 이더넷 포토닉스 설명 페이지 — 포트당 25W(꽂는 모듈) 대 5W(CPO), 회사 주장이며 독립 측정 아님",
 "items": [{"label": "꽂는 광 모듈", "value": 25, "text": "25W", "t": "25와트"},
           {"label": "CPO", "value": 5, "text": "5W", "t": "5와트"}],
 "beats": [{"say": "엔비디아가 내세우는 숫자는 포트 하나에 꽂는 모듈이 25와트입니다."},
  {"say": "CPO는 같은 포트가 5와트입니다. 회사 주장이고 독립 측정은 아닙니다.", "hold": "앞 막대가 회사 주장이라는 단서를 말로 못 박는 문장"},
  {"say": "CPO가 이기면 칩을 쥔 엔비디아와 브로드컴이 광 부품까지 묶어 팔고, 레이저 회사도 득을 봅니다. 꽂는 모듈 회사는 자리가 줄어듭니다.", "hold": "득·손을 말로 푸는 문장 — 같은 막대를 보며"},
  {"say": "볼 신호는 CPO가 거대 클라우드 밖의 일반 데이터센터에도 팔리느냐입니다. 득실은 우리 해석입니다.", "hold": "신호 한 문장"}],
 "decide": dec("ratio", "bars", "같은 단위(와트) 두 값 — 5배 차이를 막대 길이로, 회사 주장임을 라벨로", "CPO가 왜 갈 만하다고 주장되는지 크기로", [{"id": "bignum", "why_not": "한 숫자는 5배 차이를 못 보임"}], "싸움 2의 막대와 달리 같은 항목의 두 방식을 견줌")})

# ───────── 싸움 4 : 랙 사이 ─────────
add(chapter(4, "싸움 4 — 랙 사이 네트워크: 인피니밴드 대 이더넷", "network",
            "이번에는 선반과 선반 사이, 수천 대 서버를 한 덩어리로 묶는 네트워크입니다."))

add({"type": "versus", "insight": True, "title": "랙 사이 — 양쪽 주장",
 "label": "업계의 통상 설명 · 의견이며 사실이 아닙니다",
 "even": True,
 "left": {"value": "GPU와 맞춰 만든 전용 길", "label": "인피니밴드 — 엔비디아", "icon": "cpu"},
 "right": {"value": "누구나 쓰는 개방 표준", "label": "이더넷 — 브로드컴 칩 + 여러 장비 회사", "icon": "network"},
 "beats": [
  {"say": "인피니밴드는 엔비디아가 GPU와 맞춰 만든 전용 네트워크입니다. 이 쪽 주장은 그래서 빠르고 안정적이라는 것입니다."},
  {"question": "전용이냐 개방이냐", "say": "이더넷은 누구나 쓰는 개방 표준입니다. 이 쪽 주장은 파는 회사가 여럿이라 가격 경쟁이 붙는다는 것입니다."}],
 "decide": dec("compare", "versus", "같은 대상(랙 사이 연결)에 대한 반대 결론 둘", "양쪽 주장이 무엇인지", [{"id": "compare", "why_not": "여기서는 주장이 비교 대상 — 점수판은 다음 장면"}])})

add({"type": "checklist", "title": "이더넷 AI 네트워크 스위치 매출 순위 — 2026년 2분기", "skin": "dark-doc", "x": 150, "text_w": 1150,
 "label": "Dell'Oro Group 2Q 2026 AI 백엔드 네트워크 스위치 보고서(2026.09.03 발표) · 이더넷 AI 백엔드 스위치 매출 기준 · 순위 외 금액·점유율은 공개되지 않음",
 "rows": [
  {"label": "1위 셀레스티카 (스위치 제조사)", "state": "ok", "t": "셀레스티카"},
  {"label": "2위 엔비디아 — 1위를 근소한 차로 추격", "state": "ok", "t": "엔비디아가"},
  {"label": "3위 아리스타", "state": "ok", "t": "아리스타가"},
  {"label": "4위 시스코 — 점유율을 가장 많이 늘림", "state": "warn", "t": "시스코가"}],
 "no_pics": "순위 확인표 — 점유율 숫자가 공개되지 않아 그림으로 지어낼 수 없음, 줄마다 순위·위치를 하나씩",
 "beats": [{"say": "점수판은 이미 기울었습니다. 시장조사기관 델오로는 작년에 이더넷이 인피니밴드를 앞섰다고 봅니다. 올해 2분기 이더넷 스위치 매출 순위입니다.", "upto": 0},
  {"say": "1위는 스위치 제조사 셀레스티카입니다.", "upto": 1},
  {"say": "엔비디아가 근소한 차로 2위입니다.", "upto": 2},
  {"say": "아리스타가 3위이고,", "upto": 3},
  {"say": "시스코가 점유율을 가장 많이 늘리며 4위입니다.", "upto": 4},
  {"say": "엔비디아도 이더넷을 팝니다. 그래서 이 싸움은 엔비디아 대 이더넷이라기보다, 엔비디아의 이더넷 대 다른 장비 회사들의 싸움에 가깝습니다. 우리 해석입니다.", "upto": 4, "hold": "순위를 읽은 뒤 의미를 말하는 마무리 문장"}],
 "decide": dec("compare", "checklist", "순위 네 줄을 말하는 순간 하나씩 — 점유율 숫자가 없어 막대로는 못 그림", "이더넷 쪽에서도 엔비디아가 상위라는 점", [{"id": "bars", "why_not": "순위 외 금액·점유율이 공개되지 않아 지어낼 수 없음"}], "싸움 1·3의 점수판(compare)과 달리 순위를 줄로")})

add({"type": "bars", "skin": "dark-doc", "title": "아리스타 AI 네트워킹 매출 — 올해와 내년 전망", "unit": "억 달러", "emph": 1,
 "label": "아리스타 3분기 콜(2026.11.03) SiliconANGLE 보도 — 올해 약 35억, 내년 약 70억 달러는 회사 전망 · IR 원문 재확인 필요",
 "items": [{"label": "올해 (2026)", "value": 35, "text": "약 35억", "t": "35억 달러"},
           {"label": "내년 (2027) 전망", "value": 70, "text": "약 70억 (전망)", "t": "70억 달러"}],
 "beats": [{"say": "이더넷이 커지면 아리스타는 AI 네트워킹 매출이 올해 약 35억 달러에서"},
  {"say": "내년 약 70억 달러로 두 배가 될 거라고 보고 있습니다. 회사 전망입니다."},
  {"say": "반대로 인피니밴드는 엔비디아 전용이라, 줄어든 몫을 엔비디아가 이더넷으로 되찾아야 합니다.", "hold": "득·손을 말로 푸는 문장 — 같은 막대를 보며"},
  {"say": "볼 신호는 다음 순위 발표에서 엔비디아가 1위로 올라서느냐입니다. 득실은 우리 해석입니다.", "hold": "신호 한 문장"}],
 "decide": dec("ratio", "bars", "같은 단위(억 달러) 두 값 — 두 배 전망을 막대로, 전망임을 라벨로", "이더넷이 커지면 장비 회사의 몫이 얼마나 커지나", [{"id": "bignum", "why_not": "두 배라는 비율이 막대 둘이 더 빠름"}], "앞 막대와 달리 회사 한 곳의 해 대 해 전망")})

# ───────── 싸움 5 : DSP ─────────
add(chapter(5, "싸움 5 — 신호를 다듬는 칩: DSP는 계속 필요한가", "chip",
            "마지막 싸움은 광 모듈 안에서 일어납니다. 모듈에는 약해진 신호를 다시 또렷하게 만드는 DSP라는 칩이 들어갑니다."))

add({"type": "motionboard", "title": "DSP 가 있는 길, 없는 길",
 "label": "LPO: DSP 를 뺀 광 모듈 · 마벨 광 DSP 페이지·보도 · 그림은 개념도",
 "els": {"s1": card(330, 330, "스위치 칩", "", "cpu", 340), "d1": card(960, 330, "DSP 칩", "신호를 다시 정리", "repeat", 380), "l1": card(1590, 330, "레이저·광 부품", "", "zap", 340),
         "a1": {"kind": "arrow", "from": "s1", "to": "d1"}, "a2": {"kind": "arrow", "from": "d1", "to": "l1"},
         "s2": card(330, 730, "스위치 칩", "", "cpu", 340), "x2": {"kind": "ban", "x": 960, "y": 730, "r": 70},
         "l2": card(1590, 730, "레이저·광 부품", "", "zap", 340), "a3": {"kind": "arrow", "from": "s2", "to": "l2", "label": "DSP 없이 (LPO)"}},
 "beats": [{"say": "DSP 쪽 주장은 속도가 오를수록 신호가 심하게 망가지니 정리하는 칩이 꼭 필요하다는 것입니다. 마벨은 자사 DSP가 거대 클라우드에 대량 출하 중이라고 밝혔습니다.", "do": ["s1", "d1", "a1", "l1", "a2"], "at": {"s1": "속도가", "d1": "정리하는 칩", "a1": "꼭 필요", "l1": "마벨은", "a2": "대량 출하"}},
  {"say": "반대쪽은 아예 DSP를 빼는 길입니다. DSP를 뺀 모듈을 LPO라고 부르고, 앞서 본 CPO도 신호가 가는 길을 줄여 DSP를 덜 쓰려는 방식입니다.", "do": ["s2", "x2", "l2", "a3"], "at": {"s2": "반대쪽", "x2": "DSP를 빼는", "l2": "LPO", "a3": "CPO가"}},
],
 "decide": dec("structure", "motionboard", "DSP 가 놓인 자리와 빠진 자리를 두 줄로 — 금지(ban)가 곧 '없는 길'", "DSP 싸움이 '칩 하나가 필요하냐'는 질문임을", [{"id": "kb", "why_not": "용어 풀이 카드는 글"}, {"id": "bars", "why_not": "점유율·매출 숫자가 출처마다 달라 못 씀"}])})

add({"type": "motionboard", "title": "DSP 가 필요하면, 빠지면",
 "cards_only": "이긴 쪽에 따라 누가 득을 보는지 한눈에 정리하는 장면 — 득·손 정리 (점유율 숫자는 출처마다 달라 쓰지 않음)",
 "els": {"ds": card(480, 340, "DSP 가 계속 필요하면", "마벨·브로드컴이 득", "repeat", 700),
         "lp": card(1440, 340, "LPO·CPO 가 퍼지면", "DSP 몫은 줄고 레이저·스위치 칩이 득", "zap", 700),
         "mv": card(960, 640, "마벨은 양쪽", "LPO 용 부품도 있고, 루멘텀 인수에도 합의", "network", 800),
         "sg": {"kind": "text", "x": 960, "y": 880, "text": "볼 신호: LPO 대량 채택 발표", "size": 44, "color": "red"}},
 "beats": [{"say": "점수판은 아직 DSP 쪽입니다. LPO는 올해 소량 배치 단계로 알려져 있고, 대량 채택이 확인된 곳은 없습니다. 점유율 추정은 출처마다 크게 달라 숫자는 말하지 않겠습니다.", "hold": "점수판을 말로 정리 — 숫자 없이"},
  {"say": "DSP가 계속 필요하면 마벨과 브로드컴이 득을 봅니다.", "do": ["ds"], "at": {"ds": "DSP가 계속 필요하면"}},
  {"say": "LPO나 CPO가 퍼지면 DSP의 몫은 줄고, 레이저와 스위치 칩이 득을 봅니다.", "do": ["lp"], "at": {"lp": "LPO나 CPO가 퍼지면"}},
  {"say": "마벨은 LPO용 부품도 갖고 있고 루멘텀도 인수하기로 해, 이 싸움에서도 양쪽에 걸쳐 있습니다.", "do": ["mv"], "at": {"mv": "마벨은"}},
  {"say": "볼 신호는 LPO를 대량으로 쓰기 시작했다는 발표가 나오느냐입니다. 득실은 우리 해석입니다.", "do": ["sg"], "at": {"sg": "볼 신호"}}],
 "decide": dec("structure", "motionboard", "득·손과 마벨의 양쪽 위치를 한 장에 — 점유율 숫자 없이 구조만", "DSP 싸움에서 누가 득이고 손해인지", [{"id": "bars", "why_not": "점유율 추정이 출처마다 달라 막대로 못 그림"}], "앞 득·손 장면과 같은 틀 — 한 회사가 여러 싸움에 서 있다는 점이 이 영상의 결론이라 일부러 같은 모양을 반복")})

# ───────── 닫기 ─────────
add(chapter(6, "그래서 이름 말고 점수판으로", "flag", "처음 질문으로 돌아갑니다."))

add({"type": "checklist", "title": "판세가 바뀌는 신호 셋", "skin": "dark-doc", "x": 150, "text_w": 1150,
 "label": "우리 해석(가설) · 출처: 위 장면들의 자료 · 브로드컴 4분기 FY26 실적은 2026년 12월 9일(ET) 장 마감 후 발표 예정 · 투자 권유가 아닙니다",
 "rows": [
  {"label": "이더넷 선반이 시범을 넘어 물량이 되나", "state": "warn", "t": "이더넷 선반"},
  {"label": "구리가 다음 속도에서도 선반 안을 버티나", "state": "warn", "t": "둘, 다음"},
  {"label": "CPO가 거대 클라우드 밖으로 팔리나", "state": "warn", "t": "셋, CPO"}],
 "no_pics": "미래 신호 셋 — 날짜가 아직 없는 확인 항목",
 "beats": [{"say": "지금 점수는 이렇습니다. 선반 안 규격은 NVLink가 앞서고, 선반 사이는 이더넷이 앞섭니다. 구리는 짧은 거리를 지키고, 빛은 먼 곳에서 안쪽으로 들어오는 중입니다. 우리 해석입니다.", "hold": "처음 질문에 대한 답을 먼저 말하는 문장", "upto": 0},
  {"say": "그래서 이름이 아니라 이 세 줄만 보시면 됩니다.", "upto": 0, "hold": "세 줄을 예고하는 문장"},
  {"say": "하나, 이더넷 선반이 시범을 넘어 물량이 되는지입니다.", "upto": 1},
  {"say": "브로드컴 실적 발표가 첫 확인 자료인데, 이 영상을 만든 날 오후에는 아직 발표 전이었습니다.", "upto": 1, "hold": "첫 신호의 확인 시점을 말로 덧붙이는 문장"},
  {"say": "둘, 다음 속도에서도 구리가 선반 안을 버티는지입니다.", "upto": 2},
  {"say": "셋, CPO가 거대 클라우드 밖으로도 팔리는지입니다.", "upto": 3},
  {"say": "이 영상은 투자 판단을 권하지 않으며, 숫자는 오늘 기준입니다.", "upto": 3, "hold": "맺음 단서 문장"}],
 "decide": dec("conclusion", "checklist", "닫기의 볼 신호 셋을 줄마다 하나씩", "다음에 무엇을 보면 되나", [{"id": "bars", "why_not": "숫자가 아님"}])})

add({"type": "outro", "title": "AI 연결은 이름이 아니라 싸움 다섯 개로 본다 — 지금 점수와 바뀔 신호 (해석)", "sub": "출처는 설명란에 · 투자 권유가 아닙니다", "dark": True,
 "beats": [{"say": "처음 질문으로 돌아가 보겠습니다. 다섯 싸움에서 지금 누가 앞서고, 무엇을 보면 판세가 바뀌는가. 안쪽은 NVLink, 바깥쪽은 이더넷이 앞서고, 바뀔 신호는 이더넷 선반의 물량과 구리의 한계, CPO의 판로라는 것이 지금 숫자로 세운 가설입니다."}]})

# 같은 상황인데 앞 장면과 다른 장면을 고른 곳에는 differs (decide 일관성)
_first = {}
for sc in scenes:
    d = sc.get("decide")
    if not d: continue
    sit, typ = d["situation"], sc["type"]
    if sit not in _first:
        _first[sit] = typ
    elif _first[sit] != typ and not d.get("differs"):
        d["differs"] = "같은 상황이지만 이번에는 하는 일이 달라 다른 장면을 고름 — " + d["intent"]

# ───────── 후처리 (앞 편과 같음) ─────────
SPLIT = {"motionboard", "compare", "bars", "versus", "checklist"}
def sents(t):
    return [x for x in re.split(r"(?<=[.?!])\s+", t.strip()) if x]
def split_scene(sc):
    out = []
    for b in sc.get("beats", []):
        ss = sents(b["say"])
        if len(ss) <= 1:
            out.append(b); continue
        pos, acc = [], 0
        for x in ss:
            pos.append((acc, acc + len(x))); acc += len(x) + 1
        at = b.get("at") or {}
        dos = b.get("do") or []
        new = [dict() for _ in ss]
        for k, x in enumerate(ss):
            new[k]["say"] = x
        for d in dos:
            key = d if isinstance(d, str) else (next(iter(d.values()), "") if isinstance(d, dict) else "")
            w = at.get(key, "")
            j = b["say"].find(w) if w else 0
            j = max(j, 0)
            k = next((n for n, (a0, z0) in enumerate(pos) if a0 <= j < z0 + 1), 0)
            new[k].setdefault("do", []).append(d)
            if w: new[k].setdefault("at", {})[key] = w
        for key in ("upto", "shot", "question", "t", "hold"):
            if key in b:
                new[0][key] = b[key]
        if b.get("show_result"):
            new[-1]["show_result"] = True
        if "upto" in b:
            for k in range(1, len(ss)):
                new[k]["upto"] = b["upto"]
        out.extend(new)
    sc["beats"] = out
for sc in scenes:
    if sc["type"] in SPLIT:
        split_scene(sc)

CH = ("do", "upto", "motion", "reveal", "show", "show_result", "hit", "focus", "mark", "zoom", "question", "shot")
HOLDN = 0
def auto_hold(sc):
    global HOLDN
    run = 0
    for b in sc.get("beats", []):
        if any(b.get(c) for c in CH) or b.get("hold"):
            run = 0
            continue
        run += 1
        if run >= 2:
            b["hold"] = "앞 문장을 이어 풀어 쓰는 설명 — 같은 그림을 읽는 중"
            HOLDN += 1
            run = 0
for sc in scenes:
    if sc["type"] in SPLIT:
        auto_hold(sc)
print("auto hold", HOLDN)

cur = 0
for sc in scenes:
    if sc["type"] == "chapter":
        cur = int(sc["num"]); sc["chapter"] = cur
    elif cur and sc["type"] != "outro":
        sc["chapter"] = cur
for i, s in enumerate(scenes):
    s["id"] = i + 1

TITLES = ["AI 연결 시장, 회사 말고 '싸움 다섯 개'로 보세요 — NVLink·구리·CPO·이더넷·DSP, 지금 누가 앞서나",
          "마벨이 AEC 케이블을 직접 판다 — 구리 대 빛, 랙 안 연결 싸움의 점수판",
          "NVLink 대 이더넷, 구리 대 빛, 모듈 대 CPO — AI 연결 5대 싸움, 이기면 누가 웃나"]
doc = {
 "asof": "2026년 12월 9일", "opinion_tag": False,
 "title": TITLES[0],
 "brand": "market", "zoom": "off",
 "core_message": "AI 연결 시장은 회사 이름이 아니라 다섯 싸움(랙 안 규격·랙 안 전선·광 놓는 자리·랙 사이·DSP)으로 보면 누가 앞서는지 보인다. 지금 점수는 랙 안 규격은 NVLink, 랙 사이는 이더넷이 앞서고 엔비디아는 양쪽에 걸쳐 있으며, 구리는 짧은 거리를 지키고 빛은 안쪽으로 들어오는 중이다. 마벨은 칩 판매에서 케이블 직접 판매로 넓어졌을 뿐 AEC 에 이번에 처음 들어온 것이 아니고, 한 회사가 여러 싸움에 서 있어 헷갈린다. 판세는 이더넷 랙의 물량·구리의 한계·CPO 의 판로가 바꾼다.",
 "question": "AI 연결의 다섯 싸움에서 지금 누가 앞서 있고, 무엇을 보면 판세가 바뀌나?",
 "logic": ["열기: 회사 이름이 아니라 싸움 다섯 개 → 질문", "1) 랙 안 규격: NVLink 대 이더넷·UALink", "2) 랙 안 전선: 구리 대 빛 (마벨 케이블 직접 판매 정정)", "3) 빛 놓는 자리: 꽂는 모듈 대 CPO",
           "4) 랙 사이: 인피니밴드 대 이더넷", "5) 신호 칩: DSP 대 DSP 없는 길", "닫기: 지금 점수 + 볼 신호 셋"],
 "compare_to": [{"value": "마벨 AEC 케이블 도달 거리 800G 9m", "to": "1.6T 6m (속도 두 배에 거리 약 2/3)"},
                {"value": "꽂는 광 모듈 포트당 25W", "to": "CPO 5W (엔비디아 주장, 5배)"}],
 "analogies": [{"a": "HBM·D램·낸드가 쓰임이 다른 세 시장이듯", "b": "연결도 이름이 아니라 싸움으로 나눠 보면 보인다"}],
 "past_cases": [{"case": "인피니밴드 대 이더넷 — 랙 사이에서 이더넷이 인피니밴드를 앞섬(델오로 2025)", "lesson": "개방 표준은 시간이 걸려도 규모를 얻는 경향이 있으나 랙 안은 아직 다름(가설)"}],
 "glossary": [
  {"term": "AEC (활성 구리 케이블)", "plain": "구리선 안에 신호를 다시 또렷하게 하는 칩을 넣은 케이블"},
  {"term": "DSP", "plain": "광 모듈 안에서 약해진 신호를 다시 정리하는 칩"},
  {"term": "CPO", "plain": "광 부품을 스위치 칩 바로 옆에 붙이는 방식"},
  {"term": "LPO", "plain": "모듈에서 DSP 를 뺀 광 모듈"},
  {"term": "NVLink", "plain": "엔비디아가 만든 GPU 끼리 잇는 전용 고속 연결"},
  {"term": "UALink·ESUN", "plain": "NVLink 에 맞선 개방 규격 · 이더넷을 랙 안으로 가져오는 규격"},
  {"term": "인피니밴드", "plain": "엔비디아가 쥔 클러스터 전용 연결 방식"}],
 "package": {
  "title_why": ["싸움 5개형: 시청자 불만('회사 너무 많고 뭐가 차이인지')에 직접 답", "마벨 핫 키워드형: 12/8 케이블 직접 판매 + 구리 대 빛", "대결 나열형: 싸움 쌍을 그대로 제목에"],
  "thumb_test": ["A", "B", "C"], "thumb_pick": "A", "thumb_pick_why": "시청자 불만과 같은 말 — 사용자가 비공개본을 보고 고름",
  "thumbnails": [
   {"id": "A", "name": "싸움 5개 — 랙 안 규격", "layout": "versus", "theme": "dark",
    "left": {"value": "NVLink", "label": "엔비디아"}, "right": {"value": "이더넷", "label": "브로드컴·아리스타"},
    "headline": "AI 연결, 싸움 5개", "hl": ["5개"], "marks": [], "why": ["가장 큰 싸움 한 쌍 + 싸움 개수"]},
   {"id": "B", "name": "구리 대 빛 — 마벨 케이블", "layout": "versus", "theme": "dark",
    "left": {"value": "구리", "label": "마벨 케이블 직접 판매"}, "right": {"value": "빛", "label": "루멘텀 인수 합의"},
    "headline": "마벨, 구리와 빛 둘 다", "hl": ["둘 다"], "marks": [], "why": ["12/8 발표 + 11/2 인수 합의"]},
   {"id": "C", "name": "랙 사이 — 인피니밴드 대 이더넷", "layout": "versus", "theme": "dark",
    "left": {"value": "인피니밴드", "label": "엔비디아 전용"}, "right": {"value": "이더넷", "label": "이미 앞섬"},
    "headline": "엔비디아도 이더넷으로", "hl": ["이더넷"], "marks": [], "why": ["델오로 2분기: 엔비디아가 이더넷 2위"]}],
  "title": TITLES[0], "title_options": TITLES,
  "tags": ["AI 네트워킹", "NVLink", "UALink", "ESUN", "이더넷", "인피니밴드", "AEC", "CPO", "마벨", "크레도", "브로드컴", "아리스타", "엔비디아", "AI 반도체", "미국 주식"]},
 "footage": {"ch_rack": {"file": "ch_rack.mp4", "url": "ytflow://cutaway3d/dc-rack", "who": "자체 3D 장면", "rights": "own", "credit": "ytflow 자체 렌더(데이터센터 3D 개념 재현)", "date": "2026-12-09"}, "ch_copper": {"file": "ch_copper.mp4", "url": "ytflow://cutaway3d/dc-rack", "who": "자체 3D 장면", "rights": "own", "credit": "ytflow 자체 렌더(데이터센터 3D 개념 재현)", "date": "2026-12-09"}, "ch_room": {"file": "ch_room.mp4", "url": "ytflow://cutaway3d/dc-rack", "who": "자체 3D 장면", "rights": "own", "credit": "ytflow 자체 렌더(데이터센터 3D 개념 재현)", "date": "2026-12-09"}, "src_mrvl": {"file": "src_mrvl.mp4", "url": "https://investor.marvell.com/news-events/press-releases/detail/1046/marvell-introduces-industry-leading-active-electrical-cable-product-line-to-extend-copper-reach-for-ai-infrastructure", "who": "마벨", "rights": "official", "credit": "Marvell Technology, Inc. 보도자료 (2026-12-08)", "date": "2026-12-08"}},
 "direction": {"pick": "hybrid-causal — 싸움 지도형: 싸움 다섯 개를 한 장에 놓고, 싸움마다 양쪽 주장·점수판·득실·신호로 풀고, 마지막에 지금 점수와 볼 신호 셋으로 닫는다",
               "over": [{"id": "docu", "why_not": "역사 사건용 — 살아 있는 산업 구조"}, {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"}, {"id": "moneycrew", "why_not": "평면 인포그래픽만으로는 공간(3D)·거리 비교를 못 보임"}],
               "vocabulary": ["motionboard", "versus", "compare", "bars", "cutaway3d", "zoomshot", "checklist", "chapter", "outro"],
               "refs": ["manual/templates/market-analysis.md"],
               "why": "시청자 질문이 '누가 누구와 싸우나·뭐가 다르나'라 대결 구조와 점수판이 설명의 뼈대",
               "intent": "시청자는 이름이 아니라 싸움 다섯 개와 지금 점수, 볼 신호 셋을 가져간다"},
 "scenes": scenes}
OUT.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes", len(scenes))

# script.md — 장면 박자의 말을 이어 붙인 대본(사람이 읽는 용)
lines = ["# 대본 — AI 연결 '다섯 싸움' (make_hybrid.py 에서 생성 — 고치려면 그 파일을)", "",
         "> 말투 '~습니다'. 숫자 상태는 factsheet 번호·범례. '우리 해석입니다'는 가설. 투자 권유 없음.", ""]
n = 0
for sc in scenes:
    head = sc.get("title", "")
    lines.append(f"## {sc['id']}. [{sc['type']}] {head}")
    for b in sc.get("beats", []):
        t = b.get("say", "")
        n += len(t)
        lines.append(t)
    lines.append("")
(HERE / "script.md").write_text("\n".join(lines), encoding="utf-8")
print("chars", n)
