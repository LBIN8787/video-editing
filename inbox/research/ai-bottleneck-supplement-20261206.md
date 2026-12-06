# AI 병목 편 보완 자료 (2026-12-06)

대상: `projects/20261203-market-deep-ai-bottleneck` (브랜치 `claude/ai-infra-bottleneck`, 대본 32장면, '방향 통과 · 그래픽 품질 기각' 뒤 인계 대기)
출처 조사: 칩 편(`projects/20261206-market-deep-chip-bottleneck`, 브랜치 `claude/chip-future-insight`)을 만들며 모은 것 중 **칩 밖(전력·데이터센터·랙·모델)과 칸 사이 비교** 부분. 사용자 지시(12-06): "지금 다룬 전체적인 내용은 AI 인프라 무엇이 가장 병목인가의 영상을 보완하는데 사용해라."

- 발언 원문(대본 줄 그대로): `projects/20261206-market-deep-chip-bottleneck/01_research/bites.md` (id: B·E·J·I)
- 숫자·출처·확인 상태: 같은 폴더 `factsheet.md` §1~3 (번호 [n])
- 팩트체크 기록: `02_script/factcheck.md`
- 인프라 전반 초안(전력·랙·모델까지 넣은 v1 대본): `02_script/script_v1_infra.md`

## 1. 그 편의 틀과 맞는 점
그 편의 잣대 '다시 넉넉해지기까지 몇 년 + 대신할 것'은 이번 조사 결론과 같습니다. 이번 조사가 더할 수 있는 것은 **왜 시계가 칸마다 다른가의 원리**와 **칩 제조 칸**입니다.

## 2. 장면별 보완안 (그 편 장면 번호 기준)

