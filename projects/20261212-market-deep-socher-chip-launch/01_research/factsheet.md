# 엔비디아보다 빠르다는 칩, 고객이 사는 날에도 더 빠를까?

**시장 심층 · 국면형 B · 2026년 12월 12일 KST**
소처의 답은 투자자로서 내리는 판단이다. 비교 기준은 계약과 소프트웨어를 갖추고 실제로 서비스를 쓸 수 있는 시점이다. 공개 음원은 조사용으로만 확보했다. 영상판과 재사용 조건은 아직 확인하지 못했다.

## 자료 지도
| 공개일 | 종류 | 자료 | 확인된 내용 | 의미 |
|---|---|---|---|---|
| 2024-12-03 ET | 발언 | AWS re:Invent | Trainium3를 소개하며 2025년 말 이용 예상 | 제품 계획 |
| 2025-12-02 ET | 행동 | EC2 Trn3 | 정식 제공 공지와 Bedrock 실제 사용 | 클라우드 이용 가능 |
| 2026-01-14 | 행동 | 오픈AI 계약 발표 | 세레브라스 용량 단계적 도입 | 총약정과 현재 가동 구분 |
| 2026-02-12 | 행동 | 코덱스 스파크 | 연구 프리뷰 | 일부 사용자가 접한 서비스 |
| 2026-04-20 | 보고서 | 앤트로픽 자체 발표 | Trainium2 운영과 Trainium3 확대 일정 | 고객별 규모 차이 |
| 2026-06-17 ET | 보고서 | 아마존 고객 사례 | Odyssey의 Trainium3 작업 | 실제 사용한 고객 존재 |
| 2026-12-01 ET | 행동 | 아마존 차기 시스템 | Trainium3SR 제한 공개와 Trainium4 계획 | 출시 단계 구분 |
| 2026-12-02 | 발언 | Groq CEO 서한 | 엔비디아와 2027년 확장 계획 | 협력과 경쟁이 공존 |
| 2026-12-05 ET | 발언 | 20VC 소처 인터뷰 | 양산과 실제 이용까지 걸리는 시간에 주목 | 검증할 판단 |

## 사실과 의견

