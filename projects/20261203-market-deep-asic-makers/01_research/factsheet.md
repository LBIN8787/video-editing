# 팩트시트 — ASIC 2부작 1편: 브로드컴 vs 마벨, 구글 TPU·아마존 트레이니엄은 누가 만드나

기준 시각: 2026-12-03 KST. 회사 회계연도: 브로드컴 FY26 = 2025-11 ~ 2026-11-01, 마벨 FY27 = 2026-02 ~ 2027-01.
표시: ✅ 1차 출처(공시·회사 발표 원문) 확인 / 🟡 2차 보도만 / 💭 이름 있는 사람·기관의 의견 / 💬 우리 해석 / ⚠️ 쓰지 않음·재확인

## 0. 이어 뻗기 출발점
- 12-01 ASIC 편(y_F69hD7T5A)은 'ASIC 이 GPU 를 대체하나'를 다뤘고, "브로드컴은 칩을 만드는 게 아니라 설계 파트너, 고객이 배우면 일을 가져갈 수 있다"(그 편 factsheet §7-1)를 한 줄로 넘겼다. 이번 편은 그 한 줄을 공급망 축으로 판다.
- 11-28 광학 편(머피 "광학이 데이터센터 안으로")은 2편(공학 축)의 출발점.

## 1. 브로드컴
- ✅ 3분기 FY26(분기 끝 2026-08-02, 발표 09-02): 매출 295.9억 달러(+86%), AI 반도체 167억 달러(+221% y/y, +54% q/q). 4분기 전망 매출 약 348억, AI 반도체 217억(+236%). 혹 탄: "Demand for our custom AI accelerators and networking continues to be very strong." — [8-K ex99](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000076/avgo-08022026x8kxex99.htm)
  - 💬 우리 계산: 3분기 비GAAP 총이익 221.9억 / 매출 295.9억 ≈ 75.0%.
