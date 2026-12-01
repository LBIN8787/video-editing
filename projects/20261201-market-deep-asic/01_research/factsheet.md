# ASIC 시대 — 주제·설명·팩트시트 (2026-12-01 조사)

채널: market · ch-market-daily (이어 읽는 시장, 심층 분석) · 상태: 주제·대본 뼈대 초안, 사용자 검토 전
표시: ✅ 1차 출처(회사 발표) 확인 / 🟡 2차 보도만 확인 / 💭 이름 있는 사람·기관의 의견 / 💬 우리 해석

---

## 1. 주제 한 줄 (core_message)
**"AI가 같은 계산을 수조 번 반복하게 되면서, '아무거나 잘하는 칩'에서 '내 일만 하는 칩'으로 돈이 옮겨 가고 있다. 다만 그 칩은 빠른 대신 바꿀 수 없다."**

- 알려진 것(known): "ASIC이 뜬다, 브로드컴이 수혜"
- 엮어야 보이는 것(new_angle): 모건스탠리가 브로드컴을 1순위로 올린 이유는 'ASIC이 GPU를 이긴다'가 아니었다. 본인 입으로 "ASIC 대 GPU 구도를 딱히 믿지 않는다"고 했다. → 그럼 진짜 이유는? 그리고 ASIC 시대의 진짜 숫자는 어디에?

제목 후보 (직관형, 주어+질문)
1. 모건스탠리는 왜 엔비디아 대신 브로드컴을 골랐을까
2. 엔비디아 GPU와 구글 TPU, 뭐가 다른데 돈이 옮겨 가나
3. ASIC은 GPU를 대체할까 — 숫자로 보면 아직 아닙니다

---

## 2. 쉬운 설명 — 3단 사다리 (인지부하 낮추기)

한 장면에 한 단계씩. 비유는 하나로 끝까지 밀고 갑니다(주방).

| 칩 | 주방 비유 | 잘하는 것 | 약한 것 |
|---|---|---|---|
| CPU | 뭐든 하는 **셰프 몇 명** | 복잡하고 매번 다른 일 | 같은 일을 대량으로 |
| GPU | 같은 동작을 동시에 하는 **조리사 수천 명** | 같은 계산을 한꺼번에 (AI의 행렬 곱) | 그래도 '아무 메뉴나' 받을 준비 비용이 남음 |
| ASIC | **한 메뉴만 찍어내는 전용 생산 라인** | 정해진 계산을 가장 싸고 적은 전기로 | 메뉴가 바뀌면 라인을 새로 깔아야 함 (설계에 수년) |

**사용자가 준 AI 모델 비유를 다듬은 판 (선택용)**
- GPU = 무엇이든 물어볼 수 있는 큰 범용 모델. 처음 보는 일도 해냄.
- ASIC = 한 가지 일만 하도록 맞춰 만든 전용 모델. 그 일은 더 빠르고 싸지만, 다른 일을 시키면 못 함.
- (원래 예시의 "세 모델을 묶는다"는 표현은 ASIC의 성격과 조금 어긋나서 — ASIC은 '여러 개를 묶는 것'보다 '한 가지로 좁히는 것' — 위처럼 바꿨습니다.)

**왜 '묶는 방향'으로 가는가 (사용자가 말한 흐름)**
- 계산이 정해지고 반복될수록, 그 반복을 하드웨어에 '새겨 넣는' 쪽이 이득입니다. CPU에서 반복되던 그래픽·행렬 계산을 떼어 낸 것이 GPU, GPU 안에서도 내 회사 모델에서만 반복되는 계산을 또 떼어 낸 것이 ASIC.
- 이런 일은 처음이 아닙니다(과거 사례): 비트코인 채굴은 CPU → GPU → 채굴 전용 ASIC 순서로 옮겨 갔고, ASIC이 나온 뒤 GPU 채굴은 경쟁력을 잃었습니다. 휴대폰의 영상 인코딩·AI 처리도 전용 회로로 넘어갔습니다. 💬 다만 비트코인은 계산(SHA-256)이 절대 안 바뀌는 경우라 ASIC이 완승했고, AI는 모델 구조가 계속 바뀐다는 점이 결정적으로 다릅니다 → 5장 '틀리는 경우'로 연결.

