# 젠슨 황 선서 ↔ 엔비디아 10-Q·8-K — 팩트시트 (2026-12-10 PC 조사)

채널: market · ch-market-daily (이어 읽는 시장, 심층 원본형) · 일감: `inbox/deep-watch/done/20261210-1042-20261210-market-deep-nvidia-10q-vs-oath.json` · 보류 편 `20261204-market-deep-huang-senate-oath` 의 확인된 자료(청문회 원본·받아쓰기)를 이어 받음
표시: ✅ 1차 출처(원본 영상·공시 원문을 직접 열어 확인) / ⚠️ 보도만 확인 / 💭 이름 있는 사람의 판단(원문) / 💬 우리 해석
시간대(§3-6): 청문회 **미국 12/3(목) 10:00 ET = 한국 12/4(금) 00:00 KST**. 10-Q 제출 **미국 2026-12-09**(EDGAR 목록 기준 접수일 12-09) = 한국 12-09 밤~12-10. 선서→10-Q = 미국 날짜로 엿새. 12b-25(지연 보고서) 제출 미국 12-04.
원인 종류: **보고서(공시 원문)** — 1차 출처는 EDGAR 접수번호 0001045810-26-000101 (10-Q), 0001045810-26-000100 (8-K).
원문 열람 기록: SEC 사이트가 이 PC 의 자동 요청(curl·python)을 403 으로 막아 우회하지 않고, 사용자 브라우저(ego-browser)로 같은 공개 문서를 열어 본문을 저장해 읽음(`04_assets/footage/_src/q3fy27.txt`·`q3fy27.htm`, git 밖). 8-K 는 문서 열람 도구로 전문 확인.

## 0. stop_if 판정 (DEEP_WATCH)
- 속보 제목과 원문 대조: 속보의 "공시 통제는 효과적이지 않았다" ✅ 원문 일치(Item 4). "준법 조치가 모든 전용을 막지 못할 수 있다" ✅ 위험 요인 원문(`may not prevent or detect all instances of diversion or other noncompliance`). "FY25 연차보고서 비의존"은 **정확히는 FY2026(2026-01-25 마감) 10-K 의 내부통제 평가·PwC 보고서** 비의존 + 2026.04·07 분기 보고서 Item 4 의 공시 통제 결론 비의존 — 속보의 '연차보고서'와 해당 연도가 다름 → 원문 문장으로 씀. "메가스피드 소환장 2025년 12월" ✅ (Legal Proceedings). → 맞댈 회사 문장 6개 이상, **만든다**.
- 속보와 뜻이 다른 곳: 통제 약점의 원인은 수출 행선지가 아니라 **관계 보고(Code of Conduct)·핫라인 보고 체계**. 영상은 이를 구분해 '두 물음은 다르다'로 씀.
- Axios '메가스피드 관련 연방 기소'(12/8): 제목만, 본문 미확인. 10-Q(12/9 제출)에는 기소 문장이 없음(검색어 indict·charged 없음) → **쓰지 않음**.

