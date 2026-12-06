# 대본 v2 (칩 한정) — AI 칩은 언제까지 모자랄까: 무엇이 막고, 누가 푸나

2026년 12월 6일 기준 · 말투 '~습니다' · 🎙 = 내레이션 · 🎬 = 원본 발언(영어 원문 + 한글 자막) · 🖼 = 화면(박자가 하는 일)
범위: **칩만** — 설계 → 웨이퍼 찍기(파운드리·EUV) → 메모리(HBM) → 포장·연결 → 칩 자체의 미래. 전력·데이터센터·랙·모델 값은 다루지 않음(→ AI 병목 편 보완: `inbox/research/ai-bottleneck-supplement-20261206.md`).
원문 전체는 `01_research/bites.md`. 숫자 옆 [n] 은 팩트시트 번호. v1(인프라 전반)은 `script_v1_infra.md`.

---

## 열기

**1. 🎬 딜런 파텔 — "2028~29년엔 맨 아래 칸, ASML"** (dp_a 00:34:34 장, B2)
🎙 지난 3월, 반도체 조사 회사 세미애널리시스의 딜런 파텔은 드와케시 파텔의 팟캐스트에서, 몇 년 뒤 AI 를 키우는 걸 무엇이 막을지 이렇게 답했습니다.
🎬 "To scale compute further, there are different bottlenecks this year and next year, but ultimately by 2028 or 2029, the bottleneck falls to the lowest rung on the supply chain, which is ASML. ASML makes the world's most complicated machine: an EUV tool. The selling price for those is $300-400 million. Currently, they can make about 70. Next year, they'll get to 80. Even under very aggressive supply chain expansion, they only get to a little bit over 100 by the end of the decade."
 → "컴퓨트를 더 키우는 데 올해와 내년엔 다른 병목들이 있지만, 결국 2028년이나 2029년엔 병목이 공급망의 맨 아래 칸, ASML 로 떨어집니다. ASML 은 세계에서 가장 복잡한 기계, EUV 장비를 만듭니다. 한 대에 3~4억 달러입니다. 지금은 한 해 약 70대를 만들 수 있고, 내년엔 80대. 공급망을 아주 공격적으로 늘려도 2030년쯤 100대를 조금 넘는 정도입니다."
🖼 근거 — 원본 발언.

**2. 🎙 부딪힘**
🎙 칩을 찍는 기계가 한 해 100대 남짓이면, AI 칩은 그보다 빨리 늘 수 없다는 말입니다. 그런데 한 달여 뒤, 같은 팟캐스트에 AI 칩을 가장 많이 파는 회사의 수장이 나왔습니다. 드와케시가 메모리도 로직 칩도 결국 EUV 에 막혀 있는데, 그 장비를 어떻게 해마다 두 배로 늘리느냐고 묻자,
🖼 마디 — 'EUV 장비 한 해 100대 남짓(딜런)' 막대 하나 → 그 위에 드와케시의 질문 한 줄이 생김.

**3. 🎬 젠슨 황 — "어떤 병목도 2~3년을 넘지 않는다"** (jensen 첫 장, J2)
🎙 당시 엔비디아 CEO 였던 젠슨 황의 답입니다.
🎬 Huang: "None of that is impossible to scale quickly. All of that is easy to do within two or three years. You just need a demand signal. Once you can build one, you can build ten, and once you can build ten, you can build a million. These things are not hard to replicate." — Dwarkesh: "How far down the supply chain do you go? Do you go to ASML and say, "Hey, if I look out three years from now, for Nvidia to be generating two trillion a year in revenue, we need way more EUV machines"?" — Huang: "Some of them I have to directly, some of them indirectly, and some of them… If I can convince TSMC, ASML will be convinced. We have to think about the critical pinch points. But if TSMC is convinced, you'll have plenty of EUV machines in a few years. My point is that none of the bottlenecks last longer than a couple of years, two, three years, none of them." […] — Dwarkesh: "Interesting. I feel like I have guests tell me the exact opposite thing sometimes."
 → "그 어느 것도 빨리 늘리지 못할 게 없습니다. 2~3년 안이면 다 쉽게 됩니다. 수요 신호만 있으면 됩니다. 하나를 만들 수 있으면 열 개를 만들 수 있고, 열 개를 만들 수 있으면 백만 개도 만듭니다. 따라 만들기 어려운 게 아닙니다." — "공급망을 어디까지 내려가세요? ASML 에 가서 '3년 뒤 엔비디아가 한 해 2조 달러를 벌려면 EUV 장비가 훨씬 더 필요하다'고 말하나요?" — "직접 해야 하는 것도 있고, 간접적인 것도 있고… TSMC 를 설득하면 ASML 도 설득됩니다. 결정적인 길목을 생각해야 하죠. TSMC 가 설득되면 몇 년 안에 EUV 장비는 넉넉해질 겁니다. 제 말은, 어떤 병목도 2~3년을 넘게 가지 않는다는 겁니다. 하나도요." […] — "흥미롭네요. 출연자들이 가끔 저한테 정반대 이야기를 하거든요."
🖼 근거 — 원본 발언. 라벨: 엔비디아는 칩을 파는 쪽(병목이 풀린다고 말할 이해관계).

