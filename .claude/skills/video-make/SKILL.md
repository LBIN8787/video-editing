---
name: video-make
description: 주제 선정부터 자료조사, 대본, 소스 탐색, 편집, 자막, 업로드 패키지, 보고서까지 유튜브 영상 1편을 ytflow 파이프라인으로 처음부터 끝까지 만든다. "영상 만들어줘", "이번 주 영상", "자동으로 제작" 같은 요청에 쓴다.
---

# 영상 1편 전체 제작

## 0. 시작 전에 (매번)
1. `git fetch origin` → 뒤처졌으면 `git merge origin/main`. 안 하면 `check`·`hybrid`·`preflight` 가 멈춥니다.
2. **`manual/README.md` 를 처음부터 끝까지 읽습니다.** 한 장이고, 효력 있는 매뉴얼은 이것뿐입니다.
3. 시장이면 `manual/templates/market-analysis.md` 도 처음부터 읽고 `skills/market-analysis-video` 를 따릅니다.
4. 렌더 전·업로드 전에 `skills/video-done`(완료·성공 조건)으로 끝났는지 확인합니다.

## 1. 단계와 결정 (README)
| 단계 | 할 일 | 명령 | 지킬 README |
|---|---|---|---|
| S1 주제 | 트렌드·소스로 후보 → **D1 통과**(시장은 Opus 판단, 그 밖은 사용자) | `make --channel <id> --plan` 또는 `make --style-ref <id> --plan` | |
| S2–S3 조사 | 1차 출처 팩트시트 | `skills/video-research`, `skills/video-sources` | |
| S4 대본 | 대본 → 새 세션 팩트체크 → **D2 통과**(시장 분석은 Opus 5.5 판정, 그 밖은 사용자) | `skills/video-script`, `validate`, `check --upto G4` | 전부 |
| S5 연출 | 장면마다 의도·근거·문제·보완·체크 | `edit-plan`, `decide` | 전부 |
| S6 렌더 | 무료 음성으로 | `YTFLOW_TTS=edge python -m ytflow hybrid <프로젝트>` | |
| 검수 | 3초 간격 프레임, 업로드 전 검사 → **D3 통과**(시장은 Fable 최종 검수) | `preflight <프로젝트> --looked`, `skills/video-edit` | |
| S7 포장 | 제목 후보·썸네일 A/B/C → **D4 통과**(시장은 같은 Fable 최종 검수) | `thumbnail`, `yt-pack` | |
| S8 업로드 | 비공개로 올리고 링크 알림 | `yt-publish <프로젝트> --at none --privacy private` | |
| S9 운영 | 썸네일 테스트·지표 | `python -m ytflow ops` | |

**시장 분석은 사람 없이 비공개 업로드까지 갑니다**(D1 Opus 판단 · D2 Opus 5.5 · D3·D4 는 업로드 직전 Fable 최종 검수 한 번 — 그 앞의 작은 검수는 모두 Opus). 공개·예약은 사용자가 평가한 뒤에만, 그 밖 채널의 승인은 사용자입니다. 그림·음성·렌더는 D2 통과 뒤에 시작합니다(완료 조건: `user-ok D2` 기록이 있음). `hybrid` 는 렌더 전에 `check --upto G5` 를 스스로 돌리고 MUST 실패면 멈춥니다. 건너뛰기는 사용자가 허락했을 때만 `--skip-check "이유"`.

## 2. 파이프라인 명령
```bash
python -m ytflow make --channel <id> --plan              # D1 까지만
python -m ytflow approve <프로젝트> topic --pick N && python -m ytflow run <프로젝트>
python -m ytflow make --topic "주제" --angle "관점" --style-ref <id>
python -m ytflow stage <프로젝트> <단계>                 # 중간부터 다시
python -m ytflow rebuild <프로젝트>                      # 소스 넣은 뒤
python -m ytflow review <프로젝트> --pass | --reject "이유"
```
단계 순서: discover → select → research → article → script → sources → clips → voice → assets → subtitles → assemble → package → report.

## 3. manual 모드 (에이전트가 직접 판단)
`YTFLOW_LLM_BACKEND=manual` 로 돌리면 LLM 단계에서 멈추고 `.llm/requests/<id>.md` 를 남깁니다. 답을 `.llm/responses/<id>.json`(스키마 `schemas/*.schema.json`)에 쓰고 `stage` 로 이어 갑니다. 대본을 직접 썼으면 `validate` 를 통과시킵니다.

## 4. 끝난 뒤
- `REPORT.md` 의 남은 일(임시 화면, 재확인 필요)을 사용자에게 알립니다.
- 기획 문서만 커밋합니다. main 에는 통과되어 올릴 영상만 합칩니다.
- 새 지적이 오면 `python -m ytflow feedback "원문"` → "앞으로·항상"이면 끝났을 때 보이는 상태로 바꿔 `video-done` 에 한 줄(README).
