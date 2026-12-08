# 팩트시트 — AI 컴퓨트의 병목은 어디로 옮겨 가나 (칩 → 메모리 → 전력·랙 → 모델)

작성 2026-12-06 (KST). 표시: ✅확인(원문 직접) ⚠️재확인 필요 💬해석 💭인사이트.
원문은 dwarkesh.com 대본 페이지를 통째로 받아 대조했습니다(대본엔 장 시작 시각만 있음 — 초 단위 구간은 PC 받아쓰기로 정함).

## 0. 원본 (드와케시 팟캐스트, 2026)

| id | 편 | 공개(현지 ET) | KST | YouTube | 주소 |
|---|---|---|---|---|---|
| dp_a | Dylan Patel — Deep dive on the 3 big bottlenecks to scaling AI compute | 2026-03-13 | 2026-03-13~14 | mDG_Hx3BSUE | https://www.dwarkesh.com/p/dylan-patel |
| dp_b | Dylan Patel — Anthropic & OpenAI will have most of the world's compute by 2028 | 2026-08-25 | 2026-08-25~26 | aV26V1UvkJw | https://www.dwarkesh.com/p/dylan-patel-3 |
| intel | What will computer chips look like in 2045? (인텔 공장 견학) | 2026-10-22 | 2026-10-22~23 | frYSOKvNiiE | https://www.dwarkesh.com/p/intel-tour |
| jensen | Jensen Huang — TPU competition, … Nvidia's supply chain moat | 2026-04-15 | 2026-04-15~16 | Hrbq66XqtCo | https://www.dwarkesh.com/p/jensen-huang |
| elon | Elon Musk — In 36 months, the cheapest place to put AI will be space | 2026-02-05 | 2026-02-05~06 | BYXbuik3dgA | https://www.dwarkesh.com/p/elon-musk |
| essay | Why compute might get 10x+ more expensive (드와케시 파텔 글) | 2026-07-29 | 2026-07-29~30 | (영상 낭독판 08-03, ID 미확인) | https://www.dwarkesh.com/p/why-compute-might-get-10x-more-expensive |

사람: 딜런 파텔 = 세미애널리시스(SemiAnalysis, 반도체 조사 회사) CEO. 푸시카 라나데(Pushkar Ranade) = 인텔 CTO(대본: "who is the CTO of Intel"). 크리스 오스(Chris Auth) = 인텔에서 양산 중인 공정 개발 총괄(대본 표현, 공식 직함 없음). 타일러 오스본(Tyler Osborn) = 인텔 첨단 패키징 기술개발 그룹 디렉터.

## 1. 사실 (원문 확인)

### 병목이 옮겨 다닌다
1. ✅ 드와케시: "A couple years ago it was CoWoS. Last year it was power." (dp_a 00:34:34 장, 질문)
2. ✅ 젠슨 황: 한 부품이 너무 뒤처지면 "the industry swarms it" — CoWoS 는 2년간 "doubled, doubled, doubled" 해서 이제 얘기가 안 나온다. TSMC 는 CoWoS 를 로직과 같은 속도로 늘린다. (jensen, 첫 장)
3. ✅ 딜런: 가장 긴 리드타임은 전력·데이터센터가 아니라 반도체 공급망 — 공장 짓기 2~3년, 데이터센터 1년 미만(아마존 8개월). (dp_a 00:34:34)
4. ✅ 딜런: 이제 PC·스마트폰에서 AI 로 옮겨 올 여유가 없다 — 엔비디아가 TSMC·SK하이닉스의 최대 고객. (dp_a 00:34:34)

