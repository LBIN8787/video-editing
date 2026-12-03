# 팩트시트 — 마벨 머피 '구리 벽': AI 데이터센터는 언제, 왜 랙 안까지 빛으로 바꾸나 (2026-12-03 작성)

시간대: 미국 날짜(현지, 미국 동부 ET)와 한국 날짜(KST)를 따로 적음. 마벨·크리도 실적은 **미국 12월 1일(화) 장 마감 뒤** = 한국 12월 2일(수) 아침(마벨 콜 4:30PM ET = 06:30 KST · 크리도 콜 2PM PT = 07:00 KST). GTC 기조연설은 미국 산호세 현지 날짜.
확인 표시: ✅ 1차 원문 확인 · 💭 인사이트(이름 있는 사람의 판단, 원문 확인) · 💬 이 채널 해석·가설 · ⚠️ 확인 못 함(영상에 안 쓰거나 표시하고 씀)
원인 종류: 실적(마벨·크리도 12/1) · 전망(CEO 발언·로드맵) · 보고서(엔비디아 공식 블로그)

## 자료 지도 (날짜 순)
| 날짜(현지) | 종류 | 자료 | 숫자·발언 | 의미 |
|---|---|---|---|---|
| 2024-03-18 | 발언 | 젠슨 황 GTC 2024 기조연설 (NVIDIA 공식 https://www.youtube.com/watch?v=Y2F8yisiS6E , 47:48~48:27) | 💭 "5,000 NVLink cables in total two miles … if we had to use optics … transceivers and retimers alone would have cost 20,000 watts, two kilowatts(말실수 — 바로 뒤 '20 kilowatts') … save the 20 kilowatts for computation. This entire rack is 120 kilowatts" | 구리를 쓴 이유 = 전력: 빛이면 랙 전력의 6분의 1이 변환 부품에 |
| 2024-10-15 | 보고서 | 엔비디아 블로그(OCP 기여) | ✅ GB200 NVL72 "over 5,000 active copper cables", GPU 사이 1.8TB/s | 같은 숫자 공식 확인 |
| 2025-03-18 | 발언 | 젠슨 황 GTC 2025 기조연설 (NVIDIA 공식 https://www.youtube.com/watch?v=_waPvOwL9Z8 , 1:34:09~1:34:46) | 💭 "the connection on scale up is copper. We should use copper as far as we can, and that's, you know, call it a meter or two … very high reliability, very good energy efficiency, very low cost" · 1:38:11 "every GPU would have six transceivers … 180 watts per GPU and $6,000 per GPU … 6 million transceivers times 30 watts, 180 megawatts" | 구리가 닿는 거리 = 1~2m · 스케일아웃 광의 전력 |
| 2025-03-18 | 보고서 | 엔비디아 보도자료(실리콘 포토닉스 스위치) | ✅ CPO "4x fewer lasers to deliver 3.5x more power efficiency" | 빛 쪽 반격: 칩 옆 광학으로 전력 감소 |
| 2025-08-18 | 보고서 | 엔비디아 블로그(CPO) | ✅ 꽂는 모듈 "often 30W per interface", CPO "as low as 9W" | 가설 계산 비율의 근거 |
| 2025-09-04 | 발언 | 빌 브레넌 CNBC (CNBC Television https://www.youtube.com/watch?v=ya3tAioj8Ls , 1:45~2:39, 3:30~3:41) | 💭 "a market that was one choice or another, passive copper or optical … What we've done is extend the life of copper … first and foremost reliability … one connection … can take the entire cluster down … power efficiency … system cost benefits … compared to optical" · "twice as energy efficient or half the power for a given link"(광 대비) | 구리 쪽 행동 당사자의 근거 셋 |
| 2026-03-04 | 발언 | 혹 탄(브로드컴 CEO) FY26 1분기 콜 (https://www.fool.com/earnings/call-transcripts/2026/03/04/broadcom-avgo-q1-2026-earnings-call-transcript/) — 11/28 편 팩트시트에서 확인 | 💭 "especially in scale up, as long as possible"(직접 구리) · "CPOs will come in its time. Not this year, maybe not next year." · "As we next step up to 400G SerDes in 2028, our XPU customers will likely continue to stay on direct attached copper." | 반: 2028년에도 구리 — 틀리는 경우 칸에 씀 |
| 2026-03-16 | 발언 | 젠슨 황 GTC 2026 기조연설 (NVIDIA 공식 https://www.youtube.com/watch?v=jw_o0xr8MWU , 1:37:09~1:37:32, 1:38:49~1:39:45) | 💭 "is NVIDIA going to copper scale up or optical scale up? We're going to do both … NVLink 144 with Kyber … NVLink 72 plus optical to get to NVLink 576" · "Kyber, which is copper scale up. We will also have Kyber CPO scale up. So for the first time, we will scale up with both copper and co-packaged optics … is copper going to still be important? The answer is yes … scale up optical? Yes … We need a lot more capacity for copper … optics … CPO" | 전(轉): 구리를 지켜 온 사람이 '둘 다' |
| 2026-03-16 | 보고서 | 엔비디아 블로그(Vera Rubin POD) | ✅ NVL576 "will combine eight separate MGX NVL racks, each with 72 Rubin Ultra GPUs" · "copper and direct optical connections" · Kyber "direct optical interconnects for rack-to-rack scale-up" · NVL72 "5,000 copper cables over two miles" | 빛이 들어오는 자리 = 랙과 랙 사이의 스케일업 |
| 2026-08-14 | 발언 | 짐 앤더슨 CNBC Mad Money (Coherent 공식 https://www.youtube.com/watch?v=3ErU8rSupu4 , 3:46~4:05) | 💭 "it's really just driven by physics … as you increase the data rate you can't transmit that much data using copper and you have to switch to optical … most power efficient fastest way" | 찬: 물리 법칙 |
| 2026-08-27 | 실적 | 마벨 FY27 2분기 콜 (https://www.fool.com/earnings/call-transcripts/2026/08/31/marvell-mrvl-q2-2027-earnings-call-transcript/) | 💭 "customers are initially deploying copper interconnect for scale-up networking" · "aggressively planning scale-up optics deployment starting as early as next year" · "both technologies coexisting" | 찬, 단 공존 |
| 2026-11-02 | 발언 | 맷 머피 CNBC Squawk (Marvell 공식 https://www.youtube.com/watch?v=loT1JN6_V1g , 5:07~5:17 · 5:46~5:59) | 💭 "the transition with what we call the copper wall going from scale out optics to scale up optics" · "When scale up hits, the end demand … all these systems need to come together for optical connectivity on scale up and inside the rack … agnostic of any kind of supply demand perturbations" | 영상의 출발점 |
| 2026-11-04 | 실적 | 코히런트 FY27 1분기 콜 (https://www.fool.com/earnings/call-transcripts/2026/11/05/coherent-cohr-q1-2027-earnings-call-transcript/) | 💭 앤더슨 "We expect pluggable transceivers to remain the dominant form factor for scale out networks over the coming years" · "We will definitely see CPO in scale up" · "If not, by the end of calendar 27, I think we will certainly see deployment in the early part of 2028" · "it is the conversion of the copper links to optical over time" | 찬: 스케일업 CPO 2027 말~2028 초 |
| 2026-12-01 | 실적 | 마벨 FY27 3분기 보도자료 (https://investor.marvell.com/news-events/press-releases/detail/1045/marvell-technology-inc-reports-third-quarter-of-fiscal-year-2027-financial-results-and-provides-update-on-lumentum-transaction) | ✅ 매출 31.55억 달러(+52%) · 데이터센터 26.504억(+75% 전년, +22% 전분기) · 4분기 가이던스 39억 ±5% · 비GAAP 매출총이익률 58.4%(4분기 59.0~60.0%) · 💭 "AI-related bookings remain exceptionally strong" | 숫자는 빛 쪽 회사의 성장 |
| 2026-12-01 | 실적 | 마벨 FY27 3분기 콜 (모틀리풀 녹취 12/02 · SEC 425) | 💭 머피 "Instead, optics will need to be integrated much closer to the XPU and switch. The transition from copper to optics in scale-up networks is happening now. While copper and optical will coexist for a period of time, customers are already planning aggressive optical deployments beginning as early as next year" · "We now expect our scale-up optics revenue to exceed a $1 billion annual run rate by the end of fiscal 2028 … growing to multiple billions of dollars in fiscal 2029" · Q&A(멜리어스 라이체스) "scale-up optics, which is literally a business where our revenues are effectively zero today" · "a vast range of programs are going to be ramping next year, starting at the beginning of the year" · "you're going from zero to effectively a billion-dollar run rate" | 찬의 시간표: 지금 0 → FY28 말 연 10억 |
| 2026-12-01 | 실적 | 크리도 FY27 2분기 8-K (https://www.sec.gov/Archives/edgar/data/0001807794/000162828026076473/credoq22027ex-991.htm) | ✅ 매출 5.402억 달러(+101.5% 전년, +12.8% 전분기) · 3분기 가이던스 6.45~6.55억 · 비GAAP 매출총이익률 67.6% · 💭 브레넌 "highly reliable, high-performance and energy-efficient copper and optical connectivity solutions … improve the economics of AI" | 구리 쪽의 행동(매출 두 배) — 단 크리도도 구리·광 둘 다 팜 |
| 2026-12-01 | 실적 | 크리도 FY27 2분기 콜 (모틀리풀 녹취 12/02, 전사 오류 표시 있음) | 💭 브레넌 "So our optics business will grow more than 10x this year, where AEC is going to be somewhere in the 50% to 60% range" · "AECs is always going to be favored for short connections" · "We are enabling customers to extend the use of copper within the rack" · "For connections up to 7 meters, copper pluggable AECs offer compelling reliability and power efficiency" · "shipping approximately 1 million cables" · "We expect scale-up to become our largest addressable connectivity market over time" · "So we see AECs growing, but we see optics growing faster" · "During Q2, one of our largest customers accelerated demand, representing approximately 50% of total revenue" · CFO "Our top 3 end customers each came in at or greater than 10% of revenue in Q2" | 구리의 자리(7m 안)와 단서 — +101.5% 는 회사 전체, 구리 AEC 는 올해 +50~60%, 광 10배+ |

## 매체 프레임
| 매체 | 제목·강조점 | 입장 | 빠진 것 |
|---|---|---|---|
| CNBC(11/2, 마벨 공식 업로드) | 인수 + '구리 벽'은 진행자 질문에 대한 짧은 답 | 낙관(빛) | 구리 벽이 어디에 서는지(거리·묶음) |
| CNBC(2025-09, 브레넌) | '구리의 수명을 늘렸다', AEC 가 광보다 전력 절반 | 낙관(구리) | 7m 너머는? |
| The Register(2026-04, 2차) | 젠슨 황 "both" 인용 | 중립 | — (원본으로 대체) |
| 💬 자료를 엮으면 보이는 것 | 머피의 '전환이 지금'과 크리도 +101.5% 는 맞서 보이지만, 젠슨 황 GTC 2025('1~2m')·2026('둘 다')·엔비디아 블로그(576 = 72×8 구리+광)를 붙이면 둘은 다른 자리(랙 안 vs 랙 넘어)를 말함 | | |

## 인사이트
| 누가 | 판단 | 입장 | 근거 | 반박·한계 |
|---|---|---|---|---|
| 💭 맷 머피 (마벨 CEO, 해외) | 스케일업도 구리 → 빛, '구리 벽', 전환은 지금 | 낙관(빛) | 11/2 CNBC 원본 · 12/1 콜 · 데이터센터 +75% | 본인 말로 스케일업 광 매출 지금 '사실상 0' · '한동안 공존' |
| 💭 짐 앤더슨 (코히런트 CEO, 해외) | 물리 법칙상 랙 안도 빛, 스케일업 CPO 2027 말~2028 초 | 낙관(빛) | 8/14 원본 · 11/4 콜 | 스케일아웃은 꽂는 모듈이 계속 주류(형태에서 갈림) |
| 💭 젠슨 황 (엔비디아 CEO, 해외) | 구리를 갈 수 있는 데까지(1~2m) — 그리고 2026년엔 '둘 다' | 중립(둘 다) | GTC 2024·2025·2026 원본 · NVL576 블로그 | 엔비디아는 구리·광 모두의 최대 고객 — 둘 다 늘린다는 말은 공급망을 향한 말이기도 함 |
| 💭 빌 브레넌 (크리도 CEO, 해외) — 반 | 구리의 수명을 늘렸다(신뢰성·전력·값), 7m 까지는 AEC | 우려(빛 과속) / 구리 낙관 | 2025-09 CNBC 원본 · 12/1 콜 · 매출 +101.5% | 본인도 '광이 더 빨리 큰다', 한 고객 약 50% |
| 💭 혹 탄 (브로드컴 CEO, 해외) — 반 | 스케일업은 가능한 오래 구리, 2028년 400G 에서도 직접 구리 | 우려(빛 과속) | 2026-03-04 콜 녹취 | 영상 원본 없음 → 대사로만 |
| (국내) | 공시로 확인된 한국 공급 관계 없음 → 국내 시각 인용 안 함 | | | |

## 주장 해부
**A. 머피·앤더슨의 사슬 (찬 — 빛):** 신호 속도↑ → 구리 닿는 거리↓ → 묶는 GPU↑(스케일업) → 랙 안도 빛 → 빛 회사가 받는다.
- 받침 ✅: 젠슨 황도 구리 거리를 '1~2m'로 인정 · 마벨 '스케일업 광 FY28 말 연 10억' · 코히런트 'CPO 스케일업 분명히' · 엔비디아 576 묶음은 랙 사이를 빛으로.
- 어긋남 ✅: 머피 본인 '지금 사실상 0'·'공존' · 크리도 구리 매출 +101.5%.
**B. 젠슨 황(2024·25)·브레넌의 사슬 (반 — 구리):** 빛 = 전기↔빛 변환 부품 → 전력·값·고장 → 1~2m(AEC 7m) 안에서는 구리가 이김 → 랙 안은 구리.
- 받침 ✅: 20kW/120kW · 트랜시버 30W·GPU 당 180W · 브레넌 '광 대비 전력 절반' · 크리도 매출 두 배.
- 어긋남 ✅: CPO 9W(30W 대비) — 전력 차이가 줄어듦 · 젠슨 황 2026 '스케일업도 빛'.
**갈리는 고리:** 두 사슬은 '랙 안(칩 옆)까지 빛이 언제 들어오나'에서 갈린다 💬. 랙 사이 스케일업(576 = 72×8, 구리와 직접 광)은 이미 계획에 있고, 머피의 '구리 벽'은 그다음 단계 — 'inside the rack'(11/2), 'integrated much closer to the XPU'(12/1). 판가름 숫자: 마벨 스케일업 광 매출(지금 0 → 내년 초부터 → FY28 말 연 10억 달러 속도).

## 직접 계산 (💬 가설, 영상에서 '가설'로 밝힘)
- 20kW ÷ 120kW = 16.7% ≈ 6분의 1 (젠슨 황 숫자 그대로 — 계산만).
- (영상에서 뺌) CPO 비율 대입 20kW × 9/30 = 6kW: 젠슨 황 숫자는 '트랜시버와 리타이머' 합이고, 20kW ÷ 케이블 5,000 = 케이블당 4W 라 '연결당 30W' 기준과 맞지 않음 — 같은 대역폭당 전력 비로만 읽을 수 있어 가설이 약함(근거 검수). Fable 도 숫자 과밀로 지적 → 영상은 원문 '30W → 9W' 만 보여 주고 '구리 쪽 근거가 약해진다'까지만 말함.
- 576 ÷ 72 = 8 (랙 대수, 엔비디아 블로그 'eight separate … racks, each with 72' 와 일치 ✅).

## 신호 (날짜·기준선)
- 마벨 스케일업 광 매출: 2026-12-01 '사실상 0' → 마벨 회계 2028년 말(2028-01 말, 💬 회계연도 끝은 1월 마지막 토요일 근처 — 직전 연도 종료일 2026-01-31 로 추정) 연 10억 달러 속도.
- 크리도: AEC vs 광 성장 속도, 한 고객 약 50% 비중 — 다음 분기 실적(3분기 가이던스 6.45~6.55억).
- 엔비디아 576 묶음 실제 출하 — 날짜 공식 문장 없음(⚠️ 루빈 울트라 시스템 '2027년 하반기'는 GTC 2025 블로그, 576 시점은 2차 보도뿐 → 영상은 날짜 없이 '언제 실제로 내놓는지').
- 코히런트 스케일업 CPO 첫 배치: 2027년 말~2028년 초(앤더슨).

## 틀리는 경우
- 구리 기술이 2~3m 를 더 가면(예: 혹 탄 '2028년 400G 에서도 직접 구리') → 랙 2~3대도 구리, 벽이 밀림.
- CPO 신뢰성·수리 문제 → 브레넌의 '신뢰성'이 더 오래 이김.
- 가설 6kW: 자리(스케일아웃) 비율을 랙 안에 댄 한계.

## 파급 경로
- 묶음 크기↑ → 랙 사이 스케일업 빛↑ → 마벨·코히런트·루멘텀(레이저) / 랙 안 구리 유지 → 크리도 AEC·구리 케이블. 둘 다 늘 수 있음(젠슨 황 '셋 다 더 필요').

## 주의할 점
- 젠슨 황 GTC 2024 원본에 '2 kilowatts' 말실수 — 자막은 앞뒤 문장('20,000 watts'·'20 kilowatts')을 따르고 라벨에 밝힘.
- 크리도 '한 고객 약 50%'(브레넌)와 '상위 3곳 각 10% 이상'(CFO)은 다른 문장 — 영상은 '한 고객이 매출의 약 50%'만.
- 크리도 콜 녹취는 모틀리풀 전사(오류 표시 있음) — 숫자는 8-K 우선.
- 투자 권유 금지: 종목은 '볼 숫자'로만.

## 영상 소스
| 키 | 영상 | 채널(권리) | 공개(현지) | 쓴 구간 |
|---|---|---|---|---|
| murphy_wall | Matt Murphy joins Lumentum's Michael Hurlston on CNBC's Squawk on the Street https://www.youtube.com/watch?v=loT1JN6_V1g | Marvell Technology 공식 (회사) | 2026-11-02 | 5:06.6~5:17.8 |
| murphy_pull | 같은 영상 | 같음 | 2026-11-02 | 5:45.5~6:00.0 |
| anderson_phys | Coherent Mad Money https://www.youtube.com/watch?v=3ErU8rSupu4 | Coherent Corp. 공식 (회사) | 2026-08-14 | 3:46~4:05 |
| jensen_meter | GTC March 2025 Keynote https://www.youtube.com/watch?v=_waPvOwL9Z8 | NVIDIA 공식 (회사) | 2025-03-18 | 1:34:06~1:34:45 |
| jensen_spine | GTC March 2024 Keynote https://www.youtube.com/watch?v=Y2F8yisiS6E | NVIDIA 공식 (회사) | 2024-03-18 | 47:46~48:27 |
| brennan_copper | Brennan: Center stage for us is the AI build out, no question https://www.youtube.com/watch?v=ya3tAioj8Ls | CNBC Television (방송) | 2025-09-04 | 1:45~2:39 |
| jensen_both | NVIDIA GTC Keynote 2026 https://www.youtube.com/watch?v=jw_o0xr8MWU | NVIDIA 공식 (회사) | 2026-03-16 | 1:38:49~1:39:45 |
| jensen_576 | 같은 영상 | NVIDIA 공식 (회사) | 2026-03-16 | 1:37:08~1:37:32 |
- 찾아본 곳·못 찾은 것: 마벨·크리도 12/1 실적 콜 목소리는 회사 웹캐스트 재생기라 구간 받기 안 함 → 녹취 원문으로. 크리도 브레넌 2026-03 CNBC(LgUsaUeIK2Q)는 자막 받기 429 로 확인 못 함 → 2025-09 판 사용(같은 주장). 혹 탄은 영상 원본 없음 → 대사로만(틀리는 경우). 젠슨 황 컴퓨텍스 2026 '빛은 필요한 곳에, 구리는 쓸 수 있는 곳에'는 2차 인용뿐 → 안 씀.

## 해석
- 💬 (근거: 자료 지도 GTC 2025·2026, 엔비디아 블로그 2026-03-16, 마벨·크리도 12/1) 젠슨 황의 '둘 다'에는 순서가 있다 — 1단계: 구리가 닿지 않는 랙과 랙 사이(576 = 랙 8대, 구리와 직접 광), 2단계: 랙 안 칩 옆(속도가 더 올라 랙 안에서도 구리가 모자랄 때 — 엔비디아 자료의 카이버 광은 '랙과 랙 사이' 용도). 머피의 '구리 벽'은 2단계까지를 말하고, 젠슨 황·브레넌은 그때까지 랙 안은 구리 최대한. 그래서 크리도 구리 AEC +50~60% 와 마벨 빛 0→10억이 동시에 맞을 수 있다. 다툼은 '빛이냐 구리냐'가 아니라 랙 안까지가 언제냐.
- 💬 2단계 시점: 머피 '고객들이 이르면 내년부터', 코히런트 '2027 말~2028 초', 엔비디아 날짜 없음 → 판가름은 마벨 스케일업 광 매출과 엔비디아 576 출시.
- ⚠️ 576 묶음 안에서 '랙 안 구리·랙 사이 광' 배치는 엔비디아 문장에 없음('copper and direct optical connections'만) — 영상은 '랙 안은 1~2m 라 구리가 닿고 랙 사이는 그 거리를 넘는다'는 우리 추론으로, '저희의 정리'로 말함.
- 한국 고리: 공급 관계가 공시된 한국 상장사 없음 → 한국 종목을 엮지 않고 미국 연결주 보유자 기준(DEEP_WATCH korea_tie).
- ⚠️ 뺀 것: 크리도 더스트포토닉스 인수(2차 발췌만) · 파인만·NVL576 연도(2차 보도만) · IEEE 802.3dj 구리 거리(2차 인용) · 젠슨 황 컴퓨텍스 2026 발언(2차).
