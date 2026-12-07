# 팩트시트 — AI 칩 아키텍처는 앞으로 어떻게 바뀌나 (2026-12-07 KST 기준, D1 조사)

확인 표시: **확인** = 1차 원문(회사 보도자료·공식 녹취)을 직접 읽음 · **보도** = 언론·요약 매체로 확인, 회사 원문은 아직 안 읽음 · **재확인 필요** = 출처 하나뿐이거나 서로 엇갈림, 영상에 단정하지 않음 · 💭 = 이름 있는 사람의 판단 · 💬 = 이 채널의 해석(가설).
날짜는 현지 날짜. 미국 실적 발표는 한국 시간으로 다음 날 아침.

## 질문과 가설 (12-07 보강: 드와케시 칩 편 중심)
- 질문: AI 칩은 앞으로 어떻게 바뀌나 — 그 길목에서 누구의 매출이 커질 수 있나
- 💬 가설: 칩의 모양은 '데이터를 옮기는 비용'이 정한다(포프). 앞으로의 변화도 옮기는 거리를 줄이는 쪽 — 메모리 벽 때문에 추론을 나누거나 섞고, 묶는 단위를 랙으로 키우고, 위로 쌓고, 그 끝에서 열·전기가 한계. 특화(포프·MatX) vs 범용(젠슨 황)이 갈리는 조건은 알고리즘이 바뀌는 속도. 길목: 패키징 장비, 스케일업 스위치, 전력·냉각.
- 고리(보강 후): ① 왜 지금 모양인가(옮기는 비용) ② 메모리 벽 — 나누기 vs 섞기 ③ 잇기 — 묶는 단위가 랙으로 ④ 쌓기 ⑤ 열과 전기. 아래 '고리 1~5' 표는 보강 전 번호(일 나누기·쌓기·잇기·전기·열)로 쓴 실적 근거 — 새 고리 ②·④·③·⑤ 에 그대로 옮겨 씀.

## 드와케시 팟캐스트 발언원 (원문 녹취를 읽음 — 요약 도구 경유라 대본 전 영상에서 받아쓰기·시각 재확인)
시각은 그 장(섹션) 시작 시각. 인용은 15단어 이내.

