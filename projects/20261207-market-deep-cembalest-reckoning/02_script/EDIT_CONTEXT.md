# 편집 맥락 — 20261207-market-deep-cembalest-reckoning

**S5 연출 선택** · [표현 방식과 인포그래픽 레퍼런스](../../../manual/12-visual-storytelling.md)로 장면의 표현 방식을 고른다. 행동 중심 장면은 [대본별 화풍과 움직임](../../../docs/42-script-to-motion.md)에 따라 시작 상태, 변화가 일어나는 말, 도착 상태와 다음 컷의 첫 자세를 기록한다. D3에는 이 장면들이 이어지는 동영상과 화풍 승인 범위를 함께 제시한다.


> 자동 생성 (python -m ytflow edit-plan). 고치지 말고 메인(manual/·manual/situations.yaml·styles/techniques.yaml)이나 주제 레포(topics/market/topic.yaml)를 고친 뒤 다시 만드세요.

**층:** 메인 → 주제 `market` (주식 · 시장) → 영상 `20261207-market-deep-cembalest-reckoning`

## 1. 메인에서 물려받는 것 (모든 영상)
- 영구 원칙 = `manual/README.md` §3 (진짜 금지) · 규칙의 네 층 = §3-1 (스타일 기본값·실험 기록은 금지 아님)
- 작업 절차 8단계 + check 게이트 G0~G8 = `manual/README.md` §2
- 인트로 없음·미주일기 문법·길이는 종류·대본이 정함 = README §2-1·§2-3·§2-4 · 말하는 것이 화면에 생긴다 (작업 기준)

### 영구 원칙 (요약)
- 0. 목적은 정보 전달이 아니라 정보 이해입니다. 시청자는 비전공자이고, 이미 안다고 전제하지 않습니다. 숫자·용어만 말하면 무엇을 뜻하는지 머릿속에 그려지지 않으니, 그래픽으로 이미지를 잡아 주고
- 1. 말하는 내용이 그 순간 화면에 생기고 바뀝니다. 슬라이드쇼처럼 넘기거나 한꺼번에 놓지 않습니다. 정적이라는 지적의 답은 카메라가 아니라 내용이 생기는 것입니다.
- 2. 화면은 박자가 하는 일로 고릅니다. 근거는 실제 자료(발언 영상 > 문서·사진), 이해는 대사의 동사를 연기하는 그래픽, 여러 항목을 한눈에 볼 때는 카드, 이야기는 삽화. 장면 종류를 고정하
- 3. 장면마다 고른 이유를 먼저 적고 그 근거로 화면을 고릅니다. 이전 편 장면을 끼워 맞추지 않습니다.
- 4. 강조와 장식은 아낍니다. 큰 글씨·효과는 정말 중요한 곳에만, 자막과 같은 문장을 화면에 다시 쓰지 않고, 사족(구석 꼬리표·출처 상자·메타 설명)을 붙이지 않습니다. 배경음은 사용자가 완성본
- 5. 스타일은 편마다 바꾸지 않고, 고칠 때는 지적받은 것만 고칩니다. 다른 개선은 제안만 합니다.
- 6. 업로드 전에 겹침·싱크·화면과 말의 일치를 검수합니다.

## 2. 주제 `market` 가 바꾸는 것
- 매뉴얼: manual/03-market.md, manual/09-market-daily.md · 화면 개성: 시장 대시보드 (05 §0-7)
- 스타일 기본값 (금지 아님): `zoom: off`, `camera: calm`, `bgm: none`, `motion_beats: True`
- 이 주제에서 기본으로 쓰지 않는 기법: parallax-photo, pull-back, whip-pan, zoom-into
- 더한 상황: explain-market, say-vs-do, hub-event, earnings, call-bite, next-week · 바꾼 상황: metric · 뺀 상황: ai-ask, command

