# DESIGN.md — 화면 디자인 (모든 에이전트 공통)

> **어떤 AI(Claude·Codex·그 밖)가 만들어도 같은 화면이 나오게** 하는 한 장입니다. 무엇을·왜는 `manual/README.md`, 시장 구성은 `manual/templates/market-analysis.md`, 만드는 방법은 `skills/`. 이 문서는 **어떻게 보이나**만 다룹니다.
> 계기(2026-12-05): Codex 가 크리도 편을 고치며 엔진을 거치지 않고 PIL·맑은 고딕·임의 색·자체 three.js HTML 로 완성본 위에 그림을 덧대 — 사용자 "첫장면이 너무 기존 디자인과 다릅니다 codex가 수정한 부분만 유독 그래픽이 괴리감이 느껴져요", "Gpu그래픽 부분도 기존 그래픽이랑 약간 다른거같아요".

## 1. 철칙 — 화면은 엔진으로만

1. **영상 화면은 `02_script/hybrid.json` → `python -m ytflow hybrid <프로젝트>` 로만 만듭니다.** 디자인(색·글꼴·자막·배치·움직임)은 전부 엔진 안에 있고, hybrid.json 에는 **무엇을 보여 줄지**만 씁니다.
2. **하지 않는 것:** 프로젝트 폴더에서 PIL(`ImageDraw`·`ImageFont`)로 프레임 그리기, 자체 HTML·three.js·캔버스 장면, ffmpeg `overlay`·`drawtext` 로 완성본 위에 덧대기, 시스템 글꼴(맑은 고딕 등)·새 색 코드 쓰기, 옛 편 `make.py` 의 도우미 함수 복사.
3. **엔진에 없는 그래픽이 필요하면** 프로젝트에 그리지 말고 **엔진에 공용 장면으로 추가**합니다 — `ytflow/stages/` 모듈의 `register()` 로 새 `type` 을. 색은 §2 토큰만 씁니다. 추가한 장면은 `styles/hybrid/scenes/<type>.md` 에 설명 한 장. 한 장면 시안을 사용자에게 먼저 보입니다.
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

hybrid.json 의 `type` 은 아래에서 고릅니다(엔진 `RENDER` 표 + `register()` 모듈). 필드 설명은 `styles/hybrid/scenes/<type>.md`, 시작 틀은 §4.

| 박자가 하는 일 | 쓰는 `type` | 핵심 필드 |
|---|---|---|
| **근거 — 정말 그렇게 말했나** | `bite`(원본 발언, 주장 하나 전체) | `who`·`role`·`label`·`clip{src, lang, cuts[{find, ko}]}`·`show_en`·`insight` |
| 근거 — 글로 남은 원문 | `zoomshot`(원문 화면 확대, 글자에 테두리 + 한글 뜻) | `clip{src}`·`focus[{beat, box[x,y,w,h], label}]` — 코드에서는 `directions.zoom_focus()` |
| 근거 — 실제 화면 | `footage`(영상 + 이름 자막), `chart`(실제 주가 선) | |
| **이해 — 어떻게 작동하나** | `motionboard`(대사의 동사를 연기하는 사물) | `els{이름:{kind: person·card·img·text·arrow·brush·ban·dashed, x, y, w, icon, label, value, color}}` + 박자 `do`·`at{이름:"낱말"}` |
| 이해 — 돈·주문·위험의 흐름 | `mechanism`(loop·tank·timeline·bars·decay·switch·survive) | `kind`·`cues` |
| 이해 — 숫자가 얼마만큼인가 | `motionboard` 의 사물을 개수·크기로(아이콘 n개, `brush` 막대), `mechanism` `bars` | 숫자는 그림의 이름표(`value`), 말하는 순간 자라거나 늘어남 |
| **한눈에 보기 — 여러 항목** | `checklist`(줄은 대본에 맞춰 하나씩, 그림 하나 `pics`), `compare`, `bars`, `versus`(맞서는 두 결론) | 정리 판은 `"skin": "dark-doc"`, 줄마다 `t`(그 낱말을 말할 때 나타남) |
| **마디** | `chapter`(사진 장 표지 `look/bg: photo`, `bg_src` = 그 장 첫 발언 클립), `outro`(`title`·`sub` 만) | |

- **카드는 설명이 아닙니다.** 시청자는 비전공자 — 이해 박자는 그래픽(사물·구조·크기)이 먼저, 카드는 구석의 쉬운 뜻 하나(정보 이해가 목적, 12-07). 카드·글자·화살표만인 `motionboard` 는 `guards` `explain-has-graphic` 이 실패시킵니다(정리·질문 한 줄이면 `cards_only: "이유"`).
- 장면마다 `decide{situation, pick, why, intent, over[{id, why_not}]}` 를 씁니다(`python -m ytflow decide`, G5 MUST). 같은 종류를 다시 쓰면 `differs` 에 '이번엔 왜'.
- 말하는 순간 화면이 바뀌게 — 박자마다 `do`·`at`·`upto`·`shot` 중 하나. 이유 없이 두 문장 넘게 같은 화면이면 `guards` 가 실패시킵니다.
- 위 표에 없는 `type`(`kinetic`·`bignum`·`quote`·`newsdesk`·`noir*`·`story`·`illust`·`cutaway3d` 등)은 다른 채널·옛 실험용입니다. 시장 편에 쓰려면 장면표에 이유를 적고 사용자에게 먼저 보입니다.

