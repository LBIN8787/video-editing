---
name: edit-style-hybrid
description: 하이브리드 편집 스타일(실제 인터뷰·자료 영상 + 이름 자막·형광펜 주석 + 종이 위 손그림 인과 지도·도식)로 영상을 만들거나 고친다. 식스시그마식 원본 영상, 머니크루식 논리·인과, 미주일기식 손그림을 한 영상에 섞을 때 쓴다.
---

# 하이브리드 스타일 (renderer: hybrid)

- **규칙 원본:** `styles/hybrid/STYLE.md`, 대본 문법: `prompts/script_hybrid.md` (장면 type 표와 필드)
- **대본:** `projects/<프로젝트>/02_script/hybrid.json` — 질문(question)·핵심 한 문장·인과 지도(map)·장면(scenes: type + beats[say…])·footage(출처·라이선스)
- **원본 영상 확보:** `04_assets/footage/<키>.mp4` 에 넣고 hybrid.json 의 footage 에 credit·url 을 적습니다.
  - 클라우드에서 되는 곳: NASA 이미지·영상 라이브러리(퍼블릭 도메인, images-api.nasa.gov). 위키미디어 공용(CC BY)은 클라우드 IP 가 자주 429 로 막힘 → PC 에서.
  - YouTube 공식 채널 영상 구간은 `python -m ytflow clip-order <프로젝트>`(클라우드 주문서) → 사용자 PC 에서 `clip-fetch` (대본이 쓰는 구간만 — 발언 길이 시간 상한 없음, footage `"rights"`는 권리 표시용, README). 봇 확인이 뜨는 페이지는 사람 몫으로 넘깁니다 — 그 주소를 `inbox/requests/` 에 적어 피클에게 요청합니다(완료 조건: 막힌 주소마다 요청 파일에 한 줄).
- **글씨 카드로 끝나는 설명 다시 보기 (렌더 전, README):** `python -m ytflow edit-plan <프로젝트>` → `02_script/EDIT_CONTEXT.md` 매뉴얼에 '글씨 카드인데 대본이 구조·원리·원인·변화를 설명하는 장면'과 더할 장면 후보가 나옵니다. 장면마다 그 설명을 연기하는 장면을 카드 앞뒤에 더할지 판단합니다 — 구조·공간·연결 → `cutaway3d`(3D 구조 세트, `python -m ytflow cutaway3d list|sheet`, `styles/hybrid/scenes/cutaway3d.md`) · 원리 → `mechanism` · 차이·몫·누적 → `spread`·`share`·`afterline` · 사물 → `motionboard`. 카드 아래 창(`inset3d`)은 실험(사용자 검수 전)이라 위 장면들 가운데서 고릅니다(완료 조건: 사용자가 검수하기 전까지 hybrid.json 에 `inset3d` 가 0개). 맞는 템플릿이 없으면 `python -m ytflow vislab new …` 로 레퍼런스 개발(조사 → 판단 → Opus 검수 → 사용자 최종 결정 · Fable 은 비공개 업로드 직전 최종 검수 한 번만). 판단 결과는 장면마다 `decide` 기록에 남깁니다(완료 조건: 장면을 더했거나, 카드만 둔 이유가 한 줄 있음).
- **만들기:** `YTFLOW_TTS=edge python -m ytflow hybrid <프로젝트>` → 렌더 전 `check --upto G5`(MUST 실패면 멈춤) → 박자별 음성 → 장면별 HyperFrames 렌더(병렬) → 이어 붙이기·자막 → 마스터링(final.mp4). 고칠 때는 `YTFLOW_ONLY=<번호>` (README)
- **점검:** 장면마다 `hyperframes check` 결과가 `04_assets/layout_qa.json` 에. 프레임을 뽑아 직접 확인(`skills/video-edit`).
  - 같은 패턴이 장면마다 되풀이되지 않는지(README), 말하는 순간 내용이 생기는지, 숫자를 말하는데 그림이 없는 박자가 없는지.
- **소리:** 배경음 트랙은 비워 둡니다(완료 조건: 렌더 설정에 배경음 파일이 없음). 넣을지는 사용자가 완성본을 보고 정합니다(README). 효과음은 꼭 필요한 곳에만 두고, 반짝 소리·저음 타격음 자리는 비워 둡니다(완료 조건: 완성본에 반짝 소리·타격음이 0개, `DESIGN.md` 고정 연출 값).
