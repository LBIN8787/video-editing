# 체크리스트 — 20261203-market-deep-ai-bottleneck

매뉴얼 v178 · 2026-12-03T18:57:09 · **MUST 실패 2개**

| 게이트 | 등급 | 항목 | 결과 | 내용 |
|---|---|---|---|---|
| G0 | MUST | 기각 사유가 매뉴얼에 모두 반영됨 (manual/CHANGELOG.md '반영 대기' 비어 있음) | ✅ |  |
| G0 | SHOULD | 매뉴얼 그래프가 최신 (python -m ytflow manual-graph) | ✅ | manual/graph.json |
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
| G2 | MUST | 자료 화면마다 credit·url | ❌ | 7개, 빠짐 ['nadella_power'] |
| G2 | MUST | 금지 라이선스(SA·NC·ND) 없음 | ✅ | [] |
| G2 | 참고 | 자료 화면 소스 종류 (한 곳에서만 가져오면 화면이 단조로워짐) | ✅ | 6종 |
| G3 | MUST | 팩트시트 + 출처 링크 3개 이상 | ✅ | 링크 5개 |
| G3 | SHOULD | 확인 상태 표시(✅/⚠️) | ✅ |  |
| G3 | SHOULD | '쓰지 않는 것' 목록 | ✅ |  |
| G4 | SHOULD | 목적 분간: intent.md 에 '목적:' 정보 습득형/즐길거리형 + 세 질문 (11 §2-4) | ⚠️ |  |
| G4 | MUST | core_message·question·logic | ✅ |  |
| G4 | MUST | 근거 검수표: 모든 주장에 근거·비약·괴리·착각 확인 (02_script/script_review.md '근거 검수', 13 §4-1, 2026-11-22 사용자) | ❌ |  |
| G4 | SHOULD | 대본 구성요소 대조표: 채널 대본 공식의 요소마다 있음/없음·어느 장 (02_script/script_review.md '구성요소', 13 §7) | ⚠️ |  |
| G4 | MUST | 쉬운 대본: 숫자엔 비교 기준, 낯선 개념엔 비유, 과거 사례, 어려운 말 풀이가 있다 | ✅ | {'compare_to': 3, 'analogies': 3, 'past_cases': 1, 'glossary': 7} |
| G4 | MUST | 투자 권유 표현 0개 | ✅ | [] |
| G4 | MUST | 레퍼런스 채널 이름 0개 | ✅ | [] |
| G4 | MUST | 미완성 표시 0개 | ✅ | [] |
| G4 | SHOULD | 과장 단어 0개 | ✅ | [] |
| G4 | SHOULD | 진행 말투: '~였고요.' 같은 이어 붙인 끝맺음 없음 (README §2-2, 2026-11-20 사용자: 필수 아님) | ✅ | [] |
| G4 | SHOULD | 여는 부분에 이 영상의 질문 하나 (시청자가 무엇을 따라가는지 알게) | ✅ |  |
| G3 | SHOULD | 연결·의미: 팩트시트에 '## 해석'(근거 번호와 함께) — 사실만 옮기지 않기 (03 §0-1) | ⚠️ |  |
| G4 | SHOULD | 연결·의미: 대본에서 해석을 해석이라고 밝힘 ('해석'·'의미'·'로 볼 수 있') | ✅ |  |
| G4 | SHOULD | market: 끝에 확인할 신호(checklist) | ✅ | ['motionboard', 'checklist', 'outro'] |
| G4 | MUST | 인트로 없음: 첫 장면이 intro 가 아니고 인사·채널 소개·순서 예고·구독 부탁 없음 (README §2-1) | ✅ | [] |
| G4 | SHOULD | 말투: 말 걸기·감탄 표현 없음 (README §2-3, 참고용) | ⚠️ | ['헐'] |
| G5 | SHOULD | 배경: 한 가지 바탕으로 고정하지 않음 — 장면이 하는 일이 바뀌면 바탕도 바뀜 (05 §0-2) | ✅ | ['film', 'grid', 'photo', 'tint'] |
| G5 | 참고 | 배경: 같은 바탕이 이어지는 구간 | ✅ | [] |
| G5 | 참고 | 반복 피로: 글씨·도형뿐인 장면이 이어지는 구간 — 자료·지도·그림으로 보여 줄 수 있는지 다시 볼 곳 (05 §0-3) | ℹ️ | 최장 5연속 (장면 27) |
| G5 | 참고 | 장식 효과(dust·leak)를 쓴 장면 — 내용이 담긴 볼거리 대신 쓰지 않았는지 (05 §0-4) | ✅ | [] |
| G5 | 참고 | 반복 피로: 볼거리(자료·지도·그림)가 있는 장면의 몫 | ℹ️ | 9/21 |
| G5 | 참고 | 반복 피로: 같은 시각 효과가 이어지는 구간 (효과 종류 수는 채우지 않음 — 05 §0-5) | ✅ | [] 연속 [] |
| G5 | 참고 | 바탕 계열: 같은 채널 직전 두 편과 같은 바탕 계열인지 (바꿔도 되고 이어 써도 됨 — 카테고리 얼굴 05 §0-7 이 먼저) | ✅ | 이번 cream · 직전 [] |
| G5 | SHOULD | 자료 확대(zoomshot): 영어 원문을 확대하면 focus 마다 ko(한글 뜻) — 화면 아래 '원문 뜻' 판 (05 §2 표, 2026-12-02 사용자) | ⚠️ | ko 없는 확대 3곳 |
| G5 | SHOULD | v15: 카테고리 개성 — hybrid.json 에 brand (장 표지·인과 지도·듀오톤이 카테고리답게) | ✅ | market |
| G5 | SHOULD | v15: 장 표지 사진은 주제에 맞게 — 같은 사진 두 번 없음, 한 출처로 표지를 모두 때우지 않음 | ✅ | 표지 [] · 가장 많은 출처 ('', 0) |
| G5 | 참고 | 같은 장면 type 이 이어지는 구간 — 하는 일이 바뀌었는데 화면이 같지 않나 | ✅ | [] |
| G5 | SHOULD | 스타일 조합: 한 스타일로만 만들지 않음 — 장면이 하는 일에 맞춰 섞음 (05 §0-1) | ✅ | 7종 ['?cutaway3d', 'data-report', 'explain-stage', 'hybrid-causal', 'paper-column |
| G5 | 참고 | 스타일 조합: 가장 많이 쓴 스타일의 몫·겹친 장면·같은 스타일 연속 | ℹ️ | explain-stage 0.58 · 겹침 0 · 최장 연속 2 |
| G5 | 참고 | 강조 횟수·강조가 겹친 장면 — 기억할 숫자·반전·결론에만 썼는지 (05 §0-1) | ✅ | 0번 [] · 겹친 장면 [] |
| G5 | SHOULD | 핵심 단어 띄우기에 문장을 쓰지 않음 — 자막과 같은 내용을 위에 반복하지 않음 (v3) | ✅ | [] |
| G5 | SHOULD | 그래픽 팩이 브랜드에 맞는 스타일 등록부 안 (styles/recipes) | ✅ | paper-sketch / 등록부 ['blueprint', 'clean-flat', 'clean-white', 'corkboard', 'crum |
| G5 | SHOULD | style-pick 기록 (상황에 맞춘 스타일 선택) | ⚠️ | python -m ytflow style-pick <프로젝트> |
| G5 | MUST | 연출 결정 기록: 영상 방향·장면마다 고른 것·버린 대안·근거·의도, 같은 상황 같은 선택 (decide, 05 §0-9) | ✅ | python -m ytflow decide <프로젝트> → 02_script/DIRECTION_LOG.md |
| G5 | SHOULD | edit-plan 기록 (메인·주제 레포에서 이 영상의 상황별 장면·기법을 채움) | ⚠️ | python -m ytflow edit-plan <프로젝트> → 02_script/EDIT_CONTEXT.md |

**참고**(ℹ️)는 실패가 아니라 측정값입니다 — 숫자를 맞추지 말고, 표시된 곳이 그 연출의 원리(manual/05 §0-0)에 맞는지 화면 확인(D3)에서 봅니다.
사람 눈 검사(EYE)는 manual/06-checklist.md 끝의 5가지를 확인하세요.
