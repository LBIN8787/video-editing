# DESIGN.md — 화면 디자인 (모든 에이전트 공통)

> **어떤 AI(Claude·Codex·그 밖)가 만들어도 같은 화면이 나오게** 하는 한 장입니다. 무엇을·왜는 `manual/README.md`, 시장 구성은 `manual/templates/market-analysis.md`, 만드는 방법은 `skills/`. 이 문서는 **어떻게 보이나**만 다룹니다.
> 계기(2026-12-05): Codex 가 크리도 편을 고치며 엔진을 거치지 않고 PIL·맑은 고딕·임의 색·자체 three.js HTML 로 완성본 위에 그림을 덧대 — 사용자 "첫장면이 너무 기존 디자인과 다릅니다 codex가 수정한 부분만 유독 그래픽이 괴리감이 느껴져요", "Gpu그래픽 부분도 기존 그래픽이랑 약간 다른거같아요".

## 0. 디자인은 고정 — 선택지는 사용자가 스타일을 바꾸자고 한 때만 (2026-12-09)

사용자: "디자인 선택지 많게 하지말고 일단은 고정해줘 나중에 그 선택지들은 내가 다른 선택지를 고르고 싶을 때 영상스타일 바꾸고 싶을 때만 사용햐" · "왜 자꾸 사건파일 이딴거쓰죠? 장면 넘어갈때마다 사용하는 기본 디자인 있잖아요 그걸로 고정하세요" · "매 영상 다르게 나오는데 썸네일부터 시작해서 영상 전부다 템플릿 디자인 고정시키세여" · "왜 예전영상이나 이상한영상 멋대로 기준삼는데 최신 기준으로 해야할거아냐 내가 통과시킨것만".

- **시장 채널 새 편의 기본값은 잠금**입니다. 고정 틀 = **사용자가 가장 최근에 통과시킨 시장 편**(§5 — 자동으로 정해짐) + 시작 틀 `manual/templates/market-analysis.hybrid.json`: 장면 종류는 기준 편·§3 표 안에서만, 장 표지는 전부 사진(`look: photo` + `bg_src`), 썸네일은 한 사람 사진 + 그 사람의 주장 한 줄(`02_script/make_thumbs.py`).
- 어기면(코르크판 `board`·`chalk`·`dash`·`window`·`tint` 장 표지, `versus`·`board`·`punch`·`trend`·`composite` 썸네일, 표 밖 장면 종류, 시작 틀 안 씀) `check` G5·G6 **MUST 실패 → `hybrid` 렌더·`preflight`·`yt-publish` 가 멈춥니다**(`ytflow/stages/designlock.py`, `python -m ytflow design-lock [프로젝트]`).
- **자료가 없으면 멈춥니다.** 인터뷰 클립·인물 사진이 없어 사진 장 표지·인물 썸네일을 못 채우면 다른 디자인으로 메우지 않고 `REPORT.md`·보고에 '자료 부족: 사용자 PC 에서 clip-fetch 필요'를 남기고 임시 화면을 둡니다(사이트 접근 차단 우회 금지).
- **푸는 법 — 사용자가 스타일을 바꾸고 싶다고 말한 때만**, 그 원문을 적어 `edit.yaml` 에 `design_override: {style: "<고를 선택지>", user_said: "<사용자 원문 한 줄>", date: "YYYY-MM-DD"}`. 셋이 다 있어야 풀리고, 에이전트가 스스로 쓰지 않습니다. 풀려도 `checklist.md`·`preflight.json` 에 '잠금 해제됨 + 원문'이 남습니다. 디자인을 바꾸고 싶다는 에이전트 판단은 `python -m ytflow manual-propose "내용"` 으로 제안만.
- 선택지 코드(`identity.py` 의 board·chalk 등)는 지우지 않고 '잠금 해제 시에만' 쓰입니다.

## 1. 철칙 — 화면은 엔진으로만

