# 체크리스트 — 20261207-market-deep-chip-arch-future

매뉴얼 v189 · 2026-12-07T17:15:59 · **통과**

| 게이트 | 등급 | 항목 | 결과 | 내용 |
|---|---|---|---|---|
| G0 | MUST | 기각 사유가 매뉴얼에 모두 반영됨 (manual/CHANGELOG.md '반영 대기' 비어 있음) | ✅ |  |
| G0 | SHOULD | 매뉴얼 그래프가 최신 (python -m ytflow manual-graph) | ✅ | manual/graph.json |
| G1 | MUST | topic_brief.json 있음 | ✅ | 01_research/topic_brief.json (schemas/topic_brief.schema.json) |
| G1 | MUST | 브랜드(ai/market/curiosity) | ✅ | market |
| G1 | MUST | 욕망·시청자 질문 | ✅ | AI 칩은 앞으로 어떻게 바뀌나 |
| G1 | MUST | 트리거·왜 지금 | ✅ | 사용자 요청 2026-12-07 — 'AI 칩 아키텍처의 미래': 정해진 로드맵·알려진 병목(HBM·EUV)이 아니라 앞으로 무엇이 중요해지고  |
| G1 | MUST | 욕망을 분명히 건드리고, 보여 줄 자료가 있다 (둘 중 하나라도 약하면 만들지 않음, 01 §3) | ✅ | 강도 3 · 자료 2 |
| G1 | 참고 | 욕망 점수 합계 (후보끼리 비교할 때 씀) | ✅ | 합계 15 {'desire': 3, 'clarity': 2, 'timeliness': 2, 'demand': 3, 'visuals': 2, 'a |
| G1 | MUST | 수요 증거 1개 이상 | ✅ | 3 |
| G1 | SHOULD | 후보 3개 비교 기록 | ✅ | 4 |
| G1 | SHOULD | 우리만의 답(our_angle) | ✅ | 로드맵 나열이 아니라 '일이 바뀌면(추론) → 구조가 바뀌고 → 길목이 생긴다'를 다섯 고리로 따라가고, 고리마다 그 길목 회사의 최근 실적 숫 |
| G1 | SHOULD | 무엇이 띄우나(driver: 소재·각도·형식 + 근거) | ✅ | 각도 · 남들이 칩 이름·로드맵을 나열할 때, '일이 바뀌면 구조가 바뀌고 길목이 |

**참고**(ℹ️)는 실패가 아니라 측정값입니다 — 숫자를 맞추지 말고, 표시된 곳이 그 연출의 원리(manual/05 §0-0)에 맞는지 화면 확인(D3)에서 봅니다.
사람 눈 검사는 manual/README.md §3·§9 와 skills/video-pitfalls 를 확인하세요.
