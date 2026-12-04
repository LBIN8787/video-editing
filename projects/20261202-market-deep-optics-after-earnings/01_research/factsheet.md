# 팩트시트 — 광학 실적 뒤: 숫자는 넘었는데 왜 주가는 빠졌나, 그리고 '빛의 공급망'은 누가 쥐나 (2026-12-02 작성)

앞 편: `projects/20261128-market-deep-optics-earnings` (실적 **앞** 프리뷰 — 네 CEO '수요 넘침' vs 바일런드 '고객 집중'). 이 편은 **실적 뒤 + 한 층 깊이**: ① 실제 숫자가 앞 편의 판가름 기준을 넘었나 ② 넘었는데 왜 주가는 빠졌나(인수 희석·이익률·고객 한 곳) ③ 광학의 칸(레이저·DSP·모듈·스위치)과 병목은 어디인가.
시간대: 실적 발표 **미국 12월 1일(화) 장 마감 뒤(ET)** = 한국 12월 2일(수) 아침. 마벨 회계 3분기 = 2026-08-01~10-31, 크리도 회계 2분기 = 2026-08~10월(11/1 끝).
확인 표시: ✅ 1차 원문 확인 · 💭 이름 있는 사람의 판단(원문 확인) · 💬 이 영상의 해석·가설 · ⚠️ 확인 못 함(영상에 쓰지 않거나 '보도'로만)
출처 등급: [1차] 회사 보도자료·SEC · [녹취] 제3자 녹취 사이트(TradingKey·Equibles·Investing.com — 회사 공식 아님, 글자 그대로 확인한 구간만 ✅) · [보도] 언론

함께 보는 노트: [ecosystem.md](ecosystem.md)(층 지도·아리스타·엔비디아·코닝·앰페놀·아스테라·시에나·설비투자) · [why.md](why.md)(왜 중요한가, 원리 축) · [insights.md](insights.md)(질문별 이름 있는 판단)

---

## 0. 종합 분석 (💬 — 자료를 엮어서 보이는 것, 2026-12-02)
1. **왜 중요한가(원리):** AI 는 GPU 수천~수십만 개를 한 컴퓨터로 묶는 산업 → 통신이 계산만큼 시간을 먹고(DeepSeek-V3 '약 1:1', GPU 연산 단위 15% 를 통신에), 랙 밖으로 나가면 대역폭이 약 18배 떨어지고, 전력 때문에 건물이 도시 단위로 흩어짐(MS "The speed of light is now a key bottleneck") → **네트워크 = 산 GPU 를 실제로 쓰게 만드는 장치**. 돈으로는 AI 클러스터 비용의 약 13%(Epoch, 위쪽 추정).
2. **생태계는 한 줄로 이어짐:** 스케일업(랙 안)·스케일아웃(랙 사이)·스케일어크로스(건물 사이) 세 층에 같은 부품 회사들(스위치 칩 브로드컴·엔비디아·마벨 / DSP 마벨·브로드컴 / 레이저 루멘텀·코히런트 / 구리 크리도·앰페놀 / 광섬유 코닝 / 스위치 아리스타·엔비디아·셀레스티카·시스코)이 모두 들어감. 그리고 **이더넷이 세 층을 다 먹으려 함**(아리스타·마벨·브로드컴 = ESUN) vs 엔비디아 NVLink(스케일업 물량의 중심).
3. **12/1 실적이 보여 준 것:** 수요·전망은 모두 위(마벨 FY28 180 → 220억+, 크리도 +20% 전망, 아리스타 2027 AI 두 배, 코닝·앰페놀·아스테라·노키아 AI 고객 급증). 그런데 값이 매겨진 자리는 수요가 아니라 ① **몫**(인수 희석) ② **이익률**(새 사업 초기·공급 비용 — 크리도·아리스타 모두 매출총이익률 전망 낮춤) ③ **집중**(크리도 한 고객 약 50%, 시에나 두 고객 41.7%, 아리스타 10% 고객 3~4곳, 노키아 AI 빼면 성장 2%).
4. **갈림은 방향이 아니라 시간표와 사이클:** '빛으로 간다'에 정면 반대는 없음. 갈리는 것은 스케일업 광학이 2027(머피·앤더슨)이냐 2028~30(울랄·혹 탄)이냐, 2028 년 설비투자 둔화(머피 15~20%·골드만 12%·울프 10~15% — 숫자는 비슷)가 광학 매출 감소로 이어지나(LightCounting '평탄·감소 해' vs 앤더슨 '과잉 없음').
5. **2000 년과 다른 점·같은 점:** 다른 점 — 사는 쪽이 현금 많은 하이퍼스케일러, 부품은 이미 설치되는 GPU 에 붙어서 팔림(놀고 있는 광섬유가 아님). 같을 수 있는 점 — 공급망 과잉 반응(LightCounting), 소수 고객 의존. 위험의 자리가 'GPU 설비투자 사이클'과 'CPO 가 모듈·레이저 수를 줄이는 것'으로 옮겨 감(가설).

