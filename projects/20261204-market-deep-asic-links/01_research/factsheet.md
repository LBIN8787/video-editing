# 팩트시트 — ASIC 2부작 2편: 칩이 빨라질수록 왜 메모리가 먼저 모자라나 — SRAM 칩(트레이니엄3SR)과 HBM4E

> **발언자 바로잡음 (2026-12-04):** 키노트 78:24~82:08 (추론 두 단계·디코드·HBM 한계·SRAM·트레이니엄3SR·Ergo) 을 설명한 사람은 맷 가먼이 아니라 **피터 드산티스**(Peter DeSantis, 아마존 수석부사장 — AI 모델·자체 칩·양자 컴퓨팅 담당, 2025.12 조직 개편). 근거: 84:40 "Thank you, and back to you, Matt." → 가먼 "Thanks, Peter." (받아쓰기 gar_wide1), 독일 매체 borncity 가 트레이니엄3SR 발언을 DeSantis 로 인용, 아마존 리더십 발표(2025.12.17). 트레이니엄4 목표(30:53~31:18)는 가먼 ✅.


기준 시각: 2026-12-04 KST. 시각은 현지(ET·MT·PT)와 한국(KST)을 함께 적음 — 리인벤트 키노트 2026-12-01 (화) 오전 PT 라스베이거스 = 12-02 새벽 KST · 마이크론 1분기 콜 2026-12-17 14:30 MT = 16:30 ET = 12-18 06:30 KST.
표시: ✅ 1차 출처(회사 발표·원본 영상·논문·표준 원문) 확인 / 🟡 2차 보도만 / 💭 이름 있는 사람·기관의 의견 / 💬 우리 해석·계산 / ⚠️ 쓰지 않음·재확인