### 칩 공장 (로직·EUV)
5. ✅ 딜런: 2028~29년 병목은 공급망 맨 아래 칸 ASML. EUV 1대 3~4억 달러, 올해 약 70대 → 내년 80 → 2030년 100대 남짓. (dp_a 00:34:34) — ⚠️ ASML 공식 출하 대수와 대조 필요(§3)
6. ✅ 딜런: 1GW 에 3nm 웨이퍼 약 5만 5천 장 + DRAM 웨이퍼 약 17만 장, EUV 노광 약 200만 회 → EUV 장비 약 3.5대. 1GW ≈ 500억 달러, 장비 3.5대 ≈ 12억 달러. (dp_a 00:34:34) 💬 딜런의 추정치
7. ✅ 딜런: 지금 업계 EUV 약 250~300대 + 해마다 70·80…100 → 2030년 약 700대 → 전부 AI 에 써도 약 200GW 분. (dp_a)
8. ✅ 딜런: 칼 자이스(Zeiss)의 거울 — 장비 1대에 약 18장, 몰리브덴·루테늄 다층, 결함 하나·굽음 하나로 망가짐, "quite artisanal". 자이스 담당 인력 1천 명 미만(딜런 추정). (dp_a)
9. ✅ 인텔 CTO 라나데: 지금 세계 장비로 최첨단 웨이퍼 "Not 10X, but probably 2X" — 장비 회사와 그 협력사까지 다 늘려야. (intel 00:48:00)
10. ✅ 라나데: EUV 만이 아니라 "all equipment seeing tremendous supply shortage", 공정이 정해지면 그 장비·그 회사에 묶임. (intel 00:48:00)
11. ✅ 라나데: 오늘 장비를 대량 주문해도 약 18개월 → 2028년, 새 건물·공장까지면 10년대 말. (intel 00:53:14)
12. ✅ 딜런: 엔비디아는 TSMC 에 취소·반품 불가 주문을 구글·아마존보다 훨씬 먼저 넣었다; TSMC 는 구글에 "2026년은 5~10% 더, 진짜는 2027년" (딜런이 전한 말). (dp_a 00:24:52) 💬
13. ✅ 드와케시(내레이션): ASML 은 이 EUV 장비를 한 해 100대 미만 만든다; 일반 EUV 약 2억 달러, High-NA 는 약 2배. 라나데: High-NA 와 부속 장비 약 4억 달러. (intel)

### 메모리
14. ✅ 라나데: "the supply crunch is larger for memory today than it is for compute." (intel 00:53:14)
15. ✅ 딜런: 가속기 원가의 절반이 메모리; 메모리 값에 반영되기까지 1년, 공장 착공까지 3~6개월, 공장 2년 → 의미 있는 새 공장은 2027년 말~2028년; "There's nowhere to put the tools." (dp_a 01:16:01)
16. ✅ 드와케시: HBM 은 같은 웨이퍼 면적에서 일반 DRAM 보다 비트가 3~4배 적다. (dp_a 01:16:01)
17. ✅ 딜런: 빅테크 2026 설비투자의 약 30%(3분의 1)가 메모리. 소비자 기기가 메모리 수요의 절반 이상. 스마트폰 연 14억 → 11억 → 올해 8억, 내년 5~6억 대 가능(세미애널리시스 전망). (dp_a 01:16:01) 💬 전망
18. ✅ 딜런: 메모리 회사는 값을 아주 빨리, TSMC 는 아주 천천히 올린다; 기판(substrate) 회사도 빨리. (dp_b 00:25:40)

### 전력·데이터센터
19. ✅ 딜런: 데이터센터는 미국 전력망의 3~4%, 2028년 10%; 미국 전력망은 테라와트급; 공급망이 칩보다 "way simpler". 일론이 처음 한 '자가발전(behind-the-meter) 가스' 이후 방법이 폭발. 10년대 말 새 용량의 절반쯤이 자가발전. (dp_a 01:42:34)
20. ✅ 일론 머스크: "The turbines are sold out through 2030." 스페이스X·테슬라가 터빈 블레이드를 직접 만들어야 할 것. (elon 첫 장)
21. ✅ 딜런(반박): 그 블레이드가 2030년 넘어 밀린다는 말에 "There are so many other ways to make energy. Just be inefficient." (dp_a 01:42:34)
22. ✅ 딜런: 전기 기술자 임금 두세 배 더; "Labor is a big constraint." (dp_a)

