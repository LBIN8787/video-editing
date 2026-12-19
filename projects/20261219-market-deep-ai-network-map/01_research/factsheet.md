# AI 데이터센터 네트워킹 — 층(레이어)과 회사 관계 팩트시트

- 작성: 2026-12-19 (조사 기준일)
- 범위: Nvidia, Broadcom, Arista, Cisco, Marvell, Credo, Astera Labs
- 표기: ✅ 1차 출처 확인 · 💭 실명 인물 발언(1차 출처 확인) · ⚠️ 확인 못 함 / 주의
- 1차 출처만 사실로 씀: SEC 공시(10-K/10-Q/8-K 보도자료), 회사 보도자료·제품 페이지·블로그, 공식 키노트. 실적 콜 녹취는 **Motley Fool 녹취(MF)** 로 표시. 녹취는 자동 전사 오류 가능 — 대본에 쓰기 전 공식 음성/웹캐스트로 한 번 더 대조 권장.
- WebFetch 가 원문을 요약·발췌해 돌려준 것이라, 인용문은 "핵심 구절" 단위로 적음. 화면 인용 전 원문 대조 필요.
- 파일 다운로드 없음(PDF 포함). 접근 막힌 페이지는 ⚠️로 표시.

---

## 0. 이미 확인된 사실 (이전 조사, 재확인하지 않음 — 그대로 인용 가능)

- ✅ Nvidia NVL72 랙에 구리 케이블 5,000개 이상 (Nvidia 블로그, 2024-10)
- 💭 젠슨 황 GTC2025: 구리는 "a meter or two"
- 💭 젠슨 황 GTC2026: "both copper and co-packaged optics", NVL576 = 8랙 × 72
- ✅ Marvell FY27 3분기(2026-12-01 발표): 매출 $3.155B, 데이터센터 $2.6504B(전년비 +75%), scale-up 광학 "effectively zero today" → FY2028 말 연환산 $1B 초과
- ✅ Credo FY27 2분기(2026-12-01 발표): 매출 $540.2M(전년비 +101.5%), AEC 최대 7m, 한 고객 약 50%, 광학 올해 10배 이상
- 💭 혹 탄(Broadcom) 2026-03-04: scale-up은 "copper as long as possible", "CPOs will come in its time"

---

## 1. 층(레이어) 지도 — 공식 문서의 정의

### 1-1. 세 가지 거리: scale-up / scale-out / scale-across (Broadcom 정의가 가장 간결)
- ✅ **Scale-up**: "Scale-up networking optimizes communication within a rack or across a small group of tightly coupled racks." 보통 스위치 한 단(single switching tier)으로 묶음.
- ✅ **Scale-out**: "Scale-out enables high performance networking across racks and within a data center." 여러 scale-up 묶음을 한 데이터센터 안에서 다단(Clos) 네트워크로 연결.
- ✅ **Scale-across**: "Scale-across networking connects distributed scale-out clusters over metro and regional distances." 수백 km 떨어진 데이터센터끼리 연결.
  - 출처: Broadcom "What is Scale-across Networking" https://www.broadcom.com/topics/what-is-scale-across-networking-for-ai-clusters

### 1-2. Scale-up 층 (랙 안, GPU↔GPU)
- ✅ **NVLink**: "NVLink is a 3 TB/s bidirectional, direct GPU-to-GPU interconnect" (6세대, Vera Rubin 기준). https://www.nvidia.com/en-us/data-center/nvlink/
- ✅ **NVLink Switch**: "The NVIDIA NVLink Switch chips connect multiple NVLinks to provide all-to-all GPU communication". Vera Rubin NVL72 는 72 GPU 를 all-to-all 로 묶어 총 216 TB/s. ("Preliminary specifications; may be subject to change") 같은 URL.
- ✅ **NVLink Fusion**: 하이퍼스케일러가 자체 프로세서(커스텀 칩)를 Nvidia 랙 구조에 넣게 해 주는 연결 기술·IP. 페이지 부제 "Semi-custom AI infrastructure with industry-proven AI scale-up performance and rack-scale architecture." https://www.nvidia.com/en-us/data-center/nvlink-fusion/
- ✅ **UALink (개방 표준 진영)**: UALink 200G 1.0 사양, 2025-04 비준. 한 AI pod 안에서 가속기 최대 1,024개를 레인당 200G 로 scale-up 연결. (UALink 컨소시엄 보도자료, 2025-04) https://ualinkconsortium.org/members/ 및 사양 발표
  - ✅ 프로모터(이사회) 12곳: Alibaba, AWS, AMD, Apple, Astera Labs, Cisco, Google, HPE, Intel, Meta, Microsoft, Synopsys. (회원 페이지, 2026-12-19 조회) https://ualinkconsortium.org/members/
  - ✅ Broadcom·Marvell·Credo 는 **Contributor** 회원. Nvidia·Arista 는 목록에 없음. (같은 페이지)
  - ⚠️ 회원 페이지 머리말이 프로모터 "13"이라 했다는 추출 결과가 있었으나 실제 나열은 12곳 — 화면에는 이름 목록만 쓸 것.
