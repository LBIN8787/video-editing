# 독립 사실 확인 — AI 연결 칩·네트워크 지도 (script.md v1)

- 확인일: 2026-12-09 (KST 기준 작업, 미국 ET 12/8까지 공개 자료)
- 확인자: 대본 작성자가 아닌 별도 에이전트. script.md 는 고치지 않음.
- 범례: ✅ 확인(1차 또는 신뢰 출처) · ⚠️ 일부 다름·조건 필요 · ❌ 못 찾음·반박됨

## A. 고쳐야 할 값·표현 (먼저 보기)

| # | 대본 현재 | 고칠 값·표현 | 근거 |
|---|---|---|---|
| 1 | (Tomahawk Ultra) "같은 72개 GPU를 이을 때 NVLink 5 세대 스위치로는 못 닿는 128개까지 이을 수 있다고 **주장**합니다" | 128개는 **브로드컴 주장이 아니라 The Register 기자의 추론**: "엔비디아 72-GPU 시스템과 **같은 수의 스위치**로 128개 가속기까지". 문장 구조도 뒤엉킴(72개를 이을 때 128개?) | The Register 2025-07-15 |
| 2 | Del Vecchio "UALink는 어디로도 가지 않을 것" | 원문 "we just don't think UALink is going to go anywhere" = '**자리 잡지 못할 것/진전이 없을 것**'. 한국어 직역은 '사라지지 않는다'로 오해될 수 있음. 직함은 'Tomahawk 제품군 제품 라인 매니저'. 같은 기사에서 "UALink 스위치는 지금 로드맵에 없다(배제는 안 함)"도 함께 | The Register |
| 3 | "올해 메타와 마이크로소프트가 밀고, 엔비디아까지 이름을 올린 ESUN" | ESUN 출범은 **2025-10-13(지난해)** OCP. 창립 12곳에 **브로드컴도 포함**(AMD·아리스타·Arm·브로드컴·시스코·HPE·마벨·메타·MS·엔비디아·OpenAI·오라클). 올해(2026 초)는 ESUN 1.0 규격 발표, 참여 175곳 이상 | opencompute.org |
| 4 | 아리스타 "2027년 AI 네트워킹 매출을 35억에서 70억 달러로" | 35억은 **2026년(올해)** 값 → "올해 약 35억 달러에서 내년 약 70억 달러로 두 배" | SiliconANGLE 11/4 |
| 5 | 마벨 "랙 안 광 연결 매출이 지금은 사실상 0에 가깝지만" | '사실상 0' 근거 없음(확인한 자료엔 현재 수준 숫자 없음) → 삭제. "2028 회계연도 말까지 연 10억 달러 런레이트를 **넘길 것**" | Futurum 12/2 |
| 6 | 마벨–루멘텀 "보도…최종 확인 필요" | **마벨 공식 발표로 확인**(2026-11-02, 'Marvell and Lumentum to Combine'): 전액 주식, 기업가치 약 1,150억 달러, 루멘텀 1주당 마벨 4.5주. 완료 목표는 보도자료 '2028년 상반기' → 12/1 실적 때 '2027년 말' 쪽으로 앞당김(Futurum) | investor.marvell.com, SEC 8-K |
| 7 | 엔비디아 루멘텀·코히런트 투자 "보도가 있습니다" | **2026-03-02 확인**(엔비디아 뉴스룸·블룸버그): 각 20억 달러, 다년 계약, 수십억 달러 규모 **구매 약정**·생산능력 확보권 → '보도'를 빼도 됨 | nvidianews.nvidia.com, Bloomberg |
| 8 | "CPO 방식은 엔비디아가 올해 양산을 시작했고" | 엔비디아는 Spectrum-X 이더넷 포토닉스가 '**완전 양산(full production)**'이라고 발표(5월 컴퓨텍스), 출하는 '가을부터' 예정(2차 보도). 실제 출하 물량은 미확인 → "양산 단계에 들어갔다고 밝혔고" | nvidia.com silicon-photonics, StorageReview |
| 9 | UALink "회원사는 85곳이 넘습니다" | 85곳은 **2025-04(1.0 발표 당시)** 숫자. 2026 최신 숫자 미확인 → "지난해 기준 85곳 이상" | UALink 1.0 보도자료(2025-04-08) |
| 10 | "지금 랙 규모로 대량 출하되는 건 사실상 NVLink뿐", "이더넷의 약속은 대부분 내년 이후" | 대체로 맞지만 **반례 둘**: ① AMD Helios(UALink-over-Ethernet, 브로드컴 Tomahawk 6)가 3분기 말 출하 시작·2027 증가(AMD 발표) ② 브로드컴 Tomahawk Ultra(랙 안 이더넷) 9월 분기 배치 시작(브로드컴 콜). → "대량"은 유지하되 "이더넷 진영도 첫 출하는 시작됐지만 규모는 내년부터"로 | AMD Advancing AI 2026, 브로드컴 3Q 콜 |
| 11 | 엔비디아 경영진(팩트시트 #4) "11/22 복귀" | 엔비디아 공식 발표일 **2026-11-23**. 11/17 실적 당시 크레스는 '임시 CEO 겸 CFO'(팩트시트의 '재무 책임자'만은 불완전). 대본엔 직함 없음 → 문제 없음 | nvidianews.nvidia.com |
| 12 | NVLink "한 랙 72개 GPU를 초당 수백 테라바이트" | NVLink 6(Vera Rubin NVL72): 엔비디아 페이지마다 **3.6TB/s·260TB/s** 또는 **3TB/s·216TB/s**로 다름(양방향). 지금 주력 출하인 Blackwell(NVLink 5)은 1.8TB/s·130TB/s. '수백'은 NVLink 6 기준일 때만 → "최신 세대는 초당 200테라바이트가 넘는" 또는 세대 명시 | nvidia.com nvlink 페이지 |

## B. 항목별 확인표

| # | 주장 | 판정 | 확인 값·메모 | 출처 |
|---|---|---|---|---|
| 1a | 엔비디아 3분기 FY27 매출 1,158억(+103%), 데이터센터 1,076억, 4Q 전망 1,300억±3%, 11/17 발표 | ✅ | 분기 마감 10/25 | https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx |
| 1b | 네트워킹 매출 '210억 달러 이상' | ✅(콜 발언, 2차 인용) | "Kress said on the call that Nvidia's networking business brought in more than $21 billion in sales." 보도자료엔 숫자 없음. 인피니밴드 93.2억·이더넷/기타 119.7억은 Next Platform **추정** | https://www.nextplatform.com/compute/2026-11-18/nvidia-breaks-revenue-and-profit-records-and-will-keep-doing-it/5310669 |
| 1c | 시스코 1분기 FY27 매출 185억(+24%), 11/12 발표 | ✅ | 185.2억, 네트워킹 +43%, FY27 하이퍼스케일러 AI 인프라 매출 전망 90억 | https://investor.cisco.com/news/news-details/2026/CISCO-REPORTS-FIRST-QUARTER-EARNINGS/default.aspx |
| 1d | 비교 공정성 | ✅ | 엔비디아 7/27~10/25, 시스코 7/26~10/24 → 거의 같은 기간. 단 엔비디아 네트워킹엔 NVLink 스위치·케이블·광이 포함, 시스코엔 보안·소프트웨어·서비스 포함 — '회사 전체 vs 한 사업' 비교라는 점을 대본이 이미 밝힘 | 위 두 자료 |
| 2a | 아리스타 3Q26 매출 36.6억(+58.5%) | ✅ | 11/3 발표 | https://www.morningstar.com/news/business-wire/20261103862513/arista-networks-inc-reports-third-quarter-2026-financial-results |
| 2b | 2026 약 133억, 2027 약 185억(+38~40%) | ✅(보도) | IR 콜 원문 미열람 | https://siliconangle.com/2026/11/04/aristas-record-quarter-shows-the-network-has-become-central-to-ai/ |
| 2c | AI 네트워킹 35억→약 70억 | ⚠️ | 35억은 2026, 70억은 2027(표 A-4) | 위 |
| 2d | scale-across 올해 AI 수요의 약 30% | ✅(보도) | "about 30% of AI demand this year", 2027 증가 | 위 |
| 2e | 울랄 발언 | ✅(보도) | 원문 "shifting from a compute-centric vertical stack to a **holistic** network-centric approach" / "staring at proprietary UALink or NVLink" → "of course, it's going to be ESUN" (UALink 를 '독점'이라 부른 건 울랄의 표현) | 위 |
| 2f | ESUN 시범 2027·양산 2028 | ✅ | MS·메타가 Maia·MTIA 용 ESUN 랙 작업 | 위 |
| 3a | 브로드컴 3Q FY26 AI 반도체 167억(+221%), 4Q 전망 AI 217억·전체 348억 | ✅ | 전체 매출 296억(+86%), 9/2 발표. AI 네트워킹 '2.5배 이상'은 콜 요약(2차) | https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000076/avgo-08022026x8kxex99.htm |
| 3b | 브로드컴 4Q FY26 실적 | ❌(아직) | 12/9 확인 시점 미발표 → 발표 뒤 반영 | — |
| 3c | Tomahawk 6 대부분 배치, Tomahawk Ultra 배치 시작 | ✅(콜 요약) | TH6: XPU 고객 하이퍼스케일러 거의 전부 + 비고객. TH Ultra: 그 분기 배치 시작, FY27 확대. Tomahawk 7(200Tbps) 테이프아웃 | https://www.nasdaq.com/articles/broadcom-q3-earnings-call-highlights |
| 3d | Tomahawk Ultra 51.2Tbps·250ns·770억 pps(2025-07) | ✅ | | https://www.theregister.com/2025/07/15/broadcom_ethernet_scale_up/ |
| 3e | 128개 vs 72개 | ⚠️ | 기자 추론, 조건='같은 수의 스위치'(표 A-1) | 위 |
| 3f | Del Vecchio UALink 발언 | ⚠️ | 원문·뉘앙스(표 A-2) | 위 |
| 4a | 마벨 3Q FY27 매출 31.6억(+52%), 데이터센터 26.5억(+75%), FY28 220억 이상 | ✅(보도) | 31.55억 | https://futurumgroup.com/insights/marvell-q3-fy-2027-optical-demand-lifts-fy28-outlook-past-22b/ |
| 4b | 랙 안 광 10억 달러 런레이트(FY28 말) | ✅ | "exceed a $1 billion annual revenue run rate by the end of FY 2028". 가속기당 최소 16Tbps | 위 |
| 4c | 루멘텀 인수 | ✅ | 표 A-6 | https://investor.marvell.com/news-events/press-releases/detail/1040/marvell-and-lumentum-to-combine-creating-a-category-leader-in-ai-connectivity |
| 5a | 아스테라 3Q26 매출 5.849억(+154%), 4Q 전망 7.3~7.5억 | ✅ | +154% = 2.54배 → 대본 '2.5배가 넘게' 맞음 | https://www.financialcontent.com/article/gnwcq-2026-11-3-astera-labs-reports-third-quarter-2026-financial-results |
| 5b | Scorpio 연 10억 달러 초과 | ✅(콜 보도) | 보도자료엔 '최대 제품군'만, 10억 달러는 콜 보도 | 위 + Zacks |
| 5c | UALink 제품 출하 주장? | ✅(없음) | 보도자료는 UALink 2.0 을 전망 문구로만 언급. 1Q 콜: UALink 스위치 첫 배치 2027 | 위 |
| 6a | 크레도 2Q FY27 매출 5.402억(+102%) | ✅ | | https://fool.com/investing/2026/12/02/why-credo-technology-group-stock-tumbled-today |
| 6b | AEC 분기 약 100만 개 | ⚠️(2차) | Zacks·Benzinga 보도, 회사 원문 미확인 | Zacks |
| 6c | 매출 약 절반이 xAI | ✅/⚠️ | '한 고객 약 50%'는 경영진 발언. xAI 로 지목은 2차 보도(Brennan 이 언급했다고 TIKR). 대본의 '보도가 있습니다' 표현 적절 | https://www.tikr.com/blog/credos-revenue-doubled-but-one-customer-is-approximately-50-of-it-heres-the-plan-to-fix-that |
| 7a | UALink 발기 회원 | ✅ | AMD·브로드컴·시스코·구글·HPE·인텔·메타·MS(2024-05). 2025-01 이사회에 알리바바·애플·시놉시스 추가. 브로드컴은 이후 SUE 로 선회(회원 유지) | https://ualinkconsortium.org/ |
| 7b | 1.0: 레인당 200G, 최대 1,024 가속기 | ✅ | 200GT/s(신호 212.5GT/s), 10비트 식별자 | https://www.businesswire.com/news/home/20250408050548/en/UALink-Consortium-Releases-the-Ultra-Accelerator-Link-200G-1.0-Specification |
| 7c | 2.0 규격 2026-04-07 | ✅ | | https://www.networkworld.com/article/4155357/new-v2-ualink-specification-aims-to-catch-up-to-nvlink.html |
| 7d | 회원 85곳 이상 | ⚠️ | 2025-04 숫자(표 A-9) | 위 1.0 보도자료 |
| 7e | 네이티브 UALink 스위치 출하 업체 없음, 2027 | ✅ | Network World(4월): 1.0 제품 아직 없음. 아스테라: 2027 첫 배치 | 위 |
| 7f | ESUN 이름·참여 | ⚠️ | Ethernet for Scale-Up Networking(OCP). 2025-10 출범(표 A-3) | https://www.opencompute.org/news/introducing-esun-advancing-ethernet-for-scale-up-ai-infrastructure-at-ocp/ |
| 7g | NVLink 6 GPU당·NVL72 대역폭 | ⚠️ | 표 A-12 | https://www.nvidia.com/en-us/data-center/nvlink/ |
| 8 | 엔비디아 CEO | ✅ | 11/12 전후 사임 → 11/17 콜에서 이사회 '복귀 의사 없음' → **11/23** 공식 복귀 발표, 크레스는 CFO 로 복귀. 오늘 기준 CEO = 젠슨 황 | https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director |
| 9a | 루멘텀·코히런트 각 20억 달러(2026-03) | ✅ | 표 A-7 | https://nvidianews.nvidia.com/news/nvidia-announces-strategic-partnership-with-lumentum-to-develop-state-of-the-art-optics-technology , https://www.bloomberg.com/news/articles/2026-03-02/nvidia-to-invest-4-billion-in-data-center-optics-companies |
| 9b | CPO 출하 | ⚠️ | 표 A-8. 3.5배 전력 효율 등은 회사 주장. 브로드컴 '소량 출하'는 이번에 따로 확인 못 함(⚠️ 유지) | https://www.nvidia.com/silicon-photonics/ |
| 9c | AMD Helios | ✅(+갱신) | 완전 양산, 3분기 말 출하 시작·2027 증가(AMD Advancing AI 2026) — 팩트시트 '2026 하반기 예정'을 '출하 시작'으로 갱신 | https://www.itpro.com/uk/infrastructure/amd-advancing-ai-2026-helios-on-the-rise-with-launch-of-new-instinct-gpus |

## C. 증거보다 나간 문장과 고친 문장 (제안)

| 대본 줄 | 현재 | 제안 |
|---|---|---|
| 9 | 업계가 "컴퓨트 중심의 수직 스택에서, 네트워크 중심의 접근으로" 옮겨 가고 있다고요. | 업계가 "컴퓨트 중심의 수직 스택에서, 네트워크 중심의 **전체적인** 접근으로" 옮겨 가고 있다고요. (선택) |
| 30 | 한 랙 72개 GPU를 초당 수백 테라바이트로 잇습니다. | 최신 세대는 한 랙 72개 GPU를 초당 200테라바이트가 넘는 속도로 잇습니다. |
| 47 | 2.0 규격이 올해 4월 나왔고 회원사는 85곳이 넘습니다. | 2.0 규격이 올해 4월 나왔고, 회원사는 지난해 이미 85곳을 넘었습니다. |
| 49 | 브로드컴의 스위치 제품 담당자는 지난해 7월 이렇게 말했습니다. "UALink는 어디로도 가지 않을 것"이라고요. | 브로드컴의 스위치 제품 담당자는 지난해 7월 이렇게 말했습니다. "UALink는 자리를 잡지 못할 것"이라고요. |
| 49 | 그리고 그들의 스위치 Tomahawk Ultra는 51.2테라비트, 지연 250나노초대로, 같은 72개 GPU를 이을 때 NVLink 5 세대 스위치로는 못 닿는 128개까지 이을 수 있다고 주장합니다. | 그들의 스위치 Tomahawk Ultra는 51.2테라비트, 지연 250나노초대입니다. 한 기술 매체는 엔비디아 72개 GPU 랙과 같은 수의 스위치로 128개까지 이을 수 있다고 계산했습니다. |
| 51 | 여기에 올해 메타와 마이크로소프트가 밀고, 엔비디아까지 이름을 올린 ESUN이 겹칩니다. | 여기에 지난해 가을 메타와 마이크로소프트가 이끌고, 브로드컴과 엔비디아까지 이름을 올린 ESUN이 겹칩니다. |
| 65 | 마벨은 랙 안 광 연결 매출이 지금은 사실상 0에 가깝지만 2028 회계연도 말에 연 10억 달러 규모가 될 거라고 했습니다. | 마벨은 랙 안 광 연결 매출이 2028 회계연도 말까지 연 10억 달러 규모를 넘을 거라고 했습니다. |
| 65 | 'CPO' 방식은 엔비디아가 올해 양산을 시작했고 브로드컴도 소량을 내보냈습니다. | 'CPO' 방식은 엔비디아가 올해 이더넷 스위치를 양산 단계에 올렸다고 밝혔고, 브로드컴도 소량 출하를 시작했다는 보도가 있습니다. |
| 65 | …엔비디아가 올해 3월 두 회사에 각각 20억 달러를 투자하며 구매 계약을 맺었다는 보도가 있습니다. 마벨이 루멘텀을 약 1,150억 달러 규모의 주식 교환으로 인수한다는 보도도 같은 흐름입니다. 이 인수는 마벨 원문으로 최종 확인이 필요하다고… | …엔비디아는 올해 3월 두 회사에 각각 20억 달러를 투자하고 수십억 달러어치를 사겠다고 약속했습니다. 11월에는 마벨이 루멘텀을 기업가치 약 1,150억 달러, 전액 주식 교환으로 인수하겠다고 발표했습니다. (마지막 '확인 필요' 문장 삭제) |
| 75 | 2027년 AI 네트워킹 매출을 35억에서 70억 달러로 두 배로 본다고 했습니다. | AI 네트워킹 매출이 올해 약 35억 달러에서 내년 약 70억 달러로 두 배가 될 거라고 했습니다. |
| 86 | 지금 랙 규모로 대량 출하되는 랙 안 규격은 NVLink 하나이고, UALink 스위치는 2027년, 아리스타의 ESUN 제품은 시범이 2027년 양산이 2028년입니다. | 지금 랙 규모로 대량 출하되는 랙 안 규격은 NVLink 하나입니다. AMD Helios와 브로드컴 Tomahawk Ultra처럼 이더넷 쪽 첫 출하는 막 시작됐지만, 네이티브 UALink 스위치는 2027년, 아리스타의 ESUN 제품은 시범 2027년·양산 2028년입니다. |

## D. 남은 일
1. 브로드컴 4분기 FY26(12/9 ET 장 마감 뒤) 발표 반영 — AI 매출 실제치와 AI 네트워킹 언급.
2. 아리스타 발언은 IR 콜 녹취(원문)로 한 번 더 — 지금은 SiliconANGLE 보도 기준.
3. 크레도 'AEC 약 100만 개'·브로드컴 CPO '소량 출하'는 회사 원문 미확인(⚠️ 유지).
4. NVLink 6 숫자는 엔비디아 페이지끼리 다름 → 대본에서 구체 숫자 대신 '200TB/s 이상' 권장.
