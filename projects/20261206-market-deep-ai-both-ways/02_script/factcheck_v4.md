# 팩트체크 — script_draft.md v4 (2026-12-07, 대본 작성과 별개 세션)

> 방법: 회사 보도자료·8-K(SEC EDGAR)·Cboe 실적 콜 원고(스크래치패드 `cboe3q26.txt`)·마크스 메모 원문(`marks.txt`)을 직접 대조. 주가는 `pxu.json`(Yahoo 수정종가)으로 `python -I fc4.py` 재계산, 2008·2020·2024·2019 구간은 Yahoo 공개 차트 주소에서 다시 받아 `fc4b.py` 로 계산.
> 막힌 곳: 로이터 원문(reuters.com 자동 접근 불가 — 우회 안 함), Benzinga 원문(403 — 검색 요약·TipRanks·Investing.com 으로 대조). Cboe·CME 실적 콜 **음성/녹취**는 찾지 못함.
> 판정: ✅ 맞음 · ⚠️ 사실은 맞지만 범위·시점·표현을 고쳐야 함, 또는 1차 원문 미확인 · ❌ 틀림

## 표

| 장면 | 주장 | 판정 | 근거·URL | 고칠 문장 제안 |
|---|---|---|---|---|
| 1 | 지난달 엔비디아 26%↓, S&P500 4% 가까이↓, Cboe +5, CME +3, ICE +6 | ⚠️ | 재계산 10-30→11-27(11-28은 토요일): NVDA −26.5, SPY −3.6, CBOE +4.6, CME +3.3, ICE +5.7 ✅. 그러나 **11월 말(11-30) 기준**이면 NVDA −25.5, SPY −3.0, CBOE **+7.2**, CME +4.6, ICE +5.5. '지난달'이라 말하면서 끝 날짜가 월말이 아님. SPY 는 배당 포함 ETF(지수 아님). | 둘 중 하나로 통일: ① "11월 한 달(10-30~11-30) 엔비디아 25% 넘게, S&P500 3% … Cboe 7%, CME 5%, ICE 6%" ② 지금 숫자 유지 시 화면에 "10/30~11/27 종가, 배당 포함" 표기하고 말은 "11월 들어 추수감사절까지". |
| 1 | CME = 세계 최대 선물 거래소 | ⚠️ | 거래 계약 수 기준 세계 최대 파생상품 거래소는 인도 NSE(옵션 포함). CME 는 회사 스스로 "world's leading derivatives marketplace". | "세계 최대급 선물 거래소 CME" 또는 "미국 최대 선물 거래소 CME". |
| 1 | ICE = 뉴욕증권거래소의 모회사 | ✅ | 공지 사실. | — |
| 2 | 11월 23일 CME 하루 거래량 역대 최고 | ✅ | CME 보도자료 2026-11-24: 11/23 71,457,000 계약, 직전 기록 2025-02-25 67,124,571 https://www.cmegroup.com/media-room/press-releases/2026/11/24/cme_group_sets_newdailyvolumerecordof715millioncontractsdrivenby.html — 금리 상품이 주도(금리 5,092만 계약). | 그대로. 화면에 "7,146만 계약(금리 상품 주도)" 가능. |
| 2 | 더피 "As uncertainty intensified in Q3, clients turned to CME Group in record numbers to manage risk." (10월 실적 발표) | ⚠️(문장 잘림·형식) | CME 3분기 실적 보도자료(8-K, 2026-10-21) https://www.sec.gov/Archives/edgar/data/0001156375/000115637526000065/exhibit9919302026.htm — 원문은 "...in record numbers **to manage risk and capitalize on opportunities**". 보도자료 속 인용문이지 콜에서 한 말인지는 미확인. | 원문 끝까지: "…위험을 관리하고 기회를 잡으려고 기록적인 수로 CME 를 찾았습니다 / …to manage risk and capitalize on opportunities." 또는 잘라 쓰면 영문 끝에 "…" 표시. 내레이션 "말했습니다"→"실적 발표문에서 이렇게 밝혔습니다"(콜 음성 확인 전까지 문서 카드). |
| 5 | 마크스 11-11 메모: "data centers aren't a 'layup.'" / "successes of the winners and failures of the losers may be even more pronounced than is usual in 'infrastructure.'" | ✅ | 메모 'A Layman Thinks About AI' 끝에 "November 11, 2026", 곡괭이·삽 비유 바로 뒤 문장(원문 대조 일치) https://www.brookfield.com/sites/default/files/documents/A%20Memo%20From%20Howard%20Marks_A%20Layman%20Thinks%20About%20AI.pdf · 두 번째 인용 앞에 "Given the dynamics of AI, however," 가 있음. "50년 넘게"는 1969년 시티은행 입사 기준 57년. | 그대로. 번역 '쉬운 골'은 '쉬운 슛(손쉬운 득점)'이 원뜻에 더 가까움. |
| 6 | 꺾인 구간 7개·빨라진 구간 8개, 559개 중 50개 통과 | ✅ | 재계산 nDN 7, nUP 8. `alpha_screen.md` 통과 50/559 재현. | — |
| 6 | GE버노바·콴타 2년 동안 시장보다 80~100%p 넘게 더 벌었다 | ✅ | 재계산 초과 GEV +105.6, PWR +80.9. | "80~100%포인트 넘게" 무방(정확히는 81·106). |
| 6 | 그런데 AI 가 꺾인 구간에는 평균 4% 가까이 잃었다 | ⚠️ | −3.9 는 **전력망장비 4종(이튼·허벨 포함) 9설정 평균**. GEV·PWR 만 보면 기본 설정 −3.2/−3.9, 9설정 −3.2/−2.4. | "AI 가 꺾인 구간에는 평균 3~4% 를 잃었습니다." |
| 6 | 규제 전력회사 2년 초과 평균 +7%p, 서던은 시장보다 못함, 꺾일 때 거의 안 빠짐 | ✅ | 그룹 초과 +7, SO −2.3; 그룹 꺾임 구간 평균 +3.1(오히려 상승). | — |
| 7 | 끝까지 남은 업종 셋: 방산·제약·거래소 | ✅ | 견고성 거래소 83%, 방산 76%, 제약 75%; 나머지 업종 67% 이하 또는 초과수익 미달. | — |
| 7 | 방산·제약은 "전쟁과 비만 치료제가 끌었습니다" | ⚠️(인과 단정) | 이 채널 계산에 원인 분석은 없음. 제약 묶음엔 화이자 −3, BMS −2 처럼 시장에 못 미친 종목도 있음. | "주로 전쟁과 비만 치료제 덕으로 풀이됩니다." |
| 7 | 거래소: 아홉 가지 방법 중 83% 에서 꺾인·빨라진 구간 모두 평균 3% 안팎 | ⚠️(표현) | 재계산: 83% 는 '4종목×9설정' 가운데 두 구간 모두 플러스인 비율. 평균 꺾임 +3.0 / 가속 +3.2 는 그룹 평균이고, 가속 구간은 CME +1.4, ICE +1.5 로 Cboe(+5.3)·나스닥(+4.6)이 끌어올린 값. | "아홉 가지로 잘라 본 경우의 83% 에서 두 구간 모두 벌었고, 평균은 양쪽 다 3% 안팎이었습니다." |
| 7 | Cboe 2년 +92%, 시장보다 65%p 더; ICE 는 6%p 덜 | ✅ | 재계산 2025-01-02→2026-12-04: CBOE +92.0, SPY +27.0, 초과 +65.0, ICE −6.2. | 화면에 "2025-01-02~2026-12-04, 배당 포함". |
| 9 | 딥시크 날 엔비디아 17%↓, Cboe 3% 가까이↑ | ✅ | 재계산 1-24→1-27: NVDA −17.0, CBOE +2.6. | — |
| 9 | 그날 S&P500 지수옵션 야간 거래 기록 | ✅ | Cboe 2025년 1월 거래량 보도자료: "On January 27, 253 thousand SPX contracts traded during Cboe's global trading hours … a new record for the trading session" https://ir.cboe.com/news/news-details/2025/Cboe-Global-Markets-Reports-Trading-Volume-for-January-2025/default.aspx | — |
| 9 | 11월 Cboe 자체 지수옵션 하루 평균 800만 계약, 월 최고 | ✅ | Cboe 11월 거래량 보도자료(2026-12-03): "Monthly proprietary index options ADV record of 8.0 million contracts", 직전 10월 690만 https://finviz.com/news/430042/cboe-global-markets-reports-trading-volume-for-november-2026 | — |
| 10 | 3분기 VIX 14~20, Cboe 옵션 하루 평균 +14% | ✅ | 8-K(2026-10-30) "14 percent increase in total options average daily volume" https://www.sec.gov/Archives/edgar/data/0001374310/000162828026068432/cboe-20261030xex991.htm · 콜 원고 "VIX staying in a tight 14-20 range". 3분기 NVDA +14%, SPY +2% (재계산) — '조용한 상승장' 무방. | — |
| 10 | 하루짜리 옵션을 사고파는 개인 투자자 거래 +46% | ⚠️(범위) | 콜 원고: "In SPX 0DTE, retail volume jumped 46% year-over-year" — **S&P500 지수의 0DTE** 에 한정. | "S&P500 하루짜리 옵션의 개인 투자자 거래는 46% 늘었습니다." |
| 10 | "SPX options volume has kept growing across market cycles and volatility regimes." — "회사는 실적 발표 자료에 이렇게 적었습니다" | ⚠️(화자·형식) | Cboe 3분기 실적 **콜 원고**(Earnings Call, 2026-10-30) https://s202.q4cdn.com/174824971/files/doc_financials/2026/q3/3Q26-Earnings-Script-Final.pdf — 문장 일치. 'CRAIG' 단락(사회자 "turn the call over to Craig" ~ "turn the call over to Jill") 안 Slide 8 부분이라 **크레이그 도노휴 CEO 의 준비 발언**. 앞 문장은 "We see them as a different type of product from linear derivatives, not a substitute, and it's a big reason…" — 원래 문장은 '무기한 선물 같은 선형 상품과 다르다'는 논지의 일부. 웹캐스트 녹취·음성은 찾지 못함. | "크레이그 도노휴 최고경영자는 실적 발표 콜에서 이렇게 말했습니다(준비 원고 기준)." bite 이름 'Cboe 실적 발표' → '크레이그 도노휴 (Cboe)'. 음성 컷을 못 구하면 문서 카드 + "실적 콜 원고". |
| 10 | 거래소 네 곳 3분기 매출 모두 전년 대비 13~18% | ✅ | Cboe 712.2M +18% (8-K 위) · CME 1,737.3M vs 1,537.6M = +13% (8-K 위) · 나스닥 1,481M +13% https://www.sec.gov/Archives/edgar/data/0001120193/000112019326000017/earningsrelease3q26ex-991.htm · ICE 2.8B +15% https://investingnews.com/intercontinental-exchange-reports-third-quarter-2026/ (Business Wire 재게재) | — |
| 10 | "그래서" 매출이 늘었다(오르는 장·내리는 장 거래 → 매출) | ⚠️(인과 과장) | 나스닥 3분기 성장은 대부분 솔루션(지수 +39%, 핀테크 +16%)이고 거래 부문은 +2% (`research_exchanges.md` 1-2, 8-K). ICE 도 반복 매출이 절반. | "그래서"를 빼고 "거래소 네 곳의 3분기 매출은 모두 1년 전보다 13~18% 늘었습니다(나스닥은 지수·소프트웨어가 대부분)." |
| 10 | Cboe 분기 매출 2024년 말 5억 2천만 → 3분기 7억 1천만 달러, 36% | ✅ | 4Q24 순매출 524.5M https://ir.cboe.com/news/news-details/2025/Cboe-Global-Markets-Reports-Results-for-Fourth-Quarter-2024-and-Full-Year/default.aspx · 3Q26 712.2M → +35.8%. '매출'은 정확히 '순매출(net revenue)'. | "분기 순매출은 2024년 4분기 5억 2천만 달러에서…" |
| 11 | 빨라진 구간 S&P 평균 4.2% vs 거래소 3% 안팎 | ⚠️(묶음 평균의 함정) | 기본 설정: SPY +4.2, 거래소 평균 3.2 ✅. 그러나 **Cboe +4.9, 나스닥 +5.0 은 시장보다 더 벌었고**, CME +0.2, ICE +2.6 이 평균을 낮춤(9설정: SPY 4.4 / CBOE 5.3·NDAQ 4.6·CME 1.4·ICE 1.5). | "…거래소 네 곳 평균은 3% 안팎이었습니다. CME·ICE 는 시장보다 덜 벌었고, Cboe·나스닥은 비슷하거나 조금 더 벌었습니다." |
| 11 | 2024년 Cboe 시장보다 14%p 뒤짐 | ✅ | 재계산 2023-12-29→2024-12-31: CBOE +10.7, SPY +24.9(−14.2); S&P 지수(배당 제외) +23.3 기준이면 −12.6. | 화면 "배당 포함 SPY 대비". |
| 11 | "오를 땐 조금 덜 받고, 내릴 땐 반대로 버는 구조. 그 차이가 쌓여 2년 동안 시장을 크게 앞섰다" | ⚠️(일반화) | 묶음 평균 초과는 +24%p 이고 ICE 는 −6%p. '크게 앞섰다'는 Cboe(+65)에만 맞음. Cboe 는 오를 때도 덜 받지 않음(위 줄). | "그 차이가 쌓여 묶음 평균으로 2년간 시장보다 24%포인트, Cboe 는 65%포인트 앞섰습니다(ICE 는 뒤졌습니다)." |
| 13 | 2008(07-10-09→09-03-09) S&P −55, CME −70, ICE −63 | ⚠️(S&P 기준) | Yahoo 재계산: SPY(배당 포함) −55.2, **S&P500 지수 −56.8**(흔히 인용되는 −57%), CME −69.8, ICE −62.7 ✅. Cboe 는 2010년 상장이라 해당 없음. | "S&P500 은 57%(지수 기준) 빠졌습니다" 또는 화면에 "배당 포함 SPY". |
| 13 | 2020(02-19→03-23) Cboe −36, CME −32, 시장만큼 | ✅ | 재계산 CBOE −36.3, CME −32.5, SPY −33.7. | — |
| 13 | "거래량은 그때도 기록이었는데" | ⚠️(범위) | 2020년 3월 CME 하루 평균 3,210만 계약 당시 최고 ✅(CME 2020-04-02 보도자료 https://www.cmegroup.com/media-room/press-releases/2020/4/02/cme_group_reportsall-timehighadvformarchandfirst-quarter2020.html). 2008년 구간 기록은 이 조사에서 확인 안 함. | "2020년 3월 거래량은 기록이었는데 말입니다." |
| 13 | 주가가 무너진 건 "돈줄이었기 때문" | ⚠️(해석) | 인과는 이 채널 해석(검증된 사실 아님). | "…돈줄이었기 때문으로 보입니다." |
| 14 | "처음에 본 코어위브 같은 회사" | ❌(대본 내부 오류) | v4 대본 앞부분에 코어위브가 한 번도 나오지 않음(v3 잔재). | "코어위브 같은 AI 데이터센터 회사의 채권 가산금리가…" |
| 14 | 로이터 12-02: 코어위브 가산금리 석 달 새 5%p 넘게, 4대 빅테크 0.15%p | ⚠️(1차 미열람) | 로이터 원문은 자동 접근 불가. 요약(FourWeekMBA, 로이터·LSEG 인용): 코어위브 무담보채 4종 **중앙값** +557bp(수익률 약 17.5%), 알파벳·아마존·메타·MS 중앙값 +15bp, 3개월 https://fourweekmba.com/ai-coreweave-spreads-widened-37x-big-techs-as-ai-debt-splits/ — 숫자 환산(5.57%p, 0.15%p)은 맞음. | 문장 유지 가능하나 업로드 전 로이터 원문(PC 브라우저)으로 대조. "코어위브 무담보 채권의 가산금리가 석 달 새 5%포인트 넘게(중앙값)". |
| 15 | "올해 6월, 미국 규제 당국이 다른 업체의 비트코인 무기한 선물을 승인하자" | ❌(시점) | CFTC 승인은 **2026년 5월 28~29일**: 칼시(KalshiEX) BTCPERP 승인 + 코인베이스 무조치 서한 https://www.coindesk.com/policy/2026/05/28/u-s-cftc-opens-crypto-perp-door-with-approval-of-first-regulated-firm · https://www.fortune.com/2026/05/29/kalshi-perpetual-futures-us-traders-cftc-regulator-approval/ . 거래소 주가 급락은 6월 1~2일(Kitco/로이터 2026-06-02). | "올해 5월 말, 미국 선물 규제 당국(CFTC)이 칼시 등 다른 업체의 비트코인 무기한 선물을 허용하자" |
| 15 | 그 뒤 Cboe 고점 대비 37%, CME 31% 하락 | ⚠️(원인 귀속) | 재계산: Cboe 고점 5/13→저점 6/29 −36.7 ✅, CME 고점 **3/2**→6/29 −31.1 ✅. 그러나 승인 전 이미 Cboe −6%, **CME −13%** 빠져 있었음. 승인 직전(5/28)→6/29: Cboe −32.6, CME −20.8, ICE −16.8. | "…허용하자 한 달 사이 Cboe 는 33%, CME 는 21% 빠졌습니다(올해 고점 대비로는 37%·31%)." |
| 15 | 같은 해 S&P500 최대 하락 12% | ✅ | 재계산 SPY 2026 최대 낙폭 −11.5%(10-06→11-20). | "12% 가량". (이 낙폭 자체가 11월 AI 매도 때라는 점은 참고) |
| 15 | 변동성이 오래 잠잠하던 2019년 1분기 Cboe 매출 15% 가까이 감소 | ⚠️(맥락) | 8-K: 순매출(total revenues less cost of revenues) 280.5M vs 328.5M = **−15%**, "lower trading volume" https://www.sec.gov/Archives/edgar/data/1374310/000155837019003912/ex-99d1.htm . 다만 비교 기준 2018년 1분기는 볼마겟돈(변동성 폭발) 분기였고 직전 2018년 4분기도 급락기 — '오래 잠잠'은 과장. | "변동성 폭발이 있던 1년 전과 달리 잠잠했던 2019년 1분기에는, Cboe 순매출이 15% 줄었습니다." |
| 16 | 정리: 이번에 저희가 잰 숫자로는 거래소 | ✅(해석) | 과거 2년 계산 결과를 과거형으로 말함. | — |
| 17 | BofA 작년 4월 Cboe 동종 대비 15% 비싸다며 의견 하향 | ✅ | BofA 크레이그 시겐탈러, 2025-04 (약 4월 10일) 매수→중립, 목표 260→227달러, "15% more expensive relative to its peers" (Benzinga 원문 403 — 검색 요약·TipRanks·Investing.com 대조) https://benzinga.com/trading-ideas/movers/25/04/44752892/cboe-loses-its-edge-analyst-downgrades-stock-on-valuation-worries-volume-slowdown · https://ng.investing.com/news/analyst-ratings/bofa-cuts-cboe-stock-rating-lowers-price-target-to-227-93CH-1860288 | "매수에서 중립으로 낮췄습니다" 정도 구체화 가능. |
| 18 | 한국거래소 비상장, 증권사는 거래대금에 기대 | ✅/⚠️ | KRX 비상장 ✅. 키움 3분기 위탁수수료 −42.9%(거래대금 36.3조→21.5조) ⚠️ 비즈워치 2026-10-30 https://news.bizwatch.co.kr/article/market/2026/10/30/0024 (DART 미대조). | 그대로 가능. 숫자를 붙이려면 DART 대조. |
| 3·19 | 투자 권유성 표현 | ⚠️ | 3장면 "시장보다 더 버는 곳은 어디인가"는 앞으로도 그렇다는 뜻으로 들림. 마지막 장면은 과거형이고 면책 문구 있음. | 3장면: "…시장보다 더 벌었던 곳은 어디였나." 7장면 "덕을 보는 곳"도 "덕을 본 곳". |

## 재계산 요약 (💬 Yahoo 수정종가, `fc4.py`·`fc4b.py`)
- 10-30→11-27: NVDA −26.5, SPY −3.6, CBOE +4.6, CME +3.3, ICE +5.7, NDAQ +2.7 / →11-30: NVDA −25.5, SPY −3.0, CBOE +7.2, CME +4.6, ICE +5.5.
- 2025-01-02→2026-12-04: CBOE +92.0(초과 +65.0), CME +44.6(+17.7), NDAQ +47.3(+20.3), ICE +20.8(−6.2), SPY +27.0.
- 20일 블록(꺾임 7·가속 8) 기본 설정 꺾임/가속: SPY −0.8/+4.2, CBOE +3.3/+4.9, CME +1.8/+0.2, ICE +2.7/+2.6, NDAQ +4.1/+5.0.
- 2026 최대 낙폭: SPY −11.5, CBOE −36.7(5/13→6/29), CME −31.1(3/2→6/29), ICE −29.3, NDAQ −23.4. 5/28→6/29: CBOE −32.6, CME −20.8.
- 2008: SPY −55.2, ^GSPC −56.8, CME −69.8, ICE −62.7 / 2020: CBOE −36.3, CME −32.5, SPY −33.7 / 2024: CBOE +10.7, SPY +24.9.