- ✅ **Ethernet 으로 scale-up (Broadcom SUE)**: Tomahawk Ultra + Scale-Up Ethernet(SUE) 조합으로 XPU↔XPU 400ns 미만, 스위치 지연 "250ns switch latency at full 51.2 Tbps throughput". (Broadcom 보도자료, 2025-07-15) https://www.broadcom.com/company/news/product-releases/63341
- ✅ **Ethernet 으로 scale-up (Arista ESUN/SU-144)**: Etherlink SU-144 = Ethernet 기반 scale-up 구조, 단일 홉으로 가속기 최대 144개, 랙 간 구성으로 1,024 XPU. ESUN(Ethernet for Scale-up Networks) 기반. 공동 설계 파트너 AMD, Arm, Broadcom, d-Matrix, Meta, Microsoft, Qualcomm. (Arista 보도자료, 2026-10-07) https://investors.arista.com/Communications/Press-Releases-and-Events/Press-Release-Detail/2026/Arista-Announces-Rack-Scale-Architectures-for-Scale-Up-and-Scale-Out-AI-Fabrics/default.aspx

### 1-3. Scale-out 층 (랙↔랙, 데이터센터 안)
- ✅ **Spectrum-X (Nvidia Ethernet)**: "the world's first end-to-end, AI-optimized Ethernet platform" — "purpose-built Ethernet switches and SuperNICs"로 구성. SuperNIC 는 GPU 서버 간 RoCE 연결을 맡는 네트워크 가속기. 주장: 일반(OTS) Ethernet 대비 AI 네트워크 성능 1.6배(비교 기준은 페이지에 정의 없음). https://www.nvidia.com/en-us/networking/spectrumx/
- ✅ **Spectrum-X Photonics(CPO)**: 광학을 스위치 ASIC 과 같은 패키지에 둠. 플러그형 대비 전력효율 5배, 신뢰성 15배, 지연 10% 낮음(회사 주장). 같은 URL.
- ✅ **Tomahawk 6 (Broadcom)**: "102.4 Terabits/sec of switching capacity in a single chip". scale-up 512 XPU, scale-out 2단 네트워크로 10만+ XPU(링크당 200Gbps). (2025-06-03) https://www.broadcom.com/company/news/product-releases/63146
- ✅ **InfiniBand**: Nvidia 10-K(FY2026)에서 데이터센터 네트워킹 성장 요인으로 "Ethernet and InfiniBand platforms" 언급(아래 2-1).

### 1-4. 서버 안 층 (PCIe·리타이머·패브릭 스위치)
- ✅ **Astera Scorpio X-Series**: "Largest Open, Memory-Semantic Fabric Switch for AI Scale-up", 최대 320레인. https://www.asteralabs.com/products/scorpio-smart-fabric-switch/
- ✅ **Astera Scorpio P-Series**: "Broadest Family of PCIe 6 Fabric Switches", 32~320레인. 예시 토폴로지에 "High performance GPU to NIC scale-out with modular server design". 같은 URL.
- ✅ **Astera Aries 7**: "the industry's first and broadest PCIe® 7 signal conditioning portfolio"(리타이머 계열), 2026년 4분기 일부 고객 샘플. (Astera 3분기 실적 보도자료, 8-K Ex.99.1, 2026-11-03) https://www.sec.gov/Archives/edgar/data/0001736297/000173629726000044/q326exhibit991.htm
- 💭 지텐드라 모한(Astera CEO), 리타이머 경제학: "every time we double the data rate, we can expect to get a 20%, 25%, 30% increase in ASP." (Q3 2026 콜, MF, 2026-11-04) https://www.fool.com/earnings/call-transcripts/2026/11/04/astera-labs-alab-q3-2026-earnings-call-transcript/

### 1-5. 케이블 층 (구리 AEC ↔ 광)
- ✅ **AEC 정의(Credo)**: "Active Electrical Cables (AECs) are narrow gauge copper cables with industry-standard connectors at each end." 도달거리 0.5m~7m, AOC 대비 전력 "Up to 50% less power"(회사 주장, 조건 미기재). Credo 는 "Credo invented Active Electrical Cables (AECs)"라고 씀. https://credosemi.com/products/hiwire-aec/
- 💭 빌 브레넌(Credo CEO): "Within the rack, copper remains compelling for reliability." / "So we see AECs growing, but we see optics growing faster." (FY27 Q2 콜, MF, 2026-12-02) https://www.fool.com/earnings/call-transcripts/2026/12/02/credo-tech-crdo-q2-2027-earnings-call-transcript/
- 💭 브레넌: 1.6T ZeroFlap ALC(마이크로VCSEL) — "addressing pluggable connections up to 50 meters, well beyond the practical reach of copper at these speeds." 첫 ALC 매출 목표 FY2028. (같은 콜)