**4. 🎙 질문**
🎙 한 사람은 기계 100대 남짓이 2030년까지의 천장이라고 하고, 한 사람은 수요 신호만 있으면 2~3년 안에 풀린다고 합니다. 엔비디아의 GPU 든, 구글의 TPU 든, AI 칩은 결국 같은 공장과 같은 기계를 거칩니다. 그래서 질문은 하나입니다. AI 칩은 언제까지 모자랄까. 무엇이 막고 있고, 누가 그걸 풀까.
🖼 마디 — 질문 한 줄.

---

## 쌓기

### 0장. 칩 한 개가 만들어지는 길

**5. 장 표지** (사진: 인텔 공장 견학 장면)
🎙 먼저, AI 칩 하나가 어떤 칸을 거쳐 만들어지는지부터 보겠습니다.

**6. 🎙 설명: 네 칸**
🎙 AI 칩은 네 칸을 거칩니다. 첫째, 설계. 엔비디아, 구글, 브로드컴 같은 회사가 회로를 그립니다. 둘째, 찍기. 대만 TSMC 같은 공장이 그 회로를 동그란 실리콘 판, 웨이퍼 위에 빛으로 수십 층 찍습니다. 셋째, 메모리. 계산할 숫자를 담아 둘 메모리 칩을 따로 만듭니다. 넷째, 포장. 계산 칩과 메모리를 판 하나 위에 나란히 붙여 한 덩어리로 만듭니다. TSMC 의 코워스가 대표적인 포장 공정입니다.
🖼 이해 — 왼쪽에서 오른쪽으로 네 칸이 말하는 순간 하나씩: 설계 도면 → 웨이퍼에 빛이 내려와 층이 쌓임 → 메모리 칩이 층층이 → 계산 칩 옆에 메모리가 붙어 완성 칩. 칸 아래 회사 이름(설계: 엔비디아·구글·브로드컴 / 찍기: TSMC·삼성전자·인텔 / 메모리: SK하이닉스·삼성전자·마이크론 / 포장: TSMC). 구석 뜻 카드: 웨이퍼 = 칩을 찍는 동그란 실리콘 판.

**7. 🎙 의문 → 설명: 몰려들면 풀린다, 그런데 속도가 칸마다 다르다**
🎙 젠슨 황 말대로 수요 신호만 있으면 다 늘릴 수 있다면, 모든 칸이 금방 풀려야 하지 않을까요.
🎙 늘릴 수 있느냐와 얼마나 걸리느냐는 다른 문제입니다. 칸마다 늘리는 데 걸리는 시간이 다릅니다. 젠슨 황 말로는 포장은 업계가 2년 동안 몰려들어 몇 배로 늘렸습니다. 하지만 칩을 찍는 새 공장은 짓는 데 2~3년이 걸리고[3], 그 공장에 넣을 장비는 오늘 대량으로 주문해도 받는 데만 18개월이 걸린다고 인텔 CTO 는 말합니다[11]. 돈과 사람이 몰려도 이 시간은 쉽게 줄지 않습니다. 적어도 인텔 CTO 와 딜런은 그렇게 봅니다.
🎙 그래서 몰려들어도 가장 늦게 풀리는 칸이, 마지막까지 남는 병목이 됩니다.
🖼 이해 — 네 칸 위로 '늘리는 데 걸리는 시간' 막대가 말하는 순간 하나씩 자람: 포장(2년 새 몇 배, 젠슨 황) · 칩 공장 건물(2~3년) · 공장 장비(주문 뒤 18개월 + 공장). 마지막 문장에서 가장 긴 막대에 테두리. 구석 뜻 카드: 리드타임 = 주문하고 받기까지 걸리는 시간.
> 💬 '가장 늦게 풀리는 칸이 남는다'는 이 채널의 정리(가설) — 닫기에서 밝힘.

### 1장. 찍기 — 웨이퍼를 찍는 기계

**8. 장 표지** (사진: 딜런 파텔 대담 장면)
🎙 가장 긴 막대, 칩을 찍는 기계부터 보겠습니다.

**9. 🎙 설명: EUV 가 무엇인가**
🎙 회로 선이 가늘수록 칩 하나에 더 많은 계산을 넣을 수 있습니다. 가장 앞선 칩을 대량으로 찍으려면 극자외선, EUV 라는 아주 짧은 빛이 있어야 하고, 이 장비를 상용으로 만드는 회사는 세계에 네덜란드 ASML 하나입니다[13].
🖼 이해 — 웨이퍼 위에 층이 한 장씩 쌓이다 가장 가는 층들에서 빛이 'EUV' 로 바뀜 → 장비 옆에 'ASML(네덜란드) 한 곳'. 구석 뜻 카드: EUV 노광 = 아주 짧은 빛으로 가장 가는 회로를 찍는 장비.

**10. 🎙 의문 → 설명: 기계 몇 대가 정말 그렇게 중요한가**
🎙 대당 수억 달러라 해도, 기계 몇 대가 AI 전체를 막는다는 게 맞을까요.
🎙 딜런의 계산은 이렇습니다. 대략 원자력 발전소 한 기만큼의 전기, 1기가와트를 쓰는 AI 칩을 찍으려면 EUV 장비 약 3.5대가 한 해 내내 돌아야 합니다. 장비 값은 약 12억 달러. 그 칩들로 1기가와트 데이터센터를 다 갖추는 데는 약 500억 달러가 듭니다[6].
🎙 작은 추 하나가 큰 저울을 받치고 있는 셈입니다. 그리고 그 추는 돈을 더 준다고 금방 늘지 않습니다.
🖼 이해 — 저울(★기억할 장면): 왼쪽 접시에 작은 장비 3.5대(12억 달러), 오른쪽에 1기가와트 분 AI 칩·데이터센터(500억 달러) — 작은 쪽이 받침대. 라벨: 딜런 파텔(세미애널리시스) 추정.

