# 연결 칩·네트워크 지도 편 — hybrid.json 생성 (대본: script.md, 장면표: shotlist_kst.md)
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from ytflow.stages.directions import zoom_focus
BOXES = json.loads((ROOT / "projects/20261209-market-deep-interconnect-map/04_assets/footage/_src/doc_boxes.json").read_text(encoding="utf-8"))["src_avgo"]
OUT = pathlib.Path(__file__).with_name("hybrid.json")

def dec(sit, pick, why, intent, over, differs=None):
    d = {"situation": sit, "pick": pick, "why": why, "intent": intent, "refs": ["manual/templates/market-analysis.md#6"], "over": over}
    if differs: d["differs"] = differs
    return d

def card(x, y, label, value="", icon="cpu", w=520):
    return {"kind": "card", "x": x, "y": y, "icon": icon, "label": label, "value": value, "w": w}

scenes = []
add = scenes.append

# 1 열기 — 숫자
add({"type": "compare", "skin": "dark-doc", "open_reason": "아리스타·시스코 콜 원본 영상을 클라우드에서 못 받음(PC clip-fetch 필요) — 같은 분기 1차 자료 숫자 맞대기로 엶",
 "title": "AI 네트워크 슈퍼사이클 — 연결 사업 하나 vs 회사 전체, 같은 분기",
 "label": "엔비디아: 11/17 실적 콜 크레스 발언(네트워킹 210억 달러 이상, 7/27~10/25) · 시스코: 11/12 실적 발표(매출 185억 달러, 7/26~10/24) · 엔비디아는 한 사업, 시스코는 회사 전체",
 "cols": ["엔비디아 네트워킹", "시스코 전체"],
 "row_h": 150,
 "rows": [{"label": "최근 분기 매출", "a": "210억 달러 이상", "b": "185억 달러"}],
 "beats": [
  {"say": "아리스타의 제이시리 울랄은 이번 실적 발표에서, 업계가 컴퓨트 중심의 수직 스택에서 네트워크 중심의 전체적인 접근으로 옮겨 가고 있다고 말했습니다. 과장인지 숫자로 보겠습니다.", "upto": 0},
  {"say": "엔비디아가 11월 17일 발표한 분기에서 네트워킹 매출은 210억 달러가 넘었습니다. 같은 시기 시스코의 회사 전체 매출은 185억 달러입니다. 그래픽 칩 회사의 연결 사업 하나가, 세계에서 가장 유명한 네트워크 회사의 회사 전체 한 분기보다 큽니다.", "upto": 1, "show_result": True}],
 "decide": dec("ratio", "compare", "열기 = 판돈의 크기를 같은 분기 숫자 둘로. 발언 영상이 없어 숫자가 첫 근거", "연결이 곁가지가 아니라 가장 큰 사업이라는 크기를 먼저 잡는다",
   [{"id": "bignum", "why_not": "숫자 하나로는 '회사 전체보다 크다'가 안 보임"}, {"id": "bite", "why_not": "울랄·로빈스 콜 원본 영상 미확보 — PC clip-fetch 뒤 교체"}])})

# 2 열기 — 질문
add({"type": "motionboard", "title": "오늘의 질문",
 "els": {"q": {"kind": "text", "x": 960, "y": 430, "text": "AI 칩을 잇는 '연결'", "size": 84, "color": "white"},
         "q2": {"kind": "text", "x": 960, "y": 570, "text": "진짜 병목은 무엇이고", "size": 64, "color": "red"},
         "q3": {"kind": "text", "x": 960, "y": 680, "text": "그 길목을 누가 쥐고 있나", "size": 64, "color": "red"}},
 "beats": [{"say": "시스코의 척 로빈스는 지금을 여러 해 이어질 네트워킹 슈퍼사이클의 초입이라고 했습니다. 시청자가 가장 많이 묻는 것은 이겁니다. 칩이 중요하다면서 왜 칩끼리 잇는 선이 돈이 되나. 그리고 UALink, 이더넷, NVLink, 아스테라, 브로드컴, 마벨, 아리스타, 시스코는 누가 무엇을 하는 회사인가.", "do": ["q"]},
  {"say": "오늘의 질문은 하나입니다. AI 칩을 잇는 연결에서 진짜 병목은 무엇이고, 그 길목을 누가 쥐고 있을까요.", "do": ["q2", "q3"], "at": {"q2": "진짜 병목", "q3": "누가 쥐고"}}],
 "cards_only": "영상 전체의 질문 한 줄 — 정리·질문 장면",
 "decide": dec("question", "motionboard", "질문 하나를 말하는 순간 글자로 놓음", "이 영상이 답할 질문을 못 박는다",
   [{"id": "kinetic", "why_not": "큰 글자 연출 금지"}])})

# 장1
add({"type": "chapter", "num": "1", "title": "왜 연결이 병목인가", "icon": "network", "look": "board", "no_bite": "원본 발언 영상 미확보 — 원리 장",
 "beats": [{"say": "먼저 원리부터 보겠습니다."}]})

# 3 원리 — 사람
add({"type": "motionboard", "title": "열 명이 한 보고서를 나눠 쓰면",
 "els": {"p1": {"kind": "person", "x": 330, "y": 640, "name": "쓰는 사람", "role": ""},
         "p2": {"kind": "person", "x": 640, "y": 700, "name": "쓰는 사람", "role": ""},
         "p3": {"kind": "person", "x": 950, "y": 700, "name": "쓰는 사람", "role": ""},
         "p4": {"kind": "person", "x": 1260, "y": 700, "name": "쓰는 사람", "role": ""},
         "p5": {"kind": "person", "x": 1570, "y": 700, "name": "쓰는 사람", "role": ""},
         "a1": {"kind": "arrow", "from": "p1", "to": "p3", "bend": 0.5},
         "a2": {"kind": "arrow", "from": "p2", "to": "p5", "bend": -0.5},
         "a3": {"kind": "arrow", "from": "p3", "to": "p4", "bend": 0.5},
         "a4": {"kind": "arrow", "from": "p5", "to": "p1", "bend": -0.6},
         "t": {"kind": "text", "x": 960, "y": 220, "text": "주고받는 시간 > 일하는 시간", "size": 60, "color": "red"}},
 "beats": [{"say": "AI 모델 하나는 칩 한 개에 들어가지 않습니다. 수십, 수천 개의 칩이 문제를 나눠 풉니다.", "do": ["p1", "p2", "p3", "p4", "p5"]},
  {"say": "그런데 나눠 푼 결과를 매 순간 서로 주고받아야 합니다. 열 명이 한 보고서를 나눠 쓰는데, 초안을 주고받는 시간이 글 쓰는 시간보다 길어지는 상황입니다.", "do": ["a1", "a2", "a3", "a4", "t"], "at": {"a1": "서로 주고받아야", "t": "글 쓰는 시간보다"}}],
 "decide": dec("explain", "motionboard", "원리를 사람과 선으로 — 선이 늘수록 일이 줄어든다", "병목이 '기다림'이라는 직관", [{"id": "checklist", "why_not": "글자판은 원리를 못 보여 줌"}])})