### 모델·값
23. ✅ 드와케시(인텔 편 소개): AI 컴퓨트는 지난 10년간 해마다 약 3배.
24. ✅ 드와케시(글): 연구소 컴퓨트는 해마다 3배; 현물 컴퓨트 값이 2월 바닥보다 40%+ 올랐다; 공급은 탄력이 낮다(EUV 로 최소 2030년까지 막힘). (essay) 💬 본인 표현 'time-box 블로그' — 추정 섞임
25. ✅ 딜런: 올해 설비투자 1조 달러 남짓, 2028년 2조 달러 넘게. 앤트로픽·오픈AI 가 내년 컴퓨트의 40~50%. (dp_b 00:00:00) 💬 전망
26. ✅ 딜런: 컴퓨트 원가 MW 당 약 1,000만~1,500만 달러, 앤트로픽 매출은 MW 당 최고 5,000만 달러. (dp_b) 💬

### 같은 장비로 더 많이 (해법·미래)
27. ✅ 크리스 오스: 인텔은 뒷면 전력(backside power) 덕에 High-NA 를 한 번에 찍어 이득, TSMC 는 아니라 이중 노광. (intel 00:13:13)
28. ✅ 타일러 오스본: 칩 사이 연결 간격 15년 전 130~150µm → 지금 양산 25µm(Foveros) → 연구 10µm 미만 → 학회 논문 0.45µm. (intel 00:43:53)
29. ✅ 드와케시(내레이션): AI 에선 계산보다 칩 사이 데이터 이동이 작업 속도를 정하는 경우가 많다 — 칩을 가로세로 2배 키우면 면적은 4배, 가장자리는 2배. (intel 00:39:45)
30. ✅ 크리스 오스: 3D 로 쌓을 때 열이 "a limiter, and it will be a limiter … problems that we can go solve". (intel 00:19:20)
31. ✅ 라나데: 공장 건설비는 4~5년마다 2배, 노광은 그보다 빠르게. (intel 01:01:02)

## 2. 이 영상의 해석
- 💬 (1·2·3·9·11) 병목이 옮겨 다니는 규칙: 업계가 몰려들면 몇 년 안에 풀리는 것(CoWoS·데이터센터 건물)은 풀리고, 남는 것은 '만드는 데 몇 년 걸리는 기계' — 이 채널의 정리(가설).
- 💬 (5·20·21) 딜런과 머스크는 둘 다 2030년까지 막힌 '전문 기계'(EUV 장비 / 터빈)를 보지만, 갈리는 가정은 **대신할 길이 있나**: 전기는 비효율적으로라도 다른 길이 많다(딜런) vs 터빈이 매진(머스크).
- 💬 (18·24·26) 병목은 '없다'보다 '비싸다'로 나타난다 — 값을 가장 빨리 올리는 곳이 지금 가장 좁은 칸.

## 인사이트

| 누가 | 어디서 | 날짜(ET) | 원문 | 입장 | 근거 | 주소 |
|---|---|---|---|---|---|---|
| 딜런 파텔 (세미애널리시스 CEO) | 드와케시 팟캐스트 | 2026-03-13 | "It switches back from power and data centers as a major bottleneck to chips." | 마지막 병목 = 칩(2028~29 ASML) | 리드타임: 공장 2~3년 vs 데이터센터 1년 미만, EUV 연 70→100대 | https://www.dwarkesh.com/p/dylan-patel |
| 일론 머스크 (스페이스X·테슬라 CEO) | 드와케시 팟캐스트 | 2026-02-05 | "The turbines are sold out through 2030." | 병목 = 전기(터빈) | 터빈 매진, 직접 블레이드 제작 검토 | https://www.dwarkesh.com/p/elon-musk |
| 푸시카 라나데 (인텔 CTO) | 드와케시 팟캐스트 | 2026-10-22 | "Not 10X, but probably 2X, yes." / "the supply crunch is larger for memory today than it is for compute." | 장비가 상한, 지금은 메모리가 더 급함 | 장비 리드타임 18개월+공장 | https://www.dwarkesh.com/p/intel-tour |
| 젠슨 황 (엔비디아) | 드와케시 팟캐스트 | 2026-04-15 | "If one particular component is too far away, the industry swarms it." | 병목은 몰려들면 풀린다 | CoWoS 2년간 몇 배 | https://www.dwarkesh.com/p/jensen-huang |

