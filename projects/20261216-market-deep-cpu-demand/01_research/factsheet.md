# CPU 편 근거표 · 2026년 12월 14일

## 판단의 단위

모든 비율은 CPU를 앞에 쓴다. 인텔 무대의 GPU 우선 표시는 발표자 표현대로 보존하고 해설에서 순서를 바꾼다. 에이전트 수, 코어 수, 특정 작업의 시간 비중, 랙 사양, 연간 출하량, 누적 설치 대수는 각기 다른 지표다.

|장면|근거 번호|확인한 내용과 반례|
|---|---|---|
|1–2|1|립부 탄이 학습 1대8과 에이전트·추론 1대4 또는 1대1 가능성을 비교했다. 상한이나 보급률로 해석하지 않는다.|
|3–5|5, 6, 14|NVIDIA GB300 NVL72의 서랍은 연산 트레이다. 18개에 Grace CPU 36개, GPU 72개다. AMD는 GPU 인프라 곁의 별도 CPU 랙에서 데이터 처리·도구 실행을 한다고 설명한다. 두 줄은 원래 장비와 추가 CPU 서버를 동시에 그린 그림이다. CPU 36개를 추가한 72대72는 산술 예시다. AMD의 10월 설계는 별도 제품이다.|
|6–7|15–17, 20|인텔의 하위 에이전트 사례와 메타의 독립 가상머신을 구분했다. 첫 6주 1천만 명 초과는 AMD가 발표한 활성화 인원이다. 동시 사용량과 물리 칩 수는 이 수치만으로 알 수 없다.|
|8–11|2, 5|리사 수가 든 항공권 예약을 가정으로 확장했다. 제주행 19시 이후 가상 요금 두 개. 5만 원 + 짐 2만 원 = 7만 원. 6만 원에 짐이 포함되면 1만 원을 절약한다. 손님 2배 × 손님당 후보 2배 = 비교 4배다. 가격·조건은 리사 수가 말한 실제 사례나 항공사 운임이 아니다.|
|12–14|13, 15, 20|인텔 시연 막대는 GPU 우세 약 7대1에서 CPU가 약간 우세한 상태로 바뀐다. 산식이나 장비 수는 특정할 수 없다. Raj 외 논문 v3의 명령 실행 비중은 첫 장비 BigCodeBench 25%, 둘째 장비에서 과제에 따라 최대 65%. CPU와 GPU가 모두 달라졌다. 검사 시간이 고정이고 모델 응답만 단축되면 전체 중 검사 비중이 커지는 건 별개 계산이다.|
|15–19|3–5, 8|기업 조율 업무에 6대1~8대1을 거론한 멜로의 4월 녹화 발언이다. 동시 조회의 대기 중 실행 자원을 공유할 수 있다. 독립적인 여덟 묶음이 다 도착했고 한 묶음 처리에 한 코어로 1초가 걸리며 분배 비용이 없는 예에서 마지막 결과는 순차 8초, 병렬 1초다. 총 8코어초로 같고 칩 하나가 여러 코어를 가질 수 있다. GPU에 이미 충분한 일이 있으면 CPU 추가 효과가 작아진다.|
|20–22|19|멜로의 고객 응대 시간 설명을 가상의 여행사로 옮겼다. 하루 추가 비용 10만 원 ÷ 추가 건당 회피비용 2천 원 = 50건. 60건은 +2만 원, 40건은 −2만 원이다. 별도 수익 항목이나 다른 비용은 고정했다.|
|23–25|9, 12|리사 수의 향후 4~5년 전망과 AMD 7월 자료의 2030년 약 2,200억 달러는 데이터센터 CPU 시장 전체의 금액이다. 판매 대수나 에이전트 전용 매출이 아니다.|
|26–27|21–23|서버 CPU 출하량 전년 동기 대비 +13.6%, +22%, 약 +23.4%. 3분기는 (813÷659−1)×100 = 23.37%. 전년 대비 증가율 상승 폭은 8.4%p에서 약 1.4%p로 좁아졌다. 직전 분기 대비 증가율은 2분기 8%, 3분기 (813÷783−1)×100 = 약 3.83%. 최근 한 분기 둔화를 장기 추세로 단정하기 어렵다.|
|28–29|10|인텔 3분기 10-Q 서버 제품 판매량 +10%, 평균 판매가격 +54%. 고가 제품 비중이 주된 가격 상승 원인이다. 가상 계산의 100개 × 100원에서 110개 × 154원으로 1만 원 → 1만 6940원, +69.4%. 가정한 가격과 수량으로 계산한 예시다.|
|30|24, 25|트렌드포스는 10월에 2026년 +31%, 2027년 +40% 초과로 이미 가속을 예상했다. 12월 인텔 CFO가 말한 수요 개선은 인텔이 연초 상정한 수준과 비교한 것이다. JPR의 분기별 인텔·AMD 자료는 Arm 포함 연간 업계 전망과 기간·제품 범위가 달라 초과 달성 여부를 확정할 수 없다.|
|31–32|3–5, 24–25|AMD는 일부 환경에서 CPU 쪽이 더 높다고 설명했다. 두 종류가 동반 두 배가 되면 2대2다. GPU가 2개가 되었을 때 8대1에 이르려면 CPU 16개가 필요하다. 8대1의 실제 보급 속도를 판단하려면 같은 범위에서 두 칩의 설치 추이와 그 범위를 예측한 전망이 필요하다.|

