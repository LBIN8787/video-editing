# 젠슨 황 상원 청문회 선서 증언 — 팩트시트 (2026-12-04 PC 조사)

채널: market · ch-market-daily (이어 읽는 시장, 심층 원본형) · 일감: `inbox/deep-watch/done/20261204-0655-20261204-market-deep-huang-senate-oath.json`
표시: ✅ 1차 출처(원본 영상·공시 원문) 확인 / ⚠️ 보도만 확인 / 💭 이름 있는 사람의 판단(원문) / 💬 우리 해석·계산
시간대(§3-6): 청문회 **미국 12/3(목) 10:00 ET = 한국 12/4(금) 00:00 KST**, 약 3시간 10분. 엔비디아 3분기(8~10월) 10-Q 기한 **미국 12/4** (분기 말 10/25 + 40일).

## 0. 원본 확인 (stop_if 판정)
- ✅ 청문회 전체 영상: AP 공식 채널 "Jensen Huang hearing LIVE: Nvidia CEO testifies before Senate (FULL)" https://www.youtube.com/watch?v=d-jQsrSTNhY (자동 자막 받아쓰기로 문장·초 확인, 색인 `E:\ytflow-local\tmp\huang\qa_index.md` — git 밖)
- ✅ 황이 전용(diversion) 질문에 직접 답한 구간 있음 → **만든다**. 속보 제목의 문장은 실제와 다름 — 실제 문장으로 바꿈:
  - 모두 진술 [AP 16:18]: "It is my belief that Nvidia has not sold restricted chips to any customer it **believed** was diverting or would divert chips to China. Diversion is not acceptable and will not be tolerated."
  - 매코믹 질의 [AP 2:53:23~2:54:30]: "I still have great confidence that Nvidia chips are not being diverted. And the reason for that is because we know our customers and we don't sell to customers who divert or would divert."
  - 같은 질의 [AP 2:56:38]: "knowing the endusers is a very complicated problem. **We don't have a system that enables that to happen.**"