## 영상 소스

| 누가 | 공식 채널 | 주소 | 쓸 문장(처음 몇 단어) | 권리 | 상태 |
|---|---|---|---|---|---|
| 딜런 파텔 | Dwarkesh Patel (YouTube) | https://youtu.be/mDG_Hx3BSUE | "The biggest bottleneck is compute. …" (00:34:34 장) | broadcast | 미확보 — PC clip-fetch |
| 딜런 파텔 | 〃 | 〃 | "To scale compute further, there are different bottlenecks …" (00:34:34 장) | broadcast | 미확보 |
| 딜런 파텔 | 〃 | 〃 | "It took so long for what was obvious …" (01:16:01 장) | broadcast | 미확보 |
| 딜런 파텔 | 〃 | 〃 | "Today, data centers are only 3-4% …" (01:42:34 장) | broadcast | 미확보 |
| 딜런 파텔 | 〃 | 〃 | "That's great. There are so many other ways to make energy." (01:42:34 장) | broadcast | 미확보 |
| 딜런 파텔 | 〃 | https://youtu.be/aV26V1UvkJw | "So with the value capture, I think there's a bullwhip effect here. …" (00:25:40 장) | broadcast | 미확보 |
| 일론 머스크 | 〃 | https://youtu.be/BYXbuik3dgA | "Again, try doing it and then you'll see. The turbines are sold out through 2030. …" (첫 장) | broadcast | 미확보 |
| 젠슨 황 | 〃 | https://youtu.be/Hrbq66XqtCo | "You want an industry where the instantaneous demand …" (첫 장) | broadcast | 미확보 |
| 푸시카 라나데 | 〃 | https://youtu.be/frYSOKvNiiE | "Are there enough tools in the world …" (00:48:00 장) | broadcast | 미확보 |
| 푸시카 라나데 | 〃 | 〃 | "Clearly, in hindsight, … supply crunch is larger for memory …" (00:53:14 장) | broadcast | 미확보 |
| 타일러 오스본 | 〃 | 〃 | "Historically, … 130-150 micrometer pitch …" (00:43:53 장) | broadcast | 미확보 |
| 크리스 오스 | 〃 | 〃 | "Thermals. There are three things …" (00:19:20 장) | broadcast | 미확보 |

발언 원문 전체(대본에서 그대로 옮김)는 `01_research/bites.md`.

## 3. 숫자 대조 (회사·기관 공식 자료)

32. ✅ ASML 2026년 2분기 발표(2026-07-15 ET = 07-15~16 KST, SEC 6-K): 푸케 CEO "we are planning to add 30% to our 2026 low NA EUV capacity of around 65 for 2027", 2028년 또 30% 검토. 3분기 발표(2026-10-14 ET): 2027·2028년 계획 공급이 고객 수요를 다 맞추지 못함, 2028년 30%를 넘는 증설 검토, 일부 고객은 2029·2030년 주문 희망. https://www.sec.gov/Archives/edgar/data/0000937966/000162828026048235/pressreleasefinancialresul.htm · https://www.sec.gov/Archives/edgar/data/0000937966/000162828026065813/pressreleasefinancialresul.htm — ⚠️ 3분기 문장은 원문 그대로 다시 대조(화면 확대용)
   - 💬 딜런(3월) '올해 약 70 → 내년 80' vs ASML '2026 약 65 → 2027 약 85' — 크기는 비슷, 딜런 숫자는 '추정'으로만.
   - ⚠️ 2025년 EUV 출하 48대(High-NA 4대 포함)는 보도 인용 — 영상에 쓰지 않음.
