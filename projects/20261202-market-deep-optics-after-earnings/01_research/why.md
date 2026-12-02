# 왜 광통신·네트워크가 AI 의 중심인가 — 거시·원리 축 (2026-12-02, 19 §1-4 원리 축)
표시: [P] 1차 직접 확인 · [S] 2차 · [U] 미확인·우리 계산(💬 가설)

## 한 줄 논리 (💬 해설 — 기관 말 아님)
최첨단 모델은 GPU 한 개에 안 들어감 → 수천~수십만 개가 **한 대의 컴퓨터처럼** 일해야 함 → 계속 서로 데이터를 주고받음 → **네트워크가 산 연산 중 실제로 쓰이는 몫을 정함** → 속도가 오를수록 구리는 1m 안으로 줄어듦 → 전력 한계로 클러스터가 여러 건물·도시로 → 그 사이를 잇는 현실적 수단은 빛.

## 1. 여러 GPU = 한 컴퓨터, 통신의 값
- [P] DeepSeek-V3 기술 보고서(arXiv 2412.19437, 2024-12): 노드를 넘는 전문가 병렬에서 "computation-to-communication ratio of approximately 1:1" — 계산하는 시간만큼 주고받는 데 씀 · H800 의 132 개 SM 중 20 개(약 15%)를 통신 전용으로 · NVLink 160GB/s 가 인피니밴드 50GB/s 의 약 3.2배라 토큰당 최대 4 노드로 제한
- [P] 메타 Llama 3 논문(arXiv 2407.21783, 2024-07): H100 최대 1만 6천 개, 실제 쓰인 연산 비율(MFU) "38-43%" · 54 일 동안 예상 못 한 중단 419 번 중 35 번(약 8%)이 네트워크 스위치·케이블 고장 · "The innermost parallelism requires the highest network bandwidth and lowest latency"
- [S] 구글 Gemini 1.0: TPUv4 로 "여러 데이터센터에 걸쳐" 학습, 4,096 칩 SuperPod 마다 광 스위치
- [P] 엔비디아 길라드 샤이너 블로그(2025-08-21) "the data center is now the computer" · "With NVLink, the entire rack becomes one large GPU."

## 2. 대역폭 차이 — 랙 안(스케일업) vs 랙 밖(스케일아웃)
| 세대 | GPU 당 NVLink | GPU 당 랙 밖 NIC | 차이 |
|---|---|---|---|
| 호퍼 | 900GB/s(8개 묶음) [P] | 400Gb/s = 50GB/s | 약 18배 |
| 블랙웰 NVL72 | 1.8TB/s(랙 130TB/s) [P] | 800Gb/s = 100GB/s | 약 18배 💬 |
| 루빈 NVL72 | 3.6TB/s(랙 260TB/s, '예비') [P] · ⚠️ NVLink 페이지는 3TB/s·216TB/s | 1.6Tb/s = 200GB/s [P] | 약 18배 💬 |
- 💬 의미: 가장 빠른 길(NVLink·짧은 구리)은 랙 안까지만 → 랙을 넘으면 약 18배 느린 길로 떨어짐 → 업계가 묶음 크기를 키우고(8 → 72 → 그 이상) 바깥은 빛으로 짓는 이유. 스케일업 광학 논쟁 = '랙 안의 빠른 길을 랙 밖까지 늘릴 수 있나'.

## 3. 클러스터 크기와 건물 사이
- [P] 마이크로소프트 Fairwater(스콧 거스리, 2025-11-12): GB200·GB300 "hundreds of thousands" · "we have built a dedicated AI WAN optical network to extend Fairwater's scale-up and scale-out networks" · 작년 미국에 광섬유 12만 마일 넘게 · 이유: 수요가 "quickly outpacing the power and space constraints of a single facility" · **"The speed of light is now a key bottleneck"** · 위스콘신-애틀랜타 연결
- [S] 메타 프로메테우스 1GW(2026, 오하이오)·하이페리온 최대 5GW(저커버그 2025-07-14) · xAI 콜로서스 1: H100 10만(2024-07) → 20만(2025-02), 콜로서스 2 는 공식 수치 없음 · 스타게이트 애빌린 GPU 수 보도 엇갈림 → 범위로만

