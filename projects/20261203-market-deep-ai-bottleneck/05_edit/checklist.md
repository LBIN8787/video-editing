# 체크리스트 — 20261203-market-deep-ai-bottleneck

매뉴얼 v177 · 2026-12-03T13:44:29 · **MUST 실패 1개**

| 게이트 | 등급 | 항목 | 결과 | 내용 |
|---|---|---|---|---|
| G0 | MUST | 기각 사유가 매뉴얼에 모두 반영됨 (manual/CHANGELOG.md '반영 대기' 비어 있음) | ✅ |  |
| G0 | SHOULD | 매뉴얼 그래프가 최신 (python -m ytflow manual-graph) | ⚠️ | manual/graph.json |
| G1 | MUST | topic_brief.json 있음 | ✅ | 01_research/topic_brief.json (schemas/topic_brief.schema.json) |
| G1 | MUST | 브랜드(ai/market/curiosity) | ✅ | market |
| G1 | MUST | 욕망·시청자 질문 | ✅ | 광통신·칩 설계·메모리·전력 — AI 인프라에서 가장 단단한 병목은 무엇인가 |
| G1 | MUST | 트리거·왜 지금 | ✅ | 사용자 요청(2026-12-03) + 이번 주 네 편이 각각 '공급이 못 따라간다'고 말함 — 그럼 어느 것이 제일인가 |
| G1 | MUST | 욕망을 분명히 건드리고, 보여 줄 자료가 있다 (둘 중 하나라도 약하면 만들지 않음, 01 §3) | ✅ | 강도 3 · 자료 3 |
| G1 | 참고 | 욕망 점수 합계 (후보끼리 비교할 때 씀) | ✅ | 합계 17 {'desire': 3, 'clarity': 3, 'timeliness': 2, 'demand': 3, 'visuals': 3, 'a |
| G1 | MUST | 수요 증거 1개 이상 | ✅ | 2 |
| G1 | SHOULD | 후보 3개 비교 기록 | ⚠️ | 0 |
| G1 | SHOULD | 우리만의 답(our_angle) | ✅ | 나델라 원본(기) → 네 칸 풀이 → 칸마다 원본·숫자(헐스턴·메흐로트라·GE 버노바) → 시계 막대(가설) → 전: 파텔 '전력은 문제 아니다 |
| G1 | SHOULD | 무엇이 띄우나(driver: 소재·각도·형식 + 근거) | ⚠️ | 인물+숫자 · 이름 있는 사람 다섯의 원본·녹취 + GE 버노바 SEC 공시 |
| G2 | SHOULD | 시장: SAVE(오선) 시장 소식 알림 확인 기록 — 상태 '확인함' 또는 '확인 못 함: 이유' (01_research/save_check.md) | ⚠️ | save_check.md 없음 (python -m ytflow daily 가 만듦) |
| G2 | SHOULD | 시장: SAVE 실제로 확인함 (항목 1개 이상) | ⚠️ |  · 항목 0 |
| G2 | MUST | 자료 화면마다 credit·url | ❌ | 0개, 빠짐 [] |
| G2 | MUST | 금지 라이선스(SA·NC·ND) 없음 | ✅ | [] |
| G2 | 참고 | 자료 화면 소스 종류 (한 곳에서만 가져오면 화면이 단조로워짐) | ℹ️ | 0종 |
| G3 | MUST | 팩트시트 + 출처 링크 3개 이상 | ✅ | 링크 5개 |
| G3 | SHOULD | 확인 상태 표시(✅/⚠️) | ✅ |  |
| G3 | SHOULD | '쓰지 않는 것' 목록 | ✅ |  |

**참고**(ℹ️)는 실패가 아니라 측정값입니다 — 숫자를 맞추지 말고, 표시된 곳이 그 연출의 원리(manual/05 §0-0)에 맞는지 화면 확인(D3)에서 봅니다.
사람 눈 검사(EYE)는 manual/06-checklist.md 끝의 5가지를 확인하세요.