## 자료 지도 (날짜 순 — 자료마다 의미 한 줄)
| 날짜 (미국) | 자료 | 무엇 | 의미 |
|---|---|---|---|
| 2023-01 회계연도 말 | ✅ 엔비디아 10-K (2025-02-26 제출, 3개년) | 싱가포르 청구 매출 22.88억 달러(FY23) → 68.31억(FY24) → 236.84억(FY25) | 2년 새 약 10배 — 매코믹 "2 billion to 23 billion" 과 같은 숫자 |
| FY25 | ✅ 같은 10-K 각주 | "Singapore represented 18% … Customers use Singapore to centralize invoicing while our products are almost always shipped elsewhere. Shipments to Singapore were less than 2% of fiscal year 2025 total revenue." | 장부의 '싱가포르'는 청구서 주소이지 칩의 행선지가 아님 — 회사 스스로 적음 |
| 2024 | ✅(청문회 발언) 코르테스 마스토·리케츠 | 상무부가 2024년 메가스피드 조사 시작 | 황 "조사를 안 것은 2024년 언젠가" [AP 48:56] |
| 2025-05 | ✅(청문회 발언) 라운즈(추정) | 상무부 조사관이 엔비디아에 메가스피드 직·간접 판매 기록 요청 | — |
| 2025-05 | ✅(청문회 발언) 워런·리케츠 인용 | 황 "there's no evidence of any chip diversion" | 그때의 단정 |
| 2025-06 | ✅(청문회 발언) | 엔비디아가 메가스피드를 판매 금지 목록(no-sell)에 | 황: "데이터센터에 사람을 보냈는데 한 곳에서 상자를 열어 보지 못하게 했다" [AP 52:51] |
| 2025-08-27 | ✅ 10-Q (2분기 FY26) | 싱가포르 청구 101.56억 달러 = 분기 매출의 22% · "Over 99% of controlled Data Center compute revenue billed to Singapore was for orders from U.S.-based customers" | 회사 설명: 통제 대상 칩의 싱가포르 청구는 미국 고객 주문 |
| 2025-11-19 | ✅ 10-Q (3분기 FY26) | 지역 매출을 '청구지' → '직접 고객 본사 위치'로 바꿈, 이전 기간도 고쳐 씀 → **싱가포르 줄이 사라짐** | 올소브룩스 "가장 큰 시장 하나를 갑자기 안 알림" / 황 "투자자에게 더 나은 공시" |
| 2025-11 | ⚠️ 블룸버그 인터뷰(워런·리드 인용) | 황 "chased down every single concern" · "found no chip diversion" | — |
| (워런: '두 달 전') | ✅(워런 공식 영상 zGDoRuCPgt8 425~460초) | 워런 "just two months ago, you insisted in a Bloomberg interview that there was no evidence of chip smuggling … you counted every one" | #10 소개 문장의 근거 — 날짜는 워런의 말 그대로('두 달 전') |
| 2026-03 | ✅(청문회 발언, 코르테스 마스토) | 법무부, 엔비디아 기술을 중국으로 빼돌린 혐의로 3명 기소 | 회사 밖 경로의 누수는 이미 기소된 사실 |
| 2026-08-26 | ✅ 10-Q (2분기 FY27) | 본사 기준 지역 매출(미국 600.7억·대만 269.9억·중국 78.8억 달러) + "The end customer and shipping location may be different from our direct customers' headquarters location." · 위험 요인 "If we were ever found to have violated export control laws … **even if the violation occurred without our knowledge**, we may be subject to various penalties" — 같은 문장이 10-K(2025.02)·10-Q(2025.08·2025.11)에도 있음(원문 대조) | 회사가 투자자에게 쓴 문장: 처벌 위험은 '알았나'와 상관없다 |
| 2026-11-17 | ✅(청문회 발언, 라운즈) | 상무부·법무부 공동 성명 — 메가스피드 조사 경과 | — |
| 2026-11-17 | ⚠️ 보도(UBS 아키리 노트 인용, Digital Today·Longbridge) | 엔비디아 3분기 10-Q 를 실적과 같은 날 안 냄 — 황 관련 내부 조사로 위험 요인을 더할지 때문이라는 설명(회사 공식 확인 없음) | 판가름 문서 |
| 2026-11-23 | ✅(청문회에서 워런이 읽음) | 트럼프 글 "no reason to believe that Jensen's return … poses any risk to national security … the attorney general … does not possess evidence that he has engaged in any unlawful conduct" | 11/24 편의 '정부 고위층 의견' |
| 2026-12-01 | ⚠️ 로이터(The Standard 등 전재) | 메가스피드 내부 기록: 수출 통제 대상 엔비디아 하드웨어 관련 계약·거래 약 133억 달러, 110건 승인(2024~25) — 최종 사용자·중국 도착 여부·완료 여부는 기록에 없음, 로이터도 확인 못 함 | 크기는 크지만 '빼돌림'의 증거는 아님 — 영상에서는 한계와 함께 한 줄만 |
| 2026-12-01~02 | ⚠️ NPR 등 | 하원 비공개 면담(12/1), 법률총괄(12/2) — 녹취 미공개 | 청문회에서 의원들이 "House hearing transcripts" 인용 [AP 2:58:45] |
| 2026-12-03 | ✅ 상원 청문회 | 아래 '주장 해부' | — |
| 2026-12-04 | ✅ EDGAR 제출 목록(한국 12/4 10시 조회) | 3분기 10-Q 아직 없음 | 기한 미국 12/4, 늦으면 NT 10-Q 로 5일 연장 가능(규정) |
| 2026-12-10 | ✅(위원장 폐회 발언) | 서면 질의 마감 12/10 정오, 황은 30일 안에 서면 답 | — |
| 2026-12-17 | ✅(청문회 구두 표결) | 러트닉 상무장관 청문회 — 안 나오면 소환장 발부를 위원회가 의결 | 상무부 쪽 기록이 나올 자리 |