### 1-6. 건물↔건물 층 (DCI / scale-across, 광 DSP)
- ✅ **Jericho4 (Broadcom)**: 100km 넘는 구간에서 무손실 RoCE, 여러 데이터센터에 걸쳐 XPU 100만 개 이상 연결하도록 설계, 단일 시스템 3.2Tb/s HyperPort 36,000개, 3nm. (Broadcom, 2025-08) https://investors.broadcom.com/news-releases/news-release-details/broadcom-ships-jericho4-enabling-distributed-ai-computing-across
  - ⚠️ 이 페이지는 WebFetch 에서 403 — 검색 요약으로만 확인. 수치 인용 전 브라우저로 원문 확인 필요. 같은 보도자료 판본에 "now shipping"과 "sampling"이 섞여 있다는 보고도 있음.
- ✅ **Spectrum-XGS (Nvidia)**: "Spectrum-XGS Ethernet is built for scaling across multiple disparate data centers." 수백 km 떨어진 사이트를 하나의 AI "super-factory"로 연결, 사이트 간 NCCL 성능 1.9배(회사 주장). https://www.nvidia.com/en-us/networking/spectrumx/
- 💭 맷 머피(Marvell CEO): scale-across 대역폭 수요가 "more than 10x greater than those of today's front-end DCI networks", 근거로 "our strength in coherent DSP-enabled 1.6T ZR and ZR+ modules". scale-across 매출은 "already approaching $1 billion annual run rate". (FY27 Q3 콜, MF, 2026-12-02) https://www.fool.com/earnings/call-transcripts/2026/12/02/marvell-mrvl-q3-2027-earnings-call-transcript/
- 💭 혹 탄(Broadcom): Jericho 는 데이터센터끼리 잇는 용도 — "we're using this product we have called Jericho to connect." (FY26 Q4 콜, MF, 2026-12-10) https://www.fool.com/earnings/call-transcripts/2026/12/10/broadcom-avgo-q4-2026-earnings-call-transcript/

---

## 2. 회사별 최근 분기 (2026-12-19 기준 발표분)

### 2-1. Nvidia — FY2027 3분기 (2026-10-25 종료, 2026-11-17 발표)
- ✅ 매출 $115.8B, 전년비 +103%, 전분기비 +20%. 데이터센터 $107.6B, 전년비 +110%, 전분기비 +21%. 4분기 가이던스 $130.0B ±3%. (Nvidia 보도자료, 2026-11-17) https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027
- ✅ 보도자료에는 컴퓨트/네트워킹 분리 수치 없음.
- 💭 콜렛 크레스(당시 임시 CEO 겸 CFO): "Our networking franchise continues to scale with Q3 revenue exceeding $21 billion." (Q3 FY27 콜, MF, 2026-11-18) https://www.fool.com/earnings/call-transcripts/2026/11/18/nvidia-nvda-q3-2027-earnings-call-transcript/
  - → 네트워킹 3분기 매출 **$21B 초과**. 데이터센터 $107.6B 대비 약 20% (우리 계산, 근사).
- 💭 크레스: "Our co-packaged optics road map remains on track with CPO scale-out in volume production." / Lambda 가 NVIDIA Photonics CPO 스위치를 처음으로 실제 운영 배치(GB300 GPU 1만 개 이상 연결). (같은 콜)
- ✅ 보도자료: Meta 가 "Vera Rubin, Vera CPUs, NVIDIA Spectrum-X™ networking and NVIDIA BlueField-4" 확대 배치 계획. MediaTek 은 "NVIDIA NVLink Fusion™"로 커스텀 XPU 를 Nvidia 랙 구조에 연결. (같은 보도자료)
- ✅ 직전 회계연도(FY2026, 2026-01-25 종료) 10-K: 데이터센터 컴퓨트 +59%, 네트워킹 +142%. "Revenue from Data Center networking grew 142% driven by the introduction and continued ramp of NVLink compute fabric for GB200 and GB300 systems and the growth of Ethernet and InfiniBand platforms." https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm
  - ⚠️ FY2026 네트워킹 달러 금액(약 $31B라는 2차 보도 있음)은 10-K 텍스트 추출에서 확인 못 함.
- ⚠️ FY27 Q3 10-Q(2026-12-09 제출, https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)는 MD&A 부분이 추출되지 않아 네트워킹 달러·성장률 확인 못 함. 콜 발언($21B 초과)만 사용.
- ✅ 10-Q 주석: "Two direct customers accounted for 18% and 17% of our accounts receivable balance as of October 25, 2026." (매출 비중 아님, 매출채권 비중)
- ✅ **배경(경영진 변동, 네트워킹과 무관하지만 날짜 혼동 주의)**: 2026-11-11 이사회가 젠슨 황의 사임 수리, 크레스 임시 CEO 지명(8-K, 2026-11-12 제출) https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvda-20261111.htm → 2026-11-22 이사회가 황을 CEO·이사로 복귀시킴, 크레스는 CFO 유지(8-K) https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000090/nvda-20261122.htm
  - 따라서 11-17 실적 콜은 황 없이 크레스가 진행. 대본에서 "젠슨 황이 3분기 콜에서 말했다"고 쓰면 오류. 사임 사유·추가 내용은 본 주제 밖이라 미검증(⚠️).