33. ⚠️ SK하이닉스 2026년 3분기 콜(2026-10-28 KST): "2029년까지 D램·HBM 물량 사실상 매진", 고객 14곳과 장기 계약. 출처 중앙일보 영문판 https://koreajoongangdaily.com/business/sk-hynix-says-dram-hbm-booked-through-2029-as-profit-soars-to-62b/12942008 — 회사 콜 녹취로 재확인 필요
   - ✅ HBM 점유율 2026년 2분기(Counterpoint, 2026-09-02): SK하이닉스 50% · 삼성 33% · 마이크론 18% — 영상엔 쓰지 않음(결론을 바꾸지 않음)
34. ⚠️ 엔비디아 루빈 울트라 NVL576(카이버 랙) 2027년 하반기, 랙당 최대 600kW (GTC 2025 발표, GTC 2026 보도 재인용). https://www.tomshardware.com/pc-components/gpus/nvidia-shows-off-rubin-ultra-with-600-000-watt-kyber-racks-and-infrastructure-coming-in-2027 — '소개됐다'로만
35. ⚠️ 지멘스 에너지 CFO: 가스터빈 납기 "three years or more" (utilitydive) · GE 베르노바 3분기(2026): 일부 납품 자리 2032년까지 판매, 연 20GW → 2028년 24GW (benzinga). https://www.utilitydive.com/news/elevated-demand-for-gas-turbines-could-persist-through-2035-siemens-energy/874839/ · https://www.benzinga.com/node/62663687 — 회사 원문 확인 필요
36. ⚠️ 사티아 나델라(마이크로소프트 CEO), BG2 팟캐스트(2025-10-31 공개 무렵): "…you may actually have a bunch of chips sitting in inventory that I can't plug in. In fact, that is my problem today. It's not a supply issue of chips; it's the fact that I don't have warm shells to plug into." (TechCrunch 2025-11-03 받아씀) https://www.youtube.com/watch?v=Gnl833wXRz0 — 원본 음성으로 낱말 대조 필요. 대본엔 내레이션 한 줄만.
37. ✅ LBNL(2026-06): 2030년 미국 데이터센터 전력 기준 시나리오 649TWh = 미국 전력의 11.8%(범위 9.5~15.3%). https://eta-publications.lbl.gov/publications/united-states-data-center-energy-2025 — 딜런 '2028년 10%'와 같은 방향
38. ✅ IEA(2026-04-16): 데이터센터 전력 2025년 +17%, 2030년까지 2배; 가스터빈·변압기와 첨단 칩 공급망 모두 빠듯. https://iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions — 💬 둘 다 병목이라는 중립 근거
39. ⚠️ TSMC 2026 설비투자 600~640억 달러로 상향(7월, 10월 유지) — 보도. 영상엔 쓰지 않음.
41. ⚠️ IDC 스마트폰 전망(2026-12-02): 2026년 약 10.9억 대(-14%), 메모리 부족이 주원인. https://www.idc.com/?p=124305 — 딜런 3월 전망(8억)과 차이 → 둘 다 밝힘
- 정정: [16] HBM 3~4배는 딜런이 아니라 드와케시의 질문 속 말(dp_a l.312). [22] 딜런은 전기 기술자 임금 2~3배·인력 큰 제약이라 했지만 "I don't see that as the main bottleneck". [36] 나델라 BG2 공개는 2025-10-31 무렵(11월은 보도). [15번 장면] 인텔 편 촬영은 2026년 중반, 10/22 는 공개일.
42. ✅ 딜런: 최첨단 3nm 웨이퍼 한 장은 마스크 약 70장(노광 약 70층), 그중 20장이 가장 앞선 EUV. (dp_a 00:34:34, l.178) 💬 딜런 설명
43. ⚠️ HBM 하이브리드 본딩: SK하이닉스 Hot Chips 2026(8월) — 20단 이상 HBM 용으로 개발, 적용은 일러야 HBM5 (ServeTheHome). TrendForce(2026-07-07): 삼성·SK 도입 시점 재검토, 16단 HBM4E 가 가장 이른 시점. https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/ · https://www.trendforce.com/news/2026/07/07/news-samsung-sk-hynix-reportedly-reconsider-hybrid-bonding-timeline-16-high-hbm4e-may-be-earliest-adoption/ — '개발 중, 아직 양산 전'으로만
47. ✅ 젠슨 황(2026-04-15, jensen l.57~64): 드와케시 "memory and logic are bottlenecked by EUV. How do you get to 2x as many EUV machines year over year?" → "All of that is easy to do within two or three years. You just need a demand signal." / "If I can convince TSMC, ASML will be convinced. … you'll have plenty of EUV machines in a few years." / "none of the bottlenecks last longer than a couple of years, two, three years, none of them." / "None of those things worry me. It's the stuff that's downstream from us. … You can't create an industry without energy." / "More chip capacity, that's a 2-3 year problem." 드와케시 "I feel like I have guests tell me the exact opposite thing sometimes."
44. ✅ 드와케시(인텔 편 내레이션): CFET 는 같은 넓이에 트랜지스터를 "in principle" 약 2배; High-NA 는 NA 0.33 → 0.55 로 한 번에 약 1.7배 작은 형체, 값은 일반 EUV(약 2억 달러)의 약 2배. (intel 00:13:13·00:32:41) 💬 '원리상'
45. ✅ 젠슨 황(2026-04-15): "Each one of these bottlenecks gets a great deal of attention. Now we're prefetching the bottlenecks years in advance." (jensen 첫 장, l.46)
46. ✅ 딜런(2026-08-25): 채찍 — 자이스가 이제야 '2030년까지 100대 분'을 말하고, 실제로는 더 많아야 함. (dp_b 00:07:01, l.82)
40. ⚠️ 머스크 다보스(2026-01-22, 포춘 받아씀): "the limiting factor for AI deployment is fundamentally electrical power", "very soon … we'll be producing more chips than we can turn on." https://fortune.com/2026/01/22/elon-musk-ai-data-center-chips-electrical-power-china-world-economic-forum/ — 머스크 입장이 일관됨을 보이는 근거(영상엔 미사용)