**11. 🎬 딜런 파텔 — "자이스의 거울은 수공예"** (dp_a, B4 중)
🎙 왜 금방 늘지 않을까요. 딜런은 장비 안의 거울을 짚었습니다.
🎬 "Each of these tools has, I think, 18 of these lenses, effectively. They are multilayer mirrors, which are perfect layers of molybdenum and ruthenium, if I recall correctly, stacked on top of each other in many layers, and then the light bounces off of it perfectly. […] Any defect in these super thinly deposited stacks will mess it up. Any curvature issues will mess it up. There are a lot of challenges with scaling the production. It's quite artisanal in this sense because you're not making tens of thousands of these a year, you're making hundreds, you're making thousands."
 → "제 생각엔 장비마다 이런 렌즈가 사실상 18장쯤 들어갑니다. 제 기억이 맞다면 몰리브덴과 루테늄을 완벽한 층으로 여러 겹 쌓은 다층 거울이고, 빛이 거기서 완벽하게 튕겨 나갑니다. […] 아주 얇게 쌓은 층에 결함이 하나라도 있으면 망가집니다. 굽은 정도가 조금만 틀려도 망가집니다. 생산을 늘리기가 아주 어렵습니다. 한 해 수만 장이 아니라 수백, 수천 장을 만드는 거라 꽤 수공예에 가깝습니다."
🖼 근거 — 원본 발언.

**12. 🎙 설명: 거울을 만드는 회사**
🎙 이 거울은 독일 칼 자이스가 만듭니다. 장비 한 대를 더 만들려면 거울 공장도, 그 거울을 다듬을 숙련공도 함께 늘어야 합니다.
🖼 이해 — EUV 장비 단면에서 빛이 거울 여러 장에 차례로 튕김 → 거울 하나 확대 → 겹겹의 얇은 층 → 한 층에 흠집 하나가 생기면 빛이 흩어짐. 라벨: 칼 자이스(독일).

**13. 🎬 인텔 CTO 푸시카 라나데 — "10배는 안 되고 2배"** (intel 00:48:00 장, I1)
🎙 칩을 직접 찍는 쪽도 같은 말을 합니다. 10월 공개된 인텔 공장 견학 편에서, 드와케시 파텔이 인텔 CTO 푸시카 라나데에게 물었습니다.
🎬 Dwarkesh: "Are there enough tools in the world so you could 10X the amount of wafers you're producing at the leading edge?" — Ranade: "Not 10X, but probably 2X, yes." — Dwarkesh: "That's quite interesting, because the AI industry for a decade has been 3Xing compute year over year. You're saying that just can't continue." — Ranade: "Unless the entire supply chain — starting from the equipment suppliers, their suppliers, their sub-suppliers — unless everybody produces more, you can't increase the output."
 → "세상에 장비가 충분해서 최첨단 웨이퍼를 10배로 늘릴 수 있나요?" — "10배는 안 되고, 아마 2배는 됩니다." — "흥미롭네요. AI 업계는 10년 동안 컴퓨트를 해마다 3배로 늘려 왔는데, 그게 계속될 수 없다는 거군요." — "장비 회사부터 그 협력사, 그 아래 협력사까지 모두가 더 만들지 않으면 생산을 늘릴 수 없습니다."
🖼 근거 — 원본 발언.

**14. 🖼 확인 — ASML 본인의 말** (원문 확대: ASML 2026년 3분기 실적 발표문, 2026-10-14)
🎙 장비를 만드는 ASML 도 인정합니다. 올해 일반 EUV 생산 능력은 약 65대, 2027년에 30%를 더한다고 했는데, 10월에는 이렇게 적었습니다. 2027년과 2028년에 계획한 공급으로는 고객의 수요를 다 맞추지 못할 것이라고요[32].
🖼 근거 — 발표문 원문 확대, 해당 문장 테두리 + 한글 뜻.

**15. 🎙 설명: 자리 다툼**
🎙 모자라면 줄이 생깁니다. 딜런에 따르면 엔비디아는 취소할 수 없는 주문을 구글·아마존보다 훨씬 먼저 넣었고, TSMC 는 뒤늦게 온 구글에 2026년엔 더 줄 물량이 거의 없다고 했다고 합니다[12]. 칩을 찍는 칸이 좁을수록, 먼저 줄을 선 회사가 이깁니다.
🖼 이해 — TSMC 창구 앞 줄: 엔비디아(앞, '취소 불가 주문') → 구글·아마존이 뒤에 붙고 '2026년 여유 거의 없음' 꼬리표. 라벨: 딜런 파텔이 전한 말.

### 2장. 메모리 — 칩 옆에 쌓는 기억 장치

**16. 장 표지** (사진: 인텔 CTO 장면)
🎙 두 번째 칸, 메모리입니다.