- ✅(전사본) 3분기 콜(09-02): 2026 회계연도 AI 매출 580억(+186%), "Our 6 XPU customers", 앤트로픽 2027 최대 XPU 고객·오픈AI 2위, 2027 AI 매출 약 1,150억 "secured the supply". CFO: XPU 의 메모리 비중 증가가 총마진을 희석(4분기 약 73%, 1년 전 78%). — [Motley Fool 전사본](https://www.fool.com/earnings/call-transcripts/2026/09/09/broadcom-avgo-q3-2026-earnings-call-transcript/) (12-01 편 factsheet §9 에서 원문 확인)
- ✅ 8-K 2026-04-06: 구글과 "Long Term Agreement ... to develop and supply custom Tensor Processing Units ... for Google's future generations of TPUs" + Supply Assurance Agreement "networking and other components ... in Google's next-generation AI racks through up to 2031". 앤트로픽은 2027년부터 브로드컴을 통해 약 3.5GW(앤트로픽의 사업 성과에 달림). 금액 미공개. — [8-K](https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm)
- ✅ 앤트로픽 발표(04-06): 구글·브로드컴과 "multiple gigawatts of next-generation TPU capacity" 2027년부터. — [Anthropic](https://www.anthropic.com/news/google-broadcom-partnership-compute)
- 🟡 Tom's Hardware(2026-05-21): 구글과 2014년부터 TPU 7세대 공동 설계, 3.5D XDSiP 패키징, Tomahawk 6(102.4Tbps)·Jericho 4. — [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/custom-ai-asics-examined-from-broadcom-to-mtia)
- 🟡 AI 매출 중 네트워킹 약 1/3 (2026 1분기 기준, 12-01 편 factsheet).
- 다음 판가름: **4분기 실적 2026-12-09 17:00 ET = 12-10 07:00 KST** — AI 반도체 217억 안/위, XPU 고객 수(6곳에서 늘었나), 2027 약 1,150억 유지, 총마진.

## 2. 마벨
- ✅ 3분기 FY27(분기 끝 2026-10-31, 발표 12-01) 실적 자료 — [PDF](https://investor.marvell.com/_assets/_66a7e50d71ac3b2b30ddb5dd8cbb4a38/marvell/db/3734/35446/presentation/2026_12_01_Marvell_Q3_FY27_financial_business_results_FINAL.pdf)
  - 매출 31.55억 달러(+52% y/y, +15% q/q), 데이터센터 26.5억(+75% y/y, +22% q/q, 전체의 84%), 비GAAP 총마진 58.4%(GAAP 52.8%), 비GAAP EPS 1.11.
  - 4분기 전망 39억(+24% q/q). FY27 데이터센터 약 +65%. **FY28 매출 약 220억(+80%), 데이터센터 약 +100%**.
  - p.17: "Expect custom business to grow >2x y/y in FY28", 스케일어크로스 광학 연 10억 달러 속도에 근접, 스케일업 광학 FY28 말 연 10억 초과 기대, 스위치 FY28 10억 크게 초과.
  - p.6: 맞춤 = "Custom XPU"(AI 가속기) + "Custom XPU attach"(스마트 NIC·스케일업 패브릭·CXL 메모리·보조 프로세서·보안/관리). **"Marvell IP: building blocks for XPU and XPU attach — Die-to-die I/O · SerDes · Dense SRAM · Custom HBM · Packaging · PIVR · Photonics"** ← ASIC 의 몸통 기술 목록(원문 확대 화면 후보).
  - 고객 이름: 자료에 없음.
- ✅ 구글 계약 8-K(보고일 2026-08-18): 07-29 구글과 상업 계약 — "a comprehensive range of custom silicon programs that attach to the TPU ecosystem, including AI inference accelerators, storage controllers, network interface controllers, memory interface controllers, and near-memory compute". 워런트 58,970,907주, 행사가 206.58달러. 1,360,867주는 1년간 분기마다, 나머지는 FY27 3분기 ~ FY33 말 구글 구매 5억 달러마다 1/240씩. 2033-08-18 만료. — [8-K](https://www.sec.gov/Archives/edgar/data/0001835632/000119312526356217/d412696d8k.htm)
  - 💬 계산: 240 × 5억 = 최대 1,200억 달러 구매에서 모두 확정. 8-K 는 마벨이 TPU 본체를 만든다고 하지 않음 — 'TPU 에 붙는' 칩.
  - 💭 Futurum(08-20): 브로드컴은 TPU 세대 자체에 계속, 마벨은 붙는 칩. "Google paid nothing for a claim on 7% of its supplier"(분석가 의견). — [Futurum](https://futurumgroup.com/insights/marvell-attaches-across-googles-tpu-stack-with-a-warrant-vesting-toward-120b/)
- ✅ 루멘텀 합병 발표(8-K, 2026-11-02): 전부 주식, 루멘텀 1주당 마벨 4.5주, 기업가치 약 1,150억 달러(주당 약 1,132달러, 10-28 종가 대비 +23.9%), 합병 뒤 마벨 67%·루멘텀 33%, 마감 2028년 상반기 예정(주주·규제 승인). 머피: "AI infrastructure is undergoing a fundamental architectural shift toward optical connectivity". — [8-K ex99.1](https://www.sec.gov/Archives/edgar/data/0001835632/000119312526442714/d81187dex991.htm)
- 🟡 인베스터 데이(2026-10-06, Futurum 10-09): FY2031 매출 목표 700~900억, 맞춤 매출 FY29 120억 초과·FY31 약 300억, XPU 와 붙는 칩 비중이 FY31 쯤 비슷, 붙는 칩 소켓은 XPU 1개당 1~2개·개당 약 1,000달러, 미국 상위 4개 하이퍼스케일러에 35개 넘는 소켓. 머피 스스로 FY31 은 "5년 AI 투자 붐" 전제. — [Futurum](https://futurumgroup.com/insights/marvell-investor-day-2026-targets-80b-fy-2031-revenue-with-custom-silicon-and-optics/)
- 🟡 Tom's Hardware: 마벨은 "has partnered with Amazon on Trainium and Microsoft on Maia".

## 3. 구글 TPU
- ✅ 본체 개발·공급 = 브로드컴 장기계약(위 §1), 붙는 칩 = 마벨(위 §2).
- 🟡 미디어텍: 비용 절감형 TPU 변형 담당 보도(SDxCentral·DigiTimes, Futurum). 계약 원문 없음 → "보도" 표시로만.
- 🟡 메타: 구글 TPU 상업 고객(블룸버그 via TNW 2026-05-18), 임대인지 구매인지 미확인.
- 💭 구글 주장(Tom's 인용): Ironwood 칩당 TCO 가 GB200 서버보다 약 44% 낮다 — 회사 주장.
- ⚠️ 구글의 앤트로픽 400억 투자·5GW·Ironwood 100만 개(TNW) — 1차 확인 못 함, 쓰지 않음.

## 4. 아마존 트레이니엄
- ✅ 아마존 발표(2026-12-01) — [Trainium3SR](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip)
  - 트레이니엄3SR = 트레이니엄3 + 새 SRAM 칩(디코드 담당). 제한 미리보기.
  - 트레이니엄4: 처음 목표 '연산 6배·메모리 대역폭 4배'에서 "10x the compute, 5x the memory bandwidth, and 2x the memory capacity of Trainium3", 2027년 하반기.
  - 자체 칩(트레이니엄+그래비톤+나이트로) "exceeded a $25 billion annual revenue run rate in the second quarter of 2026", 3분기 세 자릿수 성장(트레이니엄만 따로 공개 안 함).
  - 앤트로픽 클로드는 트레이니엄2 100만 개 이상 위에서, 오픈AI 2027년부터 트레이니엄 2GW 약정, "Trainium powers the majority of traffic on Amazon Bedrock".
  - 설계: 자회사 Annapurna Labs(2015 인수). 트레이니엄 수석 설계자 Ron Diamant.
- 🟡 블룸버그(11-29, 트렌드포스 11-30 인용): 아마존이 트레이니엄을 AWS 밖 고객에게 직접 팔 준비, 완제품 시스템 첫 출하 2027년 말 예상, TSMC 3nm 물량이 과제(피터 디샌티스). 재시: 칩 판매로 치면 연 500억 달러 사업(올해 초 발언, 보도 인용). — [TrendForce](https://www.trendforce.com/news/2026/11/30/news-amazon-reportedly-pushes-direct-ai-chip-sales-to-rival-nvidia-tsmc-3nm-capacity-could-pose-a-challenge/)
- ⚠️ 트레이니엄3 설계를 마벨 대신 알칩이 맡았다는 보도: 원문 기사 접근 실패(403), 분석가 사이에 의견이 갈림 → **단정하지 않는다**. 쓰면 "보도·분석가 사이 엇갈림"으로만.
- ⚠️ 마벨-AWS 2024-12 5년 협력 발표: 원문 페이지 접근 실패 → 재확인 전엔 쓰지 않음.

## 5. 두 회사 비교 (💬 해석, 근거 위)
| | 브로드컴 | 마벨 |
|---|---|---|
| 최근 분기 크기 | AI 반도체 167억 달러(3분기 FY26) | 데이터센터 26.5억(3분기 FY27, AI 외 포함) |
| 무엇을 맞춤으로 | 계산 칩 본체(XPU) — 구글 TPU 장기계약, 고객 6곳 | 본체도 하지만 무게는 '붙는 칩'(NIC·CXL·스케일업)과 광 — 구글과는 붙는 칩 |
| 연결 | 스위치(Tomahawk·Jericho), AI 매출 약 1/3 | 광 DSP·광 엔진, 루멘텀 합병(레이저·모듈) |
| 마진 | 비GAAP 약 75%(3분기 계산), 메모리 비중 늘며 하락 | 비GAAP 58.4% |
| 약점 | 고객 쏠림, 마진 희석, 고객이 배우면 이탈 | 아직 증명 단계(FY31 목표는 5년 붐 전제), 합병 마감 2028 |
- ⚠️ 두 숫자는 정의가 달라(브로드컴 'AI 반도체' vs 마벨 '데이터센터 전체') 배수로 단정하지 않는다. 쓰면 "정의가 다르지만 대략 6배 차이" + 표시.

## 6. 갈리는 고리 (전)
- 💬 고객이 칩 회사가 되어 간다: 구글은 본체(브로드컴)와 붙는 칩(마벨)을 나눠 맡기고 미디어텍도 끌어들임(보도), 아마존은 직접 설계하고 바깥 판매 준비(보도). → 파트너 몫은 '고객이 혼자 못 하는 것'으로 좁혀짐: 마벨 자료 p.6 의 SerDes·맞춤 HBM·패키징·광.
- 💬 그래서 질문이 '누가 더 많이 파나'에서 '누가 고객이 못 하는 것을 더 많이 쥐었나'로 바뀜. 브로드컴은 본체+스위치+공급 확보(물량), 마벨은 빛(루멘텀) — 2편으로.

## 7. 틀리는 경우 (만약에 검수)
1. 고객이 몸통 기술까지 배우면(구글·아마존 내부 SerDes·패키징) — 두 회사 모두 몫 감소.
2. 앤트로픽·오픈AI 같은 큰 고객 한 곳 계획 변경(브로드컴 '사업 성과에 달림' 8-K 문구).
3. 마벨 루멘텀 합병 무산·지연(규제), FY31 목표의 '5년 붐' 전제가 깨질 때.
4. GPU(엔비디아)가 추론 비용에서 다시 앞서면 맞춤 칩 물량 자체가 줄어듦(12-01 편 갈리는 고리).
5. TSMC 3nm·패키징 물량: 칩을 누가 설계하든 생산 줄이 병목(디샌티스 발언 보도).

## 8. 남은 확인 (대본 전)
- [ ] 원본 발언 영상: 맷 머피 12월 실적 뒤 인터뷰(CNBC 등) / AWS re:Invent 2026 키노트 트레이니엄 구간(AWS 공식) / 혹 탄 '고객 6곳' 이외 구간(블룸버그 원본 다른 구간)
- [ ] 미디어텍 TPU 역할 — 보도 표시로만
- [ ] 마벨 AWS 관계 1차 출처 (10-K 고객 집중 문구 등)