# 4 원리 — 칸
add({"type": "motionboard", "title": "칩은 길이 좁으면 기다리며 논다",
 "els": {"gpu": {"kind": "tiles", "x": 960, "y": 520, "cols": 6, "rows": 3, "cell": 78, "doors": 2, "sides": "we", "label": "GPU 칸 — 데이터를 기다리는 칸", "size": 38}},
 "beats": [{"say": "그래서 칩이 아무리 빨라도, 칩 사이의 길이 좁으면 칩은 데이터를 기다리며 놉니다.", "do": ["gpu", {"jam": "gpu", "n": 14, "color": "red"}], "at": {"gpu": "칩이 아무리"}},
  {"say": "이 기다림이 바로 병목입니다. 엔비디아가 한 랙에 GPU 72개를 하나의 칩처럼 묶는 방식을 앞세우는 이유입니다.", "do": [{"paint": "gpu", "from": 0, "n": 18, "color": "green"}], "at": {"gpu": "이 기다림이"}}],
 "decide": dec("structure", "motionboard", "칸과 문 — 문(연결)이 막히면 칸(계산)이 빈다", "연결이 계산 성능을 정한다", [{"id": "bars", "why_not": "단위가 없음"}])})

# 장2
add({"type": "chapter", "num": "2", "title": "연결에는 길이 세 개 있다", "icon": "route", "look": "board", "no_bite": "원본 발언 영상 미확보 — 구조 장",
 "beats": [{"say": "업계는 이 길을 세 층으로 나눕니다. 이름이 낯서니 뜻부터 말씀드리겠습니다."}]})

# 5 3D
add({"type": "cutaway3d", "set": "dc-rack",
 "label": "개념 재현 · 배선·비례 단순화 · 스케일업/스케일아웃 구분은 업계 통용",
 "titles": {"room": ["데이터센터의 길"], "scaleout": ["스케일아웃 — 랙과 랙 사이, 수천 대 서버"], "open": ["스케일업 — 랙 안 GPU 72개를 한 몸처럼, 초당 200TB/s 이상"]},
 "beats": [{"say": "첫째, 랙 안의 길입니다. 업계는 스케일업이라고 부릅니다. 냉장고만 한 랙 한 대 안에서 GPU 수십 개를, 메모리를 같이 쓰는 한 몸처럼 묶는 길입니다. 가장 빠르고 가장 짧고 가장 비쌉니다. 엔비디아의 NVLink가 대표이고, 최신 세대는 한 랙 72개 GPU를 초당 200테라바이트가 넘는 속도로 잇습니다.",
   "shot": [{"shot": "room"}, {"shot": "open", "at": "랙 안의 길"}]},
  {"say": "둘째, 랙과 랙 사이의 길, 스케일아웃입니다. 수천 대 서버를 하나의 클러스터로 묶습니다. 여기서는 엔비디아가 쥔 전용 방식 인피니밴드와, 누구나 쓰는 개방 표준 이더넷이 맞붙고, 아리스타와 시스코, 브로드컴이 스위치를 팝니다.",
   "shot": [{"shot": "scaleout", "at": "랙과 랙 사이"}]}],
 "decide": dec("structure", "cutaway3d", "랙 안/랙 사이는 공간 구분 — 3D 세트 dc-rack(사용자가 인정한 자산)", "두 길이 어디인지 공간으로 안다",
   [{"id": "motionboard", "why_not": "글자 카드로는 랙 안과 랙 사이가 공간으로 안 보임"}], "11/28·12/03 편과 같은 세트 — 이번엔 두 길의 이름과 주인(회사)을 붙이는 용도")})

# 6 세 길 지도
add({"type": "motionboard", "title": "세 개의 길 — 문제도 주인도 다르다",
 "els": {"c1": card(430, 430, "랙 안 (스케일업)", "문제: 속도", "cpu", 480),
         "c2": card(960, 430, "랙 사이 (스케일아웃)", "문제: 규모", "network", 480),
         "c3": card(1490, 430, "건물 사이 (스케일 어크로스)", "문제: 거리", "building", 480),
         "n1": {"kind": "text", "x": 430, "y": 640, "text": "NVLink · UALink · 이더넷", "size": 44, "color": "white"},
         "n2": {"kind": "text", "x": 960, "y": 640, "text": "인피니밴드 · 이더넷", "size": 44, "color": "white"},
         "n3": {"kind": "text", "x": 1490, "y": 640, "text": "이더넷 · 광 전송", "size": 44, "color": "white"},
         "l": {"kind": "dashed", "pts": [[1200, 430], [1250, 430]]}},
 "beats": [{"say": "셋째, 건물과 건물 사이의 길, 스케일 어크로스입니다. 전력 때문에 한 건물에 칩을 다 넣지 못하게 되자, 여러 데이터센터를 하나의 AI 공장처럼 묶는 길이 생겼습니다. 아리스타는 이 길이 올해 AI 수요의 약 30%라고 했고, 시스코는 자사 칩 Silicon One과 광 부품으로 이 길을 밀고 있습니다.", "do": ["c3", "n3", "l"], "at": {"c3": "셋째", "l": "하나의 AI 공장"}},
  {"say": "세 길은 문제가 다릅니다. 랙 안은 속도, 랙 사이는 규모, 건물 사이는 거리입니다. 그래서 길마다 주인이 다릅니다. 우리 정리입니다.", "do": ["c1", "n1", "c2", "n2"], "at": {"c1": "랙 안은 속도", "c2": "랙 사이는 규모"}}],
 "decide": dec("structure", "motionboard", "세 길을 한 장 지도로 — 이후 회사 이름이 이 지도 위에 올라옴", "머릿속 지도 한 장", [{"id": "checklist", "why_not": "나열이 아니라 위치 관계"}, {"id": "cutaway3d", "why_not": "건물 사이는 3D 세트에 없음"}], "5번은 공간 3D, 여기는 길마다 문제·규격을 얹은 2D 지도")})