**왜 지금인가 — 학습에서 추론으로** 💬
- 학습(모델 만들기)은 실험이 많아 유연한 GPU가 유리, 추론(만든 모델을 매일 수억 번 돌리기)은 같은 계산의 반복이라 전용 칩이 유리. AI 서비스 사용량이 커질수록 추론 비중이 커지고, 거기서 전기요금·칩값을 줄이려는 동기가 커짐.
- 💭 엔비디아도 같은 방향을 인정한 셈: 2025년 12월 추론 전용 칩 회사 Groq 기술을 비독점 라이선스하고 창업자 등을 영입(보도 기준 약 200억 달러, 회사는 금액 미공개) 🟡, GTC 2026에서 그 결과물 'Groq 3 LPU' 공개 🟡.

---

## 3. 핵심 숫자 (출처·비교 기준 포함)

### 브로드컴 (맞춤 AI 칩 설계 파트너 1위)
- ✅ 2026 회계연도 3분기(9월 2일 발표) AI 반도체 매출 **167억 달러**, 전년 대비 +221%. 4분기 전망 217억 달러. 총매출 296억 달러(+86%). — [Broadcom IR](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-third-quarter-fiscal-year-2026-financial)
- 🟡 2027 회계연도 AI 매출 약 **1,150억 달러**, 2028년 약 2,300억 달러 전망 ("공급 확보" 언급). DCD 는 이를 'AI 네트워킹'으로 적어 보도 간 차이 있음 → **어닝콜 원문으로 재확인 필요**. — [Nasdaq 요약](https://www.nasdaq.com/articles/broadcom-q3-earnings-call-highlights), [DCD](https://www.datacenterdynamics.com/en/news/broadcom-slams-ai-silicon-fueled-q3-promises-double-double-on-the-way/)
- 🟡 혹 탄 CEO: "앤트로픽이 2027년 최대 XPU 고객이 될 것", 오픈AI 칩은 2027년 1.3GW 배치 예정.
- 🟡 AI 매출 중 네트워킹(스위치 등) 비중 약 1/3 (2026년 1분기 기준) — 브로드컴은 칩만이 아니라 칩을 잇는 장비도 판다는 점.

### 엔비디아 (비교 기준)
- ✅ 2027 회계연도 3분기(11월 17일 발표) 매출 **1,158억 달러**(+103%), 데이터센터 **1,076억 달러**(+110%). 4분기 전망 1,300억 달러. — [NVIDIA IR](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/)
- **반전 숫자 (compare_to)** 💬: 브로드컴이 2027년 '1년 동안' 목표로 하는 AI 매출(약 1,150억 달러) ≈ 엔비디아 데이터센터 '한 분기' 매출(1,076억 달러). 성장률은 브로드컴이 빠르지만, 크기는 아직 엔비디아가 압도적. (회계연도 기간이 서로 다름을 화면에 표기)
- ✅ 11월 12일 젠슨 황 CEO 사임 발표, 콜레트 크레스 CFO 임시 CEO 겸임, 하비 존스 첫 이사회 의장. 사임 이유 미공개. — [NVIDIA IR](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-CEO-Transition/)

### 모건스탠리 보고서 (11월 30일, 조지프 무어) — 🟡 보도 기준, 원문 미확인
- 반도체 '톱픽'을 엔비디아 → 브로드컴으로 교체. 목표가 505달러(11/27 종가 대비 +61.7%). 엔비디아는 **비중확대(Overweight) 유지** — 하향이 아님.
- 이유로 보도된 것: 엔비디아 경영진 교체, 브로드컴의 낮은 중국 리스크(중국 오픈웨이트 모델 관련 리스크 포함), 2027년 브로드컴 AI 매출 중 구글 비중 40% 미만(고객 분산), 2028 회계연도 예상 이익 대비 12배 미만 밸류에이션.
- 💭 핵심 인용: "We aren't particularly believers in ASIC vs. GPU, but the TPU architecture is clearly competitive and will at least hold share" (ASIC 대 GPU 구도를 딱히 믿진 않지만, TPU 구조는 분명 경쟁력이 있고 적어도 점유율은 지킬 것)
- 💭 무어가 꼽은 가장 큰 위험: 칩 공급보다 **땅과 전력** 공급이 뒤처질 수 있다는 것.
- 출처: [Investing.com](https://www.investing.com/news/stock-market-news/morgan-stanley-just-picked-this-ai-chip-stock-over-nvidia-as-its-new-top-pick-5055390), [TipRanks](https://www.tipranks.com/news/broadcom-replaces-nvidia-as-morgan-stanleys-top-chip-pick-sees-61-7-upside)
- ⚠️ 사용자 표현 "엔비디아 대신 브로드컴이 대체한다"는 **'추천 1순위 교체'**이지 '브로드컴 칩이 엔비디아 칩을 대체한다'는 주장이 아님. 영상에서 이 차이를 분명히.

### 시장 전망 (조사기관)
- 🟡 Counterpoint: 맞춤 AI 칩 출하량이 2028년 1,500만 개를 넘어 데이터센터 GPU **출하량**을 추월. 브로드컴 설계 점유율 2027년 60%, 마벨 8%. 구글 TPU 비중은 2024년 64% → 2027년 52%(그래도 최대).
- 🟡 Omdia: 2028년을 맞춤 ASIC 전환의 해로 봄. 단, **GPU 가격이 높고 오르고 있어 금액 기준으로는 GPU 우위가 당분간 유지**된다고 지적.
- 💬 '개수 추월 ≠ 매출 추월 ≠ 성능 추월'. 칩 하나의 능력이 다름.

### 실제 고객 (누가 자기 칩을 만드나)
- 구글 TPU(브로드컴 협력, 일부 미디어텍 협력 보도 🟡) — 외부 판매 시작: 앤트로픽 최대 100만 개 Ironwood·수 GW 규모 🟡, 메타 TPU 클라우드 임대 계약 보도 🟡(구매는 협상 단계로 보도).
- 브로드컴–구글 장기 공급 보증 계약 2031년까지 🟡(블룸버그, 공시 인용).
- 아마존 Trainium, 메타 MTIA(2027년 MTIA 500 대량 배치 계획 🟡), 오픈AI(브로드컴, 2027년 1.3GW 🟡).

---

## 4. 사람들이 헷갈리는 부분 (장면 후보)
1. **"브로드컴이 칩을 만든다"** → 설계 '파트너'. 구조는 구글 등 고객이 정하고, 브로드컴은 칩을 실제로 구현하는 설계·고속 연결(SerDes)·패키징을, 생산은 TSMC. 그래서 고객이 배우면 일을 가져갈 수 있음(→ 6장).
2. **"ASIC이 GPU를 대체한다"** → 지금은 '나눠 먹기'. 학습·새 모델 실험은 GPU, 대량 추론은 ASIC 쪽으로 옮겨 가는 그림. 모건스탠리도 '대결 구도'를 믿지 않는다고 함.
3. **"ASIC은 새 기술"** → 오래된 개념(비트코인 채굴기, 휴대폰 칩). 새로운 건 AI 회사들이 '자기 모델 전용'으로 만들 만큼 규모가 커졌다는 것.
4. **"톱픽 교체 = 엔비디아 매도 의견"** → 아님. 비중확대 유지.
5. **"ASIC 출하량 추월 = 엔비디아 몰락"** → 개수 기준. 금액은 GPU가 높음.
6. **"ASIC이면 병목이 없다"** → ASIC도 같은 HBM 메모리, 같은 TSMC 첨단 패키징, 같은 전력·부지를 씀. 💬 한국 계좌로 귀결: HBM을 만드는 SK하이닉스·삼성전자는 GPU가 이기든 ASIC이 이기든 메모리를 납품하는 위치 — 단, 고객별 점유율은 다르므로 **사실 확인 후** 한 줄만.

---

## 5. 틀리는 경우 / 주의할 인사이트 (한쪽 편 아님)
- **모델이 바뀌면 칩이 낡는다**: ASIC 설계·생산엔 보통 수년이 걸림 💬. 그사이 AI 모델 구조가 바뀌면 '새겨 넣은 계산'이 맞지 않을 수 있음. 비트코인과 다른 점.
- **소프트웨어 장벽**: 엔비디아는 CUDA 등 개발 도구 생태계가 있음. ABI Research: 여러 XPU 구조에 걸친 소프트웨어 최적화·검증이 특히 하이퍼스케일러 밖에서 장벽 🟡. → ASIC은 '자기 칩을 직접 쓸 만큼 큰 회사'만의 게임.
- **브로드컴 쪽 위험**: (1) 고객 집중 — 소수 대형 고객 의존 🟡, (2) 마진 희석 — 회사 스스로 AI 매출 마진이 비AI보다 낮다고 언급 🟡, (3) 고객이 배우면 직접 설계·다른 파트너(미디어텍 등)로 이동 가능 🟡 ("ABI: 더 많이 이기지만 덜 가져가는 역설").
- **엔비디아 쪽 반론**: 매출이 여전히 분기 +100% 성장 ✅, 추론 전용 기술(Groq)도 흡수 🟡 → 엔비디아도 '전용 칩'으로 들어오는 중.
- **공통 병목**: 무어 — 칩보다 전력·부지가 먼저 막힐 수 있음 💭. 그러면 어느 칩이든 다 같이 느려짐.
- **밸류에이션은 의견**: '12배'는 모건스탠리의 2028년 추정 기준. 추정이 틀리면 의미가 바뀜.

---

## 6. 결말 — vs 두 의견 (억지 반박 없이 같은 종류끼리)
- A 💭 모건스탠리 무어: "ASIC 대 GPU 구도는 안 믿는다. 다만 TPU는 경쟁력 있고 점유율을 지킨다" → 승자 고르기보다 '둘 다 큰다'.
- B 💭 Counterpoint/Omdia 쪽: "2028년 맞춤 칩이 개수로 GPU를 추월" → 구조적 이동.
- (보강 필요) 이름 있는 반대 시각 1명 더: 엔비디아 경영진 또는 ASIC 회의론 애널리스트의 **원문 발언** 확보 → 인터뷰 먼저 원칙상 본인 영상 우선.

**기준선 신호 (시청자가 앞으로 볼 것)**
1. 브로드컴 4분기 실적(12월 예정, 날짜 확인 필요): 2027년 AI 매출 1,150억 달러 유지/상향 여부, 고객 수
2. 엔비디아 후임 CEO와 4분기 1,300억 달러 달성 여부
3. 구글 TPU 외부 판매(메타 구매 계약 성사 여부)
4. 전력·데이터센터 착공 속도

---

## 7. 대본 뼈대 (머니크루 11단계 + 인터뷰 먼저, 3인칭 ~습니다)
1. **반전 숫자로 열기**: "브로드컴이 내년 1년 동안 벌겠다는 AI 매출, 엔비디아는 석 달에 법니다." → 그런데 월가는 왜 브로드컴을 1순위로?
2. **원문 해부**: 모건스탠리 노트 — 바꾼 이유 4가지, 그리고 "ASIC 대 GPU를 믿지 않는다"는 한 문장
3. **메커니즘 ①**: CPU → GPU → ASIC 주방 사다리 (한 장면 한 칸)
4. **메커니즘 ②**: 학습 vs 추론 — 반복이 늘면 전용이 이득
5. **역사 비교**: 비트코인 채굴 CPU→GPU→ASIC, 그리고 결정적 차이(계산이 안 바뀜)
6. **누가 만드나**: 구글 TPU·아마존·메타·오픈AI·앤트로픽 / 브로드컴은 무엇을 하나 (헷갈림 1)
7. **계산**: 개수 vs 금액 (Counterpoint 출하량 추월 vs Omdia 가격 지적)
8. **틀리는 경우**: 모델 변화·소프트웨어·고객 이탈·마진·전력
9. **엔비디아의 대응**: Groq, 성장률, CEO 교체 변수
10. **vs 두 의견**
11. **기준선 신호 4개** + 한국 계좌 한 줄(HBM, 확인 후)

## 8. 남은 확인 (업로드 전 필수)
- [ ] 모건스탠리 노트 원문 또는 1차 인용 확보 (지금은 보도 기준)
- [ ] 브로드컴 3분기 어닝콜 원문: 1,150억/2,300억이 'AI 매출 전체'인지
- [ ] 엔비디아 3분기 마진 수치는 보도마다 달라 공식 자료로만
- [ ] Groq 금액은 '보도 기준'으로만 표기
- [ ] HBM 고객별 공급 비중(한국 기업) 1차 출처
- [ ] 반대 시각의 본인 영상(인터뷰·컨퍼런스) 확보
- 투자 권유 표현 금지 (목표가는 '모건스탠리의 제시'로만)

---

## 9. 원본 발언 (대본에 쓴 것, 원문 확인)
- ✅(전사본) 혹 탄, 브로드컴 Q3 FY26 콜 2026-09-02 — [Motley Fool 전사본](https://www.fool.com/earnings/call-transcripts/2026/09/09/broadcom-avgo-q3-2026-earnings-call-transcript/). 음성은 브로드컴 IR 다시 듣기(1년 보관). 비공식 전사본이라 음성으로 단어 재확인 필요.
  - "The lesson here is when you co-develop a chip that is optimized for your particular LLM workloads, you will outperform any GPU."
  - "Jalapeno outperforms the Grace Blackwell Ultra in performance per watt, latency, throughput and power" / "you can do all this at half the cost of a GPU."
  - "Anthropic is on track to become our largest XPU customer in 2027 and sustain that in 2028." / "10 gigawatts is just for Anthropic." / OpenAI "second largest XPU customer"
  - "In 2027, we have secured the supply to again double AI revenue to approximately $115 billion." / "line of sight for fiscal 2028 AI semiconductor revenue growth to again double to $230 billion." → **AI 반도체 매출 전체**(네트워킹만이 아님, DCD 표기는 오류로 판단). 회사는 분기마다 갱신하지 않는다고 함.
  - 2026 회계연도 AI 매출 580억 달러(+186%), "Our 6 XPU customers", 구글 "multi-tens of billions of dollars of TPUs annually"
  - CFO: 4분기 총마진 약 73%(1년 전 78%), "the increasing mix of XPUs with their increasing memory content, which is diluting our consolidated gross margin", 영업이익률 약 66% 유지
- ✅(전사본) 젠슨 황, Dwarkesh Patel 팟캐스트 2026-04-15 ([영상](https://youtu.be/Hrbq66XqtCo), [전사본](https://www.dwarkesh.com/p/jensen-huang)), 00:16:25 장
  - "It's not that there's an abundance of ASIC opportunities. There's only one Anthropic."
  - "There are always big claims. Look at the number of ASICs that have been canceled." / "You still have to build something better than Nvidia."
  - "even in ASICs margins are really quite high. Nvidia's margin is 70%, let's say. But ASIC margins are 65%. What are you really saving?"
  - "It allows for the invention of new algorithms a lot more easily, because it's a programmable system."
  - 발언 당시 CEO — 라벨은 '발언 당시 엔비디아 CEO' 만. 사임은 ASIC 전망과 연결 근거가 없어 대본에서 다루지 않음(사용자 12-01)

## 10. 쓰지 않는 것
- "브로드컴이 엔비디아를 대체한다" (보고서는 추천 순위 교체일 뿐)
- 엔비디아 추론 점유율 90% → 20~30% 같은 출처 약한 전망
- 엔비디아 3분기 마진 수치 (보도마다 다름)
- 브로드컴·엔비디아 목표가를 매수 근거처럼 쓰는 표현, 투자 권유
- 한국 회사별 HBM 고객 비중 (1차 출처 미확보)
- 미디어텍의 구글 TPU 수주 (보도만, 계약 미확인)

## 11. 대본에서 뺀 것 (사용자 12-01)
- 젠슨 황 사임(11/12): 사임 이유 미공개, ASIC 경쟁과 연결된다는 근거 없음 → 다루지 않음. 발언자 라벨에 '발언 당시 CEO' 만.
- 발언 뒤 주가 비교(AVGO·NVDA): 주가는 금리·실적·수급 등 여러 원인이 섞여 'ASIC 이 GPU 를 대체하나'를 판정하지 못함 → 쓰지 않음. 그 자리는 매출 숫자(브로드컴 AI 매출·엔비디아 데이터센터 매출·고객 수)로.