1. **영상 화면은 `02_script/hybrid.json` → `python -m ytflow hybrid <프로젝트>` 로만 만듭니다.** 디자인(색·글꼴·자막·배치·움직임)은 전부 엔진 안에 있고, hybrid.json 에는 **무엇을 보여 줄지**만 씁니다.
2. **하지 않는 것:** 프로젝트 폴더에서 PIL(`ImageDraw`·`ImageFont`)로 프레임 그리기, 자체 HTML·three.js·캔버스 장면, ffmpeg `overlay`·`drawtext` 로 완성본 위에 덧대기, 시스템 글꼴(맑은 고딕 등)·새 색 코드 쓰기, 옛 편 `make.py` 의 도우미 함수 복사.
3. **엔진에 없는 그래픽이 필요하면** 프로젝트에 그리지 말고 **엔진에 공용 장면으로 추가**합니다 — 3D 는 `styles/3d-docu-motion/sets.yaml` 에 세트·샷을, 2D 는 `ytflow/stages/` 모듈의 `register()` 로 새 `type` 을. 색은 §2 토큰만 씁니다. 추가한 장면은 `styles/hybrid/scenes/<type>.md` 에 설명 한 장. 한 장면 시안을 사용자에게 먼저 보입니다.
4. **막는 곳:** 엔진이 `final.mp4` 를 만들 때 `05_edit/engine_stamp.json` 을 남기고, `preflight` 의 `engine_render` 가 지금 `final.mp4` 와 다르면 **업로드를 막습니다.** 정말 엔진 밖 편집이 필요했으면 `02_script/design_exceptions.md` 에 무엇을·왜를 적고 사용자에게 알립니다.
5. **고칠 때는 지적받은 장면만** `YTFLOW_ONLY=<번호> python -m ytflow hybrid <프로젝트> --fast` 로 다시 렌더합니다(엔진이 구간을 갈아 끼움). 바탕이 된 판을 `05_edit/revision_log.md` 첫 줄에.

## 2. 디자인 토큰 (시장 채널 — 바꾸지 않는 값)

엔진이 자동으로 적용합니다. **hybrid.json 에 색·글꼴을 쓰지 않습니다.** 아래는 다른 화면(썸네일·채널 그림)을 맞출 때와 검수할 때 대조용입니다.

| 역할 | 값 | 정의된 곳 |
|---|---|---|
| 채널 기본 팩 | `slate` (회청 바탕 `#E3E9EF` · 먹색 글씨 `#16202C` · 주홍 강조 `#C2410C` · 카드 `#F5F8FA` · 흐린 글씨 `#4F5B69` · 형광 `#FDBA74`) | `channels/brands.yaml` identity `market`, `skins/slate/skin.yaml` |
| 설명 무대 (motionboard·afterline·spread·share·mechanism) | **먹색 무채색 어두운 바탕** — 바탕 `#262931`, 글씨 `#ECE8E0`, 빨강 `#E5533F`, 흐림 `#A8ACB3`, 초록 `#62C98A`, 카드는 밝게 `#FFFEFB→#F1EEE6`(글씨 `#1E2330`) | `ytflow/stages/explain.py` (시장이면 `hybrid.py` 가 `theme: dark` 강제) |
| 정리 판 (checklist·bars·compare) | `"skin": "dark-doc"` — 바탕 `#15171D` · 글씨 `#ECE5D5` · 강조 `#E5A43B` · 카드 `#20242D` · 흐림 `#A3A9B5` · 좋음 `#5FB37D` | `skins/dark-doc/skin.yaml` |
| 정리 장면 바탕 | 남색 기운 `rgb(24,38,62)` 30% + 원형 그림자 | `hybrid.py` `SUMMARY_TINT` |
| 원리 장치 (mechanism) | 돈 `#3DDC97` · 주문 `#F2A93B` · 위험 `#FF6B5E` · 회색 `#5C6370` · 글씨 `#E8EEF6` | `ytflow/stages/mechanism.py` |
| 장 표지 사진 듀오톤 | `#0B1626` → `#4C8DE6` | `channels/brands.yaml` |
| 끝 화면 | **흰 카드** `#FBF8F1` 1200×380, -0.8° 기울임, 흐린 배경, 거친 빨간 줄, `sub` 빨강 | `hybrid.py` `s_outro` (시장은 밝은 판 강제) |