## 1. 판가름 — 앞 편이 세운 기준 vs 실제 (12/1 ET)
| 앞 편 기준 | 실제 | 판정 | 출처 |
|---|---|---|---|
| 마벨 3분기 매출 31.5억 ±2% | ✅ **31.552억 달러**(+52% 전년, +15% 전 분기), 8/27 전망 중간값보다 520만 달러 위 | 범위 안, 중간값 겨우 넘음 | [1차] 보도자료 1045 https://investor.marvell.com/news-events/press-releases/detail/1045/marvell-technology-inc-reports-third-quarter-of-fiscal-year-2027-financial-results-and-provides-update-on-lumentum-transaction |
| 마벨 데이터센터 전 분기 +20% 넘게 | ✅ **26.50억 달러**, +22% 전 분기·+75% 전년, 매출의 84%(2분기 79%, 1년 전 73%) | 넘음 | [1차] 같은 곳 + CFO 댄 더른 콜 |
| 마벨 비GAAP 매출총이익률 57.5~58.5% | ✅ **58.4%** (GAAP 52.8%) | 범위 위쪽 | [1차] |
| 마벨 4분기 전망 | ✅ **39억 달러 ±5%**(3분기보다 약 +24%), 비GAAP 매출총이익률 59~60%, 비GAAP 주당순이익 1.47 ±0.09 · 데이터센터 "nearly 30% sequentially and over 100% year-over-year" | 컨센서스 위(보도: 약 37억[TipRanks]·37.5억 LSEG 평균·최고 39.3억[BigGo] — 숫자 엇갈림) | [1차]·[녹취]·[보도] |
| 크리도 2분기 매출 5.25~5.35억 | ✅ **5.402억 달러**(+101.5% 전년, +12.8% 전 분기) | 범위 위 | [1차] SEC 8-K https://www.sec.gov/Archives/edgar/data/0001807794/000162828026076473/credoq22027ex-991.htm |
| 크리도 매출총이익률 67~69% | ✅ 비GAAP **67.6%**(1분기 68.0%) · GAAP 63.9% | 범위 안 | [1차] |
| 크리도 3분기 전망 | ✅ 매출 **6.45~6.55억**(약 +20% 전 분기) · 비GAAP 매출총이익률 **65~67%**(내려감) | 매출 위, 이익률 아래로 | [1차] |
| 크리도 10% 넘는 고객 | ✅[녹취] CFO 댄 플레밍 "Our top three end customers each came in at or greater than 10% of revenue in Q2." · "three to five customers will be greater than 10% of revenue in the coming quarters" · ⚠️ 브레넌 준비 발언 "one of our largest customers accelerated demand, representing approximately 50% of total revenue" — Q&A 에서 xAI 언급. 글자대로는 '2분기 매출의 약 50%'(§5 원문) — 10-Q(곧 공시)의 고객별 표로 교차 확인 | 집중은 **더 심해진 것으로 보임**(1분기 10-Q 최종 고객 기준 최대 33% → 2분기 CEO 발언 약 50% — 기준이 같은지는 10-Q 로 확인) | [녹취] Equibles https://equibles.com/stocks/crdo/calls/2027-q2 |