## 자료 지도 (날짜 순 — 자료마다 의미 한 줄)
| 날짜 | 자료 | 무엇 | 의미 |
|---|---|---|---|
| 2025-05 | ✅(청문회 발언, 워런·리케츠 인용) | 황 "no evidence of any chip diversion" | 그때의 단정 |
| 2025-06 | ✅ 청문회 발언 (황·리케츠) | 엔비디아가 메가스피드를 판매 금지. 리케츠 "Before the June of 2025, were you aware that Megaspeed was being suspected of ship diversion?" 황 "I believe so. … I believe that even to this day, we have no evidence." (gGH5KPjhCKo 164~182초) | 판매 금지 전 의심을 알았다고 본인이 답함 |
| 2025-12 | ✅ 10-Q Part II Item 1 | "in December 2025, the U.S. Attorney's Office for the Northern District of California served NVIDIA with a grand jury subpoena seeking information concerning Megaspeed and related entities and individuals. NVIDIA has produced documents and provided information to the government and is continuing to work cooperatively" | 소환장 날짜 — 황의 '증거 없다'와 같은 해 |
| 2026-08-26 | ✅ 10-Q (2Q FY27, 보류 편 조사) | 'Taiwan deliveries' 검토 문장 없음(원문 검색) | 대만 납품 검토는 새 문장 — 12/4 12b-25 와 12/9 10-Q 에서 처음 확인됨(⚠️ 12b-25 원문은 못 열었음, 검색 보도·10-Q 의 '12b-25 에서 이미 알림' 문장으로) |
| 2026-11-08 | ✅ 10-Q MD&A·Item 4 | 이사회가 황과 메가스피드 전직 임원의 관계에 대한 독립 조사 시작 | — |
| 2026-11-11 | ✅ 10-Q MD&A · ✅ 8-K 5.02 | 이사회가 "Mr. Huang's lack of candor with respect to the above relationships"를 고려해 사임 수리 · 8-K: "resigned on November 11, 2026 due to his violations of the Company's Code of Conduct and Conflict of Interest Policy" · 미확정 주식 약 1.89억 달러 반납 | 사임의 이유는 '관계에 대한 솔직하지 못함' |
| 2026-11-22 | ✅ 10-Q MD&A | 이사회가 황과 여러 차례 논의 후 "satisfied with respect to his candor and his ability to lead NVIDIA" 하여 복직. "the Board of Directors received, through outside legal counsel, assurances from senior White House staff, that the USG had no evidence that Mr. Huang had violated any laws and that the USG would not have any national security concerns if Mr. Huang was reinstated" | 복직의 근거 둘 — 증거 없다는 대상은 'Mr. Huang' 개인 |
| 2026-12-01·02 | ✅ 10-Q MD&A | 황·법률총괄이 하원 외교위·중국특위 비공개 면담 | — |
| 2026-12-03 | ✅ 청문회 폐회 발언·구두 표결 (보류 편 팩트시트 '자료 지도'·CNBC 12/3, AP d-jQsrSTNhY) | 러트닉 상무장관 청문회 2026-12-17 — 안 나오면 소환장 발부를 위원회가 의결 · 서면 질의 마감 12/10 정오 | 상무부 쪽 기록이 나올 자리 |
| 2026-12-03 | ✅ 상원 청문회 | 아래 '주장 해부' · 10-Q 는 "on December 10, 2026, Mr. Huang will be providing further testimony before the U.S. House Select Committee on Intelligence" 예고 | — |
| 2026-12-04 | ✅ 10-Q Item 4 ("as previously disclosed in our Form 12b-25, filed … on December 4, 2026") | 통제 약점을 지연 보고서(12b-25)로 이미 알림 · EDGAR 제출 목록 NT 10-Q 12-04 | 선서 다음 날 |
| 2026-12-09 | ✅ 10-Q (nvda-20261025.htm) · ✅ 8-K 5.02 (nvda-20261207.htm) | 아래 | — |