| 편 (공개일) | 인물·역할 | 장 시각 | 원문 | 뜻 | 쓰는 고리 | 상태 |
|---|---|---|---|---|---|---|
| 'Chip design from the bottom up' (2026-05-22) https://www.dwarkesh.com/p/reiner-pope-2 | 라이너 포프 — MatX CEO, 전 구글(소프트웨어 효율·컴파일러·TPU 아키텍처). 드와케시는 MatX 엔젤 투자자라고 밝힘 | 00:16:31 | "many, many times more expensive than the logic unit." | 데이터를 계산기로 옮기는 비용이 계산보다 몇 배 | ① | 확인(녹취) |
| 〃 | 〃 | 00:16:31 | "Make this one bigger somehow while keeping this at the same size." | 계산 부분은 키우고 옮기는 부분은 그대로 — 시스톨릭 어레이의 동기 | ① | 확인 |
| 〃 | 〃 | 00:26:10 | "the most efficient known circuit for implementing a matrix multiply." | 시스톨릭 어레이 = 알려진 가장 효율적인 행렬 곱 회로 | ① | 확인 |
| 〃 | 〃 | 00:26:10 | "This shows up all the way up and down the stack." | 계산 대 통신 비율의 원리가 칩 안부터 여러 칩까지 반복 | ①→③ | 확인 |
| 〃 | 〃 | 00:00:00 | "the single reason low-precision arithmetic has worked so well" | 곱셈기 넓이가 비트 수의 제곱 → 낮은 정밀도가 통한 이유 | ① | 확인 |
| 〃 | 〃 | 00:51:51 | "You don't want to pay that tape-out cost every time." | 일이 자주 바뀌면 유연한 칩, 안 바뀌면 전용(ASIC)이 싸고 효율적 | 맞대기 | 확인 |
| 〃 | 〃 | 01:12:00 | "most of the energy is consumed in toggling bits" | 에너지는 비트를 뒤집는 데 — 느리게 돌려도 크게 안 줆 | ⑤ | 확인 |
| 〃 | 〃 | 01:15:33 | "the GPU has a lot of tiny TPUs tiled across the whole chip." | GPU = 작은 TPU 를 칩 전체에 깐 것, TPU = 큰 블록 몇 개 | ① | 확인 |
| 〃 | 〃 | 01:15:33 | "something we call a splittable systolic array" | MatX: 크게도 작게도 나눠 쓰는 행렬 블록 | ② | 확인 |
| 'The math behind how LLMs are trained and served' (2026-04-29) https://www.dwarkesh.com/p/reiner-pope | 라이너 포프 | 00:00:00 | "I need to read all of my total parameters from memory" | 한 글자마다 모델 전체를 메모리에서 읽음 → 지연의 바닥 | ② | 확인 |
| 〃 | 〃 | 00:00:00 | "20 milliseconds on many different generations of HBM" | HBM 전체를 읽는 데 약 20ms, 세대가 바뀌어도 비슷 | ② | 확인 |
| 〃 | 〃 | 00:00:00 | "the KV fetch time will go up and up" | 문맥이 길수록 메모리에 더 묶임 | ② | 확인 |
| 〃 | 〃 | 00:32:09 | "One rack bounds the size of an expert layer you can do" | 랙(스케일업 범위)이 모델 한 층의 크기를 묶음 | ③ | 확인 |
| 〃 | 〃 | 01:03:37 | "this one increased by a factor of 8 from Hopper" | 스케일업 대역폭(묶음 전체) 호퍼→블랙웰 8배, GPU 하나당은 세대마다 1.5~2배 | ③ | 확인 |
| 〃 | 〃 | 01:33:02 | "prefill is compute-limited and decode is memory bandwidth-limited" | 추론 두 단계의 한계가 다름 | ② | 확인 |
| 〃 | 〃 | 후반(메모리 계층) | "The HBM is where it is. It's not getting hugely better." | HBM 은 크게 좋아지지 않음 — 메모리 벽의 뚜렷한 해법 없음 | ② | 확인(장 시각 재확인 필요) |
| 'Jensen Huang – TPU competition…' (2026-04-15) https://dwarkesh.com/p/jensen-huang | 젠슨 황 — 엔비디아 CEO | 00:16:25 | "You want an architecture that's generally programmable." | 알고리즘이 바뀌니 범용 구조 | 맞대기 | 확인 |
| 〃 | 〃 | 00:16:25 | "We are the highest tokens per watt architecture in the world." | 전력 한정 데이터센터의 기준 = 와트당 토큰 | ⑤ | 확인 |
| 〃 | 〃 | 00:16:25 | "We can even offload some of the computation into the fabric itself" | 계산 일부를 연결망(NVLink) 안으로 | ③ | 확인 |
| 〃 | 〃 | 00:57:36 | "You could gang them together, just like we gang them together with NVL72" | 묶으면 약한 칩도 보완 | ③ | 확인 |
| 〃 | 〃 | 01:35:06 | "we're going to fold Groq into our CUDA ecosystem" | 빠른 응답 추론 칸을 그록으로, CUDA 안에서 | ② | 확인 |
| 〃 | 〃 | 01:35:06 | "We simulate it all in our simulator, proveably worse." | 다른 구조는 시뮬레이션해 보니 더 나빴다 | 맞대기 | 확인 |
| 인텔 팹 견학 (2026-10-22) https://www.dwarkesh.com/p/intel-tour | 크리스 오스 — 인텔 현 공정 개발 책임 | 00:19:20 | "It is a limiter, and it will be a limiter" | 열은 한계이고 앞으로도 — 단 풀 수 있는 공학 문제 | ⑤ | 확인 |
| 〃 | 〃 | 00:19:20 | "Thermals." (무엇이 연산을 제한하나: 속도·전력·열) | 연산을 제한하는 세 가지 중 열 (기존 bites I6) | ⑤ | 확인 |
| 〃 | 〃 | 00:13:13 | "We use backside power." | 뒷면 전력으로 앞면 배선이 쉬워짐 (기존 bites I7) | ⑤ | 확인 |
| 〃 | 〃 | 00:19:20 | "DRAM inevitably is going to go there too." | 3D 구조는 메모리도 결국 | ④ | 확인 |
| 〃 | 타일러 오스본 — 인텔 첨단 패키징 기술 개발 디렉터 | 00:43:53 | "Today in HVM, we're doing 25 micrometer pitch in Foveros." | 접합 간격 130~150µm(15년 전) → 25µm 양산 → 10µm 미만 시험 (기존 bites I5) | ④ | 확인 |
| 〃 | 〃 | 00:43:53 | "So I see a long runway there." | 하이브리드 본딩은 더 좁힐 여지가 김 | ④ | 확인 |
| 〃 | 푸시카 라나데 — 인텔 CTO | 00:48:00 | "Not 10X, but probably 2X, yes." | 장비로는 2배 — 공급 이야기라 이 편에선 쓰지 않음(기각 편 축) | — | 확인 |
| 'Dylan Patel – Anthropic & OpenAI will have most of the world's compute by 2028' (2026-08-25) https://dwarkesh.com/p/dylan-patel-3 | 딜런 파텔 — 세미애널리시스 | 00:00:00 | "3-5x more performance per watt than the prior-generation chips." | 새 칩(GB300·TPUv7·트레이니엄3)이 와트당 3~5배 | ⑤ 보조 | 확인 — 아키텍처 발언은 이것뿐 |