## 해석 (💬 — 근거 번호와 함께, v2.1 칩 한정 대본 기준)
- 💬 (3·11·15·32) 칸마다 늘리는 데 걸리는 시간이 다르고, 몰려들어도 가장 늦게 풀리는 칸이 마지막 병목으로 남는다 — 이 채널의 정리(가설).
- 💬 (14·15·33·41) 지금 가장 좁은 칸은 메모리(새 공장 2027 말~28), 그 공장이 설 때 EUV 장비 칸이 이어받는다(32: ASML 2027·28 수요 못 맞춤) — 가설.
- 💬 (5·32·46) 딜런과 젠슨 황은 '업계가 몰려든다'는 데는 같고 속도에서 갈린다. 그 차이는 돈이 공급망 맨 끝(자이스 거울·숙련공)에 닿는 시간이라는 것이 이 영상의 가설.

## 자료 지도 (날짜 순 — 서로 다른 종류를 맞대기)
| 날짜 | 종류 | 자료 | 핵심 | 의미 |
|---|---|---|---|---|
| 2026-03-13 | 발언 | 딜런 파텔, 드와케시 팟캐스트 [5][6][8][15] | 2028~29년 병목은 ASML, EUV 한 해 70→80→2030년 100대 남짓 | 천장을 '기계 대수'로 본 판단 |
| 2026-04-15 | 발언 | 젠슨 황, 드와케시 팟캐스트 [2][47] | 어떤 병목도 2~3년을 넘지 않는다, TSMC 가 설득되면 ASML 도 | 같은 대상(EUV)을 겨눈 반대 결론 — 말한 사람은 칩을 파는 쪽 |
| 2026-07-15 | 보고서 | ASML 2분기 발표(SEC 6-K) [32] | 2026 저개구수 EUV 약 65대 → 2027 +30% 계획, 2028 +30% 검토 | 장비 회사의 공식 증설 계획 |
| 2026-08-25 | 발언 | 딜런 파텔, 드와케시 팟캐스트 [46] | 결국 자본주의가 늘린다, 다만 채찍처럼 늦다 — 자이스가 이제야 100대 분 | 딜런 자신도 천장이 움직인다고 인정 |
| 2026-10-14 | 보고서 | ASML 3분기 발표(SEC 6-K) [32] | 2027·28 계획 공급은 수요를 다 못 맞춤, 2028 30% 넘게 검토, 2029·30 주문 희망 | 천장이 올라가도 수요가 더 빨리 큼 — 이 편의 뒤집기 |
| 2026-10-22 | 발언 | 인텔 CTO 라나데, 공장 견학 편 [9][11][14] | 최첨단 웨이퍼 10배 아닌 2배, 지금은 메모리 부족이 더 큼 | 찍는 쪽도 장비가 상한이라고 봄 |
| 2026-10-28 KST | 행동(실적) | SK하이닉스 3분기 콜 [33] | 2029년까지 D램·HBM 사실상 매진(박준덕 VP 발언 보도) | 지금 가장 좁은 칸이 메모리라는 신호 |
| 2026-12-02 | 보고서 | IDC 스마트폰 전망 [41] | 2026년 판매 -14%, 메모리 부족이 주원인 | 메모리가 스마트폰에서 AI 로 끌려감 |

