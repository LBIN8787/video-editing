# 발언 원문 (드와케시 팟캐스트 대본에서 줄 그대로 옮김, 2026-12-06 받음)

대본의 줄 앞 화자 줄 포함. 시각은 장 시작 시각만 — 초 단위 구간은 PC 받아쓰기로 정함.

## B1 — 딜런: 병목은 다시 칩으로 (dp_a 00:34:34)
출처 파일 줄: dylan-patel.txt 159 160 161 162 163 164

> 00:34:34 – ASML will be the #1 constraint for AI compute scaling by 2030
>
> I feel like every year the bottleneck for what is preventing us from scaling AI compute keeps changing. A couple years ago it was CoWoS. Last year it was power. You’ll tell me what the bottleneck is this year.
>
> But I want to understand five years out, what will be the thing that is constraining us from deploying the singularity?
>
> Dylan Patel
>
> The biggest bottleneck is compute. For that, the longest lead time supply chains are not power or data centers. They’re actually the semiconductor supply chains themselves. It switches back from power and data centers as a major bottleneck to chips.
>
> In the chip supply chain, there’s a number of different bottlenecks. There’s memory, logic wafers from TSMC, and the fabs themselves. Construction of the fabs takes two to three years, versus a data center which takes less than a year. We’ve seen Amazon build data centers in as fast as eight months. There’s a big difference in lead times because of the complexity of building the fab that actually makes the chips. The tools also have really long lead times.
>

## B2 — 딜런: 2028~29년 맨 아래 칸 ASML (dp_a 00:34:34)
출처 파일 줄: dylan-patel.txt 169 170

> Dylan Patel
>
> To scale compute further, there are different bottlenecks this year and next year, but ultimately by 2028 or 2029, the bottleneck falls to the lowest rung on the supply chain, which is ASML. ASML makes the world’s most complicated machine: an EUV tool. The selling price for those is $300-400 million. Currently, they can make about 70. Next year, they’ll get to 80. Even under very aggressive supply chain expansion, they only get to a little bit over 100 by the end of the decade.
>

## B3 — 딜런: EUV 3.5대가 1GW (dp_a 00:34:34)
출처 파일 줄: dylan-patel.txt 180 181

> An EUV tool can do roughly 75 wafers per hour, and the tool is up roughly 90% of the time. In the end, you need about three and a half EUV tools to do the 2 million EUV wafer passes for the gigawatt. So three and a half EUV tools satisfies a gigawatt.
>
> It’s funny to think about the numbers. What does a gigawatt cost? It costs roughly $50 billion. Whereas what do three and a half EUV tools cost? That’s $1.2 billion. It’s actually quite a lower number, which is interesting to think about. Fifty gigawatts of economic CapEx in the data center, and what gets built on top of that in terms of tokens is even larger. It might be $100 billion worth of AI value into the supply chain, held up by this $1.2 billion worth of tooling that simply cannot expand its supply chain quickly.
>

## B4 — 딜런: 자이스 거울은 수공예 (dp_a)
출처 파일 줄: dylan-patel.txt 207 208 209 210 221

> Let’s talk about the source specifically. What does the source do? It drops these tin droplets. It hits it three subsequent times with a laser perfectly. The first one hits this tin droplet, it expands out. It hits it again, so it expands out to this perfect shape, and then it blasts it at super high power. The tin droplets get excited enough that they release EUV light, 13.5 nanometer, and then it’s in this thing that is collecting all the light and directing it into the lens stack.
>
> Then you have the lens stack, which is Carl Zeiss, as you mentioned, and some other folks, but Zeiss being the most important part of it. They also have not tried to expand production capacity because they don’t see... They’re like, “We’re growing a lot because of AI. We’re growing from 60 to 100.” It’s like, “No, no, no. We need to go to a couple hundred, but it’s fine. Whatever.”
>
> Each of these tools has, I think, 18 of these lenses, effectively. They are multilayer mirrors, which are perfect layers of molybdenum and ruthenium, if I recall correctly, stacked on top of each other in many layers, and then the light bounces off of it perfectly. When we think about a lens, it’s in a shape, and it focuses the light. This is like a mirror that’s also a lens, so it’s pretty complicated. Any defect in these super thinly deposited stacks will mess it up. Any curvature issues will mess it up.
>
> There are a lot of challenges with scaling the production. It’s quite artisanal in this sense because you’re not making tens of thousands of these a year, you’re making hundreds, you’re making thousands. 60 tools a year, 18 of these per tool, you’re still in the hundreds, of tools, or you’re at the thousand number roughly for these lenses and projection optics.
>
> When you look at ASML, they employ so few people. Carl Zeiss probably employs less than a thousand people working on this, and all of those people are super, super specialized. You can’t just train random people up for this in the snap of a finger. You can’t just get your entire supply chain to get galvanized.
>