### 2-2. Broadcom — FY2026 4분기 (2026-11-01 종료, 2026-12-09 발표)
- ✅ 매출 $35.4B, 전년비 +97%. AI 반도체 매출 $22.3B, 전년비 +245%. 반도체 솔루션 $26.5B(+140%), 인프라 소프트웨어 $8.9B(+28%). FY27 1분기 가이던스 매출 약 $38.7B, AI 반도체 $26.0B. (8-K Ex.99, 2026-12-09) https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm
- 💭 혹 탄: "The fundamentals of our AI business continue to be strong." (같은 보도자료)
- 💭 혹 탄: "XPU revenue grew 270% year-over-year and represented approximately 75% of our AI revenue." (FY26 Q4 콜, MF, 2026-12-10) https://www.fool.com/earnings/call-transcripts/2026/12/10/broadcom-avgo-q4-2026-earnings-call-transcript/
  - → AI 매출 중 XPU 외(주로 네트워킹) ≈ 25%, 약 $5.6B (우리 계산 = $22.3B × 25%, 회사가 직접 밝힌 네트워킹 금액 아님 ⚠️).
- 💭 혹 탄: "Today, Tomahawk 6, the industry's first 100-terabit switch, remains the only switch in its class," / "In 2027, we're extending our technology leadership with Tomahawk 7, our next-generation 200-terabit switch." (같은 콜)
- 💭 혹 탄: "We have, as you know, established Ethernet as the de facto standard for AI compute clusters, starting with scale-across," … "scale-out which is rack-to-rack, and now scale-up within each rack." (같은 콜)
- 💭 혹 탄: scale-up 은 "we're just at the early stage of that scaling up", 물량은 "middle of -- second half of '27"부터, 그리고 "And it's still very much in copper," (같은 콜)
- 💭 혹 탄: "we have one Tomahawk 6 switch to support 15 to 20 GPU or XPUs." (scale-up 맥락, 같은 콜)
- 💭 혹 탄: AI 연 매출 가이던스 FY2027 $125B(종전 $115B)로 상향. (같은 콜; 2차 보도와 일치)
- 💭 혹 탄: "among our 5 frontier model customers, XPUs are rapidly gaining share from merchant GPUs." / 2028년 "at least 5 next-generation XPUs to 4 customers". (같은 콜)

### 2-3. Arista — 2026년 3분기 (2026-09-30 종료, 2026-11-03 발표)
- ✅ 매출 $3.66B($3,657.6M), 전년비 +58.5%, 전분기비 +20.5%. GAAP 총마진 63.6%, non-GAAP 64.0%. 4분기 가이던스 $3.9~4.0B. (8-K Ex.99.1) https://www.sec.gov/Archives/edgar/data/0001596532/000159653226000252/ex991q326-earningsrelease.htm
- 💭 제이슈리 울랄(CEO): "Arista registered another momentous quarter with the highest year-over-year revenue growth since our IPO" (같은 보도자료)
- 💭 울랄: AI 패브릭 목표 2026년 $3.5B → 2027년 "double to approximately $7 billion". 2026 연간 가이던스 "increasing our annual guidance for the fourth time in 2026 to $13.3 billion." (Q3 2026 콜, MF, 2026-11-04) https://www.fool.com/earnings/call-transcripts/2026/11/04/arista-anet-q3-2026-earnings-call-transcript/
- 💭 샹텔 브라이트하웁트(CFO): 2027 성장 전망 "between 38% and 40%, equating to approximately $18.5 billion at the midpoint." (같은 콜)
- ✅ **고객 집중(10-K 2025, 2026-02 제출)**: "Sales to one end customer represented 16%, 15% and 21% of our total revenue", "sales to the other end customer represented 26%, 20% and 18%"(2025·2024·2023). 10-K는 **이름을 밝히지 않음**. https://www.sec.gov/Archives/edgar/data/1596532/000159653226000013/R9.htm
  - ⚠️ 이 두 고객이 Meta·Microsoft 라는 것은 이번 조사에서 1차 출처로 확인 못 함(콜에서 울랄이 "our dearest ones are M&M"이라고만 함 — MF 녹취). 대본에는 "이름 없는 두 고객이 26%·16%"로 쓰고, M&M 은 "CEO가 콜에서 이렇게 불렀다" 수준으로만.
- 💭 울랄: 10% 이상 고객이 "at least 3 and maybe 4" 될 것 같다. (Q3 콜, MF)
- ✅ **Broadcom 칩 사용(공식)**: 10-K 2025 — "In particular, we are primarily reliant upon our predominant merchant silicon vendor, Broadcom, for our switching chips." https://www.sec.gov/Archives/edgar/data/1596532/000159653226000013/anet-20251231.htm
- ✅ 제품 단위: 7060X6 AI Leaf "employs Broadcom Tomahawk 5® silicon, with a capacity of 51.2 Tbps"; 7800R4 AI Spine 은 "the latest Broadcom Jericho3-AI processors". (Arista 보도자료, 2024-06-05) https://investors.arista.com/Communications/Press-Releases-and-Events/Press-Release-Detail/2024/Arista-Unveils-Etherlink-AI-Networking-Platforms/default.aspx
  - ⚠️ 2026-06-09 보도자료(7060XE7, Tomahawk 6 기반으로 검색 요약됨) https://www.arista.com/en/company/news/press-release/24102-pr-20260609 는 페이지 로딩 실패로 직접 확인 못 함.

