# 체크리스트 — 20261201-market-deep-leopold-letter

매뉴얼 v176 · 2026-12-01T12:21:02 · **MUST 실패 1개**

| 게이트 | 등급 | 항목 | 결과 | 내용 |
|---|---|---|---|---|
| G0 | MUST | 기각 사유가 매뉴얼에 모두 반영됨 (manual/CHANGELOG.md '반영 대기' 비어 있음) | ✅ |  |
| G0 | SHOULD | 매뉴얼 그래프가 최신 (python -m ytflow manual-graph) | ✅ | manual/graph.json |
| G1 | MUST | topic_brief.json 있음 | ✅ | 01_research/topic_brief.json (schemas/topic_brief.schema.json) |
| G1 | MUST | 브랜드(ai/market/curiosity) | ✅ | market |
| G1 | MUST | 욕망·시청자 질문 | ✅ | 석 달에 -65% 를 낸 레오폴드는 왜 아직도 메모리에 거나 — 그 근거는 맞나, 내 하이닉스에는 무슨 뜻인가 |
| G1 | MUST | 트리거·왜 지금 | ✅ | 11/24 서한 유출·WSJ 11/25 보도 · 같은 주 증권가 '반도체 저점 매수' 리포트 쏠림(#33) |
| G1 | MUST | 욕망을 분명히 건드리고, 보여 줄 자료가 있다 (둘 중 하나라도 약하면 만들지 않음, 01 §3) | ✅ | 강도 3 · 자료 2 |
| G1 | 참고 | 욕망 점수 합계 (후보끼리 비교할 때 씀) | ✅ | 합계 17 {'desire': 3, 'clarity': 3, 'timeliness': 3, 'demand': 3, 'visuals': 2, 'a |
| G1 | MUST | 수요 증거 1개 이상 | ✅ | 3 |
| G1 | SHOULD | 후보 3개 비교 기록 | ✅ | 3 |
| G1 | SHOULD | 우리만의 답(our_angle) | ✅ | 보도된 서한 숫자(분기 성적·2027 분포·웨이퍼 75%) → 그의 행동(하이닉스 매수·축소·7월 정리·새 위험 규칙) → 같은 주 국내 리포트 |
| G1 | SHOULD | 무엇이 띄우나(driver: 소재·각도·형식 + 근거) | ⚠️ | 인물 · 이름 있는 사람의 서면 판단(투자자 서한)과 실제 행동(13F·보도된 매 |
| G2 | MUST | 시장: SAVE(오선) 시장 소식 알림 확인 기록 — 상태 '확인함' 또는 '확인 못 함: 이유' (01_research/save_check.md) | ✅ | 확인 못 함: PC 세션 — 앱 화면은 못 봄, 휴대폰 SAVE 알림 단신(inbox/newsletters/20261201·20261202)만  |
| G2 | SHOULD | 시장: SAVE 실제로 확인함 (항목 1개 이상) | ⚠️ | 확인 못 함: PC 세션 — 앱 화면은 못 봄, 휴대폰 SAVE 알림 단신(inbox/newsletters/20261201·20261202)만  |
| G2 | MUST | 자료 화면마다 credit·url | ❌ | 0개, 빠짐 [] |
| G2 | MUST | 금지 라이선스(SA·NC·ND) 없음 | ✅ | [] |
| G2 | 참고 | 자료 화면 소스 종류 (한 곳에서만 가져오면 화면이 단조로워짐) | ℹ️ | 0종 |

**참고**(ℹ️)는 실패가 아니라 측정값입니다 — 숫자를 맞추지 말고, 표시된 곳이 그 연출의 원리(manual/05 §0-0)에 맞는지 화면 확인(D3)에서 봅니다.
사람 눈 검사(EYE)는 manual/06-checklist.md 끝의 5가지를 확인하세요.