# 장3
add({"type": "chapter", "num": "3", "title": "가장 큰 싸움 — 랙 안의 규격", "icon": "swords", "look": "board", "no_bite": "원본 발언 영상 미확보 — 규격 장",
 "beats": [{"say": "세 길 가운데 가장 큰 싸움은 첫 번째, 랙 안입니다."}]})

# 7 세 진영
add({"type": "motionboard", "title": "누구의 말로 칩끼리 말하나", "cards_only": "세 진영과 현재 상태를 한눈에 정리하는 장면 — 여러 항목 한눈에 보기",
 "els": {"nv": card(430, 400, "NVLink", "엔비디아 전용", "cpu", 520),
         "ua": card(960, 400, "UALink", "2.0 규격(4월) · 회원 85곳+", "network", 520),
         "et": card(1490, 400, "이더넷", "브로드컴 SUE · ESUN", "layers", 520),
         "t1": {"kind": "text", "x": 430, "y": 600, "text": "지금 출하되는 건 사실상 이것", "size": 38, "color": "green"},
         "t2": {"kind": "text", "x": 960, "y": 600, "text": "스위치 출하 확인 없음 · 2027", "size": 38, "color": "red"},
         "t3": {"kind": "text", "x": 1490, "y": 600, "text": "랙 사이 기술로 랙 안까지", "size": 38, "color": "white"}},
 "beats": [{"say": "규격을 쥐면 그 안에 들어가는 칩과 스위치를 누가 파는지까지 정해집니다. 진영은 셋입니다. 하나, NVLink는 엔비디아가 만든 전용 규격으로, 지금 랙 규모로 대량 출하되는 건 사실상 이것뿐입니다. 엔비디아는 일부를 NVLink 퓨전이라는 이름으로 다른 회사 칩에도 열고 있지만, 자기 방식 안에서입니다.", "do": ["nv", "t1"], "at": {"nv": "하나", "t1": "대량 출하"}},
  {"say": "둘, UALink는 AMD, 인텔, 구글 같은 회사들이 NVLink에 맞서 만든 개방 규격입니다. 2.0 규격이 올해 4월 나왔고, 회원사는 지난해 이미 85곳을 넘었습니다. 그런데 네이티브 UALink 스위치를 출하했다고 공개 확인한 업체는 없고, 일정은 2027년입니다.", "do": ["ua", "t2"], "at": {"ua": "둘", "t2": "공개 확인한"}},
  {"say": "셋, 이더넷은 브로드컴이 랙 사이에 쓰던 이더넷으로 랙 안까지 잇겠다는 SUE를 밀고 있습니다.", "do": ["et", "t3"], "at": {"et": "셋", "t3": "랙 안까지"}}],
 "decide": dec("explain", "motionboard", "세 진영과 현재 상태를 카드 셋 + 한 줄 상태로, 말하는 순간 하나씩", "누가 어디까지 왔나", [{"id": "versus", "why_not": "대결은 둘이 아니라 셋"}, {"id": "checklist", "why_not": "다음 장면에서 상태표로 씀"}])})

# 8 zoom — 브로드컴 원문
add({"type": "zoomshot", "insight": True,
 "clip": {"src": "src_avgo", "start": 0},
 "label": "원문: 브로드컴 3분기 FY26 보도자료 (2026.09.02) — 혹 탄 CEO · https://www.broadcom.com/company/news/financial-releases/64671",
 "focus": [zoom_focus(BOXES, 0, 1, ko="AI 반도체 매출 167억 달러 (최근 분기)"),
           zoom_focus(BOXES, 1, 2, ko="다음 분기 AI 반도체 매출 전망 217억 달러")],
 "beats": [{"say": "브로드컴이 이 싸움에서 어디에 서 있는지는 숫자가 말해 줍니다.", "hold": "원문 화면이 처음 놓이는 도입 문장"},
  {"say": "최근 분기 브로드컴의 AI 반도체 매출은 167억 달러로, 1년 사이 세 배 넘게 컸습니다.", "hold": "카메라가 원문 숫자로 다가가는 박자(확대가 화면 변화)"},
  {"say": "다음 분기는 217억 달러를 전망합니다.", "hold": "카메라가 다음 숫자로 옮겨 가는 박자"},
  {"say": "이 가운데 칩을 잇는 네트워크 장비가 상당 부분이고, 이더넷이 이기면 가장 직접 수혜를 보는 쪽이 브로드컴입니다.", "hold": "원문을 읽은 뒤 의미를 말하는 마무리 문장"}],
 "decide": dec("said", "zoomshot", "브로드컴의 위치를 CEO 발언이 담긴 보도자료 원문으로", "'정말 그렇게 발표했나'", [{"id": "quote", "why_not": "원문 화면이 있어 카드로 옮기지 않음"}])})

