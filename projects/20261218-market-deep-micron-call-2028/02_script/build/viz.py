"""HyperFrames 시각화 장면 (채널 토큰 색·글꼴·바탕). build(scene, T, dur, work) -> work/index.html
T = 이 장면 문장들의 시작 시각(초, 장면 기준). 바탕은 랩 dark_7 질감, 머리글은 장 번호·구역·출처.
아래 180px 은 자막 자리 — 내용은 y<=860."""
import json, math, os, shutil
from pathlib import Path

ROOT = Path('E:/ytflow-local/micron-1218')
FONTS = Path('E:/ytflow-local/runner/ytflow/assets/fonts')
GSAP = Path('D:/ytflow/video-editing/tools/hyperframes/node_modules/gsap/dist/gsap.min.js')
BG = ROOT / 'lab/orchestration/assets/market_design/dark_7_1B1D22_v1.jpg'
C = dict(cream='#fff9ed', gold='#fac76c', blue='#95cefb', ink='#17243A', muted='#bec8d7', rail='#394658', amber='#995007',
         navy='#255a9a', green='#99dc9b', red='#ff9688', pos='#17443e', neg='#522b31', paper='#fbfaf4', tag='#bf6329',
         copper='#ebaa2f', cyan='#38abd9', steel='#7593a9', shell='#192a3e', black='#0c1829', teal='#69e0c2')
FONT_FILES = dict(BH='BlackHanSans-Regular.ttf', EB='NanumGothic-ExtraBold.ttf', B='NanumGothic-Bold.ttf', R='NanumGothic-Regular.ttf')


class D:
    def __init__(s, scene, T, dur):
        s.sc, s.T, s.dur = scene, list(T) + [dur] * 6, dur
        s.h, s.js, s.n = [], [], 0

    def id(s):
        s.n += 1
        return f'e{s.n}'

    def t(s, k, off=0.0):
        """k번째 문장 시작 + off (장면 끝 0.4초 전으로 자름)"""
        return max(0.0, min(s.T[k] + off, s.dur - 0.45))

    # ---- 요소
    def add(s, html):
        s.h.append(html)

    def text(s, x, y, txt, size=40, color='cream', font='EB', anchor='l', w=None, at=None, k=None, off=0, rise=18, i=None, extra='', lh=1.25):
        i = i or s.id()
        col = C.get(color, color)
        if anchor == 'c':
            w = w or 1600
            box = f'left:{x - w / 2:.0f}px;width:{w:.0f}px;text-align:center'
        elif anchor == 'r':
            w = w or 1600
            box = f'left:{x - w:.0f}px;width:{w:.0f}px;text-align:right'
        else:
            box = f'left:{x:.0f}px' + (f';width:{w:.0f}px' if w else '')
        ws = 'normal' if (w and anchor == 'l' and '\n' in txt) else 'nowrap'
        txt = txt.replace('\n', '<br>')
        s.add(f'<div id="{i}" class="tx f{font}" style="{box};top:{y - size * 0.62:.0f}px;font-size:{size}px;color:{col};line-height:{lh};white-space:{ws};{extra}">{txt}</div>')
        s.show(i, at, k, off, rise)
        return i

    def show(s, i, at=None, k=None, off=0, rise=18, d=0.55):
        if at is None and k is None:
            return
        tt = at if at is not None else s.t(k, off)
        s.js.append(f'tl.fromTo("#{i}",{{opacity:0,y:{rise}}},{{opacity:1,y:0,duration:{d},ease:"power2.out"}},{tt:.2f});')

    def hide(s, i, tt, d=0.4):
        s.js.append(f'tl.to("#{i}",{{opacity:0,duration:{d}}},{tt:.2f});')

    def div(s, x, y, w, h, style='', at=None, k=None, off=0, rise=0, i=None, inner=''):
        i = i or s.id()
        s.add(f'<div id="{i}" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;{style}">{inner}</div>')
        s.show(i, at, k, off, rise)
        return i

    def svg(s, body, at=None, k=None, off=0, i=None, rise=0):
        i = i or s.id()
        s.add(f'<svg id="{i}" style="position:absolute;left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080">{body}</svg>')
        s.show(i, at, k, off, rise)
        return i

    def draw(s, sel, tt, d=0.9, ease='power2.inOut'):
        """SVG 선 그리기 (pathLength=1 인 요소)"""
        s.js.append(f'tl.fromTo("{sel}",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:{d},ease:"{ease}"}},{tt:.2f});')

    def grow(s, sel, tt, axis='Y', d=0.8, origin='bottom', ease='power3.out', frm=0):
        s.js.append(f'gsap.set("{sel}",{{transformOrigin:"{origin}"}});'
                    f'tl.fromTo("{sel}",{{scale{axis}:{frm}}},{{scale{axis}:1,duration:{d},ease:"{ease}"}},{tt:.2f});')

    def count(s, i, a, b, tt, d=1.2, fmt='int', suffix='', prefix=''):
        """숫자 세기: 결과는 시각의 함수 (onUpdate 로 tl 시간에서 계산)"""
        s.js.append(f'(function(){{var o={{v:{a}}};tl.to(o,{{v:{b},duration:{d},ease:"power2.out",onUpdate:function(){{'
                    f'document.getElementById("{i}").textContent="{prefix}"+fmt_{fmt}(o.v)+"{suffix}";}}}},{tt:.2f});}})();')

    def card(s, x, y, w, h, k=None, at=None, off=0, focus=False, dark=False, i=None, inner='', rise=24):
        if dark:
            st = f'background:rgba(23,36,58,.92);border:2px solid {C["rail"]};border-radius:10px;box-shadow:0 18px 40px rgba(0,0,0,.35)'
        else:
            st = (f'background:linear-gradient(#fffefb,#f1eee6);border-radius:10px;box-shadow:0 18px 40px rgba(0,0,0,.35);'
                  + (f'outline:4px solid {C["gold"]};outline-offset:4px' if focus else ''))
        return s.div(x, y, w, h, st, at=at, k=k, off=off, rise=rise, i=i, inner=inner)

    # ---- 머리글
    def header(s, title=None, sub=None):
        sc = s.sc
        ch = sc['chapter']
        if ch:
            s.add(f'<div style="position:absolute;left:62px;top:45px;width:53px;height:43px;border-radius:4px;background:{C["tag"]};'
                  f'color:{C["cream"]};font:34px BH;line-height:46px;text-align:center">{ch}</div>')
        else:
            s.add(f'<div style="position:absolute;left:94px;top:48px;width:12px;height:38px;background:{C["gold"]}"></div>')
        s.add(f'<div class="tx fB" style="left:136px;top:44px;font-size:34px;color:{C["cream"]}">{sc["section"]}</div>')
        if sc.get('source'):
            src = sc['source']; fs = 27 if len(src) <= 46 else 21
            s.add(f'<div class="tx fB" style="left:950px;width:900px;text-align:right;top:{48 if fs == 27 else 30}px;font-size:{fs}px;line-height:1.35;white-space:{"nowrap" if fs == 27 else "normal"};color:{C["gold"]}">{src.replace(" / ", "<br>")}</div>')
        if title:
            i = s.text(960, 170, title, 58, 'cream', 'BH', 'c', w=1700, at=0.05)
            u = s.div(760, 212, 400, 4, f'background:{C["gold"]}')
            s.js.append(f'gsap.set("#{u}",{{transformOrigin:"center"}});tl.fromTo("#{u}",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"power2.out"}},0.25);')
        if sub:
            s.text(960, 248, sub, 30, 'muted', 'B', 'c', w=1700, at=0.35)

    def html(s):
        fonts = ''.join(f"@font-face{{font-family:{k};src:url('assets/fonts/{v}')}}" for k, v in FONT_FILES.items())
        return f"""<!doctype html><html lang="ko"><head><meta charset="UTF-8"><meta name="viewport" content="width=1920, height=1080">
<script src="assets/gsap.min.js"></script><style>{fonts}
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1920px;height:1080px;overflow:hidden;background:#1B1D22}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden}} #bg{{position:absolute;left:0;top:0;width:1920px;height:1080px}}
.tx{{position:absolute;white-space:nowrap}} .fBH{{font-family:BH}} .fEB{{font-family:EB}} .fB{{font-family:B}} .fR{{font-family:R}}
.ln{{fill:none;stroke-dasharray:1;stroke-dashoffset:0}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{s.dur:.3f}" data-width="1920" data-height="1080">
<img id="bg" src="assets/bg.jpg" class="clip" data-start="0" data-duration="{s.dur:.3f}" data-track-index="0">
<div id="layer" class="clip" data-start="0" data-duration="{s.dur:.3f}" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow style="position:absolute;left:0;top:0;width:1920px;height:1080px">
{chr(10).join(s.h)}
</div></div>
<script>
function fmt_int(v){{return Math.round(v).toLocaleString('en-US');}}
function fmt_f1(v){{return (Math.round(v*10)/10).toFixed(1);}}
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(s.js)}
tl.set({{}},{{}},{s.dur - 0.01:.3f});
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>"""