**글꼴** (`ytflow/assets/fonts/`, 시장은 `typeset.BRAND_DEFAULT = gothic`): 제목·숫자 **Black Han Sans**, 상자 **NanumGothic ExtraBold**, 이름표·주석 **NanumGothic Bold**. 장면 HTML 의 모든 글꼴 별칭은 이 파일로 다시 묶입니다. 시스템 글꼴은 쓰지 않습니다.

**자막** (`hybrid.subtitles()` + `skin.subtitle_style`): 1920×1080 ASS, NanumGothic 흰 글씨, 불투명 상자(slate 상자 `&H6A1E2A44`, 크기 52), 아래 가운데 `MarginV 48`, 약 24자에서 끊고 낱말 시작에 맞춤. 원본 발언(`bite`)은 영어 원문 + 한글 번역 2단 한 상자.

**이름 자막** (`graphics.lower_bar`): 왼쪽 96·위 770, 강조색 막대 90×6, 이름 50px 흰색, 직함 26px `#EEEEEE`. 방송이 이미 이름을 보이면 `show_lower: false`.
**출처 줄** (`label`): 시장 기본은 화면에 상자 없이 — 출처 상자·구석 꼬리표를 덧붙이지 않습니다. 장 꼬리표는 왼쪽 위 번호 알약.

**고정 연출 값:** `zoom: "off"`(카메라 고정 — 이유가 있을 때만 장면에 적음), 배경음 없음, 반짝 소리·타격음 없음, 큰 글씨 키네틱 없음, 화면 글자 ≠ 자막 문장, 끝은 흰 카드.

## 3. 장면 사전 — 박자가 하는 일로 고른다

hybrid.json 의 `type` 은 아래에서 고릅니다(엔진 `RENDER` 표 + `register()` 모듈). 필드 설명은 `styles/hybrid/scenes/<type>.md`, 실제 예는 §5 의 통과 편.

| 박자가 하는 일 | 쓰는 `type` | 핵심 필드 |
|---|---|---|
| **근거 — 정말 그렇게 말했나** | `bite`(원본 발언, 주장 하나 전체) | `who`·`role`·`label`·`clip{src, lang, cuts[{find, ko}]}`·`show_en`·`insight` |
| 근거 — 글로 남은 원문 | `zoomshot`(원문 화면 확대, 글자에 테두리 + 한글 뜻) | `clip{src}`·`focus[{beat, box[x,y,w,h], label}]` — 코드에서는 `directions.zoom_focus()` |
| 근거 — 실제 화면 | `footage`(영상 + 이름 자막), `chart`(실제 주가 선) | |
| **이해 — 어떻게 작동하나** | `motionboard`(대사의 동사를 연기하는 사물) | `els{이름:{kind: person·card·img·text·arrow·brush·ban·dashed·**tiles**, x, y, w, icon, label, value, color}}` + 박자 `do`·`at{이름:"낱말"}` |
| 이해 — 돈·주문·위험의 흐름 | `mechanism`(loop·tank·timeline·bars·decay·switch·survive) | `kind`·`cues` |
| 이해 — 구조·공간·내부·연결 | **`cutaway3d`**(3D 세트, §4) | `set`·`titles`·`labels`·박자 `shot`·`at` |
| 이해 — 숫자가 얼마만큼인가 | `motionboard` 의 사물을 개수·크기로(아이콘 n개, `brush` 막대), `mechanism` `bars`, `studio3d` `stack` | 숫자는 그림의 이름표(`value`), 말하는 순간 자라거나 늘어남 |
| 이해 — 넓이·둘레·개수·층·몫 (칩·웨이퍼·공장·물량) | `motionboard` 의 **`tiles`**(칸 사물, §3-1) | `cols`·`rows`·`cell`(또는 `cw`·`ch`)·`doors`·`sides`·`round`·`shape`·`fills` + 박자 `doors`·`paint`·`jam`·`bridge` |
| **한눈에 보기 — 여러 항목** | `checklist`(줄은 대본에 맞춰 하나씩, 그림 하나 `pics`), `compare`, `bars`, `versus`(맞서는 두 결론) | 정리 판은 `"skin": "dark-doc"`, 줄마다 `t`(그 낱말을 말할 때 나타남) |
| **마디** | `chapter`(사진 장 표지 `look/bg: photo`, `bg_src` = 그 장 첫 발언 클립), `outro`(`title`·`sub` 만) | |