# 9 이더넷 진영 상세
add({"type": "checklist", "title": "이더넷 진영은 어디까지 왔나", "skin": "dark-doc", "x": 150, "text_w": 1150,
 "label": "브로드컴 Tomahawk Ultra: The Register 2025-07-15 · ESUN: OCP 2025-10 · 아리스타: 3분기 콜(2026-11-03) 보도 · AMD Helios: AMD 발표(2026) · 팩트체크 factcheck.md",
 "rows": [
  {"label": "브로드컴 Tomahawk Ultra — 51.2Tbps, 지연 250나노초대, 9월 분기 배치 시작", "state": "ok", "t": "Tomahawk"},
  {"label": "AMD Helios — UALink를 이더넷 위에 실어 72 GPU, 3분기 말 출하 시작", "state": "ok", "t": "Helios"},
  {"label": "ESUN — 지난해 10월 출범, 아리스타 랙 제품은 시범 2027·양산 2028", "state": "warn", "t": "ESUN"},
  {"label": "네이티브 UALink 스위치 — 출하 확인 없음, 2027", "state": "warn", "t": "네이티브"}],
 "no_pics": "시간표가 아니라 상태 확인 — 줄마다 출하·시범·약속을 색으로 나눔",
 "beats": [{"say": "이더넷 쪽 첫 출하는 막 시작됐습니다. 브로드컴의 스위치 Tomahawk Ultra는 51.2테라비트, 지연 250나노초대이고, 올해 9월 분기부터 배치되기 시작했습니다. 한 기술 매체는 엔비디아 72개 GPU 랙과 같은 수의 스위치로 128개까지 이을 수 있다고 계산했습니다.", "upto": 1},
  {"say": "브로드컴의 스위치 담당자는 지난해 7월 UALink는 자리를 잡지 못할 것이라고 했습니다. 랙 사이도 이더넷, 랙 안도 이더넷이면 시스템 전체를 한 기술로 만들 수 있다는 논리입니다. 중간 절충안도 나왔습니다. AMD의 Helios 랙은 UALink 규격을 이더넷 위에 실어 브로드컴 스위치로 72개 GPU를 잇습니다. 두 진영의 경계가 흐려지고 있다는 뜻입니다.", "upto": 2},
  {"say": "여기에 지난해 가을 메타와 마이크로소프트가 이끌고 브로드컴과 엔비디아까지 이름을 올린 ESUN이 겹칩니다. 아리스타는 ESUN 기반 랙 이더넷 제품을 2027년 시범, 2028년 양산으로 잡았습니다. 울랄은 독점 UALink나 NVLink를 보던 데서, 당연히 ESUN이 될 것이라고 말했습니다.", "upto": 3},
  {"say": "반면 네이티브 UALink 스위치는 아직 출하 확인이 없고 일정은 2027년입니다.", "upto": 4}],
 "decide": dec("compare", "checklist", "여러 진영의 '지금 상태'를 한 줄씩 — 대본 순서에 맞춰 하나씩", "이더넷 진영이 출하 vs 약속 중 어디까지인지", [{"id": "bars", "why_not": "상태는 숫자가 아님"}], "숫자 비교가 아니라 출하·시범·약속 상태를 줄마다 하나씩 — 대본 순서대로 읽는 목록")})

# 장4
add({"type": "chapter", "num": "4", "title": "신호를 지키는 부품", "icon": "cable", "look": "board", "no_bite": "원본 발언 영상 미확보 — 부품 장",
 "beats": [{"say": "규격이 무엇이든 해결해야 하는 문제가 하나 더 있습니다."}]})

# 10 신호 감쇠
add({"type": "motionboard", "title": "전기 신호는 길고 빠를수록 흐려진다",
 "els": {"src": card(300, 430, "보내는 칩", "또렷한 신호", "cpu", 380),
         "re": card(960, 430, "리타이머", "신호를 다시 또렷하게", "repeat", 420),
         "dst": card(1620, 430, "받는 칩", "읽을 수 있음", "cpu", 380),
         "s1": {"kind": "brush", "pts": [[120, 700], [480, 700]], "width": 22},
         "s2": {"kind": "brush", "pts": [[915, 700], [1005, 700]], "width": 22},
         "s3": {"kind": "brush", "pts": [[1440, 700], [1800, 700]], "width": 22},
         "w1": {"kind": "arrow", "from": "src", "to": "re", "label": "흐려짐", "color": "red"},
         "w2": {"kind": "arrow", "from": "re", "to": "dst", "label": "다시 또렷", "color": "green"}},
 "beats": [{"say": "전기 신호는 선이 길고 빠를수록 흐려집니다.", "do": ["src", "s1", "w1", "s2"], "at": {"s2": "흐려집니다"}},
  {"say": "그래서 신호를 되살리고 더 멀리 보내는 부품이 따로 팔립니다.", "do": ["dst"], "at": {"dst": "되살리고"}},
  {"say": "구리선이 한계에 닿으면 신호를 다시 또렷하게 만들어 주는 칩, 리타이머를 중간에 넣습니다.", "do": ["re", "w2", "s3"], "at": {"re": "리타이머", "s3": "또렷하게"}}],
 "decide": dec("explain", "motionboard", "신호 굵기(막대)가 줄었다가 리타이머에서 되살아나는 흐름", "리타이머가 무엇을 하는지", [{"id": "kb", "why_not": "용어 카드는 글"}])})

# 11 구리 vs 광 3D
add({"type": "cutaway3d", "set": "dc-rack", "label": "개념 재현 · 배선·비례 단순화",
 "titles": {"copper": ["랙 안 GPU 사이 — 지금은 대부분 구리"], "optic": ["랙 사이 — 광모듈과 광섬유"], "future": ["랙 안까지 광이 들어온다면 (기업 전망)"]},
 "beats": [{"say": "가장 가까운 곳은 구리선입니다. 싸고 전기를 덜 먹습니다. 브로드컴은 랙 안의 짧은 구간은 2028년까지 구리가 주류일 거라고 예측합니다.", "shot": [{"shot": "copper", "at": "구리선"}]},
  {"say": "구리가 한계에 닿으면 빛으로 갑니다. 랙과 랙 사이는 이미 광모듈과 광섬유로 잇습니다.", "shot": [{"shot": "optic", "at": "빛"}]},
  {"say": "다음은 이 빛이 랙 안까지 들어오는 그림입니다. 스위치 칩 바로 옆에 광 부품을 붙이는 CPO 방식으로, 엔비디아는 올해 이더넷 스위치를 양산 단계에 올렸다고 밝혔고, 브로드컴도 소량 출하를 시작했다는 보도가 있습니다.", "shot": [{"shot": "future", "at": "랙 안까지"}]}],
 "decide": dec("structure", "cutaway3d", "구리에서 광으로 넘어가는 자리를 공간으로", "구리·광이 어디서 갈리는지", [{"id": "motionboard", "why_not": "자리 구분은 그림이 빠름"}], "5번은 길의 이름, 여기는 구리→광 전환")})

