# 팩트시트 — AI 칩 아키텍처는 앞으로 어떻게 바뀌나 (2026-12-07 KST 기준, D1 조사)

확인 표시: **확인** = 1차 원문(회사 보도자료·공식 녹취)을 직접 읽음 · **보도** = 언론·요약 매체로 확인, 회사 원문은 아직 안 읽음 · **재확인 필요** = 출처 하나뿐이거나 서로 엇갈림, 영상에 단정하지 않음 · 💭 = 이름 있는 사람의 판단 · 💬 = 이 채널의 해석(가설).
날짜는 현지 날짜(미국 ET). 미국 실적 발표는 한국 시간(KST)으로 다음 날 아침 — 예: 아스테라랩스 11-03 장 마감 뒤(ET) = 11-04 아침(KST).

## 최신 자료 점검 (2026-12-07)
매뉴얼 5-7(최대한 최신 자료)에 따라 고리마다 10~12월 자료를 다시 찾음. 표에서 바뀐 줄은 옛 값을 ~~지움~~ 또는 '(옛)'으로 남김.

**맞대기·인물 — 포프·젠슨 황의 뒤 발언**
| 무엇 | 더 새 자료 | 바뀌는 것 | 상태 |
|---|---|---|---|
| 포프·MatX 5/22 뒤 | 찾지 못함. MatX 공식 글 목록(https://matx.com/research)의 최신 공지는 2026-02-24 'MatX One and our Series B' — 5월 이후 글 없음. 2/26 치키 파인트 출연이 드와케시 외 유일한 2026 인터뷰. 2/24 원문: SRAM 우선의 낮은 지연 + HBM 의 긴 문맥, 쪼갤 수 있는 시스톨릭 어레이, 테이프아웃 "in under a year"(출시 날짜는 원문에 없음, 2027 출하는 보도) | MatX One 구조는 회사 원문으로 **확인**으로 올림. 출하 시점은 여전히 보도 | 포프 5/22·4/29 발언은 **더 새 원본이 없어서** 유지 |
| 드와케시 10-22 뒤 칩 편 | 없음 — 10/29·10/30(로버트 카로), 11/5~12/2 는 AI 안전·초지능 주제(https://www.dwarkesh.com/archive) | 없음 | 인텔 견학(10-22)이 가장 새 칩 편 |
| 젠슨 황 | **사임 효력 2026-11-11(8-K 보고일, 공시 11-12) → 복귀 11-22(8-K 보고일, 공시 11-23)**(SEC 8-K https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvda-20261111.htm · https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm, 12-07 팩트체크 정정). 그사이 Q3 실적 발표(11-17)는 크레스 임시 CEO 가 진행. GTC 워싱턴(12-01~03) 기조연설은 하지 않고 12-02 깜짝 등장(CNBC 보도) | 황의 '범용 vs 특화'에 대한 4/15 이후 새 발언 **없음** → 4/15 드와케시 발언 유지(더 새 원본이 없어서). 사임·복귀 소동은 이 편 주제와 무관 — 대본에 쓰지 않음(쓰면 '11월 잠시 물러났다 복귀' 한 줄 이상 금지) | 사임·복귀 **확인**(8-K), 배경(스캔들) 보도 — 쓰지 않음 |

**고리 ② 메모리 벽 — 나누기 vs 섞기 (가장 크게 새로워짐)**
- **2026-12-01 엔비디아·세레브라스 다년 협력**: GB300 NVL72 가 프리필, 세레브라스 CS-3(웨이퍼 칩)가 토큰 생성(디코드), 엔비디아 Dynamo 가 둘을 묶음. 2027 에 베라 루빈 NVL72·CS-4/CS-5 로 확장, '어텐션–FFN 나누기'도 검토. 원문 "separates prompt processing (prefill) from token generation (decode)" — 엔비디아 보도자료 https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference **확인**. 금액 미공개.
  → 💬 엔비디아가 디코드 칸을 그록(자기 것) 말고 **바깥 특화 칩**에도 내줌. '범용 회사도 한 칸은 특화에 맡긴다'는 맞대기 해석이 그록 한 건에서 두 건으로 강해짐. 3월 그록 LPX 보다 새 대표 사례로 쓸 수 있음.
- **그록3 LPX**: 8-24 전량 생산·첫 고객 네뷸러스(SiliconANGLE 보도) → 12-01 이안 벅 "now shipping"(엔비디아 블로그 https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/ **확인**). 출하 대수·매출은 미공개(Q3 실적 녹취에 그록·LPX 언급 없음 — Motley Fool 녹취 확인).
- **그록 거래 금액**: 회사가 총액을 밝힌 원문은 여전히 못 찾음. 엔비디아 10-Q(2026-07-26 분기) 원문: 그록 비독점 라이선스 관련 미지급 대가 9.86억 달러(1월 말 39.21억), 상반기 지급 29.44억. 1차 지급 130억·영업권 144억은 2차 요약만 → **200억 달러는 계속 재확인 필요**, 말할 때 '약 200억 달러로 보도'.
- 세레브라스: **2026-05-14 나스닥 상장 완료(CBRS), 공모가 185달러·약 55.5억 달러 조달**(TechCrunch·TheNextWeb 보도 — 회사 보도자료 본문은 안 읽음) — 옛 'S-1 제출, 상장 여부 미확인' 줄을 바꿈.
- 구글: TPU 8세대를 처음으로 **학습용 8t·추론용 8i 두 칩으로 나눔**(2026-04-22 클라우드 넥스트, 2027 말 목표, TheNextWeb 보도). 아이언우드는 4-21 일반 공개. 💬 '나누기'가 구글 안에서도 — 보조로만, 보도.
- 남는 옛 자료: 포프 'HBM 은 크게 안 좋아짐'(4/29) — 더 새 원본 없음. 루빈 CPX 보류 — 여전히 공식 확인 없음(12월 발표도 CPX 언급 없음).

**고리 ③ 잇기 — 묶는 단위가 랙으로**
- **아스테라랩스 3분기(11-03)** 가 여전히 가장 새 분기(4분기 발표는 2027-02). 이번에 SEC 8-K 원문 https://www.sec.gov/Archives/edgar/data/0001736297/000173629726000044/q326exhibit991.htm 을 읽어 **확인**으로 올림: 매출 5.849억(+154% 전년, +49% 전분기), 4분기 가이던스 7.3~7.5억, Scorpio 최대 제품군 "led by volume production of the Scorpio X-Series 320-lane fabric switch". 원문은 Scorpio X 를 '스케일업'이라 부르지 않음 → 대본에서 '연결 스위치'로.
- 엔비디아 Q3 FY27(10-25 마감, 11-17 발표): 매출 1,158억(+103%), 데이터센터 1,076억(+110%), 네트워킹 210억 달러 넘음, 루빈 첫 분기 약 200억. 4분기 가이던스 1,300억 ±3%. 크레스 "CPO scale-out in volume production"(공동 패키징 광, 스케일아웃 먼저 양산) — 녹취(Motley Fool) 보도.
- 12-03 엔비디아 블로그(길라드 샤이너, GTC DC): NVLink 스케일업은 지금 GPU 72개, "plans to grow to more than 1,000"(글쓴이 문장) · 샤이너 "This is one computer." https://blogs.nvidia.com/?p=100466 **확인**. → 포프의 '랙이 모델 한 층 크기를 묶는다'에 대한 회사 쪽 최신 표현.
- Kyber: GTC 2026(3월)에서 'NVLink 한 묶음에 GPU 144개(패키지 기준), 백플레인 스위치, 2027' 로 보도 — 2025 '576개'는 다이 기준 셈. 숫자를 쓸 때 기준을 밝힘(재확인 필요).

**고리 ④ 쌓기**
- **베시 3분기(10-22)** 회사 원문을 읽어 **확인**: 매출 2.834억 유로(+113.6%), 주문 3.426억(+96.1% 전년, +17.0% 전분기), 1~9월 주문 +108.3%, 하이브리드 본딩 1~9월 주문 > 2025 전체의 2배, 누적 수요 "Exceeds 215 Systems". 4분기 매출 ±5% 보합 — 일부 고객이 납기를 2027 상반기 증설에 맞춰 달라고 함. 원문 https://www.besi.com/investor-relations/press-releases/details/be-semiconductor-industries-nv-announces-q3-2026-results/ . 10-27 어플라이드 머티리얼즈가 베시 지분 투자 확대 발표(제목만 확인 — 재확인 필요). 가장 새 분기 그대로.
- **TSMC 3분기 콜(10-15)** 이 가장 새 분기. 웨이 발언(녹취, Investing.com 전재): "CoWoS is still the number one choice for our customer" · "the demand is higher than the supply" · "real-world production of 5X reticle size", 9배 개발, 14배로 · 2027 은 "being prudent". 공식 PDF 녹취는 글자 추출이 안 돼 보도로 둠. SoIC·CoPoS 는 콜에 언급 없음.
- 오스본(인텔, 10-22) 25µm 발언은 더 새 원본이 없어 유지.

**고리 ⑤ 열과 전기**
- 와트당 토큰 최신: 크레스(11-17 콜) "Vera Rubin delivered 10x more tokens per watt over GB300"(보도, 녹취) · 벅(12-01 블로그) 베라 루빈은 그레이스 블랙웰보다 메가와트당 토큰 10배(**확인**). → 황 4/15 'highest tokens per watt' 를 받쳐 주는 더 새 숫자. 둘 다 회사 주장.
- 버티브: 3분기(10-28)가 가장 새 분기 — 그대로. 11-17 '800 VDC 진전' 발표 본문은 여전히 못 찾음.
- **LS일렉트릭 3분기(10-21)**: 매출 1조 8,778억 원(+54.4%), 영업이익 2,335억(+131.7%, 분기 최대), 신규 수주 약 1.6조(전년 2.3배), 수주잔고 약 7조, 북미 매출 약 5,000억(전분기 +25%, 최대), 배전반 매출 +120%. 북미 데이터센터 수주 10-13 1,853억(블룸에너지 누적 5억 달러 넘음)·10-19 1,690억·11-16 약 1,300억(38kV 배전반, 빅테크 — 이름 미공개). MTN 등 보도 — 회사 공시 원문 재확인 필요.
- 인텔 오스 '열은 한계'(10-22)는 더 새 원본이 없어 유지. Kyber 600kW 는 12월 발표에도 숫자 없음 — 계속 '처음 발표 기준'.
- 참고: 12-01 GTC DC '케이버 갤럭시'는 우주용 베라 루빈 NVL72(SpaceX, 2027) — 지상 Kyber 랙과 다름, 쓰지 않음.

**D1 방향에 주는 영향**
- 뒤집힌 것은 없음. 원리(옮기는 비용)·다섯 고리 그대로.
- 💬 새 중심 사례 후보: **엔비디아–세레브라스(12-01)**. 범용을 말한 엔비디아가 디코드 칸을 그록에 이어 바깥 웨이퍼 칩에도 맡김 — 고리 ②의 '나누기'와 맞대기 해석을 가장 최신 원문으로 받침. 그록 LPX(3월)는 그 앞 단계로.
- 황 본인의 새 '범용' 발언은 없음(11월 사임·복귀). 4/15 인용을 쓰되 '4월 인터뷰'라고 날짜를 밝힘.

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
- MatX: 2026-02-24 시리즈 B 5억 달러(제인 스트리트·시추에이셔널 어웨어니스 주도, 마벨 참여, 가치 약 46.5억 달러 보도), 'MatX One' = SRAM 우선의 낮은 지연 + HBM 으로 긴 문맥(보도), 출시 2026 말 vs 2027 엇갈림 — https://siliconangle.com/2026/02/24/chip-startup-matx-raises-500m-speed-large-language-models/ · https://techcrunch.com/2026/02/24/nvidia-challenger-ai-chip-startup-matx-raised-500m/ — 보도. **12-07 갱신:** 회사 원문 https://matx.com/research/series_b 읽음 — 구조(SRAM+HBM, 쪼갤 수 있는 시스톨릭 어레이)·투자 주도사·테이프아웃 1년 안은 **확인**, 출하 연도는 원문에 없어 보도. 5월 이후 MatX 새 발표 없음

## 고리 1 — 일 나누기 (프리필/디코드 분리)
| 날짜 | 사실 | 출처 | 상태 |
|---|---|---|---|
| 2025-09-09 | 엔비디아 루빈 CPX 발표: 프리필(문맥 처리)용, GDDR7 128GB, NVFP4 30PF. HBM GPU 는 디코드 | https://developer.nvidia.com/blog/nvidia-rubin-cpx-accelerates-inference-performance-and-efficiency-for-1m-token-context-workloads/ · https://www.theregister.com/2025/09/10/nvidia_rubin_cpx/ | 보도(공식 블로그 원문 재확인 필요) |
| 2025-12-24 | 엔비디아가 그록 추론 기술을 비독점 라이선스하고 조너선 로스 등 인력 합류. 인수 아님, 그록은 독립 유지 | https://www.tomshardware.com/tech-industry/semiconductors/nvidia-confirms-20-billion-groq-deal-to-bolster-ai-inference-dominance · https://techcrunch.com/2025/12/24/nvidia-acquires-ai-chip-challenger-groq-for-20b-report-says/ | 보도 |
| 2025-12-24 | 거래 금액 약 200억 달러 | CNBC 보도(위 기사 인용) — 회사 미공개. 12-07: 10-Q(7-26 분기) 원문엔 미지급 대가 9.86억·상반기 지급 29.44억만, 총액 없음 | 재확인 필요 |
| 2026-03-16 | GTC 2026: 그록3 LPU 256개를 담은 LPX 랙이 베라 루빈 NVL72 옆에 붙어 디코드를 맡음(Spectrum-X 로 연결), 2026 하반기, 완전 액체 냉각, CUDA 변경 없음 | https://www.theregister.com/2026/03/16/nvidia_lpx_groq_3/ · https://www.storagereview.com/news/nvidia-gtc-2026-rubin-gpus-groq-lpus-vera-cpus-and-what-nvidia-is-building-for-trillion-parameter-inference | 보도 |
| 2026-03-16 | 이안 벅: 디코드는 Dynamo 로 돌리고 그록 소프트웨어 팀이 Dynamo 팀에 합류 | https://www.tomshardware.com/pc-components/gpus/nvidia-groq-3-lpu-and-groq-lpx-racks-join-rubin-platform-at-gtc-sram-packed-accelerator-boosts-every-layer-of-the-ai-model-on-every-token | 보도 |
| 2026-03-16 | NVL72+LPX 가 GB300 NVL72 대비 메가와트당 토큰 35배(사용자당 500 TPS 조건) | 모노이스트 https://monoist.itmedia.co.jp/mn/articles/2603/17/news055.html | 엔비디아 주장 — '회사 주장'으로만 |
| 2026-03 | 루빈 CPX 계획은 LPX 로 대체돼 보류된 것으로 보임 | The Register(3/16)·Hashrate Index | 재확인 필요(엔비디아 공식 확인 없음) |
| 2026-04-17 | 세레브라스 S-1 제출(약 230억 달러 가치), 오픈AI 와 750MW·200억 달러 계약 | https://futurumgroup.com/?p=89005 | 보도 — ~~상장 완료 여부 미확인~~ → 05-14 나스닥 상장(CBRS, 185달러, 약 55.5억 조달) https://techcrunch.com/2026/05/14/cerebras-raises-5-5b-kicking-off-2026s-ipo-season-with-a-bang 보도 |
| 2026-08-24 | 그록3 LPX 전량 생산, 첫 고객 네뷸러스 | https://siliconangle.com/2026/08/24/nvidias-dedicated-inference-accelerator-groq-3-lpx-enters-full-production-to-supercharge-ai-agents/ | 보도 |
| 2026-12-01 | 이안 벅(GTC DC): 그록3 LPX "now shipping", 에이전트 보안 판단 약 50ms | https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/ | **확인** |
| 2026-12-01 | **엔비디아·세레브라스 다년 협력**: GB300 NVL72 프리필 + 세레브라스 CS-3 디코드, Dynamo 로 묶음. 2027 베라 루빈·CS-4/CS-5, 어텐션–FFN 나누기 검토. 금액 미공개 | https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference | **확인** |
| 2026-07 | 💭 펠드먼(세레브라스): 추론은 속도가 경쟁력, 웨이퍼 칩 SRAM 에 가중치를 둬 메모리 제약을 피함 | https://siliconangle.com/2026/07/09/inference-speed-gives-cerebras-edge-ai-infrastructure-race-raisesummit/ | 보도(원문 영상 재확인 필요) |

## 고리 2 — 쌓기 (칩렛·하이브리드 본딩·대형 인터포저·패널)
| 날짜 | 사실 | 출처 | 상태 |
|---|---|---|---|
| 2026-04 | TSMC 첨단 패키징 매출 비중 2025년 약 8% → 2026년 10% 넘을 전망 | 트렌드포스 https://www.trendforce.com/news/2026/04/16/news-tsmc-says-cowos-offers-industrys-largest-reticle-size-packaging-amid-intel-emib-rivalry-copos-advances/ | 보도(추정치) |
| 2026-04~06 | CoWoS 능력 2026 말 월 11.5만~14만 장, 2027 약 17만 장 추정 | 트렌드포스 | 재확인 필요(기관마다 다름) |
| 2026-05 | TSMC 기술 심포지엄: CoWoS 능력 수년간 연 80% 넘게 증가 | 트렌드포스·디지타임스 요약 | 보도 |
| 2026-04/06 | CoPoS(사각 패널) — 시험 라인 2026 중반·시험 생산 2027 중반 vs 양산 2028~29 (보도 엇갈림), 기판이 커질수록 휨이 최대 난관 | https://www.trendforce.com/news/2026/04/13/news-tsmc-advances-panel-level-packaging-copos-pilot-line-reportedly-set-for-june-completion-2028-29-ramp-eyed/ | 재확인 필요 |
| 2026-10-15 | TSMC 3분기 매출 467억 달러, 4분기 가이던스 523~543억. 💭 웨이: 수요가 공급을 넘음, 격차를 좁히려 애씀. CoWoS 는 '고객의 첫 선택'이나 경쟁사도 매우 경쟁력 있는 해법. AI 수요가 가속기 밖 CPU·네트워크 칩으로 번짐. 2027 계획은 신중 | https://thenextweb.com/news/tsmc-q3-2026-record-profit-prudent-2027 · https://www.crnasia.com/news/2026/components-and-peripherals/tsmc-third-quarter-revenue-tops-guidance-as-ceo-says-ai-dema · 녹취 전재 https://www.investing.com/news/transcripts/earnings-call-transcript-tsmc-beats-q3-2026-estimates-as-stock-slips-93CH-4950695 ("CoWoS is still the number one choice", 5배 레티클 양산·9배 개발·14배) | 보도(공식 PDF 녹취는 글자 추출 안 됨 — 가장 새 분기 그대로) |
| 2026-10-22 | 베시 3분기: 매출 2.834억 유로(+113.6%), 주문 3.426억 유로(+96% 전년, +17% 전분기, 예상 약 2.98억 상회), 순이익 1.072억. 하이브리드 본딩 1~9월 주문 > 2025년 전체의 2배, 고객 23곳, 누적 수요 215대+. 4분기 매출 3분기와 비슷(±5%). 💭 CEO "ASML 을 하이브리드 본딩 경쟁자로 보지 않는다" | 회사 원문 https://www.besi.com/investor-relations/press-releases/details/be-semiconductor-industries-nv-announces-q3-2026-results/ · https://quartr.com/events/be-semiconductor-industries-n-v-besi-q3-2026_3eFihym3 · https://www.cxodigitalpulse.com/besi-orders-beat-forecasts-as-ai-drives-hybrid-bonding-demand/ (로이터 전재) | 숫자·215대·4분기 가이던스 **확인**(12-07 원문, 주문 +96.1%·+17.0%), 고객 23곳·ASML 발언은 보도 |
| 2026-10 | 주류 HBM 에 하이브리드 본딩이 들어가는 시점은 고객에 달림, 2년 안에 적층 높이별로 채택 예상 | 위 요약 | 보도 — HBM 은 앞 편과 겹쳐 쓰지 않음 |
| 2026-07~09 | SKC 앱솔릭스 유리 기판: 양산 2027 로 밀림(보도), 고객 미공개(AMD·AWS 샘플 보도), 삼성전기·LG이노텍도 2027 이후 | https://tomshardware.com/tech-industry/manufacturing/glass-substrate-roadmap-examined · https://www.trendforce.com/news/2026/09/23/news-boe-joins-glass-substrate-race-as-samsung-electro-mechanics-skc-lg-eye-2027-2028-ramp/ | 재확인 필요 — '지켜볼 것'으로만 |

## 고리 3 — 잇기 (스케일업: 랙을 GPU 하나처럼)
| 날짜 | 사실 | 출처 | 상태 |
|---|---|---|---|
| 2025-03-18 | GTC 2025: Kyber 랙에 루빈 울트라 GPU 576개(2027 하반기) | https://datacenterdynamics.com/en/news/nvidias-rubin-ultra-nvl576-rack-expected-to-be-600kw-coming-second-half-of-2027 | 보도 |
| 2025-11-11 | AMD 애널리스트 데이: 데이터센터 매출 연평균 60%+, 데이터센터 AI 80%+ 목표. 헬리오스 랙(MI450, GPU 72개, UALink·울트라 이더넷) | https://ir.amd.com/news-events/press-releases/detail/1266/amd-unveils-strategy-to-lead-the-1-trillion-compute-market | 보도(IR 원문 링크, 본문 재확인 필요) |
| 2026-11-03 | 아스테라랩스 3분기: 매출 5.849억 달러(+154% 전년, +49% 전분기, 예상 5.484억 상회). Scorpio 가 최대 제품군, Scorpio X(320레인 스케일업 스위치) 양산, Scorpio 연환산 10억 달러 넘음. 4분기 가이던스 7.3~7.5억 | SEC 8-K 원문 https://www.sec.gov/Archives/edgar/data/0001736297/000173629726000044/q326exhibit991.htm · https://futurumgroup.com/insights/astera-labs-q3-fy-2026-orion-and-scorpio-expand-infrastructure-content-opportunity/ | **확인**(12-07 원문; '연환산 10억 달러'는 보도, 원문은 Scorpio X 를 '스케일업'이라 부르지 않음). 4분기 실적은 2027-02 — 이것이 가장 새 분기 |
| — | UALink 관련 매출 숫자 | 없음 | 확인 못 함 — 말하지 않음 |
| 2026-11-17 | 엔비디아 Q3 FY27: 매출 1,158억(+103%), 데이터센터 1,076억(+110%), 네트워킹 210억 넘음, 루빈 첫 분기 약 200억, 4분기 1,300억 ±3%. 크레스 "CPO scale-out in volume production" | 녹취 https://www.fool.com/earnings/call-transcripts/2026/11/18/nvidia-nvda-q3-2027-earnings-call-transcript/ | 보도(녹취) |
| 2026-12-03 | 샤이너(엔비디아 네트워킹): "This is one computer." NVLink 지금 72개 → 1,000개 넘게 계획(글쓴이 문장) | https://blogs.nvidia.com/?p=100466 | **확인** |
| 2026-03 | Kyber: NVLink 한 묶음 GPU 144개(패키지 기준; 2025 '576'은 다이 기준), 백플레인 스위치, 2027 | GTC 2026 요약 보도(TheNeuron 등) | 재확인 필요 |

## 고리 4 — 전기 (800V 직류)
| 날짜 | 사실 | 출처 | 상태 |
|---|---|---|---|
| 2025-05/10 | 엔비디아 800V 직류(HVDC) 아키텍처 발표, 파트너 약 20곳. 전력 시스템 파트너로 이튼·슈나이더·버티브 명시 | https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/ · https://developer.nvidia.com/blog/building-the-800-vdc-ecosystem-for-efficient-scalable-ai-factories | 보도(공식 블로그, 본문 재확인 필요) |
| 2026 | MGX 호환 800V 전력 랙 2026 하반기(기존 건물용 혼합형), 본격 800V 데이터센터는 2027 Kyber 와 함께. 엔비디아·구글·마이크로소프트가 OCP 에서 공동 백서(2026-03)·저압 직류 반도체 변압기 사양 v0.3(2026-07) | https://blogs.nvidia.com/blog/800-vdc-power-architecture/ | 보도(공식 블로그 검색 요약, 본문 재확인 필요) |
| 2025-03 | 💭 Kyber 랙 약 600kW, 415/480V 교류 → 800V 직류, 100% 액체 냉각 | https://www.tomshardware.com/pc-components/gpus/nvidias-rubin-ultra-nvl576-rack-expected-to-be-600kw-coming-second-half-of-2027 · DCD | 보도 |
| 2026-03 이후 | GTC 2026 에서 Kyber 밀도가 반으로 줄어 300kW 일 수 있다는 개인 기록 | https://glennklockwood.com/garden/kyber | 재확인 필요 — 600kW 를 단정하지 말고 '처음 발표 기준'으로 |
| 2026-10-21 | LS일렉트릭 3분기: 매출 1조 8,778억(+54.4%), 영업이익 2,335억(+131.7%), 신규 수주 약 1.6조, 잔고 약 7조, 북미 매출 약 5,000억(최대). 북미 데이터센터 수주 10-13 1,853억·10-19 1,690억·11-16 약 1,300억(38kV 배전반) | https://news.mtn.co.kr/article/2026102115542153390 · https://www.wikitree.co.kr/articles/1174896 | 보도(공시 원문 재확인 필요) |
| 2026-11-17 / 12-01 | 와트당 토큰: 크레스 "Vera Rubin delivered 10x more tokens per watt over GB300" · 벅 '메가와트당 토큰 10배' | Fool 녹취 · https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/ | 회사 주장(벅은 원문 확인) |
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
| 매체 | 입장 | 강조점 | 빠진 것 |
|---|---|---|---|
| 기술 매체(Tom's·Register) | 중립 | 칩 사양·랙 GPU 수 | 그 구조 변화가 어느 회사 매출로 가는지 |
| 실적 요약 매체 | 낙관 | 분기 숫자·가이던스 | 숫자 뒤의 기술 원인(800V·액체 냉각 비중은 회사도 미공개) |

## 확인 못 한 것 (영상에 단정하지 않음)
- 루빈 CPX 보류(공식 확인 없음, 12월에도 언급 없음), 그록 200억 달러(회사 미공개 — 10-Q 에 총액 없음), Kyber 600kW 유지 여부
- MatX One 출하 연도·고객(회사 원문에 없음), 엔비디아–세레브라스 금액·규모
- TSMC 3분기 공식 녹취 PDF 대조, LS일렉트릭 3분기 공시 원문, 버티브 11-17 800V 발표 본문
- ~~베시·아스테라~~ 회사 원문 대조 완료(12-07). 젠슨 황 발언 원본 영상 시각
- 버티브의 800V·액체 냉각 매출 비중, 유리 기판 고객·양산 시점, LS일렉트릭–엔비디아 직접 관계
- CXL 메모리 풀·근접 메모리 연산의 2026 매출 근거(못 찾아 고리에서 뺌)

## 해석
💬 (가설) 칩의 모양은 옮기는 비용이 정한다(포프 5/22, 확인). 그 비용을 줄이는 자리가 칩 안 → 칩 사이 → 랙 둘레로 넓어지며, 매출이 먼저 보이는 곳도 칩 밖의 길목(연결 스위치·하이브리드 본딩 장비·전력·냉각)이다. 칩 안쪽(전용 vs 범용)은 모델 구조가 얼마나 빨리 바뀌느냐에 달린 조건부.

## 인사이트
| 인사이트 | 근거 | 입장 | 국내/해외 |
|---|---|---|---|
| 범용을 말한 엔비디아가 추론을 두 칩으로 나눔(말과 행동) | 황 4/15 '범용' · 엔비디아–세레브라스 보도자료 12-01 · 그록 LPX 출하 블로그 12-01 (확인) | 중립 | 해외 |
| 연결 스위치 매출이 칩보다 빨리 큼 | 아스테라랩스 3분기 +154%, Scorpio X 양산 (8-K, 확인) | 낙관 | 해외 |
| 쌓기 장비는 주문과 매출 사이 시차 | 베시 하이브리드 본딩 1~9월 주문 > 2025 전체 2배, 4분기 매출 ±5%·고객 납기 2027 상반기 (확인) | 우려 | 해외 |
| 전력·냉각 주문은 크지만 구조 변화 몫은 미공개 | 버티브 유기 주문 +100% 넘음, 800V·액체 냉각 비중 미공개 (확인) | 중립 | 해외 |
| 한국 연결점은 실증 단계 | LS일렉트릭–LG유플러스 800V 직류 MOU(보도) · 3분기 북미 매출 분기 최대(보도) | 중립 | 국내 |

## 자료 지도
| 날짜 | 종류 | 자료 | 핵심 | 의미 |
|---|---|---|---|---|
| 2026-04-15 | 발언 | 젠슨 황, 드와케시 | '범용으로 프로그래밍할 수 있는 구조' · '그록을 CUDA 안으로' · '와트당 토큰 최고' | 범용 쪽 결론 — 그러나 답 쓰는 칸은 특화 기술로 |
| 2026-04-29 | 발언 | 라이너 포프, 드와케시 | 한 토큰마다 매개변수 전부 읽음 · HBM 여러 세대 약 20ms · 랙 하나가 전문가 층 크기를 정함 | 메모리 벽과 랙 단위 묶기의 원리 |
| 2026-05-22 | 발언 | 라이너 포프, 드와케시 | 옮기는 비용이 계산보다 몇 배 · 테이프아웃 비용 | 특화 쪽 원리와 그 조건 |
| 2026-10-22 | 발언 | 인텔 오스본·오스, 드와케시 팹 견학 | 25µm 양산·10µm 미만 · '열은 한계' | 쌓기의 방향과 한계 |
| 2026-10-22 | 보고서 | 베시 3분기 보도자료 | 하이브리드 본딩 누적 수요 215대 넘음 · 주문 2배+ · 4분기 ±5% | 쌓기 장비 수요, 매출은 시차 |
| 2026-10-28 | 보고서 | 버티브 3분기 보도자료 | 유기 주문 +100% 넘음 | 전력·냉각 길목, 원인 분리는 불가 |
| 2026-11-03 | 보고서 | 아스테라랩스 3분기 8-K | 매출 +154%, Scorpio X 양산이 견인, 4분기 전망 7.3~7.5억 달러 | 칩을 잇는 길에 돈이 붙음 |
| 2026-12-01 | 행동 | 엔비디아–세레브라스 보도자료 | GB300 프리필 + CS-3 디코드, 2027 어텐션–FFN 나누기 검토 | 범용 회사가 일을 나눔 — 나누는 선은 모델 구조를 따라감 |
| 2026-12-01 | 행동 | 엔비디아 블로그(이안 벅) | 그록 LPX 출하 중 · 베라 루빈 메가와트당 토큰 10배(회사 주장) | 나누기가 실제 제품으로 |
| 2026-12-03 | 행동 | 엔비디아 블로그(길라드 샤이너) | NVLink 72 → 1,000개 넘게 계획 · 'This is one computer.' | 묶는 단위가 랙 이상으로 |

## 직접 계산
- 접점 수(같은 넓이·바둑판 가정): (130 ÷ 25)² = 5.2² ≈ 27배
- 25 → 10µm: (25 ÷ 10)² = 6.25배 / 130 → 10µm: (130 ÷ 10)² ≈ 169배
- 아스테라랩스 3분기 매출 +154% → 1년 전의 2.54배(≈2.5배)
- 베시 하이브리드 본딩 1~9월 주문 > 2025년 전체 × 2 → '두 배 넘게'
- 버티브 유기 주문 +100% 넘음 → 1년 전의 2배 넘음
- NVLink 묶음 1,000 ÷ 72 ≈ 13.9배 (계획 기준)
- 한 묶음의 GPU 수 8배(호퍼 8개→블랙웰 72개) vs GPU 하나의 메모리 대역폭 1.5~2배/세대 → 묶는 수가 4~5배 빨리 큼 (12-07 팩트체크 정정)

## 틀리는 경우
1. 모델 구조가 빨리 바뀌면 — 전용 칩(MatX·나눠 맡는 특화 칩)의 칸이 줄고 범용 GPU 쪽으로 무게가 감
2. HBM(메모리)이 예상보다 크게 좋아지면 — 프리필/디코드를 나눌 이유 자체가 줄어듦(포프의 'HBM 은 크게 좋아지지 않음'이 틀리는 경우)
3. 고객이 납기를 계속 미루면 — 베시처럼 주문이 매출로 들어오는 시점이 늦어짐
4. 매출 원인을 나눌 수 없으면 — 버티브 주문 증가가 800V·액체 냉각 덕인지 일반 데이터센터 증설 덕인지 모름(비중 미공개)

## 신호
- 2027년: 엔비디아–세레브라스가 어텐션–FFN 사이까지 나눠 맡기를 실제로 하나(12-01 보도자료 '검토')
- 2027-02 전후: MatX One 테이프아웃(2026-02-24 '1년 안' 목표)
- 2027-02 (ET) 아스테라랩스 4분기 실적: 회사 전망 7.3~7.5억 달러 달성 여부
- 2027-02 베시 4분기 실적: 매출 3분기 대비 ±5% 안 · 하이브리드 본딩 주문 흐름
- 2027-02 엔비디아 4분기 실적: 회사 전망 1,300억 달러 ±3%

## 파급 경로
옮기는 비용(원리) → 메모리 벽 → 추론 나누기(GPU + 특화 칩) → 칩 사이 연결 증가(스위치·NVLink) → 위로 쌓기(하이브리드 본딩 장비) → 열·전력 밀도 상승 → 액체 냉각·800V 직류(전력·냉각 장비) → 길목 회사 주문·매출(아스테라·베시·버티브·LS일렉트릭)

## 주의할 점
- 포프는 황에게 직접 반박한 적 없음 — 두 판단을 '반박'으로 말하지 않음
- 베라 루빈 10배는 회사 주장, 그록 LPX 액체 냉각·800V 파트너·LS일렉트릭 건은 보도 — 말에서도 그렇게
- MatX 출하 연도·고객, 엔비디아–세레브라스 금액, 그록 출하 대수는 미공개 — 숫자를 만들지 않음
- 27배 등 직접 계산은 같은 넓이·바둑판 배치 가정의 대략치
- 투자 권유 아님 — 회사 이름은 길목의 예시

## 영상 소스
| id | 자료 | 주소 | 구간 |
|---|---|---|---|
| pope_cost·pope_bigger·pope_stack·pope_tapeout | 드와케시 'Chip design from the bottom up' (2026-05-22) | https://www.youtube.com/watch?v=oIk3R-sMX5o (녹취 https://www.dwarkesh.com/p/reiner-pope-2) | 장 16:31·26:10·51:51 (초 구간은 받아쓰기로) |
| pope_read·pope_split·pope_rack | 드와케시 'The math behind how LLMs are trained and served' (2026-04-29) | https://www.youtube.com/watch?v=xmkSf5IS-zw (녹취 https://www.dwarkesh.com/p/reiner-pope) | 00:00·1:33:02·32:09 |
| jh_prog·jh_groq·jh_tpw | 드와케시 젠슨 황 (2026-04-15) | https://www.youtube.com/watch?v=Hrbq66XqtCo | 16:25·1:35:06 |
| in_osborn·in_auth | 드와케시 인텔 팹 견학 (2026-10-22) | https://www.youtube.com/watch?v=frYSOKvNiiE | 45:35.5–46:18.5 · 22:42.5–23:33.5 |
| doc_cerebras | 엔비디아 보도자료 (2026-12-01) | https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference | 캡처 |
| doc_astera | 아스테라랩스 8-K 첨부 99.1 (2026-11-03) | https://www.sec.gov/Archives/edgar/data/0001736297/000173629726000044/q326exhibit991.htm | 캡처 |
| doc_besi | 베시 3분기 보도자료 (2026-10-22) | https://www.besi.com/investor-relations/press-releases/details/be-semiconductor-industries-nv-announces-q3-2026-results/ | 캡처 |

## CEO 소식
- 젠슨 황(엔비디아): 4/15 드와케시 — 범용 구조·그록 CUDA 편입·와트당 토큰
- 라이너 포프(MatX): 2/24 회사 글 — MatX One(SRAM 우선 + HBM), 1년 안 테이프아웃 목표