- **카드는 설명이 아닙니다.** 시청자는 비전공자 — 이해 박자는 그래픽(사물·구조·크기)이 먼저, 카드는 구석의 쉬운 뜻 하나(정보 이해가 목적, 12-07). 카드·글자·화살표만인 `motionboard` 는 `guards` `explain-has-graphic` 이 실패시킵니다(정리·질문 한 줄이면 `cards_only: "이유"`).
- 장면마다 `decide{situation, pick, why, intent, over[{id, why_not}]}` 를 씁니다(`python -m ytflow decide`, G5 MUST). 같은 종류를 다시 쓰면 `differs` 에 '이번엔 왜'.
- 말하는 순간 화면이 바뀌게 — 박자마다 `do`·`at`·`upto`·`shot` 중 하나. 이유 없이 두 문장 넘게 같은 화면이면 `guards` 가 실패시킵니다.
- 위 표에 없는 `type`(`kinetic`·`bignum`·`quote`·`newsdesk`·`noir*`·`story`·`illust` 등)은 다른 채널·옛 실험용입니다. 시장 편에 쓰려면 장면표에 이유를 적고 사용자에게 먼저 보입니다.

### 3-1. 칸 그래픽 `tiles` — '얼마만큼'을 칸으로 (12-07)

2026-12-07 사용자: "이런 부분 그래픽으로 시각화하면 더 잘 이해할 수 있지 않나요? 굳이 카드로 할 이유가 없어 보이네요" — 칩 병목 편 '가로세로 2배 칩 · 넓이 ×4 · 문 ×2' 카드를 칸 그림으로 바꾼 뒤 통과. 숫자·비율을 글자로 적지 말고 **칸의 개수·색·문으로 보이게** 합니다. 엔진 `ytflow/stages/explain.py` (`_tiles_geom`·`_tiles_html`·`s_board`).

**생김새** (어두운 설명 무대 §2 위)
- 몸체: 먹색 판 `#353B47` + 흐린 테두리 `#9DA2AA`, 둥근 모서리. `round: true` 면 둥근 판(웨이퍼)이고 원 밖 칸은 뺍니다. `body: false` 면 몸체 없이 칸만(개수 그림).
- 칸: 기본 금색 `#D9AE57`(계산·물량). 색 이름 `gold`·`blue`(메모리·문 `#7FB7E8`)·`red`(막힘·열 `#E5533F`)·`green`(`#62C98A`)·`navy`·`gray`·`dim`(아직 없음·빈 자리 `#4A505C`)·`white`. `shape: "circle"` 이면 동그라미(장비 대수·연결 범프).
- 문: 바깥 둘레에만 붙는 작은 막대(데이터·열이 드나드는 길). `doors` = 칸 한 변마다 개수, `sides` = 붙일 변(`nswe` 중), `dl`·`dw` = 길이·폭(`dw` 를 칸 폭과 같게 하면 변 전체를 덮는 판 = 트랜지스터 게이트).
- 이름표: 칸 아래 굵은 글씨 한 줄(`label`, 크기 `size`). 숫자의 뜻은 칸이 보여 주고, 이름표에는 이름·짧은 비율만.