### 2-4. Cisco — FY2027 1분기 (2026-10-24 종료, 2026-11-12 발표)
- ✅ 매출 $18.5B, 전년비 +24%. 네트워킹 제품 매출 $11,132M(전년비 +43%). FY27 가이던스 $74.8~75.8B로 상향. "Raised expectation for AI infrastructure revenue from hyperscalers to $9B in FY27" (FY26의 두 배 이상). (Cisco 보도자료, 2026-11-12) https://investor.cisco.com/news/news-details/2026/CISCO-REPORTS-FIRST-QUARTER-EARNINGS/default.aspx
- 💭 척 로빈스(회장 겸 CEO): "We are in the very early stages of a multi-year networking supercycle" (같은 보도자료)
- 💭 로빈스: 하이퍼스케일러 AI 주문 금액은 이번엔 공개 안 함 — 매출 기준 가이던스로 바꾼 이유로 "these gyrations about what -- how many orders did you take in week 7 of Q1." (Q1 FY27 콜, MF, 2026-11-13) https://www.fool.com/earnings/call-transcripts/2026/11/13/cisco-csco-q1-2027-earnings-call-transcript/
- 💭 로빈스: "in the $9 billion, that's other than optics, it's 100% Silicon One-based platforms." / "we've begun to ship the G300 now". 1분기에 P200 기반 scale-across 수주 2건. (같은 콜)
- 💭 마크 패터슨(CFO): 광학 쪽 "We actually had a $1 billion quarter, just last quarter on the optic side." 시스템/광학 비중 "roughly 50-50". (같은 콜)
- 💭 로빈스: 네오클라우드·소버린·기업 고객 AI 인프라 주문 가속, "Nexus data center switches tagged for AI deployments up 47%". (같은 콜)
- 💭 제품 주문 전년비 +21%, 하이퍼스케일러 제외 +14%. AI 디자인윈 이번 분기 3건, 최근 5분기 18건. (같은 콜)
- ⚠️ "AI 인프라 하이퍼스케일러 주문"의 분기 금액: 1차 출처에서 공개되지 않음(회사가 주문 공개 → 매출 가이던스로 전환).

### 2-5. Astera Labs — 2026년 3분기 (2026-09-30 종료, 2026-11-03 발표)
- ✅ 매출 $584.9M, 전분기비 +49%, 전년비 +154%. 4분기 가이던스 $730~750M. Scorpio 가 매출 1위 제품군, "volume production of the Scorpio X-Series 320-lane fabric switch". (8-K Ex.99.1) https://www.sec.gov/Archives/edgar/data/0001736297/000173629726000044/q326exhibit991.htm
- 💭 지텐드라 모한(CEO): Scorpio 가 "ramped to high-volume production and became our largest product family by revenue" (같은 보도자료)
- 💭 Scorpio 연환산 $1B 초과, 3분기에 X-Series 매출이 P-Series 추월. (Q3 2026 콜, MF) https://www.fool.com/earnings/call-transcripts/2026/11/04/astera-labs-alab-q3-2026-earnings-call-transcript/
- 💭 산제이 가젠드라(사장/COO): "Taurus for 800-gig applications began shipping in volume during Q3, and we anticipate solid growth within scale-out Ethernet AECs." (같은 콜)
- 💭 가젠드라: 광학(NPO) 첫 매출 "initial revenue contribution in late 2027", CPO 물량은 주로 2028~29. (같은 콜)
- ✅ **고객 집중(10-Q, 2026-09-30)**: 3분기 매출 기준 고객 A 53%, B 14%, C 10%. 매출채권 A 58%, B 13%. (고객 중엔 최종 고객 대신 구매하는 제조 파트너 포함) https://www.sec.gov/Archives/edgar/data/0001736297/000173629726000045/alab-20260930.htm

### 2-6. Marvell — FY2027 3분기 (이미 확인분 외 추가)
- 💭 맷 머피: "Scale-out interconnect remains our largest business"; FY2027 scale-out 인터커넥트 매출 "expected to approximately double year-over-year". (FY27 Q3 콜, MF, 2026-12-02) https://www.fool.com/earnings/call-transcripts/2026/12/02/marvell-mrvl-q3-2027-earnings-call-transcript/
- 💭 머피: "The transition from copper to optics in scale-up networks is happening now." / "While copper and optical will coexist for a period of time." (같은 콜)
- 💭 머피: 스위칭 매출 FY2028 "significantly exceeding $1 billion". (같은 콜)

### 2-7. Credo — (이미 확인분 외 추가)
- 💭 CFO(녹취상 성 "Fleming"): "Our top 3 end customers each came in at or greater than 10% of revenue in Q2." / "We expect that 3 to 5 customers will be greater than 10% of revenue in the coming quarters." (FY27 Q2 콜, MF) https://www.fool.com/earnings/call-transcripts/2026/12/02/credo-tech-crdo-q2-2027-earnings-call-transcript/
  - ⚠️ CFO 이름 표기는 녹취상 성만 확인. 자막에 이름 쓰기 전 확인.