### 설명이 필요한 장면의 카드 아래 그래픽

- 낯선 용어, 구조, 작동 과정이나 두 방식의 차이를 설명할 때는 **카드 아래에 이해를 돕는 인포그래픽이나 모션그래픽을 함께 배치**합니다. 위에는 아이콘과 짧은 이름을 담은 밝은 카드, 아래에는 그 이름이 가리키는 사물과 연결 관계를 둡니다. 정적인 구조는 그림으로, 변화와 흐름은 움직임으로 보여 줍니다.
- 비교할 때는 각 그림을 해당 카드의 중심에 맞춥니다. 대사에서 첫 대상을 말하면 그 아래부터 보여 주고, 두 번째를 말할 때 첫 그림을 남겨 두어 한눈에 비교할 수 있게 합니다. 강조는 지금 설명하는 쪽에 둡니다.
- 광학 편 예시로 스케일아웃 아래에서는 서버가 한 대에서 세 대로 늘고 작업이 나뉩니다. 스케일업 아래에서는 GPU 네 개가 연결되고 중간 결과를 양방향으로 주고받습니다. 대사가 위치를 설명하면 랙 사이와 한 랙 안의 경계부터 보입니다. 개수는 도식 예시이며 실제 규격처럼 표시하지 않습니다.
- **원래 대사와 호흡에 그림을 맞춥니다.** 기존 편을 보완할 때는 설명을 더하려고 대본을 바꾸거나 장면을 늘리지 않습니다. 움직임은 해당 낱말에 맞춰 시작하고, 다음 장면이 3D라면 같은 대상과 방향을 이어 갑니다.
- 모바일 크기에서 자막을 가려도 차이가 보이는지, 자막을 켰을 때 그림과 겹치지 않는지 확인합니다. 단순 정리나 인용에는 불필요한 동작을 넣지 않습니다.

## 4. 시작 틀

**새 편은 `manual/templates/market-analysis.hybrid.json`(시작 틀)을 복사해 시작합니다.** 장면 종류마다 실제 한 장면이 들어 있습니다 — 필드 모양을 지어내지 말고 이 틀과 `styles/hybrid/scenes/<type>.md` 를 따릅니다. 특정 편을 견본으로 고정하지 않습니다(편마다 소재가 달라 그대로 따라 하면 과적합).

## 5. 썸네일

엔진 밖(PIL)이 허용되는 유일한 그림입니다. 바로 앞 통과 편의 `02_script/make_thumbs.py` 를 바탕으로 사진·문구만 바꿉니다.
- 글꼴 **Noto Sans KR Black**, 외곽선 없음, 2층 왼쪽 정렬. 색 금색 `(246,196,38)` · 진홍 `(228,62,52)` · 흰색 `(250,250,250)` · 회색 `(200,202,210)`.
- **한 사람 사진 + 그 사람의 주장 한 줄**(따옴표), 핵심 용어 그대로, 은유 대신 주어 + 주장. 분할·흑백·빨간 띠 쓰지 않음. A/B/C 는 서로 다르게, 앞 편과 다른 사진.

## 6. 렌더 전·뒤 스스로 보기

1. 렌더 전: `python -m ytflow check <프로젝트> --upto G5`, `guards` MUST 0. hybrid.json 에 색 코드·글꼴 이름·`style` 덧대기가 없나.
2. 렌더 뒤: 3초 간격 프레임을 뽑아 **같은 종류의 앞선 통과 편 장면과 나란히** 봅니다 — 바탕 톤·글꼴·자막 상자·이름 자막 위치가 같은가. 다르면 엔진을 거치지 않은 것입니다.
3. `python -m ytflow preflight <프로젝트> --looked` — `engine_render` 포함 전부 통과해야 올립니다.

## 7. 다른 에이전트(Codex 등)에게

- 이 저장소의 규칙은 `AGENTS.md` → `manual/README.md` → **이 문서** → `skills/`(Codex 는 `.agents/skills/`, `python scripts/sync_skills.py` 로 맞춤) 순서로 읽습니다.
- LLM 판단은 `llm.backend: codex-cli` 로 바꿔도 **렌더는 같은 엔진**입니다. 엔진 명령이 실패하면 우회 그림을 만들지 말고 오류를 고치거나 사용자에게 알립니다.
- 디자인을 바꾸자는 판단이 들면 바꾸지 말고 제안만 합니다(`python -m ytflow manual-propose "내용"`). 디자인 변경은 사용자가 정하고, 정해지면 이 문서와 엔진을 함께 고칩니다.