## 10-Q 원문에서 확인한 문장 (✅, 영상에 쓴 것)
1. Item 4: "…concluded that our disclosure controls and procedures … were not effective to provide reasonable assurance … due to the material weaknesses in our internal control over financial reporting, as previously disclosed in our Form 12b-25, filed with the SEC on December 4, 2026"
2. "We did not design and maintain an effective control environment as senior management failed to set an appropriate tone at the top." / "Senior management failed to report their relationships as required by our Code of Conduct and Conflict of Interest Policy."
3. "Controls over the evaluation and escalation of reports made through our Speak Up Hotline. In particular, the outcomes of prior reports involving the former executive officer were not escalated to the appropriate personnel, and our policy did not specify when such matters must be escalated…"
4. "These material weaknesses did not result in a misstatement of our previously issued historical consolidated financial statements or the Condensed Consolidated Financial Statements for the fiscal quarter ended October 25, 2026. However, these material weaknesses could result in a material misstatement …"
5. 비의존: 10-K(FY ended 2026-01-25) Item 9A 의 ICFR 결론 · "PricewaterhouseCoopers LLP's report included in such Form 10-K (insofar as it relates to the effectiveness of our internal control over financial reporting as of January 25, 2026) should no longer be relied upon" · 10-K Item 9A 및 2026.04.26·07.26 분기 Item 4 의 공시 통제 결론
6. 보완: 최고준법책임자 신설 등 · "the above actions may not be sufficient. Additional matters may come to light … we may identify additional control deficiencies or material weaknesses"
7. 위험 요인(수출 통제): "as we do not have physical control of our products after sale, we must also rely on the compliance programs of our customers and partners … our compliance measures and those of our customers and partners may not prevent or detect all instances of diversion or other noncompliance."
8. 수출 통제 준수(Note 10·위험 요인): "We continue to review certain Taiwan deliveries of controlled products involving one customer to ensure compliance with U.S. export rules and regulations. If we have violated applicable export control rules and regulations with respect to these deliveries, we will self-report and could be subject to fines and penalties. We believe potential fines and penalties related to this export control compliance matter are reasonably possible and could be material. We cannot estimate a reasonably possible loss or range of loss, given the early stage of this matter and uncertainties."
9. 조사 범위: "Government entities, including the SEC, the U.S. Departments of Justice and Commerce, and multiple state authorities, are investigating matters related to Megaspeed, or other former or current NVIDIA customers, export control compliance, Mr. Huang's relationships, decisions, and actions, our internal controls, our Board of Directors' decisions with regard to Mr. Huang and its oversight of NVIDIA, and/or our public disclosures."
10. 소송: Kistenmacher(11/9)·Lee(11/18) 증권 집단소송(메가스피드·황의 관계 관련 허위·누락 주장, 기간 2024-12-19~2026-11-12), 파생소송 Vanegas·Schnipper·Jennis(델라웨어 — 이사들이 황을 복직시킨 것을 문제 삼음)·Arrington·Sherrill — **영상에는 넣지 않음**(범위 밖, 한 문장만 필요하면 '소송이 이어지고 있다').
11. 지역 매출(참고, 영상에는 안 씀): 분기 매출 1,158.44억 달러, 중국(홍콩 포함) 110.50억, 기타(싱가포르·말레이시아 등) 16.00억; 호퍼 중국 매출 24억 달러; 11월 H200 중국 출하 중단 발표.

## 8-K (✅ 전문 확인, 5.02 만 — Item 4.02 없음)
기본급 연 1달러(복지 공제 후) · 2028 회계연도 끝까지 현금 성과급 불참 · 2028 회계연도 보상 결정(2027년 3월 예상)에서 새 주식 없음 · 사임 때 반납한 미확정 주식 약 1.89억 달러(2026-11-11 종가, 최대 성과 달성 가정) · 크레스 임시 CEO 현금 25만 달러 + RSU 2천만 달러(영상에 안 씀).
⚠️ 속보의 '8-K 에 FY25 연차보고서 비의존'은 8-K 에 없음 — 비의존은 10-Q Item 4.

## 매체 프레임
| 매체 | 국내/해외 | 제목·강조점 | 입장 | 빠진 것 |
|---|---|---|---|---|
| The Next Web·SCMP·Finimize (12/4~9) | 해외 | 10-Q 지연·'중대한 약점'·톤 앳 더 톱 | 우려 | 선서와의 관계 |
| FinancialJuice (속보) | 해외 | "공시 통제는 효과적이지 않았다" | 중립 | 약점의 원인(관계 보고) |
- 💬 엮으면 보이는 것: 시장은 '통제 실패'를 황·메가스피드의 수출 의혹과 한 덩어리로 읽지만, 10-Q 원문은 약점의 내용을 **관계 보고·핫라인 보고 체계**로 한정하고 재무제표 오류는 없다고 쓴다. 수출 쪽 위험은 따로 적혀 있다.