- 6월 전후 다른 구글 인물 편: 찾지 못함(6/4 편은 이마스·트래멀, 칩 무관). 사용자가 말한 '구글에서 나온 사람' = 라이너 포프(코디네이터 통해 사용자 확인).
- MatX: 2026-02-24 시리즈 B 5억 달러(제인 스트리트·시추에이셔널 어웨어니스 주도, 마벨 참여, 가치 약 46.5억 달러 보도), 'MatX One' = SRAM 우선의 낮은 지연 + HBM 으로 긴 문맥(보도), 출시 2026 말 vs 2027 엇갈림 — https://siliconangle.com/2026/02/24/chip-startup-matx-raises-500m-speed-large-language-models/ · https://techcrunch.com/2026/02/24/nvidia-challenger-ai-chip-startup-matx-raised-500m/ — 보도, 회사 원문 재확인 필요

## 고리 1 — 일 나누기 (프리필/디코드 분리)
| 날짜 | 사실 | 출처 | 상태 |
|---|---|---|---|
| 2025-09-09 | 엔비디아 루빈 CPX 발표: 프리필(문맥 처리)용, GDDR7 128GB, NVFP4 30PF. HBM GPU 는 디코드 | https://developer.nvidia.com/blog/nvidia-rubin-cpx-accelerates-inference-performance-and-efficiency-for-1m-token-context-workloads/ · https://www.theregister.com/2025/09/10/nvidia_rubin_cpx/ | 보도(공식 블로그 원문 재확인 필요) |
| 2025-12-24 | 엔비디아가 그록 추론 기술을 비독점 라이선스하고 조너선 로스 등 인력 합류. 인수 아님, 그록은 독립 유지 | https://www.tomshardware.com/tech-industry/semiconductors/nvidia-confirms-20-billion-groq-deal-to-bolster-ai-inference-dominance · https://techcrunch.com/2025/12/24/nvidia-acquires-ai-chip-challenger-groq-for-20b-report-says/ | 보도 |
| 2025-12-24 | 거래 금액 약 200억 달러 | CNBC 보도(위 기사 인용) — 회사 미공개 | 재확인 필요 |
| 2026-03-16 | GTC 2026: 그록3 LPU 256개를 담은 LPX 랙이 베라 루빈 NVL72 옆에 붙어 디코드를 맡음(Spectrum-X 로 연결), 2026 하반기, 완전 액체 냉각, CUDA 변경 없음 | https://www.theregister.com/2026/03/16/nvidia_lpx_groq_3/ · https://www.storagereview.com/news/nvidia-gtc-2026-rubin-gpus-groq-lpus-vera-cpus-and-what-nvidia-is-building-for-trillion-parameter-inference | 보도 |
| 2026-03-16 | 이안 벅: 디코드는 Dynamo 로 돌리고 그록 소프트웨어 팀이 Dynamo 팀에 합류 | https://www.tomshardware.com/pc-components/gpus/nvidia-groq-3-lpu-and-groq-lpx-racks-join-rubin-platform-at-gtc-sram-packed-accelerator-boosts-every-layer-of-the-ai-model-on-every-token | 보도 |
| 2026-03-16 | NVL72+LPX 가 GB300 NVL72 대비 메가와트당 토큰 35배(사용자당 500 TPS 조건) | 모노이스트 https://monoist.itmedia.co.jp/mn/articles/2603/17/news055.html | 엔비디아 주장 — '회사 주장'으로만 |
| 2026-03 | 루빈 CPX 계획은 LPX 로 대체돼 보류된 것으로 보임 | The Register(3/16)·Hashrate Index | 재확인 필요(엔비디아 공식 확인 없음) |
| 2026-04-17 | 세레브라스 S-1 제출(약 230억 달러 가치), 오픈AI 와 750MW·200억 달러 계약 | https://futurumgroup.com/?p=89005 | 보도 — 상장 완료 여부 미확인 |
| 2026-07 | 💭 펠드먼(세레브라스): 추론은 속도가 경쟁력, 웨이퍼 칩 SRAM 에 가중치를 둬 메모리 제약을 피함 | https://siliconangle.com/2026/07/09/inference-speed-gives-cerebras-edge-ai-infrastructure-race-raisesummit/ | 보도(원문 영상 재확인 필요) |

