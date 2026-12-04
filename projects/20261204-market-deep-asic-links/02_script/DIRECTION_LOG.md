# 연출 결정 기록 — 20261204-market-deep-asic-links

여러 연출·편집·스타일 가운데 이것을 고른 근거와 의도 (manual/05 §0-9, docs/66). 렌더 전에 이 한 장으로 검토합니다.

**결과: 통과**

## 영상 방향

- 고른 것: **hybrid-causal — 원리 사슬형(템플릿 §2-1): 결론 발언(원본)으로 열고 계산 → 3D → 원문 → 원본으로 고리를 세운 뒤, 전은 같은 회사의 말과 행동, 결은 조건부 답**
- 왜: 질문이 '왜 메모리가 먼저 모자라나'라서 원리 사슬(병목 → HBM 장단 → SRAM 장단 → 연결)을 칩 안 그림으로 세우고, 같은 회사의 말(SRAM)과 행동(HBM 더)을 맞대야 한다
- 의도: 시청자는 글자 하나마다 모델 전체를 읽는다는 원리, HBM 이 칩 옆에 쌓이는 이유와 한계, SRAM 칩이 HBM 을 대신하기보다 일을 나누고 연결을 바쁘게 만든다는 것, 12월 18일 마이크론에서 볼 것을 들고 간다
- 버린 것: `docu` — 역사 사건용 — 이 편은 지금의 공학 원리와 회사 행동
- 버린 것: `news-desk` — 한 소식 한 장은 브리핑용
- 버린 것: `moneycrew` — 평면 인포그래픽만으로는 원본 발언·원문·칩 안 구조를 맞댈 수 없음
- 이 영상의 장면 어휘(닫힌 목록): bite, motionboard, zoomshot, cutaway3d, compare, checklist, bars, versus, chapter, outro
- 근거 문서: manual/templates/market-analysis.md, manual/09-market-daily.md#5-00, manual/09-market-daily.md#3-0-5, projects/20261203-market-deep-asic-makers/02_script/make_hybrid.py

## 장면마다