## 매체 프레임
| 매체 | 국내/해외 | 제목·강조점 | 입장 | 빠진 것 |
|---|---|---|---|---|
| YTN·뉴시스 (마감 시황) | 국내 | "젠슨 황 청문회에 뉴욕 증시 혼조… 엔비디아 -0.76%" | 중립 | 선서 내용·공시 |
| CNBC (takeaways) | 해외 | 황 "칩이 든 컴퓨터가 밀수되고 있다" 인정, CCO 신설 | 중립 | 싱가포르 공시 변경 |
| 블룸버그 TV | 해외 | 워런 "황은 기소돼야" | 우려 | 회사 장부 |
| NBC | 해외 | 리케츠 "신뢰가 없다" | 우려 | — |
| 엔비디아 성명(NBC·Al Jazeera 요약) | 해외 | 정부와 협력하겠다는 폭넓은 의지를 보인 청문회 | 낙관 | 행선지 자료 |
- 💬 엮으면 보이는 것: 청문회의 투자자 쪽 핵심은 사생활이 아니라 **'believe' 라는 한 단어와 회사 10-Q 의 'even if … without our knowledge' 의 거리** — 선서가 답한 것은 '알고 팔았나'이고, 장부·처벌 위험이 묻는 것은 '어디로 갔나'.

## 인사이트
| 누가 (직함) | 국내/해외 | 입장 | 판단 (원문) | 근거 | 출처 |
|---|---|---|---|---|---|
| 젠슨 황 (엔비디아 CEO, 선서 증언) | 해외 | 낙관 | "I still have great confidence that Nvidia chips are not being diverted … we know our customers and we don't sell to customers who divert or would divert" | 현장 방문·판매 금지 목록·10-Q '99% 미국 고객' | 매코믹 의원 공식 영상 4yGWoBwBmqY 67~100초 |
| 젠슨 황 (같은 질의) | 해외 | 중립 | "knowing the end users is a very complicated problem. We don't have a system that enables that to happen" | 공급망이 여러 단계 | 같은 영상 267~277초 |
| 엘리자베스 워런 (상원 은행위 간사) | 해외 | 우려 | 황이 미국인·투자자·규제 당국에 거짓말을 해 왔다, 범죄면 기소돼야 / 반박 💭 황 "It was not a lie" | 메가스피드 매입 46억 달러, '두 달 전 증거 없다' | 워런 공식 영상 zGDoRuCPgt8 |
| 데이브 매코믹 (상원의원) | 해외 | 우려 | "your confidence was way overstated" | 블룸버그 블랙웰 72개·검찰 서버 58대·싱가포르 2→23억 | 매코믹 공식 영상 |
| 앤절라 올소브룩스 (상원의원) | 해외 | 우려 | 싱가포르 22% 공시 중단은 "a lie, a damn lie, or … a coincidence" / 반박 💭 황 "better disclosure to investors … much of the destination … in America" | 10-Q 기준 변경(2025.11) | PBS IH5MEPCBOXY |
| 피트 리케츠 (상원의원) | 해외 | 우려 | 이사회 전원 소환장 제안 — 위원장 스콧 "반대하지 않는다, 시기는 검토" | 이사회 보고 내용 | 리케츠 공식 영상 gGH5KPjhCKo 75~92초 |
| 팀 스콧 (은행위원장) | 해외 | 중립 | 싱가포르·말레이시아·동남아 매출·출하 전체 회계 요구 → 황 "제공하겠다" | — | AP 전체 영상 24:16 |
- 코튼·뱅크스의 멜라녹스 '요구'·워런의 '기업 분할'은 녹취에서 못 찾음 → 쓰지 않음. 국내 이름 있는 사람의 판단은 찾지 못함(국내 보도는 시황 위주).