## 3. 상황 → 화면 (이 주제의 유효 표)
| 상황 | 출처 | 1순위 → 2순위 장면 | 연출 기법 (상태) | 피할 것 |
|---|---|---|---|---|
| 장면을 연다 (사람·장소·날짜) | 메인 | kb → footage → stage | draw-on(있음) | 글자 카드로 열기 |
| 질문·명제 한 줄을 던진다 | 메인 | card_type → chapter | split-reveal(비슷한 것 있음) | 그림을 억지로 넣기 |
| 누가 말했다 | 메인 | bite → footage → quote | j-l-cut(후보), rough-highlight(비슷한 것 있음) | 내레이션으로만 전하기 |
| 원인 → 결과를 잇는다 | 메인 | map_causal → analogy | draw-on(있음), spotlight(있음), match-move(후보) | 장면마다 새 도식 (같은 칸 위치 유지) |
| 어디서 어디로 움직였다 | 메인 | journey → usmap | motion-path(비슷한 것 있음), draw-on(있음) | 표로 보여 주기 |
| 숫자·지표가 움직였다 | 주제가 바꿈 | bignum → chart → bars | count-up(있음), scramble(후보) | 손그림 가짜 그래프, 말한 숫자가 화면에 없는 것 |
| 둘을 비교한다 | 메인 | versus → bars → compare | split-screen(비슷한 것 있음), chart-morph(후보) | 숫자 나열 |
| 비율·규모를 느끼게 한다 | 메인 | people → isotype → parking | stagger(있음), chart-morph(후보) | 퍼센트 글자만 |
| 시간 순서 | 메인 | timeline → checklist | stagger(있음), motion-path(비슷한 것 있음) | 연도만 나열 |
| 보도·매체가 어떻게 다뤘나 | 메인 | newspapers → quote | split-screen(비슷한 것 있음), rough-highlight(비슷한 것 있음) | 매체 판단을 단정 |
| 순위가 바뀌었다 | 메인 | bars → chart | bar-race(후보), count-up(있음) | 순위표를 글로 |
| 바뀌었다·변했다 (동사) | 메인 | stage → analogy → shape | morph(후보), match-move(후보) | 바뀐 전후를 글자로만 |
| 화면의 한 곳을 가리킨다 | 메인 | zoomshot | rough-highlight(비슷한 것 있음), spotlight(있음) | 줌 3번 이상 |
| 꼭 기억할 한 문장 (결론·훅) | 메인 | kinetic → card_type → recap | split-reveal(비슷한 것 있음), match-move(후보) | 영상 내내 키네틱, 자막과 같은 문장 다시 쓰기 |
| 상황을 쉽게 풀어 준다 (원리·구조·누가 무엇을 누구에게) | 메인 | motionboard → spread → share → afterline | motionboard(있음), spread(있음), share(있음), afterline(있음) | 글·숫자 카드만으로 설명, 'PPT 도형' 같은 평면 도식 |
| 구조·공간·안쪽을 보여 준다 (무엇이 어디에 있고 어떻게 이어지나) | 메인 | cutaway3d → mechanism → motionboard | spotlight(있음), draw-on(있음) | 부품 이름을 글씨 카드·목록으로만 나열, 근거 없는 수치를 3D 에 붙이기 |
| 시장 구조를 쉽게 풀어 준다 | 주제가 더함 | motionboard → spread → share → afterline | motionboard(있음), spread(있음), share(있음), afterline(있음) | 용어 풀이를 글 카드로만 |
| 말과 행동을 맞댄다 | 주제가 더함 | versus → bite → compare | split-screen(비슷한 것 있음), rough-highlight(비슷한 것 있음) | 한쪽만 크게 |
| 시장을 흔든 사건과 파급 | 주제가 더함 | map_causal → kb → chart | draw-on(있음), spotlight(있음), match-move(후보) | 사건을 따로 떼어 나열 |
| 실적·가이던스 | 주제가 더함 | bars → versus → bignum | count-up(있음), chart-morph(후보) | 숫자 표를 통째로 |
| 어닝콜·기자회견 발언 | 주제가 더함 | bite → quote | j-l-cut(후보), rough-highlight(비슷한 것 있음) | 번역만 읽기 |
| 다음 주 볼 일정 | 주제가 더함 | timeline → checklist | stagger(있음) | 일정 나열만 |

## 4. 이 영상에서 찾은 상황 (장면 33개 · 상황을 찾은 장면 88% · 지금 장면 종류가 추천과 맞는 비율 41%)