| 그 편 장면 | 지금 | 보완 | 근거 |
|---|---|---|---|
| #1·#29 나델라 쪽(전력) | 나델라 원본 하나 | ★칩을 파는 쪽도 같은 말: 젠슨 황(2026-04-15) "My point is that none of the bottlenecks last longer than a couple of years, two, three years, none of them. […] None of those things worry me. It's the stuff that's downstream from us. Energy policies … You can't create an industry without energy. […] More chip capacity, that's a 2-3 year problem. More CoWoS capacity, 2-3 year problem." — 칩·포장은 2~3년, 진짜 오래 걸리는 건 에너지. 그 편 결론('지금 가장 단단한 칸은 전력')을 칩 회사 수장이 받침. 단 엔비디아는 칩 병목을 작게 말할 이해관계 | 칩 편 bites.md J2 (jensen l.61~62) |
| #2~4 (모두가 모자란다 → 네 칸) | '모두 모자란다' 나열 | **원리 한 박자:** 젠슨 황 "If one particular component is too far away, the industry swarms it … notice people aren't talking very much about CoWoS anymore" — 몰려들면 풀리고, 풀리는 속도가 곧 '시계' | J1 (2026-04-15 드와케시) |
| #6~7 칩 칸 '1~2년' | 칩 **설계**만(엔비디아 vs 브로드컴, 대신할 회사) | ★가장 큰 빈칸. 칩은 설계와 **제조**가 다름 — 제조(EUV 장비) 시계는 2027~2030. ASML 본인(10/14 3분기 발표): "supply as currently planned for both 2027 and 2028 will not fully meet the demand", 2028 30% 넘게 증설 검토 · 인텔 CTO "Not 10X, but probably 2X" · 장비 주문 18개월 + 공장 → 10년대 말. 칸을 '칩 설계 1~2년 / 칩 제조 장비 2027~30'으로 나누거나 #19 시계표에 한 줄 | factsheet [9·11·32], I1·I4 |
| #12~13 메모리 | 메흐로트라 원본 + SK하이닉스 장기계약 | 인텔 CTO 원본 "the supply crunch is larger for memory today than it is for compute" (메모리를 만들지 않는 회사의 말 — 이해관계 균형) · 딜런 "There's nowhere to put the tools" (새 공장 2027 말~28) · SK하이닉스 '2029년까지 사실상 매진'(10/28 콜, 보도) · IDC 12/2 스마트폰 2026 약 11억(-14%, 메모리 부족 주원인) | I3·B5, [33·41] |
| #15~17 전력 | GE 베르노바 122GW 줄, 가설 6년 | 같은 채널의 **일론 머스크 원본** "The turbines are sold out through 2030" (2026-02-05, 막힌 곳은 날개 — 주조 회사 몇 곳뿐) · 지멘스 에너지 CFO 납기 "three years or more"(보도) · IEA(2026-04-16) 터빈·변압기와 첨단 칩 **둘 다** 빠듯 · LBNL(2026-06) 2030년 미국 전력의 11.8% | E1, [35·37·38] |
| #15 문구 점검 | — | GE 베르노바 '2032년'은 "sold multiple slots for '32 delivery" = 2032년 납품 자리를 **팔기 시작**, '2032년까지 매진' 아님. 그 편 #24 의 '2032년 인도' 표현 대조 | factcheck |
| #20~23 반대(파텔) | 파텔 원본 둘 + 돌아가는 길 | ★핵심 한 박자: 드와케시가 머스크의 '날개 2030년 넘어' 를 전하자 딜런 "That's great. There are so many other ways to make energy. Just be inefficient. It's fine." — 그 편 잣대의 '대신할 것'을 본인 목소리로 · 딜런 "Today, data centers are only 3-4% of the power of the US grid … The supply chains are just way simpler than chips." · "something like half of the capacity that's being added will be behind the meter" | B7·B8 |
| #23 '2028~29 ASML' | 파텔 말만 | 파텔 계산: EUV 약 3.5대(약 12억 달러)가 1GW(약 500억 달러)를 받침 · ASML 공식이 2027·28 부족을 인정해 **파텔 쪽 근거가 12월에 더 강해짐** | B3, [32] |
| #29 versus | 나델라 vs 파텔 | 가운데 '갈리는 곳' 문구 후보: **"그 칸을 대신할 길이 있나"** — 전기는 비효율적으로라도 길이 여럿, EUV 는 옛 공정으로 대신하면 전기·공간을 훨씬 더 먹어 다시 전력 칸이 좁아짐(딜런 l.238) | B8, dp_a l.236~238 |
| #30 가설이 틀린다면 | 자가 발전·터빈 줄 | 추가 신호: **ASML 의 2028년 EUV 생산 능력 결정**(4분기 실적, 2027년 1월 하순 예정·미공지) — 빨리 늘면 병목은 전력에 남고, 안 늘면 2028~29 장비로 | [32] |
| #30 '병목 ≠ 주가' 근처 | — | 값이 가리키는 병목: 딜런 "TSMC raising prices very slowly, but memory companies raising prices very quickly. Substrate companies raising prices very quickly." · 드와케시 글(7/29) 현물 컴퓨트 값 2월 바닥보다 40%+ — 모자란 칸일수록 값을 빨리 올림 | B10, [24] |

## 3. 그 편에서 고칠 것 (이번 조사로 알게 된 것)
- 표기: '드와르케시' → **드와케시**(Dwarkesh) 로 통일 확인.
- 젠슨 황 직함: 12월 현재 보도가 엇갈림 → 발언 날짜의 직함으로("당시 엔비디아 CEO").
- 인텔 견학 편은 촬영 2026년 중반, 10/22 는 공개일.

## 4. 원본 클립 (YouTube, PC clip-fetch 필요)
mDG_Hx3BSUE (딜런 3월: B3·B5·B7·B8) · aV26V1UvkJw (딜런 8월: B10) · BYXbuik3dgA (머스크) · Hrbq66XqtCo (젠슨 황) · frYSOKvNiiE (인텔). 대본엔 장 시작 시각만 있어 초 단위 구간은 받아쓰기로 정함.