## 직접 계산 (💬)
- ASML 생산 능력 경로: 65 × 1.3 = 약 85 (2027 계획) → 85 × 1.3 = 약 110 (2028 검토안) — 딜런 3월 '2030년 100대 남짓'을 계획상 2년 먼저 넘음 [32][5]
- 딜런 추정: 1GW 분 AI 칩 → EUV 약 3.5대 × 대당 약 3.4억 달러 ≈ 12억 달러 ↔ 1GW 데이터센터 약 500억 달러 → 비율 약 2.4% [6]
- 연결 간격 1/5 → 같은 넓이 연결 수 = 5 × 5 = 25배 (예시) [28]

## 틀리는 경우
- ASML·자이스가 2028년 증설을 30%보다 크게 확정하고 '수요 못 맞춤' 문장이 사라지면 → 젠슨 황 쪽(2~3년 안에 풀림)이 맞음.
- AI 수요가 꺾이면(투자 축소) 메모리·EUV 부족이 2027년 전에 풀릴 수 있음 — 가설의 전제('수요가 지금처럼 커진다면').
- 하이NA·뒷면 전력·포장으로 '같은 기계로 더 많이'가 예상보다 크게 늘면 EUV 대수의 무게가 줄어듦.

## 신호 (날짜·기준선)
- ASML 2026년 4분기 실적 (2027년 1월 하순 예정·날짜 미공지): 2028년 증설 30% 초과 확정 여부, '2027·28 수요 못 맞춤' 문장 존폐 [32]
- 메모리 새 공장 가동 시점: 2027년 말~2028년 (딜런 [15]) — 3사 실적 발표에서 일정 변화 확인
- IDC 스마트폰 전망 -14% 기준선 [41] — 다음 전망에서 메모리 부족 언급이 줄어드는지

