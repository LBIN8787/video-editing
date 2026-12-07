# 팩트체크 — 칩 아키텍처의 미래 편 (20261207-market-deep-chip-arch-future)

검사 세션: 대본을 쓰지 않은 별도 세션, 2026-12-07. `02_script/hybrid.json`(내레이션·화면 글자·인용)을 팩트시트가 아니라 1차 원문(회사 보도자료·SEC 공시·드와케시 녹취)과 직접 대조했습니다. hybrid.json 은 고치지 않았습니다.
판정: **맞음** / **고칠 것** / **확인 불가**

**종합: 결론 숫자(아스테라 +154%, 베시 주문 2배 이상·215대, 버티브 유기 주문 +100% 넘음, NVLink 72→1,000+, 접점 130→25→10 아래, HBM 약 20ms, 10배 회사 주장)는 모두 원문과 맞습니다. 고칠 것 5곳(#22 '8배'의 뜻, #35 '다음 세대 베라 루빈', #5 '같은 날부터 출하', #40 테이프아웃 비교 대상, #27 D램 입체화), 다듬을 것 몇 곳.** 젠슨 황 사임·복귀는 대본에 쓰이지 않았습니다(팩트시트 날짜 하나만 정정).

---

## 1. 결론 숫자

| 장면 | 대본 | 원문 | 판정 |
|---|---|---|---|
| #23·#24·#43 | 아스테라 3분기 매출 약 2.5배, 4분기 전망이 더 큼, Scorpio X 양산이 최대 제품군을 이끎 | SEC 8-K 첨부 99.1(2026-11-03): 매출 $584.9M "up 154% year-over-year", +49% 전분기, 4분기 가이던스 $730–750M, Scorpio "became the company's largest product family", "led by volume production of the Scorpio X-Series 320-lane fabric switch" https://www.sec.gov/Archives/edgar/data/0001736297/000173629726000044/q326exhibit991.htm | **맞음** (2.54배 → '약 2.5배') |
| #29·#30 | 베시 하이브리드 본딩 1~9월 주문 > 작년 한 해의 2배, 누적 수요 215대 넘음, 4분기 매출 3분기와 비슷(±5%), 일부 고객이 2027 상반기 증설에 맞춰 납기 요청 | 베시 보도자료(2026-10-22): "YTD-26 Hybrid Bonding Orders More than Doubled Vs. Fiscal 2025" · "Total Cumulative Unit Demand Exceeds 215 Systems" · "Revenue expected to be flat to +/-5% vs. the € 283.4 million in Q3-26 as certain customers request delivery dates for Q3-26 orders in alignment with H1-27 production capacity plans" https://www.besi.com/investor-relations/press-releases/details/be-semiconductor-industries-nv-announces-q3-2026-results/ | **맞음** ('누적 수요'가 주문인지 출하인지 원문도 밝히지 않음 — 대본은 '누적 수요'로 원문대로) |
| #37·#43 | 버티브 3분기 유기 주문 1년 전의 두 배 넘음, 800V·액체 냉각 몫 밝히지 않음 | 버티브 보도자료(2026-10-28) 제목 "Organic Orders Growth over 100%", CEO "more than 100% organic orders growth year over year". 본문에 800 VDC·액체 냉각 언급·비중 없음 https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/ | **맞음** ('구조 변화 덕분이라 단정할 수 없다'는 단서도 원문과 맞음) |
| #37 | LS일렉트릭 — LG유플러스와 베라 루빈용 800V 직류 실증 협약, 3분기 북미 매출 분기 최대 (보도), 엔비디아와 직접 계약 아님 | 2026-07-21 MOU(LG 보도자료 https://lg.co.kr/media/release/30369 · MTN·DCD 보도): 베라 루빈 환경 겨냥 800V DC 공동 개발·실증. 3분기(10-21 잠정): 북미 매출 약 5,000억 원, 전분기 +25%, 역대 최대(MTN·위키트리 등). 영업이익 +131.7%·수주잔고 약 7.04조도 보도와 일치(대본엔 안 씀) | **맞음** (보도 표시 적절. 회사 공시 원문은 이번에도 안 읽음) |
| #22 | NVLink 지금 72개 → 1,000개 넘게 (계획) | 엔비디아 블로그(2026-12-03): "currently connects 72 GPUs, with plans to grow to more than 1,000" — 글쓴이 문장 https://blogs.nvidia.com/?p=100466 | **맞음** |
| #28 | 15년 전 130~150µm → 지금 양산 25 → 인텔 시험 라인 10 아래, 27배 | 오스본(인텔 견학 2026-10-22): "15 years ago first-level interconnect was 130-150 micrometer pitch" · "Today in HVM, we're doing 25 micrometer pitch in Foveros" · "Here we're doing sub-10, but there's already been literature out there" · "So I see a long runway there." (130/25)² = 27.0 | **맞음** / 다듬을 것: 'sub-10'은 '시험 라인'이라고 원문이 밝히지 않음 → "인텔 연구 단계에서는 10 아래" |
| #13·#14 | 한 토큰마다 매개변수 전부를 읽음, 여러 세대 HBM 에서 약 20ms, HBM 은 크게 좋아지지 않음 | 포프(2026-04-29): "I need to read all of my total parameters from memory into the chips" · "That tends to be 20 milliseconds on many different generations of HBM"(= 용량 ÷ 대역폭, HBM 전체를 한 번 읽는 시간; 루빈 약 15ms 예) · "The HBM is where it is. It's not getting hugely better." | **맞음** (20ms 는 '창고 전체를 한 번' — 대본 #14 둘째 박자 표현과 맞음) |
| #35 | 베라 루빈 메가와트당 토큰 10배 (회사 주장) | 엔비디아 블로그(2026-12-01, 브라이언 콜필드가 이안 벅 발언 전달): "It ships more than 1,000 racks a month and generates 10x more tokens per megawatt than Grace Blackwell." https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/ | 숫자 **맞음** / 표현 **고칠 것**(아래 2-2) |

## 2. 고칠 것

### 2-1. #22 '연결 8배'의 뜻이 원문과 다름 — **고칠 것 (착각)**
원문(포프 2026-04-29, 01:03:37 장): 가중치를 읽는 시간 = 매개변수 ÷ (스케일업 묶음 GPU 수 × GPU 하나의 메모리 대역폭). "This term doesn't increase a lot. It maybe increases 1.5 or 2x per generation, but this one increased by a factor of 8 from Hopper."
- 'this term'(1.5~2배) = **GPU 하나의 메모리(HBM) 대역폭**, 'this one'(8배) = **한 묶음(스케일업)에 들어가는 GPU 수**(호퍼 8개 → 블랙웰 72개). '연결'의 성장이 아닙니다.
- 대본 "GPU 하나에 붙는 연결은 세대마다 1.5배에서 2배쯤 느는데, 한 묶음 전체의 연결은 … 8배" 와 화면 t1·t8, label, `compare_to` 첫 줄, 제목 '연결은 칩보다 빨리 커진다'가 모두 이 착각 위에 있습니다.

**바꿀 문장**
- #22 1박자 → **"그래서 묶는 수가 칩보다 빨리 커지고 있습니다. 포프에 따르면 GPU 하나의 메모리 길은 세대마다 1.5배에서 2배쯤 넓어지는데, 한 묶음으로 묶는 GPU 의 수는 호퍼에서 블랙웰로 넘어가며 8배가 됐습니다."**
- 화면 t1 → "GPU 하나의 메모리 길 — 세대마다 1.5~2배", t8 → "한 묶음의 GPU 수 — 호퍼→블랙웰 8배", 제목 → "묶는 수는 칩보다 빨리 커진다", label·`compare_to` 같은 뜻으로.

### 2-2. #35 '다음 세대 베라 루빈 … 지금의 그레이스 블랙웰' — **고칠 것 (시점)**
같은 원문 문장이 베라 루빈은 "ships more than 1,000 racks a month"라고 말합니다(엔비디아 3분기 실적에서도 루빈 매출이 이미 잡힘 — 팩트시트, Motley Fool 녹취 보도). 12월 기준 베라 루빈은 이미 출하 중인 현 세대입니다.
- → **"엔비디아는 12월 1일, 이미 한 달에 랙 1,000개 넘게 출하하고 있는 베라 루빈이 앞 세대 그레이스 블랙웰보다 메가와트당 토큰을 10배 낸다고 밝혔습니다. 회사의 주장입니다."** (화면 '그레이스 블랙웰' / '베라 루빈 — 10배 (회사 주장)'은 그대로 둬도 됨)

### 2-3. #5 '같은 날부터 출하 중' — **고칠 것 (사실)**
원문: "Groq 3 LPX, now shipping, …" (2026-12-01 블로그). '같은 날 출하 중이라고 밝혔다'이지 '같은 날부터 출하'가 아닙니다. 팩트시트에도 8-24 전량 생산(SiliconANGLE 보도).
- → **"답 쓰는 칸에는 그록이라는 회사의 기술로 만든 랙이 이미 출하 중이라고 같은 날 밝혔고, 세레브라스까지 들어왔습니다."**

### 2-4. #39·#40 테이프아웃 비용의 비교 대상 — **고칠 것 (괴리, 포프–황 연결이 넓어짐)**
원문(포프 2026-05-22, 51:51 장): "You don't want to pay that tape-out cost every time." — 맞춤 칩(ASIC)을 한 번 찍는 약 3천만 달러를 일이 바뀔 때마다 내지 않으려면 **FPGA**(다시 짤 수 있는 칩)가 낫다는 맥락입니다. GPU 나 '범용 칩'을 말한 것이 아닙니다. 포프는 이 회차에서 젠슨 황을 언급하지 않습니다.
- #40 2박자 "이것저것 돌릴 수 있는 범용 칩이 낫습니다" → **"할 일이 자주 바뀌면, 바뀔 때마다 새로 찍어야 하니 다시 짜서 쓸 수 있는 유연한 칩이 낫습니다."** (화면 tm "자주 바뀜 → 유연한 칩이 나음")
- #40 3박자 → **"포프가 든 예는 FPGA 같은 다시 짜는 칩이지만, 기준은 젠슨 황이 범용을 말한 이유, 알고리즘이 계속 바뀐다는 것과 같은 저울 위에 있습니다. 이건 저희의 연결입니다."**
- #42 versus 왼쪽은 그대로 맞음('할 일이 굳으면 전용 칩이 싸고 빠르다'). '포프는 황을 직접 반박하지 않음' 표시·#42 1박자 단서는 **맞음** — 대본 어디에도 포프가 황을 반박한다는 말은 없음.

### 2-5. #27 3박자 '크리스 오스: D램도 결국 그런 입체 구조로' — **고칠 것 (착각 우려)**
원문(인텔 견학): "NAND already does it, DRAM talks about it, but I think that DRAM inevitably is going to go there too." — 낸드처럼 **메모리 셀 자체를 한 칩 안에서 층층이 만드는 것(3D D램)**을 말합니다. 바로 앞 박자가 '칩 두 개를 위로 쌓는다'(다이 적층)라 같은 이야기로 들리는데, 다이 적층은 HBM 이 이미 하고 있습니다.
- → **"같은 견학에서 인텔의 크리스 오스는, 낸드 플래시가 이미 그랬듯 D램도 결국 칩 안에서 층층이 쌓는 구조로 갈 거라고 말했습니다."** 또는 이 박자를 빼도 흐름에 지장 없음. 화면 dram "D램도 결국 입체로"는 유지 가능.

## 3. 다듬을 것 (사실 오류는 아님)

- **#32 크리스 오스 질문·단서**: 물음은 '무엇이 연산을 제한하나'가 아니라 드와케시가 "메모리 위에 로직을 쌓을 때 열이 근본 문제냐"고 물은 것. 오스는 "Thermals."라고 답한 뒤 스위칭 속도·전력 효율·열 세 가지를 들고, "It is a limiter, and it will be a limiter, but again, these are problems that we can go solve."라고 **풀 수 있는 문제**라는 단서를 붙였습니다. → #32 "… 메모리 위에 칩을 쌓을 때 열이 근본 문제냐는 물음에 이렇게 답했습니다." + #33 끝이나 #31 에 "다만 그는 풀 수 있는 공학 문제라고 덧붙였습니다." 한 줄 권장(장 제목 '막히는 곳'이 단정으로 들리지 않게).
- **#32 직함** '인텔 공정 개발 책임자' → 원문 소개 "leads development of all the processes that are currently under manufacturing" → **"인텔 양산 공정 개발 책임자"**. **#26 오스본** "a director in Intel's advanced packaging technology development group" → 지금 표기 '인텔 첨단 패키징 기술 개발 디렉터' **맞음**.
- **#22 4박자 황 'NVL72 처럼 묶으면 칩 하나의 약점도 메울 수 있다'**: 원문(2026-04-15, 중국 장)은 화웨이 등 중국 칩이 HBM·EUV 가 약해도 "You could gang them together, just like we gang them together with NVL72"라는 반박. 뜻은 맞지만 맥락을 밝히면 정확 → **"젠슨 황도 4월 인터뷰에서, 중국 칩을 두고 하나하나가 약해도 NVL72 처럼 묶으면 된다고 말했습니다."**
- **#22 3박자 샤이너** '썼습니다' → GTC 워싱턴 세션에서 **말한** 것을 블로그가 옮김(직함 네트워킹 수석 부사장) → "말했습니다".
- **#36 800V 파트너**: '보도'로 표시했으나 엔비디아 개발자 블로그 원문(2025-05-20, 7-31 갱신)이 "Data center power systems" 파트너로 이튼·슈나이더 일렉트릭·버티브를 명시하고, "higher voltage reduces current demand … thinner conductors" 도 원문에 있음 → label 을 "엔비디아 개발자 블로그 2025.05.20"으로, 내레이션 '것으로 보도된 이유입니다' → "꼽은 이유입니다" 가능(선택).
- **#43 화면 r3 'LS일렉트릭'**: 내레이션은 아스테라·베시·버티브 숫자만 근거로 삼는데 화면엔 LS 가 같은 줄에 있음. LS 근거는 MOU·보도 수준이라 무게가 다름 → "버티브 · LS일렉트릭(보도)" 또는 빼기(선택).

## 4. 발언·인용 대조 (화자·문구·날짜·회차)

| 장면 | 인용 | 원문 | 판정 |
|---|---|---|---|
| #1 | "many, many times more expensive than the logic unit." | reiner-pope-2(2026-05-22) 16:31 장: "…all of this work just moving the data from the register file to the logic unit is many, many times more expensive than the logic unit." | **맞음** (괄호 '데이터를 옮기는 일은' 맞음) |
| #1 직함 | MatX CEO · 전 구글 TPU 설계 | 드와케시 소개: MatX CEO, 구글에서 소프트웨어 효율·컴파일러·TPU 아키텍처 | **맞음** |
| #8 | "Make this one bigger somehow while keeping this at the same size." | 16:31 장. this one = 계산 단위, this = 데이터 옮기는 오버헤드(레지스터 파일·멀티플렉서) | **맞음** (#9 해석 맞음) |
| #10 | 가장 효율적인 행렬 곱셈 회로 · GPU = 작은 TPU 를 칩 전체에 | 26:10 "the most efficient known circuit for implementing a matrix multiply" · 1:15:33 "the GPU has a lot of tiny TPUs tiled across the whole chip" | **맞음** ('TPU 는 큰 바둑판 몇 개'는 이번에 원문 문장 못 찾음 — **확인 불가**, 일반 사실로는 무리 없음) |
| #11 | "This shows up all the way up and down the stack." | 26:10 장, 계산 대 통신 비율 원리가 모든 층에서 | **맞음** |
| #13 | 매개변수 전부 · 20ms | reiner-pope(2026-04-29) 00:00 장 | **맞음** |
| #15 | "prefill is compute-limited and decode is memory bandwidth-limited" | 1:33:02 장 "The result we want to work towards is that prefill is compute-limited and decode is memory bandwidth-limited." | **맞음** |
| #20 | "One rack bounds the size of an expert layer you can do" | 32:09 장 | **맞음** |
| #33 | 에너지 대부분은 0과 1을 뒤집는 데 | reiner-pope-2 1:12:00 장 "Most of the energy consumption comes from toggling from zero to one and back to zero." | **맞음** |
| #39 | "You don't want to pay that tape-out cost every time." | 51:51 장 — FPGA 맥락 | 문구 **맞음**, 해석은 2-4 |
| #3·#42 | "You want an architecture that's generally programmable." | jensen-huang(2026-04-15) 16:25 장, 새 어텐션·하이브리드 SSM 등 알고리즘 발명 맥락 | **맞음** |
| #17 | "we're going to fold Groq into our CUDA ecosystem" | 1:35:06 장 — 빠른 응답(낮은 처리량) 추론 구간을 새로 만든 이야기 | **맞음** ('답을 빨리 써 내는 데 강한' 해석 무리 없음) |
| #34 | "We are the highest tokens per watt architecture in the world." | 16:25 장 | **맞음** |
| #26 | 25µm · long runway | intel-tour(2026-10-22) 타일러 오스본 | **맞음** |
| #32 | "Thermals." / "It is a limiter, and it will be a limiter" | 크리스 오스 | 문구 **맞음**, 질문·단서는 3절 |
| #4·#18·#41 | 12-01 엔비디아·세레브라스: 프리필/디코드 분리, GB300 NVL72 프리필 + CS-3 디코드, Dynamo, 2027 베라 루빈 NVL72·CS-4/CS-5, 어텐션–FFN 나누기 검토, 금액 미공개 | 엔비디아 보도자료(2026-12-01): "separates prompt processing (prefill) from token generation (decode)" · "a multiyear strategic collaboration" · "The 2027 roadmap includes NVIDIA Vera Rubin NVL72 and Cerebras CS-4 and CS-5 systems." · "The companies are also exploring additional approaches to disaggregated inference, including attention–FFN disaggregation." 금액 없음 | **맞음** ('검토'는 exploring 과 맞음 — #41·#44 에서 '할 것'으로 바뀌지 않게 유지) |
| #18 | MatX One: SRAM + HBM, 쪼갤 수 있는 시스톨릭 어레이, 1년 안 테이프아웃, 출하 시점 원문에 없음 | matx.com/research/series_b(2026-02-24): "based on a splittable systolic array" · "combines the low latency of SRAM-first designs with the long-context support of HBM" · "tapeout in under a year" · 출하일 없음 | **맞음** |

## 5. 젠슨 황 사임·복귀 (SEC EDGAR 직접 확인)

- 8-K 0001045810-26-000082 (보고일 2026-11-11, 서명·제출 2026-11-12), Item 5.02: 이사회가 "accepted the resignation of Jen-Hsun Huang, as NVIDIA's President, Chief Executive Officer and member of the Board, effective immediately", 콜렛 크레스 임시 CEO. 사유 없음. https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvda-20261111.htm
- 8-K 0001045810-26-000090 (보고일 2026-11-22, 제출 11-23), Item 5.02: 복귀, 첨부 99.1 "NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director", "voted unanimously". https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm
- **대본은 이 일을 쓰지 않음 — 문제 없음.** 4월 발언을 '엔비디아 CEO'로 소개하는 것도 지금 기준으로 맞음(복귀).
- **팩트시트 정정**: "2026-11-12 사임" → **사임 효력 11-11(8-K 보고일), 공시 11-12**.

## 6. 비약·투자 권유·보도 표시

- 매출 전망은 모두 '커질 수 있는', '이 영상의 해석(가설)'로 묶였고, 회사 숫자는 지난 분기 실적·회사 가이던스로만 씀 — 확정 미래로 말한 곳 없음. 투자 권유 표현 없음(끝 화면 '투자 권유가 아닙니다').
- 보도 항목(그록 LPX 액체 냉각, LS일렉트릭)은 '보도'로 표시됨. 팩트시트의 '재확인 필요' 항목(그록 200억 달러, 루빈 CPX 보류, Kyber 144/576, CoPoS, 유리 기판, AMAT–베시 지분)은 대본에 나오지 않음.
- #24 '칩을 잇는 길에 돈이 붙기 시작한 장면으로 읽을 수 있다'·#42 '특화 칩에 내준 것은 그 칸의 일이 굳어 있다고 본 행동' — 둘 다 해석으로 밝혀 둠, 적절.

## 7. 더 새 자료(10~12월)와 어긋나는 것

- 아스테라 3분기(11-03)·베시 3분기(10-22)·버티브 3분기(10-28)가 여전히 가장 새 분기. 어긋나는 새 자료 못 찾음.
- 포프·MatX: 5월 뒤 새 인터뷰·발표 못 찾음(검색). 다만 팩트시트에 없는 **2026-08-27 로이터 단독**: 앤트로픽이 MatX 를 약 70억 달러에 인수하는 안을 논의했다가 접었다(익명 소식통, 양사 논평 거부) https://thenextweb.com/news/anthropic-matx-7bn-acquisition-abandoned — 대본 내용과 어긋나지는 않으나 MatX 를 소개할 때 참고. MatX 테이프아웃 완료 소식은 못 찾음('1년 안' 목표 그대로).
- 베라 루빈이 이미 월 1,000랙 넘게 출하 중이라는 12-01 문장이 #35 '다음 세대' 표현과 어긋남 → 2-2.

## 8. 확인 불가

- #10 'TPU 는 큰 바둑판 몇 개' — 포프 원문 문장 못 찾음(일반 사실로 무리 없음).
- #33 그록 LPX '완전 액체 냉각' — StorageReview 보도만, 엔비디아 원문 이번에 안 읽음(대본은 '보도'로 표시).
- LS일렉트릭 3분기 숫자 — 회사 공시 원문 안 읽음(보도 여러 곳 일치).
- 원본 클립 구간(초 단위 시작·끝)은 영상을 받지 않아 귀로 확인하지 못함 — 렌더 전 받아쓰기로 대조 필요.
