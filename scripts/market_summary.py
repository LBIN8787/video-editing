"""Project-local CPU ending. Keep all spoken audio and captions on the original clock."""
import html
from unicodedata import east_asian_width

def label(text, limit):
    if not isinstance(text,str) or not text.strip() or any(ord(c)<32 for c in text) or sum(2 if east_asian_width(c) in 'WF' else 1 for c in text)>limit:
        raise ValueError(f"요약 글 길이 확인 · 전각 {limit//2}자 이내")
    return html.escape(text.strip())

def cpu_end(page,sc,dur):
    pages=sc.get("summary")
    if not isinstance(pages,list) or not pages or not dur>0:
        raise ValueError("CPU 회색 요약 장면 필요 · summary")
    root=page.split('<div id="root"',1)[0]
    title=label(sc.get("title"),45)
    css="""<style>
#root {background:radial-gradient(ellipse at 52% 45%,#34373e,#212328 83%);color:#fbf5e8;font-family:sans;text-align:center;}
#ending{position:absolute;left:0;top:98px;width:100%;font-family:heavy;font-size:82px;}
#ending:after{content:"";display:block;margin:18px auto 0;width:1160px;height:3px;background:#efb657}
.pane{position:absolute;inset:0;opacity:0}
.topline{position:absolute;top:274px;width:100%;font-size:54px;font-weight:bold}
.chip{position:absolute;top:424px;width:490px;height:232px;border-radius:14px;background:#f7f4ec;box-shadow:0 7px 0 #14171e;color:#172337;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:45px;line-height:1.45;font-weight:700}
.chip b{font:49px heavy;margin-top:13px}
.chip:last-child b{color:#9c4608}
.arrow{position:absolute;top:490px;color:#efb657;font:80px sans;}
.limit{position:absolute;top:774px;color:#f5bd62;font-size:48px;font-weight:bold;width:100%}
</style>"""
    body=[f'<div id="root" data-composition-id="main" data-start="0" data-duration="{dur:.3f}" data-width="1920" data-height="1080" data-market="cpu-summary-v1"><div id="ending">{title}</div>']
    tl=['const tl=gsap.timeline({paused:true});','tl.from("#ending",{opacity:0,y:12,duration:0.45},0);']
    if [p["at"] for p in pages]!=sorted(p["at"] for p in pages) or pages[0]["at"]!=0:
        raise ValueError("요약 첫 화면은 0초, 이후 발언 순서")
    for i,p in enumerate(pages):
        t=p["at"]
        span=(pages[i+1]["at"] if i+1<len(pages) else dur)-t
        if not 5<=span<=24 or len(p["nodes"])!=3:
            raise ValueError("요약 화면당 3칸과 낭독 가능한 시간 5~24초 확인")
        body.append(f'<div class="pane" id="p{i}"><div class="topline">{label(p["claim"],60)}</div><div class="limit">{label(p["limit"],68)}</div>')
        if i:tl.append(f'tl.to("#p{i-1}",{{opacity:0,duration:.28}},{t-.28});')
        tl.append(f'tl.to("#p{i}",{{opacity:1,duration:.38}},{t});')
        for j,(first,second) in enumerate(p["nodes"]):
            if j:
                body.append(f'<div class="arrow" style="left:{619+(j-1)*596}px">→</div>')
                tl.append(f'tl.from("#p{i} .arrow:nth-of-type({2+j*2})",{{x:-18,opacity:0,duration:.4}},{t+.15+j*span*.18});')
            body.append(f'<div class="chip" id="n{i}_{j}" style="left:{119+j*596}px">{label(first,19)}<b>{label(second,18)}</b></div>')
            tl.append(f'tl.from("#n{i}_{j}",{{opacity:0,y:29,duration:.55,ease:"power2.out"}},{t+.4+j*span*.18});')
        tl.append(f'tl.from("#p{i} .limit",{{opacity:0,duration:.6}},{t+span*.59});')
        body.append("</div>")
    tl.append(f'tl.to("#root",{{opacity:1,duration:.02}},{dur-.02}); window.__timelines["main"]=tl;tl.seek(0);')
    return root.replace("</head>",css+"</head>")+"".join(body)+"</div><script>"+"\n".join(tl)+"</script></body></html>"