**움직임** (박자 `do`, 각 동작에 `t` 로 그 낱말을 말할 때)
- 나타남(`"이름"`): 몸체가 뜨고 칸이 하나씩 차오름 — 개수가 곧 크기.
- `{"doors": 이름, "color": "red"}`: 문이 하나씩 켜짐.
- `{"paint": 이름, "from": i, "n": k, "color": c}`: i 번째부터 k 칸 색이 바뀜 — 수요가 물량을 채움·다른 쪽으로 끌려감·한 대 더·2배씩.
- `{"jam": 이름, "n": 점 개수, "color": c}`: 칸마다 점이 가장 가까운 문으로 몰려 줄을 섬 — 길목·열 갇힘. 비교할 때는 두 사물에 같은 `n` 을 줘서 줄 길이 차이로 보이게.
- `{"bridge": 이름, "to": 이름2, "n": 12}`: 맞붙인 두 사물의 마주 보는 변 사이에 초록 연결선 — 포장·본딩. 먼저 `move` 로 붙입니다.

**쓰는 법**
- 같은 판에서 비교는 같은 크기 칸으로(굵은 선 3×3 vs 가는 선 6×6, 간격 넓음 4×4 vs 1/5 간격 20×20). 확인된 숫자만 칸 수로 옮기고, 비율을 그림으로 지어낼 때는 이름표에 `(그림)` 을 붙입니다.
- 시간 순서·기간은 `brush` 막대(길이 = 기간), 기준선은 `dashed`, 막힘은 `ban`, 흐름은 장면 `flow`(동전) 와 함께 씁니다.
- 실제 쓰임: `projects/20261206-market-deep-chip-bottleneck` 장면 2·4·6·9·12·15·17·20~22·25·26·28·30·32·34·36·40·41·43.

## 4. 3D·모션그래픽

- **GPU·랙·데이터센터 연결**은 `cutaway3d` 의 `dc-rack` 세트를 씁니다(샷: `room`·`scaleout`·`open`·`optic`·`copper`·`scale`·`now`·`future`). 미리보기 `python -m ytflow cutaway3d sheet --set dc-rack`. 실제 쓰임: `projects/20261203-market-deep-copper-to-light` 장면 7·28.
- 글자·이름표만 바꾸려면 `titles`·`labels` 로, **새 샷·새 사물(예: GPU 사이 연결선, 건물 사이 길)이 필요하면 세트에 샷을 더합니다** — `styles/3d-docu-motion/sets/<세트>.html` 의 같은 재질·조명·카메라 문법을 이어 씁니다. 새 세트는 `sets.yaml` 에 등록.
- 카드 아래 작은 3D 창은 `inset3d`(시험), 사물 하나를 강조하는 3D 는 `studio3d`(`stack`·`swap`·`glow`).
- 3D 화면도 §2 의 어두운 무채색 바탕과 같은 강조색 규칙을 따릅니다. 3D 만 따로 밝거나 다른 색이면 괴리가 납니다.

## 5. 기준이 되는 편 (그대로 따라 쓰는 견본)

**고정 기준 = 사용자가 가장 최근 통과시킨 시장 편 — 자동으로 정해집니다**(손으로 적지 않음). `designlock.latest_passed()` 가 `manual/reviews.md` 통과 행 · `proposals/manual/*.md` 의 `kind: review` 통과 · 프로젝트 `state.json` `reviewed` 에서 날짜가 가장 늦은 시장 편을 찾고, 기각된 편은 뺍니다. 지금 값은 `python -m ytflow design-lock` 로 봅니다(2026-12-09 현재 `20261206-market-deep-chip-bottleneck`, 12-08 통과). 아래 표는 그 밖에 장면 사용법을 볼 견본입니다.