# 12 회사 — 아스테라·크레도
add({"type": "compare", "skin": "dark-doc", "title": "신호를 살리는 회사 둘 — 최근 분기",
 "label": "아스테라랩스 3분기 실적(2026.09.30 마감, 11월 발표) · 크레도 2분기 FY27(2026.12.01 발표) · 크레도 AEC 100만 개·xAI는 2차 보도(회사 원문 미확인)",
 "cols": ["아스테라랩스", "크레도"],
 "row_h": 170,
 "rows": [{"label": "무엇을 팔나", "a": "연결 칩", "b": "신호 재생 케이블"},
          {"label": "최근 분기 매출", "a": "5.8억 달러", "b": "5.4억 달러"},
          {"label": "1년 전보다", "a": "+154%", "b": "+102%"}],
 "beats": [{"say": "신호 재생 칩이 대표 상품인 회사가 아스테라랩스입니다. 칩과 칩 사이를 잇는 스위치, 신호를 되살리는 리타이머, 메모리를 잇는 칩을 팝니다. 이번 분기 매출이 5억 8천만 달러로 1년 새 2.5배가 넘게 늘었습니다.", "upto": 1},
  {"say": "선 자체에 신호 재생 기능을 넣은 활성 구리 케이블을 파는 크레도는 매출이 두 배로 늘었고, 한 분기에 케이블 약 100만 개를 출하했다는 보도가 있습니다.", "upto": 2},
  {"say": "다만 두 회사 모두 소수 고객에 쏠려 있습니다. 크레도는 매출의 절반 정도가 한 고객이고, 그 고객이 xAI라는 보도가 있습니다. 아스테라는 가속기 한 개당 스위치와 신호 부품을 합쳐 1,000달러가 넘는 경우도 있다고 하지만, 모든 제품의 평균은 아닙니다.", "upto": 3, "show_result": True}],
 "decide": dec("compare", "compare", "같은 역할(신호를 살림)의 두 회사를 같은 항목으로", "비슷해 보이는 두 회사가 무엇이 다른지", [{"id": "checklist", "why_not": "두 회사 × 세 항목은 표"}], "9번 목록과 달리 두 회사를 같은 항목으로 맞대는 표 — 상태가 아니라 규모·성격 비교")})

# 13 광
add({"type": "bars", "skin": "dark-doc", "title": "광에 걸린 돈 (마벨–루멘텀 합병 1,150억 달러·11월 발표는 막대로 그리지 않음)", "unit": "억 달러", "emph": 0,
 "label": "마벨 3분기 FY27(2026.12.01): 랙 안 광 연결 매출 2028 회계연도 말까지 연 10억 달러 런레이트 초과(회사 전망·실적 아님) · 엔비디아 뉴스룸 2026.03.02: 루멘텀·코히런트에 각 20억 달러 투자 · 마벨–루멘텀 합병 발표 2026.11.02(전액 주식, 기업가치 약 1,150억 달러)",
 "items": [{"label": "마벨 랙 안 광 매출 목표 (연, 2028 회계연도 말)", "value": 10, "text": "10억 이상 (목표)", "t": "10억 달러"},
           {"label": "엔비디아 → 루멘텀 투자 (2026.03)", "value": 20, "text": "20억 (투자)", "t": "루멘텀과"},
           {"label": "엔비디아 → 코히런트 투자 (2026.03)", "value": 20, "text": "20억 (투자)", "t": "코히런트"}],
 "beats": [{"say": "구리를 넘어서면 빛입니다."},
  {"say": "마벨은 랙 안 광 연결 매출이 2028 회계연도 말까지 연 10억 달러 규모를 넘을 거라고 했습니다."},
  {"say": "실적이 아니라 회사가 제시한 목표입니다.", "hold": "앞 막대가 목표라는 단서를 말로 못 박는 한 문장"},
  {"say": "광 부품의 핵심인 레이저는 루멘텀과 코히런트가 만듭니다."},
  {"say": "엔비디아는 올해 3월 두 회사에 각각 20억 달러를 투자하고 수십억 달러어치를 사겠다고 약속했습니다."},
  {"say": "11월에는 마벨이 루멘텀을 전액 주식 교환으로 인수하겠다고 발표했고, 기업가치는 약 1,150억 달러입니다.", "hold": "막대로 그릴 수 없는 합병 규모 — 라벨에 출처를 두고 말로만"}],
 "decide": dec("ratio", "bars", "같은 단위(억 달러) 세 값 — 목표와 투자를 크기로, 목표임을 라벨로", "광에 걸린 돈의 크기", [{"id": "bignum", "why_not": "목표/투자 구분이 안 됨"}], "1번은 같은 분기 둘을 맞대는 표, 여기는 같은 단위 세 값의 크기 — 비교 대상이 회사가 아니라 돈의 성격(목표·투자)")})

# 장5
add({"type": "chapter", "num": "5", "title": "회사 지도 — 누가 무엇을 하나", "icon": "map", "look": "board", "no_bite": "원본 발언 영상 미확보 — 지도 장",
 "beats": [{"say": "이제 시청자가 물은 질문에 직접 답하겠습니다. 시스코, 맞습니다. 다만 역할이 다릅니다."}]})

# 14 지도 위 회사
add({"type": "motionboard", "title": "세 길 위의 회사들", "cards_only": "회사 여덟 곳의 위치·역할을 지도 위에 한눈에 정리하는 장면",
 "els": {"nv": card(270, 330, "엔비디아", "칩+연결", "cpu", 370),
         "av": card(690, 330, "브로드컴", "이더넷 칩", "cpu", 370),
         "mv": card(1110, 330, "마벨", "맞춤·광 칩", "cpu", 370),
         "as": card(1530, 330, "아스테라", "연결 칩", "cpu", 370),
         "ar": card(270, 700, "아리스타", "AI 35억→70억", "network", 370),
         "ci": card(690, 700, "시스코", "장비+칩+광", "network", 370),
         "cr": card(1110, 700, "크레도", "신호 케이블", "cable", 370),
         "lu": card(1530, 700, "루멘텀·코히런트", "레이저", "zap", 370)},
 "beats": [{"say": "엔비디아는 칩과 연결을 한꺼번에 팝니다. 랙 안 NVLink, 랙 사이 인피니밴드와 이더넷 모두입니다. 이 연결 사업이 한 분기 210억 달러가 넘습니다.", "do": ["nv"], "at": {"nv": "엔비디아"}},
  {"say": "브로드컴은 이더넷 스위치 칩의 최강자이면서 구글 등의 맞춤 AI 칩을 만듭니다. 마벨은 맞춤 칩과 광 연결 칩을 만들고, 랙 안 광으로 넘어가는 길목을 노립니다. 아스테라랩스는 칩과 칩 사이의 스위치와 신호 칩을 파는 연결 전문 칩 회사입니다.", "do": ["av", "mv", "as"], "at": {"av": "브로드컴", "mv": "마벨", "as": "아스테라랩스"}},
  {"say": "아리스타는 칩이 아니라 완성된 스위치와 소프트웨어를 파는 장비 회사입니다. AI 네트워킹 매출이 올해 약 35억 달러에서 내년 약 70억 달러로 두 배가 될 거라고 했습니다.", "do": ["ar"], "at": {"ar": "아리스타"}},
  {"say": "시스코는 오래된 네트워크 장비 회사지만, 자체 칩 Silicon One과 광으로 건물 사이 길과 하이퍼스케일러 AI 시장에 들어왔습니다. 올해 이 부문 매출 전망을 90억 달러로 올렸습니다.", "do": ["ci"], "at": {"ci": "시스코"}},
  {"say": "크레도는 케이블에 신호 재생을 넣은 회사이고, 루멘텀과 코히런트는 광 부품의 핵심인 레이저를 만듭니다. 공통점은 하나입니다. 모두 칩의 계산이 아니라 칩 사이의 이동에서 돈을 번다는 점입니다.", "do": ["cr", "lu"], "at": {"cr": "크레도", "lu": "루멘텀"}}],
 "decide": dec("structure", "motionboard", "세 길 지도 위에 회사를 하나씩 올림 — 위치가 곧 역할 설명", "누가 어느 길목인가", [{"id": "checklist", "why_not": "8줄 나열은 인지부하, 위치가 안 보임"}], "6번 지도에 회사를 얹는 마무리 장면")})