## 고리 2 — 쌓기 (칩렛·하이브리드 본딩·대형 인터포저·패널)
| 날짜 | 사실 | 출처 | 상태 |
|---|---|---|---|
| 2026-04 | TSMC 첨단 패키징 매출 비중 2025년 약 8% → 2026년 10% 넘을 전망 | 트렌드포스 https://www.trendforce.com/news/2026/04/16/news-tsmc-says-cowos-offers-industrys-largest-reticle-size-packaging-amid-intel-emib-rivalry-copos-advances/ | 보도(추정치) |
| 2026-04~06 | CoWoS 능력 2026 말 월 11.5만~14만 장, 2027 약 17만 장 추정 | 트렌드포스 | 재확인 필요(기관마다 다름) |
| 2026-05 | TSMC 기술 심포지엄: CoWoS 능력 수년간 연 80% 넘게 증가 | 트렌드포스·디지타임스 요약 | 보도 |
| 2026-04/06 | CoPoS(사각 패널) — 시험 라인 2026 중반·시험 생산 2027 중반 vs 양산 2028~29 (보도 엇갈림), 기판이 커질수록 휨이 최대 난관 | https://www.trendforce.com/news/2026/04/13/news-tsmc-advances-panel-level-packaging-copos-pilot-line-reportedly-set-for-june-completion-2028-29-ramp-eyed/ | 재확인 필요 |
| 2026-10-15 | TSMC 3분기 매출 467억 달러, 4분기 가이던스 523~543억. 💭 웨이: 수요가 공급을 넘음, 격차를 좁히려 애씀. CoWoS 는 '고객의 첫 선택'이나 경쟁사도 매우 경쟁력 있는 해법. AI 수요가 가속기 밖 CPU·네트워크 칩으로 번짐. 2027 계획은 신중 | https://thenextweb.com/news/tsmc-q3-2026-record-profit-prudent-2027 · https://www.crnasia.com/news/2026/components-and-peripherals/tsmc-third-quarter-revenue-tops-guidance-as-ceo-says-ai-dema | 보도(공식 녹취 재확인 필요) |
| 2026-10-22 | 베시 3분기: 매출 2.834억 유로(+113.6%), 주문 3.426억 유로(+96% 전년, +17% 전분기, 예상 약 2.98억 상회), 순이익 1.072억. 하이브리드 본딩 1~9월 주문 > 2025년 전체의 2배, 고객 23곳, 누적 수요 215대+. 4분기 매출 3분기와 비슷(±5%). 💭 CEO "ASML 을 하이브리드 본딩 경쟁자로 보지 않는다" | https://quartr.com/events/be-semiconductor-industries-n-v-besi-q3-2026_3eFihym3 · https://www.cxodigitalpulse.com/besi-orders-beat-forecasts-as-ai-drives-hybrid-bonding-demand/ (로이터 전재) | 보도(회사 보도자료 재확인 필요) |
| 2026-10 | 주류 HBM 에 하이브리드 본딩이 들어가는 시점은 고객에 달림, 2년 안에 적층 높이별로 채택 예상 | 위 요약 | 보도 — HBM 은 앞 편과 겹쳐 쓰지 않음 |
| 2026-07~09 | SKC 앱솔릭스 유리 기판: 양산 2027 로 밀림(보도), 고객 미공개(AMD·AWS 샘플 보도), 삼성전기·LG이노텍도 2027 이후 | https://tomshardware.com/tech-industry/manufacturing/glass-substrate-roadmap-examined · https://www.trendforce.com/news/2026/09/23/news-boe-joins-glass-substrate-race-as-samsung-electro-mechanics-skc-lg-eye-2027-2028-ramp/ | 재확인 필요 — '지켜볼 것'으로만 |