## 주장 해부
### A. 황의 사슬 (선서)
1. 전제: 엔비디아는 직접 고객을 안다(현장 방문·판매 금지 목록).
2. 그래서: 빼돌린다고 믿은 고객에겐 팔지 않았다.
3. 결론: 엔비디아가 빼돌린 것은 아니다 — 누수는 '고객의 고객의 고객'에서.
- 받침: 10-Q "싱가포르 청구 통제 칩의 99% 넘게 미국 고객 주문"(FY26 2분기) · 메가스피드를 2025-06 판매 금지(상무부보다 먼저 — 라운즈 "상무부는 약 18개월 안 올렸다").
- 어긋남: 황 자신 "최종 사용자를 아는 체계는 없다" · 법무부 2026-03 기소 3명 · NYT 블랙웰 서버 28대(앨리스 황 연관 회사) · 블룸버그 블랙웰 72개 상하이 · 메가스피드 매입 46억 달러 이상(블룸버그).
### B. 의원들의 사슬
1. 전제: 메가스피드 의심은 2024년부터 있었다(상무부 조사·2025-05 기록 요청).
2. 그래서: 2025-05·11 의 '빼돌림 없다' 단정은 근거 없이 너무 셌다.
3. 결론: 선서한 '믿음'도 믿기 어렵다 → 이사회 소환·동남아 매출 회계·허가 신청서 공개.
- 받침: 싱가포르 청구 2년 10배, 공시 방식 변경 시점(2025-11), 황 '모른다·기억 안 난다' 답 다수.
- 어긋남: 회사가 직접 빼돌렸다는 증거는 청문회에서 나오지 않음, 로이터 133억 기록도 최종 사용자 없음.
### 갈리는 고리
- '안다'의 범위 — 황의 선서는 **직접 고객에 대한 믿음**, 의원들과 10-Q 위험 요인은 **최종 행선지**. 회사가 10-Q 에 "알지 못한 채 일어난 위반도 처벌받을 수 있다"고 써 왔으므로, 선서는 '고의' 쪽 위험을 낮추지만 '장부' 쪽 위험은 그대로.
### 무엇이 나오면 누가 맞나 (날짜)
- 3분기 10-Q(기한 미국 12/4): 조사 관련 위험 요인·지역 매출 표·싱가포르 언급.
- 동남아 매출 회계 제출(스콧 요구, 날짜 미정) · 서면 답 30일 · 12/17 러트닉 청문회 · 하원 녹취 공개(미정).

## 영상 소스
| 누가 | 채널 (공식) | 영상 제목 | 날짜 | 주소 | 쓸 문장 (원문) | 권리 | 상태 |
|---|---|---|---|---|---|---|---|
| 젠슨 황(모두 진술) | AP 공식 채널(상원 청문회 생중계 전체) | Jensen Huang hearing LIVE … (FULL) | 2026-12-03 | https://www.youtube.com/watch?v=d-jQsrSTNhY | "It is my belief that Nvidia has not sold restricted chips…" | broadcast (의회 영상이지만 게시 채널이 AP — 애매하면 broadcast) | 받음 |
| 데이브 매코믹 ↔ 황 | Senator Dave McCormick 공식 | Senator McCormick Questions Nvidia CEO Jensen Huang… | 2026-12-03 | https://www.youtube.com/watch?v=4yGWoBwBmqY | "great confidence…" / "We don't have a system…" | official | 받음 |
| 엘리자베스 워런 ↔ 황 | Senator Elizabeth Warren 공식 | Warren Questions NVIDIA CEO Jensen Huang | 2026-12-03 | https://www.youtube.com/watch?v=zGDoRuCPgt8 | "How many chips…" / "It was not a lie" | official | 받음 |
| 피트 리케츠 ↔ 황 | Sen. Pete Ricketts 공식 | Ricketts Presses Jensen Huang During Senate Banking Hearing | 2026-12-03 | https://www.youtube.com/watch?v=gGH5KPjhCKo | 이사회 소환 · '상자를 열지 못하게 한 것은 최근에 알았다' | official | 받음 |
| 올소브룩스 ↔ 황 | AP 전체 영상 구간 (의원 공식 채널 못 찾음 — PBS·CNN-News18 는 방송사) | 위와 같음 | 2026-12-03 | 위 AP 2:34:47~ | "Singapore is a small city state…" | broadcast ≤20초 | 받음 |
| 크레이포(추정) ↔ 황 | AP 전체 영상 구간 | 위와 같음 | 2026-12-03 | 위 AP 41:04~ | "The leakages did not happen from Nvidia…customers customers customer" | broadcast ≤20초 | 받음 |
- 상원 은행위원회 공식 페이지(banking.senate.gov)는 접근 거부(403) — 우회하지 않음.