**17. 🎙 설명: AI 칩은 왜 메모리를 먹나**
🎙 AI 칩 바로 옆에는 메모리를 여러 층 쌓아 붙입니다. 고대역폭 메모리, HBM 이라고 합니다. AI 가 긴 글을 한 번에 읽고 오래 기억할수록 옆에 담아 둘 것이 늘어납니다.
🎙 게다가 HBM 은 같은 넓이의 웨이퍼에서 일반 D램보다 담는 양이 3~4배 적습니다[16]. 같은 양을 담으려면 웨이퍼를 그만큼 더 먹습니다.
🖼 이해 — GPU 칩 옆에 메모리 판이 한 층씩 쌓여 올라감 → 웨이퍼 한 장을 두 갈래로: 일반 D램은 칸이 촘촘, HBM 은 같은 넓이에 칸이 3~4배 적음. 구석 뜻 카드: HBM = 칩 바로 옆에 층층이 쌓은 빠른 메모리.

**18. 🎬 인텔 CTO 라나데 — "지금은 메모리 부족이 더 크다"** (intel 00:53:14 장, I3)
🎙 올해 중반, 메모리를 만들지 않는 인텔의 CTO 는 이렇게 봤습니다.
🎬 "But today, the world will eat up as much compute as can possibly be made, and it'll eat up as much memory as can possibly be made. I would argue that the supply crunch is larger for memory today than it is for compute."
 → "오늘날 세상은 만들 수 있는 만큼의 컴퓨트를 다 먹어 치울 것이고, 만들 수 있는 만큼의 메모리도 다 먹어 치울 겁니다. 저는 지금 공급 부족이 컴퓨트보다 메모리 쪽이 더 크다고 봅니다."
🖼 근거 — 원본 발언.

**19. 🎬 딜런 파텔 — "장비를 넣을 곳이 없다"** (dp_a 01:16:01 장, B5)
🎙 메모리 회사들은 왜 미리 공장을 짓지 않았을까요.
🎬 "It took so long for what was obvious: long context means the KV cache gets bigger, you need more memory. Half the cost of accelerators is memory. Of course they're going to start going crazy on it. It took a year for that to actually reflect in memory prices. Once memory prices reflected that, it took another three to six months for the memory vendors to start building fabs. Those fabs take two years to build. So we won't have really meaningful fabs to even put these tools in until late 2027 or 2028. […] So why can't we build more capacity? There's nowhere to put the tools."
 → "뻔한 일이 반영되기까지 너무 오래 걸렸습니다. 문맥이 길어지면 기억해 둘 것이 커지고, 메모리가 더 필요합니다. 가속기 원가의 절반이 메모리입니다. 당연히 다들 메모리에 몰려들죠. 그게 메모리 값에 반영되기까지 1년이 걸렸고, 값이 오른 뒤 메모리 회사들이 공장을 짓기 시작하기까지 또 3~6개월이 걸렸습니다. 그 공장은 짓는 데 2년입니다. 그래서 장비를 넣을 의미 있는 공장조차 2027년 말이나 2028년까지는 없습니다. […] 왜 더 못 늘리냐고요? 장비를 넣을 곳이 없습니다."
🖼 근거 — 원본 발언.

**20. 🎙 설명: 몰려들었는데 왜 늦나 → 그 메모리는 어디서 오나**
🎙 메모리에도 업계가 몰려들었습니다. 다만 값이 오르고, 공장을 짓기로 하고, 공장이 서기까지 순서대로 시간이 쌓였습니다. 몰려드는 것과 풀리는 것 사이에 2년 넘는 틈이 있는 겁니다.
🎙 새 공장이 없으니 메모리는 다른 데서 끌려옵니다. 스마트폰입니다. IDC 는 12월, 올해 스마트폰 판매가 14% 줄 것이고 메모리 부족이 주된 이유라고 봤습니다[41]. 그리고 SK하이닉스는 10월 실적 발표에서 2029년까지 D램과 HBM 물량이 사실상 다 팔렸다고 했습니다[33]. 딜런은 메모리 회사들이 값을 아주 빨리 올린다고 했습니다[18]. 지금 가장 좁은 칸이 메모리라는 신호입니다. 이 칸의 열쇠는 SK하이닉스, 삼성전자, 마이크론 세 회사가 쥐고 있습니다.
🎙 그런데 그 새 공장이 서는 2027년 말, 공장에 넣을 장비는 ASML 말로 모자랍니다. 메모리 칸이 풀리는 자리에서 찍는 기계 칸이 이어받는 셈입니다(가설). 메모리도 결국 같은 EUV 장비로 찍기 때문입니다.
🖼 이해 — 시간선 위에 '값 오름(1년) → 착공 결정(3~6개월) → 공장(2년)' 이 차례로 늘어서며 끝이 2027 말~28에 닿음 → 메모리 칩 더미가 휴대폰 쪽에서 AI 칩 쪽으로 쓸려 감(휴대폰 막대 -14%) → 세 회사 이름 → 시간선 끝 '2027 말 새 공장' 옆에 'EUV 장비 부족(ASML, 2027·28)' 칸이 겹쳐 붙음(가설 표시).

### 3장. 포장 — 칩과 칩을 붙이는 기술

**21. 장 표지** (사진: 젠슨 황 대담 장면)
🎙 세 번째 칸은 포장입니다. 젠슨 황이 이미 풀린 병목의 예로 든 칸입니다.

