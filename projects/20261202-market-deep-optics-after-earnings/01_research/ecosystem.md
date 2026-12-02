# 광통신·네트워크 생태계 지도 — 조사 노트 (2026-12-02)
표시: [P] 1차 원문 직접 확인 · [S] 이름 있는 2차 보도 · [U] 확인 못 함·엇갈림. 영상에는 [P] 와 출처 밝힌 [S] 만.

## 0. 층 지도 — 세 층은 따로가 아니라 한 줄로 이어짐 (사용자 질문 12-02 '다 연결되어 있지 않나' → **맞음**)
| 층 | 무엇을 잇나 | 거리·지연 | 지금 주류 | 개방 진영 | 이 층의 광·구리 |
|---|---|---|---|---|---|
| 스케일업 | 랙(파드) 안 GPU 끼리 — 한 대의 큰 GPU 처럼 | 수 m, 지연 수백 ns | 엔비디아 NVLink(650 Group: 스케일업 스위치 매출 대부분 [S]) | **ESUN(스케일업용 이더넷)**·UALink(이더넷 위로 터널) | 지금 구리(직접 구리·AEC) → 2027~28 광(CPO/NPO) 논쟁 |
| 스케일아웃 | 랙과 랙 — 수천~수십만 GPU | 수십~수백 m | 이더넷이 인피니밴드 추월(Dell'Oro 2025 이더넷이 2배+ [S]), 그래도 인피니밴드도 성장 | UEC 1.0(2025-06) | 꽂는 광모듈(마벨·브로드컴 DSP) + 짧은 구간 AEC(크리도) |
| 스케일어크로스 | 데이터센터와 데이터센터 | 500m~수백 마일 | 엔비디아 Spectrum-XGS·아리스타 7800 스파인·시에나/노키아 장거리 광 | — | 코히런트 광(장거리) |
- 이어지는 고리: 같은 GPU 하나가 위로는 NVLink/ESUN(스케일업), 옆으로는 NIC → 스위치(스케일아웃), 밖으로는 DCI(스케일어크로스)에 동시에 물림. 스위치 칩(브로드컴·엔비디아·마벨)·DSP(마벨·브로드컴)·레이저(루멘텀·코히런트)·케이블(크리도·앰페놀)·광섬유(코닝)는 **세 층 모두에 들어감** — 층이 커지면 같은 부품 회사들이 다 같이 큼.
- **이더넷이 세 층을 다 먹으려 함**: 스케일아웃은 이미 이더넷 우세(Dell'Oro), 스케일업도 ESUN(창립에 엔비디아·AMD·브로드컴·마벨·아리스타·메타·MS·오픈AI 포함 [P]) · 💭 머피 12/1 "there is no longer a market for dedicated UAL switches" · "Ethernet always wins" · 💭 울랄 11/3 독점 UALink/NVLink 대신 "of course, it's going to be ESUN" — 단 **둘 다 이더넷을 파는 회사**(이해관계) · 반대/단서: NVLink 가 여전히 스케일업 물량의 중심, NVLink Fusion 을 마벨·미디어텍·퀄컴·아마존에 라이선스 [S] · UALink 컨소시엄(커티스 보먼) 3.0(2027-04 목표)로 따라잡겠다 [S] · 브로드컴: 이더넷 위 UALink 는 지연 목표(100~150ns)에 못 미침 [S] · 아리스타 스스로 스케일업은 2027년 "early trials" → **이더넷 스케일업 돈은 대부분 미래**
- 마벨 스스로 로드맵을 뒤집음: 2분기엔 UALink 스위치(115T/57T) 샘플 계획 → 12/1 '전용 UAL 스위치 시장은 더는 없다' [S]

## 0-1. 아리스타 네트웍스 — 이더넷 스위치의 대표
- [P] 2026 3분기(11/3, SEC 8-K https://www.sec.gov/Archives/edgar/data/0001596532/000159653226000252/ex991q326-earningsrelease.htm): 매출 36.58억 달러(+58.5%), 비GAAP 매출총이익률 64.0%, 비GAAP 영업이익률 49.1% · 4분기 39~40억 · ESUN 기반 'Etherlink SU-144'(랙당 가속기 144개, 랙 넘어 1,024개), 7800 AI 스파인 "up to one million XPUs"
- [녹취, 모틀리풀 11/4 https://www.fool.com/earnings/call-transcripts/2026/11/04/arista-anet-q3-2026-earnings-call-transcript/] 2026 AI 35억 달러 · 2027 AI "double to approximately $7 billion"(울랄) · 2027 매출 +38~40%, 약 185억(컨센서스 약 164억 [S]) · "we are supporting 3 types of AI fabrics, scale-up, scale-out and scale-across" · 올해 스케일아웃:스케일어크로스 "roughly 70-30" · CPO 는 "'28 to '30 time frame", "We don't want to build proprietary co-packaged optics." · 💭 **"copper when you can and optics if you must"**(젠슨 황 6월 마벨 무대 발언과 같은 말) · 2027 매출총이익률 62~64%(낮아짐) · 공급 제약(메모리·PCB) · 10% 넘는 고객 "at least 3 and maybe 4"
- [S] 고객 집중: FY2025 상위 두 고객 26%·16%(이름 없음), FY2024 10-K 마이크로소프트 20%·메타 15%
- 안에 든 것: 브로드컴 토마호크·제리코 칩 [P] → 아리스타가 커지면 브로드컴 칩도 팔림. 마벨은 스위치 칩이 아니라 아리스타 포트에 꽂는 광모듈 안 DSP 로 간접 연결, 크리도 AEC 도 포트에 꽂힘(아리스타 800G FAQ: 광·AOC·DAC·AEC·LPO 지원 [P], 공급사 이름은 없음)
- [S] Dell'Oro 이더넷 AI 백엔드 스위치 순위(1·2분기): 1 셀레스티카(화이트박스) 2 엔비디아 3 아리스타(이연 매출로 낮게 잡힘) 4 시스코 · 2분기 백엔드 스위치 매출이 처음으로 프런트엔드 추월

## 0-2. 엔비디아 네트워크
- [P] FY27 3분기(11/17): 매출 1,158억 달러(+103%), 데이터센터 1,076억 · 4분기 1,300억 ±3% · 보도자료에 콜레트 크레스 '임시 CEO 겸 CFO' — 젠슨 황 퇴진 경위는 별도 확인(심층 후보 #4, 영상에선 다루지 않음)
- [S] 네트워크 매출 "more than $21 billion"(크레스, 콜) · Next Platform 추정(회사 수치 아님): 인피니밴드 93억·이더넷 66억·NVSwitch 54억 → **엔비디아 한 회사의 분기 네트워크 매출(약 210억)이 아리스타 연 매출(약 133억)보다 큼** · 크레스: 스케일아웃 CPO "in volume production" [S]

## A. 광섬유·수동 부품 — 코닝
- [P] 2026 3분기(10/27~28): 광통신 부문 매출 23.79억 달러(+44% 전년, +15% 전 분기), 기업 네트워크 +84%, 그 안의 생성형 AI 제품 매출 전년 대비 두 배 넘게 · 웬델 윅스 "faster adoption of our innovations helped us double our Gen AI sales year over year" · 보도자료: 생성형 AI 매출 증가가 GPU 출하 증가보다 빠름 · 4분기 코어 매출 52~53억 https://finviz.com/news/408572/corning-delivers-outstanding-third-quarter-results1
- [P] 엔비디아-코닝 장기 협력(2026-05-06): 미국 광연결 생산능력 10배, 광섬유 50%+ 증설, NC·TX 공장 3곳 · 젠슨 황 "AI is driving the largest infrastructure buildout of our time." https://nvidianews.nvidia.com/news/nvidia-and-corning-announce-long-term-partnership-to-strengthen-us-manufacturing-for-ai-infrastructure · [U] 투자 금액 3억 vs 5억 달러 보도 엇갈림 → 금액 쓰지 않음
- [P, 판매사 주장] 코닝 "AI data centers require over 10 times more fiber, compared to traditional data centers" — 독립 측정 못 찾음 → '코닝은 … 라고 말한다'로만
- [S] 메타-코닝 2030년까지 최대 60억 달러(포춘 1/27, 윅스 "amount of fiber per data center is going to explode")

## B. 구리 연결·커넥터 — 앰페놀·크리도
- [S] 앰페놀 3분기(10/28): 매출 102억 달러(+65%, 유기적 +37%), IT 데이터통신이 매출의 48%·+117% 전년, 그중 AI 가 약 4분의 3 · 애덤 노위트 AI 고객은 "require more copper, optical and power interconnect products" → **구리와 빛이 함께 는다**(대체가 아니라 동반)
- [S] 크리도 AEC "de-facto standard for intra-rack applications"(Zacks) · 경쟁: 마벨·브로드컴(DSP)·아스테라 · AEC 점유율 숫자 없음 [U]

## C. 스케일업 칩(엔비디아 밖) — 아스테라·AMD·ESUN·브로드컴
- [P] 아스테라 랩스 3분기(11/3): 매출 5.849억 달러(+154% 전년), 4분기 7.3~7.5억 · 지텐드라 모한 Scorpio 스위치가 "largest product family by revenue" https://finviz.com/news/414695/astera-labs-reports-third-quarter-2026-financial-results · [S] UALink 매출은 아직 없음, 2027년 이후 점진
- [S] AMD Helios 랙(MI455X, GPU 72개)은 네이티브 UALink 스위치 칩이 늦어 **'UALink over Ethernet'**(이더넷 스위치 12개)로 출발 · HPE 는 브로드컴 토마호크 6 기반 주니퍼 스위치 → 2026년 현실에서 UALink 도 이더넷 하드웨어 위를 달림 (마벨 머피 "Ethernet always wins"와 같은 방향)
- [P급 OCP] **ESUN**(스케일업용 이더넷, OCP 작업반) 2025-10 출범, 창립 12곳: AMD·아리스타·Arm·브로드컴·시스코·HPE·마벨·메타·마이크로소프트·**엔비디아**·오픈AI·오라클 · ESUN 1.0 기본 규격(메타·MS 작성) 2026-03-10 발표 · 회원 수 175+ vs 237 엇갈림 [U]
- [P급] 브로드컴 토마호크 울트라(2025-07 출하), XPU 사이 지연 400ns 미만 · 2026년 이름 있는 배치 사례 [U]

## D. 데이터센터 사이(스케일어크로스) — 시에나·노키아·엔비디아
- [S] 시에나 FY26 3분기(9/3): 매출 16.7억(+37%), 10% 넘는 고객 둘 합 41.7%(둘 다 하이퍼스케일러), 클라우드 고객이 매출의 53% · FY27 83억+ 전망 · 게리 스미스 "Optics have become the indispensable element for next-generation AI architectures." · 수주잔고 100억+ · CFO 마크 그래프 핵심 부품 2029년까지 확보, 가격 인상 한 자릿수 후반~"high-teens, low-20s" → **공급 부족 = 가격 결정력**
- [S] 노키아 3분기(10/22): 광네트워크 +18%, IP +43%, AI·클라우드 고객 매출 +123%(그룹의 12%) — AI·클라우드 빼면 네트워크 인프라 성장 약 2%(Light Reading) → **성장 거의 전부가 AI 고객**
- [P급] 엔비디아 Spectrum-XGS(2025-08) 이름 확인된 사용처 코어위브

## E. 돈의 출발점 — 설비투자와 네트워크 몫
| 회사 | 2026 설비투자(3분기 콜 뒤) | 비고 |
|---|---|---|
| 메타 | 1,350~1,450억 | 2027 "aggressive" |
| 마이크로소프트(2026년) | 약 1,700억(약 1,750억에서 낮춤) | 외부 용량 인도 지연 |
| 알파벳 | 1,950~2,050억 | 2027 "significantly higher" |
| 아마존 | 약 2,200억 | 상향인지 유지인지 엇갈림 [U] |
- [S] 넷 합 약 7,200~7,400억 달러 — 각 회사 보도자료로 재확인 필요. 2027 약 1조+(무디스·뱅가드 추정)
- 네트워크 몫(분모가 다 다름 — 출처를 꼭 붙임): [P] Epoch AI(2026-05-14) 선행 설비투자의 약 13.0%, 연 환산 총비용의 13.7%(서버 밖 클러스터 비용을 모두 네트워크로 셈 → 위쪽 추정) https://epoch.ai/data-insights/ai-datacenter-cost-breakdown · [S] The Register: 하이퍼스케일러는 10% 넘는 것을 싫어하는데 랙 단위 AI 는 약 20%, 실제 30% 까지 · [S] Dell'Oro AI 백엔드 스위치 2026~30 누적 약 1조 달러, 2030년엔 스케일업이 절반 넘게
- 💬 계산(가설): 7,300억 × 13% ≈ 950억 달러가 네트워크로 — **단, Epoch 비율은 AI 클러스터 기준이고 설비투자 전체엔 건물·전력·일반 서버가 섞임** → 영상에서는 '만약 전부 AI 클러스터라면 위쪽 한계' 로만, 또는 쓰지 않음

## F. 하이퍼스케일러 밖 구매자
- [S] 코어위브 3분기(11/10): 2026 설비투자 370~390억, 수주잔고 1,325억 달러, 2027 설비투자는 확정 잔고만 보면 거의 평탄
- xAI: 새 네트워크 숫자 없음 — 크리도 콜의 '빛 → 구리' 사례만 [녹취]
