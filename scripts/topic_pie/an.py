import json, re, statistics, collections, sys
import sys; sys.stdout.reconfigure(encoding="utf-8")
D = json.load(open("channels.json", encoding="utf-8"))
print("## 채널"); 
for n, v, k, cats in D["pick"]:
    c = D["channels"].get(n) or {}
    print(f"{n} | 구독 {c.get('subs')} | 중앙 {int(c.get('med') or 0):,} | {','.join(cats)}")
CAT = {
 "AI랩(오픈AI·앤트로픽·구글·xAI·메타 AI)": r"오픈\s?AI|OpenAI|챗GPT|ChatGPT|GPT|앤트로픽|Anthropic|클로드|Claude|제미나이|Gemini|딥마인드|올트먼|알트먼|xAI|그록|Grok|딥시크|DeepSeek|Altman|Gemini|Anthropic",
 "AI 기술·발전속도(AGI·에이전트·스케일링)": r"AGI|초지능|에이전트|스케일링|특이점|AI.{0,6}(발전|속도|진화|미래)|[Aa]gent|[Ss]uperintelligen|[Ss]caling|Singularity|[Ff]uture of AI|AI [Ff]uture",
 "AI→산업·일자리·전력": r"일자리|직업|해고|실업|전력|원전|데이터\s?센터|변압기|전선|SaaS|소프트웨어|로봇|휴머노이드|[Jj]obs?|[Ll]ayoff|[Uu]nemploy|[Pp]ower [Gg]rid|[Ee]lectricity|[Dd]ata ?[Cc]enter|[Rr]obot|[Hh]umanoid|[Ss]oftware",
 "AI 버블·투자 회의": r"버블|거품|닷컴|붕괴|순환|빚|부채|CDS|[Bb]ubble|[Cc]ollapse|[Cc]rash|[Dd]ebt|[Cc]ircular",
 "반도체·메모리": r"반도체|엔비디아|NVIDIA|하이닉스|HBM|삼성전자|메모리|TSMC|마이크론|AMD|브로드컴|D램|낸드|[Ss]emiconductor|[Cc]hip|Nvidia|NVIDIA|Hynix|Samsung|Micron|[Mm]emory|DRAM|NAND",
 "매크로(금리·환율·물가·국채·경기)": r"금리|연준|Fed|FOMC|파월|환율|달러|원화|물가|인플레|CPI|PCE|국채|침체|경기|고용|관세|재정|엔화|엔캐리|[Ii]nterest [Rr]ate|[Rr]ate (hike|cut)|[Ii]nflation|[Rr]ecession|[Ee]xchange [Rr]ate|[Dd]ollar|[Tt]reasury|[Yy]ield|[Tt]ariff|Powell|[Ee]conom(y|ic)",
 "시장 전체(코스피·나스닥·폭락·전망)": r"코스피|코스닥|나스닥|S&P|증시|폭락|급락|폭등|하락장|상승장|주식\s?시장|시장\s?전망|KOSPI|KOSDAQ|NASDAQ|[Ss]tock [Mm]arket|[Pp]lunge|[Ss]urge|[Bb]ear|[Bb]ull|[Mm]arket [Oo]utlook",
 "인물·투자 대가": r"버핏|드러켄밀러|손정의|머스크|젠슨\s?황|달리오|아이스먼|마이클\s?버리|캐시\s?우드|피터\s?틸|그리핀|하워드\s?막스|베이조스|저커버그|피차이|나델라|Buffett|Druckenmiller|Masayoshi|Musk|Jensen|Dalio|Eisman|Burry|Cathie|Thiel|Griffin|Marks|Bezos|Zuckerberg|Pichai|Nadella|Gates",
 "개별 기업(빅테크·테슬라 등)": r"테슬라|애플|마이크로소프트|구글|알파벳|아마존|메타|팔란티어|오라클|코어위브|넷플릭스|쿠팡|네이버|카카오|Tesla|Apple|Microsoft|Google|Alphabet|Amazon|Meta|Palantir|Oracle|CoreWeave|Netflix|Coupang|Naver",
 "코인": r"비트코인|코인|이더리움|가상자산|암호화폐",
 "부동산": r"부동산|아파트|집값|전세(?!계)|청약|[Rr]eal [Ee]state|[Aa]partment|[Hh]ousing",
}
FORM = {"질문·왜": r"\?|왜|이유|[Ww]hy|[Rr]eason", "경고·위기": r"[Ww]arn|[Cc]risis|[Ss]hock|[Cc]ollapse|[Cc]rash|경고|위기|위험|충격|공포|끝났|망한|무너|최악|폭락|붕괴", "숫자": r"\d", "미래·전망": r"[Ff]uture|[Oo]utlook|[Nn]ext|미래|전망|앞으로|20[23]\d년|다음|온다|바뀐다|변화", "인물 이름": r"버핏|머스크|젠슨|올트먼|알트먼|손정의|드러켄밀러|아이스먼|파월|트럼프|피차이|저커버그"}
EXC = re.compile(r"KNN|Diggle|디글|MTN|OBS|뉴스|NEWS")
V = [dict(v, ch=n) for n, c in D["channels"].items() if c and not EXC.search(n) and (c.get("med") or 0) >= 3000 for v in c["videos"] if v["v"] and v["d"] >= 240]
print("\n영상", len(V), "채널", len(D["channels"]))
def stat(name, f):
    xs = [v["x"] for v in V if f(v)]
    if len(xs) >= 5:
        print(f"| {name} | {len(xs)} | {statistics.median(xs):.2f} | {sum(x>=2 for x in xs)/len(xs)*100:.0f}% |")
    return xs
print("\n## 주제별 (같은 채널 중앙값 대비 배수)\n| 주제 | 영상 | 배수 중앙 | 2배+ |")
for k, p in CAT.items(): stat(k, lambda v, p=p: re.search(p, v["t"]))
stat("(분류 안 됨)", lambda v: not any(re.search(p, v["t"]) for p in CAT.values()))
print("\n## 제목 형식\n| 형식 | 영상 | 배수 중앙 | 2배+ |")
for k, p in FORM.items(): stat(k, lambda v, p=p: re.search(p, v["t"]))
stat("4~12분", lambda v: v["d"] < 720); stat("12~25분", lambda v: 720 <= v["d"] < 1500); stat("25분+", lambda v: v["d"] >= 1500)
print("\n## 주제 둘 이상 겹침 (AI랩 × 다른 것)")
ai = CAT["AI랩(오픈AI·앤트로픽·구글·xAI·메타 AI)"]
for k, p in CAT.items():
    if "AI랩" in k: continue
    stat("AI랩 × " + k.split("(")[0], lambda v, p=p: re.search(ai, v["t"]) and re.search(p, v["t"]))
print("\n## 주제별 상위 (3배+)")
for k, p in CAT.items():
    top = sorted([v for v in V if re.search(p, v["t"]) and v["x"] >= 3], key=lambda v: -v["x"])[:6]
    if top: print(f"\n### {k}"); [print(f"- ×{v['x']} · {v['v']:,} · [{v['ch']}] {v['t']}") for v in top]