**21-1. 🎬 젠슨 황 — "업계가 몰려들었다"** (jensen 첫 장, J1)
🎬 "If we're too far apart, if one particular component is too far away, the industry swarms it. For example, notice people aren't talking very much about CoWoS anymore. The reason for that is because for two years we swarmed the living daylights out of it. We doubled, doubled, doubled on several doubles. Now I think we're in fairly good shape."
 → "어떤 부품 하나가 너무 뒤처지면 업계가 거기로 몰려듭니다. 요즘 코워스 얘기가 별로 안 나오는 걸 보세요. 2년 동안 거기에 죽어라 몰려들었기 때문입니다. 두 배, 두 배, 또 두 배로 늘렸습니다. 이제는 꽤 괜찮은 상태라고 봅니다."
🖼 근거 — 원본 발언.

**22. 🎙 설명: 계산보다 길목**
🎙 젠슨 황의 논리는 이렇습니다. 모자란 칸에는 주문과 값이 몰리고, 그 주문이 TSMC 를 거쳐 장비 회사까지 내려가면 몇 년 안에 늘어난다. 코워스가 그 증거입니다. 포장은 2년 새 몇 배로 늘었습니다.
🖼 이해 — 주문 화살표가 엔비디아 → TSMC → 장비 회사로 내려가고, 포장 라인 막대가 2배·2배·2배로 자람. 라벨: 젠슨 황의 설명.
🎙 그런데 포장이 왜 이렇게 중요해졌는지는 칩의 모양에서 나옵니다. 칩을 가로세로 두 배로 키우면 계산하는 넓이는 네 배가 되지만, 데이터가 드나드는 가장자리는 두 배만 늘어납니다[29]. 계산은 빨라지는데 길목이 따라오지 못합니다. 그래서 칩 하나를 키우는 대신, 여러 칩을 바짝 붙여 하나처럼 쓰고, 그 사이를 촘촘히 잇는 쪽으로 갑니다. 그게 포장 기술입니다.
🖼 이해 — 정사각형 칩이 가로세로 2배로 커지며 넓이 칸이 4배로 차오르고, 테두리의 문(입출구)은 2배만 생김 → 문 앞에 데이터 점들이 줄을 섬 → 칩 둘을 바짝 붙이자 맞닿은 면 전체가 문이 됨.

**23. 🎬 타일러 오스본 — "연결 간격은 더 줄어든다"** (intel 00:43:53 장, I5)
🎙 인텔에서 칩을 붙이는 기술을 개발하는 타일러 오스본은 그 간격이 얼마나 좁혀지고 있는지 이렇게 설명했습니다.
🎬 "Historically, like we were saying, 15 years ago first-level interconnect was 130-150 micrometer pitch. Today in HVM, we're doing 25 micrometer pitch in Foveros. Here we're doing sub-10, but there's already been literature out there. […] There was a paper there this year showing reliability data on a 0.45 micron pitch hybrid bonded device. So you can imagine that's a whole other order of magnitude in density again from where we are right now in HVM. That scalability has already been proven. So I see a long runway there."
 → "15년 전에는 칩을 잇는 첫 단계 연결의 간격이 130~150마이크로미터였습니다. 지금 양산에서는 포베로스로 25마이크로미터를 합니다. 여기서는 10 미만을 하고 있고, 이미 논문들도 나와 있습니다. […] 올해는 0.45마이크로미터 간격으로 하이브리드 본딩한 소자의 신뢰성 자료를 보인 논문이 있었습니다. 지금 양산보다 밀도가 또 한 자릿수 더 올라간다는 뜻입니다. 늘릴 수 있다는 건 이미 증명됐습니다. 갈 길이 깁니다."
🖼 근거 — 원본 발언.

**24. 🎙 설명: 간격이 줄면 길목이 넓어진다**
🎙 간격이 5분의 1로 줄면, 같은 넓이에 놓을 수 있는 연결은 25배가 됩니다. 칩을 더 찍지 않고도 길목을 넓히는 방법입니다. 하이브리드 본딩은 칩과 칩을 납땜 없이 구리끼리 바로 붙이는 방법인데, 메모리 회사들도 HBM 을 20층 넘게 쌓으려고 이 기술을 개발하고 있습니다. 다만 아직 양산 전입니다[43].
🖼 이해 — 두 칩 사이 접점이 130 → 25(양산) → 0.45(연구 논문, 양산 아님) 로 줄며 같은 면적에 점이 빽빽해짐('5분의 1 → 25배' 예시 표시). 구석 뜻 카드: 하이브리드 본딩 = 칩과 칩을 납 없이 구리끼리 바로 붙이기.

### 4장. 칩 자체를 바꾼다 — 같은 기계로 더 많이

**25. 장 표지** (사진: 인텔 공장 견학 장면)
🎙 기계를 금방 늘릴 수 없다면 남는 길은 하나입니다. 같은 기계로 더 많이, 더 좋은 칩을 찍는 것.