| 장면 | 상황 | 고른 것 | 추천(edit-plan) | 버린 것 | 왜 | 의도 |
|---|---|---|---|---|---|---|
| 1 | said | bite | cutaway3d → mechanism → motionboard | quote, motionboard, cutaway3d | 기-1 = 이름 있는 사람의 결론 발언 — 칩을 직접 만드는 회사의 CEO 가 '가장 빠른 HBM 도 한계'라고 스스로 말한 장면이 흥미(뜻밖)와 신뢰(당사자)를 함께 줌 | '왜 메모리가 병목인가'라는 영상 전체의 원리를 본인 목소리로 먼저 듣는다 |
| 2 | explain | motionboard | map_causal → analogy | map_causal | 발언 바로 뒤 낯선 말(디코드·메모리 대역폭)을 원인 → 결과 두 칸으로 — 쉬운 말 먼저(13 §5-1) | 가먼 말의 뜻과 아마존의 답(SRAM 칩)을 잡는다 |
| 3 | point | zoomshot | cutaway3d → mechanism → motionboard | quote, checklist, cutaway3d | 기-1 의 근거 — 발언을 회사가 글로 다시 쓴 1차 원문 | 말이 아니라 회사의 공식 문장임을 본다 |
| 4 | point | zoomshot | newspapers → quote | quote, checklist, newspapers | 기-2 부딪힘 = 결론(HBM 의 한계 → SRAM 칩)과 어긋나는 행동 하나 — 같은 회사가 같은 주에 HBM 을 더 산다는 보도 원문 | 'HBM 이 밀려나나, 더 커지나'의 긴장을 원문으로 |
| 5 | explain | motionboard | cutaway3d → mechanism → motionboard | kinetic | 기-3 질문 선언 + 결론 먼저(09 §5-00) + 기-4 판돈(한국 메모리 — HBM 이 곧 이야기라 자연스럽게) + 판가름 날짜 | 끝까지 들고 갈 질문 하나와 답의 윤곽 |
| 7 | explain | cutaway3d | zoomshot | compare, bars, zoomshot | 승-1 원리 사슬 1(무엇이 병목인가 — 템플릿 §2-1) — 숫자 없이 그림 먼저(13 §5-1): 메모리 → 좁은 길 → 계산하는 곳, 모델 덩어리가 천천히 지나는 동안 '기다리는 중', 닿을 때만 잠깐 '일하는 중', 시간 막대는 거의 회색 — 숫자(18,000 vs 70)는 끝에 한 번, 가설 표시 (다른 선택 이유: #2 는 가먼 발언을 원인 → 결과 한 줄로 줄여 두는 지도(카드), 여기는 '왜 기다리나'를 눈으로 이해시키는 설명 — 모델 덩어리가 좁은 길을 지나는 3D (템플릿 §2-2: 설명 = 그래픽)) | '기다린다'가 비유가 아니라 숫자로 250배임을 본다 |
| 8 | explain | cutaway3d | versus → bite → compare | motionboard, versus | 승-1 풀이 — '계산이 메모리를 기다린다'를 칩 안의 자리로: HBM → 칩 길에 데이터가 올 때만 계산 블록이 번쩍 (템플릿 §2 '쓴다' 1 — 어디에 있고 어떻게 이어지나) (다른 선택 이유: #7 은 가까이서 '모델' 덩어리 하나가 좁은 길을 지나는 동안의 기다림(한 사람·샷 road~count), 여기는 칩 전체 선에서 데이터가 오는 모습과 묶어 읽기·대화 기억(여러 사람·샷 wait·batch) — 같은 세트 다른 샷) | 메모리 벽을 글자가 아니라 눈으로 |
| 9 | point | zoomshot | cutaway3d → mechanism → motionboard | quote, checklist, cutaway3d | 승-1 확인 — 한 칩의 계산을 20년 추세로 넓히는 1차 원문(논문 초록), 연결까지 셋의 순서를 한 번에 | 병목의 순서(계산 > 메모리 > 연결)가 우연이 아니라 20년 추세임을 |
| 10 | said | bite |  | quote, motionboard | 승-1 의 현재형 근거 — 같은 CEO 가 다음 칩의 계산·메모리 길·용량 배수를 한 문장에 | 20년 추세가 2027년 칩에서도 이어진다는 것을 당사자 목소리로 |
| 11 | ratio | bars | map_causal → analogy | compare, map_causal | 승-1 확인 — 같은 단위(배수) 셋을 막대로, 목표·잣대 차이는 라벨과 말로 (다른 선택 이유: #7 은 칩 하나의 두 쪽(계산 vs 메모리)을 숫자 두 칸으로 맞대는 표, 여기는 다음 칩의 같은 단위(배수) 셋의 크기 비교라 막대) | 다음 칩에서도 계산 > 메모리 길 > 용량 순서 |
| 13 | explain | cutaway3d | cutaway3d → mechanism → motionboard | zoomshot, motionboard | 승-2 원리 사슬 2(HBM 의 장점과 한계는 어디서 오나) — 처음 듣는 말 넷(TSV·바닥 다이·인터포저·맞춤 HBM)이 한 장에 몰리고, 칩 둘레라는 '자리'가 한계의 이유라 3D (템플릿 §2 '쓴다' 1·2·3: 고객 몫 바닥 다이 = 금색) (다른 선택 이유: #8 은 칩 전체에서 계산이 기다리는 모습, 여기는 HBM 안(층·TSV·선·둘레·바닥 다이) — 다른 샷만 (같은 샷 되풀이 안 함)) | HBM 이 왜 칩 옆인지(선이 많아서), 왜 무한히 못 늘리나(둘레·높이), 맞춤이 어디서 생기나(바닥 다이)를 눈으로 |
| 14 | explain | motionboard | newspapers → quote | checklist, newspapers | 승-2 확인 — 맞춤 HBM 이 실제 고객(메타·엔비디아·아마존)과 메모리 회사 셋의 관계로 어떻게 나타나나, 보도는 '보도'로 (다른 선택 이유: #2·#5 는 원인 → 결과·질문 카드, 여기는 고객 ↔ 메모리 회사의 짝(누가 누구와)) | 한국 메모리 회사가 ASIC 과 이어지는 자리를 관계 한 장으로 |
| 16 | said | bite |  | quote, motionboard | 전-1 — 결론 발언의 바로 뒷부분: SRAM 의 장점과 대가를 같은 사람이 한 호흡에 | SRAM 이 공짜 해법이 아니라는 것을 당사자 목소리로 |
| 17 | explain | cutaway3d | versus → bars → compare | motionboard, versus | 전 원리 사슬 3(SRAM 의 장점과 대가는 어디서 오나) — 칩 안 메모리 → 작다 → 나눠 담기 → 칩 사이 연결, '자리와 연결'이라 3D (템플릿 §2 '쓴다' 1) (다른 선택 이유: #13 은 HBM 이 칩 옆에 붙는 구조, 여기는 메모리가 칩 안(SRAM)으로 들어가고 칩이 여러 개로 퍼지는 구조 — 다른 샷만) | SRAM 이 메모리 벽을 없애는 게 아니라 연결로 옮긴다는 것을 눈으로 |
| 18 | point | zoomshot | cutaway3d → mechanism → motionboard | quote, checklist, cutaway3d | 전-2 ③ 원리를 거꾸로 — SRAM 칩도 HBM 칩과 네트워크가 있어야 일한다는 1차 원문 (다른 선택 이유: #3 은 SRAM 이 병목을 없앤다는 문장, 여기는 SRAM 칩이 HBM 칩과 짝으로 일한다는 문장 — 같은 발표의 다른 곳) | 'SRAM 으로 글자를 쓰는 칩'이 실제로는 'HBM 칩과 짝'이라는 것 |
| 19 | say-vs-do | motionboard | newspapers → quote | versus, newspapers | 전-2 ① 말과 행동 — 같은 회사의 같은 주 발표·보도를 나란히, 전-3 갈리는 고리 한 줄 (다른 선택 이유: #14 는 관계 지도, 여기는 한 회사의 말과 행동 맞대기) | 'HBM 이 끝나나'에서 '일을 어떻게 나누나'로 질문이 바뀌는 순간 |
| 20 | compare | versus | newspapers → quote | newspapers | 전-3·두 시각 — 같은 질문(SRAM 이 HBM 을 대신하나)에 결론이 반대인 매체 vs 메모리 회사를 같은 무게로, 이해관계·시점을 말로 | '어디서 갈리나'(빠른 답의 몫)를 가져간다 |
| 21 | said | bite | bite → footage → quote | quote, motionboard | 승-4 끝 고리(연결) — 메모리 벽의 다음 장을 연결 회사 CEO 본인이, 1편 끝 발언(m_next)과 다른 구간 | 병목이 메모리에서 연결로 옮겨 간다는 것을 당사자 목소리로 |
| 22 | explain | motionboard | cutaway3d → mechanism → motionboard | cutaway3d | 승-4 다리 — 병목 셋의 순서를 화살표 하나로, 연결의 물리는 구리 벽 편으로 넘김(같은 이야기 되풀이 안 함) (다른 선택 이유: #19 는 말과 행동, 여기는 병목 셋의 순서(화살표 사슬)) | 계산 → 메모리 → 연결 사슬 전체를 한 장에 |
| 23 | explain | motionboard | map_causal → analogy | map_causal | 결-1·2 — 기-3 질문을 같은 말로 다시 묻고 조건 두 갈래로 답, 갈래마다 원리에서 나온 이유 (다른 선택 이유: #5 는 질문 선언, 여기는 같은 질문에 대한 조건부 답) | 처음 질문에 대한 답 한 장 |
| 24 | say-vs-do | checklist | bars → versus → bignum | bars | 결-3 판가름 — 날짜·기준선이 있는 줄만, 각 줄이 갈리는 고리(창고 vs 빠른 답)의 어느 쪽인지 말로 (다른 선택 이유: #19 는 말과 행동 두 덩어리를 맞대는 무대, 여기는 같은 무게의 확인 항목을 날짜 기준으로 하나씩 — 맞대기가 아니라 목록) | 12월 18일 아침 무엇을 보면 되는지 |
| 25 | say-vs-do | checklist | bite → footage → quote | bite | 결-4 약점 — 창고 쪽·빠른 답 쪽·값 쪽에 반례를 하나씩 (다른 선택 이유: #24 는 날짜가 있는 확인 항목, 여기는 서로 다른 반례 셋 — 목록) | 한쪽 편이 아닌 위험을 함께 |