## 고리 3 — 잇기 (스케일업: 랙을 GPU 하나처럼)
| 날짜 | 사실 | 출처 | 상태 |
|---|---|---|---|
| 2025-03-18 | GTC 2025: Kyber 랙에 루빈 울트라 GPU 576개(2027 하반기) | https://datacenterdynamics.com/en/news/nvidias-rubin-ultra-nvl576-rack-expected-to-be-600kw-coming-second-half-of-2027 | 보도 |
| 2025-11-11 | AMD 애널리스트 데이: 데이터센터 매출 연평균 60%+, 데이터센터 AI 80%+ 목표. 헬리오스 랙(MI450, GPU 72개, UALink·울트라 이더넷) | https://ir.amd.com/news-events/press-releases/detail/1266/amd-unveils-strategy-to-lead-the-1-trillion-compute-market | 보도(IR 원문 링크, 본문 재확인 필요) |
| 2026-11-03 | 아스테라랩스 3분기: 매출 5.849억 달러(+154% 전년, +49% 전분기, 예상 5.484억 상회). Scorpio 가 최대 제품군, Scorpio X(320레인 스케일업 스위치) 양산, Scorpio 연환산 10억 달러 넘음. 4분기 가이던스 7.3~7.5억 | https://www.financialcontent.com/article/gnwcq-2026-11-3-astera-labs-reports-third-quarter-2026-financial-results · https://futurumgroup.com/insights/astera-labs-q3-fy-2026-orion-and-scorpio-expand-infrastructure-content-opportunity/ | 보도(보도자료 전재 — 원문 재확인 권장) |
| — | UALink 관련 매출 숫자 | 없음 | 확인 못 함 — 말하지 않음 |