## B5 — 딜런: 메모리 공장은 2027 말~28 (dp_a 01:16:01)
출처 파일 줄: dylan-patel.txt 371 372 373 374

> In 2024, we were banging on the drums that reasoning means long context, which means a large KV cache, which means you need a lot of memory demand. We’ve been talking about that for a year and a half, two years. People who understand AI went really long on memory then. So you’ve seen that dynamic, but now it has finally played out in pricing.
>
> It took so long for what was obvious: long context means the KV cache gets bigger, you need more memory. Half the cost of accelerators is memory. Of course they’re going to start going crazy on it. It took a year for that to actually reflect in memory prices. Once memory prices reflected that, it took another three to six months for the memory vendors to start building fabs. Those fabs take two years to build. So we won’t have really meaningful fabs to even put these tools in until late 2027 or 2028.
>
> Instead, you’ve seen some really crazy stuff to get capacity. Micron bought a fab from a company in Taiwan that makes lagging-edge chips. Hynix and Samsung are doing some pretty crazy things to try and expand capacity at their existing fabs, which also have large knock-on effects in the economy.
>
> So why can’t we build more capacity? There’s nowhere to put the tools. It’s not just EUV; there are other tools involved in DRAM and logic. In logic, for N3, about 28% of the cost of the final wafer is EUV. When you look at DRAM, it’s in the teens. It’s going up, but it’s a much smaller percentage of the cost. These other tools are also bottlenecks, although their supply chains are not as complex as ASML’s.
>

## B6 — 딜런: 스마트폰이 줄어든다 (dp_a 01:16:01)
출처 파일 줄: dylan-patel.txt 354 355

> But that’s the high end of the market, which is only a few hundred million phones a year. Apple sells two or three hundred million phones annually. The bulk of the market is mid-range and low-end. It used to be that 1.4 billion smartphones were sold a year. Now we’re at about 1.1 billion. Our projections are that we might drop to 800 million this year, and down to 500 or 600 million next year.
>
> We look at data points out of China from some of our analysts in Asia, Singapore, Hong Kong, and Taiwan. They’ve been tracking this, and they see Xiaomi and Oppo cutting low-end and mid-range smartphone volumes by half.
>

## B7 — 딜런: 미국 전력은 문제가 아니다 (dp_a 01:42:34)
출처 파일 줄: dylan-patel.txt 436 437 438 456

> The other thing is that the grid is scaled so we don’t cut off power at peak usage on the hottest day of the summer. But in reality, that’s a load spike that is 10-20% higher than the average. If you just put enough utility-scale batteries, or peaker plants that only run a small portion of the year—and those could be gas, industrial gas turbines, combined-cycle, batteries, or any of the other sources I mentioned—then all of a sudden you’ve unlocked 20% of the US grid for data centers. Most of the time that capacity is sitting idle. It’s really only there for that peak, which is just a few hours over a few days of the year. If you have enough capacity to absorb that peak load, then all of the sudden you’ve transferred it all.
>
> Today, data centers are only 3-4% of the power of the US grid, and by 2028 they’ll be 10%. But if you can unlock 20% of the US grid like this, it’s not that crazy. The US grid is terawatt-level, not hundreds-of-gigawatts-level. So we can add a lot more energy.
>
> I’m not saying it’s easy. These things are going to be hard. There’s a lot of hard engineering, risks people have to take, and new technologies people have to use. But Elon was the first to do this behind-the-meter gas, and since then we’ve seen an explosion of different things people are doing to get power.  They’re not easy, but people are gonna be able to do them. The supply chains are just way simpler than chips.
>
> As we get to the end of the decade, we think something like half of the capacity that’s being added will be behind the meter. Behind the meter is almost always more expensive than grid-connected, but there are just a lot of problems with getting grid-connected: permits and interconnection queues and all this sort of stuff. So even though it’s more expensive, people are doing behind the meter.
>