## 인사이트
| 누가 (직함) | 국내/해외 | 입장 | 판단 (원문) | 근거 | 출처 |
|---|---|---|---|---|---|
| 젠슨 황 (엔비디아 CEO, 선서 증언) | 해외 | 낙관 | "It is my belief that Nvidia has not sold restricted chips to any customer it believed was diverting or would divert chips to China." / "knowing the end users is a very complicated problem. We don't have a system that enables that to happen" | 현장 방문·판매 금지 목록 | C-SPAN tWgAXlvHMDQ 모두 진술 · 매코믹 공식 4yGWoBwBmqY |
| 엘리자베스 워런 (상원 은행위 간사) | 해외 | 우려 | 황이 거짓말을 해 왔다, 범죄면 기소돼야 / 반박 💭 황 "It was not a lie" | '증거 없다'→ 메가스피드 매입 46억 달러(인용) | 워런 공식 zGDoRuCPgt8 |
| 피트 리케츠 (상원의원) | 해외 | 우려 | "get the truth of this matter … who knew what when, and make sure that the people are held accountable" | 이사회 소환 제안 | 리케츠 공식 gGH5KPjhCKo 326~348초 |
| 엔비디아 이사회 (10-Q) | 해외 | 낙관(복직) | 황의 "prior lack of candor … did not extend to any other aspect of his performance as our Chief Executive Officer" | 논의 끝 만족 + 백악관 직원 보증 | 10-Q MD&A |
- 국내 이름 있는 사람의 판단·공시 뒤 이름 있는 분석가 반응·워런·리케츠의 10-Q 뒤 성명·PwC 의견: **찾지 못함 — 쓰지 않음**(검색에 10-Q 뒤 성명 없음).

## 주장 해부
### A. 황의 사슬 (선서)
1. 전제: 엔비디아는 직접 고객을 안다. 2. 그래서: 빼돌린다고 믿은 고객에겐 팔지 않았다. 3. 결론: 새는 곳은 그 뒤. 받침: 판매 금지(2025-06), 10-Q '직접 고객 본사 기준'. 어긋남: 황 자신 "최종 사용자를 아는 체계는 없다", 판매 금지 전 의심을 알았다고 믿는다, 소환장(2025-12).
### B. 장부의 사슬 (회사가 쓴 것)
1. 전제: 판매 후 제품을 통제하지 못한다. 2. 그래서: 준법 조치가 모든 빼돌림을 막거나 찾아내지 못할 수 있다. 3. 열린 칸: 대만 납품 한 건 검토(자진 신고 가능). 별개 줄기: 관계 보고·핫라인 통제 실패.
### 갈리는 고리
- 의원들이 겨눈 '믿음(수출)' vs 장부가 문제 삼은 '관계 보고·통제'. 수출 쪽 한계 서술은 선서와 장부가 같음.
### 무엇이 나오면 누가 맞나 (날짜)
- 12/10 하원 정보위 증언(10-Q 예고) · 12/17 러트닉 청문회 · 이사회 독립 조사 결과(날짜 미정) · 대만 납품 건 결과(날짜 미정).

## 영상 소스
| 누가 | 채널 (공식) | 영상 제목 | 날짜 | 주소 | 쓸 문장 (원문) | 권리 | 상태 |
|---|---|---|---|---|---|---|---|
| 젠슨 황(모두 진술) | C-SPAN 공식 채널 | Nvidia CEO Jensen Huang Full Opening Statement | 2026-12-03 | https://www.youtube.com/watch?v=tWgAXlvHMDQ | "It is my belief that Nvidia has not sold restricted chips…" | broadcast ≤20초 | 받음(보류 편) |
| 데이브 매코믹 ↔ 황 | 매코믹 의원 공식 | Senator McCormick Questions Nvidia CEO Jensen Huang… | 2026-12-03 | https://www.youtube.com/watch?v=4yGWoBwBmqY | "We don't have a system…" · "I still have great confidence…" | official | 받음(보류 편) |
| 엘리자베스 워런 ↔ 황 | 워런 의원 공식 | Warren Questions NVIDIA CEO Jensen Huang | 2026-12-03 | https://www.youtube.com/watch?v=zGDoRuCPgt8 | "It was not a lie" | official | 받음(보류 편) |
| 피트 리케츠 ↔ 황 | 리케츠 의원 공식 | Ricketts Presses Jensen Huang During Senate Banking Hearing | 2026-12-03 | https://www.youtube.com/watch?v=gGH5KPjhCKo | "I believe so" (164~182초) · "who knew what when" (326~348초) | official | 받음(보류 편) |
- 10-Q 뒤 이름 있는 사람의 새 영상 발언: 찾지 못함 — 쓰지 않음. 12/10 하원 정보위 증언은 영상 제작 시점에 아직 원본 없음.