# ------------------------------------------------------------------ 도움 그림
def arrow_path(x1, y1, x2, y2, col, w=6, cls='ln', i=''):
    ang = math.atan2(y2 - y1, x2 - x1)
    a1 = (x2 - 22 * math.cos(ang - .45), y2 - 22 * math.sin(ang - .45))
    a2 = (x2 - 22 * math.cos(ang + .45), y2 - 22 * math.sin(ang + .45))
    return (f'<path class="{cls} {i}" pathLength="1" d="M{x1},{y1} L{x2},{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path class="{cls} {i}" pathLength="1" d="M{a1[0]:.0f},{a1[1]:.0f} L{x2},{y2} L{a2[0]:.0f},{a2[1]:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def photo(name):
    return f'assets/{Path(name).name}'


# ------------------------------------------------------------------ 장면
def v_open(d):
    d.header()
    d.svg(f'<path class="ln tl0" pathLength="1" d="M150,420 L1180,420" stroke="{C["rail"]}" stroke-width="6"/>'
          f'<path class="ln tl1" pathLength="1" d="M150,420 L1180,420" stroke="{C["gold"]}" stroke-width="6"/>')
    d.draw('.tl0', 0.1, 0.8)
    d.draw('.tl1', d.t(0, 0.6), 1.6)
    for x, lab, sub, off, col in ((230, '2026.9.30', '4분기 실적 콜', 0.3, 'muted'), (1100, '2026.12.17 오후 (미국)', '1분기 실적 콜', 1.8, 'gold')):
        d.div(x - 16, 404, 32, 32, f'border-radius:50%;background:{C[col]};box-shadow:0 0 24px {C[col]}', k=0, off=off)
        d.text(x, 480, lab, 40, col, 'BH', 'c', w=620, k=0, off=off + 0.1)
        d.text(x, 530, sub, 28, 'muted', 'B', 'c', w=560, k=0, off=off + 0.2)
    d.text(1100, 340, '한국 18일 아침', 32, 'cream', 'EB', 'c', w=500, k=0, off=2.6)
    d.text(665, 640, '석 달', 34, 'muted', 'B', 'c', w=300, k=0, off=1.2)
    d.div(1340, 230, 420, 520, f'border-radius:14px;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.5);border:3px solid {C["gold"]}',
          k=1, off=0.0, rise=30, inner=f'<img id="pho" src="{photo("p03_0.jpeg")}" style="width:100%;height:100%;object-fit:cover;object-position:50% 25%">')
    d.js.append(f'tl.fromTo("#pho",{{scale:1.12}},{{scale:1,duration:{max(1, d.dur - d.t(1)):.2f},ease:"none"}},{d.t(1):.2f});')
    d.text(1550, 800, '산제이 메흐로트라 · 마이크론 CEO', 32, 'cream', 'EB', 'c', w=700, k=1, off=0.3)

def v_diff(d):
    d.header('같은 사람, 석 달 사이에 바뀐 문장')
    d.card(180, 290, 1560, 210, k=0, off=0.1, dark=True)
    d.text(230, 330, '9월 30일 콜', 30, 'muted', 'B', k=0, off=0.2)
    d.text(230, 400, '2027·2028년은 2026년보다 <span id="much" style="position:relative;display:inline-block;color:#fac76c">훨씬'
                     '<i id="strk" style="position:absolute;left:-4px;right:-4px;top:52%;height:7px;border-radius:4px;background:#ff9688;display:block"></i></span> 빠듯하다',
           52, 'cream', 'EB', k=0, off=0.3)
    d.text(230, 462, '“much tighter in 2027 and 2028 than they were in 2026”', 28, 'muted', 'R', k=0, off=0.5)
    d.js.append(f'gsap.set("#strk",{{transformOrigin:"left center",scaleX:0}});tl.to("#strk",{{scaleX:1,duration:.5,ease:"power2.out"}},{d.t(1, 0.2):.2f});'
                f'tl.to("#much",{{opacity:.4,duration:.4}},{d.t(1, 0.6):.2f});')
    d.card(180, 560, 1560, 270, k=1, off=0.9, dark=True)
    d.text(230, 600, '12월 17일 콜', 30, 'gold', 'B', k=1, off=1.0)
    d.text(230, 670, '<span style="color:#95cefb">D램은 2026년보다 더 빠듯</span> <span id="nd" style="opacity:0">· 낸드는 2026년만큼 빠듯</span>', 52, 'cream', 'EB', k=1, off=1.2)
    d.js.append(f'tl.to("#nd",{{opacity:1,duration:.5}},{d.t(1, 1.8):.2f});')
    d.text(230, 732, '“DRAM tighter than in 2026 and NAND as tight as in 2026”', 28, 'muted', 'R', k=1, off=2.0)
    d.text(230, 790, '<span style="background:#fac76c;color:#17243A;padding:4px 16px;border-radius:6px">+ 수요 전망에 영향을 준 몇 가지 요인에도 불구하고</span>', 30, 'ink', 'EB', k=2, off=0.2)
    d.text(1180, 776, 'D램 = 계산할 때 잠시 쓰는 메모리', 26, 'blue', 'EB', k=3, off=0.1)
    d.text(1180, 812, '낸드 = 꺼져도 남는 저장용 메모리', 26, 'cream', 'EB', k=3, off=1.6)

def v_margin_tease(d):
    d.header('사상 최대 매출, 그런데 이익률은 제자리')
    d.text(330, 330, '석 달 매출', 36, 'muted', 'B', 'c', w=500, k=0)
    rv = d.text(330, 440, '0', 120, 'cream', 'BH', 'c', w=560, k=0, off=0.1)
    d.count(rv, 0, 636, d.t(0, 0.2), 1.4)
    d.text(330, 540, '억 달러 · 사상 최대', 32, 'cream', 'EB', 'c', w=560, k=0, off=0.6)
    d.text(960, 330, '총이익률', 36, 'muted', 'B', 'c', w=500, k=1)
    big = d.text(960, 440, '87.0%', 120, 'gold', 'BH', 'c', w=560, k=1, off=0.1)
    d.text(960, 540, '직전 분기 87.0% 와 같음', 30, 'cream', 'B', 'c', w=600, k=1, off=1.5)
    d.text(960, 590, '(매출 − 만드는 데 든 비용) ÷ 매출', 26, 'muted', 'B', 'c', w=700, k=1, off=0.8)
    d.svg(f'<path class="ln gm0" pathLength="1" d="M760,760 L960,690 L1160,690" stroke="{C["gold"]}" stroke-width="7" stroke-linecap="round"/>'
          f'<path class="ln gm1" pathLength="1" d="M1160,690 L1300,690" stroke="{C["gold"]}" stroke-width="7" stroke-dasharray="14 12"/>')
    d.draw('.gm0', d.t(1, 1.6), 1.0)
    d.js.append(f'tl.fromTo(".gm1",{{opacity:0}},{{opacity:.8,duration:.6}},{d.t(2, 0.2):.2f});')
    d.text(1230, 650, '다음 분기 약 87%', 28, 'gold', 'B', 'c', w=400, k=2, off=0.3)
    d.text(1600, 330, 'D램 값, 석 달 사이 오른 폭', 30, 'muted', 'B', 'c', w=560, k=2, off=1.0)
    for j, (h, lab) in enumerate(((300, '60%대 초반'), (110, '10%대 후반'), (66, '약 10%'))):
        x = 1420 + j * 130
        i = d.div(x, 760 - h, 90, h, f'background:linear-gradient({C["blue"]},{C["navy"]});border-radius:8px 8px 0 0')
        d.grow(f'#{i}', d.t(2, 1.3 + 0.35 * j), 'Y', 0.7)
        d.text(x + 45, 800, ['3분기', '4분기', '1분기'][j], 26, 'muted', 'B', 'c', w=140, k=2, off=1.4 + 0.35 * j)
        d.text(x + 45, 760 - h - 30, lab, 24, 'cream', 'EB', 'c', w=160, k=2, off=1.7 + 0.35 * j)

def v_question(d):
    d.text(960, 300, '말은 한 발 물러서고, 숫자는 멈췄다', 44, 'muted', 'B', 'c', w=1600, k=0, off=0.3)
    d.js.append(f'tl.to("#e1",{{opacity:.35,duration:.6}},{d.t(1, -0.2):.2f});')
    d.text(960, 470, '이 영상의 질문', 34, 'gold', 'B', 'c', w=800, k=1, off=0.0)
    d.text(960, 570, d.sc['params']['q1'] + ',', 84, 'cream', 'BH', 'c', w=1800, k=1, off=0.6)
    d.text(960, 690, d.sc['params']['q2'], 84, 'gold', 'BH', 'c', w=1800, k=1, off=1.6)
    u = d.div(560, 750, 800, 6, f'background:{C["gold"]}')
    d.grow(f'#{u}', d.t(1, 2.2), 'X', 0.8, 'center')


def v_hypo(d):
    d.header('가설: 이 영상의 답부터')
    cols = [('값이 꺾인 게 아니라', '오르는 폭 ↓ · 비용 ↑', 0, 0.6), ('물량은 계약에 묶이고', '천장이 값의 위쪽을 막음', 1, 0.3), ('흔들림은', '낸드·소비자부터', 1, 3.2)]
    for j, (a, b, k, off) in enumerate(cols):
        x = 140 + j * 560
        d.card(x, 300, 520, 330, k=k, off=off, dark=True)
        d.text(x + 260, 350, a, 32, 'muted', 'B', 'c', w=500, k=k, off=off + 0.1)
        d.text(x + 260, 580, b, 36, 'cream' if j else 'gold', 'EB', 'c', w=500, k=k, off=off + 0.5)
    # 아이콘 1: 기울기 줄어드는 선 + 오르는 비용 막대
    d.svg(f'<path class="ln h1" pathLength="1" d="M200,520 C260,420 320,400 420,395 S560,392 600,392" stroke="{C["gold"]}" stroke-width="7"/>'
          f'<rect id="hc" x="430" y="420" width="44" height="100" fill="{C["red"]}" opacity=".85"/>', k=0, off=0.6)
    d.draw('.h1', d.t(0, 0.9), 1.3)
    d.grow('#hc', d.t(0, 1.8), 'Y', 0.8)
    # 아이콘 2: 상자 셋 + 천장선
    box2 = ''.join(f'<rect x="{770 + q * 90}" y="{455}" width="72" height="72" rx="6" fill="{C["blue"]}" opacity=".9"/>' for q in range(3))
    d.svg(box2 + f'<path class="ln h2" pathLength="1" d="M740,420 L1040,420" stroke="{C["gold"]}" stroke-width="6"/>'
          f'<path id="hm" class="ln" pathLength="1" d="M760,500 C840,470 900,430 1020,380" stroke="{C["cyan"]}" stroke-width="5" opacity=".9"/>', k=1, off=0.4)
    d.draw('.h2', d.t(1, 0.9), 0.7)
    d.draw('#hm', d.t(1, 1.6), 1.0)
    # 아이콘 3: 금 간 판
    d.svg(f'<rect x="1340" y="410" width="240" height="120" rx="10" fill="{C["rail"]}"/>'
          f'<path class="ln h3" pathLength="1" d="M1400,410 L1440,460 L1420,490 L1470,530" stroke="{C["red"]}" stroke-width="6"/>'
          f'<text x="1460" y="480" font-family="EB" font-size="34" fill="{C["cream"]}" text-anchor="middle">NAND</text>', k=1, off=3.2)
    d.draw('.h3', d.t(1, 3.7), 0.6)
    # 판돈 · 첫 확인
    d.div(140, 680, 1640, 140, f'background:rgba(23,36,58,.85);border-left:8px solid {C["gold"]};border-radius:8px', k=2, off=0.1)
    d.text(190, 725, '걸린 것', 30, 'muted', 'B', k=2, off=0.2)
    d.text(360, 725, 'SK하이닉스 · 삼성전자 (같은 D램·HBM)', 38, 'cream', 'EB', k=2, off=0.4)
    d.text(190, 785, '첫 확인', 30, 'muted', 'B', k=2, off=2.0)
    d.text(360, 785, '마이크론 다음 분기 실적', 38, 'gold', 'EB', k=2, off=2.2)


def v_factors(d):
    d.header('수요 전망을 건드린 세 가지')
    items = [('수출 통제 허가', 'export control licensing', 'stamp'), ('데이터센터 규제·자금 조달', 'data center regulations and financing', 'dc'),
             ('소비자 시장 약세', 'consumer market weakness', 'bag')]
    for j, (ko, en, ic) in enumerate(items):
        cx = 380 + j * 580
        off = 0.3 + j * 0.7
        d.div(cx - 150, 320, 300, 300, f'border-radius:50%;background:radial-gradient(circle at 40% 35%,{C["shell"]},{C["black"]});border:3px solid {C["rail"]}', k=0, off=off)
        if ic == 'stamp':
            body = (f'<rect class="ln f{j}" pathLength="1" x="{cx - 70}" y="400" width="140" height="110" rx="8" stroke="{C["cream"]}" stroke-width="6"/>'
                    f'<circle class="ln f{j}" pathLength="1" cx="{cx + 40}" cy="500" r="48" stroke="{C["red"]}" stroke-width="7"/>'
                    f'<path class="ln f{j}" pathLength="1" d="M{cx - 45},430 L{cx + 30},430 M{cx - 45},460 L{cx + 10},460" stroke="{C["muted"]}" stroke-width="6"/>')
        elif ic == 'dc':
            body = (''.join(f'<rect class="ln f{j}" pathLength="1" x="{cx - 80 + q * 56}" y="{400 + (q % 2) * 20}" width="44" height="{130 - (q % 2) * 20}" rx="4" stroke="{C["blue"]}" stroke-width="5"/>' for q in range(3))
                    + f'<circle class="ln f{j}" pathLength="1" cx="{cx + 70}" cy="400" r="30" stroke="{C["gold"]}" stroke-width="6"/>'
                    f'<text x="{cx + 70}" y="412" font-family="BH" font-size="34" fill="{C["gold"]}" text-anchor="middle">$</text>')
        else:
            body = (f'<path class="ln f{j}" pathLength="1" d="M{cx - 70},420 L{cx + 70},420 L{cx + 55},540 L{cx - 55},540 Z" stroke="{C["cream"]}" stroke-width="6"/>'
                    f'<path class="ln f{j}" pathLength="1" d="M{cx - 30},420 C{cx - 30},380 {cx + 30},380 {cx + 30},420" stroke="{C["cream"]}" stroke-width="6"/>'
                    + arrow_path(cx + 95, 410, cx + 95, 520, C['red'], 7, 'ln', f'f{j}'))
        d.svg(body)
        d.draw(f'.f{j}', d.t(0, off + 0.2), 0.9)
        d.text(cx, 680, ko, 40, 'cream', 'EB', 'c', w=560, k=0, off=off + 0.4)
        d.text(cx, 730, en, 24, 'muted', 'R', 'c', w=560, k=0, off=off + 0.6)


def v_split(d):
    d.header('갈라진 시장 — 위는 데이터센터, 아래는 소비자')
    d.svg(f'<path class="ln s0" pathLength="1" d="M140,560 L620,560" stroke="{C["muted"]}" stroke-width="8"/>'
          f'<path class="ln s1" pathLength="1" d="M620,560 C760,560 820,330 1000,320 L1500,300" stroke="{C["blue"]}" stroke-width="10"/>'
          f'<path class="ln s2" pathLength="1" d="M620,560 C760,560 820,740 1000,760 L1300,770" stroke="{C["red"]}" stroke-width="10"/>'
          f'<path class="ln s3" pathLength="1" d="M1300,770 C1420,775 1480,700 1560,640" stroke="{C["green"]}" stroke-width="8" stroke-dasharray="1"/>')
    d.draw('.s0', 0.1, 0.6)
    d.draw('.s1', d.t(0, 0.4), 1.2)
    d.text(1010, 270, '데이터센터 D램 수요 전망', 40, 'blue', 'EB', k=0, off=1.2)
    d.text(1010, 330, '2027·2028년 모두 석 달 전보다 상향', 30, 'cream', 'B', k=0, off=1.6)
    d.draw('.s2', d.t(1, 0.2), 1.2)
    d.text(1010, 640, 'PC 대수: 2026·2027년 해마다 10%대 초반 감소', 32, 'red', 'EB', k=1, off=1.0)
    d.text(1010, 690, '스마트폰 대수: 2026년 10%대 후반 감소 (석 달 전 예상보다 나쁨)', 28, 'cream', 'B', k=1, off=2.6)
    d.draw('.s3', d.t(2, 0.2), 1.0)
    d.text(1580, 600, '2027년 하반기 다시 증가', 30, 'green', 'EB', 'c', w=500, k=2, off=0.8)
    d.text(1580, 560, '회사 전망', 24, 'muted', 'B', 'c', w=400, k=2, off=0.8)


def v_elastic(d):
    d.header('값이 오르면, 사는 양은?')
    # 가격 슬라이더
    d.text(960, 300, '메모리 값', 32, 'muted', 'B', 'c', w=400, k=0, off=0.3)
    d.div(560, 330, 800, 10, f'background:{C["rail"]};border-radius:5px', k=0, off=0.3)
    knob = d.div(560, 318, 34, 34, f'border-radius:50%;background:{C["gold"]};box-shadow:0 0 18px {C["gold"]}', k=0, off=0.4)
    t0 = d.t(1, 0.2)
    span = max(2.0, d.dur - t0 - 0.8)
    d.js.append(f'tl.to("#{knob}",{{x:760,duration:{span / 2:.2f},ease:"sine.inOut"}},{t0:.2f});'
                f'tl.to("#{knob}",{{x:250,duration:{span / 2:.2f},ease:"sine.inOut"}},{t0 + span / 2:.2f});')
    # 낸드: 늘었다 줄었다
    d.card(220, 410, 640, 420, k=1, off=0.0, dark=True)
    d.text(540, 460, '낸드', 46, 'cream', 'BH', 'c', w=600, k=1, off=0.1)
    d.text(540, 510, '값 따라 사는 양이 크게 바뀜', 28, 'muted', 'B', 'c', w=600, k=1, off=0.2)
    nb = d.div(440, 560, 200, 240, f'background:linear-gradient({C["teal"]},{C["navy"]});border-radius:8px 8px 0 0', k=1, off=0.3)
    d.js.append(f'gsap.set("#{nb}",{{transformOrigin:"bottom"}});tl.to("#{nb}",{{scaleY:.35,duration:{span / 2:.2f},ease:"sine.inOut"}},{t0:.2f});'
                f'tl.to("#{nb}",{{scaleY:1,duration:{span / 2:.2f},ease:"sine.inOut"}},{t0 + span / 2:.2f});')
    # D램: 고정
    d.card(1060, 410, 640, 420, k=1, off=1.4, dark=True)
    d.text(1380, 460, 'D램', 46, 'cream', 'BH', 'c', w=600, k=1, off=1.5)
    d.text(1380, 510, '꼭 넣어야 하는 양이 정해짐', 28, 'muted', 'B', 'c', w=600, k=1, off=1.6)
    for j, (dev, gb) in enumerate((('PC 한 대', '최소 16GB'), ('휴대폰 한 대', '최소 12GB'))):
        x = 1120 + j * 300
        d.div(x, 600, 240, 190, f'background:{C["blue"]};border-radius:8px', k=1, off=2.6 + 0.6 * j,
              inner=f'<div class="tx fEB" style="left:0;width:240px;text-align:center;top:40px;font-size:30px;color:{C["ink"]}">{dev}</div>'
                    f'<div class="tx fBH" style="left:0;width:240px;text-align:center;top:95px;font-size:44px;color:{C["ink"]}">{gb}</div>')


def v_asker(d):
    p = d.sc['params']
    d.header()
    d.div(260, 330, 220, 220, f'border-radius:50%;background:radial-gradient(circle at 40% 35%,{C["navy"]},{C["ink"]});border:4px solid {C["gold"]}', at=0.1, rise=20,
          inner=f'<div class="tx fBH" style="left:0;width:212px;text-align:center;top:58px;font-size:84px;color:{C["cream"]}">{p["name"][0]}</div>')
    d.text(370, 610, p['name'], 46, 'cream', 'BH', 'c', w=600, at=0.3)
    d.text(370, 665, p['firm'], 32, 'gold', 'B', 'c', w=600, at=0.45)
    bub = d.div(620, 360, 1080, 200, f'background:{C["paper"]};border-radius:24px;box-shadow:0 18px 40px rgba(0,0,0,.4)', at=0.6, rise=20,
                inner=f'<div class="tx fB" style="left:44px;top:34px;font-size:28px;color:{C["navy"]}">질문</div>'
                      f'<div class="tx fEB" style="left:44px;top:84px;font-size:46px;color:{C["ink"]}">“{p["ask"]}”</div>')
    d.svg(f'<path d="M620,470 L580,520 L660,500 Z" fill="{C["paper"]}"/>', at=0.6)
    # 파형 장식
    bars = ''.join(f'<rect class="wv" x="{640 + q * 26}" y="{640}" width="12" height="80" rx="6" fill="{C["blue"]}" opacity=".7"/>' for q in range(40))
    d.svg(bars, at=0.8)
    d.js.append(f'gsap.set(".wv",{{transformOrigin:"50% 50%"}});tl.fromTo(".wv",{{scaleY:.15}},{{scaleY:function(i){{return .25+.75*Math.abs(Math.sin(i*1.7));}},duration:.5,stagger:.03,ease:"sine.out"}},0.9);')


def v_tam(d):
    d.header('수요를 건드린 요인, 얼마나 큰가')
    d.text(160, 360, '2027·2028년 업계 전체 메모리 수요 (비트 기준)', 34, 'muted', 'B', k=0)
    full = d.div(160, 400, 1600, 140, f'background:linear-gradient(90deg,{C["navy"]},{C["blue"]});border-radius:10px')
    d.grow(f'#{full}', 0.3, 'X', 1.2, 'left center')
    d.text(960, 470, '전체 = 100', 44, 'ink', 'BH', 'c', w=800, at=1.0)
    # 한 자릿수: 1~9% 범위
    rng = d.div(160 + 1600 * .91, 380, 1600 * .08, 180,
                f'background:repeating-linear-gradient(45deg,{C["red"]} 0 10px,rgba(255,150,136,.35) 10px 20px);border:3px solid {C["red"]};border-radius:6px', k=0, off=0.8)
    d.svg(f'<path class="ln br" pathLength="1" d="M{160 + 1600 * .91},590 L{160 + 1600 * .91},610 L{160 + 1600 * .99},610 L{160 + 1600 * .99},590" stroke="{C["red"]}" stroke-width="5"/>')
    d.draw('.br', d.t(0, 1.4), 0.6)
    d.text(1600, 660, '요인 모두 합쳐 = 한 자릿수 %', 42, 'red', 'EB', 'r', w=1200, k=0, off=1.6)
    d.text(1600, 712, '(1~9% 어딘가 · 회사는 범위로만 말함)', 28, 'cream', 'B', 'r', w=1200, k=0, off=2.0)
    d.div(160, 760, 660, 70, f'border:3px solid {C["gold"]};border-radius:8px', k=1, off=0.2,
          inner=f'<div class="tx fEB" style="left:24px;top:14px;font-size:34px;color:{C["gold"]}">회사 추정 · 실적으로 확인 필요</div>')


def v_decel(d):
    d.header('D램 값, 석 달 사이 얼마나 올랐나', '분기 대비 가격 변화 · 회사 발표 범위')
    base, top = 800, 70.0
    H = 470
    d.svg(''.join(f'<line x1="300" x2="1500" y1="{base - H * v / top:.0f}" y2="{base - H * v / top:.0f}" stroke="{C["rail"]}" stroke-width="2"/>'
                  f'<text x="280" y="{base - H * v / top + 10:.0f}" font-family="B" font-size="26" fill="{C["muted"]}" text-anchor="end">{v}%</text>' for v in (0, 20, 40, 60)), at=0.2)
    bars = [('회계 2026년 3분기', 60, 63, '60%대 초반', 'blue'), ('4분기', 17, 19, '10%대 후반', 'blue'), ('2027년 1분기', 10, 10, '약 10%', 'gold')]
    for j, (lab, lo, hi, txt, col) in enumerate(bars):
        x = 430 + j * 360
        h = H * lo / top
        i = d.div(x, base - h, 160, h, f'background:linear-gradient({C[col]},{C["navy"]});border-radius:8px 8px 0 0')
        d.grow(f'#{i}', d.t(1, 0.1 + 1.6 * j), 'Y', 0.9)
        if hi > lo:
            d.div(x, base - H * hi / top, 160, H * (hi - lo) / top, f'background:repeating-linear-gradient(45deg,{C[col]} 0 6px,transparent 6px 12px);opacity:.8',
                  k=1, off=0.8 + 1.6 * j)
        d.text(x + 80, base - H * hi / top - 40, txt, 36, 'cream', 'EB', 'c', w=360, k=1, off=0.7 + 1.6 * j)
        d.text(x + 80, base + 40, lab, 28, 'muted', 'B', 'c', w=360, k=1, off=0.2 + 1.6 * j)
    d.svg(arrow_path(560, base - H * 66 / top, 1280, base - H * 18 / top, C['red'], 6, 'ln', 'dar'))
    d.draw('.dar', d.t(2, 0.3), 1.0)
    d.text(1520, 330, '값은 계속 오름', 36, 'cream', 'EB', 'l', k=2, off=0.4)
    d.text(1520, 390, '오르는 폭은 줄어듦', 36, 'red', 'EB', 'l', k=2, off=1.2)


def v_gm(d):
    d.header('총이익률 — 세 분기째 87% 근처', '세로축은 80%부터 · 마지막 점은 회사 전망')
    x0, base, H = 360, 780, 440
    lo, hi = 80, 90
    Y = lambda v: base - H * (v - lo) / (hi - lo)
    d.svg(''.join(f'<line x1="300" x2="1560" y1="{Y(v):.0f}" y2="{Y(v):.0f}" stroke="{C["rail"]}" stroke-width="2"/>'
                  f'<text x="280" y="{Y(v) + 10:.0f}" font-family="B" font-size="26" fill="{C["muted"]}" text-anchor="end">{v}%</text>' for v in (80, 85, 90)), at=0.2)
    pts = [(x0, 84.9, '26년 3분기', '84.9%'), (x0 + 380, 87.0, '4분기', '87.0%'), (x0 + 760, 87.0, '27년 1분기', '87.0%'), (x0 + 1140, 87.0, '2분기 전망', '약 87%')]
    path = ' L'.join(f'{x},{Y(v):.0f}' for x, v, _, _ in pts[:3])
    d.svg(f'<rect id="plat" x="{x0 + 330}" y="{Y(88.2):.0f}" width="{860}" height="{Y(85.8) - Y(88.2):.0f}" rx="10" fill="{C["gold"]}" opacity=".14"/>'
          f'<path class="ln g0" pathLength="1" d="M{path}" stroke="{C["gold"]}" stroke-width="8" stroke-linecap="round"/>'
          f'<path class="ln g1" pathLength="1" d="M{pts[2][0]},{Y(87):.0f} L{pts[3][0]},{Y(87):.0f}" stroke="{C["gold"]}" stroke-width="8" stroke-dasharray="1"/>')
    d.js.append(f'tl.fromTo("#plat",{{opacity:0}},{{opacity:.14,duration:.6}},{d.t(1, 0.2):.2f});')
    d.draw('.g0', d.t(0, 0.2), 2.4, 'none')
    d.js.append(f'tl.fromTo(".g1",{{opacity:0}},{{opacity:.6,duration:.6}},{d.t(1, 0.3):.2f});')
    for j, (x, v, lab, txt) in enumerate(pts):
        at = d.t(0, 0.2 + 0.8 * j) if j < 3 else d.t(1, 0.4)
        d.div(x - 14, Y(v) - 14, 28, 28, f'border-radius:50%;background:{C["gold"]}' + (';opacity:.6' if j == 3 else ''), at=at)
        d.text(x, Y(v) - 52, txt, 40, 'cream', 'BH', 'c', w=300, at=at)
        d.text(x, base + 44, lab, 28, 'muted', 'B', 'c', w=300, at=at)
    d.text(x0 + 760, Y(88.2) - 100, '세 분기째 87% 근처', 36, 'gold', 'EB', 'c', w=600, k=1, off=0.8)


def v_scale(d):
    d.header('값이 오른 만큼, 비용도 올랐다')
    cx, cy = 960, 420
    d.svg(f'<path d="M{cx - 40},820 L{cx + 40},820 L{cx + 10},{cy} L{cx - 10},{cy} Z" fill="{C["steel"]}"/>'
          f'<circle cx="{cx}" cy="{cy}" r="16" fill="{C["gold"]}"/>', at=0.1)
    beam = d.div(cx - 560, cy - 8, 1120, 16, f'background:{C["steel"]};border-radius:8px', at=0.1)
    pl = d.div(cx - 700, cy + 120, 300, 40, f'background:{C["rail"]};border-radius:0 0 140px 140px', at=0.1)
    pr = d.div(cx + 400, cy + 120, 300, 40, f'background:{C["rail"]};border-radius:0 0 140px 140px', at=0.1)
    d.svg(f'<line id="sl1" x1="{cx - 550}" y1="{cy}" x2="{cx - 550}" y2="{cy + 120}" stroke="{C["muted"]}" stroke-width="3"/>'
          f'<line id="sl2" x1="{cx + 550}" y1="{cy}" x2="{cx + 550}" y2="{cy + 120}" stroke="{C["muted"]}" stroke-width="3"/>', at=0.1)
    # 왼쪽: 값 상승
    lw = d.div(cx - 660, cy + 10, 220, 110, f'background:linear-gradient({C["blue"]},{C["navy"]});border-radius:10px', k=0, off=0.3, rise=-60,
               inner=f'<div class="tx fBH" style="left:0;width:220px;text-align:center;top:30px;font-size:40px;color:{C["ink"]}">값 상승 ↑</div>')
    d.js.append(f'gsap.set(["#{beam}"],{{transformOrigin:"50% 50%"}});tl.to("#{beam}",{{rotation:-9,duration:.8,ease:"power2.out"}},{d.t(0, 0.6):.2f});'
                f'tl.to(["#{pl}","#{lw}","#sl1"],{{y:85,duration:.8,ease:"power2.out"}},{d.t(0, 0.6):.2f});'
                f'tl.to(["#{pr}","#sl2"],{{y:-85,duration:.8,ease:"power2.out"}},{d.t(0, 0.6):.2f});')
    costs = ['성과급', '재료비', '가동 준비']
    cids = []
    for j, c in enumerate(costs):
        w = d.div(cx + 440, cy + 120 - 48 * (j + 1), 220, 44, f'background:{C["red"]};border-radius:8px;opacity:0',
                  inner=f'<div class="tx fEB" style="left:0;width:220px;text-align:center;top:6px;font-size:28px;color:{C["ink"]}">{c}</div>')
        cids.append(f'"#{w}"')
        at = d.t(1, 0.6 + 1.1 * j)
        d.js.append(f'tl.fromTo("#{w}",{{opacity:0,y:-420}},{{opacity:1,y:-85,duration:.6,ease:"bounce.out"}},{at:.2f});')
    tb = d.t(1, 0.6 + 2.2 + 0.7)
    d.js.append(f'tl.to("#{beam}",{{rotation:0,duration:.9,ease:"power2.inOut"}},{tb:.2f});'
                f'tl.to(["#{pl}","#{lw}","#sl1","#{pr}","#sl2",{",".join(cids)}],{{y:0,duration:.9,ease:"power2.inOut"}},{tb:.2f});')
    d.text(cx, 300, '87%', 70, 'gold', 'BH', 'c', w=400, k=1, off=3.6)
    d.text(cx, 360, '이익률 제자리', 30, 'cream', 'B', 'c', w=500, k=1, off=3.8)
    d.div(1480, 700, 330, 120, f'border:3px dashed {C["gold"]};border-radius:12px', k=2, off=2.2,
          inner=f'<div class="tx fEB" style="left:0;width:324px;text-align:center;top:22px;font-size:32px;color:{C["gold"]}">단서 하나 더</div>'
                f'<div class="tx fBH" style="left:0;width:324px;text-align:center;top:62px;font-size:38px;color:{C["cream"]}">계약</div>')


def v_sca(d):
    d.header('전략 고객 계약 — 몇 년짜리, 물량을 약속', '9월 30일 원고 · 회사 추정')
    d.text(160, 330, '2030년까지 마이크론 매출', 34, 'muted', 'B', k=0, off=0.2)
    d.div(160, 360, 1600, 110, f'background:{C["rail"]};border-radius:10px', k=0, off=0.2)
    sca = d.div(160, 360, 560, 110, f'background:linear-gradient(90deg,{C["gold"]},{C["copper"]});border-radius:10px 0 0 10px')
    d.grow(f'#{sca}', d.t(1, 0.2), 'X', 1.0, 'left center')
    d.text(440, 418, '35% 이상', 46, 'ink', 'BH', 'c', w=520, k=1, off=0.9)
    d.svg(arrow_path(740, 415, 840, 415, C['gold'], 5, 'ln', 'sx'))
    d.draw('.sx', d.t(1, 1.2), 0.5)
    d.text(870, 418, '전략 고객 계약 (약속 물량 안 가져가도 값을 냄)', 30, 'cream', 'EB', k=1, off=1.4)
    # 확대
    d.svg(f'<path class="ln zz" pathLength="1" d="M160,480 L160,560 M720,480 L1760,560" stroke="{C["muted"]}" stroke-width="3" stroke-dasharray="1"/>')
    d.draw('.zz', d.t(2, 0.0), 0.6)
    a = d.div(160, 570, 1200, 150, f'background:linear-gradient({C["blue"]},{C["navy"]});border-radius:10px 0 0 10px')
    b = d.div(1360, 570, 400, 150, f'background:repeating-linear-gradient(45deg,{C["teal"]} 0 12px,{C["shell"]} 12px 24px);border-radius:0 10px 10px 0')
    d.grow(f'#{a}', d.t(2, 0.3), 'X', 1.0, 'left center')
    d.grow(f'#{b}', d.t(2, 3.6), 'X', 0.8, 'left center')
    d.text(760, 615, '4분의 3 · 가격 틀', 44, 'ink', 'BH', 'c', w=1100, k=2, off=1.0)
    d.text(760, 675, '대부분 바닥과 천장이 있는 범위', 30, 'ink', 'EB', 'c', w=1100, k=2, off=1.6)
    d.text(1560, 615, '4분의 1', 44, 'cream', 'BH', 'c', w=380, k=2, off=4.0)
    d.text(1560, 675, '그때 시장 가격', 30, 'cream', 'EB', 'c', w=380, k=2, off=4.3)
    d.svg(f'<rect x="300" y="740" width="50" height="40" rx="6" fill="{C["gold"]}"/><path d="M310,740 L310,725 C310,700 340,700 340,725 L340,740" fill="none" stroke="{C["gold"]}" stroke-width="6"/>', k=2, off=1.6)
    d.text(370, 764, '값이 범위 안에 묶임', 30, 'gold', 'EB', k=2, off=1.8)


def v_band(d):
    d.header('값이 오를 때, 계약 값은 천장에서 멈춘다', '설명용 그림 · 실제 가격 아님')
    x0, x1 = 260, 1560
    fl, ce = 700, 520
    d.svg(f'<rect id="band" x="{x0}" y="{ce}" width="{x1 - x0}" height="{fl - ce}" fill="{C["gold"]}" opacity=".12"/>'
          f'<path class="ln bc" pathLength="1" d="M{x0},{ce} L{x1},{ce}" stroke="{C["gold"]}" stroke-width="5"/>'
          f'<path class="ln bf" pathLength="1" d="M{x0},{fl} L{x1},{fl}" stroke="{C["gold"]}" stroke-width="5"/>', at=0.2)
    d.draw('.bc', 0.2, 0.8)
    d.draw('.bf', 0.4, 0.8)
    d.text(x1 + 20, ce, '천장', 34, 'gold', 'EB', k=0, off=0.0)
    d.text(x1 + 20, fl, '바닥', 34, 'gold', 'EB', k=0, off=0.0)
    mk = f'M{x0},640 C500,610 640,560 800,500 S1100,380 {x1},300'
    ct = f'M{x0},640 C500,610 640,560 760,{ce} L{x1},{ce}'
    d.svg(f'<path id="gap" d="{mk} L{x1},{ce} L760,{ce} Z" fill="url(#hatch)" opacity="0"/>'
          f'<defs><pattern id="hatch" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="16" fill="{C["blue"]}" opacity=".35"/></pattern></defs>'
          f'<path class="ln mk" pathLength="1" d="{mk}" stroke="{C["blue"]}" stroke-width="8"/>'
          f'<path class="ln ct" pathLength="1" d="{ct}" stroke="{C["copper"]}" stroke-width="8"/>')
    d.draw('.mk', d.t(0, 0.3), 2.0, 'none')
    d.text(1330, 270, '시장 가격', 34, 'blue', 'EB', k=0, off=1.8)
    d.draw('.ct', d.t(1, 2.0), 2.0, 'none')
    d.text(1180, ce + 46, '계약 값 (천장에서 멈춤)', 32, 'copper', 'EB', k=1, off=3.6)
    d.js.append(f'tl.to("#gap",{{opacity:1,duration:.8}},{d.t(2, 0.0):.2f});')
    d.text(1180, 400, '못 따라가는 몫', 34, 'cream', 'EB', k=2, off=0.4)
    # 떨어질 때: 바닥에서 받침 (흐린 선)
    d.svg(f'<path class="ln dn" pathLength="1" d="M{x0},640 C420,660 520,{fl} 640,{fl} L900,{fl}" stroke="{C["muted"]}" stroke-width="5" stroke-dasharray="1" opacity=".7"/>'
          f'<path class="ln dn2" pathLength="1" d="M520,690 C600,760 700,800 900,820" stroke="{C["muted"]}" stroke-width="4" opacity=".45"/>')
    d.draw('.dn2', d.t(1, 0.3), 1.0)
    d.draw('.dn', d.t(1, 0.6), 1.2)
    d.text(940, 790, '떨어질 때는 바닥이 받침', 28, 'muted', 'B', k=1, off=1.2)


def v_rpo(d):
    d.header('장부에 적힌 계약 — 잔여 이행 의무')
    d.text(960, 300, '이번 분기 말 전략 고객 계약', 32, 'muted', 'B', 'c', w=800, k=0, off=0.2)
    c = d.text(960, 380, '0', 90, 'gold', 'BH', 'c', w=400, k=0, off=0.3)
    d.count(c, 0, 29, d.t(0, 0.4), 1.4, 'int', '건')
    for j, (lab, sub) in enumerate((('약속한 물량', '29건 계약에서'), ('계약의 바닥 값', '가격 틀의 최저'))):
        x = 200 + j * 560
        d.card(x, 480, 440, 200, k=1, off=0.6 + 0.9 * j)
        d.text(x + 220, 550, lab, 42, 'ink', 'BH', 'c', w=420, k=1, off=0.7 + 0.9 * j)
        d.text(x + 220, 620, sub, 28, 'navy', 'EB', 'c', w=420, k=1, off=0.8 + 0.9 * j)
    d.text(700, 580, '×', 70, 'gold', 'BH', 'c', w=100, k=1, off=1.4)
    d.text(1260, 580, '=', 70, 'gold', 'BH', 'c', w=100, k=1, off=2.2)
    d.card(1330, 460, 440, 240, k=1, off=2.4, focus=True)
    d.text(1550, 520, '잔여 이행 의무', 30, 'navy', 'EB', 'c', w=420, k=1, off=2.5)
    r = d.text(1550, 600, '0', 64, 'amber', 'BH', 'c', w=420, k=1, off=2.6)
    d.count(r, 0, 1720, d.t(1, 2.6), 1.6, 'int', '억 달러', '약 ')
    d.text(1550, 662, '아직 매출이 안 된 몫', 26, 'navy', 'B', 'c', w=420, k=1, off=2.8)
    st = d.div(1330, 740, 440, 80, f'border:4px solid {C["red"]};border-radius:10px', k=2, off=1.2, rise=0,
               inner=f'<div class="tx fBH" style="left:0;width:432px;text-align:center;top:16px;font-size:38px;color:{C["red"]}">바닥 값 기준 · 보수적</div>')
    d.js.append(f'gsap.set("#{st}",{{rotation:-4}});tl.fromTo("#{st}",{{scale:1.6}},{{scale:1,duration:.4,ease:"back.out(2)"}},{d.t(2, 1.2):.2f});')


def v_tanks(d):
    d.header('물량은 이미 얼마나 묶였나', '전략·연간·기타 약정 합계 · 메흐로트라 답변')
    for j, (lab, pct, txt) in enumerate((('2027 회계연도', 80, '80%'), ('2028 회계연도', 50, '약 절반'))):
        x = 420 + j * 640
        d.div(x, 330, 360, 460, f'border:5px solid {C["muted"]};border-top:none;border-radius:0 0 36px 36px;background:rgba(12,24,41,.55)', at=0.1 + 0.2 * j)
        h = 450 * pct / 100
        f = d.div(x + 5, 785 - h, 350, h, f'background:linear-gradient({C["blue"]},{C["navy"]});border-radius:0 0 30px 30px')
        d.grow(f'#{f}', d.t(0, 0.3 + 1.6 * j), 'Y', 1.2)
        d.text(x + 180, 760 - h + 70, txt, 64, 'ink' if pct > 40 else 'cream', 'BH', 'c', w=340, k=0, off=1.2 + 1.6 * j)
        d.text(x + 180, 830, lab, 34, 'cream', 'EB', 'c', w=400, at=0.2 + 0.2 * j)
        lock = d.svg(f'<rect x="{x + 290}" y="{790 - h - 70}" width="56" height="44" rx="6" fill="{C["gold"]}"/><path d="M{x + 300},{790 - h - 70} L{x + 300},{790 - h - 86} C{x + 300},{790 - h - 112} {x + 336},{790 - h - 112} {x + 336},{790 - h - 86} L{x + 336},{790 - h - 70}" fill="none" stroke="{C["gold"]}" stroke-width="6"/>', k=1, off=0.6 + 0.5 * j)
    d.text(1600, 420, '물량 = 묶임', 40, 'cream', 'EB', 'l', w=300, k=1, off=0.2)
    d.text(1600, 480, '값 = 상당 부분', 32, 'gold', 'EB', 'l', w=300, k=1, off=1.8)
    d.text(1600, 525, '바닥~천장 사이', 32, 'gold', 'EB', 'l', w=300, k=1, off=2.0)


def v_wafer(d):
    d.header('같은 양의 메모리에 드는 웨이퍼', '회사 추정 교환 비율(trade ratio)')
    cols = [('일반 D램', 1, '1'), ('HBM3E', 3, '약 3배'), ('HBM4E', 4, '4배 가까이'), ('HBM5', 5, '5배 넘게')]
    for j, (lab, nwf, txt) in enumerate(cols):
        cx = 330 + j * 380
        k, off = (0, 1.0 + 0.4 * j) if j == 0 else (1, 0.4 + 1.1 * (j - 1))
        for q in range(nwf):
            i = d.div(cx - 120, 700 - q * 46, 240, 64, f'border-radius:50%;background:radial-gradient(ellipse at 40% 35%,#e9edf3,{C["steel"]} 60%,{C["shell"]});box-shadow:0 6px 10px rgba(0,0,0,.45)')
            d.js.append(f'tl.fromTo("#{i}",{{opacity:0,y:-160}},{{opacity:1,y:0,duration:.45,ease:"bounce.out"}},{d.t(k, off + 0.15 * q):.2f});')
        d.text(cx, 790, lab, 38, 'cream' if j == 0 else 'gold', 'BH', 'c', w=360, k=k, off=off)
        d.text(cx, 700 - nwf * 46 - 40, txt, 34, 'cream', 'EB', 'c', w=360, k=k, off=off + 0.3 + 0.15 * nwf)
    # 공장 시간선 (셋째 문장)
    ov = d.div(0, 140, 1920, 740, 'background:#15171c', k=2, off=0.0)
    d.text(960, 330, '새 공장도 바로 늘지 않는다', 48, 'cream', 'BH', 'c', w=1600, k=2, off=0.2)
    d.svg(f'<path class="ln wx" pathLength="1" d="M200,760 L1720,760" stroke="{C["muted"]}" stroke-width="4"/>'
          f'<path class="ln wr" pathLength="1" d="M700,750 C900,745 1000,700 1150,600 S1500,470 1700,450" stroke="{C["gold"]}" stroke-width="8"/>', k=2, off=0.2)
    d.draw('.wx', d.t(2, 0.3), 0.8)
    for j, (x, lab) in enumerate(((300, '2027년 초'), (700, '2027년 중반'), (1150, '2028년'), (1600, '2029년'))):
        d.text(x, 805, lab, 28, 'muted', 'B', 'c', w=300, k=2, off=0.6)
    d.div(684, 690, 32, 32, f'border-radius:50%;background:{C["gold"]};box-shadow:0 0 20px {C["gold"]}', k=2, off=1.8)
    d.text(700, 640, 'ID1 첫 생산 (아이다호)', 34, 'gold', 'EB', 'c', w=500, k=2, off=2.0)
    d.draw('.wr', d.t(2, 3.0), 2.4)
    d.text(960, 420, '의미 있는 양까지 몇 분기', 34, 'cream', 'EB', 'c', w=600, k=2, off=4.4)
    d.text(960, 465, '(곡선 모양은 설명용)', 24, 'muted', 'B', 'c', w=600, k=2, off=4.6)


def v_offset(d):
    d.header('줄어든 수요, 누가 메우나', '메흐로트라 답변 · 회사 설명')
    # 신흥 클라우드 흐름
    for j, (lab, col) in enumerate((('자금 조달', 'muted'), ('신흥 클라우드', 'blue'), ('메모리 구매', 'gold'))):
        x = 240 + j * 520
        d.card(x, 300, 400, 120, k=0, off=0.4 + 0.7 * j, dark=True,
               inner=f'<div class="tx fEB" style="left:0;width:400px;text-align:center;top:36px;font-size:40px;color:{C[col]}">{lab}</div>')
        if j:
            d.svg(arrow_path(x - 110, 360, x - 20, 360, C['gold'], 6, 'ln', f'oa{j}'))
            d.draw(f'.oa{j}', d.t(0, 0.4 + 0.7 * j), 0.4)
    # 막대 두 개
    d.text(300, 520, '동남아·신흥 클라우드', 34, 'cream', 'EB', k=1, off=0.0)
    a = d.div(760, 490, 700, 64, f'background:{C["red"]};border-radius:8px', k=1, off=0.0)
    d.js.append(f'gsap.set("#{a}",{{transformOrigin:"left center"}});tl.to("#{a}",{{scaleX:.55,duration:1,ease:"power2.inOut"}},{d.t(1, 0.8):.2f});')
    d.text(300, 640, '다른 대형 데이터센터 고객', 34, 'cream', 'EB', k=1, off=1.6)
    b = d.div(760, 610, 700, 64, f'background:linear-gradient(90deg,{C["navy"]},{C["blue"]});border-radius:8px', k=1, off=1.6)
    d.js.append(f'gsap.set("#{b}",{{transformOrigin:"left center"}});tl.fromTo("#{b}",{{scaleX:.7}},{{scaleX:1.4,duration:1.2,ease:"power2.out"}},{d.t(1, 2.6):.2f});')
    d.text(1500, 760, '줄어든 몫보다 더 늘었다 (회사 설명)', 30, 'blue', 'EB', 'r', w=1200, k=1, off=3.6)
    d.js.append(f'tl.to("#{b}",{{scaleX:.6,opacity:.45,duration:1.2,ease:"power2.inOut"}},{d.t(2, 0.6):.2f});')
    d.text(1700, 642, '?', 80, 'red', 'BH', 'c', w=120, k=2, off=1.2)


def v_doubts(d):
    d.header('같은 콜, 애널리스트의 의심')
    qs = [('팀 아큐리 · UBS', '중국 고객 계약 이탈?'), ('크리시 산카르 · TD 코웬', '수요 식으면 공장 늦추나?'), ('벤 라이체스 · 멜리어스', '87%는 얼마나 가나?')]
    for j, (who, q) in enumerate(qs):
        y = 300 + j * 170
        d.card(140, y, 760, 140, k=1, off=0.2 + 1.2 * j)
        d.text(180, y + 42, who, 28, 'navy', 'EB', k=1, off=0.3 + 1.2 * j)
        d.text(180, y + 96, q, 40, 'ink', 'BH', k=1, off=0.4 + 1.2 * j)
        d.svg(arrow_path(920, y + 70, 1060, 560, C['muted'], 4, 'ln', f'da{j}'))
        d.draw(f'.da{j}', d.t(2, 0.2 + 0.2 * j), 0.6)
    d.card(1080, 400, 700, 330, k=2, off=0.4, dark=True)
    d.text(1430, 450, '회사의 답', 32, 'gold', 'B', 'c', w=600, k=2, off=0.5)
    d.text(1430, 530, '2027·28년 수요 > 공급', 40, 'cream', 'EB', 'c', w=660, k=2, off=1.0)
    d.text(1430, 600, '식으면 장비 투자 속도로 조절', 36, 'cream', 'EB', 'c', w=660, k=2, off=3.2)
    st = d.div(1180, 770, 500, 70, f'border:4px solid {C["red"]};border-radius:10px', k=3, off=0.3,
               inner=f'<div class="tx fBH" style="left:0;width:492px;text-align:center;top:12px;font-size:36px;color:{C["red"]}">회사 밖 자료 확인 전</div>')
    d.js.append(f'gsap.set("#{st}",{{rotation:-3}});')
    d.text(520, 260, '같은 고리를 겨눈 질문', 30, 'muted', 'B', 'c', w=700, k=0, off=0.2)


def v_answer(d):
    d.header('처음 질문으로 — 조건부 답')
    d.text(960, 300, '2028년까지 빠듯하다는데, 이익률은 왜 87%에서 멈췄나', 44, 'cream', 'BH', 'c', w=1800, k=0, off=0.4)
    d.div(330, 350, 1260, 90, f'background:{C["gold"]};border-radius:10px', k=1, off=0.2,
          inner=f'<div class="tx fEB" style="left:0;width:1260px;text-align:center;top:22px;font-size:38px;color:{C["ink"]}">값이 꺾인 게 아니라 · 오르는 폭 ↓ · 비용 ↑</div>')
    d.svg(f'<path class="ln a0" pathLength="1" d="M960,450 L960,500 C960,540 600,520 520,580" stroke="{C["green"]}" stroke-width="7"/>'
          f'<path class="ln a1" pathLength="1" d="M960,450 L960,500 C960,540 1320,520 1400,580" stroke="{C["red"]}" stroke-width="7"/>')
    d.draw('.a0', d.t(2, 0.0), 0.8)
    d.card(170, 590, 700, 250, k=2, off=0.4, dark=True)
    d.text(520, 635, '얕은 쪽', 44, 'green', 'BH', 'c', w=660, k=2, off=0.5)
    d.text(520, 705, '데이터센터·HBM 이 빈자리 메움', 32, 'cream', 'EB', 'c', w=660, k=2, off=1.6)
    d.text(520, 760, '새 공장은 몇 분기씩 더딤', 32, 'cream', 'EB', 'c', w=660, k=2, off=3.4)
    d.draw('.a1', d.t(3, 0.0), 0.8)
    d.card(1050, 590, 700, 250, k=3, off=0.4, dark=True)
    d.text(1400, 635, '깊은 쪽', 44, 'red', 'BH', 'c', w=660, k=3, off=0.5)
    d.text(1400, 705, '낸드·소비자 약세가 D램으로', 32, 'cream', 'EB', 'c', w=660, k=3, off=1.4)
    d.text(1400, 760, '메우던 큰 고객의 주문 감소', 32, 'cream', 'EB', 'c', w=660, k=3, off=3.2)
    d.text(1780, 820, '가설', 28, 'gold', 'EB', 'r', w=300, k=3, off=4.6)


def v_watch(d):
    d.header('다음 분기 실적에서 볼 것', '마이크론 회계 2027년 2분기')
    g = [('D램 값 오르는 폭', '이번 약 10%', '더 줄어드나', 0.25), ('총이익률', '이번 87.0%', '87% 근처 지키나', 0.6), ('낸드 출하량', '회사: 다음 분기 감소', '얼마나 줄어드나', 0.35)]
    for j, (lab, now, ask, val) in enumerate(g):
        cx = 380 + j * 580
        k = j + 1
        d.card(cx - 250, 300, 500, 520, k=k, off=0.0, dark=True)
        d.text(cx, 350, f'{j + 1}. {lab}', 36, 'gold', 'BH', 'c', w=480, k=k, off=0.1)
        d.svg(f'<path d="M{cx - 150},590 A150,150 0 0 1 {cx + 150},590" fill="none" stroke="{C["rail"]}" stroke-width="22" stroke-linecap="round"/>'
              f'<path class="ln gg{j}" pathLength="1" d="M{cx - 150},590 A150,150 0 0 1 {cx + 150},590" fill="none" stroke="{C["blue"]}" stroke-width="22" stroke-linecap="round" stroke-dasharray="1"/>', k=k, off=0.2)
        d.js.append(f'tl.fromTo(".gg{j}",{{strokeDashoffset:1}},{{strokeDashoffset:{1 - val},duration:1,ease:"power2.out"}},{d.t(k, 0.4):.2f});')
        nd = d.div(cx - 4, 450, 8, 140, f'background:{C["cream"]};border-radius:4px', k=k, off=0.2)
        d.js.append(f'gsap.set("#{nd}",{{transformOrigin:"50% 100%",rotation:-90}});tl.to("#{nd}",{{rotation:{-90 + 180 * val:.0f},duration:1,ease:"power2.out"}},{d.t(k, 0.4):.2f});')
        d.text(cx, 660, now, 32, 'cream', 'EB', 'c', w=480, k=k, off=0.8)
        d.text(cx, 740, ask, 34, 'gold', 'EB', 'c', w=480, k=k, off=1.2)


def v_wrong(d):
    d.header('이 답이 틀릴 수 있는 경우')
    items = [('큰 고객 수요가 예상보다 빨리 ↑', '→ 이익률 다시 오를 수 있음', 'green', 0), ('새 계약의 더 높은 바닥·천장 반영', '→ 오르는 폭 다시 커질 수 있음', 'gold', 1),
             ('수출 통제·신흥 클라우드 자금 > 한 자릿수', '→ D램도 흔들릴 수 있음', 'red', 2)]
    for j, (a, b, col, k) in enumerate(items):
        y = 290 + j * 150
        d.div(160, y, 1600, 128, f'background:rgba(23,36,58,.9);border-left:10px solid {C[col]};border-radius:8px', k=k, off=0.3)
        d.text(220, y + 42, a, 38, 'cream', 'EB', k=k, off=0.5)
        d.text(220, y + 94, b, 30, col, 'EB', k=k, off=1.2)
    d.div(160, 752, 1600, 96, f'border:3px dashed {C["blue"]};border-radius:8px', k=3, off=0.2,
          inner=f'<div class="tx fEB" style="left:30px;top:12px;font-size:30px;color:{C["blue"]}">SK하이닉스·삼성전자 ≠ 마이크론 — 계약 조건·제품 구성이 달라 숫자를 옮기지 않음</div>'
                f'<div class="tx fB" style="left:30px;top:54px;font-size:24px;color:{C["muted"]}">실적 하나로 사이클의 깊이를 판정할 수는 없음</div>')

def v_summary(d):
    p = d.sc['params']
    d.header()
    d.text(960, 190, p['title'], 52, 'cream', 'BH', 'c', w=1700, at=0.1)
    for j, (lab, note) in enumerate(zip(p['labels'], p['notes'])):
        cx = 380 + j * 580
        at = 0.6 + 0.9 * j
        d.card(cx - 250, 290, 500, 270, at=at, dark=True)
        d.text(cx, 370, f'{j + 1}', 44, 'gold', 'BH', 'c', w=100, at=at)
        d.text(cx, 440, lab, 44, 'cream', 'BH', 'c', w=480, at=at + 0.15)
        d.text(cx, 510, note, 30, 'muted', 'EB', 'c', w=480, at=at + 0.3)
        if j:
            d.svg(arrow_path(cx - 320, 425, cx - 262, 425, C['gold'], 6, 'ln', f'sa{j}'))
            d.draw(f'.sa{j}', at - 0.2, 0.4)
    v = d.div(160, 620, 1600, 110, f'background:{C["gold"]};border-radius:10px', at=3.4,
              inner=f'<div class="tx fBH" style="left:0;width:1600px;text-align:center;top:30px;font-size:44px;color:{C["ink"]}">{p["verdict"]}</div>')
    d.text(1760, 790, p['foot'] + ' · 가설', 30, 'gold', 'EB', 'r', w=1200, at=4.0)


def v_bite(d, words, rms):
    """원음 장면: 화자 사진(천천히 다가감) + 말하는 순간 떠오르는 핵심 구절 + 음성 파형(실제 음량)"""
    p = d.sc['params']
    spk = p['speaker']
    d.header()
    d.div(120, 160, 620, 700, f'border-radius:16px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.55);border:3px solid {C["rail"]}', at=0.0,
          inner=f'<img id="sp" src="{photo(spk["photo"])}" style="width:100%;height:100%;object-fit:cover;object-position:50% 22%">')
    d.js.append(f'tl.fromTo("#sp",{{scale:1.0}},{{scale:1.08,duration:{d.dur:.2f},ease:"none"}},0);')
    d.div(120, 770, 620, 90, 'background:linear-gradient(transparent,rgba(12,24,41,.92));border-radius:0 0 16px 16px', at=0.0)
    d.text(150, 812, f'{spk["name"]} · {spk["role"]}', 32, 'cream', 'EB', at=0.2)
    d.text(830, 220, '원음 · 공식 웹캐스트', 28, 'gold', 'B', at=0.2)
    keys = p['keys']
    y0 = 300
    ids = []
    for j, (t, k) in enumerate(keys):
        y = y0 + j * 108
        i = d.div(830, y, 960, 88, f'background:rgba(23,36,58,.92);border-left:8px solid {C["gold"]};border-radius:8px',
                  at=max(0.1, t - 0.15), rise=26,
                  inner=f'<div class="tx fEB" style="left:28px;top:18px;font-size:42px;color:{C["cream"]}">{k}</div>')
        ids.append((i, t))
    for j, (i, t) in enumerate(ids[:-1]):
        nt = ids[j + 1][1]
        d.js.append(f'tl.to("#{i}",{{opacity:.45,duration:.4}},{max(0.2, nt - 0.15):.2f});')
    # 파형: 실제 음량(rms, 30fps) — 시간의 함수로 막대 높이
    nb = 36
    bars = ''.join(f'<div class="wb" style="position:absolute;left:{830 + q * 26}px;top:{y0 + len(keys) * 108 + 30}px;width:14px;height:90px;border-radius:7px;background:{C["blue"]};opacity:.8"></div>' for q in range(nb))
    d.add(bars)
    d.js.append(f'var RMS={json.dumps([round(x, 3) for x in rms])};var WB=document.querySelectorAll(".wb");'
                f'gsap.set(".wb",{{transformOrigin:"50% 50%",scaleY:.1}});'
                f'tl.eventCallback("onUpdate",function(){{var f=Math.min(RMS.length-1,Math.max(0,Math.round(tl.time()*30)));'
                f'for(var q=0;q<WB.length;q++){{var g=RMS[Math.max(0,f-q)]||0;WB[q].style.transform="scaleY("+(0.08+0.92*g).toFixed(3)+")";}}}});')
    if p.get('ask'):
        d.text(830, 260, p['ask'], 28, 'muted', 'B')


BUILD = {k[2:]: v for k, v in globals().items() if k.startswith('v_') and k != 'v_bite'}


def build(scene, T, dur, work, bite=None):
    work = Path(work)
    if work.exists():
        shutil.rmtree(work)
    (work / 'assets' / 'fonts').mkdir(parents=True)
    for v in FONT_FILES.values():
        try:
            os.link(FONTS / v, work / 'assets/fonts' / v)
        except OSError:
            shutil.copy(FONTS / v, work / 'assets/fonts' / v)
    shutil.copy(GSAP, work / 'assets/gsap.min.js')
    shutil.copy(BG, work / 'assets/bg.jpg')
    for f in ('p03_0.jpeg', 'p20_0.jpeg'):
        shutil.copy(ROOT / 'media/deckimg' / f, work / 'assets' / f)
    d = D(scene, T, dur)
    name = scene['kind'][2:]
    if name == 'bite':
        v_bite(d, *bite)
    else:
        BUILD[name](d)
    (work / 'index.html').write_text(d.html(), 'utf8')
    (work / 'hyperframes.json').write_text(json.dumps({'name': work.name}), 'utf8')
    return work
