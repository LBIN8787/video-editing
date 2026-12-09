# 팩트시트 — AI 연결 칩 '다섯 싸움' 지도 (2026-12-09 작성)

범례: ✅ 1차 자료/원문 확인 · 🔶 2차 자료(기사·분석) · ⚠️ 재확인 필요(단일 출처·회사 주장) · 💬 해석(가설)
시간: 미국 실적은 현지(ET) 장 마감 후 = 한국(KST) 다음 날 아침. 이 편은 '연결이 왜 병목인가'를 다루지 않음(앞 편 `20261209-market-deep-interconnect-map` 에서 다룸) — 싸움·진영·주장·득실만.

## 1. 숫자와 발언

| # | 내용 | 상태 | 출처 |
|---|---|---|---|
| 1 | **마벨 12/8(ET) 발표: 'Marvell active electrical cable (AEC) product line'.** 칩(DSP)이 아니라 완성된 케이블을 마벨 이름으로 판매. Alaska A DSP + 펌웨어 + 케이블 제조 파트너 Amphenol·Infraeo·Molex. 도달 거리 800G 9m·1.6T 6m(25AWG), 'Active Link Extension' 선택 시 800G 12m·1.6T 9m, 개통 약 15초. 샘플링 중, 정식 출시 2027년 1분기 예상. 'DAC(수동 구리 케이블)는 모든 랙 안·랙 사이 용도를 더는 안정적으로 못 채운다' | ✅ | 마벨 IR 보도자료 12/8 |
| 2 | 마벨은 AEC **DSP** 를 2022년부터 팜(2022-03 보도자료), 2024-06 세계 최초 1.6T AEC DSP(Alaska A), 2026-10-13 2세대 1.6T AEC DSP(3nm) + 3.2T 리타이머 Alaska E 샘플링. Alaska E 는 **이더넷·UALink·ESUN** 모두 지원한다고 명시. OFC 2026 에서 룩스셰어와 하이브리드 AEC/ACC 시연(마벨 블로그) → **'이번에 AEC 진입'이 아니라 '칩 판매에서 케이블 직접 판매로 확대'** | ✅ | 마벨 IR 2022-03-02·2024-06-27·2026-10-13 |
| 3 | 크레도–마벨 AEC 특허 분쟁: 크레도가 **2026-11-17 합의** 발표, 조건 비공개, 마벨이 미국 특허청에서 걸어 둔 크레도 특허 이의도 정리(독일 매체 보도). 크레도는 암페놀(2025-08)·TE·몰렉스(2026-03)와도 각각 합의 | 🔶 ⚠️ (크레도 IR PDF 링크는 확인, 본문 열람 못 함) | Credo IR PDF, goldesel.de, BusinessWire |
| 4 | 마벨 3분기 FY27(12/1): 매출 31.55억 달러(+52%), 데이터센터 +75%, 4분기 전망 39억±5%(데이터센터 전년 대비 두 배 이상), 루멘텀 인수 완료 목표 2027년 말 | ✅ | 마벨 IR 12/1 |
| 5 | 크레도 2분기 FY27(12/1): 매출 5.402억(+102%), 한 고객이 매출 약 50%(경영진 발언), 그 고객이 xAI 라는 것은 2차 보도 | ✅/🔶 | Fool 12/2, TIKR |
| 6 | 아스테라 3분기: 매출 5.849억(+154%), Scorpio 연 10억 달러 런레이트 | ✅/🔶 | financialcontent 11/3 |
| 7 | **랙 안 규격 점수판.** NVLink = 지금 랙 규모 대량 출하는 사실상 NVLink 하나. UALink 1.0(2025-04), 2.0(2026-04-07), 네이티브 UALink 스위치 출하 공개 확인 업체 없음·첫 배치 2027. ESUN = OCP 2025-10-13 출범(브로드컴·엔비디아·마벨 등 12곳), 아리스타 랙 이더넷 시범 2027·양산 2028. 브로드컴 Tomahawk Ultra 9월 분기 배치 시작, AMD Helios(UALink 를 이더넷 위에 실음) 3분기 말 출하 시작 | ✅(앞 편 factcheck 표 A-3·A-9·A-10 반영) | factcheck.md(앞 편), Network World, AMD Advancing AI 2026 |
| 8 | 브로드컴 Tomahawk Ultra 담당자(2025-07): "we just don't think UALink is going to go anywhere" — 1년 반 전 발언, 직함은 제품 라인 매니저 | ✅ | The Register 2025-07-15 |
| 9 | 아리스타 울랄(3분기 콜, 2026-11-03): "compute-centric vertical stack → holistic network-centric approach", 랙 안 이더넷 "of course, it's going to be ESUN" | ✅(보도) | SiliconANGLE 11/4 |
| 10 | Next Platform(2026-08-31): 개방 규격이 NVLink 우위를 깎지만 2027년까지 엔비디아 점유 하락은 몇 %p | 💬🔶 | Next Platform |
| 11 | **AI 백엔드(랙 사이) 스위치: 이더넷이 2025년 인피니밴드를 앞섬**(Dell'Oro; 인피니밴드는 한때 80% 가까이). **2Q26(9/3 발표)**: AI 백엔드 스위치 매출이 처음으로 프론트엔드를 넘음. 이더넷 AI 백엔드 매출 순위 셀레스티카 1위·엔비디아 근소 2위·아리스타 3위·시스코 4위(점유 가장 많이 늘림). 800Gbps 가 거의 전부, 1.6Tbps 샘플링 → 2H26 램프. 스케일업 용도는 2H26 에 나타나기 시작. 공급 제약이 1~2년 계속될 전망 | ✅ | Dell'Oro 2026-09-03(delloro.com/?p=25709), Dell'Oro 2026 predictions |
| 12 | 엔비디아 3분기 FY27: 네트워킹 매출 '210억 달러 이상'(콜 발언), 인피니밴드·이더넷 세부는 Next Platform 추정(공시 아님) | ✅(총액) 🔶(내역) | Next Platform 11/18 |
| 13 | 아리스타: 올해 AI 네트워킹 약 35억 → 내년 약 70억 달러(회사 전망, 보도). 시스코: FY27 하이퍼스케일러 AI 매출 전망 90억 달러 | 🔶 | SiliconANGLE, Futurum |
| 14 | **엔비디아 Spectrum-X 이더넷 포토닉스(CPO)**: 엔비디아 페이지 "full production"(TSMC·SPIL·루멘텀·폭스콘), **회사 주장**: 레이저 4배 적게·전력 5배 낮게·장애 간격 10배, 포트당 **25W(꽂는 모듈) 대 5W(CPO)**. 실제 출하 물량은 미확인 | ✅(회사 주장임을 밝힘) | nvidia.com/silicon-photonics |
| 15 | **브로드컴 Tomahawk 6 Davisson**(102.4Tbps CPO 스위치): 얼리 액세스 고객·파트너에 샘플/출하 중, 일반 공급은 이후. 셀레스티카·미카스가 Davisson 기반 박스 출시, 미카스 CPO 박스 2027년 1분기(🔶). 브로드컴 주장: 꽂는 광모듈은 속도가 오를수록 전력·변동 부담 | 🔶 | StorageReview, ServeTheHome |
| 16 | 꽂는 모듈은 지금 물량의 대부분(800G 가 AI 백엔드 이더넷 출하·매출의 대부분 — #11). Dell'Oro OCP 2026: 광이 주역, CPO 초기 도입 시작 | ✅/🔶 | Dell'Oro |
| 17 | 광 DSP(모듈 안 신호 정리 칩): 마벨 3nm Ara 가 하이퍼스케일러에 대량 출하 중(마벨 주장), 1.6T 신제품 2026 1분기 샘플. 브로드컴 3nm 1.6T DSP 샘플링 보도(중국어 단일 출처). **점유율 추정이 출처마다 크게 다름(마벨 약 70% vs 브로드컴 약 50%)** → 영상에서 숫자 안 씀. LPO(DSP 를 빼는 방식)는 2026 소량 배치, 2027~28 대규모가 되면 DSP 에 구조적 부정이라는 분석은 **단일 출처** | 🔶 ⚠️ | marvell.com, SemiAnalysis·CSDN |
| 18 | 마벨–루멘텀: 2026-11-02 발표, 전액 주식, 기업가치 약 1,150억 달러, 12/1 S-4 제출, 완료 목표 2027년 말. 엔비디아 → 루멘텀·코히런트 각 20억 달러(2026-03-02) | ✅ | 마벨 IR, 엔비디아 뉴스룸 |
| 19 | 브로드컴 3분기 FY26(9/2): AI 반도체 167억(+221%), 4분기 전망 AI 217억·전체 348억. **4분기 실적은 12/9 ET 장 마감 후(KST 12/10 아침) 발표 — 이 편 작성 시점(12/9 17시 KST) 미발표** | ✅ | broadcom.com 64671 |
| 20 | 구리 한계 거리 구체 수치(마벨 컴퓨텍스: 100G 레인 약 5m, 200G 약 2.5m, 400G 랙 안 곤란)는 2차 요약뿐 | ⚠️ 영상에 안 씀(#1 의 9m→6m 로 대신) | 검색 요약 |
| 21 | 브로드컴: 랙 안 짧은 구간은 2028년까지 구리 주류 예측 | 🔶 ⚠️ | 앞 편 팩트시트 #19 |

## 2. 싸움 5개 — 양쪽 주장 · 점수판 · 승부 신호 · 득실

### 싸움 1. 랙 안 규격 — NVLink(엔비디아) 대 이더넷 계열(ESUN·SUE: 브로드컴·아리스타·메타·MS) / UALink(AMD·구글 등)
- 주장: NVLink = 이미 되고 있고 가장 빠르다(7). 이더넷 = 랙 사이도 안도 한 기술, 한 회사에 안 묶임(8·9). UALink = 개방 GPU 규격이지만 실제 제품은 이더넷 위에 올라탐(UALoE, 7).
- 점수판(7): 대량 출하는 NVLink 하나. 이더넷 첫 출하 시작(Tomahawk Ultra, Helios). ESUN 시범 2027·양산 2028, 네이티브 UALink 2027.
- 신호: 2027 이더넷 랙 안 시범이 물량으로 이어지나(아리스타·브로드컴 콜).
- 이기면: NVLink → 엔비디아가 GPU·스위치 묶음 유지 / 이더넷 → 브로드컴 칩·아리스타 장비. 마벨은 양쪽 리타이머(2).

### 싸움 2. 랙 안 전선 — 구리(AEC: 크레도·마벨·아스테라) 대 광(레이저·모듈: 루멘텀·코히런트)
- 주장: 구리 = 싸고 전기 덜 먹음, 브로드컴 2028까지 구리 주류 예측(21). 광 = 거리·속도 한계 없음, 대신 부품(레이저) 병목 → 엔비디아가 각 20억 달러(18).
- 점수판: 속도가 오르면 구리가 닿는 거리 감소 — 마벨 AEC 800G 9m → 1.6T 6m(1). 크레도 선두, 마벨은 DSP → 케이블 직접 판매로 확대(1·2), 특허 합의(3).
- 신호: 마벨 AEC 정식 출시 2027Q1(1), 다음 속도 세대에서 구리가 랙 안을 버티나.
- 이기면: 구리 → AEC 3사 / 광 → 레이저·모듈. 마벨은 루멘텀 인수로 양쪽(18).

### 싸움 3. 광을 어디에 꽂나 — 꽂는 모듈(pluggable) 대 CPO(스위치 칩 옆에 광 부품 붙임: 엔비디아·브로드컴)
- 주장: 모듈 = 이미 물량, 하나만 갈면 됨, 공급사 다양(16). CPO = 전력·장애 감소(회사 주장, 25W→5W, 14), 브로드컴(15).
- 점수판: 800G 모듈이 거의 전부, CPO 는 초기(11·14·15).
- 신호: CPO 박스가 하이퍼스케일러 밖 고객에게 팔리나(미카스 2027Q1, 15).
- 이기면: CPO → 스위치 칩 회사(엔비디아·브로드컴)와 레이저 / 모듈이 버티면 모듈·DSP 회사.

### 싸움 4. 랙 사이 네트워크 — 인피니밴드(엔비디아) 대 이더넷(브로드컴 칩 + 셀레스티카·아리스타·시스코 장비, 엔비디아 Spectrum-X 도 이더넷)
- 점수판(11): 2025 이더넷이 인피니밴드 추월. 2Q26 이더넷 순위: 셀레스티카·엔비디아·아리스타·시스코. → '엔비디아 대 이더넷'이 아니라 '엔비디아의 이더넷 대 개방 이더넷 장비'.
- 신호: 1.6T 램프(2H26), Dell'Oro 다음 분기 순위, 스케일업 이더넷 등장(11).
- 이기면: 이더넷 → 장비·칩 회사 다수, 엔비디아도 Spectrum-X 로 참여 / 인피니밴드는 엔비디아 전용.

### 싸움 5. 신호 처리 칩 DSP — 모듈 안 DSP(마벨·브로드컴·크레도) 대 DSP 를 빼는 길(LPO·CPO)
- 주장: DSP = 속도가 오를수록 필요(마벨 Ara 대량 출하, 17). LPO/CPO = DSP 를 빼 전력·비용 절감(17, 14).
- 점수판: 점유율 추정이 갈려 숫자 안 씀. LPO 는 소량, 대량 채택은 확인 안 됨(17 ⚠️).
- 신호: 800G/1.6T 모듈에서 LPO 대량 채택 발표, 마벨–루멘텀 완료(2027 말).
- 이기면: DSP 필요 → 마벨·브로드컴 / LPO·CPO 확산 → DSP 위협, 레이저·스위치 칩. 마벨은 양쪽(LPO 용 TIA·드라이버 + 루멘텀).

## 3. 해석 (💬 가설)
1. 이름이 많아 헷갈리는 것은 회사 하나가 여러 싸움에 동시에 서 있기 때문이다(엔비디아 = 싸움 1·3·4, 마벨 = 싸움 1·2·5, 브로드컴 = 1·3·4·5).
2. '이기는 쪽'보다 '어느 쪽이 이겨도 파는 회사'(마벨 리타이머, 엔비디아의 이더넷)가 있어 판세와 매출이 같은 방향이 아닐 수 있다.

## 4. 반대·한계
- 점유율·시장 규모 숫자는 출처마다 달라 싸움 5는 숫자 없이 구조만.
- 크레도·아스테라는 소수 고객 의존, 크레도 AEC 100만 개·xAI 는 2차 보도.
- 이 영상은 투자 권유가 아님. 득·손은 매출 구조의 시나리오.

## 5. 올리기 전 해야 할 것
1. 브로드컴 4분기(12/9 ET 장 마감 후) 반영 — 이 편은 '발표 전' 상태로 작성.
2. 크레도–마벨 합의(3) 크레도 IR 본문 확인.
3. 아리스타·시스코 IR 원문(🔶).

## 6. 영상 소스 표
| 누가 | 주소 | 쓸 문장 | 권리 | 상태 |
|---|---|---|---|---|
| 마벨 AEC 보도자료(원문 화면) | https://investor.marvell.com/news-events/press-releases/detail/1046/marvell-introduces-industry-leading-active-electrical-cable-product-line-to-extend-copper-reach-for-ai-infrastructure | 케이블 직접 판매·도달 거리 | official | 확보(캡처) |
| Dell'Oro 2Q26 | https://www.delloro.com/?p=25709 | 이더넷 AI 백엔드 순위 | 보도자료 | 확보(캡처) |
| 아리스타 울랄·브로드컴 담당자·로빈스 | 콜·The Register | 발언 | broadcast | 원본 영상 없음 — 클라우드 봇 확인 우회 금지, PC clip-fetch 필요 → 인용 장면 |

---
## 출처 주소 (번호 = 위 표)
1. https://investor.marvell.com/news-events/press-releases/detail/1046/marvell-introduces-industry-leading-active-electrical-cable-product-line-to-extend-copper-reach-for-ai-infrastructure
2. https://investor.marvell.com/news-events/press-releases/detail/1039/marvell-bolsters-connectivity-portfolio-with-new-3-2t-protocol-aware-retimer-and-second-generation-1-6t-aec-dsp · https://investor.marvell.com/_assets/_bc710563fb402b67d23d1ee89c2f36d9/marvell/news/2022-03-02_Marvell_Expands_Interconnect_Portfolio_with_240.pdf
3. https://s205.q4cdn.com/511065572/files/doc_news/Credo-Reaches-Settlement-in-Patent-Dispute-2026.pdf
4. https://investor.marvell.com/news-events/press-releases/detail/1045/marvell-technology-inc-reports-third-quarter-of-fiscal-year-2027-financial-results-and-provides-update-on-lumentum-transaction
5. https://fool.com/investing/2026/12/02/why-credo-technology-group-stock-tumbled-today
6. https://www.financialcontent.com/article/gnwcq-2026-11-3-astera-labs-reports-third-quarter-2026-financial-results
7. 앞 편 `02_script/factcheck.md`(A-3·A-9·A-10) · https://www.networkworld.com/article/4155357/new-v2-ualink-specification-aims-to-catch-up-to-nvlink.html
8. https://www.theregister.com/2025/07/15/broadcom_ethernet_scale_up/
9. https://siliconangle.com/2026/11/04/aristas-record-quarter-shows-the-network-has-become-central-to-ai/
10. https://www.nextplatform.com/connect/2026/08/31/in-the-long-run-nvidia-nvswitch-is-the-infiniband-of-scale-up-ai-networks/5293474
11. https://www.delloro.com/?p=25709 · https://www.delloro.com/2026-predictions-data-center-switch-frontend-ai-backed-networks/
12. https://www.nextplatform.com/compute/2026-11-18/nvidia-breaks-revenue-and-profit-records-and-will-keep-doing-it/5310669
14. https://www.nvidia.com/silicon-photonics/
15. https://www.servethehome.com/broadcom-tomahawk-6-davisson-102-4t-switch-with-co-packaged-optics-shipping/ · https://www.storagereview.com/news/broadcom-ships-tomahawk-6-davisson-cpo-ethernet-switch-doubling-bandwidth-to-102-4-tb-s-for-ai-fabrics
17. https://www.marvell.com/solutions/data-center/optical-dsp.html
18. https://investor.marvell.com/news-events/press-releases/detail/1040/marvell-and-lumentum-to-combine-creating-a-category-leader-in-ai-connectivity · https://nvidianews.nvidia.com/news/nvidia-announces-strategic-partnership-with-lumentum-to-develop-state-of-the-art-optics-technology
19. https://www.broadcom.com/company/news/financial-releases/64671

## 해석
- [1] 헷갈리는 이유는 한 회사가 여러 싸움에 동시에 서 있어서 (근거: 7·2·14·11).
- [2] 이기는 쪽과 매출이 늘어나는 쪽이 같지 않을 수 있음 — 마벨 리타이머는 규격 무관, 엔비디아는 이더넷으로도 2위 (근거: 2·11).

## 자료 지도
| 날짜 | 종류 | 자료 | 핵심 | 의미 |
|---|---|---|---|---|
| 2022-03-02 | 보고서 | 마벨 AEC DSP 첫 발표 [2] | AEC 칩 판매 시작 | 마벨은 이미 AEC 시장에 있었음 |
| 2025-07-15 | 발언 | 브로드컴 담당자, The Register [8] | UALink 불신, Tomahawk Ultra | 이더넷으로 랙 안까지 |
| 2025-10-13 | 보고서 | OCP ESUN 출범 [7] | 브로드컴·엔비디아·마벨 등 | 랙 안 이더넷 표준 |
| 2026-03-02 | 행동 | 엔비디아 → 루멘텀·코히런트 20억씩 [18] | 레이저 확보 | 빛이 병목이라는 행동 |
| 2026-09-03 | 보고서 | Dell'Oro 2Q26 [11] | 이더넷 AI 백엔드 순위 | 랙 사이는 이더넷이 앞 |
| 2026-10-13 | 보고서 | 마벨 3.2T 리타이머 [2] | 이더넷·UALink·ESUN 지원 | 규격 어느 쪽이든 판매 |
| 2026-11-02 | 행동 | 마벨–루멘텀 [18] | 칩 회사가 광을 인수 | 구리·광 양쪽에 걸침 |
| 2026-11-17 | 발언 | 크레도–마벨 특허 합의 [3] | 분쟁 정리 | 마벨 케이블 진입의 걸림돌 해소 |
| 2026-12-08 | 보고서 | 마벨 AEC 케이블 제품군 [1] | 칩에서 케이블로 확대 | 크레도와 직접 경쟁 |

## 직접 계산 (💬)
- 마벨 AEC 도달 거리 800G 9m → 1.6T 6m = 속도 2배에 거리 약 2/3 [1]
- 엔비디아 CPO 주장: 25W ÷ 5W = 5배 (회사 주장) [14]
- 아리스타 AI 네트워킹 35억 → 70억 = 2.0배 [13]

## 틀리는 경우
- ESUN·UALink 랙이 2027년 상반기에 NVLink 수준으로 물량이 나오면 → '랙 안은 NVLink 가 앞선다'는 점수판이 바뀜.
- 구리가 다음 속도 세대에서도 랙 안을 버티면 → '빛이 일찍 들어온다'는 시나리오가 늦어짐.
- LPO 가 2027년에 대량 채택되면 → DSP 쪽 매출 전망이 꺾임.

## 신호
- 브로드컴 4분기 FY26(12/9 ET 장 마감 후): AI 반도체 217억 달러 전망 달성, Tomahawk Ultra·CPO 언급 [19]
- 이더넷 랙 안 시범·물량(2027): 아리스타 ESUN, 네이티브 UALink 스위치 [7·9]
- 마벨 AEC 케이블 정식 출시(2027Q1)와 구리 한계 [1]
- CPO 박스가 하이퍼스케일러 밖 고객에게 팔리는지 [15]

## 파급 경로
- 규격 선택 → 스위치·리타이머·케이블 중 누가 팔리는지 결정, 전선 선택(구리·광) → AEC·레이저 매출 배분, 광 꽂는 위치 → 모듈·DSP 대 스위치 칩.

## 주의할 점
- 구리 한계 거리 수치(20)와 DSP 점유율(17)은 영상에 쓰지 않음.
- 크레도 AEC 100만 개·xAI 는 2차 보도.
- 이 영상은 투자 권유가 아니며 특정 기업의 주가를 전망하지 않음.

## 매체 프레임
| 매체 | 날짜 | 제목·강조점 | 빠진 것 | 입장 |
|---|---|---|---|---|
| Dell'Oro (해외, 리서치) | 2026-09-03 | AI 백엔드 스위치가 프론트엔드를 넘음, 이더넷 순위 | 인피니밴드 개별 숫자 비공개 | 중립 |
| The Next Platform (해외) | 2026-08-31 | NVSwitch 는 스케일업의 인피니밴드 | 이더넷 출하 일정 | 중립(엔비디아 단기 우위) |
| Credo·마벨 IR (회사) | 2026-11-17·12-08 | 합의·케이블 직접 판매 | 크레도 쪽 대응 | 각자 입장 |
| 국내 매체 | — | 이 편에서는 확인 안 함 | | |

## 인사이트
| 누가 | 어디서 | 날짜(ET) | 원문 | 입장 | 근거 | 주소 |
|---|---|---|---|---|---|---|
| 제이시리 울랄 (아리스타 CEO) | 3분기 실적 콜 | 2026-11-03 | "it's going to be ESUN" | 랙 안도 이더넷 | ESUN 시범 2027·양산 2028 | https://siliconangle.com/2026/11/04/aristas-record-quarter-shows-the-network-has-become-central-to-ai/ |
| 페테 델 베키오 (브로드컴 제품 라인 매니저) | The Register | 2025-07-15 | "we just don't think UALink is going to go anywhere" | UALink 보다 이더넷 | 랙 안·밖을 한 기술로 | https://www.theregister.com/2025/07/15/broadcom_ethernet_scale_up/ |
| 시 왕 (마벨 연결사업 총괄) | 보도자료 | 2026-12-08 | "the industry's longest copper reach" | 구리를 최대한 쓰게 | 800G 9m·1.6T 6m | https://investor.marvell.com/news-events/press-releases/detail/1046/marvell-introduces-industry-leading-active-electrical-cable-product-line-to-extend-copper-reach-for-ai-infrastructure |

## 영상 소스
| 누가 | 공식 채널·주소 | 쓸 문장 | 권리 | 상태 |
|---|---|---|---|---|
| 마벨 AEC 보도자료 | https://investor.marvell.com/news-events/press-releases/detail/1046/marvell-introduces-industry-leading-active-electrical-cable-product-line-to-extend-copper-reach-for-ai-infrastructure | 케이블 직접 판매 | official | 확보(캡처, src_mrvl) |
| Dell'Oro | https://www.delloro.com/?p=25709 | 이더넷 순위 | 보도자료 | 확보(캡처, src_dell) |
| 아리스타 울랄 | 아리스타 IR 3분기 콜 | ESUN 발언 | broadcast | 없음: 클라우드는 봇 확인 우회 금지, PC clip-fetch 필요 — 인용 장면으로 |
