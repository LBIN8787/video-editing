# 검수 기록 — 스카이다이브 재제작 (2026-12-17, Claude)

제작 기준: video-workflow-lab `shared/` 시장 워크플로 (main bc1dc09, PR #13·#17 병합). 렌더러는 랩 `orchestration/market_cpu_graphics.py` 라 ytflow `preflight`(hybrid 렌더 산출물 전제)는 맞지 않아 건너뛰고, 아래 검수로 대신함.

| 항목 | 결과 |
|---|---|
| 독립 대본 검수 | 필수 수정 16건 반영, 보류 항목은 작업 폴더 scenes.json `review.held` |
| 장면 입력 검사(validate·카드 글자 한 줄) | 29장면 통과 |
| 랩 검사 | regression ok 79 · check.py OK · wiki --check OK · pytest 29 통과(test_lock 1건은 main 에서도 실패하던 환경 문제) |
| 최종 음성 | ElevenLabs Teo (eleven_v4_turbo, 직접 API), 102문장, 10:57 |
| 받아쓰기 대조 | faster-whisper small, 대본과 글자 일치율 0.968 |
| 화면 | 바뀐 장면 프레임 직접 확인(S06·S07·S11·S15·S16·S17·S18b·S20), 전체 표본 프레임 확인 |
| 영상·음성 길이 | 657.07 / 657.10 초 |
| 썸네일 | A/B/C, 오른쪽 아래 겹침 없음, 168px 폭에서 가장 작은 큰 글씨 15.2px |
| 중복 | 같은 주제 비공개 업로드 기록 없음 |

작업 폴더: `E:/CodexWork/market-remake-1217/skydive` (scenes.json · voice_el.py · render.py)