| 편 | 왜 견본인가 |
|---|---|
| **자동 기준 편** (`design-lock` 이 알려 줌) | 장면 종류·장 표지 사진·썸네일 방식의 기준. 2026-12-09 기준 chip-bottleneck: bite 11 · motionboard 22 · chapter 5(전부 사진) · zoomshot 2 · checklist · bars · versus · outro, 썸네일 `make_thumbs.py`(한 사람 + 주장) |
| `projects/20261201-market-deep-asic/02_script/hybrid.json` | 통과(12-02). bite 8 · motionboard 10 · chapter 5 · checklist 3(dark-doc) · compare · bars · versus · outro |
| `projects/20261126-market-deep-dc-funding/02_script/hybrid.json` | 통과(v145), 바탕 톤의 기준 편 — zoomshot·motionboard·bars·checklist |
| `projects/20261203-market-deep-copper-to-light/02_script/hybrid.json` | 3D(`cutaway3d`) 쓰는 법 |
| **쓰지 말 것:** `20261130-market-deep-dale-fed-bounce` | 기각 편 |

**새 편은 `manual/templates/market-analysis.hybrid.json`(시작 틀)을 복사해 시작합니다**(안 쓰면 `check` 가 막음 — §0). 장면 종류마다 통과 편의 실제 한 장면이 들어 있습니다 — 필드 모양을 지어내지 말고 이 틀과 견본을 따릅니다.

## 6. 썸네일

엔진 밖(PIL)이 허용되는 유일한 그림입니다. 가장 최근 사용자 통과 편(`design-lock` 이 알려 줌)의 `02_script/make_thumbs.py`(예: `projects/20261201-market-deep-asic/02_script/make_thumbs.py`)를 바탕으로 사진·문구만 바꿉니다.
- 글꼴 **Noto Sans KR Black**, 외곽선 없음, 2층 왼쪽 정렬. 색 금색 `(246,196,38)` · 진홍 `(228,62,52)` · 흰색 `(250,250,250)` · 회색 `(200,202,210)`.
- **한 사람 사진 + 그 사람의 주장 한 줄**(따옴표), 핵심 용어 그대로, 은유 대신 주어 + 주장. 분할·흑백·빨간 띠 쓰지 않음. A/B/C 는 서로 다르게, 앞 편과 다른 사진.

## 7. 렌더 전·뒤 스스로 보기

1. 렌더 전: `python -m ytflow check <프로젝트> --upto G5`, `guards` MUST 0. hybrid.json 에 색 코드·글꼴 이름·`style` 덧대기가 없나.
2. 렌더 뒤: 3초 간격 프레임을 뽑아 **§5 견본 편의 같은 종류 장면과 나란히** 봅니다 — 바탕 톤·글꼴·자막 상자·이름 자막 위치가 같은가. 다르면 엔진을 거치지 않은 것입니다.
3. `python -m ytflow preflight <프로젝트> --looked` — `engine_render` 포함 전부 통과해야 올립니다.

## 8. 다른 에이전트(Codex 등)에게

- 이 저장소의 규칙은 `AGENTS.md` → `manual/README.md` → **이 문서** → `skills/`(Codex 는 `.agents/skills/`, `python scripts/sync_skills.py` 로 맞춤) 순서로 읽습니다.
- LLM 판단은 `llm.backend: codex-cli` 로 바꿔도 **렌더는 같은 엔진**입니다. 엔진 명령이 실패하면 우회 그림을 만들지 말고 오류를 고치거나 사용자에게 알립니다.
- 디자인을 바꾸자는 판단이 들면 바꾸지 말고 제안만 합니다(`python -m ytflow manual-propose "내용"`). 선택지는 사용자가 스타일 변경을 말한 때만, 그 원문을 `edit.yaml design_override` 에 적고 씁니다(§0). 디자인 변경은 사용자가 정하고, 정해지면 이 문서와 엔진을 함께 고칩니다.