## 2. 주가 — 숫자는 넘었는데 시간외에 빠짐 (12/1 ET)
- ✅[보도] 마벨 정규장 153.67달러(+6.03%) → 시간외 약 145~146달러(-5%~-5.5%; TipRanks 는 -7.5%로 엇갈림) — 모틀리풀(조너선 폰시아노, 12/1 17:48 ET) https://www.fool.com/investing/2026/12/01/why-marvell-stock-is-falling-after-a-record-quarter-and-is-the-stock-a-buy/ · BigGo https://finance.biggo.com/news/90a49b6b-540f-4795-a883-c77388a1909e
- ✅[보도] 마벨 10/28(인수 소식 새기 전 마지막 거래일) 종가 251.65달러 → 시간외 약 146달러면 약 -42% (모틀리풀)
- ✅[보도] 크리도 시간외 약 -12%, 이유 '이익률 걱정'(TipRanks https://www.tipranks.com/news/article/marvell-and-credo-stocks-take-a-post-earnings-hit-but-heres-why-wall-street-still-sees-them-doubling) — 정규장 종가 117.02달러(-2.83%)
- ⚠️ 12/2 정규장 결과는 한국 12/3 아침에 확인 → 영상에 '시간외'와 '다음 날 정규장'을 나눠 표기
- 💬 해석(검수 #3 으로 고침 — 원인은 기사들의 해석): 기사들은 하락을 '수요가 꺾였다'로 쓰지 않았음 — 마벨은 ① 인수 희석 ② 3분기가 전망 중간값을 겨우 넘은 것, 크리도는 ③ 이익률 하향 + ④ 한 고객 의존(브레넌 50% 발언). 근거 보도가 각각 그렇게 씀.

## 3. 마벨 — 경영진이 새로 말한 것 (12/1 콜, [녹취] TradingKey 앞쪽 4만 자 글자 그대로 확인 https://www.tradingkey.com/news/transcripts/262330424- )
- ✅ FY28(2027-02~2028-01) 매출 전망 **220억 달러 넘게** — 맷 머피 "risen nearly 25% from $18 billion to over $22 billion since our last earnings call" (8월 콜 180억 → 10/6 투자자의 날 200억 → 220억+), "more than 80% year-over-year growth" · 데이터센터 FY28 "rise 100% year-over-year" · 비GAAP 주당순이익 FY28 "approach $9"
- ✅ **스케일업 광학**: "our revenues are effectively 0 today. We're really in preproduction." → "exceed $1 billion annual run rate by the end of fiscal 2028 … multiple billions of dollars in fiscal 2029" (머피)
- ✅ **스케일아웃 광학(DSP·광대역 아날로그)**: "double in calendar '26 and will double again in '27" (머피, C.J. 뮤즈 질문에) · 1.6T "We started shipping that at the end of 2025" · 3.2T 용 2나노 400G/레인 PAM DSP(9월 ECOC 시연)
- ✅ **스케일어크로스(데이터센터 사이)**: "approaching a $1 billion annual run rate, well ahead of the fiscal 2028 timing"
- ✅ **구리 vs 빛**: "The transition from copper to optics and scale-up networks is happening now. While copper and optical will coexist for a period of time" — 시간이 지나면 빛이 "the vast majority" (머피)
- ✅ **스케일업 스위치**: 고객이 "decisively shifted towards Ethernet-based architectures" · "in the networking business, Ethernet always wins" · FY28 스케일업 스위치 "significantly exceeding $1 billion"
- ✅ **공급**: "it's still very tight from a capacity standpoint" · "We haven't seen really any fundamental relief there" (스리니 파주리 RBC 질문 — '전망 상향이 수요냐 공급 풀림이냐'에) · 공급처 선급금 FY27 약 10억 달러(더른) · 재고 16.4억 달러(+21% 전 분기)
- ✅ **2028년 걱정**(벤 라이츠 멜리어스): 머피 — 가정에 설비투자 증가율이 "15%, 20% range" 로 정상화된 것을 이미 넣었다
- ⚠️[녹취 요약만] 머피 "85% and 90% of the transceivers … going into the big 4 U.S. hyperscalers" (사이먼 레오폴드 레이먼드제임스) · 비벡 아리아(BofA) '고객이 스스로 광학을 함께 설계하는데 인수가 왜 필요한가·자력으로 35달러 EPS 가능하면 왜 위험을 지나' → 머피 "first inning"(두 사이트 문구 다름) — **글자 그대로 확인 못 함, 영상에 인용하지 않음**(IR 웹캐스트로 확인하면 사용)

## 4. 루멘텀 인수 — 무엇이 새로 나왔나
- ✅[1차] 12/1 S-4 제출 · 종결 목표 **2027년 말**(기존 '2028년 상반기'에서 당김): "we're increasingly optimistic about our goal to close by the end of calendar 2027" (보도자료 머피)
- ✅[1차] 합친 회사 FY31 비GAAP EPS "over $35" vs 단독 "over $30" · 인수 뒤 1년 차 매출·이익률·EPS 증가(회사 주장)
- ✅[녹취] 합친 회사 비GAAP 영업이익률 50% 넘는 길(마벨 장기 목표 44~46%) · 비용 시너지 1년 뒤 연 10억 달러+, FY31 30억 달러+ · FY31 합친 매출 약 1,150억 달러(매출 시너지 약 110억 포함) · 루멘텀 CY27 매출 "over $10.5 billion"(인수 전 컨센서스 82억보다 약 30% 높게, 마벨 말)
- ✅[녹취] 인수 이유 — 고객이 "preference to source these solutions from a single supplier instead of their current piecemeal approach" (머피)
- ✅[1차, 11/2] 1주당 4.5주, 인수 뒤 지분 마벨 주주 약 67% / 루멘텀 주주 약 33%
- 💬 계산: 33 ÷ 67 ≈ 0.49 → 마벨 주식 수가 약 1.5배(약 49% 늘어남). HSBC 프랭크 리 '주식 수 약 50% 늘고 FY29 EPS 약 5% 희석' — ⚠️ BigGo 의 간접 인용(원 보고서 못 봄) → '보도'로만
- ⚠️[보도] 모틀리풀: S-4 가 거래 가치를 약 520억 달러로 잡음, 고객에게 주당 206.58달러 5,900만 주 워런트(81억 달러), 해지 수수료 58억 달러 — S-4 원문 확인 전 쓰지 않음
- ✅[보도] Light Reading 필 하비(11/3) https://lightreading.com/optical-networking/marvell-lumentum-deal-tests-whether-ai-optics-go-single-vendor — 루멘텀은 마벨 DSP 를 사는 모듈 회사에 레이저를 팖 → 마벨이 루멘텀 모듈 사업을 가지면 **자기 고객과 경쟁**(기사 표현 "some customer conflict") · 💭 토레 스반베리(스티펠) 경영진은 "explicit that tight laser supply is not the reason for the deal, but rather a byproduct" · 반대 구도: 시에나가 이끄는 **Open CPX**(개방형 CPO·NPO 다중 공급 규격) · 💭 밍양 뤼(옴디아) Open CPX 약점 = 큰 설비투자 쥔 AI 인프라 회사 참여가 제한적 · 옴디아: 광부품 시장 4개 분기(6월까지) 395억 달러 중 데이터통신 74%·통신 22%
- ⚠️[보도] 엔비디아가 올해 마벨·루멘텀 각각 20억 달러 투자(Light Reading) — 1차 확인 전

## 5. 크리도 — 경영진이 새로 말한 것 (12/1 콜, [녹취] Equibles 전문)
- ✅ AEC(능동 구리 케이블) FY27 성장 "somewhere in the 50 to 60% range" · 2분기 약 100만 개 출하 · 회사 전체 FY27 성장 "more than 85% year over year"(플레밍)
- ✅ 광학: "optics business will grow more than 10 times this year" · ZF(ZeroFlap) 광학이 두 번째 10억 달러 사업이 되는 시점 "fourth quarter of 27" · 광학 매출 비중은 "We aren't disclosing" · 인증 완료 "a major GPU provider, one major hyperscaler, and two neoclouds"
- ✅ 이익률 하향 이유: "ZF Optics will start at a lower gross margin and improve with scale" · 믹스가 "weigh on gross margin in the near term. So that's Q3 and into Q4" (플레밍) — 그래도 65~67% 는 장기 모델 63~65% "at or above the top"
- ✅ 구리 vs 빛 (브레넌): "Within the rack, copper remains compelling for reliability" · 스케일업이 "might be the largest opportunity" · 구리와 빛 "deliver both" · 구리는 7m 까지, 그 너머 빛
- ✅ 재고: 3.972억 달러(+0.842억 전 분기) · 칼 애커먼(BNP) 질문에 브레넌 "We're not seeing any kind of signs of people sitting on inventory, quite the opposite right now"
- ✅ FY28 전망 거절 — 비제이 라케시(미즈호) 질문에 "I'm not able to give specific guidance for fiscal 28"
- ✅ 짐 슈나이더(골드만) 'AEC 성장이 고객 설비투자보다 빠르다' → 브레넌 "We've never been able to draw a direct line"
- ✅[1차] 브레넌 보도자료 "Our opportunity is not simply to connect more accelerators, but to fundamentally improve the economics of AI."

- ✅[녹취, Investing.com https://www.investing.com/news/transcripts/earnings-call-transcript-credo-beats-q2-2027-estimates-shares-slide-93CH-5059953 — Equibles 와 같은 문장] 브레넌 "AECs is always going to be favored for short connections." · ✅[녹취 Equibles 글자 그대로] **빛 → 구리로 되돌린 고객**: 퀸 볼턴(니덤)이 '클러스터가 커지면 AEC 연결이 빛으로 넘어가나'고 묻자 브레넌 "Examples that we can point to, XAI being one of them, where there was a wholesale change from optics to AECs, from optics to copper." · 이유 "really the reason for that was reliability, was network reliability for the cluster." · "this concept of eliminating link flaps is really top of mind for all of our customers." (링크 플랩 = 연결이 순간 끊겼다 붙는 현상) — 숫자·시기는 말하지 않음 · **이 편의 핵심 반례**(마벨 '지금 구리 → 빛' vs 크리도 '어떤 고객은 빛 → 구리')
- ✅[녹취 Equibles] '50%' 원문: "During Q2, one of our largest customers accelerated demand, representing approximately 50% of total revenue." — 글자대로면 2분기 매출의 약 50% 가 고객 한 곳. Q&A 에서 브레넌이 xAI 를 "the customer that you saw surge this quarter" 라 부름(블레인 커티스 질문) — 50% 고객이 xAI 라고 직접 잇지는 않음 → 영상: '최대 고객 한 곳이 매출의 약 절반 — 경영진은 그 이름을 말하지 않았고, 같은 콜에서 이번 분기 급증한 고객으로 xAI 를 언급'
- 💬 질문한 분석가 중 회의 쪽: 블레인 커티스(제프리스) 한 고객 때문에 AEC 매출이 들쭉날쭉 · 톰 오말리(바클레이스) 이익률 · 칼 애커먼(BNP) 고객이 쓰나 쌓나 · 퀸 볼턴(니덤) 긴 연결이 빛으로 넘어갈 위험 · 짐 슈나이더(골드만) AEC 성장 vs 설비투자

## 5-1. 영상 소스 후보 (원본 발언)
- ⚠️ 12/1~2 실적 뒤 머피·브레넌 방송 인터뷰: **찾지 못함**(CNBC·블룸버그·야후·폭스·회사 채널, 12/2 오후 기준) → 실적 콜 웹캐스트(IR) 목소리 또는 앞 편 원본 재사용 + 녹취 인용. PC 에서 videos.marvell.com·CNBC 영상 섹션 다시 확인.
- 앞 편에서 쓴 원본(재사용 가능): 머피·헐스턴 CNBC Squawk 11/2(마벨 공식 업로드 loT1JN6_V1g) — 💭 머피 "You need scale-up technology that needs semiconductors and optical working seamlessly together." (CNBC 기사 https://www.cnbc.com/2026/11/02/marvell-lumentum-ai-deal.html, 그날 MRVL -13%·LITE -19%) · 헐스턴 CNBC 11/6 · 11/19.
- 반대 원본: 혹 탄 '구리 가능한 한 오래'(3/5 CNBC 기사 https://www.cnbc.com/2026/03/05/broadcom-ceos-copper-commitment-tanks-corning-shares-but-sellers-are-mistaken.html — 그날 코닝 주가 하락) vs 젠슨 황 "We're going to scale up optical at a scale that... no optical companies have ever enjoyed." (CNBC 5/6 https://www.cnbc.com/2026/05/06/nvidia-corning-optical-factories-nc-texas-ai.html, 매드머니) — 원 영상 구간 PC 확인
- 💭 비벡 아리아(BofA) 11/3 마벨 '중립'으로 하향 — EPS 증가 제한·중국 등 승인 위험 (CNBC https://www.cnbc.com/2026/11/03/acquisition-marvell-lumentum-acquisition-bofa-downgrade.html, 검색 요약 — 기사 원문 확인 필요)
- 짐 앤더슨(코히런트) 11월 콜: 성장 동력 둘 = 데이터센터 + "the conversion of the copper links to optical over time", 스케일업 광학 "towards the end of calendar 2027" (Benzinga 녹취, 검색 요약)

## 5-2. 광학 산업의 칸 — 빛 신호 하나가 지나가는 길 (19 §1-3 '무엇을 해 주고 무엇으로 돈을 받나')
> 이 영상에서 나눈 칸(업계 공식 분류 아님 → 화면 '해설'). 광모듈(트랜시버) 한 개 = 레이저(빛을 만듦) + DSP(전기 신호를 정리) + 드라이버·TIA(신호 증폭) + 조립.

| 칸 | 무엇을 하나 | 대표 회사 | 지금 상태 | 출처 |
|---|---|---|---|---|
| ① 레이저·인듐인(InP) 웨이퍼 | 빛을 만드는 칩. 800G 는 EML, 1.6T 는 대부분 실리콘포토닉스용 CW 레이저 | 루멘텀·코히런트(+브로드컴) | **가장 좁은 병목** — 💭 짐 앤더슨 "calendar '27 is basically booked out and the customers are booking out calendar '28 now" · "We doubled our internal indium phosphide output capacity year-over-year in Q1" · 오버서플라이 질문(아난다 바루아, 룹캐피털)에 "we don't see any big oversupply situation into '28" ([녹취] TradingKey 11/4 https://www.tradingkey.com/news/transcripts/262279490- ) · ⚠️[보도] 루멘텀 2026년 EML 수요가 공급보다 30% 넘게 많음, 5번째 InP 공장(그린즈버러) | [녹취]·[보도] |
| ② DSP·아날로그 칩 | 빛 모듈 안의 '두뇌' | 마벨·브로드컴 | 마벨 스케일아웃 광 칩 2026·2027 매년 두 배(머피) · 점유율 숫자는 이름 있는 출처 못 찾음 ⚠️ | [녹취] |
| ③ 모듈 조립 | 부품을 꽂는 모듈로 | 이노라이트·이오프토링크(중국)·코히런트 | 💭 LightCounting 2025 매출 순위: 1위 이노라이트 약 53억 달러, 2위 이오프토링크 약 35억(코히런트 추월), 상위 10곳 중 7곳 중국 ⚠️(C114 2차 보도, 표가 그림이라 순위 3위 아래 재확인) · 이노라이트 3분기 매출 277.7억 위안(+171.8%), 순이익 전 분기 대비 +8.5% 에 그침·선급금 +1,068%(위쪽 부품 잡기) [보도] | [보도] |
| ④ 구리 연결 | 7m 안 짧은 연결 | 크리도(AEC)·브로드컴·엔비디아(직접 구리) | 크리도 AEC FY27 +50~60%, xAI 빛 → 구리 | [1차]·[녹취] |
| ⑥ 스위치·스위치 칩 | 신호를 목적지로 나눠 보냄(세 층 모두) | 장비: 셀레스티카(화이트박스)·엔비디아·아리스타·시스코 / 칩: 브로드컴(토마호크·제리코)·엔비디아·마벨 | 아리스타 3분기 36.6억(+58.5%), 2027 AI 약 70억 목표 · 엔비디아 네트워크 분기 210억+ · 이더넷 스케일업(ESUN)은 2027 시험 | ecosystem.md §0-1·0-2 |
| ⑤ 묶어 파는 광(CPO·NPO) | 칩 옆에 빛을 붙임(스케일업) | 엔비디아·브로드컴·마벨(셀레스철)·코히런트·루멘텀 | ✅[1차] 엔비디아 "Spectrum-X Ethernet Photonics in full production"(제조 협력: TSMC·SPIL·루멘텀·폭스콘, 람다 "world's first large-scale co-packaged optics deployment") https://www.nvidia.com/en-us/networking/products/silicon-photonics/ · ⚠️[보도] 엔비디아 NVLink 광 스케일업은 2028년 파인만 세대(GTC 3/17) · ✅[1차] 루멘텀 "second major NPO/CPO win, backed by purchase commitments exceeding $5 billion" (11/2 보도자료) · 마벨 스케일업 광학 매출 현재 0 | |

- 💬 칸으로 보면 이번 실적의 갈림: 지금 돈은 ②③(스케일아웃 꽂는 모듈)에서, 병목은 ①(레이저), 다음 큰 돈은 ⑤(스케일업) — 그런데 ⑤ 자리를 ④ 구리가 버티는 중(브로드컴 '가능한 한 오래 구리', xAI 빛 → 구리). 마벨의 루멘텀 인수 = ②+① 을 한 회사로, 크리도 = ④ 에서 ③ 으로 넓힘(광학 10배).
- 시장 크기·사이클: 💭 Cignal AI 1분기 광부품 매출 77억 달러(1년 전 두 배+), 1.6T 2026년 1,000만 개 넘게(이전 전망 500만+) — 스콧 윌킨슨 "AI is setting shipment unit records for optics across the board, and the pace is only accelerating." (Lightwave 6/30 https://www.lightwaveonline.com/home/article/55387778/cignal-ai-says-hyperscaler-investment-is-radically-reshaping-the-optical-components-market) · 💭 LightCounting 기본 시나리오 '연착륙': 이더넷 광모듈 성장률 2026년 120%(정점) → 2027년 76% → 2031년 20%, 공급망이 "clearly overreacting now" (Lightwave 10/8, 앞 편과 같은 기사) — ⚠️ 8월 C114 의 '2026년 73%' 와 엇갈림(옛 판으로 보임, 영상엔 10/8 판만)
- 💬 같은 틀 비교 후보: 중국 모듈 회사 이익 증가가 전 분기 대비 +8.5%·이오프토링크 -19% 로 둔화하고 재고·선급금이 급증 → '매출은 느는데 이익 증가가 꺾이는' 첫 신호인지(가설) — LightCounting '과잉 반응'과 한 장면에 둘 수 있음(인과 단정 금지)

## 6. 자료 지도 (날짜 순, 앞 편 이후만)
| 날짜(현지) | 자료 | 숫자·발언 | 의미 |
|---|---|---|---|
| 2026-10-06 | 마벨 투자자의 날 | FY28 180억 → 200억, FY31 매출 800억·EPS 30달러+ | 기준선 |
| 2026-10-28 | 마벨 종가 251.65 | 인수 새기 전 | 이후 -42% 의 출발점 |
| 2026-11-01~02 | 마벨-루멘텀 합병 합의·발표 | 4.5주, 67/33, 2028 상반기 종결 | |
| 2026-11-03 | Light Reading | 단일 공급 vs 개방(Open CPX), 고객과의 경쟁 | 인수의 반대 논리 |
| 2026-12-01 | 마벨 3분기·S-4 | 31.55억·4분기 39억·FY28 220억+, 종결 2027년 말 | 숫자 > 기대, 주가 ↓ |
| 2026-12-01 | 크리도 2분기 | 5.40억·3분기 6.5억, 이익률 65~67%, 한 고객 약 50%(모호) | 매출 > 기대, 주가 ↓ |
| 2026-12-09(수) ET 장 마감 뒤 | 브로드컴 4분기(✅ IR 일정 https://investors.broadcom.com/events/event-details/q4-2026-broadcom-earnings-conference-call) | 혹 탄의 구리·CPO 시간표 | 다음 판가름 |
| 2026-12-10(목) ET 장 전 | 시에나 4분기(⚠️ Finviz 재게재, 회사 원문 재확인) | 데이터센터 사이 수주 | |

## 7. 매체 프레임
- 모틀리풀·BigGo·TipRanks: '기록적 분기인데 주가 하락' — 원인은 **인수 비용(희석)**. TipRanks 는 '그래도 월가는 두 배 본다'(오펜하이머 릭 섀퍼 목표가 325달러, 스티펠 토레 스반베리 크리도 250달러 — 실적 뒤 새 보고서인지 시점 불명 ⚠️).
- 💭 조 티게이(래셔널 에쿼티 아머 펀드, BigGo 인용): "investors have to judge for themselves whether the assets they're getting are worth the equity they're giving up."
- ⚠️ 패트릭 무어헤드(무어 인사이츠) — BigGo 가 따옴표 없이 요약만 → 인용 안 함.
- 자료를 엮으면 보이는 것(💬): **시장은 '수요'를 의심하지 않았다** — 두 회사 모두 매출 전망을 기대보다 높였는데 빠졌다. 이번에 값이 매겨진 것은 ① 누가 그 수요의 몫을 가져가나(인수로 주주 몫이 3분의 2로) ② 새 사업(광학)이 처음엔 이익률을 깎는다 ③ 수요가 몇 고객(크리도 한 곳 50%?·마벨 모듈 85~90% 가 미국 4대 하이퍼스케일러)에 몰려 있다.

## 8. 인사이트 (입장 여럿)
| 누가 | 판단 | 근거 | 읽을 때 주의 |
|---|---|---|---|
| 💭 맷 머피(마벨 CEO) | 스케일업도 지금 구리 → 빛, 스케일업 광학 0 → FY28 말 연 10억 달러 → FY29 수십억 · 고객은 한 공급자를 원함 | 12/1 콜·보도자료 | 인수를 성사시켜야 하는 사람 · 스케일업 광학은 아직 "preproduction" |
| 💭 빌 브레넌(크리도 CEO) | 랙 안은 신뢰성 때문에 구리가 여전히 매력, 우리는 구리·빛 둘 다 | 12/1 콜 | 구리 케이블(AEC)이 본업인 사람 |
| 💭 토레 스반베리(스티펠) | 경영진은 레이저 부족이 인수 이유가 아니라 부산물이라고 명시 | Light Reading 11/3 | 경영진 말을 전함 |
| 💭 조 티게이(펀드매니저) | 얻는 자산이 내주는 지분만큼 값어치 있는지 각자 판단 | BigGo 12/1 | 2차 인용 |
| 💭 (앞 편) 혹 탄(브로드컴) | 스케일업은 가능한 한 오래 구리, CPO 는 "in its time" | 3/4 콜 | 구리·CPO 둘 다 팖 |
| 💭 (앞 편) LightCounting | 2~3년 성장 뒤 평탄·감소 해 — 2027~2030 비슷할 것 | Lightwave 10/8 | 방향은 인정, 사이클 경고 |

## 9. 직접 계산 (💬 가설)
- 마벨 4분기 39억 ÷ 3분기 31.55억 = **+23.6%** 전 분기. 데이터센터 '약 30%' → 26.5억 × 1.3 ≈ 34.5억(가설, '거의'라서 이하일 수 있음).
- 마벨 FY27 합: 1~3분기 83.12억(보도자료 9개월 매출) + 4분기 39억 ≈ **122억** → FY28 220억+ 는 약 +80%(머피 '80% 넘게'와 맞음).
- 희석: 67:33 → 주식 수 약 1.49배. 같은 이익이면 주당 몫 약 33% 감소 — 루멘텀 이익이 그만큼 보태야 본전(회사는 1년 차 EPS 증가라고 함).
- 크리도 '한 고객 약 50%'가 매출 비중이라면: 2분기 5.40억 × 50% ≈ 2.7억 — 그 고객이 주문 절반 → 매출 약 25% 감소 가설. **문장이 모호하므로 10-Q 확인 전엔 영상에서 '경영진 발언'과 '모호함'을 함께 말하거나 뺀다.**
- 크리도 이익률: 3분기 매출 6.5억 × (2분기 67.6% → 3분기 중간값 66.0%, 1.6%p) → 같은 매출에서 매출총이익 약 1,040만 달러 덜 남는 셈(가설). (검수 12-02: 처음엔 1분기 68.0% 와 비교해 1,300만으로 부풀렸음 — 바로 앞 분기와 비교로 고침)
- 희석 본전 조건(고침): 주식 수 1.49배에서 주당 이익이 같으려면 루멘텀이 보태는 이익이 마벨 단독 이익의 약 49% 이상이어야 함(가설, 시너지 제외).

## 10. 틀리는 경우
- 머피: 루멘텀 인수가 승인 지연(미국·중국)·고객 반발(자기 고객과 경쟁)로 흔들리면, 또는 스케일업 광학이 '이르면'에서 미뤄지면(현재 매출 0).
- 크리도 낙관: 큰 고객 한 곳이 주문을 늦추면 분기 매출이 출렁임(브레넌 스스로 "not something that's new").
- 반대 쪽(희석·이익률 걱정): 루멘텀 CY27 매출 105억+ 가 실현되고 시너지가 나오면 희석 걱정이 줄어듦 · 크리도 광학 이익률이 AEC 처럼 오르면.

## 11. 신호 (판가름 날짜)
- 12/2 ET 정규장(한국 12/3 아침): 시간외 하락이 정규장에서도 이어졌나
- 크리도 10-Q(2분기, 12월 중): 고객별 비중 — '50%'의 정체
- 브로드컴 4분기 실적 12/9 ET(한국 12/10 아침): 혹 탄의 구리·CPO 시간표가 바뀌었나
- 시에나 4분기 12/10 ET 장 전: 데이터센터 사이 수주잔고
- 마벨 4분기 실적(2027년 3월 초): 39억 ±5%, 스케일업 광학 매출이 0 에서 움직였나
- 루멘텀 인수: 주주 투표 날짜·미국/중국 승인

## 12. 한국 고리
- 공급 관계가 공시된 한국 상장사 없음 → 한국 종목을 엮지 않음(앞 편과 같은 원칙). AI 서버 사슬(엔비디아·HBM)로만 말하고 직접 고리는 단정하지 않음.

## 12-1. 검수 (2026-12-02, 사용자 요청 '진위·논리 오류') — 고친 것과 주의할 것
| # | 문제 | 종류 | 처리 |
|---|---|---|---|
| 1 | '마벨 머피 "지금 빛으로" vs 크리도 xAI "빛 → 구리" = 정반대 사례' | **층 혼동**(다른 층의 말을 맞댐) | 머피 문장은 **스케일업**(랙 안 GPU 사이) 이야기. 브레넌 답은 '파드가 커지면 AEC 연결이 빛으로 넘어가나'(볼턴 질문)에 대한 것 — AEC 는 7m 안 짧은 연결(서버 NIC ↔ 스위치 등, 주로 **스케일아웃의 첫 구간**·랙 안). 층이 다르므로 '정반대'가 아님. 영상에서는 '같은 짧은 거리에서도 신뢰성이 거리보다 앞서는 경우가 있다'로만, 층을 화면에 표시 → 아리스타·이더넷 조사 뒤 층 지도에서 다시 확정 |
| 2 | 'xAI 사례 하나 → 구리가 버틴다' | **일반화**(19 §10) | 고객 한 곳의 사례. 브레넌도 숫자·시기 말 안 함. 반대로 마벨은 고객 '대다수'가 이더넷 스케일업·광 전환 계획이라 함 → 사례로만 |
| 3 | '주가가 빠진 이유는 수요가 아니다'(단정) | **인과 단정** | 시간외 하락 원인은 기사들의 해석. '기사들은 … 로 봤다'로. 마벨은 3분기가 중간값을 겨우 넘은 것도 함께(BigGo) |
| 4 | '-42%' | **가격 기준 섞임** | 10/28 정규장 종가 vs 12/1 시간외 가격 → '시간외 기준'이라 밝히거나 12/2 정규장 종가로 다시 계산 |
| 5 | LightCounting '2026년 정점' | **말 바꿈 위험** | 정점은 **성장률**(120%)이지 시장 크기가 아님. 2027년에도 +76% 성장 전망 → '성장 속도가 가장 빠른 해'로 |
| 6 | 중국 모듈 '이익 증가 둔화 = 첫 신호' | **일회성 무시** | 이노라이트는 홍콩 상장 관련 환손실 약 2.54억 위안·지분투자 손실 약 4.4억 위안이 이익을 깎음, 이오프토링크는 태국 홍수 물류로 9월 출하가 10월로 밀림 → 사이클 신호로 쓰지 않음(쓰면 일회성 함께) |
| 7 | 크리도 1분기 33% → 2분기 50% '심해짐' | **기준 다름 가능** | 33% 는 10-Q 최종 고객 기준, 50% 는 CEO 발언 → '보인다' + 10-Q 확인 |
| 8 | 크리도 이익률 감소 계산 | **비교 기준 오류** | 1분기 아닌 2분기와 비교로 고침(§9) |
| 9 | 마벨 4분기 '컨센서스 위' | **출처 엇갈림** | 37억(TipRanks)·37.5억(LSEG 평균) — 둘 다 아래라 '위'는 맞음, 숫자는 범위로 |
| 10 | '레이저가 가장 좁은 병목' | **한쪽 출처** | 레이저를 파는 회사(코히런트·루멘텀) 말 + 마벨 '공급 빡빡' — 스티펠 스반베리 '인수 이유는 레이저 부족 아님(경영진)' → '공급 회사들의 말로는' |
| 11 | 마벨 '고객 85~90%' | 녹취 요약 | 쓰지 않음(§13) |
| 12 | 아리스타·이더넷 누락 | **빠진 고리** | 해결 — ecosystem.md §0 층 지도·§0-1 아리스타·§0-2 엔비디아 네트워크. '⑥ 스위치'(아리스타·엔비디아·셀레스티카·시스코, 칩은 브로드컴·엔비디아·마벨) 칸 추가 |
| 13 | '이더넷이 이긴다'를 사실처럼 | **이해관계 있는 말** | 머피·울랄 모두 이더넷을 파는 쪽. NVLink 가 아직 스케일업 매출 대부분(650 Group [S]), 아리스타도 스케일업은 2027 시험 단계 → '이더넷 진영은 이렇게 본다'로 |
| 14 | 엔비디아 '임시 CEO 크레스' | **곁가지** | 사실이지만 이 편 질문과 무관(심층 #4) → 다루지 않음 |
| 15 | 루멘텀 인수 종결 시점 | **옛 정보 섞임** | 일부 2차 자료는 아직 '2028 상반기' — 12/1 회사 목표는 '2027년 말'로 통일 |

## 13. 쓰지 않는 것 (⚠️)
- 마벨 콜 Q&A 후반(아리아·레오폴드) 문구 — 녹취 사이트 요약뿐
- HSBC '50% 희석' 원 보고서, 무어헤드 발언, 모틀리풀의 워런트·해지 수수료·520억(S-4 원문 확인 전)
- 엔비디아 각 20억 달러 투자(1차 확인 전)
- 크리도 '50%'를 매출 비중으로 단정

## 14. 12-03 추가 — 다음 날 정규장·공식 녹취·녹음 출처
- ✅ **12/2(수) 정규장 종가** (모틀리풀 https://www.fool.com/coverage/stock-market-today/2026/12/02/stock-market-today-dec-2-marvell-rises-on-record-revenue-and-raised-outlook/ · StockTitan · stockanalysis.com): 마벨 153.92달러 **+0.16%**(장 전 -7~8% → 회복) · 크리도 113.02달러 **-3.42%**(시간외 약 -12% → 축소, 24/7 Wall St. '이익률 전망이 망친 분기') · 루멘텀 587.32달러 +1.20% · 아리스타 198.88달러 +1.62%(단일 출처)
  - **고친 것:** '기록 실적인데 주가가 빠졌다'(§2)는 시간외 기준 — 정규장으로는 마벨 보합, 크리도만 하락. 영상은 '시간외에 빠졌다가, 다음 날 마벨은 되돌리고 크리도는 덜 빠졌다'로. -42%(10/28 대비)는 12/2 종가로 약 -38.8%(💬 153.92 ÷ 251.65).
- ✅ **마벨 공식 녹취** — 회사가 SEC 에 낸 '교정 녹취'(Form 425, 루멘텀 거래 관련) https://www.sec.gov/Archives/edgar/data/0001835632/000110465926133817/tm2630233d7_425.htm — 아래 문장 1차 확인(글자 그대로):
  - 머피(준비 발언) "The transition from copper to optics in scale-up networks is happening now." · "While copper and optical will coexist for a period of time, customers are already planning…"
  - 머피(벤 라이츠, 멜리어스) "…a business where our revenues are effectively zero today." · "We're really in preproduction." · CY28 설비투자 가정 "…probably in the 15%, 20% range off of the huge ramp we've seen over the last few years."
  - 머피(준비 발언) "…decisively shifted towards Ethernet-based architectures for scale-up networking…" · "…we believe there is no longer a market for dedicated UAL switches." · (톰 오말리, 바클레이스) "…as they say in the networking business, Ethernet always wins."
  - 머피(스리니 파주리, RBC) "No, it's still very tight from a capacity standpoint." · "We haven't seen really any fundamental relief there per se." · "the demand environment remains very, very strong."
  - 머피(시미언 레오폴드, 레이먼드제임스) "…somewhere between 85% and 90% of the transceivers and modules that are shipped…" "…are going into the Big 4 US hyperscalers…" — **§3 의 ⚠️ 를 ✅ 로**
  - 머피(비벡 아리아, BofA) "…it is at the first inning on companies adopting and implementing scale-up optical networking…" — ✅
  - 머피(준비 발언) 고객이 "single supplier instead of their current piecemeal approach" · "driving hard to close the transaction by the end of calendar 2027" · 영업이익률 "exceed 50%" · FY28 "over $22 billion" · 데이터센터 FY28 +100% · 더른 "above the 58% level we indicated a quarter ago" · 재고 16.4억 · 선급금 약 10억
- **녹음(목소리) 출처:**
  - 마벨: IR 행사 페이지 https://investor.marvell.com/news-events/ir-calendar/detail/20261201-q3-2027-marvell-technology-inc-earnings-conference-call → 웹캐스트(Chorus Call) https://event.choruscall.com/mediaframe/webcast.html?webcastid=AZWBShVf — **등록 양식(이름·이메일·회사) 필요**, 다시 듣기 가능 여부 미확인. 전화 다시 듣기 12/8 까지. 공식 유튜브 업로드 없음.
  - 크리도: 보도자료 '다시 듣기는 investors.credosemi.com' — 행사 주소·등록 여부 미확인(페이지가 스크립트로 열림). 공식 유튜브 없음.

---
# v5 (2026-12-04) — 구리 벽 편 합침 · 검사용 표준 절
> 시간대: 마벨·크리도 실적 발표·콜 = 2026-12-01 오후 ET (한국 시각 12-02 아침 KST). 다음 날 정규장 = 12-02 ET (한국 12-03 새벽 KST). 브로드컴 12-09 ET · 시에나 12-10 ET.

## 해석
- 💬 [§1·§3·§5] 숫자는 '다음 병목은 연결'을 확인했다 — 마벨 데이터센터 +75%, 다음 분기 두 배+, 스케일어크로스 연 10억 달러 속도 근접.
- 💬 [why.md §1·§2·§4, 구리 편 원본] 병목은 GPU 사이에 주고받는 길(계산:통신 ≈ 1:1, 랙 밖 18분의 1). 구리는 신호를 그대로 보내 싸고 안 끊기지만 빨라질수록 1~2m, 빛은 멀리 가지만 변환 전력(랙이면 120kW 중 20kW)·고장 날 곳이 대가 → 랙 안 빛은 묶음이 랙을 넘을 때(NVL576 = 랙 8대)와 변환 전력이 줄 때(CPO 30→9W) 들어옴.
- 💬 [§5·§8·§14] 시장의 질문은 수요에서 쏠림(크리도 한 고객 약 50%, 광모듈 85~90% 미국 4대·미국 안)·랙 안 규격(이더넷 vs NVLink)·몇 곳 고객의 2028년 투자로 바뀜.

## 인사이트
| 누가 | 판단 | 입장 | 국내/해외 | 출처 |
|---|---|---|---|---|
| 맷 머피(마벨 CEO) | 스케일업 구리→빛 전환이 지금, 랙 안 광학 0 → FY28 말 연 10억 달러 · '첫 이닝' | 낙관 | 해외 | 12/1 마벨 실적 콜 원음·SEC 녹취 |
| 빌 브레넌(크리도 CEO) | 랙 안은 신뢰성 때문에 구리, xAI 는 빛→구리로 통째 바꿈 · 고객 재고 쌓기 신호 없음 | 중립 | 해외 | 12/1 크리도 실적 콜 원음 |
| 젠슨 황(엔비디아 CEO) | 구리는 갈 수 있는 데까지(1~2m), 랙을 빛으로 했다면 20kW · 구리도 빛도 둘 다(NVL576) | 중립 | 해외 | GTC 2024·2025·2026 기조연설(엔비디아 공식 채널) |
| 짐 앤더슨(코히런트 CEO) | 속도가 오르면 물리 법칙상 결국 광 | 낙관 | 해외 | CNBC 매드머니 2026-08-14(코히런트 공식 채널) |
| 스콧 윌킨슨(시그널 AI) | 광학 출하 기록, 1.6T 전망 500만→1,000만 개+ | 낙관 | 해외 | 2026-11 발표 |
| 라이트카운팅 | 공급망 과잉 반응, 2027~2030 평탄·감소 해 | 우려 | 해외 | 2026-11 보고서 요약 |

## 영상 소스
| 키 | 무엇 | 권리 |
|---|---|---|
| marvell_call | 마벨 FY27 3분기 실적 콜 원음 (회사 주최, call_cuts.md) | 회사 콜 원음 인용 |
| credo_call | 크리도 FY27 2분기 실적 콜 원음 | 회사 콜 원음 인용 |
| anderson_phys · jensen_meter · jensen_spine · jensen_576 | 구리 벽 편 원본 구간 (코히런트·엔비디아 공식 채널) | 회사 공식 |

## CEO 소식
- 맷 머피 12/1 콜: 전용 UALink 스위치 시장은 더는 없다, 고객이 스케일업에서 이더넷으로 결정적으로 이동 (원음 #35)
