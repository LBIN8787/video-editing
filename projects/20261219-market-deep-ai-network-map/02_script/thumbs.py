"""Thumbnails A/B/C in the learning-canvas look."""
import sys
from pathlib import Path
sys.path.insert(0, 'E:/CodexWork/lab-1218-numbers')
from orchestration import market_canvas as c, market_canvas_pics as P
from playwright.sync_api import sync_playwright
from PIL import Image
from scenes_net import co

HERE = Path(__file__).resolve().parent
OUT = HERE / 'thumbs'; OUT.mkdir(exist_ok=True)
BIG = 'font-family:Serif;font-weight:700;line-height:1.12;letter-spacing:-2px'
T = {}
# A: question + GPU surrounded by company names
h = c.box(80, 90, 1000, None, f'<div style="{BIG};font-size:120px">칩만 사면<br>될까?</div>')
h += c.box(80, 430, 1000, None, f'<div style="{BIG};font-size:88px"><span class="g">AI 네트워크</span><br>일곱 회사 지도</div>')
h += c.pic(1180, 300, P.gpu(560))
for x, y, n in [(1160, 140, '브로드컴'), (1500, 160, '아리스타'), (1120, 760, '마벨'), (1440, 800, '크리도'), (1640, 660, '시스코')]:
    h += co(x, y, n, size=44)
T['A'] = h
# B: copper vs light
h = c.box(80, 90, 1100, None, f'<div style="{BIG};font-size:116px"><span style="color:#e8a06a">구리</span>냐<br><span class="g">빛</span>이냐보다</div>')
h += c.box(80, 470, 1100, None, f'<div style="{BIG};font-size:96px">누구의 <span class="g">길</span>로 묶나</div>')
h += c.pic(1240, 120, P.rack(220))
h += c.pic(1180, 700, P.copper(320)) + c.pic(1500, 700, P.fiber(320))
T['B'] = h
# C: four layers
h = ''
for i, (nm, pic) in enumerate([('건물 사이', P.building(120)), ('랙 사이', P.switch(240)), ('랙 안', P.rack(70)), ('칩 옆', P.gpu(160))]):
    h += c.box(1140, 70 + i * 240, 700, 220, f'<div style="display:flex;align-items:center;gap:30px;height:100%;padding-left:30px"><div style="width:260px;display:flex;justify-content:center">{pic}</div><div style="font-size:56px">{nm}</div></div>', klass='pn')
h += c.box(80, 120, 1020, None, f'<div style="{BIG};font-size:116px">데이터 한 묶음을<br><span class="g">끝까지</span><br>따라가면</div>')
h += c.pic(120, 760, P.parcel(160))
T['C'] = h
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    for k, h in T.items():
        f = OUT / f'thumbnail_{k}.png'
        c.still(h, 0, f, b)
        Image.open(f).convert('RGB').resize((1280, 720), Image.LANCZOS).save(f)
    b.close()
im=[Image.open(OUT/f'thumbnail_{k}.png').resize((640,360)) for k in 'ABC']
sh=Image.new('RGB',(1920,360)); [sh.paste(x,(640*i,0)) for i,x in enumerate(im)]; sh.save(HERE/'qa/thumbs.jpg')
print('ok')
