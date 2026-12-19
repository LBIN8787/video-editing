# 검수 기록 — 스카이다이브 학습형 재제작 (2026-12-19, Claude)

제작 기준: video-workflow-lab `shared/` 시장 워크플로 (main b2a4bfa) + 레퍼런스 분석 `docs/market-ref-ai-economics.md`. 새 엔진 유형 G29 학습판(층 지도·빈칸·원문 조각). 렌더러는 랩 `orchestration/market_cpu_graphics.py` 라 ytflow `preflight`(hybrid_timeline.json 전제)는 돌지 않음 → 아래 검수로 대신하고 `--skip-preflight` 에 사유 기록(12-17 편과 같은 처리).

| 항목 | 결과 |
|---|---|
| 독립 대본 검수 (별도 에이전트, 작성자 아님) | 1차 '수정 후 통과'(중대 7·경미 7) → 반영 → 2차 '수정 후 통과'(새 중대 1: S23 관측 단정) → 반영. 원문 `E:/CodexWork/skydive-learn-1219/review/review1.md`·`review2.md` |
| 사실 | 새 숫자 없음, 모든 숫자·조건이 12-16 원문 대조(source-check) 판과 일치 — 17배는 '기본 설정·기존 Fast 대비·스카이다이브 측정' 조건 복원 |
| 장면 입력 검사(validate·text_fit) | 31장면 통과 (렌더 단계에서 장면마다) |
| 랩 검사 | regression ok 79 · check.py OK · graph --check OK · pytest 224 통과(test_lock 1건은 HEAD 에서도 실패하는 환경 문제) · langgraph 테스트 15 OK |
| 최종 음성 | ElevenLabs Teo (eleven_v4_turbo, 직접 API), 85문장, 14:57 |
| 받아쓰기 대조 | faster-whisper small, 대본과 글자 일치율 0.924, 12자 이상 빠진 구간 없음 |
| 자막 | 297줄, 동시에 두 줄 겹침 0 (끝 시각을 다음 줄 시작 앞으로) |
| 화면 | 31장면 × 2 프레임(35%·92%) 직접 확인 — 층 지도 불·빈칸 채움·원문 형광펜·식 결과 |
| 영상·음성 길이 | 896.87 / 896.88 초 |
| 썸네일 | A/B/C, 오른쪽 아래 겹침 없음, 168px 폭에서 가장 작은 큰 글씨 14.7px |

작업 폴더: `E:/CodexWork/skydive-learn-1219` (scenes_src.py · scenes.json · voice_el.py · render.py · qa/)