# 15 최신 숫자 비교
add({"type": "compare", "skin": "dark-doc", "title": "장비 회사 셋 — 최근 분기와 전망",
 "label": "아리스타 3분기(2026.11.03) · 시스코 1분기 FY27(2026.11.12) · 마벨 3분기 FY27(2026.12.01) — 각사 실적 발표·보도 · 회계 기간이 서로 다름",
 "cols": ["아리스타", "시스코", "마벨"],
 "row_h": 170,
 "rows": [{"label": "최근 분기 매출", "a": "36.6억 달러", "b": "185.2억 달러", "c": "31.6억 달러"},
          {"label": "1년 전보다", "a": "+58.5%", "b": "+24%", "c": "+52%"},
          {"label": "전망", "a": "내년 AI 70억", "b": "AI 올해 90억", "c": "내년 220억+"}],
 "beats": [{"say": "세 회사의 최근 분기를 나란히 보겠습니다. 아리스타는 36억 6천만 달러로 58% 늘었고, 시스코는 185억 달러로 24% 늘었으며, 마벨은 31억 6천만 달러로 52% 늘었습니다.", "upto": 2},
  {"say": "AI 관련 전망은 모두 올려 잡았습니다. 아리스타는 AI 네트워킹을 내년 두 배로, 시스코는 하이퍼스케일러 AI 매출 전망을 90억 달러로, 마벨은 다음 회계연도 매출을 220억 달러 이상으로 봅니다. 회계 기간이 서로 달라 단순 비교는 어렵습니다.", "upto": 3, "show_result": True}],
 "decide": dec("compare", "compare", "회사 셋을 같은 항목으로 — 숫자 비교는 표", "세 회사가 모두 연결에서 올려 잡았다는 공통점", [{"id": "bars", "why_not": "단위가 섞임(매출·전망)"}], "9·12번과 달리 회사 3 × 3항목")})

# 장6
add({"type": "chapter", "num": "6", "title": "이더넷의 약속은 대부분 '내년 이후'", "icon": "calendar", "look": "board", "no_bite": "원본 발언 영상 미확보 — 뒤집기 장",
 "beats": [{"say": "여기까지 들으면 이더넷 진영이 이긴 것처럼 들릴 수 있습니다."}]})

# 16 시간 축
add({"type": "motionboard", "title": "누가 언제 출하하나",
 "els": {"l1": {"kind": "text", "x": 330, "y": 300, "text": "NVLink", "size": 48, "color": "white"},
         "b1": {"kind": "brush", "pts": [[500, 300], [1600, 300]], "width": 22},
         "l2": {"kind": "text", "x": 330, "y": 460, "text": "AMD Helios · Tomahawk Ultra", "size": 40, "color": "white"},
         "b2": {"kind": "brush", "pts": [[860, 460], [1600, 460]], "width": 22},
         "l3": {"kind": "text", "x": 330, "y": 620, "text": "네이티브 UALink 스위치", "size": 44, "color": "white"},
         "b3": {"kind": "dashed", "pts": [[1310, 620], [1690, 620]]},
         "l4": {"kind": "text", "x": 330, "y": 780, "text": "아리스타 ESUN 랙", "size": 44, "color": "white"},
         "b4": {"kind": "dashed", "pts": [[1510, 780], [1790, 780]]},
         "yr": {"kind": "text", "x": 1050, "y": 900, "text": "지금 → 2027 → 2028 (개념 배치)", "size": 34, "color": "gray"}},
 "beats": [{"say": "그런데 확인된 사실 하나가 그림을 흔듭니다. 지금 랙 규모로 대량 출하되는 랙 안 규격은 NVLink 하나입니다.", "do": ["l1", "b1", "yr"], "at": {"b1": "NVLink 하나"}},
  {"say": "AMD Helios와 브로드컴 Tomahawk Ultra처럼 이더넷 쪽 첫 출하는 막 시작됐지만 규모는 내년부터입니다.", "do": ["l2", "b2"], "at": {"b2": "막 시작됐지만"}},
  {"say": "네이티브 UALink 스위치는 2027년, 아리스타의 ESUN 제품은 시범 2027년, 양산 2028년입니다.", "do": ["l3", "b3", "l4", "b4"], "at": {"b3": "2027년", "b4": "양산"}}],
 "decide": dec("compare", "motionboard", "시간 순서는 길이로 — 이미 나온 것과 약속을 막대 vs 점선으로", "이더넷 진영의 약속은 아직 점선이라는 것", [{"id": "bars", "why_not": "값이 아니라 시점 배치"}], "표·목록이 아니라 시간 위의 막대(출하됨)와 점선(약속) — 시점 배치를 모양으로")})