## 파급 경로
- 메모리 부족 → 메모리 값 상승 → 스마트폰·PC 판매 감소(IDC -14%) → 메모리 3사 실적·증설 → 2027 말 새 공장 → EUV 장비 수요 → ASML·자이스 증설 속도.
- EUV 부족 → 먼저 줄 선(취소 불가 주문) 회사가 물량 확보 [12] → 늦은 회사는 2027년 이후로 밀림.

## 주의할 점
- ASML 생산 능력 문장은 저개구수 EUV 와 DUV 액침을 함께 가리킴 — 'EUV 만 85·110대'로 단정하지 않음(대본은 '계산해 보면'·'검토안'으로 밝힘).
- 딜런 숫자(3.5대·12억·500억)는 세미애널리시스 추정, 젠슨 황은 칩을 파는 쪽(이해관계) — 라벨로 밝힘.
- SK하이닉스 '2029년까지 매진'은 콜 발언 보도(중앙데일리·경향 영문판), 보도자료에는 없음 — 장기 계약(LTA)과 협의 중 수요 기준.

## 매체 프레임
| 매체 | 날짜 | 제목·강조점 | 빠진 것 | 입장 |
|---|---|---|---|---|
| investinglive (해외) | 2026-10-14 | "ASML says 2027 and 2028 supply will fall short of demand…" — 공급 부족을 가격 결정력으로, 2028 증설은 '검토'로 정확히 | 생산 능력 문장이 저개구수 EUV 와 DUV 액침을 함께 가리킨다는 점 흐림 | 중립~약한 낙관 |
| eeNews Europe (해외) | 2026-10-15 | "ASML hits record €11.7 billion sales as AI chip demand surges" — 기록 매출·AI 수요 | 2029~30 '주문 희망'이 확정 주문이 아니라는 단서 없음 | 낙관 |
| SBS Biz (국내) | 2026-10-15 | 'ASML "2028년까지 수요 충족 못해…추가 증설 검토"' — 제목에 '검토' 살림 | DUV 언급 없음(EUV 단독처럼 읽힘), 위험 요인 없음 | 낙관 |
| 로이터(Korea Times 게재) | 2026-10-14 | "ASML's strong orders ease fears AI spending boom is running out of steam" — AI 투자 둔화 우려 완화 | '2027·28 각 +30%로도 부족'으로 써 SEC 원문(2028 은 30% 넘게 '검토')과 다름 | 낙관 + 2029년 이후 우려 한 줄 |
| 아이뉴스24 (국내) | 2026-10-28 | 'SK하이닉스 "2029년까지 D램·HBM 완판…"' — LTA 고객 14곳, 2027~28 캐파 50% 이상 LTA | 협의 중 수요와 계약 물량 구분 없음 | 낙관 |
| 지디넷코리아 (국내) | 2026-10-28 | 'SK하이닉스 "2029년까지 HBM·D램 다 팔렸다"' — 단정형 제목 | 제목에서 '사실상'·근거(LTA+협의 중 수요) 빠짐 | 낙관 |
- 모든 매체가 회사 발언을 거의 그대로 '공급 부족·완판'으로 전했고, '검토'·'협의 중' 같은 단서는 본문에만. 이 편은 SEC 원문 화면으로 '검토안'·'EUV+DUV'를 밝혀 단정하지 않음.
- 주소: https://investinglive.com/stocks/asml-says-2027-and-2028-supply-will-fall-short-of-demand-as-q3-sales-hit-a-record/ · https://www.eenewseurope.com/en/asml-hits-record-e11-7-billion-sales-as-ai-chip-demand-surges/ · https://biz.sbs.co.kr/amp/article/20000340002 · https://koreatimes.co.kr/world/20261014/asmls-strong-orders-ease-fears-ai-spending-boom-is-running-out-of-steam · https://inews24.com/view/2019831 · https://zdnet.co.kr/view?no=20261028110236