- 💭 브레넌: "During Q2, one of our largest customers accelerated demand, representing approximately 50% of total revenue." (같은 콜)
- 💭 브레넌: ZeroFlap 광학을 "Credo's second billion-dollar scale franchise"로 기대. 퀄 완료: "a major GPU provider, 1 major hyperscaler and 2 neo clouds". (같은 콜)
- 💭 브레넌: scale-up 고밀도화로 리타이밍이 AEC 에서 보드로 이동 — "The higher density of connections and scale-up architectures favors moving retiming functionality from an AEC onto the system board." (같은 콜)
- 💭 Q3 FY27 가이던스 매출 $645~655M. (같은 콜)

---

## 3. 1차 출처가 직접 말한 관계 (공급·경쟁·협력)

| 관계 | 내용 | 출처 | 표시 |
|---|---|---|---|
| Broadcom → Arista (공급) | Arista: "primarily reliant upon our predominant merchant silicon vendor, Broadcom, for our switching chips" | Arista 10-K 2025 | ✅ |
| Broadcom 칩 → Arista 제품 | 7060X6 = Tomahawk 5, 7800R4 = Jericho3-AI | Arista 보도자료 2024-06-05 | ✅ |
| Arista ↔ Broadcom (공동 설계) | SU-144 scale-up 파트너에 Broadcom 포함 | Arista 보도자료 2026-10-07 | ✅ |
| Nvidia 가 꼽은 네트워킹 경쟁사 | "networking products … include such as AMD, Arista Networks, Broadcom, Cisco Systems, Inc., Hewlett Packard Enterprise Company, Huawei, Intel, Lumentum Holdings Inc., and Marvell Technology, Inc, as well as internal teams of system vendors and large cloud services companies." | Nvidia 10-K FY2026 | ✅ |
| Arista 가 꼽은 경쟁사 | 시장은 "historically been dominated by Cisco"; 그 외 Dell/EMC, Extreme, HPE, Huawei, Juniper, **Nvidia**, 화이트박스 | Arista 10-K 2025 | ✅ |
| Nvidia ↔ Marvell (협력·투자) | "NVIDIA has invested $2 billion in Marvell." "Marvell will provide custom XPUs and NVLink Fusion-compatible scale-up networking." 실리콘 포토닉스 협력 | Nvidia 보도자료 2026-03-31 https://nvidianews.nvidia.com/news/nvidia-ai-ecosystem-expands-as-marvell-joins-forces-through-nvlink-fusion | ✅ |
| NVLink Fusion 초기 참여사 | MediaTek, Marvell, Alchip, Astera Labs, Synopsys, Cadence(설계·솔루션), Fujitsu·Qualcomm CPU | Nvidia 보도자료 2025-05(Computex) https://investor.nvidia.com/news/press-release-details/2025/NVIDIA-Unveils-NVLink-Fusion-for-Industry-to-Build-Semi-Custom-AI-Infrastructure-With-NVIDIA-Partner-Ecosystem/default.aspx | ✅ (검색 요약 경유, 원문 미열람 ⚠️) |
| NVLink Fusion 생태계 확대 | Alchip, Arm, Astera Labs, Ayar Labs, Cadence, Fujitsu, GUC, Intel, Lightmatter, Marvell, MediaTek, Samsung, SiFive, Synopsys | Nvidia 블로그(d-Matrix) https://blogs.nvidia.com/blog/d-matrix-nvlink-fusion/ | ⚠️ 검색 요약으로만 확인 |
| Nvidia ↔ MediaTek | MediaTek 이 NVLink Fusion 으로 커스텀 XPU 연결 | Nvidia FY27 Q3 보도자료 | ✅ |
| Nvidia ↔ Meta | Meta 가 Spectrum-X 네트워킹 확대 배치 계획 | Nvidia FY27 Q3 보도자료 | ✅ |
| Astera ↔ Nvidia/AMD/Intel | 실적 보도자료에 AMD·Intel·NVIDIA 협력, Amazon 워런트 계약 언급 | Astera 8-K 2026-11-03 | ✅ |
| Astera 프로토콜 이동 | 💭 모한: "We have started with PCI Express, gone on to the NVLink Fusion and actively working on UALink." | Astera Q3 콜(MF) | 💭 |
| UALink 진영 | 프로모터: Alibaba, AWS, AMD, Apple, Astera Labs, Cisco, Google, HPE, Intel, Meta, Microsoft, Synopsys / Broadcom·Marvell·Credo 는 Contributor / Nvidia·Arista 없음 | UALink 회원 페이지 | ✅ |
| Marvell 이 본 UALink | 💭 머피: "There's no longer a market for dedicated UAL switches," 고객을 "UAL over Ethernet solutions"로 이동 | Marvell Q3 콜(MF) | 💭 |
| Arista 가 본 NVLink·UALink | 💭 울랄: 개방형 scale-up Ethernet 의 대안을 "proprietary UALink or NVLink"라고 부름 | Arista Q3 콜(MF) | 💭 |
| AEC: Credo vs Astera | Credo "invented AECs"(제품 페이지), Astera Taurus 800G AEC 3분기 대량 출하(콜). 두 회사 모두 서로를 경쟁사로 **명시하진 않음** | Credo 제품 페이지 / Astera 콜 | ✅ + ⚠️(경쟁 명시 없음) |
| Marvell + Lumentum (합병) | 전량 주식 교환, Lumentum 1주당 Marvell 4.500주, 합병 후 지분 Marvell 약 67%·Lumentum 약 33%, 종료 예상 "in the first half of calendar year 2028" | Marvell 8-K Ex.99.1 2026-11-02 https://investor.marvell.com/sec-filings/all-sec-filings/content/0001193125-26-442714/d81187dex991.htm | ✅ |
| Credo 가 본 Marvell-Lumentum | 브레넌: Credo 에 기회가 더 생긴다고 언급 | Credo 콜(MF) | 💭 (요약, 원문 구절 미확보 ⚠️) |
| Cisco ↔ Nvidia | Nvidia FY27 Q3 보도자료에 Cisco "USFP" 플러그형 광 모듈 폼팩터 언급; Cisco 콜에서 USFP는 "still a couple of years out, probably a few years out" | Nvidia 보도자료 / Cisco 콜(MF) | ✅ / 💭 |
| Broadcom vs 머천트 GPU | 💭 탄: 프런티어 고객 5곳에서 "XPUs are rapidly gaining share from merchant GPUs" | Broadcom Q4 콜(MF) | 💭 |