## 고리 4 — 전기 (800V 직류)
| 날짜 | 사실 | 출처 | 상태 |
|---|---|---|---|
| 2025-05/10 | 엔비디아 800V 직류(HVDC) 아키텍처 발표, 파트너 약 20곳. 전력 시스템 파트너로 이튼·슈나이더·버티브 명시 | https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/ · https://developer.nvidia.com/blog/building-the-800-vdc-ecosystem-for-efficient-scalable-ai-factories | 보도(공식 블로그, 본문 재확인 필요) |
| 2026 | MGX 호환 800V 전력 랙 2026 하반기(기존 건물용 혼합형), 본격 800V 데이터센터는 2027 Kyber 와 함께. 엔비디아·구글·마이크로소프트가 OCP 에서 공동 백서(2026-03)·저압 직류 반도체 변압기 사양 v0.3(2026-07) | https://blogs.nvidia.com/blog/800-vdc-power-architecture/ | 보도(공식 블로그 검색 요약, 본문 재확인 필요) |
| 2025-03 | 💭 Kyber 랙 약 600kW, 415/480V 교류 → 800V 직류, 100% 액체 냉각 | https://www.tomshardware.com/pc-components/gpus/nvidias-rubin-ultra-nvl576-rack-expected-to-be-600kw-coming-second-half-of-2027 · DCD | 보도 |
| 2026-03 이후 | GTC 2026 에서 Kyber 밀도가 반으로 줄어 300kW 일 수 있다는 개인 기록 | https://glennklockwood.com/garden/kyber | 재확인 필요 — 600kW 를 단정하지 말고 '처음 발표 기준'으로 |
| 2026-07-13 | LS일렉트릭·인피니언, AI 데이터센터 차세대(직류) 전력 공동 개발 | https://www.koreatimes.co.kr/business/companies/20260713/ls-electric-infineon-team-up-to-power-ai-data-center-boom · https://www.newsis.com/view/NISX20260713_0003706179 | 보도 |
| 2026-07-21 | LS일렉트릭·LG유플러스, 엔비디아 베라 루빈용 800V 직류 전력 실증 MOU(반도체 변압기·반도체 차단기·전력 변환) | https://www.datacenterdynamics.com/en/news/ls-electric-lg-uplus-ink-mou-to-develop-dc-based-power-infrastructure-for-ai-data-center-sector/ · https://news.mtn.co.kr/news-detail/2026072209040887964 | 보도 — 엔비디아와 직접 계약 아님(엔비디아 미확인) |
| 2026-10-28 | 버티브 3분기: 매출 43.13억 달러(+61%, 유기 +55%, 인수 약 6%), 유기 주문 +100% 넘음. 2026 매출 가이던스 144.5~148.5억 달러(6.5억 상향), 유기 성장 37~39%. 백로그 금액은 본문에 없음 | 버티브 보도자료(PR Newswire 전재) https://finviz.com/news/409734/ | **확인** |
| 2026-10-28 | 버티브 매출 중 800V·액체 냉각 비중 | 공개 안 됨 | 확인 못 함 — '800V 덕분'이라 말하지 않음 |
| 2026-11-17 | 버티브 '800 VDC 전력 아키텍처 진전' 발표(제목만 확인) | 위 페이지 사이드바 | 재확인 필요 |

## 고리 5 — 열 (액체 냉각)
| 날짜 | 사실 | 출처 | 상태 |
|---|---|---|---|
| 2025-03 | 엔비디아 임원: Kyber 는 100% 액체 냉각, 팬 없음 | 위 Kyber 보도 | 보도 |
| 2026-03-16 | LPX 랙도 완전 액체 냉각 | StorageReview | 보도 |
| 2026-11-19 | 버티브·솔레니스 액체 냉각 관리 제휴(제목만) · 킹 인바이런멘털(유체 관리) 인수 완료 | finviz 사이드바·실적 보도 | 재확인 필요 |
| — | 공기 대비 물의 열 운반 능력 비교 숫자 | 대본 단계에서 교과서·공식 자료로 확인 | 확인 못 함 |

## 이름 있는 사람의 엇갈리는 '앞으로' 판단 (보강 후)
**주 맞대기: 라이너 포프 vs 젠슨 황 — 특화냐 범용이냐**
- 💭 포프(5/22·4/29): 칩 모양은 옮기는 비용이 정함, 일이 안 바뀌면 전용 회로가 싸다, HBM 은 크게 안 좋아짐·디코드는 메모리 대역폭이 한계 → MatX 는 LLM 전용, 한 칩에 SRAM+HBM(보도).
- 💭 황(4/15): 알고리즘이 바뀌니 범용 프로그래밍 구조여야, 다른 구조는 시뮬레이션해 보니 더 나빴다, 와트당 토큰 최고 → 그래도 빠른 응답 추론은 그록을 CUDA 안에 들여 두 칩으로 나눔.
- 💬 갈리는 조건(가설): 모델 구조(어텐션·MoE 등)가 얼마나 빨리 바뀌나. 빨리 바뀌면 범용이, 굳으면 전용이 유리 — 포프 자신의 FPGA/ASIC 기준(00:51:51)이 곧 이 조건. 엔비디아가 그록을 들인 것은 '한 칸만큼은 특화가 이긴다'를 인정한 행동으로 읽을 수 있음(해석).
- 주의: 포프는 엔비디아를 직접 반박하지 않음 — 대본에서 '맞받아친 말'로 쓰지 않는다.
- 보조: 인텔 오스·오스본(다음은 쌓기, 한계는 열 — 고리 ④⑤), 나델라(한 세대에 묶이지 않기 — 예비).