# 17 versus
add({"type": "versus", "insight": True, "title": "갈리는 고리 — 이더넷은 언제 NVLink 수준이 되나",
 "label": "이더넷 진영: 아리스타 울랄 3분기 콜(2026.11.03) 보도 · 분석: The Next Platform 2026.08.31 · 의견이며 사실이 아닙니다",
 "even": True,
 "left": {"value": "당연히 ESUN이 될 것", "label": "제이시리 울랄 · 아리스타 CEO (이더넷 진영)", "icon": "network"},
 "right": {"value": "점유율 하락은 몇 퍼센트포인트", "label": "Next Platform 분석 (2027년까지)", "icon": "cpu"},
 "beats": [{"say": "이것을 어떻게 읽느냐에서 두 시각이 갈립니다. 이더넷 진영은 속도와 지연을 곧 따라잡고, 개방 규격이 가격을 끌어내리고, 고객은 엔비디아 한 곳에 묶이기 싫어한다고 봅니다. 울랄은 당연히 ESUN이 될 것이라고 했습니다."},
  {"question": "갈리는 고리 — 이더넷은 언제 NVLink 수준의 물량과 안정성을 내나", "say": "반대쪽 분석은 이더넷과 개방 규격이 시간이 갈수록 NVLink의 우위를 깎겠지만, 2027년까지 엔비디아 점유율 하락은 몇 퍼센트포인트에 그칠 거라고 봅니다. 갈리는 곳은 하나입니다. 이더넷이 NVLink 수준의 지연과 안정성을 언제 실제 물량으로 내느냐입니다."},
  {"say": "울랄은 이더넷 장비를 파는 회사의 대표이고, 분석가는 시장 점유율을 추정하는 사람입니다. 그래서 누가 맞는지는 말이 아니라 출하 숫자로 봐야 합니다."}],
 "decide": dec("compare", "versus", "같은 대상(랙 안 규격)에 대한 반대 결론 둘 — 이해관계 함께", "'언제'가 갈리는 고리", [{"id": "motionboard", "why_not": "두 결론을 같은 무게로 놓는 틀이 versus"}], "비교 항목이 아니라 같은 질문에 반대 결론 둘을 같은 무게로 — 결의 의견 정리")})

# 장7
add({"type": "chapter", "num": "7", "title": "그래서 처음 질문에", "icon": "flag", "look": "board", "no_bite": "원본 발언 영상 미확보 — 닫기 장",
 "beats": [{"say": "처음 질문으로 돌아갑니다."}]})

# 18 닫기 — 신호
add({"type": "checklist", "title": "답을 먼저 알려 줄 신호", "skin": "dark-doc", "x": 150, "text_w": 1150,
 "label": "우리 해석(가설) · 출처: 위 장면들의 1차 자료 · 투자 권유가 아닙니다",
 "rows": [
  {"label": "UALink 네이티브 스위치가 실제로 출하되는가 (2027)", "state": "warn", "t": "UALink"},
  {"label": "아리스타 ESUN 랙 제품 시범이 2027년에 시작되는가", "state": "warn", "t": "ESUN"},
  {"label": "CPO 광 스위치가 시범을 넘어 물량이 되는가", "state": "warn", "t": "CPO"}],
 "no_pics": "미래 신호 셋 — 날짜가 아직 없는 확인 항목",
 "beats": [{"say": "병목은 칩 한 개가 다른 칩과 얼마나 빨리, 얼마나 멀리, 얼마나 적은 전기로 말할 수 있느냐입니다. 그중 가장 중요한 목은 랙 안의 규격입니다. 지금은 엔비디아의 NVLink가 쥐고 있고, 이더넷 진영은 2027~2028년 안에 그것을 증명해야 합니다. 규격 싸움과 별개로, 신호를 살리는 부품과 광은 어느 쪽이 이겨도 필요합니다. 이것은 우리 해석입니다.", "upto": 0},
  {"say": "답을 먼저 알려 줄 신호는 세 가지입니다. 첫째, 네이티브 UALink 스위치가 실제로 출하되는지.", "upto": 1},
  {"say": "둘째, 아리스타의 ESUN 시범이 2027년에 시작되는지.", "upto": 2},
  {"say": "셋째, CPO 광 스위치가 시범을 넘어 물량이 되는지입니다. 이 영상은 투자 판단을 권하지 않으며, 숫자는 올리는 날짜 기준입니다.", "upto": 3}],
 "decide": dec("conclusion", "checklist", "닫기의 볼 신호 셋을 줄마다 하나씩", "다음에 무엇을 보면 되나", [{"id": "bars", "why_not": "숫자가 아님"}])})

# 19 outro
add({"type": "outro", "title": "AI 의 성능은 칩이 아니라 '연결'이 정한다 — 가장 중요한 목은 랙 안의 규격 (해석)", "sub": "출처는 설명란에 · 투자 권유가 아닙니다", "dark": True,
 "beats": [{"say": "처음 질문으로 돌아가 보겠습니다. 연결의 진짜 병목은 무엇이고 누가 쥐고 있나. 지금 숫자로 세운 가설은, 가장 중요한 목은 랙 안의 규격이고 지금은 NVLink가 쥐고 있으며 이더넷 진영은 내년과 내후년에 증명해야 한다는 것입니다."}]})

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
        # do 항목을 앵커가 있는 문장으로
        for d in dos:
            key = d if isinstance(d, str) else (next(iter(d.values()), "") if isinstance(d, dict) else "")
            w = at.get(key, "")
            j = b["say"].find(w) if w else 0
            j = max(j, 0)
            k = next((n for n, (a0, z0) in enumerate(pos) if a0 <= j < z0 + 1), 0)
            new[k].setdefault("do", []).append(d)
            if w: new[k].setdefault("at", {})[key] = w
        for key in ("upto", "shot", "question", "t"):
            if key in b:
                new[0][key] = b[key]
        if b.get("show_result"):
            new[-1]["show_result"] = True
        if "upto" in b:      # 다음 문장도 같은 줄이면 그 줄을 읽는 중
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