## 4. 물리와 전력 — 왜 구리가 빛에 자리를 내주나
- [P, rev.com 자동 녹취 — 영상으로 확인 필요] 젠슨 황 GTC 2025(2025-03-18): "we use copper as much as we can on scale-up." · GPU 하나에 광모듈 6 개면 "180 watts per GPU, and $6,000 per GPU" · "In a data center, we could save tens of megawatts"
- 💬 가설 계산: 180W ÷ 블랙웰급 GPU 1,000~1,400W ≈ 13~18% — 대략값
- [P] 엔비디아 CPO 보도자료(2025-03-18): 레이저 "4x fewer", 전력 효율 "3.5x" · ⚠️ 이후 페이지는 5배·포트당 25W→5W 로 다름(기준은 모두 꽂는 모듈)
- [P] 엔비디아 개발자 블로그(아시칸 세예디, 2025-08-18): 꽂는 모듈 인터페이스당 "often 30W", CPO "as low as 9W" · 200G 채널 전기 손실 22dB vs 약 4dB
- [S] 구리 도달 거리: 레인당 200G 수동 구리 약 1m(IEEE 802.3 B400G 2021 자료), 400G/레인은 '최소 1m' 목표를 아직 논의 중(표준 아님) → 💬 레인 속도가 두 배가 될 때마다 구리는 1m 쪽으로 — 랙 안은 되고 랙 사이는 안 됨 (크리도 AEC 가 '능동'인 이유: 신호를 다시 세워 7m 까지)
- [P] 반론 자료: 구글 TPUv4 논문(2023) 광 스위치·광부품이 "<5% of system cost and <3% of system power" — 잘 설계하면 빛이 큰 비용 항목이 아님

## 5. 전력 한계 → 여러 곳으로 → 데이터센터 사이(스케일어크로스)
- [P] 엔비디아 Spectrum-XGS(2025-08-22): 단일 데이터센터가 "reaching the limits of power and capacity within a single facility" · 젠슨 황 "we add scale-across to scale-up and scale-out capabilities to link data centers across cities, nations and continents" · 코어위브 CTO 피터 살랑키 "we can connect our data centers into a single, unified supercomputer"
- 💬 연결: AI 의 병목이 GPU → 전력으로 옮겨 가자(심층 #28 전력 가지), 전력이 있는 곳으로 흩어진 건물을 다시 하나로 묶는 데 빛이 필요 → 전력 병목이 광통신 수요를 키우는 고리

## 6. 추론으로 넘어가면 — 네트워크 수요는 늘까 줄까 (양쪽)
- 늘어난다(파는 쪽): [S] 엔비디아 길라드 샤이너 — 추론은 한 상자에서 돈다는 가정이 틀림, 추론 모델·테스트 타임 스케일링이 학습 클러스터처럼 만듦 · 시에나·시스코: 에이전트 추론은 예측 어려운 상시 트래픽 — **모두 네트워크를 파는 회사**
- 덜 늘 수도(반대 자료): [P] 엔비디아 자기 NVL72 참조 설계 표 4 — GPU 사이 동서 연산망이 학습은 '권장', **"Pure Inference" 는 '선택'** → 💬 많은 추론이 랙 하나(NVLink) 안에서 끝나면 스케일업 구리·짧은 연결은 늘지만 스케일아웃 광은 학습 기준 전망보다 천천히 늘 수 있음(가설)
- ⚠️ 이 반대 쪽을 명시적으로 주장한 이름 있는 분석가는 찾지 못함 → 영상에선 '엔비디아 자기 문서'로만

## 7. 같은 틀의 역사 — 2000 년 광섬유 버블
- [S] 2001 년 땅속 광섬유 중 켜진 것 약 5%(Deseret News 2001-06-18), 2002 년 사용 2.7%(앤드루 오들리즈코 인용) · JDS 유니페이스 2001 회계연도 손실 506억 달러(영업권 상각) · 코닝 약 100달러 → 약 1달러(2002)
- [S] 다른 점 — OFC 2025 CEO 패널(Lightwave 2025-04-03): 게리 스미스(시에나, 2000 년을 겪은 사람) "The difference now is that the companies investing are well-financed." · 짐 앤더슨 "we're in the first inning" · 마이클 헐스턴 "No market is up forever and there will be ebbs and flows."
- [S] 버블 쪽: 마이클 버리 1999~2000 비교(Invezz 2026-05 인용, 원문 미확인)
- 💬 구조 차이(가설): 2000 년엔 '트래픽이 올 것'이라는 기대로 빚진 통신사가 깔았음(안 켜진 광섬유가 위험) / 지금은 이미 설치되는 GPU 에 맞춰 사는 부품(GPU 당 모듈 여러 개)이고 사는 쪽은 현금 많은 하이퍼스케일러 → 위험의 자리가 '놀고 있는 광섬유'에서 **'GPU 설비투자 사이클 자체'와 'CPO 가 모듈·레이저 수를 줄이는 것'**으로 옮겨 감
