"""Thumbnails A/B/C in the learning-canvas look (same pictures as the video, large type for phones)."""
import sys
from pathlib import Path
sys.path.insert(0, 'E:/CodexWork/lab-1218-numbers')
from orchestration import market_canvas as c, market_canvas_pics as P
from playwright.sync_api import sync_playwright
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE / 'thumbs'; OUT.mkdir(exist_ok=True)
MED = (HERE / 'media').as_uri()
BIG = 'font-family:Serif;font-weight:700;line-height:1.12;letter-spacing:-2px'
LAY = [('shop', '가게'), ('agent', '에이전트'), ('check', '실행·검사'), ('server', '서버')]


def mini(x, y, w, h, lit):
    o = ''
    for i, (ic, nm) in enumerate(LAY):
        o += c.box(x, y + i * (h + 16), w, h, f'<div style="display:flex;align-items:center;gap:22px;height:100%;padding-left:24px">{P.icon(ic, 64)}'
                   f'<div style="font-size:44px">{nm}</div></div>', klass='pn' + (' on' if i == lit else ''))
    return o


T = {}
# A: the question, Hana + money down the stack
h = mini(80, 90, 620, 200, 2)
h += c.lines(['M 760 150 L 760 900'], color='#e8b44a', dash=False, width=10, arrow=True)
h += c.pic(560, 70, P.coins(120))
h += c.box(840, 120, 1020, None, f'<div style="{BIG};font-size:118px">AI가 빨라지면<br><span class="g">돈은 누구에게</span><br>먼저 갈까</div>')
h += c.pic(1560, 640, P.hana(210, mood='worry'))
T['A'] = h
# B: the number and the wait
h = c.box(80, 100, 980, None, f'<div style="{BIG};font-size:130px">클릭은<br><span class="b">17배</span> 빨라졌다</div>')
h += c.box(80, 560, 980, None, f'<div style="{BIG};font-size:96px">그런데 <span class="g">기다림</span>은?</div>')
h += c.box(1120, 120, 720, None, f'<img src="{MED}/sky1.png" style="width:720px;border-radius:14px">')
h += c.pic(1180, 560, P.hourglass(260))
h += c.pic(1520, 540, P.hana(190, phone=True, mood='worry'))
T['B'] = h
# C: one order, four layers
h = mini(1180, 90, 660, 200, -1)
h += c.box(80, 110, 1060, None, f'<div style="{BIG};font-size:120px">주문 확인<br><span class="g">한 건</span>을<br>끝까지 따라가면</div>')
h += c.pic(110, 700, P.parcel(170))
h += c.pic(330, 690, P.job(170))
h += c.pic(560, 680, P.rack(110))
h += c.lines(['M 1150 190 L 1150 900'], dash=True, width=6)
T['C'] = h

with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    for k, h in T.items():
        f = OUT / f'thumbnail_{k}.png'
        c.still(h, 0, f, b)
        Image.open(f).convert('RGB').resize((1280, 720), Image.LANCZOS).save(f)
    b.close()
print('ok')