## B8 — 드와케시↔딜런: 터빈 블레이드 (dp_a 01:42:34)
출처 파일 줄: dylan-patel.txt 439 440 441 442

> Dwarkesh Patel
>
> Interesting. He made the point during the interview that for the specific blade for the specific turbine he was looking at, the lead times go out beyond 2030. Your point is that—
>
> Dylan Patel
>
> That’s great. There are so many other ways to make energy. Just be inefficient. It’s fine.
>

## B9 — 딜런: 엔비디아가 먼저 주문 (dp_a 00:24:52)
출처 파일 줄: dylan-patel.txt 119 120 146 147

> Nvidia is a bit unique because yes, they have CPUs, they make switches, they make networking, NVLink, InfiniBand, Ethernet, NICs. By and large, most of these things will be on 3 nm by the end of this year with the Rubin launch and all the chips in that family, the GPU being the most important one. Yet Nvidia is getting the majority of supply.
>
> Part of this is because you look at the market and TSMC and others forecast market demand in many ways, but it’s also the market signal. The market signaled, “Hey, we need this much capacity next year. We need this much. We’ll sign non-cancelable, non-returnable. We may even pay deposits.” Nvidia just did it way earlier than Google or Amazon. In some cases, Google and Amazon had stumbling blocks. One of the chips got delayed slightly by a couple quarters. Trainium and all these sorts of things happened.
>
> And then Google had Nano Banana and Gemini 3 which caused their user metrics to skyrocket. Then leadership at Google was like, “Oh.” Then they started making the statement that we have to double compute every six months, or whatever the exact number was.
>
> They really woke up a lot more, and then they went to TSMC and said, “We want more. We want more.” TSMC replied, “Sorry guys, we’re sold out. We can maybe get 5-10% more for 2026, but really we’re going to work on 2027.”
>

## B10 — 딜런: 값을 누가 빨리 올리나 (dp_b 00:25:40)
출처 파일 줄: dylan-patel-3.txt 172 173 174

> Dylan Patel
>
> So if that’s the case, then what happens to the price of compute? Well, if I’m Anthropic, incremental compute is worth it. Maybe I spend $40 million a megawatt on SpaceX compute. If I’m SpaceX, I look to the supply chain and I’m like, “Well, I’ve struck this deal with Jensen (where he’s now all of a sudden using Twitter).” And Elon’s saying they’re exclusive to Nvidia, but why doesn’t Jensen raise his prices? Then SK Hynix and Micron and Samsung look at it and they’re like, “Well, why don’t we raise our prices?”
>
> So with the value capture, I think there’s a bullwhip effect here. Just because someone has raised prices doesn’t mean the entire supply chain rebalances immediately. But over time, the supply chain will rebalance and things will cost more and more. To get that incremental capacity, you sort of have to. So TSMC raising prices very slowly, but memory companies raising prices very quickly. Substrate companies raising prices very quickly. Elon wouldn’t have sold if it was $15, but he’s selling because it’s $25+. So obviously he raised his prices really quickly.
>

## B11 — 딜런: 채찍 — 자이스 (dp_b 00:07:01)
출처 파일 줄: dylan-patel-3.txt 81 82

> You’ve seen people do funny arbitrages here where they buy turbines and then try and resell them, because the value of a turbine is way more since it’s the thing bottlenecking your data center. I think if anyone had $400 million and the ability to convince ASML to sell them an EUV tool, they should totally just go buy one, wait, and then sell it for north of a billion dollars.
>
> But ultimately, yes, capitalism will cause these things to expand. But it’s a whip. It takes a long time for the whip signal to get to the tail end of that. The supply chain doesn’t react immediately. In fact, you go talk to someone at Carl Zeiss, they’re like, “Yeah, yeah, yeah, we need to make 100 EUV tools by the end of the decade.” When we had our episode earlier this year, they didn’t even think they needed to make that many, enough mirrors to make 100 EUV tools a year. Now they’re like, “Okay, we need to do that.” But in reality, because of all the economics of what’s going on, it should be even more. It takes so long to pill.
>