## 원음 인용 위치

기존 검토본의 원음 및 번역은 아래 7개 구간에서 그대로 보존했다. 원자료의 인용 위치와 대본의 편집 위치를 구분한다. 재배포 권리 판정은 별도다.

- S1 [립부 탄 · 2026.06.18 · No Priors](https://www.youtube.com/watch?v=asCgCv2XB4s) 330.82–368.12초
- S6 [케보크 케치치안 · 2026.06 · Intel COMPUTEX](https://www.youtube.com/watch?v=7HvrdXjdlU8) 2046.11–2081.65초
- S9 [리사 수 · 2026.11.18 · iConnections TomorrowX](https://www.youtube.com/watch?v=MtFNcfB4JEU) 1092.52–1126.29초
- S12 [존 · 2026.06 · Intel COMPUTEX](https://www.youtube.com/watch?v=7HvrdXjdlU8) 2086.39–2152.51초
- S16 [루카스 멜로 · 2026.04 녹화 · The Forecast by Nutanix](https://www.youtube.com/watch?v=2LN2jEBIy7o) 70.82–103.82초
- S21 [루카스 멜로 · 2026.04 녹화 · The Forecast by Nutanix](https://www.youtube.com/watch?v=2LN2jEBIy7o) 175.21–220.55초
- S24 [리사 수 · 2026.11.18 · iConnections TomorrowX](https://www.youtube.com/watch?v=MtFNcfB4JEU) 1133.32–1166.72초

## 참고 자료

7, 11, 18번은 기존 자료 번호 보존용 배경 출처다. 이번 내레이션의 수치 근거는 위 표의 자료를 사용했다.

1. [2026.06.18 · No Priors 05:30.82–06:08.12](https://www.youtube.com/watch?v=asCgCv2XB4s&t=330s) · 인텔 CEO 립부 탄. 학습에서 CPU 한 개에 GPU 여덟 개였고, 에이전트와 추론에서는 한 개에 네 개, 어쩌면 한 개까지 본다는 판단.
2. [2026.11.18 · iConnections TomorrowX 18:12.52–18:46.29](https://www.youtube.com/watch?v=MtFNcfB4JEU&t=1092s) · AMD CEO 리사 수. 챗봇에 질문하던 단계에서 항공권 예약이나 소프트웨어 오류 찾기를 통째로 맡기는 단계로 변한 이유.
3. [2026.04 녹화 · The Forecast by Nutanix 01:10.82–01:43.82](https://www.youtube.com/watch?v=2LN2jEBIy7o&t=70s) · 인텔 클라우드 솔루션 설계자 루카스 멜로. 기업에서 작업 조율에 시간이 많이 걸리면 GPU 하나에 CPU 여섯~여덟 개까지 거론할 수 있다고 설명.
4. [2026.11.16 기사 · 4월 시카고 .NEXT 녹화](https://www.nutanix.com/theforecastbynutanix/videos/agentic-ai-rebalances-cpu-to-gpu-ratio) · 제작사 설명과 인터뷰 전사에서 화자, 촬영 시점, 업무 범위와 발언 방향 대조.
5. [2026.05.07 · AMD 기술 설명](https://www.amd.com/en/blogs/2026/agentic-ai-changes-the-cpu-gpu-equation.html) · 대화형 서비스의 CPU 대 GPU 1대4~8과, CPU 전용 서버가 GPU 서버와 함께 일하는 에이전트 시스템에서의 1대1 접근 또는 CPU 우세 가능성을 비교.
6. [NVIDIA GB300 NVL72 · 한 랙](https://docs.nvidia.com/reference-architectures/nvl72-ai-factory/overview) · Grace CPU 소켓 36개와 Blackwell Ultra GPU 72개. 랙 안 CPU 대 GPU 구성은 1대2.
7. [OpenAI Codex cloud · 작업 환경](https://help.openai.com/en/articles/20001545-using-codex-cloud) · 작업마다 격리한 환경에서 코드를 수정하고 명령을 실행할 수 있다. 물리 CPU 배분 대수는 별도 문제다.
8. [AWS Bedrock AgentCore Runtime · 요금 기준](https://aws.amazon.com/bedrock/agentcore/pricing/) · 모델 응답·API 호출 등 입출력 대기 중에는 활성 CPU 사용료가 발생하지 않는 예. 메모리 비용은 별도.
9. [2026.07 · AMD 발표 슬라이드 8](https://newsroom.amd.com/documents/2026/07/2a710b7d-c107-4639-8855-fa9366f83967.pdf#page=8) · AMD가 추정한 데이터센터 CPU 잠재시장. 2025년 약 260억 달러, 2030년 약 2,200억 달러.
10. [인텔 2026년 3분기 10-Q · 9월 26일 종료 · MD&A p.33](https://www.sec.gov/Archives/edgar/data/50863/000005086326000191/intc-20260926.htm) · 전년 동기 대비 서버 제품 판매량 10% 증가, 평균판매가격 54% 상승, 서버 제품 매출은 25억 달러 증가. 가격 상승의 주원인은 고가 제품 비중 확대.
11. [AMD 2026년 3분기 · 11월 3일 발표](https://ir.amd.com/news-events/press-releases/detail/1303/amd-reports-third-quarter-2026-financial-results) · 데이터센터 부문 매출 85억 달러로 전년 동기 대비 97% 증가. EPYC CPU와 Instinct MI450 GPU가 함께 기여.
12. [2026.11.18 · iConnections TomorrowX 18:53.32–19:26.72](https://www.youtube.com/watch?v=MtFNcfB4JEU&t=1133s) · 리사 수는 향후 4~5년에 CPU 시장이 2,200억 달러까지 확대될 것으로 예상하며 일을 조율할 CPU 필요성을 근거로 제시.
13. [Ritik Raj 외 · arXiv v3 · 2026.04.16 · 표 1 및 그림 2(d)](https://arxiv.org/html/2511.00739v3#S3.SS2.SSS1) · Mini-SWE-Agent 코딩 실험. 1번 시스템에서 명령 실행 시간 비중은 APPS 38%, BigCodeBench 25%. 2번 시스템에서는 최대 65%. CPU와 GPU가 함께 바뀌며 총 소요 시간 중 비중을 측정했다.
14. [AMD 출시 자료 · 2026.10.12](https://newsroom.amd.com/news/open-rack-blueprint-scale-agentic-ai/) · Helion은 별도 모델 추론 인프라를 쓰는 CPU 전용 랙과 CPU 및 GPU를 통합한 구조를 모두 제시한다.
15. [Intel COMPUTEX 2026 공식 영상](https://www.youtube.com/watch?v=7HvrdXjdlU8&t=2046s) · 데이터센터 총괄 Kevork Kechichian이 동시에 일하는 하위 에이전트를 설명한다. 이어 존이 코드 생성과 실행 검사 시연을 비교한다.
16. [메타의 뮤즈 출시 발표 · 2026.09](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) · Muse Secure VM에서 뮤즈와 별개로 센티널이 동작한다. 전용 컴퓨터는 논리적으로 격리한 가상머신이다.
17. [AMD 2026년 3분기 실적발표문 1~2쪽 · 11월 3일](https://d1io3yog0oux5.cloudfront.net/_c6535fc3a678e68d3bb60c4bb4dc902e/amd/db/841/9247/webcast_transcript/AMD_Q3_2026_Earnings_Call.pdf#page=2) · 뮤즈와 닷츠를 예로 들어 가속기와 CPU 수요를 언급했다. 첫 6주 안에 뮤즈 에이전트를 활성화한 사람이 천만 명을 넘었다. 서버 사업의 클라우드 및 기업 매출 각각 전년 동기 대비 두 배 초과.
18. [Reuters 2026.04.20 · 모건스탠리 전망 전재](https://www.investing.com/news/stock-market-news/morgan-stanley-sees-agentic-ai-widening-chip-spending-beyond-graphics-processors-to-cpus-4622533) · 2030년 데이터센터 CPU 시장에 에이전트 AI가 더할 수 있는 규모를 325억~600억 달러로 추정했다.
19. [The Forecast by Nutanix · 2026.04 녹화](https://www.youtube.com/watch?v=2LN2jEBIy7o&t=175s) · 고객의 기존 장비 활용 질문과 멜로의 답변. 고객 지원 소요시간을 줄이는 등 사업의 문제를 정하고 서비스 목표와 기술을 검토한다.
20. [인텔 공식 시연의 전체 기조연설 전사 대조](https://stockanalysis.com/stocks/intc/transcripts/660772-computex-2026-keynote/) · 데이터센터 발표자에서 존으로 넘어가는 시연 도입부의 문맥을 교차 대조했다.
21. [JPR · 2026년 1분기 · 서버용 단락](https://www.jonpeddie.com/news/first-quarter-client-cpu-shipments-decreased-15-from-last-quarter-and-down-8-6-from-previous-year/) · 서버 CPU 출하 전년 동기 대비 +13.6%, 전 분기 대비 +3%. 제목의 클라이언트 제품과 구분한다.
22. [JPR · 2026년 2분기 · 서버용 단락](https://www.jonpeddie.com/news/second-quarter-client-cpu-shipments-increased-9-4-from-last-quarter-and-were-down-1-1-from-last-year/) · 서버 CPU 출하 전년 동기 대비 +22%, 전 분기 대비 +8%.
23. [JPR · 2026년 3분기 · Figure 2 아래 문단](https://www.jonpeddie.com/news/third-quarter-client-cpu-shipments-declined-3-4-sequentially-and-6-5-year-over-year/) · 서버 CPU 출하량 2025년 3분기 659만, 2026년 2분기 783만, 3분기 813만. 단위 점유율 인텔 65.9%와 AMD 34.1%.
24. [TrendForce · 2026.10.22 · 첫 세 문단](https://www.trendforce.com/presscenter/news/20261022-13279.html) · Arm 포함 서버 CPU 출하 2026년 +31%, 2027년 +40% 초과 전망. 주요 사업자가 계획하는 랙의 CPU 대 GPU 및 ASIC 비율은 1대8에서 1대2나 1대1로 바뀔 가능성을 제시.
25. [Intel CFO David Zinsner · 2026.12.09 · Barclays 24th Annual Global Technology Conference 첫 답변](https://stockanalysis.com/stocks/intc/transcripts/808396-barclays-24th-annual-global-technology-conference/) · 2026년 연초 보던 CPU 수요 상황이 해가 갈수록 더 좋아졌다는 회사 측 설명. 공급 확보의 어려움도 언급했다. 전 업계 출하량 실적을 뜻하지 않는다.