**보강 전 기록 (예비로 남김)**
| 누가 | 언제·어디서 | 요지 | 상태 |
|---|---|---|---|
| 💭 젠슨 황 | GTC 2025 기조연설(2025-03-18) | "Every single data centre in the future will be power-limited" · "Your revenues are power limited" | 보도(원본 영상 시각 받아쓰기 필요) |
| 💭 젠슨 황 | CES 2026(2026-01) · GTC 타이베이 2026(SiliconANGLE 2026-06-01 https://siliconangle.com/2026/06/01/five-thoughts-nvidia-ceo-jensen-huangs-gtc-taipei-2026-keynote) | "If you have 1 gigawatt of power, then throughput per watt is revenues" — 같은 전기로 더 많은 토큰 = 매출 → 새 구조로 빨리 | 보도(원본 영상 재확인 필요) |
| 💭 사티아 나델라 | 드와케시 팟캐스트 2025-11-12 (https://www.dwarkesh.com/p/satya-nadella-2, 페어워터2 견학, 딜런 파텔 동석) | 약 49:30 "I didn't want to get stuck with massive scale of one generation" · "I don't want to just go build out a whole number of gigawatts that are only for a one-generation, one family" · "the power per rack, power per row, is going to be so different" · "The cooling requirements are going to be so different" · 약 1:00:30 "I didn't want to go get stuck for four or five years of depreciation on one generation" · "their[엔비디아] pace increased in terms of their migrations" · 약 3:00 "scaling in time as opposed to scale once and then be stuck with it" | **확인**(녹취 원문, 시각은 대략 — 영상에서 재확인) |
| 💭 사티아 나델라 | BG2 팟캐스트(2025-11 초, 올트먼 동석) | "a bunch of chips sitting in inventory that I can't plug in" — 칩보다 전력·건물(웜 셸) | 보도 https://www.tomshardware.com/tech-industry/artificial-intelligence/microsoft-ceo-says-the-company-doesnt-have-enough-electricity-to-install-all-the-ai-gpus-in-its-inventory-you-may-actually-have-a-bunch-of-chips-sitting-in-inventory-that-i-cant-plug-in |
| 💭 리사 수 | AMD 애널리스트 데이 2025-11-11 | 개방형 표준(UALink·울트라 이더넷) 랙으로 2030년 데이터센터 시장 1조 달러 | 보도 |

💬 두 판단이 갈리는 곳(가설): 둘 다 '전력이 한정'이라는 데는 같음. 갈리는 것은 **구조가 해마다 바뀌는 속도를 사는 쪽이 감당할 수 있나** — 황은 와트당 성능이 매출이니 빨리 옮기라, 나델라는 랙 전력·냉각이 세대마다 달라 건물이 묶이니 나눠서. 구조가 빨리 바뀔수록 매 세대 새로 사야 하는 랙 둘레(전력·냉각·연결)의 몫이 커질 수 있고, 반대로 큰손이 속도를 늦추면 그 주문이 고르게 나뉨 — 이 조건이 닫기의 답.

## 매체 프레임
| 매체 | 강조점 | 빠진 것 |
|---|---|---|
| 기술 매체(Tom's·Register) | 칩 사양·랙 GPU 수 | 그 구조 변화가 어느 회사 매출로 가는지 |
| 실적 요약 매체 | 분기 숫자·가이던스 | 숫자 뒤의 기술 원인(800V·액체 냉각 비중은 회사도 미공개) |

## 확인 못 한 것 (영상에 단정하지 않음)
- 루빈 CPX 보류(공식 확인 없음), 그록 200억 달러(회사 미공개), Kyber 600kW 유지 여부
- 베시·아스테라·TSMC 숫자의 회사 원문 대조, 젠슨 황 발언 원본 영상 시각
- 버티브의 800V·액체 냉각 매출 비중, 유리 기판 고객·양산 시점, LS일렉트릭–엔비디아 직접 관계
- CXL 메모리 풀·근접 메모리 연산의 2026 매출 근거(못 찾아 고리에서 뺌)