## E1 — 머스크: 터빈 2030년까지 매진 (elon)
출처 파일 줄: elon-musk.txt 129 130 131 132 133 134 135 136

> Can I ask a very naive question? You’re describing the engineering details of doing this stuff on Earth. But then there’s analogous engineering difficulties of doing it in space. How do you replace infinite bandwidth with orbital lasers, et cetera, et cetera? How do you make it resistant to radiation?
>
> I don’t know the details of the engineering, but fundamentally, what is the reason to think those challenges which have never had to be addressed before will end up being easier than just building more turbines on Earth? There are companies that build turbines on Earth. They can make more turbines, right?
>
> Elon Musk
>
> Again, try doing it and then you’ll see. The turbines are sold out through 2030.
>
> John Collison
>
> Have you guys considered making your own?
>
> Elon Musk
>
> In order to bring enough power online, I think SpaceX and Tesla will probably have to make the turbine blades, the vanes and blades, internally.
>

## J1 — 젠슨 황: 업계가 몰려든다 (jensen)
출처 파일 줄: jensen-huang.txt 42 43 44

> Jensen Huang
>
> By the way, great idea. But that’s a good condition. You want an industry where the instantaneous demand is greater than the total supply of the industry. The opposite is obviously less good. If we’re too far apart, if one particular component is too far away, the industry swarms it. For example, notice people aren’t talking very much about CoWoS anymore.
>
> The reason for that is because for two years we swarmed the living daylights out of it. We doubled, doubled, doubled on several doubles. Now I think we’re in fairly good shape. TSMC now knows that CoWoS supply has to keep up with the rest of the logic demand and the memory demand. They’re scaling CoWoS and future packaging technologies at the same level as they scale logic. This is terrific, because for a long time, CoWoS and HBM memory were rather specialty. But they’re not specialties anymore. People now realize they’re mainstream computing technology.
>

## I1 — 라나데: 10배는 안 되고 2배 (intel 00:48:00)
출처 파일 줄: intel-tour.txt 302 303 304 305 306 307 308 309

> Dwarkesh Patel
>
> Are there enough tools in the world so you could 10X the amount of wafers you’re producing at the leading edge?
>
> Pushkar Ranade
>
> Not 10X, but probably 2X, yes.
>
> Dwarkesh Patel
>
> That’s quite interesting, because the AI industry for a decade has been 3Xing compute year over year. You’re saying that just can’t continue.
>
> Pushkar Ranade
>
> Unless the entire supply chain — starting from the equipment suppliers, their suppliers, their sub-suppliers — unless everybody produces more, you can’t increase the output.
>

## I2 — 라나데: 모든 장비가 모자람 (intel 00:48:00)
출처 파일 줄: intel-tour.txt 291 292

> Pushkar Ranade
>
> It is a limiter. We have to make the most of the capacity that we already have installed. We’ll try to increase the output from our existing fleet of tools. But EUV or ASML is not the only bottleneck. It is definitely a bigger bottleneck than some of the other tools, but to a large extent, we’re seeing all equipment seeing tremendous supply shortage.
>

## I3 — 라나데: 메모리 부족이 더 크다 (intel 00:53:14)
출처 파일 줄: intel-tour.txt 343 344

> Clearly, in hindsight, probably not the smartest time to sell off a flash memory business. There were good reasons why we did that when we did. Clearly, nobody could see this enormous demand.
>
> But today, the world will eat up as much compute as can possibly be made, and it’ll eat up as much memory as can possibly be made. I would argue that the supply crunch is larger for memory today than it is for compute.
>

## I4 — 라나데: 18개월 → 10년대 말 (intel 00:53:14)
출처 파일 줄: intel-tour.txt 347 348

> Pushkar Ranade
>
> Unless the entire supply chain ramps up production very quickly. We’re already in the middle of ’26, so there’s not that many years until the end of the decade. Given the lead times… Let’s say you place an enormous order for tools today, and you’re looking at 18 months to get those tools. You’re already into basically ’28. From that point on, if you have to build a new shell, build a new fab, you’re basically looking at the end of the decade.
>

