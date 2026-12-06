# 앤트로픽·오픈AI 공동 성명 — 팩트시트 (2026-12-07 PC 조사)

채널: market · ch-market-daily (이어 읽는 시장, 심층 원본형·문서형) · 일감: `inbox/deep-watch/done/20261206-0650-20261206-market-deep-pqc-joint-statement.json`
표시: ✅ 1차 출처(원문) 확인 / ⚠️ 보도·2차 인용만 확인 / 💭 이름 있는 사람의 판단(원문) / 💬 우리 해석·계산
시간대: 두 회사 성명 **미국 12/5 12:21 ET (17:21 UTC) = 한국 12/6 02:21 KST** · 정부 공동 성명·NSA 보도자료 **미국 12/2**(NSA 보도 17:09 UTC 보도) · 시세는 야후 파이낸스 일간 종가(코인은 UTC 날짜, 주식은 미국 정규장).

## 0. 원문 확인 (stop_if 판정)
- ✅ 두 회사 성명 원문 (https://www.anthropic.com/news/joint-statement-cryptography, 'Published Dec 5, 2026'): 속보 제목의 핵심 넷 **모두 원문에 있음** → 만든다.
  1. 따로 발견: "In recent months, while testing unreleased models, researchers at Anthropic and OpenAI separately found weaknesses in some of the cryptography that protects the internet. The weaknesses are in the underlying mathematics and have always existed."
  2. 즉각 위협 없음: "These findings do not affect NIST's post-quantum standards and they aren't an immediate threat to the public."
  3. 정부 통보: "We promptly reported these weaknesses to the US government … The government referred to these discoveries in its December 2 announcement."
  4. 2027 상반기: "Anthropic and OpenAI are aggressively bringing forward the migration of our own systems from several years out to the first half of 2027, with critical systems finishing migration earlier."
  - 그 밖: "We strongly support the government's call to speed up the move to post-quantum cryptography—the new standards rely on different math principles that do not share the same weaknesses. These weaknesses are also unrelated to Anthropic's recent papers on lattice cryptography." · "AI is advancing quickly, and American labs are not the only research labs." · "We have restricted access to these findings, tightened security around our most capable models, and are not publishing our methods or exact discovery timelines."
  - 클라우드 속보 따옴표 "strongly back accelerating the shift…" 는 **원문에 없음** — 원문은 "We strongly support the government's call to speed up the move to post-quantum cryptography". 제목 따옴표는 원문 "aren't an immediate threat" 의 번역 '당장 위협은 아니다'.
  - 성명에 **'quantum computer' 라는 말은 없음**(post-quantum 만) — 원문 전체 대조.
- ✅ 시세(야후 파이낸스 종가) — 돈이 움직였음 확인 → 시장 편 성립.
- ✅ 무엇이 깨졌는지: 성명·정부 모두 밝히지 않음. 에런슨의 추측("most likely affecting some subset of elliptic curve cryptography, RSA, and Diffie-Hellman")은 **쓰지 않음**(기준 6).

## 자료 지도 (날짜 순)
| 날짜 (미국/UTC) | 자료 | 무엇 | 의미 |
|---|---|---|---|
| 2024 | ✅ 바이낸스 공지·두 회사 성명 언급 | NIST 첫 양자 내성 암호 표준 | 새 자물쇠는 이미 있음 |
| 2026-06 | ✅ 정부 공동 성명 | 행정명령 14412 'Securing the Nation Against Advanced Cryptographic Attacks' | 배경(영상에선 뺌 — 숫자·이름 줄이기) |
| 12-01 | ✅ 클라우드플레어 블로그 'Post-quantum cryptography is still safe' (12/3 갱신) | 앤트로픽 격자 논문은 이론적, 배포된 암호 영향 없음 | 12/03 견본 편이 다룬 것 — 이번 편 아님 |
| 12-02 | ✅ 백악관 ONCD·NSA·CISA 공동 성명 (CISA 게시 https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities, 백악관 PDF) | "Recently, American SI companies have disclosed discoveries that impact the security of some cryptography currently in use." · "Our current assessment, in consultation with these technology companies, is that recent SI advances do not present an immediate and widespread threat to that cryptography" · "expeditiously upgrade our digital infrastructure" | 정부의 말(안심)+서두름 · 'SI'(Super Intelligence)는 정부 문서의 표현 — 영상은 '첨단 AI 회사들'로 옮김 |
| 12-02 | ⚠️ NSA 보도자료(nsa.gov 403 — Breaking Defense·The Quantum Insider·Valsorda 블로그가 같은 문구) | "NSA advises National Security Systems (NSS) owners, operators, and vendors to immediately accelerate the transition to post-quantum cryptography (PQC)." · "Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries…" · "This threat, alongside the existing concerns about quantum computing, presents a significant threat to cryptographic systems protecting sensitive information." · "Adversaries are already collecting encrypted information to decrypt once the capabilities become available." | 정부의 행동('즉시') — **전(轉) 근거: '양자컴퓨터 걱정과 나란히'** |
| 12-02 | ⚠️ Breaking Defense 본문 | 2027년부터 새 NSS 구매는 CNSA 2.0 준수(기존 일정) | 볼 날짜 2027.1.1 (보도) |
| 12-03 06:52 UTC | ✅ 매슈 프린스 X (https://x.com/eastdakota/status/2128381823898337691) | "The best advice right now is to follow the NSA guidelines and move to post-quantum cryptographic algorithms. We're not doomed, the researchers have been responsible and we have time before any potential techniques are released, but this is no longer a drill." | 💭 서두르는 쪽 |
| 12-03 11:05 UTC | ✅ 리처드 텅 X (https://x.com/_RichardTeng/status/2128445547086483691) | "Let's be clear: your crypto is safe. Today's quantum computers can't break Bitcoin or Ethereum. Quantum isn't an immediate threat to major networks, but preparing early is the right thing to do." | 💭 안심하는 쪽 — 콜드월렛·1천만 달러는 이 게시물에 없음 |
| 12-03 (미국 장) | ✅ 야후 파이낸스 종가 12.2→12.3 | 크라우드스트라이크 239.25→271.62(+13.5%) · 팰로앨토 404.58→461.91(+14.2%) · 지스케일러 264.94→302.75(+14.3%) · 클라우드플레어 329.98→373.65(+13.2%) · 포티넷 147.84→164.58(+11.3%) · 코인베이스 108.10→97.38(−9.9%) · 스트래티지 83.97→70.96(−15.5%) · 나스닥 종합 24,689.01→24,773.02(+0.3%) | 돈의 방향 |
| 12-04 10:30 ET | ✅(발췌) 샤피 골드와서 Fortune 기고 | "Slowing legitimate research does not prevent potential adversaries from making similar discoveries independently." | 성명이 인용 — 영상에선 성명 문장으로만 |
| 12-02~12-05 | ✅ 야후 파이낸스 BTC-USD 일간 종가(UTC) | 12.2 58,867.99 → 12.3 52,760.89 → 12.4 45,358.29 → 12.5 43,018.34 (12.2 대비 −26.9%) → 12.6 46,054.28 · 시간봉: 하락은 12.3 03~09 UTC 에 시작, 저점 12.5 12 UTC 부근 41,211 | 성명(12.5 17:21 UTC)보다 먼저 움직임 |
| 12-05 08:08 UTC | ✅ 바이낸스 공지(서명 'Binance Announcement/Team', https://www.binance.com/en/square/post/395537984563408, X @binance 같은 시각) | 아래 인용 | 거래소의 말과 행동 |
| 12-05 17:21 UTC | ✅ 두 회사 성명 | 위 0절 | 이 편의 출발점 |
| 12-05 | ✅(발췌) 스콧 에런슨 블로그 'BQP lives another day!' | 성명 인용 + 본인 추측 | 추측이라 쓰지 않음 |

바이낸스 공지 원문(12/5, Playwright 로 본문 받음):
- "As of today, there is no public evidence that a quantum computer can break the signature algorithms used by Bitcoin, Ethereum or other major networks. Today's quantum computers remain far from that capability. Users do not need to move their assets."
- "…which signature schemes blockchains will ultimately adopt is still being decided by each protocol's community."
- "Migrating wallets, signatures and key systems takes time."
- "At the same time, crypto infrastructure is largely open source, so upgrades can be subject to public review and, once validated, adopted across the ecosystem relatively quickly. This positions the industry well for an orderly migration."
- "With today's computing power, a private key cannot be derived from an on-chain public key, and assets on the platform remain secure. … Binance will make precautionary adjustments to its cold wallets, consolidating assets in batches into new addresses whose public keys have never appeared on-chain. This is also standard address management practice across the industry."
- "Once the adjustments are complete, we will update our Proof of Reserves…"
- "No action is required from users. … Binance will never ask you to send funds, share a recovery phrase or provide a private key, for any reason. Please be alert to scams that use "quantum upgrades" or "wallet migration" as a pretext."
- "Full quantum resistance for Bitcoin will depend on post-quantum signatures being introduced at the protocol level."
- "Post-Quantum Support Program with an initial commitment of no less than US$10 million" · "we will share our roadmap and milestones … including a first progress report."

## 매체 프레임
| 매체 | 국내/해외 | 제목·강조점 | 입장 | 빠진 것 |
|---|---|---|---|---|
| FinancialJuice 속보 | 해외 | "Binance co-CEO Richard Teng: your assets are secure…", "Bitcoin falls 13.8% to 41,399" | 중립·속보 | 콜드월렛 이전은 텅이 아니라 회사 공지(12/5) — 섞어 씀 |
| Axios (12/5, 본문 403) | 해외 | 'The world needs new encryption. Getting there won't be easy.' / 'The world is not ending: U.S., AI labs coordinate to quell encryption fears' (제목만) | 안심·전환 난이도 | 본문 미확인 — 쓰지 않음 |
| Breaking Defense (12/2) | 해외 | NSA '즉시' | 긴급 | 정부 공동 성명의 '위협 아님' |
| 💬 엮으면 | — | 모든 쪽이 '당장 아님 + 서두름' 두 마디 — 매체는 한쪽씩만 제목에 씀 | — | — |

## 인사이트
| 누가 (직함) | 국내/해외 | 입장 | 판단 (원문) | 근거 | 출처 |
|---|---|---|---|---|---|
| 앤트로픽·오픈AI (공동 성명) | 해외 | 안심 + 서두름 | "they aren't an immediate threat to the public" / "bringing forward … to the first half of 2027" | 정부와 상의, 방법 비공개 | 성명 원문 12/5 |
| 미국 정부 (ONCD·NSA·CISA) | 해외 | 안심 + 서두름 | "do not present an immediate and widespread threat" / NSA "immediately accelerate" | AI 회사들의 공개 | CISA 원문 · NSA 보도 인용 12/2 |
| 매슈 프린스 (클라우드플레어 CEO) | 해외 | 서두름 | "We're not doomed … but this is no longer a drill." | 방법 공개 전까지 시간 | X 원문 12/3 |
| 리처드 텅 (바이낸스 공동 CEO) | 해외 | 안심 | "your crypto is safe. Today's quantum computers can't break Bitcoin or Ethereum." | 양자컴퓨터 수준 | X 원문 12/3 |
| 바이낸스 (회사 공지) | 해외 | 안심 + 행동 | "Users do not need to move their assets" / 콜드월렛 새 주소 이전 | 공개키 노출 여부 | 공지 원문 12/5 |
- 반박(같은 대상 — '코인이 제때 바꿀 수 있나'): 💬 우리 가설 '코인은 혼자 빨리 못 바꾼다'(근거: 바이낸스 "still being decided by each protocol's community", "protocol level") ↔ 💭 바이낸스 "adopted across the ecosystem relatively quickly … orderly migration". 영상 #24 에 같은 판 같은 크기로.

## 주장 해부
| 주장 | 고리 | 받치는 사실 | 어긋나는 사실 | 판정 |
|---|---|---|---|---|
| A. '당장 위협 아님'(두 회사·정부·텅) | 오늘 이 약점으로 암호를 여는 사람 없음 → 대중 영향 없음 | 방법 비공개·접근 제한(성명), 정부와 상의한 평가 | 남은 시간 미공개("American labs are not the only research labs") | 💬 오늘에 대해선 성립, 내일은 모름 |
| B. '서두른다'(두 회사·NSA·프린스) | 바꾸는 데 몇 년 → 남은 시간 모름 → 지금 시작 | "from several years out", "takes time"(바이낸스), "already collecting"(NSA) | — | 💬 A 와 모순 아님(시계가 다름) |
| C. '코인은 안전'(텅·바이낸스) | 지금의 양자컴퓨터는 서명을 못 깸 → 안전 | 양자컴퓨터 성능(공지) | 성명은 양자컴퓨터를 말하지 않음, NSA 'alongside … quantum computing' | 💬 말은 맞지만 이번 질문의 답은 아님 — 비트코인 영향 여부는 미공개(판정 안 함) |
| D. 돈의 방향(우리 가설) | 서명 교체는 공동체 합의 → 혼자 빨리 못 바꿈 → 매도 / 보안사는 전환 일감 → 매수 | 12.3 시세, 바이낸스 'protocol level' | 바이낸스 'relatively quickly', 보안주는 하루 움직임(실적 미확인), 12.4 크라우드스트라이크 −1.6%·지스케일러 −1.9% | 💬 가설로만 |
- 갈리는 곳: 시계 ①(남은 시간)의 길이 — 아무도 공개하지 않음. 판가름: 방법 공개 시점(미정), 바이낸스 첫 진행 보고서(미정), 2027.1.1(NSS 구매, 보도), 2027 상반기(두 회사).

## 영상 소스
| 누가 | 공식 채널 | 주소 | 쓸 문장 | 권리 | 상태 |
|---|---|---|---|---|---|
| 앤트로픽·오픈AI | 회사 뉴스 페이지 (글) | 위 | 0절 문장 | 인용 | 원문 화면 확대(zoomshot) |
| 정부 | CISA 게시 | 위 | 2문장 | 공공 | 원문 화면 |
| NSA | nsa.gov (403, 우회 안 함) → Breaking Defense 인용 화면 | 위 | 3문장 | 인용(보도) | 원문 화면 — '보도 인용' 표시 |
| 프린스·텅 | X 본인 계정 (임베드 렌더) | 위 | 각 2구절 | 인용 | 원문 화면 |
| 바이낸스 | Binance Square 공식 공지 | 위 | 5구절 | 인용 | 원문 화면 — 12/7 재접속은 403(우회 안 함), 먼저 받은 화면 사용·상자 3개는 글자 픽셀로 잼 |
- 없음: 두 회사·NSA·바이낸스 관계자가 이 건을 말하는 **공식 영상** — 찾아본 곳: YouTube(회사·기관 공식 채널), CNBC 공식 채널, X 영상. 찾지 못함 → 장마다 `no_bite`, 첫 장면 `open_reason`.

## 핫 키워드
- 앤트로픽 오픈AI 공동 성명 · 비트코인 4만 달러 · 양자컴퓨터 비트코인 · NSA 양자 내성 암호 · 보안주 급등 · 바이낸스 콜드월렛

## 해석
1. 💬 '당장 아님'과 '서두름'은 다른 시계(오늘 열 수 있나 / 다 바꾸는 시간)에 대한 답 — 근거 0절 2·4, NSA·바이낸스 'takes time'.
2. 💬 네 곳 모두 같은 두 마디 — 근거 자료 지도 12-02·12-03·12-05.
3. 💬 안심의 말(양자컴퓨터)은 이번 질문(수학 안의 약점)의 답이 아님 — 근거: 성명에 'quantum computer' 없음, NSA 'alongside the existing concerns about quantum computing'. 비트코인 영향은 미공개 → 판정 안 함.
4. 💬 가설: 돈은 혼자 빨리 못 바꾸는 쪽 → 바꾸는 일을 맡는 쪽 — 근거 시세·바이낸스 'protocol level', 반대 근거 바이낸스 'relatively quickly'.