---

## 4. 관계 이야기를 잡아 주는 실명 발언 (회사별 1~2개)

- 💭 **혹 탄 (Broadcom CEO)**, 2026-12-09 콜(MF): "We have, as you know, established Ethernet as the de facto standard for AI compute clusters, starting with scale-across," / "And it's still very much in copper," (scale-up)
- 💭 **제이슈리 울랄 (Arista CEO)**, 2026-11-03 콜(MF): "we were largely staring at a proprietary network cycle such as InfiniBand." / "Just as we were staring at InfiniBand and now we can go, of course, it's going to be Ethernet." / 광학: "We don't want to build proprietary co-packaged optics."
- 💭 **척 로빈스 (Cisco CEO)**, 2026-11-12 보도자료: "We are in the very early stages of a multi-year networking supercycle" / 콜: "in the $9 billion, that's other than optics, it's 100% Silicon One-based platforms."
- 💭 **콜렛 크레스 (Nvidia, 당시 임시 CEO·CFO)**, 2026-11-17 콜(MF): "Our networking franchise continues to scale with Q3 revenue exceeding $21 billion." / "Our co-packaged optics road map remains on track with CPO scale-out in volume production."
- 💭 **젠슨 황 (Nvidia CEO)**, 2026-03-31 보도자료(Marvell 협력): "The inference inflection has arrived. Token generation demand is surging, and the world is racing to build AI factories,"
- 💭 **맷 머피 (Marvell CEO)**, 2026-12-01 콜(MF): "The transition from copper to optics in scale-up networks is happening now." / 2026-11-02 Lumentum 발표: "The companies that move first and help define this transition will set the standard for decades to come."
- 💭 **지텐드라 모한 (Astera CEO)**, 2026-11-03 콜(MF): "Over time, we aim to address the entire scale-up switching TAM." / "some of these links that were previously served with copper will get served with optics as we go into the next generation." / "Those who are in the Ethernet swim lane will continue in that swim lane."
- 💭 **빌 브레넌 (Credo CEO)**, 2026-12-01 콜(MF): "Within the rack, copper remains compelling for reliability." / "So we see AECs growing, but we see optics growing faster."

---

## 5. 반대 근거·위험 (1차 출처가 스스로 밝힌 것)

- ✅ **고객 집중**
  - Arista: 이름 없는 두 고객이 2025년 매출의 26%·16% (10-K).
  - Astera: 2026년 3분기 고객 A 한 곳이 매출 53%, 매출채권 58% (10-Q).
  - Credo: 한 고객 약 50%(콜), 상위 3곳 각 10% 이상(콜).
  - Nvidia: FY2026 직접 고객 두 곳이 매출 22%·14% (10-K). 2026-10-25 기준 직접 고객 두 곳이 매출채권 18%·17% (10-Q).
  - Broadcom: 💭 CFO 커스텀 XPU 고객 2곳에 잔존가치 보증 형태의 벤더 파이낸싱 — "extended vendor financing to 2 customers in the form of residual value guarantees" (Q4 콜, MF). ⚠️ 발언자 이름 녹취 표기("Amie Thuener O'Toole") 확인 필요.