## I5 — 오스본: 접합 간격 (intel 00:43:53)
출처 파일 줄: intel-tour.txt 272 273

> Tyler Osborn
>
> That’s a wonderful question. Historically, like we were saying, 15 years ago first-level interconnect was 130-150 micrometer pitch. Today in HVM, we’re doing 25 micrometer pitch in Foveros. Here we’re doing sub-10, but there’s already been literature out there.
>

## I6 — 오스: 열이 한계 (intel 00:19:20)
출처 파일 줄: intel-tour.txt 148 149

> Chris Auth
>
> Thermals. There are three things you have when you try to say, “Hey, what limits compute?” It’s how fast can you do the switch, so the frequency of the device. How much power does it take in order to do that switch, so the power efficiency of it. The third one is, how do you dissipate the heat that was generated by doing that switch? That’s the thermals piece of it.
>

## I7 — 오스: High-NA 와 뒷면 전력 (intel 00:13:13)
출처 파일 줄: intel-tour.txt 110 111

> Chris Auth
>
> High-NA’s a good example of where, because of the architecture of our technology versus TSMC’s, we make different conclusions off of the same tool set. We use backside power. That means that you actually alleviate some of the pitch requirements you have on the front side. That allows you to print that directly with High-NA. TSMC has to run tighter pitches because they don’t have backside power, and they can’t do that with High-NA, so they have to use double patterning EUV.
>

## J1b — 젠슨 황: 병목을 몇 년 앞서 (jensen, J1 에 이어지는 줄)
출처 파일 줄: jensen-huang.txt 46

> Each one of these bottlenecks gets a great deal of attention. Now we’re prefetching the bottlenecks years in advance. For example, the investments that we’ve done with Lumentum, Coherent, and the silicon photonics ecosystem over the last several years really reshaped the supply chain. We built up an entire supply chain around TSMC. We partnered with them on COUPE, invented a whole bunch of technology, and licensed those patents to the supply chain to keep it nice and open.

## J2 — 젠슨 황: 어떤 병목도 2~3년을 넘지 않는다 (jensen 첫 장, 00:16:25 장 바로 앞)
출처 파일 줄: jensen-huang.txt 56-66

> Dwarkesh Patel
>
> Going back to this point about how some things you can scale, and other things… How do you actually manufacture 2x the amount of logic a year? Ultimately, memory and logic are bottlenecked by EUV. How do you get to 2x as many EUV machines year over year?
>
> Jensen Huang
>
> None of that is impossible to scale quickly. All of that is easy to do within two or three years. You just need a demand signal. Once you can build one, you can build ten, and once you can build ten, you can build a million. These things are not hard to replicate.
>
> Dwarkesh Patel
>
> How far down the supply chain do you go? Do you go to ASML and say, “Hey, if I look out three years from now, for Nvidia to be generating two trillion a year in revenue, we need way more EUV machines”?
>
> Jensen Huang
>
> Some of them I have to directly, some of them indirectly, and some of them… If I can convince TSMC, ASML will be convinced. We have to think about the critical pinch points. But if TSMC is convinced, you’ll have plenty of EUV machines in a few years.
>
> My point is that none of the bottlenecks last longer than a couple of years, two, three years, none of them. Meanwhile, we’re improving computing efficiency by 10x 20x, and in the case of Hopper to Blackwell, 30x to 50x. We’re coming up with new algorithms because CUDA is so flexible. We’re developing all kinds of new techniques so that we drive efficiency in addition to increasing capacity. None of those things worry me. It’s the stuff that’s downstream from us. Energy policies that prevent energy from… You can’t create an industry without energy. You can’t create a whole new manufacturing industry without energy.
>
> We want to reindustrialize the United States. We want to bring back chip manufacturing, computer manufacturing, and packaging. We want to build new things like EVs and robots. We want to build AI factories. You can’t build any of these things without energy, and those things take a long time. More chip capacity, that’s a 2-3 year problem. More CoWoS capacity, 2-3 year problem.
>
> Dwarkesh Patel
>