**26. 🎙 설명: 트랜지스터를 바꾼다**
🎙 칩 속 트랜지스터는 전기가 흐르는 통로와 그 흐름을 막고 여는 문으로 되어 있습니다. 문이 통로를 위에서만 누르던 것이, 세 면을 감싸게 됐고, 이제는 네 면을 다 감쌉니다. 게이트 올 어라운드라고 합니다. 문이 꽉 쥘수록 작게 만들어도 전기가 덜 샙니다.
🎙 다음은 전기를 넣는 선을 칩 뒷면으로 돌리는 것입니다. 앞면에는 신호선만 남아 더 촘촘하게 그릴 수 있습니다. 그다음은 트랜지스터를 위아래로 포개는 것인데, 같은 넓이에 원리상 두 배를 넣을 수 있습니다. 이건 아직 연구 단계입니다[44].
🖼 이해 — 통로 위 문이 한 면 → 세 면 → 네 면으로 감싸며 새던 전기 점이 줄어듦 → 칩을 뒤집자 전기선이 뒷면으로 내려가고 앞면이 비어 촘촘해짐 → 트랜지스터 두 개가 위아래로 포개짐('원리상 2배'). 구석 뜻 카드: 게이트 올 어라운드 = 문이 통로를 사방에서 감싸는 트랜지스터.

**27. 🎬 크리스 오스 — "같은 장비로 다른 결론"** (intel 00:13:13 장, I7)
🎙 이 선택이 기계를 쓰는 방식까지 바꿉니다. 인텔에서 양산 공정 개발을 이끄는 크리스 오스의 설명입니다.
🎬 "High-NA's a good example of where, because of the architecture of our technology versus TSMC's, we make different conclusions off of the same tool set. We use backside power. That means that you actually alleviate some of the pitch requirements you have on the front side. That allows you to print that directly with High-NA. TSMC has to run tighter pitches because they don't have backside power, and they can't do that with High-NA, so they have to use double patterning EUV. So for them, it's not very helpful. For us, it is very helpful."
 → "하이NA 가 좋은 예입니다. 우리 기술 구조가 TSMC 와 달라서, 같은 장비를 두고 다른 결론을 냅니다. 우리는 뒷면 전력을 씁니다. 그러면 앞면의 간격 요구가 조금 느슨해지고, 그걸 하이NA 로 한 번에 찍을 수 있습니다. TSMC 는 뒷면 전력이 없어서 더 촘촘한 간격으로 가야 하고, 그건 하이NA 로도 안 돼서 EUV 를 두 번 찍어야 합니다. 그러니 그쪽엔 별 도움이 안 되고, 우리에겐 아주 도움이 됩니다."
🖼 근거 — 원본 발언. 라벨: 인텔 쪽 설명(TSMC 의 견해 아님).

**28. 🎙 설명: 하이NA — 한 번에 더 가늘게**
🎙 하이NA 는 ASML 의 새 EUV 장비로, 한 번에 더 가는 선을 찍습니다. 대신 값은 일반 EUV 의 약 두 배입니다[13]. 두 번 찍던 것을 한 번에 찍으면 기계 시간을 아낍니다. 기계가 모자란 시대에는, 기계를 몇 번 거치느냐가 곧 생산량입니다. 다만 인텔도 다음 공정인 14A 에서 하이NA 를 고객마다 정하는 선택 사항으로 남겨 두었습니다. 복잡함도 함께 늘기 때문입니다.
🖼 이해 — 같은 회로를 일반 EUV 는 두 번(두 번째 빛이 사이를 메움), 하이NA 는 한 번에 찍음 → 장비 앞 대기 줄이 짧아짐. 라벨: 인텔·TSMC 의 선택이 다름.

**29. 🎬 크리스 오스 — "열이 한계"** (intel 00:19:20 장, I6)
🎙 그렇다면 위로 계속 쌓으면 될까요. 같은 사람이 한계를 짚었습니다.
🎬 "There are three things you have when you try to say, "Hey, what limits compute?" It's how fast can you do the switch, so the frequency of the device. How much power does it take in order to do that switch, so the power efficiency of it. The third one is, how do you dissipate the heat that was generated by doing that switch? […] It is a limiter, and it will be a limiter, but again, these are problems that we can go solve."
 → "무엇이 계산을 막느냐고 물으면 세 가지가 있습니다. 스위치를 얼마나 빨리 켜고 끄느냐, 즉 소자의 속도. 그 스위치에 전기가 얼마나 드느냐, 즉 전력 효율. 셋째는 그 스위치가 낸 열을 어떻게 빼내느냐입니다. […] 열은 한계이고, 앞으로도 한계일 겁니다. 하지만 풀 수 있는 문제입니다."
🖼 근거 — 원본 발언.

**30. 🎙 설명: 쌓을수록 뜨거워진다**
🎙 칩을 층층이 쌓으면 가운데 층의 열은 빠져나갈 길이 좁아집니다. 그래서 칩의 미래는 얼마나 촘촘히 찍느냐만이 아니라, 쌓은 칩의 열을 얼마나 빼내느냐에도 달려 있습니다.
🖼 이해 — 층층이 쌓인 칩 단면에서 가운데 층이 붉게 달아오름 → 열이 빠져나갈 화살표가 위아래 끝에서만 나감.