- ✅ **Nvidia 의 자체 Ethernet 이 경쟁자**: Arista 10-K 경쟁사 목록에 Nvidia. 반대로 Nvidia 10-K 경쟁사 목록에 Arista·Broadcom·Cisco·Marvell·Lumentum.
- ✅ **공급 의존**: Arista 스위칭 칩을 Broadcom 에 주로 의존, 일부 부품은 단일 공급원(10-K).
- 💭 **공급 부족**: 울랄 "widespread industry-wide supply chain constraints and shortages" (Arista 콜). 탄 "demand for both XPUs and networking continues to exceed our ability to supply" (Broadcom 콜, 검색 요약 경유 ⚠️).
- 💭 **가시성 약화**: Cisco CFO 패터슨 "second half, we do have a tougher compares and a little bit less visibility" (Cisco 콜).
- 💭 **커스텀 칩(ASIC) 압력**: UBS 애널리스트가 Nvidia 콜에서 프런티어 모델 회사들이 "leaning in even more aggressively on ASIC"이라고 질문, 크레스는 직접 답하지 않음 (Nvidia 콜). Broadcom 은 XPU 가 머천트 GPU 점유율을 가져간다고 발언.
- 💭 **scale-up 시점 불확실**: 탄 — Ethernet scale-up 물량은 2027 하반기부터. 울랄 — "We expect scale-up trials to begin in 2027." 모한 — UALink 는 "not a lot of change … from a customer standpoint". 머피 — 전용 UALink 스위치 시장은 없어졌다.
- 💭 **AEC 의 한계**: 브레넌 스스로 scale-up 고밀도화로 리타이밍이 AEC 에서 보드로 옮겨간다고 함, 광학이 AEC 보다 빨리 성장.
- ✅ **합병 일정 불일치**: Marvell 8-K 보도자료는 Lumentum 합병 종료를 "first half of calendar year 2028"로, 12-01 콜에서 머피는 "by the end of calendar 2027" 목표라고 말함. 대본에서는 "2028년 상반기 예상(회사는 2027년 말 목표)"처럼 둘 다 쓰거나 공식 문서 기준 사용.
- ⚠️ **Nvidia 경영진 변동**: 11월 사임·복귀 사건은 사실(8-K)이지만 사유는 이 조사에서 검증 안 함. 네트워킹 주제에 넣지 말 것을 권장.

---

## 6. 공식 제품 이미지가 있는 페이지 (다운로드 안 함, 출처 표기해서 사용)

- ✅ Broadcom 미디어 키트 "Networking for AI: Ethernet Scale-Up and Scale-Out" — Tomahawk 6 칩 이미지, Jericho4 칩 이미지·배너 확인. 이용 조건 문구는 페이지에 없음 ⚠️. https://www.broadcom.com/company/news/resources/media-kits/networking-for-ai-ethernet-scale-up-scale-out-2025
- ✅ Astera Labs Scorpio X-Series 320레인 보도자료 — Scorpio 렌더 4장(이미지 슬라이더, 다운로드 링크 있음). https://www.asteralabs.com/news/astera-labs-extends-leadership-in-open-ai-scale-up-networking-with-new-320-lane-scorpio-x-series-smart-fabric-switch/
- ✅ Credo HiWire AEC 제품 페이지 — 제품 개요 그래픽(Product-Overview-Zeroflap-AEC) 있음(내용은 텍스트로 확인 불가). https://credosemi.com/products/hiwire-aec/
- ⚠️ Nvidia NVLink 페이지 — "NVLink Switch Chip" 이미지 자리가 있으나 텍스트 추출상 1×1 자리표시자. 브라우저로 직접 확인 필요. https://www.nvidia.com/en-us/data-center/nvlink/
- ⚠️ Nvidia Spectrum-X 페이지 — 텍스트 추출상 제품 사진 없음(유튜브 영상 썸네일만). https://www.nvidia.com/en-us/networking/spectrumx/
- ⚠️ Arista Etherlink 보도자료(2024-06-05) / SU-144 보도자료(2026-10-07) — 이미지 유무 미확인. 위 URL 참조.
- ⚠️ Nvidia 뉴스룸 이미지 갤러리(보도자료별 "_gallery") — 보도자료에 첨부되는 경우가 많으나 이번에 열람 안 함.

---

## 7. 확인 못 한 것 (⚠️ 모음)

1. Nvidia FY27 Q3 네트워킹 매출의 **정확한 금액·성장률**(10-Q MD&A 추출 실패, CFO commentary PDF 미열람). 쓸 수 있는 건 콜의 "exceeding $21 billion"뿐.
2. Nvidia FY2026 네트워킹 연간 달러 금액(10-K 성장률 +142%만 확인).
3. Broadcom AI 네트워킹 매출 금액 — 회사가 분리 공개 안 함. XPU 75% 발언에서 역산한 약 25%는 우리 계산.
4. Arista 상위 2개 고객이 Meta·Microsoft 라는 1차 출처 명시(10-K 무기명).
5. Cisco 하이퍼스케일러 AI 주문의 분기 금액(회사가 공개 방식 변경).
6. Jericho4 보도자료 원문(403), Arista 2026-06-09 보도자료(로딩 실패), NVLink Fusion 2025-05 보도자료 원문 및 d-Matrix 블로그 파트너 목록(검색 요약만).
7. Credo·Astera 가 서로를 AEC 경쟁사로 명시한 1차 문장(없음).
8. Astera·Credo 10-K 경쟁사 목록(미조회).
9. 녹취(MF) 인용 전부 — 자동 전사 가능성. 화면 인용 전 공식 웹캐스트 대조 권장.