## 0. 이어 뻗기 출발점
- 1편(`20261203-market-deep-asic-makers`, https://youtu.be/yp5JJsMSiZU 더빙판 비공개)의 결론: ASIC 경쟁력은 칩 본체보다 몸통 기술(SerDes·맞춤 HBM·패키징·광). 끝 장면 머피 "처음엔 연산 → 그다음 메모리 → 다음은 연결" + 내레이션 "다음 편에서는 ASIC 이 커질수록 왜 메모리와 광학, 네트워크가 먼저 바빠지는지를 칩 안에서".
- 겹침 피하기: 12-03 구리 벽 편(`20261203-market-deep-copper-to-light`, 미공개 — 영상에서 언급하지 않음 12-04 사용자)이 '연결이 왜 구리에서 빛으로 가나'(거리 1~2m·전력·576 묶음)를 다룸 → 이 편은 **메모리 벽**(왜 계산이 메모리를 기다리나, HBM 의 구조와 한계, SRAM 의 대가)을 축으로, 연결은 '병목이 옮겨 가는 끝 고리'로만 짚고 구리 벽 편을 이어 보기로.

## 1. 원리 — 왜 계산이 메모리를 기다리나
- ✅ 피터 드산티스(아마존 수석부사장, 가먼 키노트 안 순서) re:Invent 2026 키노트(2026-12-01 현지, AWS 공식 채널 Q4zmoZfJdEs 78:33~81:16, 자동 자막 → 렌더 전 받아쓰기로 다시 맞춤):
  - 추론 = 두 일. 프리필(질문 전체를 읽고 대화의 작업 기억을 만듦, 계산 위주 — 트레이니엄3 의 계산이 맡음) / 디코드(글자 생성).
  - "For every token that's generated, the model has to read the weights plus the conversational memory to generate the next token. So decode speeds depend on how fast you can move data around in memory, not how much compute you have. You essentially go from being compute bound to memory bandwidth bound."
  - "That's why high-end chips like Trainium use HBM … But even the fastest HBM still limits how quickly you can generate tokens."
  - "SRAM largely removes the memory access bottleneck, but SRAM costs more and takes up space on your chip. So if you put too much SRAM on your chip, you end up compromising those other workloads like prefill or model training."
- ✅ 아마존 발표(2026-12-01) [aboutamazon](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip): 디코드는 글자마다 모델 가중치를 모두 메모리에서 읽음, 가장 빠른 HBM 도 글자 생성을 제한, SRAM(칩 안 메모리)이 "largely removes that bottleneck". 트레이니엄3SR = "a new system with a specialized SRAM-based chip that works alongside Trainium3" · "Trainium3 handles prefill, and the new chip takes over the decode step" · "two chips, one high-speed scale-out network, and one software development kit". Ergo: 트레이니엄3 단독 초당 400+ 글자(출력 토큰) → 3SR 와 함께 최대 2,200(약 5배). 제한 미리보기, 몇 달 동안 용량 추가.
- ✅ 메모리 벽 논문 — Gholami 외, "AI and Memory Wall" (arXiv 2403.14123, 2024-03, IEEE Micro 확장판) [arXiv](https://arxiv.org/abs/2403.14123): 서버 하드웨어 최고 계산 성능은 2년마다 3.0배, D램 대역폭 1.6배, 칩 사이 연결 대역폭 1.4배 — 20년 동안 6만 배 / 100배 / 30배(그림 1). 저자들: 특히 서비스(추론)에서 계산보다 메모리가 주된 병목.
  - 주의: 20년 추세를 맞춘 값(정확한 예측 아님) — 라벨에 '20년 추세'.
- ✅ 트레이니엄3 칩 하나(AWS 발표 2025-12) [AWS What's New](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-ec2-trn3-ultraservers): FP8 2.52 PFLOPS, HBM3e 144GB, 메모리 대역폭 4.9TB/s (트레이니엄2 대비 용량 1.5배·대역폭 1.7배). 울트라서버 최대 144개.
- ✅ 트레이니엄4 목표(아마존 발표 12-01 + 가먼 키노트 31:00~31:18): 트레이니엄3 대비 FP4 계산 10배, 메모리 대역폭 5배, 메모리 용량 2배, 전력 효율 2배 — 2027 하반기. 1년 전(2025-12) 목표는 계산 6배 이상·대역폭 4배였음.
  - 💬 같은 회사의 다음 칩에서도 계산(10배)이 메모리 길(5배)·용량(2배)보다 빨리 큼 → 메모리 벽이 다시 벌어지는 방향. 단 FP4(더 거친 숫자) 기준 계산이라 같은 잣대가 아님 — 말로 밝힘.
- ✅ 구글 아이언우드(TPU 7세대, 2025-04) [Google 블로그](https://blog.google/products/google-cloud/ironwood-tpu-age-of-inference/): '추론 시대의 첫 TPU', 칩당 HBM 192GB(트릴리움의 6배), 7.37TB/s(4.5배). 구글 문서: 큰 HBM 이 큰 배치를 가능하게 하지만 HBM 도 병목이 될 수 있음 [TPU7x 문서](https://docs.cloud.google.com/tpu/docs/tpu7x) — 대본에서는 쓰지 않음(트레이니엄 하나로 줄기 유지), 보충 근거.

## 2. HBM — 왜 칩 옆에 쌓나, 어디까지 되나
- ✅ HBM 구조: D램 칩을 여러 층(현재 12층이 주력, HBM4 표준은 최대 16층) 쌓고 실리콘 관통 전극(TSV)으로 위아래를 잇고 맨 아래 바닥 다이(base die)가 신호를 정리. 인터페이스 폭 HBM3E 1,024비트 → HBM4 2,048비트(JEDEC JESD270-4, 2025-04 발표) [JEDEC](https://www.jedec.org/news/pressreleases/jedec-releases-new-hbm4-standard). → 스택 하나에 데이터 선 1,024~2,048 가닥.
  - 💬 그 많은 선은 기판(PCB)으로는 못 깔고, 칩과 메모리를 실리콘 판(인터포저) 위에 수 mm 거리로 나란히 올려야 깔 수 있음 → HBM 이 칩 '바로 옆'에 붙는 이유(TSMC CoWoS 같은 패키징).
  - 💬 한계: ① 칩 둘레 — HBM 은 칩 가장자리에 붙고, 같은 가장자리를 칩 밖 연결(SerDes)도 씀 → 붙일 수 있는 스택 수가 둘레로 정해짐 ② 높이·열 — 층을 더 쌓으면 열과 수율 ③ 값·물량.
- ✅ 맞춤 HBM: HBM4E 부터 바닥 다이를 고객 칩에 맞춰 설계·파운드리 공정으로 만드는 '맞춤 HBM' — 마벨 실적 자료 p.6 'Custom HBM'(1편 원문), 🟡 트렌드포스(2026-11-17): 삼성, 메타용 맞춤 HBM4E 개발·2nm 바닥 다이 [TrendForce](https://www.trendforce.com/news/2026/11/17/news-samsung-reportedly-developing-custom-hbm4e-for-meta-plans-2nm-base-die-production) · 🟡 마이크론 CTO "first major custom HBM product"(엔비디아와 맞춤 HBM4E, 4분기 콜 보도).
- 🟡 아마존-삼성전자·SK하이닉스: 한국경제(KED Global, 2026-12-03, 라스베이거스발) "Amazon … is working with Samsung Electronics Co. and SK Hynix Inc. to equip its next-generation artificial intelligence processor with HBM4 and HBM4E" — 부제 "As SRAM gains traction in AI inference, HBM's future hinges on how aggressively Korean memory makers compete on performance and price." AWS 고위 임원 발언으로 보도(실명은 본문에 없음 — 태그에 나페아 바샤라). [KED](https://www.kedglobal.com/korean-chipmakers/newsView/ked202612030015) → 대본은 '보도'로, 칩 이름은 '다음 세대 AI 칩'(트레이니엄4 로 단정하지 않음).
- 🟡 SK하이닉스 1분기 실적 콜(2026-04-23, 코리아헤럴드 보도) [Korea Herald](https://www.koreaherald.com/article/10723564): HBM 수요가 최소 3년 공급을 넘을 것 / SRAM 기반 LPU 는 용량이 제한돼 기존 구조를 대체하지 않고 보완 / 송창석 낸드 마케팅 담당 "A hybrid model is highly likely" — 빠른 응답은 LPU, 크고 복잡한 계산은 HBM 을 단 GPU / 캐시 최적화(구글 터보퀀트 등)는 메모리를 덜 쓰는 게 아니라 같은 메모리를 더 효율적으로 쓰는 것.
- ⚠️ HBM 웨이퍼 '트레이드 비율 약 3배'(마이크론): 원문 문장 확인 못 함 → 쓰지 않음.
- ⚠️ 트레이니엄3SR 'SRAM 시스템당 512GB'(테크타임스 등): 아마존 발표에 숫자 없음 → 쓰지 않음.

## 3. SRAM — 칩 안 메모리의 장점과 대가
- ✅ 기본 구조(반도체 교과서): SRAM 한 칸(1비트) = 트랜지스터 6개(6T), D램 한 칸 = 트랜지스터 1개 + 축전기 1개(1T1C) → 같은 면적에 담는 양이 SRAM 이 훨씬 적음.
- ⚠️ '트레이니엄3SR 에는 HBM 이 없다'(HBM-less): lavx·mezha 등 보도 표현 — 아마존 발표 원문은 'SRAM-based chip that works alongside Trainium3'까지만. 대본은 'SRAM 으로 글자를 쓰는 칩'으로만 말함(Fable 12-04 고침 A).
- ✅ 드산티스·아마존: SRAM 은 메모리 접근 병목을 대부분 없애지만 비싸고 칩 면적을 차지 → 너무 많이 넣으면 프리필·학습이 손해. 그래서 SRAM 칩은 따로, 트레이니엄3(HBM)와 짝으로 — "two chips, one high-speed scale-out network".
- 💬 원리: SRAM 은 계산 회로 바로 곁(칩 안)이라 빠르지만 같은 면적에 담는 양이 D램보다 훨씬 적음 → 큰 모델은 여러 칩에 조각내 담아야 하고, 글자 하나를 낼 때마다 조각들이 결과를 주고받음 → 칩 사이 연결이 바빠짐. (SK하이닉스도 '용량 제한'을 같은 이유로 듦.)
- ✅ 머피(마벨 CEO, 식스 파이브 서밋, 마벨 공식 KIz7svOhq4s 23:51~24:38): "the real big one is this is where the connectivity comes in … think about the compute and memory power that's going to get unlocked when you can gang up and daisy chain now multiples of GPUs inside a rack, multiple racks and pods together."
- ✅ 같은 인터뷰 3:27~4:12(1편 끝에 씀): 연산 → 메모리(슈퍼사이클) → 다음은 연결.

## 4. 연결 — 이 편에서는 끝 고리만
- 구리 벽 편이 다룬 것(다시 하지 않음): 구리는 빨라질수록 1~2m 로 짧아짐, 랙 사이는 빛부터, 랙 안 빛은 시기 다툼(머피·코히런트·엔비디아).
- 이 편에서 더하는 것: 왜 연결이 바빠지나 = 메모리를 칩 가까이(HBM)·칩 안(SRAM)으로 당길수록 칩 하나가 담는 양은 한정 → 모델·대화 기억을 여러 칩에 나눠 담음 → 칩 사이 길이 다음 병목. 논문의 연결 대역폭 1.4배/2년이 셋 중 가장 느림.

## 원인 종류
발표(아마존 리인벤트 12-01 — 트레이니엄3SR·트레이니엄4) · 발언(피터 드산티스·맷 가먼 12-01 · 맷 머피 09-14 · SK하이닉스 1분기 콜 04-23) · 보도(한국경제 12-03 · 트렌드포스 11-17) · 보고서(논문 Gholami 외 2024-03 · JEDEC HBM4 표준 2025-04). 기술(물리·구조) 원인 + 회사 행동. 매크로·정책 아님.

## 자료 지도 (날짜 순 — 서로 다른 종류를 맞대기)
| 날짜 | 종류 | 자료 | 핵심 | 의미 |
|---|---|---|---|---|
| 2024-03-21 | 보고서(논문) | Gholami 외 'AI and Memory Wall' | 20년 동안 계산 6만 배 vs 메모리 길 100배 vs 연결 30배, 추론에서 메모리가 주된 병목 | 병목의 순서가 20년 추세 — 영상의 뼈대 |
| 2025-04 | 보고서(표준) | JEDEC HBM4 표준 | 스택당 2,048비트(HBM3E 1,024) | 길을 넓히는 방법은 '선을 더 많이' → 칩 바로 옆(인터포저)이어야 하는 이유 |
| 2025-12 | 행동(발표) | AWS 트레이니엄3 | FP8 2.52PF · HBM3e 144GB · 4.9TB/s | 직접 계산의 바탕 |
| 2026-04-23 | 발언(콜) | SK하이닉스 1분기 실적 발표 (코리아헤럴드) | HBM 수요 3년 공급 초과, SRAM 칩은 용량 한계로 보완, 하이브리드 | 메모리 회사의 '보완' 시각 — 말한 쪽은 HBM 을 파는 회사 |
| 2026-09-14 | 발언 | 맷 머피 식스 파이브 | 연산 → 메모리 → 다음은 연결 / 칩을 엮을 때 계산·메모리가 풀린다 | 병목의 다음 장 — 말한 쪽은 연결을 파는 회사 |
| 2026-11-17 | 보도 | 트렌드포스 | 삼성, 메타용 맞춤 HBM4E·2nm 바닥 다이 | 맞춤 칩 → 맞춤 메모리 |
| 2026-12-01 | 발언 | 피터 드산티스 (가먼 키노트 안) | 디코드는 메모리 대역폭에 묶임, 가장 빠른 HBM 도 한계, SRAM 은 비싸고 자리 차지 | 결론 발언(기-1) |
| 2026-12-01 | 행동(발표) | 아마존 트레이니엄3SR·트레이니엄4 | SRAM 칩이 디코드, 트레이니엄3 가 프리필, 네트워크로 묶음 / 트레이니엄4 계산 10·대역폭 5·용량 2배 | 말(SRAM)과 행동(HBM 더) 한 날에 |
| 2026-12-03 | 보도 | 한국경제 | 다음 AI 칩에 삼성·SK하이닉스 HBM4·HBM4E | 기-2 부딪힘 — SRAM 칩 이틀 뒤 HBM 을 더 산다 |
| 2026-12-18 06:30 KST | 행동(예정) | 마이크론 1분기 | HBM 매출·2027 계약·맞춤 HBM4E | 판가름 첫 신호 |

## 매체 프레임
| 매체 | 날짜 | 제목·강조점 | 빠진 것 | 입장 |
|---|---|---|---|---|
| 한국경제 KED Global (국내) | 2026-12-03 | "Amazon teams up with Samsung, SK Hynix on HBM4, HBM4E for next AI chip" — 부제: SRAM 이 뜨면서 HBM 의 앞날은 성능·값 경쟁에 달렸다 | SRAM 칩이 HBM 칩과 짝으로 일한다는 점(아마존 발표)은 없음 | 우려(HBM) |
| 코리아헤럴드 (국내) | 2026-04-23 | "SK hynix sees HBM demand outpacing supply for three years" — 3년 공급 초과, SRAM 칩은 보완 | 회사 주장이라는 점·SRAM 칩의 실제 몫 | 낙관(HBM) |
| 테크타임스 (해외) | 2026-12-02 | 트레이니엄3SR 의 SRAM 이 큰 모델 가중치를 다 담지 못함 | 숫자 출처(아마존 발표에 없음) — 이 편에서 숫자는 쓰지 않음 | 중립 |
| 포브스 칼 프로인드 (해외) | 2026-12-02 | "Amazon Trainium Chips Grow Up Big Time" — 트레이니엄의 성장 | 메모리 회사에 무슨 뜻인지 없음 | 낙관(아마존) |
- 국내는 'HBM 이 위협받나 / 아니다'로, 해외는 '아마존 칩이 크다 / SRAM 용량이 모자라다'로 읽는다. 이 편은 같은 발표를 '병목이 어디로 옮겨 가나'(계산 → 메모리 → 연결)로 다시 읽는다 — 두 쪽이 빼놓은 고리는 SRAM 칩이 HBM 칩·네트워크와 짝이라는 것.

## 인사이트 (💭 — 사실이 아니라 이름 있는 사람·기관의 시각)
| 누구 | 어디서 | 날짜 | 판단 | 근거 | 입장 |
|---|---|---|---|---|---|
| 피터 드산티스 (아마존 수석부사장 — AI 모델·자체 칩, 해외) | 리인벤트 키노트 (AWS 공식) | 2026-12-01 | 디코드는 메모리 대역폭 병목, 가장 빠른 HBM 도 한계 → SRAM 칩으로 디코드를 떼어 냄 | 트레이니엄3SR 로 Ergo 초당 400 → 2,200 글자 | 우려(HBM 의 한계) |
| 송창석 (SK하이닉스 낸드 마케팅 담당, 국내) | 1분기 실적 발표 (코리아헤럴드 보도) | 2026-04-23 | SRAM 기반 칩은 용량 한계로 보완 — 하이브리드가 될 것, 효율화는 메모리를 덜 쓰는 게 아님 | SRAM 의 물리적 용량 한계 | 낙관(HBM) |
| 한국경제 (국내 매체) | KED Global 기사 | 2026-12-03 | SRAM 이 추론에서 뜨면서 HBM 의 앞날은 성능·값 경쟁에 달렸다 | 트레이니엄3SR 공개 | 우려 |
| 맷 머피 (마벨 CEO, 해외) | 식스 파이브 서밋 (마벨 공식) | 2026-09-14 | 다음 병목은 연결 — 칩을 엮을 때 계산·메모리가 풀린다 | 스케일업 대량 배치가 아직 없음 | 중립(메모리엔 중립, 연결엔 낙관) |
| Amir Gholami 외 (UC 버클리, 해외) | 논문 (IEEE Micro) | 2024-03 | 서비스(추론)에서 계산보다 메모리가 주된 병목 | 20년 하드웨어 추세 | 중립 |
- 반박 짝(전의 versus): 한국경제 "HBM 의 앞날이 위협받는다"(12-03) ↔ SK하이닉스 "SRAM 칩은 보완"(04-23) — 같은 질문(SRAM 이 HBM 을 대신하나)에 다른 결론. SK하이닉스 발언은 3SR 이전, 다른 회사의 SRAM 칩(LPU)을 두고 한 말임을 대본에 밝힘.

## 직접 계산 (💬)
- 💬 트레이니엄3 하나 + 700억 매개변수 모델(8비트, 약 70GB — 설명용 가정), 한 사람 질문 기준, 대화 기억은 뺌:
  - 계산으로 낼 수 있는 글자: 글자당 약 1,400억 번 계산(매개변수 × 2) → 2.52×10^15 ÷ 1.4×10^11 ≈ 초당 18,000 글자
  - 메모리 길로 낼 수 있는 글자: 글자마다 70GB 를 읽음 → 4.9TB/s ÷ 70GB ≈ 초당 70 글자
  - → 약 250배 차이: 계산 회로는 대부분 메모리를 기다림. (여러 사람 질문을 묶어 한 번 읽고 함께 쓰면(배치) 차이가 줄지만, 사람마다 '대화 기억'(KV 캐시)이 메모리 용량을 채움 → 용량도 모자람)
  - 가정·단순화 표시: 실제는 모델·배치·압축·칩 수에 따라 다름. '가설·단순 계산' 라벨.
- 💬 트레이니엄4 목표: 계산 10배 vs 대역폭 5배 vs 용량 2배 → 계산 대비 메모리 길은 절반, 용량은 5분의 1 수준으로 상대적으로 줄어듦(FP4 기준이라 같은 잣대 아님).

## 틀리는 경우
1. 압축·양자화가 메모리 필요를 크게 줄이면 — 아마존 CPTC: 시험에서 대화 기억(KV 캐시) 3.5배 축소(✅ 아마존 발표). → HBM 필요 증가가 느려질 수 있음(SK하이닉스는 '효율화는 수요를 줄이지 않는다' 💭).
2. SRAM 칩이 생각보다 커져 디코드 대부분을 가져가면 — HBM 이 '용량 창고' 몫만 남아 칩당 HBM 증가가 느려질 수 있음. 판가름: 3SR 증설 속도, 다른 회사(엔비디아 등)의 SRAM 추론 칩 채택.
3. HBM 공급이 늘어 값이 내려가면 — 수요가 늘어도 메모리 회사 이익은 다른 이야기(3년 공급 초과는 회사 주장).

## 신호 (날짜·기준선)
- 2026-12-17 16:30 ET = 2026-12-18 06:30 KST 마이크론 1분기 FY27: HBM 매출·2027년 HBM 물량 계약(경영진 '2027년 HBM 물량 대부분 계약, 값 크게 오름' 🟡)·가이던스.
- 트레이니엄3SR 증설(아마존 '앞으로 몇 달')·지원 모델 수.
- 2027-01 하순 SK하이닉스·삼성 4분기: HBM4/HBM4E 공급처, ASIC 고객 비중.
- 2027 하반기 트레이니엄4: 실제 메모리 사양(대역폭·용량), HBM4E 공급사.

## 파급 경로
- AI 칩이 빨라짐 → 글자 생성이 메모리 길에 막힘 → ① HBM 을 더 많이·더 넓게(HBM4·4E, 칩당 용량 증가) → SK하이닉스·삼성·마이크론 ② 바닥 다이 맞춤 → 파운드리(TSMC·삼성)와 ASIC 고객이 메모리 설계에 들어옴 ③ SRAM 칩·여러 칩 나눠 담기 → 칩 사이 연결(스위치·광) → 마벨·브로드컴·광 부품(구리 벽 편).

## 주의할 점
- 투자 권유 아님. 'HBM 회사가 오른다'가 아니라 '어떤 조건에서 수요가 어디로 가나'.
- 트레이니엄4 숫자는 목표(회사 주장). 한국경제의 칩 이름은 본문에 없음.
- 3D 는 개념 재현(특정 제품 배치 아님).
- 계산은 가정 표시.

## CEO 소식
| 날짜 | 누구 | 말·행동 | 출처 |
|---|---|---|---|
| 2026-12-01 | 피터 드산티스 (디코드·HBM·SRAM·트레이니엄3SR) · 맷 가먼 (트레이니엄4) | 디코드·HBM·SRAM 설명, 트레이니엄3SR 공개, 트레이니엄4 계산 10배·대역폭 5배·용량 2배·2027 하반기 | https://www.youtube.com/watch?v=Q4zmoZfJdEs |
| 2026-09-14 | 맷 머피 (마벨) | "다음은 연결", 칩을 엮을 때 계산·메모리가 풀린다 | https://www.youtube.com/watch?v=KIz7svOhq4s |

## 영상 소스
| id | 사람 | 출처 | 구간 | 권리 | 쓰임 |
|---|---|---|---|---|---|
| ds_dec | 피터 드산티스 | AWS 공식 Q4zmoZfJdEs | 78:33~79:52 | company | 기-1: 디코드는 메모리 대역폭 병목, 가장 빠른 HBM 도 한계 |
| ds_sram | 피터 드산티스 | 같은 영상 | 79:52~81:16 (받아쓰기 확인) | company | 전-1: SRAM 은 병목을 없애지만 비싸고 칩 면적을 차지 |
| g_trn4b | 맷 가먼 | 같은 영상 | 30:53~31:19 | company | 승-1 확인: 트레이니엄4 계산 10배·대역폭 5배·용량 2배 |
| m_gang | 맷 머피 | 마벨 공식 KIz7svOhq4s | 23:51~24:23 (구리 벽 편·1편과 겹치지 않는 구간) | company | 승-4: 연결이 풀려야 계산·메모리가 풀린다 |
- 원문 확대: 아마존 3SR 발표(디코드 문장·짝 문장), 한국경제 12-03(제목·부제), arXiv 2403.14123 초록(3.0×·1.6·1.4).

## 해석 (💬 — 근거 번호와 함께)
- 💬 병목은 사라지지 않고 옮겨 간다: 계산 → 메모리(§1) → 연결(§3·§4). SRAM 은 메모리 벽을 칩 안으로 돌아가는 길이지만 그 대가가 '나눠 담기 → 연결'(§3).
- 💬 아마존의 말과 행동: SRAM 칩을 내놓은 같은 주에 다음 칩의 HBM 을 더 늘림(§1 트레이니엄4, §2 한국경제) → SRAM 은 HBM 을 대신한다기보다 일을 나눠 가짐(질문 읽기·긴 기억 = HBM, 빠른 글자 = SRAM). 이 해석은 SK하이닉스의 '보완' 주장과 같은 방향이지만, 3SR 이 커질 때 HBM 이 '창고'로 밀리는 길(틀리는 경우 2)도 열려 있음.