## 직접 계산
- 싱가포르 청구 2년 배수: 236.84 ÷ 22.88 = 10.4배 (10-K FY25 표) · 회사 전체 1,304.97 ÷ 269.74 = 4.8배 → 약 2.1배 빠름 (매코믹 '두 배 빠름'과 맞음)
- 행선지가 장부 밖인 금액(가설, 하한): 236.84 − 1,304.97 × 2% (26.1) = 210.7억 달러 이상 — 싱가포르 배송분을 모두 싱가포르 청구분으로 가장 넉넉히 잡아도
- 10-Q 기한: 분기 말 2026-10-25 + 40일 = 2026-12-04 (미국)

## 틀리는 경우
- 3분기 10-Q 가 지역·고객을 더 자세히 밝히고 '통제 칩 99% 미국 고객'이 다시 확인되면 — 의원 쪽 의심이 빨리 약해짐(우리 '반만 줄었다'가 과하게 비관)
- 하원 녹취·상무부 기록이 선서와 어긋나면 — 위험이 우리 정리보다 커짐
- 법무부·상무부가 엔비디아 자체를 겨누지 않는다는 공식 입장이 나오면 — '처벌의 기준' 쪽 위험이 우리 정리보다 작음

## 신호
- 엔비디아 3분기 10-Q — 미국 2026-12-04 기한(NT 10-Q 면 +5일), 위험 요인에 조사 문구·지역 표
- 스콧 위원장 요구 동남아 매출·출하 회계 — 날짜 미정
- 서면 질의 마감 2026-12-10 정오(미국) → 황 서면 답 30일 안
- 러트닉 상무장관 청문회 2026-12-17(미국) — 불출석이면 소환장

## 파급 경로
- 선서 증언 → (하원 녹취·상무부 기록·10-Q 와 대조) → 맞으면 고의 의심 축소 / 어긋나면 위증 문제 추가 → 엔비디아 조사 위험 → 엔비디아 주가(국내 서학개미 계좌). 한국 반도체는 청문회에서 언급 없어 잇지 않음.

## 주의할 점
- 사생활 진술은 쓰지 않음. 133억 달러는 로이터 보도(계약·보증금·대출 겹침, 최종 사용자 없음). 10-Q 늦은 이유는 보도(회사 확인 없음). 위증·위반은 판정하지 않음.

## 해석
- 💬 선서는 '고의로 팔았나'에 대한 위험(위증·고의 위반)을 본인 이름으로 짊어진 것이다. 앞으로 하원 녹취·상무부 기록·10-Q 가 그 말과 어긋나면 그 자체가 새 위험이 된다.
- 💬 그러나 투자자에게 남은 위험의 대부분은 '알았나'가 아니라 '어디로 갔나'에 걸려 있다 — 회사의 10-Q 문장 그대로. 그 답은 오늘의 말이 아니라 다음 장부(3분기 10-Q, 동남아 매출 회계)에서 나온다.
- 💬 한국 투자자: 엔비디아를 직접 든 계좌라면 볼 것은 주가의 하루 반응이 아니라 10-Q 의 위험 요인 문구와 지역 매출 표. SK하이닉스·삼성 HBM 은 청문회에서 언급되지 않아 잇지 않음(기준 6).
