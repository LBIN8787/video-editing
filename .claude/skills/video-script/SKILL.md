---
name: video-script
description: 팩트시트와 편집 스타일 규칙으로 장면(scene) 단위 영상 대본 scenes.json 을 쓴다. 내레이션, 원본 발언(quote), 인포 카드(card), 기사 캡처(screenshot), 원본 영상(source_video) 장면을 설계하고 validate 로 점검한다.
---

# 대본 작성 (S4)

## 0. 시작 전에 (매번)
1. `git fetch origin` → 뒤처졌으면 `git merge origin/main`.
2. **`manual/README.md` 를 처음부터 끝까지 읽습니다.** 대본은 (대본)·(원칙)를 지킵니다.
3. 시장이면 `manual/templates/market-analysis.md` 도 읽습니다(구성·원리 먼저).
4. 렌더 전에 `skills/video-done` 의 'D2 대본 통과' 조건을 확인합니다.

## 1. 쓰기 전에 (README)

공통 매뉴얼의 **대본 구성과 재작성 기준**을 적용한다. 시장 분석은 시장 포맷의 **인터뷰 기반 시장 분석 대본의 완료 기준**에 따라 원본 구간과 해설 장면을 연결한다. 기존 기획서에 질문과 잠정 답, 논리의 순서, 답을 바꿀 근거, 시청자가 가져갈 한 가지를 적는다. 대본 검수 기록에는 각 부분이 어느 장면에서 해결되는지, 수정할 지점과 재검수 결과를 남긴다.
- 시청자가 어디를 모르고, 궁금해하고, 오해하는지 먼저 적습니다(댓글의 오해도 여는 질문이 됩니다).
- 입력: `01_research/factsheet.md`, `articles.json`, 있으면 `article.md`(원고 — 문단 순서를 지킴), `styles/<id>/STYLE.md`·`script.md`.

## 2. 지킬 것 (README 요약 — 자세한 뜻은 README)
- **여는 장면으로 바로**: 인사·채널 소개·순서 예고·"첫 번째…" 없음. 장과 장은 앞 장의 결론에서 다음 질문이 나오게.
- **원리와 인과로 '왜'**: 나열이 아니라 무엇이 병목이라 이것을 쓰는지.
- **세부보다 의미**: 숫자·세부 사실을 다 전하려 하지 말고 그것이 무슨 뜻인지를 쉬운 말로. 뜻에 필요 없는 숫자·세부는 뺍니다.
- **용어는 포장, 뜻이 본질**: 뜻 먼저 → "이걸 ○○라고 부릅니다" → '그래서' 한 줄. 용어를 지워도 이해되나 시험. 중고등학생 수준, 비유는 필요할 때만.
- **말투 '~습니다/~입니다'**: '~요·~죠·~거든요', '~다고 했습니다' 반복 금지. 번역 자막도 같음.
- **결론을 분명히**: 빙빙 돌리거나 늘리려고 반복하지 않음. 길이 목표 없음.
- **사실과 해석을 나눔**: 판단은 '가설'이라고만 쓴다(저희·이 채널의 해석·우리 가설 금지, 렌더 전 검사가 막음). 투자 권유 금지. '재확인 필요'는 단정하지 않음.
- **시장**: 이름 있는 사람의 결론으로 열기, 발언은 본인 영상으로 길게, 시점 독립(날짜 명시), 결론에 필요한 숫자만.

## 3. 형식
- 자동: `python -m ytflow stage <프로젝트> script` (프롬프트 `prompts/script.md` + `prompts/script_<계열>.md` + `styles/<id>/script.md`).
- 직접: `02_script/scenes.json`(스키마 `schemas/scenes.schema.json`). 맨 위에 `core_message`·`logic`·`glossary`. 장면마다 `id`·`section`(hook / body-N / turn / takeaway / outro — intro 없음)·`kind`(narration|quote)·`narration`·`quote_en`·`label`·`visual_type`·`source`·`card`·`beat`·`compare_to`·`emphasis`(문장에 실제로 있는 말 1개).
- 시장 분석은 `02_script/make.py` → `hybrid.json` (템플릿·`skills/market-analysis-video`).

## 4. 검사·통과
1. `python -m ytflow validate <프로젝트>` — ✗ 는 반드시 고침.
2. 근거 검수: 모든 주장에 근거·비약·괴리·착각 네 질문 → `02_script/script_review.md` 표 (check G4 MUST).
3. `python -m ytflow check <프로젝트> --upto G4` — MUST 실패 0.
4. **대본을 쓰지 않은 새 세션**이 결론을 받치는 숫자부터 팩트체크.
5. Opus 기승전결 검수 → **D2 통과**(시장 분석은 Opus 5.5 판정, 그 밖은 사용자). 그 전에는 그림·음성·렌더를 하지 않습니다.