- [F1] ✅ [20VC 회차](https://www.thetwentyminutevc.com/richard-socher-2)와 [공식 RSS](https://rss.libsyn.com/shows/61840/destinations/240976.xml)의 출연자는 Recursive Superintelligence 공동 창업자 겸 CEO 리처드 소처다. 20VC에 따르면 GV·엔비디아·AMD가 투자에 참여했다. 투자 관계를 의견의 원인으로 단정하지 않는다. RSS 배포 2026년 12월 5일 15시 24분 UTC는 10시 24분 ET, 한국 6일 00시 24분 KST다. 영상과 음원은 별개다.
- [F2] 💭 [공식 배포 음원](https://traffic.libsyn.com/secure/thetwentyminutevc/Rich_Socher__Recursive.mp3?dest-id=240976) 18:51~19:51 부근. 소량 GPU 대여보다 대규모 학습 자원 확보가 어렵다는 경험과 인프라 확대로 공급이 쉬워질 전망을 함께 말했다. 37:40~38:25 부근의 토큰 사용량 제한 일화는 자기 회사에 관한 설명이다. 향후 에이전트 사용량은 가정이다.
- [F3] 💭 같은 음원 40:54~42:45 부근. 경쟁이 올 것으로 보면서 투자 제안에서 처음 작동하는 시제품, 대량 생산, 소프트웨어·계약까지 갖추고 클라우드에서 대량으로 빌려 쓰는 시점을 묻는다. 12~18개월씩이라는 일화와 속도 배수는 검증된 개발 평균이나 실제 성능 자료가 아니다. AI가 소프트웨어 작업을 앞당길 가능성도 언급한다. 마지막 협상력 문장은 진행자와의 화자 전환 대조 전 소처 개인의 발언으로 인용하지 않는다. 20VC 공식 회차 목록과 RSS에서 12월 12일까지 같은 인물의 후속 회차를 찾지 못했다.
- [F4] ✅ [아마존 re:Invent 현장 기록](https://www.aboutamazon.com/news/aws/aws-reinvent-2024-keynote-live-news-updates?p=trainium3-chips-designed-for-high-performance-needs-of-next-frontier-of-generative-ai-workloads) 2024년 12월 3일 11시 36분 ET(한국 4일 01시 36분). Trainium3를 공개하며 첫 인스턴스는 2025년 말에 가능할 것으로 예상했다. 이날 정식 제공된 앞 세대 Trn2와 구별한다.
- [F5] ✅ [AWS 정식 제공 공지](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-ec2-trn3-ultraservers/)와 [아마존 발표](https://www.aboutamazon.com/news/aws/trainium-3-ultraserver-faster-ai-training-lower-cost) 2025년 12월 2일 10시 59분 ET(아마존 게시, 한국 3일 00시 59분). Trainium3를 탑재한 EC2 Trn3 UltraServers의 정식 제공을 알렸다. 아마존은 당시 Bedrock이 이미 이 칩으로 실제 서비스를 운영 중이라고 밝혔다. [제품 사양](https://aws.amazon.com/ec2/instance-types/trn3/)의 성능 배수는 앞 세대 Trn2 대비이며 엔비디아와의 비교로 바꿀 수 없다.
- [F6] ✅ [앤트로픽 공지](https://www.anthropic.com/news/anthropic-amazon-compute) 2026년 4월 20일. 이미 100만 개 넘는 **Trainium2**로 클로드를 학습·서비스하고 **Trainium3**의 대규모 용량은 연내 도입을 예상한다고 했다. [아마존의 고객 사례](https://www.aboutamazon.com/news/aws/why-ai-startups-choose-amazon-trainium-chips) 6월 17일 08시 05분 ET(21시 05분 KST)는 Odyssey가 Trainium3로 모델을 돌린 사례다. 해당 날짜를 첫 사용일이나 반복 주문일로 쓰지 않는다.
- [F7] ✅ [아마존의 후속 발표](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip) 2026년 12월 1일 12시 45분 ET(한국 2일 02시 45분). 기존 Trainium3에 SRAM 칩을 더한 Trainium3SR은 제한적 프리뷰, Trainium4는 2027년 하반기 공급 계획이다. 두 제품 모두 2025년 정식 제공된 Trn3와 구분한다.
- [F8] ✅ [오픈AI의 세레브라스 협력 발표](https://openai.com/index/cerebras-partnership/) 2026년 1월 14일. 저지연 연산 용량 750MW를 2028년까지 단계적으로 추가할 계획이다. 모두 가동했거나 특정 매출이 발생했다는 증거가 아니다.
- [F9] ✅ [오픈AI](https://openai.com/index/introducing-gpt-5-3-codex-spark/)와 [세레브라스](https://www.cerebras.ai/blog/openai-codexspark)가 2월 12일 발표한 GPT-5.3-Codex-Spark는 세레브라스에서 구동한 코딩 모델로 ChatGPT Pro 고객이 쓸 수 있었던 연구 프리뷰다. 고객 제품에 경쟁사 칩이 들어간 사례이며 전량 납품의 증거는 아니다.
- [F10] ✅ [세레브라스](https://www.cerebras.ai/blog/accelerating-gpt-5-6-sol-ultrafast-with-openai)는 8월 13일 후속 서비스의 선별 고객 제공을 밝혔다. [오픈AI 개발자 문서](https://developers.openai.com/codex/models/)는 5.3 스파크가 9월 14일 종료됐다고 명시한다. 이를 현재 제공 중인 모델로 소개하거나 세레브라스와의 계약 종료로 해석하지 않는다.
- [F11] ✅ [Groq 시작 안내](https://console.groq.com/docs/quickstart)는 발급된 키로 모델을 호출하는 방법을 안내한다. [요청 한도](https://console.groq.com/docs/rate-limits)에는 분당 요청·토큰 수 등 조직 단위 제한이 있다. 문서 확인만 했으며 실제 사용료·지연시간·공급량을 테스트하지 않았다.
- [F12] ✅ Groq는 2025년 12월 24일 [엔비디아와 비독점 추론 기술 라이선스 계약](https://groq.com/newsroom/groq-and-nvidia-enter-non-exclusive-inference-technology-licensing-agreement-to-accelerate-ai-inference-at-global-scale), 2026년 8월 12일 [엔비디아 클라우드 파트너 참여](https://groq.com/newsroom/groq-becomes-an-nvidia-cloud-partner)를 발표했다. 12월 2일 [CEO 서한](https://groq.com/blog/letter-from-the-ceo-building-the-new-groq-as-the-fast-ai-cloud)은 엔비디아 시스템을 이용한 2027년 확장 계획을 담았다. API 사용을 엔비디아 대체 물량으로 환산하지 않는다.
- [F13] ✅ [네이버 증권 엔비디아 종가](https://api.stock.naver.com/stock/NVDA.O/price?pageSize=32) 2026년 11월 11일 173.73달러, 12월 4일 138.81달러, 10일 125.57달러, 11일 127.53달러. 각 16시 ET는 한국 다음 날 06시 KST다. 시장 배경 점검용이며 인터뷰와의 인과를 추정하지 않는다.

날짜만 있는 출처는 게시자가 표시한 달력 날짜를 유지했다. 미국·한국 시차로 하루가 바뀔 수 있으며 시각을 추정하지 않았다.

## 직접 계산

- F4·F5 미국 발표일로 2025-12-02 − 2024-12-03 = 364일. 제품 공개부터 정식 제공 공지 사이 달력상 차이다. 개발 기간도, 모든 고객이 기다린 기간도 아니다.
- F8·F9 2026-02-12 − 2026-01-14 = 29일. 제휴 발표부터 연구 프리뷰 공개까지다. 앞의 364일과 출발점·도착점이 달라 개발 속도를 비교하지 않는다.
- F13 미국 11일 종가 기준 (127.53 ÷ 비교 종가 − 1) × 100 → 전일 +1.56%, 1주 −8.13%, 1개월 −26.59%. 배당 제외 종가 변동이다.

## 해석

💬 **가설** [F3~F12] 새 칩이 고객에게 도달할 때도 동일한 작업을 더 낮은 총비용으로 처리하고 주문이 반복될 때 경쟁력이 매출로 이어질 가능성이 높아진다. 자체 유통망, 대형 고객과의 사전 개발, API 제공은 도입 장벽을 낮출 수 있다. 어느 쪽도 수익을 보장하지 않는다.

## 파급 경로

고객의 실제 도입이 늦어지면 비교할 기존 제품의 세대도 달라질 수 있다. 반대로 병목이 뚜렷한 작업에서 한 고객과 먼저 개발하면 모든 고객용 소프트웨어를 완성하기 전에도 제한된 범위에서 서비스를 시작할 수 있다. 한국 공급사 수주는 별도 계약으로 확인해야 한다.

## 틀리는 경우

- 양산과 소프트웨어 최적화가 병행되면 예상보다 빨리 쓰일 수 있다.
- 고객이 특정 작업에서 속도에 큰 가치를 두면 도입 초기 비용을 감수할 수 있다.
- 공급계약이 있어도 실제 이용률이 낮거나 도입이 연기되면 당장 매출이 발생하지 않을 수 있다.

## 신호

- 2026년 12월 1일 제한적 공개였던 Trainium3SR의 접근 대상이 실제 확대되는지 확인한다.
- 2027년 하반기 Trainium4 일정이 바뀌는지, 실제 사용 기업이 등장하는지 본다.
- 2028년까지 세레브라스의 750MW 계획 중 실제 가동분과 후속 주문이 확인되는지 본다.

## 주의할 점과 쓰지 않는 것

⚠️ 투자 제안 속 과장된 배수, 단계별 기간 합산 예측, 정식 제공일을 모든 고객의 첫 구매일로 보는 표현, 계약 총액을 매출로 보는 계산, 엔비디아의 경쟁사 전체 인수 단정, 칩 발표에 따른 국내 주가 전망은 쓰지 않는다. 발표자의 이해관계를 공개한다.

## 매체 프레임
| 출처 | 제목의 초점 | 강조한 점 | 확인되지 않는 부분 | 입장 |
|---|---|---|---|---|
| 20VC | 신생 칩 회사에 투자하기 어려운 이유 | 소처의 투자 경험 | 전체 업계 실패율 | 우려 |
| 아마존 뉴스룸 | 차기 칩의 성능과 계획 | 개발사 관점의 성능 | 경쟁 GPU 대비 동일 조건 총비용 | 낙관 |
| 오픈AI 제품 공지 | 실시간 코딩 모델 체험 | 고객용 제한 공개 | 전체 도입 용량 | 낙관 |
| Groq 개발 문서 | API 실행과 요청 한도 | 실제 접근 절차 | 서비스의 수익성 | 중립 |

기업 자체 발표는 해당 회사의 입장이다. 독립 매체의 실측 결과로 소개하지 않는다.

## 인사이트
| 누가 | 어디서 | 날짜 | 원문 | 입장 | 근거 | 주소 |
|---|---|---|---|---|---|---|
| 리처드 소처, Recursive Superintelligence CEO | 해외 20VC | 2026-12-05 | “It gets harder as you scale it” | 우려 | 대규모 자원 확보에 대한 경험, 음원 19분대 | https://www.thetwentyminutevc.com/richard-socher-2 |
| 리처드 소처, 같은 인터뷰 | 해외 20VC | 2026-12-05 | “I do think it will get easier” | 낙관 | 인프라 확대의 영향에 관한 전망 | https://www.thetwentyminutevc.com/richard-socher-2 |

위 영어 문구는 음원 자동 전사 대조용이다. 편집 전 화자와 각 단어를 원본에서 다시 확인한다.

## 영상 소스
| 누가 | 공식 채널 | 주소 | 쓸 문장 | 권리 | 상태 |
|---|---|---|---|---|---|
| 리처드 소처 | 20VC with Harry Stebbings | https://www.youtube.com/watch?v=YjTriVKrMnI | 칩 투자 제안에서 시제품·양산·소프트웨어·계약을 묻는 대목(영상 42:49~44:14)과 그 뒷부분(44:14~44:36), 연산 수요(17:39~20:30), 연산 vs 데이터(28:53~30:14), 토큰 지출·상한(39:08~39:50), 시기를 앞선 창업자(21:01~22:17) | broadcast · 제3자 저작물(공식 RSS 표기 "2015 The Twenty Minute VC") | ✅ 2026-12-12 PC 에서 영상 받음(720p) · 받아쓰기 대조 완료 · 장시간 재사용 허가는 별도 확인 못 함 — 이 저장소의 broadcast 원본 규칙(출처 표시, 구간만, 원본 파일은 Drive·git 제외)으로 사용 |

영상판 길이는 3,514.7초(58분 35초). 음원(공식 RSS) 대비 영상 시각은 약 +1분 55초(음원 40:54→영상 42:49). 아래 '발언 구간'은 모두 **영상 시각**이다.

## CEO 소식
| 인물 | 발표 | 발언 요지 | 출처 |
|---|---|---|---|
| 사친 굽타 Groq CEO | 2026-12-02 | 2027년 NVIDIA Groq 3 LPX 및 Vera Rubin 시스템 이용 확대 계획 | https://groq.com/blog/letter-from-the-ceo-building-the-new-groq-as-the-fast-ai-cloud |

## 발언 구간 (영상 시각 · 2026-12-12 PC 받아쓰기 faster-whisper small.en 전체 + medium.en 구간)
| 키 | 구간 | 길이 | 내용 | 맥락·화자 확인 |
|---|---|---|---|---|
| k_chip | 42:49.1~44:14.6 | 85.6초 | 칩 경쟁('100% 온다') → 투자 안 한 이유 → 제안 시간표(12~18개월×3) → '3~4년이면 엔비디아도 100배' | 진행자 질문(42:40~42:49) 직후 소처가 답. 44:14 에서 한 생각이 끝남 |
| k_capex | 44:14.1~44:36.5 | 22.4초 | 자본 지출이 큰 사업 · 성공한 곳도 있음('Groq 가 훌륭한 출구' — 받아쓰기는 'rock', 문맥상 Groq 로 읽음, 귀로 확정 못 함) · 하이퍼스케일러가 대안을 키움 | 같은 답의 뒷부분. 44:36 이후 '모두 자기 거 짓는다…' 문장은 받아쓰기가 이름을 못 잡아 제외. **44:36~44:51 '엔비디아에 대한 협상력 아니냐'는 진행자의 말**(화자 전환 확인: 소처 아님) |
| k_compute | 17:38.8~20:30.3 | 171.5초 | 연산은 규모가 클수록 구하기 어렵다 · 앞으로 몇 해 쉬워질 것 · 거품 걱정 · 과잉으로 지었다고 하기엔 멀었다 · 부자의 서비스가 AI 로 싸진다는 수요 논리 | 진행자 질문(17:32) 직후. 20:30 이후는 진행자가 이어받음 |
| k_data | 28:52.7~30:14.0 | 81.2초 | 데이터는 합성으로 늘릴 수 있고 연산은 싸게 많이 사지 못한다 | 마지막 낱말 받아쓰기가 'for VAG'(small: 'for the age') — 'cheap'으로 읽음, 귀로 확정 못 함 |
| k_tokens | 39:08.2~39:50.3 | 42.1초 | 상한을 둘 수 없다 — 자기 회사(작은 팀, 에이전트 수>인원) 사례 | 진행자 예산 질문(38:59~39:08) 뒤. 일반화 금지 |
| k_early | 21:00.9~22:16.6 | 75.7초 | 시대를 앞선 창업자는 틀린 것과 같다 · 가치 창출 vs 포획 | **칩을 두고 한 말이 아님**(AI 서비스 투자 일반 원칙, 교육·자산관리 AI 가 좋은 투자냐는 질문에 대한 답) |
발언 합계 약 478초 · 광고(스폰서) 구간·진행자 발언은 제외.

## 대조 결과 (2026-12-12 PC)
- 같은 인물의 20VC 후속 회차: 공식 회차 목록에서 12/12 까지 없음(조사본 그대로). 더 새 자료가 이 영상이 최신.
- 20VC 회차 소개: "Recursive Superintelligence … $650M raised from GV, NVIDIA and AMD" ✅ 직접 확인. 회차 제목 "Why New Chip Companies are Uninvestable"·소개 줄 "Why I Won't Invest in Nvidia's Competitors" 는 **20VC 의 제목**이고 소처의 단정이 아님 — 본인 말은 "what I struggle with and why I haven't invested in any of those chip companies myself … it's just really, really hard", 예외도 인정("clearly it's worked for some").
- 아마존 12/1(ET) 발표문 직접 확인: Trainium3SR 'available today in limited preview, more capacity over the next few months' · Trainium4 'available in the second half of 2027' · 'Trainium powers the majority of traffic on Amazon Bedrock'(회사 주장) · Ergo 최대 초당 2,200 토큰 = '표준 속도의 약 5배' · Trainium4 = 'Trainium3 의 10배 연산' · **본문에 NVIDIA·GPU 언급 없음(텍스트 검색)**.
- AWS 2024.12.03 현장 기록: Trainium3 UltraServer 'Trn2 대비 4배', 'first instances expected late 2025' ✅. AWS 'What's New' 2025.12.02 정식 제공 ✅(조사본과 같음).
- 오픈AI–세레브라스 1/14: '750MW … online in multiple tranches through 2028' ✅. Codex-Spark 연구 프리뷰(2/12): 'while we work with Cerebras to ramp up datacenter capacity' ✅. (조사본의 9/14 종료·GPT-5.6 Sol 8/13 항목은 이번 대본에 쓰지 않음)
- Groq: 2025.12.24 엔비디아 비독점 라이선스(창업자 등 엔비디아 합류, Groq 는 독립 운영) ✅ · 2026.12.02 CEO 서한 'expand with NVIDIA Groq 3 LPX and Vera Rubin systems in 2027' ✅.
- 앤트로픽 2026.04.20: 'Trainium2 ~ Trainium4' 약속, 'scaled Trainium3 capacity expected later this year' ✅(대본에는 쓰지 않음).