| 장면 | 지금 | 상황 | 추천 장면 | 기법 |
|---|---|---|---|---|
| 1 | bite | 누가 말했다 | bite → footage → quote | j-l-cut(후보), rough-highlight(비슷한 것 있음) |
| 2 | bite | (못 찾음) | | |
| 3 | versus ⚠ | 질문·명제 한 줄을 던진다 | card_type → chapter | split-reveal(비슷한 것 있음) |
| 4 | chapter | 질문·명제 한 줄을 던진다 | card_type → chapter | split-reveal(비슷한 것 있음) |
| 5 | bite | 누가 말했다 | bite → footage → quote | j-l-cut(후보), rough-highlight(비슷한 것 있음) |
| 6 | zoomshot ⚠ | 숫자·지표가 움직였다 | bignum → chart → bars | count-up(있음), scramble(후보) |
| 7 | bars ⚠ | 시간 순서 | timeline → checklist | stagger(있음), motion-path(비슷한 것 있음) |
| 8 | bars | 숫자·지표가 움직였다 | bignum → chart → bars | count-up(있음), scramble(후보) |
| 9 | bars ⚠ | 장면을 연다 (사람·장소·날짜) | kb → footage → stage | draw-on(있음) |
| 10 | zoomshot ⚠ | 숫자·지표가 움직였다 | bignum → chart → bars | count-up(있음), scramble(후보) |
| 11 | chapter | 시간 순서 | timeline → checklist | stagger(있음), motion-path(비슷한 것 있음) |
| 12 | bite ⚠ | 질문·명제 한 줄을 던진다 | card_type → chapter | split-reveal(비슷한 것 있음) |
| 13 | zoomshot ⚠ | 장면을 연다 (사람·장소·날짜) | kb → footage → stage | draw-on(있음) |
| 14 | bars | 숫자·지표가 움직였다 | bignum → chart → bars | count-up(있음), scramble(후보) |
| 15 | zoomshot ⚠ | 숫자·지표가 움직였다 | bignum → chart → bars | count-up(있음), scramble(후보) |
| 16 | motionboard ⚠ | 원인 → 결과를 잇는다 | map_causal → analogy | draw-on(있음), spotlight(있음), match-move(후보) |
| 17 | chapter | 장면을 연다 (사람·장소·날짜) | kb → footage → stage | draw-on(있음) |
| 18 | bite ⚠ | 둘을 비교한다 | versus → bars → compare | split-screen(비슷한 것 있음), chart-morph(후보) |
| 19 | zoomshot ⚠ | 둘을 비교한다 | versus → bars → compare | split-screen(비슷한 것 있음), chart-morph(후보) |
| 20 | bars | 둘을 비교한다 | versus → bars → compare | split-screen(비슷한 것 있음), chart-morph(후보) |
| 21 | chapter | 누가 말했다 | bite → footage → quote | j-l-cut(후보), rough-highlight(비슷한 것 있음) |
| 22 | bite | (못 찾음) | | |
| 23 | bars | 숫자·지표가 움직였다 | bignum → chart → bars | count-up(있음), scramble(후보) |
| 24 | checklist ⚠ | 장면을 연다 (사람·장소·날짜) | kb → footage → stage | draw-on(있음) |
| 25 | chapter | 보도·매체가 어떻게 다뤘나 | newspapers → quote | split-screen(비슷한 것 있음), rough-highlight(비슷한 것 있음) |
| 26 | bite | (못 찾음) | | |
| 27 | motionboard ⚠ | 숫자·지표가 움직였다 | bignum → chart → bars | count-up(있음), scramble(후보) |
| 28 | bars ⚠ | 장면을 연다 (사람·장소·날짜) | kb → footage → stage | draw-on(있음) |
| 29 | chapter | 누가 말했다 | bite → footage → quote | j-l-cut(후보), rough-highlight(비슷한 것 있음) |
| 30 | bite | (못 찾음) | | |
| 31 | versus ⚠ | 어닝콜·기자회견 발언 | bite → quote | j-l-cut(후보), rough-highlight(비슷한 것 있음) |
| 32 | checklist ⚠ | 숫자·지표가 움직였다 | bignum → chart → bars | count-up(있음), scramble(후보) |
| 33 | outro ⚠ | 숫자·지표가 움직였다 | bignum → chart → bars | count-up(있음), scramble(후보) |

⚠ = 지금 장면 종류가 상황의 추천 목록에 없음 — 틀린 게 아니라 다시 볼 곳. 기법이 '후보'면 아직 렌더러에 없음.

## 5. 글씨 카드로 끝나는 설명 — 그림을 더할 곳 (0곳, manual/05 §0-10)

없음 — 설명 박자가 모두 그림·모션그래픽·자료 화면으로 채워져 있음.