## 직접 계산
- 선서→10-Q: 12/3 → 12/9 = 6일(미국 날짜). 황의 '증거 없다'(2025-05) → 대배심 소환장(2025-12) = 같은 해 안.
- 분기 매출 중 중국(홍콩 포함) 110.50 ÷ 1,158.44 = 9.5% (영상에 안 씀).

## 틀리는 경우
- 독립 조사가 황의 위법 없음으로 끝나고 대만 납품 건이 위반이 아니면 — 우리 '위험은 줄었다고 말할 근거 없음'이 빨리 낡음.
- 대배심·SEC 조사가 회사·다른 임원으로 번지면 — 위험이 우리 정리보다 큼.

## 신호
- 하원 정보위 증언(미국 12/10) · 러트닉 청문회(미국 12/17) · 독립 조사 결과 · 대만 납품 건의 자진 신고 여부 · 정정·재발행될 통제 평가.

## 해석
- 💬 장부는 선서를 맞다고도 거짓이라고도 쓰지 않는다 — 10-Q 에 선서한 문장(believed)에 대한 판단이 없음 (근거: 위 1~9).
- 💬 수출 쪽에서 선서('체계는 없다')와 장부('준법 조치가 모든 빼돌림을 못 막을 수 있다')는 같은 한계를 말한다 (근거 7).
- 💬 장부가 스스로 문제 삼은 것은 관계 보고와 핫라인 보고 체계로, 의원들이 물은 '믿음'과 다른 물음이다 (근거 2·3·4).
- 💬 복직은 이사회의 결정이고 조사는 정부가 정한다 — 복직이 조사 위험을 줄였다는 근거는 장부에 없다 (근거 9 · MD&A 복직 문단).
- 💬 한국 투자자: 엔비디아를 직접 든 계좌라면 '복귀 = 불확실성 끝'으로 읽기 전에 볼 날짜(12/10·12/17)와 다음 보고서의 조사 범위·통제 문구. HBM·하이닉스·삼성은 10-Q 에 공급 약정 숫자가 없어(검색: HBM·SK hynix·Samsung 없음) 잇지 않음(기준 6).

## 주의할 점
- 사생활(관계의 성격·상대) 추측 금지: 공시에 적힌 범위(관계의 존재, 보고 의무 위반 여부 조사 중)만. 핫라인 대상 임원의 개인 사정은 쓰지 않음. 위증·위반은 판정하지 않음. 10-Q 의 약점은 '재무제표 오류 없음'을 함께 적음.
- 12b-25 원문과 10-Q 뒤 이름 있는 사람 반응은 못 열어 확인하지 못함.

## 보강 (Opus 검수 반영)
- 메가스피드는 '직접 고객' — 워런 "Mega speed was one of your biggest customers"(zGDoRuCPgt8 415~425초, 보류 편 Fable 검수가 확인), 리케츠 "This was an official NVIDIA cloud partner"(gGH5KPjhCKo 102~107초).
- 이사회 독립 조사는 '황과 메가스피드 전직 임원의 관계'를 보고 수출 규정 위반 여부도 함께 본다(10-Q MD&A 원문). 핫라인 약점의 'former executive officer'는 별개(슈퍼마이크로 관련 전 부사장 건) — 영상에서 메가스피드와 묶지 않음.