**31. 🖼 중간 정리 — 칸마다 누가 쥐나** (한눈에 보기 카드, 그림 하나: 0장의 네 칸 길)
🎙 지금까지 지나온 칸을 한 장에 놓으면 이렇습니다.
🖼 카드 — 줄은 말하는 순간 하나씩:
 - 찍는 기계 — ASML · 칼 자이스 (2027~28 부족, ASML 본인)
 - 찍기 — TSMC · 삼성전자 · 인텔 (새 공장 2~3년)
 - 메모리 — SK하이닉스 · 삼성전자 · 마이크론 (새 공장 2027 말~28)
 - 포장·연결 — TSMC 코워스 · 인텔 포베로스 · 하이브리드 본딩
 - 설계 — 엔비디아 · 구글 TPU · 브로드컴 · AMD (먼저 줄 선 쪽이 이김)
> 앞 편 연결(화면엔 쓰지 않고 설명란에만): 설계 칸의 맞춤 칩 vs GPU 는 12/1 편, 메모리 고점 논쟁은 12/2 편.

---

## 뒤집기

**32. 🎙 의문**
🎙 여기까지 보면 딜런 쪽이 맞아 보입니다. 장비는 2배, 메모리 공장은 2027년 말. 그런데 딜런 자신도 8월에, 결국은 자본주의가 이 공급을 늘린다고 인정했습니다. 다만 채찍처럼 늦다고요.
🖼 마디 — 앞의 요약 두 칸('장비 ×2' · '메모리 2027 말')이 나란히 → 그 아래 '그런데' 한 줄.

**33. 🎬 딜런 파텔 — "채찍 끝까지 신호가 가는 데 오래 걸린다"** (dp_b 00:07:01 장, B11)
🎬 "But ultimately, yes, capitalism will cause these things to expand. But it's a whip. It takes a long time for the whip signal to get to the tail end of that. The supply chain doesn't react immediately. In fact, you go talk to someone at Carl Zeiss, they're like, "Yeah, yeah, yeah, we need to make 100 EUV tools by the end of the decade." When we had our episode earlier this year, they didn't even think they needed to make that many, enough mirrors to make 100 EUV tools a year. Now they're like, "Okay, we need to do that." But in reality, because of all the economics of what's going on, it should be even more."
 → "결국엔, 네, 자본주의가 이것들을 늘릴 겁니다. 하지만 채찍과 같습니다. 채찍 끝까지 신호가 닿는 데 오래 걸립니다. 공급망은 바로 반응하지 않습니다. 실제로 칼 자이스 사람과 얘기해 보면 '네네, 2030년까지 한 해 EUV 장비 100대 분을 만들어야죠' 합니다. 올해 초 우리가 대담했을 때만 해도 그들은 한 해 100대 분 거울을 만들어야 한다고 생각하지도 않았습니다. 이제는 '좋아요, 그렇게 해야죠' 합니다. 하지만 지금 벌어지는 일의 경제성을 보면 실제로는 그보다 더 많아야 합니다."
🖼 근거 — 원본 발언.

**34. 🖼 확인 — 천장은 계획상 이미 넘었다, 그런데도 모자란다** (원문 확대: ASML 2·3분기 발표문)
🎙 앞에서 본 ASML 발표문에는 문장이 하나 더 있습니다. 2028년에 다시 30% 늘리려던 안을 넘어 더 늘릴 방법을 찾고 있고, 일부 고객은 벌써 2029년, 2030년 물량까지 주문하고 싶어 한다는 겁니다[32].
🎙 계산해 보면 이렇습니다. 올해 약 65대, 2027년 약 85대, 2028년에 다시 30%면 약 110대. 딜런이 3월에 2030년쯤으로 본 '100대 남짓'을 계획상 2년 먼저 넘습니다. 그런데도 ASML 은 2027년과 2028년 공급이 수요를 다 맞추지 못한다고 했습니다.
🖼 근거 → 이해 — 발표문 두 번째 문장 테두리 + 한글 뜻 → 생산 능력 막대 65 → 85 → 약 110(검토안)이 자라며 '딜런 3월: 2030년 100 남짓' 점선을 2028년에 넘음 → 그 위에 'ASML: 2027·28 수요 못 맞춤' 꼬리표. 라벨: 2028은 ASML 검토안, 생산 능력 문장은 일반 EUV 와 DUV 를 함께 가리킴.

**35. 🎙 설명: 두 사람이 정말 갈리는 곳**
🎙 이 사실은 두 사람 모두에게 맞습니다. 젠슨 황 말대로 수요 신호는 ASML 까지 닿았고, ASML 은 딜런의 예상보다 빨리 늘리려 합니다. 하지만 딜런 말대로 그렇게 늘려도 2027년과 2028년은 모자랍니다. 천장이 올라가는 속도보다 수요가 더 빨리 크고 있다는 뜻입니다.
🎙 그러니 두 사람은 업계가 몰려든다는 데는 같습니다. 갈리는 곳은 속도입니다. 젠슨 황은 어떤 병목도 2~3년이면 풀린다고 하고, 딜런은 2028~29년부터 EUV 가 가장 큰 병목이 된다고 합니다. 이 영상은 그 차이가 몰려든 돈이 공급망 맨 끝, 거울을 다듬는 숙련공에게 닿기까지 걸리는 시간에서 나온다고 봅니다. 포장은 손잡이에 가깝고, EUV 거울은 끝이 훨씬 멀다는 게 이 영상의 가설입니다.
🖼 이해 — 채찍 한 줄: 손잡이(AI 회사의 돈) → 엔비디아 → TSMC → ASML → 자이스 거울 → 숙련공. 손잡이에서 출렁임이 출발해 끝으로 갈수록 늦게 도착(시간 눈금). 포장 칸은 손잡이 가까이(2년), EUV 거울은 끝(몇 년). 가운데 한 줄: "갈리는 곳 = 돈이 맨 끝에 닿는 시간" (가설 표시).
> 💬 '채찍 끝까지의 거리'로 두 판단을 잇는 것은 이 채널의 해석(가설).