doc = {
 "asof": "2026년 12월 9일", "opinion_tag": False,
 "title": "AI 칩의 진짜 병목은 '연결' — 엔비디아·브로드컴·마벨·아리스타·시스코·아스테라는 누가 무엇을 하나",
 "brand": "market", "zoom": "off",
 "core_message": "AI 성능은 칩 개수가 아니라 칩끼리 얼마나 빨리 잇느냐가 정하고, 연결은 랙 안·랙 사이·건물 사이 세 길로 나뉘며 길마다 주인이 다르다. 가장 큰 싸움은 랙 안의 규격(NVLink 대 UALink·이더넷)이고, 지금 대량 출하되는 것은 NVLink 뿐이며 이더넷 진영의 약속은 대부분 2027~2028년이다. 신호를 살리는 부품·광은 어느 쪽이 이겨도 필요하다(해석).",
 "question": "AI 칩을 잇는 연결에서 진짜 병목은 무엇이고, 그 길목을 누가 쥐고 있나?",
 "logic": ["열기: 엔비디아 네트워킹 한 분기가 시스코 전체보다 크다 → 질문",
           "1) 원리: 나눠 푼 결과를 주고받는 시간이 병목", "2) 길 셋: 랙 안·랙 사이·건물 사이",
           "3) 랙 안 규격 싸움: NVLink·UALink·이더넷(브로드컴 SUE·ESUN)", "4) 신호 부품: 구리·리타이머·광(CPO)",
           "5) 회사 지도", "뒤집기: 이더넷의 약속은 대부분 내년 이후 → 두 시각이 '언제'에서 갈림", "닫기: 조건부 답 + 볼 신호 셋"],
 "compare_to": [{"value": "엔비디아 네트워킹 210억 달러 이상 (한 분기)", "to": "시스코 회사 전체 185억 달러 (한 분기)"},
                {"value": "아리스타 AI 네트워킹 올해 약 35억 달러", "to": "내년 약 70억 달러 (회사 전망)"}],
 "analogies": [{"a": "열 명이 보고서를 나눠 쓰며 초안을 주고받는 시간", "b": "GPU 들이 서로 결과를 주고받는 연결 시간"},
               {"a": "흐려진 말을 다시 또렷하게 전하는 중계자", "b": "리타이머"}],
 "past_cases": [{"case": "인피니밴드 대 이더넷 — 엔비디아 전용 클러스터 연결과 개방 표준의 오랜 경쟁", "lesson": "개방 표준은 시간이 걸려도 규모를 얻는 경향이 있으나 시점은 불확실(가설)"}],
 "glossary": [
  {"term": "스케일업 (랙 안)", "plain": "랙 한 대 안에서 GPU 여러 개를 하나처럼 묶는 연결"},
  {"term": "스케일아웃 (랙 사이)", "plain": "서버·랙 여러 대를 하나의 클러스터로 잇는 연결"},
  {"term": "스케일 어크로스 (건물 사이)", "plain": "여러 데이터센터를 하나의 AI 공장처럼 잇는 연결"},
  {"term": "NVLink", "plain": "엔비디아가 만든 GPU 끼리 잇는 전용 고속 연결"},
  {"term": "UALink", "plain": "AMD·구글 등이 만든 개방형 GPU 연결 규격"},
  {"term": "이더넷", "plain": "누구나 쓰는 개방형 네트워크 규격"},
  {"term": "리타이머", "plain": "약해진 신호를 다시 또렷하게 만드는 칩"},
  {"term": "CPO", "plain": "광 부품을 스위치 칩 바로 옆에 붙이는 방식"}],
 "package": {
 "title_why": ["숫자 대비형: 연결 사업 하나가 회사 전체보다 크다 + 질문 (열기와 같은 말)", "역할 지도형: 회사 5곳 이름 + 무엇을 하나 (사용자 원 질문)", "갈리는 고리형: 랙 안 규격 — 지금 NVLink, 이더넷은 내년 이후"],
 "thumb_test": ["A", "B", "C"], "thumb_pick": "A", "thumb_pick_why": "열기의 숫자 대비와 같은 말 — 사용자가 비공개본을 보고 고름",
 "thumbnails": [
  {"id": "A", "name": "숫자 대비 — 엔비디아 네트워킹 vs 시스코 전체", "layout": "versus", "theme": "dark",
   "left": {"value": "210억$", "label": "엔비디아 네트워킹"}, "right": {"value": "185억$", "label": "시스코 전체"},
   "headline": "AI 연결, 누가 쥐었나", "hl": ["누가"], "marks": [], "why": ["열기 숫자 대비 + 질문"]},
  {"id": "B", "name": "규격 — 지금 NVLink vs 이더넷 내년 이후", "layout": "versus", "theme": "dark",
   "left": {"value": "지금", "label": "NVLink 출하"}, "right": {"value": "2027~28", "label": "이더넷 본격"},
   "headline": "랙 안 규격, 누가 이기나", "hl": ["누가"], "marks": [], "why": ["뒤집기 사실 한 줄"]},
  {"id": "C", "name": "AI 네트워킹 두 배 — 아리스타", "layout": "versus", "theme": "dark",
   "left": {"value": "35억$", "label": "아리스타 올해"}, "right": {"value": "70억$", "label": "내년 전망"},
   "headline": "칩이 아니라 연결이 돈이다?", "hl": ["연결"], "marks": [], "why": ["회사 전망 숫자 + 질문"]}],
"title": "AI 칩의 진짜 병목은 '연결' — 엔비디아·브로드컴·마벨·아리스타·시스코는 누가 무엇을 하나",
             "title_options": ["AI 칩의 진짜 병목은 '연결' — 엔비디아·브로드컴·마벨·아리스타·시스코는 누가 무엇을 하나",
                               "엔비디아 네트워킹 한 분기 210억 달러, 시스코 전체보다 크다 — NVLink·UALink·이더넷 전쟁",
                               "랙 안 규격을 누가 쥐나 — NVLink 대 UALink·이더넷, 그 옆에서 크는 아스테라·크레도"],
             "tags": ["AI 네트워킹", "NVLink", "UALink", "이더넷", "브로드컴", "마벨", "아리스타", "시스코", "아스테라랩스", "크레도", "CPO", "AI 반도체", "미국 주식"]},
 "footage": {"src_avgo": {"file": "src_avgo.mp4", "url": "https://www.broadcom.com/company/news/financial-releases/64671", "who": "브로드컴", "rights": "official", "credit": "Broadcom Inc. 보도자료 (2026-09-02)", "date": "2026-09-02"}},
 "direction": {"pick": "hybrid-causal — 산업 지도형: 숫자로 열고, 길 셋 지도 위에 규격·부품·회사를 쌓고, 확인된 사실 하나로 뒤집은 뒤 조건부로 닫는다",
               "over": [{"id": "docu", "why_not": "역사 사건용 — 살아 있는 산업 구조"}, {"id": "news-desk", "why_not": "한 소식 한 장은 브리핑용"}, {"id": "moneycrew", "why_not": "평면 인포그래픽만으로는 공간(3D)·지도를 못 보임"}],
               "vocabulary": ["compare", "motionboard", "cutaway3d", "zoomshot", "checklist", "versus", "bars", "chapter", "outro"],
               "refs": ["manual/templates/market-analysis.md"],
               "why": "질문이 '누가 무엇을 하나'라 구조(길 셋)와 위치(회사 지도)가 설명의 뼈대",
               "intent": "시청자는 연결의 세 길, 규격 싸움의 현재 상태, 회사별 역할을 한 장 지도로 가져간다"},
 "scenes": scenes}
OUT.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes", len(scenes))