---

## 닫기

**36. 🎙 답 한 줄** (마디 — 답 한 줄)
🎙 처음 질문으로 돌아가겠습니다. AI 칩은 언제까지 모자랄까.
🎙 이 영상의 가설은 이렇습니다. AI 수요가 지금처럼 커진다면, 지금 가장 좁은 칸은 메모리이고 새 공장이 서는 2027년 말~2028년까지 이어집니다. ASML 본인 말로 2027년과 2028년엔 장비 공급이 수요를 다 맞추지 못하고, 이 칸은 몰려든 돈이 거울 공장까지 닿을 때까지 마지막 칸으로 남을 것으로 봅니다.
🎙 푸는 열쇠는 두 곳에 있습니다. 지금은 SK하이닉스·삼성전자·마이크론의 새 메모리 공장, 그다음은 ASML 과 자이스의 증설입니다. 그사이 TSMC 와 인텔은 트랜지스터를 바꾸고 칩을 촘촘히 붙여, 같은 기계로 더 많이 찍습니다.
🎙 다만 젠슨 황은 어떤 병목도 2~3년을 넘지 않는다고 했습니다. ASML 과 자이스가 수요보다 빨리 늘린다면, 이 병목도 포장처럼 조용히 사라질 수 있습니다.
🖼 마디 — "몰려들어도, 돈이 맨 끝에 닿을 때까지는 모자란다" 한 줄 → 그 아래 조건 한 줄 → '푸는 열쇠' 두 칸(메모리 3사 새 공장 → ASML·자이스 증설)이 차례로, 아래에 'TSMC·인텔: 같은 기계로 더 많이'.

**37. 🖼 versus — 두 의견 맞대기**
🎙 정리하면 두 의견입니다.
🖼 versus 한 장면: 왼쪽 딜런 파텔 "2028~29년 병목은 ASML" (근거: 거울은 수공예, 장비 18개월, ASML 도 2027·28 부족) / 오른쪽 젠슨 황 "어떤 병목도 2~3년을 넘지 않는다 — TSMC 가 설득되면 ASML 도" (근거: 코워스 2년 새 몇 배) / 가운데: 갈리는 곳 — 돈이 공급망 맨 끝에 닿는 시간.

**38. 🎙 볼 신호 하나**
🎙 어느 쪽이 맞는지 먼저 알려 줄 것은 ASML 발표문 하나입니다. 볼 곳은 두 군데입니다. 2028년 증설이 30%를 넘는다고 확정되는지, 그리고 '수요를 다 맞추지 못한다'는 문장이 발표문에서 사라지는지. 그 문장이 사라지면 젠슨 황이, 증설을 늘리고도 남아 있으면 딜런이 맞습니다.
🖼 이해 — ASML 발표문 모양의 카드 한 장에 두 칸이 말하는 순간 하나씩: '2028 증설: 30% 초과 확정?' · '수요 못 맞춤 문장: 사라짐? 남음?' → 아래 갈래 화살표(사라짐 → 젠슨 황 / 남음 → 딜런, 가설 표시).
> 다음 확인: ASML 2026년 4분기 실적(2027년 1월 하순 예정·미공지 — 날짜 나오면 KST 로).

**39. 끝 화면** (outro — 흰 카드)
title: "몰려들어도, 돈이 맨 끝에 닿을 때까지는 모자란다" · sub: "볼 것: ASML 발표문의 '수요를 다 맞추지 못한다' 문장 · 2026년 12월 6일 기준 · 투자 권유가 아닙니다"

---

## 원본 발언 목록 (12개, 장마다 하나 이상)
열기: 딜런 B2 · 젠슨 황 J2(EUV, 2~3년) / 1장: 딜런 B4 · 인텔 CTO I1 / 2장: 인텔 CTO I3 · 딜런 B5 / 3장: 젠슨 황 J1(코워스) · 오스본 I5 / 4장: 오스 I7 · I6 / 뒤집기: 딜런 B11 (+ ASML 발표문 확대 2)
0장은 발언 없음 — 열기의 두 발언(딜런·젠슨 황)이 갈리는 '시간'을 이어서 풀기 때문(`no_bite` 이유).

## v1 → v2 에서 바뀐 것
- 범위를 칩으로: 전력·터빈·랙·데이터센터·모델 값(머스크·나델라·GE·지멘스·IEA·드와케시 글) 삭제 → AI 병목 편 보완 자료로 옮김
- 반대 시각: 머스크(전기) → **젠슨 황(몰려들면 풀린다)** — 같은 대상(칩 공급이 AI 를 막나)을 겨누는 반대 결론
- 뒤집기: 값 → **딜런 본인의 '채찍'과 ASML 의 증설 검토**(천장이 움직인다)
- 새 장: 포장(3장)을 독립, 칩 자체의 미래(4장)에 하이NA·뒷면 전력 원본 추가
- 볼 신호는 그대로(ASML 생산 능력)
