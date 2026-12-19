"""AI 네트워크 지도 — reference grammar (docs/market-ref-ai-economics.md): question chain, one picture per question,
named evidence clipping, back to the layer map at the end of each chapter. Few numbers, no stand-alone graph.
Facts: research/factsheet.md (2026-12-19, primary sources) + 20261203 copper-to-light factsheet. Jun is fictional."""
import json, sys
from pathlib import Path
sys.path.insert(0, 'E:/CodexWork/lab-1218-numbers')
from orchestration import market_canvas as c, market_canvas_pics as P

HERE = Path(__file__).resolve().parent
CO = {'엔비디아': '#4caf6a', '브로드컴': '#e0645a', '아리스타': '#6aa8e6', '시스코': '#2fa596',
      '마벨': '#a987e8', '크리도': '#e8b44a', '아스테라 랩스': '#f08ccf'}


def co(x, y, name, at=0, off=None, size=26, note=''):
    col = CO.get(name, '#ebe8e1')
    n = f'<span style="color:#8d8a84;font-size:{size - 6}px;margin-left:8px">{note}</span>' if note else ''
    return c.box(x, y, None, None, f'<span style="color:{col};font-weight:600">{name}</span>{n}', at=at, off=off,
                 css=f'border:2px solid {col};border-radius:30px;padding:6px 18px;font-size:{size}px;background:#1b1b1b;white-space:nowrap')


# layer id: 0 칩 옆, 1 랙 안, 2 랙 사이, 3 건물 사이 (drawn top = 3)
LAYERS = [('칩 옆', '몇 cm · 서버 안', lambda w: P.gpu(w)),
          ('랙 안', '1~2 m · 스케일업', lambda w: P.rack(w * 0.45)),
          ('랙 사이', '수십 m · 스케일아웃', lambda w: P.switch(w)),
          ('건물 사이', 'km · 스케일어크로스', lambda w: P.building(w * 0.8))]


def ry(L):
    return 150 + (3 - L) * 172


POS = {}


def twist(t, at=0):
    return c.box(60, 846, 1800, None, f'<div class="tx" style="font-size:32px;text-align:center">{t}</div>', at=at, klass='pn', css='padding:12px 20px;border:3px solid #e8b44a;background:#221d14')


def link(a, b, at, color, bend=-60, dash=True, arrow=False, b_end=-24):
    (x1, y1), (x2, y2) = POS[a], POS[b]
    y1 -= 24; y2 += b_end
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + bend
    return c.lines([f'M {x1:.0f} {y1:.0f} Q {mx:.0f} {my:.0f} {x2:.0f} {y2:.0f}'], at=at, color=color, dash=dash, width=5, arrow=arrow)


def fullmap(show=None, lit=None, tags=None):
    """show: {L: state the row content appears} (frame always at 0). lit: {L: 'k:+on'}. tags: {L: [(name, at, note)]}."""
    h = ''
    for L, (nm, sub, pic) in enumerate(LAYERS):
        y = ry(L); a = (show or {}).get(L, 0)
        h += c.box(60, y, 1800, 160, '', at=0, klass='pn', cls=(lit or {}).get(L))
        h += c.box(80, y + 5, 190, 150, f'<div style="height:150px;display:flex;align-items:center;justify-content:center">{pic(180)}</div>', at=a)
        h += c.box(300, y + 28, 420, None, f'<div style="font-size:38px;font-weight:600">{nm}</div><div class="sm" style="color:#a987e8;margin-top:6px">{sub}</div>', at=a)
        tx = 740
        for t in (tags or {}).get(L, []):
            name, at, note = (t + ('',))[:3]
            h += co(tx, y + 56, name, at=at, note=note, size=24)
            w = 24 * len(name.replace(' ', '')) + 10 * name.count(' ') + 18 * len(note) + 44
            POS[(L, name)] = (tx + w / 2, y + 78)
            tx += w + 36
    return h


MINI = [(3, '건물 사이', lambda: P.building(78)), (2, '랙 사이', lambda: P.switch(150)),
        (1, '랙 안', lambda: P.rack(46)), (0, '칩 옆', lambda: P.gpu(110))]


def onmap(h, L):
    """Small layer map on the left (top = 건물 사이); the scene is scaled into the right 84%."""
    ttl, rest = h.split('</div>', 1)
    ttl += '</div>'
    m = ''
    for r, (lid, nm, pic) in enumerate(MINI):
        on = '0:+on' if lid == L else ''
        m += c.box(40, 160 + r * 182, 250, 160, f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;gap:8px">'
                   f'{pic()}<div style="font-size:24px">{nm}</div></div>', at=0, klass='pn', cls=on)
    return ttl + m + ('<div style="position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:1880px 150px;transform:scale(.83)">'
                      + rest + '</div>')


def ruler(x, y, w, marks, at=0, color='#f4f1ea'):
    """Distance ruler. marks: [(label, state)]; returns html and x of each stop."""
    n = len(marks); seg = w / (n - 1)
    xs = [round(x + i * seg) for i in range(n)]
    h = c.lines([f'M {x} {y} L {x + w} {y}'], at=at, color=color, dash=False, width=5)
    for xi, (lab, a) in zip(xs, marks):
        h += c.lines([f'M {xi} {y - 16} L {xi} {y + 16}'], at=a, color=color, dash=False, width=5)
        h += c.box(xi - 110, y + 26, 220, None, f'<div style="text-align:center;font-size:30px">{lab}</div>', at=a)
    return h, xs


def centered(xc, y, svg, w, at=0, off=None, label=''):
    return c.pic(xc - w // 2, y, svg, label, at=at, off=off, w=w)


S = []


def scene(id, chapter, section, say, keys, html, L=None):
    S.append(dict(id=id, kind='G30', chapter=chapter, section=section, say=say, keys=keys, html=html, L=L))


# ───────────────────────── 여는 부분 ─────────────────────────
h = c.title('칩만 사면 될까', 'AI 네트워크 지도')
h += centered(960, 280, P.gpu(400), 400)
for x, y, nm in [(330, 200, '브로드컴'), (1390, 200, '아리스타'), (240, 440, '시스코'), (1450, 440, '마벨'), (380, 640, '크리도'), (1330, 640, '아스테라 랩스')]:
    h += co(x, y, nm, at=1, size=30)
h += c.lines(['M 520 225 L 750 310', 'M 1380 225 L 1170 310', 'M 400 465 L 750 400', 'M 1440 465 L 1170 400', 'M 530 665 L 780 520', 'M 1320 665 L 1150 520'], at=1, color='#5d5b57')
h += c.pic(60, 640, P.jun(140), '', at=2)
h += c.say(90, 530, 420, '칩만 사면 되는 거 아니야?', at=2, tail=40)
h += c.box(420, 760, 1080, None, f'<div style="display:flex;align-items:center;gap:26px">{P.coins(110, n=4, cur='usd')}<div><div class="tx" style="font-size:34px">엔비디아 네트워킹 매출, 한 분기 <span class="g">210억 달러 넘게</span></div>'
           '<div class="sm">10월 25일 끝난 분기 · 콜렛 크레스 CFO(당시 임시 CEO 겸임) · 실적 발표 녹취</div></div></div>', at=3, klass='pn', css='padding:14px 24px')
scene('O1', 0, '여는 부분', [
    'AI 데이터센터라고 하면 다들 엔비디아의 GPU부터 떠올립니다.',
    '그런데 요즘 실적 발표 철마다, 네트워크 칩과 장비를 파는 회사들 이름이 같이 나옵니다. 브로드컴, 아리스타, 시스코, 마벨, 크리도, 아스테라 랩스.',
    '준이라는 친구가 있다고 해 보죠. 준은 이렇게 묻습니다. 칩만 사면 되는 거 아니야?',
    '판돈부터 보겠습니다. 엔비디아의 최고재무책임자 콜렛 크레스는 지난 분기 엔비디아의 네트워킹 매출이 210억 달러를 넘었다고 했습니다. GPU가 아니라, GPU를 잇는 쪽에서 나온 매출입니다.'],
    ['브로드컴,', '준이라는', '판돈부터'], h)

h = c.title('데이터 한 묶음', '네 가지 거리')
h += centered(720, 170, P.gpu(170), 170) + centered(960, 205, P.parcel(64), 64) + centered(1200, 170, P.gpu(170), 170)
h += c.lines(['M 820 230 L 1100 230'], at=0, color='#e8b44a', dash=True, width=4, arrow=True)
rh, xs = ruler(260, 690, 1400, [('몇 cm', 1), ('1~2 m', 2), ('수십 m', 3), ('km', 4)], at=1)
h += rh
h += centered(xs[0], 440, P.chipbox(120, label='칩'), 120, at=1, label='서버 안')
h += centered(xs[1], 360, P.rack(110), 110, at=2, label='랙 안')
h += centered(xs[2], 470, P.switch(260), 260, at=3, label='랙 사이')
h += c.box(xs[3] - 190, 440, 380, None, f'<div style="display:flex;gap:30px;justify-content:center">{P.building(140)}{P.building(140)}</div><div class="lbl">건물 사이</div>', at=4)
for xi, t in zip(xs, ['서버 안', '스케일업', '스케일아웃', '스케일어크로스']):
    h += c.box(xi - 140, 800, 280, None, f'<div class="tag" style="text-align:center">{t}</div>', at=5)
scene('O2', 0, '여는 부분', [
    '답을 찾으려고, 데이터 한 묶음을 따라가 보겠습니다. GPU 하나가 계산한 결과를 옆 GPU에 넘기는 순간입니다.',
    '이 묶음이 가는 거리는 네 가지입니다. 같은 서버 안의 몇 센티미터,',
    '같은 랙 안의 1~2미터,',
    '랙과 랙 사이의 수십 미터,',
    '그리고 건물과 건물 사이의 킬로미터입니다.',
    '업계는 이 넷을 서버 안, 스케일업, 스케일아웃, 스케일어크로스라고 부릅니다. 거리마다 쓰는 물건이 다르고, 파는 회사가 다릅니다. 층마다 누가 무엇을 팔고, 서로 어떤 사이인지 보겠습니다.'],
    ['네 가지', '1~2미터', '수십 미터', '킬로미터', '업계는'], h)

# ───────────────────────── 1장 · 칩 옆 ─────────────────────────
h = c.title('칩 옆', '몇 센티미터가 왜 문제인가')
h += c.box(120, 180, 1680, 560, '<div class="sm" style="padding:14px 20px">서버 기판</div>', klass='pn')
h += c.pic(180, 300, P.gpu(300), 'GPU')
h += c.pic(1500, 310, P.chipbox(150, label='CPU'), 'CPU')
h += centered(560, 330, P.parcel(56), 56)
h += c.lines(['M 500 390 L 640 390'], at=0, color='#6aa8e6', dash=False, width=6)
h += c.lines(['M 640 390 C 720 360, 780 420, 860 390 S 960 370, 1000 395'], at=1, color='#e0645a', dash=True, width=5)
h += c.tag(660, 290, '빨라질수록 흐려짐', at=1, k='r')
h += c.pic(1010, 320, P.chipbox(130, c='#e8b44a', label='RT'), '리타이머', at=2)
h += c.lines(['M 1150 390 L 1490 390'], at=2, color='#4caf6a', dash=False, width=6)
h += c.tag(1180, 290, '다시 또렷하게', at=2, k='gr')
h += c.pic(820, 560, P.chipbox(120, c='#f08ccf', label='SW'), '', at=3)
h += c.lines(['M 480 480 L 820 610', 'M 950 610 L 1490 470', 'M 950 630 L 1300 660'], at=3, color='#f08ccf', dash=False, width=4)
h += c.pic(1300, 620, P.module(140), '', at=3)
h += c.text(1150, 690, 400, '<span class="sm">네트워크 카드로</span>', at=3)
h += c.text(520, 690, 400, '<span class="sm">여러 갈래로 잇는 스위치 칩</span>', at=3)
h += co(160, 790, '아스테라 랩스', at=4, size=34)
h += c.tag(560, 800, 'Aries · 리타이머', at=4) + c.tag(860, 800, 'Scorpio · 스위치 칩', at=4)
scene('A1', 1, '칩 옆', [
    '묶음의 첫 몇 센티미터입니다. 이 정도면 그냥 선으로 이으면 될 것 같습니다.',
    '그런데 신호가 빨라질수록, 기판 위의 짧은 길에서도 신호가 흐려집니다.',
    '그래서 중간에 신호를 다시 또렷하게 세우는 작은 칩을 넣습니다. 리타이머입니다. 신호에 씌우는 안경이라고 보면 됩니다. 몇 센티미터를 가는 데도 안경이 필요한 시대가 된 겁니다.',
    '서버 안에서 GPU와 CPU, 네트워크 카드를 여러 갈래로 잇는 스위치 칩도 따로 있습니다.',
    '이 자리를 파고든 회사가 아스테라 랩스입니다.'],
    ['신호가 빨라질수록', '리타이머입니다', '스위치 칩도', '아스테라'], h, L=0)

h = c.title('아스테라 랩스', '빨라질수록 비싸지는 칩')
h += c.clip(100, 180, 920, 'every time we double the data rate, we can expect to get a [[20%, 25%, 30% increase in ASP]].',
            'Astera Labs 3분기 실적 발표 · 지텐드라 모한 CEO · 2026.11 · 녹취', size=30)
h += c.text(100, 420, 920, '속도가 두 배가 될 때마다, 리타이머 한 개 값이 <span class="g">20~30% 오를 것</span>으로 본다', at=1, css='font-size:30px')
h += c.tag(100, 500, '회사 전망', at=1)
h += centered(1250, 200, P.chipbox(100, c='#e8b44a', label='×1'), 100, at=2)
h += c.lines(['M 1320 250 L 1480 250'], at=2, color='#e8b44a', dash=False, width=5, arrow=True)
h += centered(1600, 180, P.chipbox(150, c='#e8b44a', label='×2'), 150, at=2)
h += c.text(1180, 360, 600, '<span class="sm">속도 두 배 → 고칠 신호가 더 많다</span>', at=2)
h += c.tag(1180, 410, '우리 해석', at=2)
h += c.pic(380, 590, P.chipbox(170, c='#f08ccf', label='Scorpio'), '', at=3)
h += c.text(620, 620, 1200, '매출 1위 제품군 = <span class="g">스위치 칩 스코피오</span><div class="sm" style="margin-top:6px">서버 안을 잇는 것도, GPU끼리 묶는 스케일업용도 · 3분기 실적 보도자료</div>', at=3, css='font-size:34px')
scene('A2', 1, '칩 옆', [
    '그럼 이 안경은 왜 돈이 될까요? 아스테라의 최고경영자 지텐드라 모한은 지난달 실적 발표에서 이렇게 말했습니다.',
    '데이터 속도가 두 배가 될 때마다, 리타이머 한 개 값이 20에서 30퍼센트쯤 오를 것으로 본다는 겁니다. 회사의 전망입니다.',
    '속도가 오를수록 고칠 신호가 많아지니, 고치는 칩도 비싸진다는 이야기로 읽힙니다.',
    '지금 이 회사의 매출 1위 제품군은 스위치 칩 스코피오입니다. 서버 안을 잇는 것도 있고, GPU끼리 묶는 스케일업용도 있습니다.'],
    ['데이터 속도가', '속도가 오를수록', '매출 1위'], h, L=0)

h = c.title('첫 층의 답', '칩 옆')
h += fullmap(lit={0: '0:+on'}, tags={0: [('아스테라 랩스', 1)]})
h += c.box(1080, ry(0) + 20, 760, None, f'<div style="display:flex;gap:18px;align-items:center">{P.chipbox(70, c="#e8b44a", label="RT")}{P.chipbox(70, c="#f08ccf", label="SW")}<span class="sm">리타이머 · 스위치 칩</span></div>', at=1)
h += twist('GPU가 빨라질수록 <span class="g">값이 오르는 건 GPU만이 아니다</span>', at=2)
scene('A3', 1, '칩 옆', [
    '첫 층에서 팔리는 것은 신호를 다시 세우고 여러 갈래로 나누는 칩입니다.',
    'GPU가 빨라질수록 값이 오르는 건 GPU만이 아닙니다. 그 옆의 작은 칩도 같이 오릅니다.'],
    ['첫 층에서', 'GPU가 빨라질수록'], h)

# ───────────────────────── 2장 · 랙 안 ─────────────────────────
h = c.title('랙 안', '72개를 한 대처럼')
grid = ''.join(f'<div style="width:34px;height:34px;border-radius:5px;background:#4caf6a;border:2px solid #f4f1ea"></div>' for _ in range(72))
h += c.box(120, 190, 430, None, f'<div style="display:grid;grid-template-columns:repeat(9,34px);gap:12px">{grid}</div><div class="lbl" style="margin-top:14px">GPU 72개 · 랙 하나</div>')
h += co(620, 200, '엔비디아', at=1, size=30) + c.tag(620, 260, 'NVLink · 전용 길', at=1)
h += c.pic(640, 390, P.switch(300, c='#4caf6a'), 'NVLink 스위치', at=2)
h += c.lines(['M 560 300 L 660 420', 'M 560 420 L 660 430', 'M 560 560 L 660 450'], at=2, color='#4caf6a', dash=False, width=4)
h += c.box(1040, 190, 760, None, f'<div style="display:flex;gap:10px">{P.copper(240)}{P.copper(240)}{P.copper(240)}</div>', at=3)
h += c.tag(1060, 300, 'NVLink 구리 케이블 5,000가닥 넘게 · 엔비디아 블로그', at=3)
h += c.clip(1040, 380, 760, 'We should use copper as far as we can, and that\'s, you know, call it [[a meter or two]].',
            'NVIDIA GTC 2025 기조연설 · 젠슨 황 · 2025.03', at=4, size=27)
for i, t in enumerate(['값이 싸다', '전기를 덜 먹는다', '잘 고장 나지 않는다']):
    h += c.tag(1060 + i * 250, 640, t, at=5, k='gr')
scene('B1', 2, '랙 안', [
    '묶음이 서버를 나와 랙 안으로 들어갑니다. GPU 72개를 어떻게 한 대처럼 움직이게 할까요?',
    '엔비디아의 답은 랙 하나에 GPU 72개를 넣고, NVLink라는 전용 길로 모두를 서로 잇는 것입니다.',
    '가운데에 NVLink 스위치가 있어서, 어느 GPU든 다른 모든 GPU와 바로 주고받습니다.',
    '그 사이를 잇는 NVLink 케이블이 랙 하나에 5,000가닥이 넘고, 전부 구리입니다. 이 랙의 배선 담당자는 이사를 별로 반기지 않을 겁니다.',
    '왜 빛이 아니라 구리일까요? 젠슨 황은 구리를 갈 수 있는 데까지 쓰겠다며, 그 거리를 1~2미터라고 했습니다.',
    '구리가 싸고, 전기를 덜 먹고, 잘 고장 나지 않기 때문입니다.'],
    ['엔비디아의 답', 'NVLink 스위치가', '5,000가닥', '젠슨 황은', '구리가 싸고'], h, L=1)

h = c.title('크리도', '구리를 더 멀리')
rh, xs = ruler(160, 330, 1300, [('0', 0), ('1~2 m', 0), ('7 m', 1)])
h += rh
h += c.pic(xs[0] + 10, 190, P.copper(xs[1] - xs[0] - 20), '그냥 구리', w=xs[1] - xs[0])
h += c.box(xs[1] + 10, 160, xs[2] - xs[1], None, f'<div style="position:relative">{P.copper(xs[2] - xs[1] - 20)}'
           f'<div style="position:absolute;left:0;top:28px">{P.chipbox(50, c="#e8b44a")}</div><div style="position:absolute;right:20px;top:28px">{P.chipbox(50, c="#e8b44a")}</div></div>'
           f'<div class="lbl">끝에 칩을 단 구리 · AEC</div>', at=1)
h += co(1540, 300, '크리도', at=1, size=34)
h += c.clip(160, 500, 820, 'Within the rack, [[copper remains compelling for reliability]].', 'Credo 회계 2분기(FY27) 실적 발표 · 빌 브레넌 CEO · 2026.12 · 녹취', at=2, size=30)
h += c.clip(1020, 500, 800, 'So we see AECs growing, but we see [[optics growing faster]].', '같은 실적 발표', at=3, size=30)
scene('B2', 2, '랙 안', [
    '그런데 랙이 커지고 붙어 있어야 할 장비가 늘면, 1~2미터로는 모자랍니다.',
    '크리도는 구리 케이블 양 끝에 신호를 살리는 칩을 달았습니다. 이런 케이블을 AEC라고 부르고, 7미터까지 갑니다.',
    '크리도의 빌 브레넌은 이달 초 실적 발표에서, 랙 안에서는 신뢰성 때문에 여전히 구리가 매력적이라고 했습니다.',
    '그러면서 한마디를 덧붙였습니다. AEC도 크지만, 광은 더 빨리 큰다. 구리 회사 스스로 빛을 같이 팔고 있다는 뜻입니다.'],
    ['크리도는', '빌 브레넌은', '덧붙였'], h, L=1)

h = c.title('랙 안을 묶는 길', '누가 까나')
h += c.pic(860, 220, P.rack(200), '')
h += c.lines(['M 150 300 L 860 330'], at=0, color='#4caf6a', dash=False, width=22)
h += c.box(150, 200, 520, None, '<div style="font-size:40px;font-weight:600;color:#4caf6a">NVLink</div><div class="sm">엔비디아의 길</div>', at=0)
h += c.lines(['M 150 560 L 860 520'], at=1, color='#f08ccf', dash=False, width=22)
h += c.box(150, 590, 640, None, '<div style="font-size:40px;font-weight:600;color:#f08ccf">UALink</div><div class="sm">공동 규격 · 엔비디아는 회원 명단에 없음</div>', at=1)
h += co(150, 720, '아스테라 랩스', at=1, size=24) + co(390, 720, '시스코', at=1, size=24) + c.text(540, 726, 300, '<span class="sm">도 이사회</span>', at=1)
h += c.lines(['M 1780 430 L 1080 430'], at=2, color='#e0645a', dash=False, width=22)
h += c.box(1240, 230, 560, None, '<div style="font-size:40px;font-weight:600;color:#e0645a">이더넷 스케일업</div><div class="sm">랙 사이의 길을 랙 안으로</div>', at=2)
h += co(1240, 490, '브로드컴', at=2) + co(1460, 490, '아리스타', at=2)
h += c.box(1000, 680, 860, 190, '', at=3, css='border:3px dashed #4caf6a;border-radius:14px')
h += c.text(1030, 696, 800, '<span style="color:#4caf6a;font-size:32px;font-weight:600">NVLink Fusion</span> <span class="sm">· 다른 회사 칩을 엔비디아 랙에</span>', at=3)
h += co(1030, 756, '마벨', at=3) + c.tag(1170, 760, '엔비디아가 20억 달러 투자 · 2026.3', at=3)
h += co(1030, 812, '아스테라 랩스', at=4, size=24) + c.tag(1260, 815, 'PCIe → NVLink Fusion → UALink', at=4)
scene('B3', 2, '랙 안', [
    '그럼 이 랙 안의 길은 누가 깔까요? NVLink는 엔비디아의 길입니다.',
    '다른 칩을 쓰는 회사들에게는 자기 길이 필요합니다. 그래서 AMD, 구글, 메타, 마이크로소프트 같은 회사들이 UALink라는 공동 규격을 만들었습니다. 아스테라 랩스와 시스코도 이사회에 있습니다.',
    '브로드컴과 아리스타는 또 다른 답을 냅니다. 원래 랙과 랙을 잇던 이더넷으로 랙 안까지 묶자는 겁니다.',
    '엔비디아도 문을 조금 열었습니다. NVLink Fusion으로 다른 회사의 맞춤 칩을 자기 랙에 꽂게 했고, 올해 3월에는 마벨에 20억 달러를 투자하며 손을 잡았습니다.',
    '아스테라는 양쪽에 발을 걸쳤습니다. 모한은 PCIe에서 시작해 NVLink Fusion으로 갔고, UALink도 하고 있다고 말합니다.'],
    ['다른 칩을', '브로드컴과 아리스타는', '엔비디아도 문을', '아스테라는 양쪽'], h, L=1)

h = c.title('둘째 층의 답', '랙 안')
h += fullmap(lit={1: '0:+on'}, tags={0: [('아스테라 랩스', 0)], 1: [('엔비디아', 1, 'NVLink'), ('크리도', 1, 'AEC'), ('브로드컴', 2, '이더넷'), ('아스테라 랩스', 2), ('마벨', 2)]})
h += twist('구리냐 빛이냐보다 먼저, <span class="g">누구의 길로 묶느냐</span>가 갈린다', at=3)
scene('B4', 2, '랙 안', [
    '둘째 층에서는 구리와 그 구리를 살리는 칩이 팔리고,',
    '어느 길로 묶을지를 두고 진영이 나뉩니다.',
    '그래서 이 층의 핵심은 이겁니다. 구리냐 빛이냐보다 먼저, 누구의 길로 묶느냐가 갈립니다.'],
    ['둘째 층에서는', '어느 길로', '핵심은'], h)

# ───────────────────────── 3장 · 랙 사이 ─────────────────────────
h = c.title('랙 사이', '랙 수천 대를 잇는 법')
for i in range(8):
    h += c.pic(140 + i * 205, 560, P.rack(70), '')
for i in range(4):
    h += c.pic(170 + i * 410, 440, P.switch(240, ports=10), '', at=1)
    h += c.lines([f'M {175 + i * 410} 490 L {175 + i * 410} 560', f'M {380 + i * 410} 490 L {380 + i * 410} 560'], at=1, color='#6aa8e6', dash=False, width=3)
for i in range(2):
    h += c.pic(470 + i * 820, 250, P.switch(280, ports=12), '', at=1)
    h += c.lines([f'M {610 + i * 820} 300 L {290 + j * 410} 440' for j in range(4)], at=1, color='#6aa8e6', dash=False, width=2)
h += c.text(140, 190, 400, '<span class="sm">랙 위 스위치 → 더 큰 스위치</span>', at=1)
h += c.tag(1340, 180, '인피니밴드 · 엔비디아가 주도', at=2, k='gr') + c.tag(1340, 230, '이더넷 · 인터넷에서 쓰던 길', at=2)
h += c.clip(140, 790, 820, 'And in fact, we were largely staring at a proprietary network cycle such as [[InfiniBand]].', 'Arista 3분기 실적 발표 · 제이슈리 울랄 CEO · 2026.11 · 녹취', at=3, size=24)
h += c.clip(1000, 790, 820, 'We have, as you know, [[established Ethernet as the de facto standard]] for AI compute clusters', 'Broadcom 4분기 실적 발표 · 혹 탄 CEO · 2026.12 · 녹취', at=4, size=24)
h += c.tag(1000, 735, '두 사람 모두 이더넷을 파는 회사의 CEO', at=5, k='r')
scene('C1', 3, '랙 사이', [
    '이제 묶음은 랙 밖으로 나갑니다. 랙 하나에 72개라면, 수만 개는 어떻게 묶을까요?',
    '각 서버에서 나온 선이 랙 위의 스위치로 가고, 그 스위치들이 다시 더 큰 스위치로 모입니다. 나무를 거꾸로 세운 모양입니다.',
    '이 층의 길은 두 가지였습니다. 엔비디아가 주도하는 인피니밴드, 그리고 인터넷에서 쓰던 이더넷.',
    '아리스타의 제이슈리 울랄은 실적 발표에서, 처음 AI 고객과 일할 무렵에는 인피니밴드 같은 폐쇄형 네트워크가 주류였다고 돌아봤습니다.',
    '브로드컴의 혹 탄은 지금은 브로드컴이 이더넷을 AI 클러스터의 사실상 표준으로 만들었다고 말합니다.',
    '물론 두 사람 모두 이더넷을 파는 회사의 최고경영자라는 점은 감안해야 합니다.'],
    ['각 서버에서', '이 층의 길은', '제이슈리 울랄', '혹 탄은', '물론'], h, L=2)

h = c.title('스위치를 열어 보면', '누가 누구에게 파나')
rows = [('아리스타', '브로드컴 칩 (대부분)', '#e0645a', '"스위치 칩은 주로 브로드컴에 기댄다" · 아리스타 연차보고서'),
        ('시스코', '실리콘 원 · 주로 자체 칩', '#2fa596', '엔비디아 칩으로 만든 스위치도 판다 (N9100 · 2025.10)'),
        ('엔비디아', '스펙트럼-X · 자체 칩 + 네트워크 카드', '#4caf6a', 'GPU와 함께 판다')]
for i, (box_co, chip, col, note) in enumerate(rows):
    y = 190 + i * 220
    h += co(100, y + 20, box_co, at=i + 1, size=30)
    h += c.pic(330, y, P.switch(330, c=col), '', at=i + 1)
    h += c.lines([f'M 680 {y + 40} L 760 {y + 40}'], at=i + 1, color='#8d8a84', dash=True, width=3, arrow=True)
    h += c.box(780, y - 10, 140, None, P.chipbox(110, c=col), at=i + 1)
    h += c.text(930, y + 8, 900, f'<span style="font-size:30px;color:{col}">{chip}</span><div class="sm" style="margin-top:4px">{note}</div>', at=i + 1)
h += c.box(100, 840, 1720, None, '<div class="tx" style="font-size:26px"><span class="r">경쟁사 목록</span> · 엔비디아 연차보고서: 아리스타 · 브로드컴 · 시스코 · 마벨 &nbsp;|&nbsp; 아리스타 연차보고서: 엔비디아</div>', at=4, klass='pn', css='padding:12px 20px')
scene('C2', 3, '랙 사이', [
    '그럼 이 스위치는 누가 팔까요?',
    '대표 선수가 아리스타입니다. 그런데 아리스타 스위치를 열면, 핵심 칩은 대부분 브로드컴 것입니다. 아리스타는 연차보고서에 스위치 칩을 주로 브로드컴에 기댄다고 적어 두었습니다.',
    '시스코는 주로 실리콘 원이라는 자체 칩을 씁니다. 척 로빈스는 이번 회계연도에 예상하는 하이퍼스케일러 AI 매출 90억 달러 가운데, 광 부품을 뺀 부분은 100% 실리콘 원 기반이라고 했습니다. 다만 시스코는 엔비디아 칩으로 만든 스위치도 팝니다.',
    '그리고 엔비디아가 있습니다. 스펙트럼-X라는 자기 이더넷 스위치와 네트워크 카드를 GPU와 함께 팝니다.',
    '그래서 관계가 묘해집니다. 엔비디아는 연차보고서의 네트워킹 경쟁사로 아리스타, 브로드컴, 시스코, 마벨을 적었고, 아리스타도 경쟁사 목록에 엔비디아를 올렸습니다.'],
    ['대표 선수가', '시스코는', '그리고 엔비디아가', '묘해집니다'], h, L=2)

h = c.title('셋째 층의 답', '랙 사이')
h += fullmap(lit={2: '0:+on'}, tags={0: [('아스테라 랩스', 0)], 1: [('엔비디아', 0, 'NVLink'), ('크리도', 0, 'AEC'), ('브로드컴', 0, '이더넷'), ('아스테라 랩스', 0), ('마벨', 0)],
                                     2: [('아리스타', 1), ('시스코', 1), ('엔비디아', 1), ('브로드컴', 2, '칩')]})
h += c.pic(1690, ry(3) + 10, P.jun(90), '', at=3)
h += c.say(1250, ry(3) + 40, 420, '브로드컴은 친구야, 적이야?', at=3, tail=380)
h += twist('진짜 대결은 스위치 상자보다 <span class="g">상자 안의 칩</span> 사이에서', at=4)
scene('C4', 3, '랙 사이', [
    '셋째 층에서는 스위치 회사가 팔고,',
    '그 안의 칩 회사가 함께 팝니다.',
    '준이 묻습니다. 브로드컴은 친구야, 적이야? 칩을 사 가면 친구, 같은 자리를 두고 팔면 적입니다. 이 업계에서는 둘이 동시에 됩니다.',
    '그래서 이 층의 진짜 대결은 스위치 상자보다, 상자 안의 칩 사이에서 벌어집니다. 브로드컴, 시스코의 자체 칩, 그리고 엔비디아입니다.'],
    ['스위치 회사가', '그 안의 칩', '준이 묻습니다', '진짜 대결은'], h)

# ───────────────────────── 4장 · 빛 ─────────────────────────
h = c.title('빛', '구리가 못 가는 거리')
rh, xs = ruler(140, 250, 1640, [('7 m', 0), ('수십 m', 1), ('수백 km', 3)])
h += rh
h += c.pic(60, 330, P.copper(300), '구리는 여기까지')
h += c.box(150, 470, 120, None, '<div class="r" style="font-size:80px;font-weight:700;text-align:center">✕</div>')
h += c.pic(xs[1] - 260, 340, P.switch(400), '스위치', at=1)
h += c.pic(xs[1] + 150, 350, P.module(220), '광모듈', at=1)
h += c.lines([f'M {xs[1] + 370} 395 C 1200 470, 1300 330, 1380 400'], at=1, color='#e8b44a', dash=False, width=6)
h += co(xs[1] - 100, 600, '시스코', at=2, size=30, note='광모듈')
h += c.pic(1180, 560, P.chipbox(120, c='#a987e8', label='DSP'), '장거리 광모듈 칩', at=4)
h += c.box(1400, 340, 460, None, f'<div style="display:flex;gap:80px">{P.building(190)}{P.building(190)}</div><div class="lbl">수백 km 떨어진 데이터센터</div>', at=3)
h += c.lines(['M 1495 345 C 1560 250, 1700 250, 1765 345'], at=3, color='#e8b44a', dash=False, width=5)
h += co(1440, 600, '브로드컴', at=4, size=30, note='Jericho') + co(1440, 690, '엔비디아', at=4, size=30, note='Spectrum-XGS') + co(1440, 780, '마벨', at=4, size=30, note='DSP')
scene('D1', 4, '빛', [
    '랙과 랙이 수십 미터 떨어지면 구리는 더 못 갑니다. 여기서부터 묶음은 빛을 탑니다.',
    '스위치에 광모듈을 꽂아 전기 신호를 빛으로 바꾸고, 광섬유로 보냅니다.',
    '이 광모듈은 여러 회사가 팔고, 시스코도 그중 하나입니다.',
    '수백 킬로미터 떨어진 데이터센터끼리 이을 때도 빛을 씁니다.',
    '브로드컴은 제리코라는 칩으로, 엔비디아는 스펙트럼-XGS로, 마벨은 장거리 광모듈 속 신호 칩으로 이 거리를 노립니다.'],
    ['스위치에 광모듈', '이 광모듈은', '수백 킬로미터', '제리코'], h, L=3)

h = c.title('가장 뜨거운 다툼', '랙 안까지 빛이 들어올까')
h += c.pic(870, 170, P.rack(150), '', at=0)
h += c.box(1050, 250, 200, None, '<div class="g" style="font-size:60px;font-weight:600">빛?</div>', at=0)
h += c.clip(80, 180, 700, 'The transition from copper to optics in scale-up networks [[is happening now]].', 'Marvell 회계 3분기(FY27) 실적 발표 · 맷 머피 CEO · 2026.12 · 녹취', at=1, size=30)
h += c.tag(80, 420, '같은 발언: 구리와 빛은 한동안 공존', at=1) + c.tag(80, 470, '이 사업 매출: 지금은 사실상 0에서 출발', at=1)
h += c.tag(80, 520, '광 부품 회사 루멘텀 인수 발표 · 2026.11', at=2)
h += c.clip(1300, 180, 560, "And it's [[still very much in copper]],", 'Broadcom 4분기 실적 발표 · 혹 탄 CEO · 2026.12 · 녹취', at=3, size=30)
h += c.tag(1300, 350, '3월: "CPO는 때가 되면 온다"', at=3)
h += c.box(560, 470, 800, None, f'<div style="display:flex;justify-content:center">{P.scale(500, tilt=0.0, left="#a987e8", right="#e0645a")}</div>', at=3)
h += co(520, 650, '마벨 · 지금', at=3, size=30) + co(1180, 650, '브로드컴 · 나중에', at=3, size=30)
h += c.box(260, 860, 1400, None, '<div class="tx" style="font-size:30px;text-align:center"><span class="gr">젠슨 황</span> · 스케일업을 구리와 빛 둘 다로 (GTC 2026) — 엔비디아가 밝힌 빛은 우선 <span class="g">랙과 랙 사이</span></div>', at=4)
scene('D2', 4, '빛', [
    '이제 이 업계에서 가장 뜨거운 다툼입니다. 묶음이 랙 안에서도 빛을 타게 될까요?',
    '마벨의 맷 머피는 이달 초, 랙 안 스케일업에서도 구리에서 빛으로의 전환이 지금 일어나고 있다고 했습니다. 구리와 빛은 한동안 함께 간다면서, 이 사업 매출은 지금 사실상 0에서 출발한다고도 밝혔습니다.',
    '그리고 지난달, 광 부품 회사 루멘텀을 인수하겠다고 발표했습니다.',
    '브로드컴의 혹 탄은 시점을 늦게 봅니다. 랙 안 스케일업은 아직 확실히 구리라고, 이달 실적 발표에서 말했습니다. 빛이 아니라고 한 게 아니라, 때가 되면 온다는 쪽입니다.',
    '젠슨 황은 올해 3월, 스케일업을 구리와 빛 둘 다로 하겠다고 했습니다. 다만 엔비디아가 밝힌 빛은 우선 랙과 랙을 잇는 자리입니다.'],
    ['맷 머피는', '루멘텀', '혹 탄은', '젠슨 황은'], h, L=3)

h = c.title('넷째 층의 답', '빛')
h += fullmap(lit={3: '0:+on', 2: '0:+on'}, tags={0: [('아스테라 랩스', 0)], 1: [('엔비디아', 0, 'NVLink'), ('크리도', 0, 'AEC'), ('브로드컴', 0, '이더넷'), ('아스테라 랩스', 0), ('마벨', 0)],
                                     2: [('아리스타', 0), ('시스코', 0, '+광모듈'), ('엔비디아', 0), ('브로드컴', 0, '칩')],
                                     3: [('마벨', 1, 'DSP'), ('브로드컴', 1, 'Jericho'), ('엔비디아', 1, 'XGS')]})
h += c.lines(['M 1800 260 C 1860 360, 1860 460, 1800 520'], at=2, color='#e8b44a', dash=True, width=5, arrow=True)
h += c.box(1560, ry(3) + 56, 280, None, '<div class="tag" style="font-size:24px">랙 안까지?</div>', at=2)
h += twist('다툼은 빛이냐 구리냐가 아니라 <span class="g">언제냐</span> — 승부는 기술보다 달력이 정한다', at=3)
scene('D3', 4, '빛', [
    '빛은 랙 사이에서 이미 쓰이고, 건물 사이는 전부 빛입니다.',
    '남은 질문은 이 빛이 아래층, 랙 안까지 내려오느냐입니다.',
    '그래서 다툼은 빛이냐 구리냐가 아니라 언제냐입니다. 이 승부는 기술보다 달력이 정할 가능성이 큽니다.'],
    ['빛은 랙 사이', '남은 질문', '다툼은'], h)

# ───────────────────────── 5장 · 전체 그림 ─────────────────────────
h = c.title('네 층, 일곱 회사', '선을 그으면')
h += fullmap(tags={0: [('아스테라 랩스', 0)], 1: [('엔비디아', 0, 'NVLink'), ('크리도', 0, 'AEC'), ('아스테라 랩스', 0), ('마벨', 0, 'Fusion')],
                   2: [('아리스타', 0), ('브로드컴', 0, '칩'), ('시스코', 0), ('엔비디아', 0, 'Spectrum-X')],
                   3: [('마벨', 0), ('브로드컴', 0, 'Jericho')]})
h += link((2, '브로드컴'), (2, '아리스타'), 1, '#e8b44a', bend=-50, dash=False, arrow=True)
h += c.tag(1580, ry(3) + 8, '금색 · 판다', at=1)
h += link((2, '엔비디아'), (2, '아리스타'), 2, '#e0645a', bend=-80) + link((2, '엔비디아'), (3, '마벨'), 2, '#e0645a', bend=0, b_end=24)
h += c.tag(1580, ry(3) + 56, '빨강 · 겨룬다', at=2, k='r')
h += link((1, '엔비디아'), (1, '마벨'), 3, '#2fa596', bend=-70, dash=False) + link((1, '엔비디아'), (1, '아스테라 랩스'), 3, '#2fa596', bend=-45, dash=False) + link((2, '엔비디아'), (2, '시스코'), 3, '#2fa596', bend=-45, dash=False)
h += c.tag(1580, ry(3) + 104, '청록 · 손잡는다', at=3, k='gr')
h += twist('거리마다 병목, 병목마다 파는 회사 — 엔비디아는 그 병목을 <span class="g">자기 랙 안으로</span> <span class="sm">· 우리 해석</span>', at=4)
scene('E1', 5, '전체 그림', [
    '일곱 회사를 지도에 다시 놓고, 선을 그어 보겠습니다.',
    '금색은 파는 사이입니다. 브로드컴은 아리스타에 스위치 칩을 팝니다.',
    '빨간색은 겨루는 사이입니다. 앞에서 본 엔비디아의 경쟁사 목록입니다.',
    '청록색은 손잡은 사이입니다. 엔비디아는 마벨에 투자했고, 아스테라와 마벨은 NVLink Fusion으로 엔비디아의 길에 붙고, 시스코는 엔비디아 칩으로 만든 스위치도 팝니다.',
    '선을 다 그으면 원리 하나가 보입니다. 거리마다 병목이 생기고, 병목마다 그것을 파는 회사가 생깁니다. 그리고 엔비디아는 그 병목을 자기 랙 안으로 넣으려 합니다. 그래서 엔비디아와 이 회사들은 경쟁자이면서 동업자입니다.'],
    ['금색은', '빨간색은', '청록색은', '원리'], h)

h = c.title('준의 질문으로', '칩만 사면 될까')
h += fullmap(tags={})
h += c.lines([f'M 600 {ry(0) + 80} L 600 {ry(3) + 80}'], at=0, color='#e8b44a', dash=False, width=6, arrow=True)
for L, t in enumerate(['리타이머·스위치 칩', '구리·NVLink', '스위치·광모듈', '빛·장거리 장비']):
    h += c.text(640, ry(L) + 56, 600, f'<span style="font-size:28px">{t}</span>', at=1)
h += centered(600, ry(3) + 30, P.parcel(56), 56)
h += c.pic(1690, ry(2) + 10, P.jun(110), '')
h += c.say(1260, ry(3) + 30, 420, '칩만 사면 되는 거 아니야?', tail=380)
h += twist('칩이 늘수록 <span class="g">칩 사이의 거리</span>가 늘고, 거리마다 파는 회사가 다르다', at=1)
scene('E2', 5, '전체 그림', [
    '준의 질문으로 돌아가겠습니다. 칩만 사면 되는 거 아니냐. 우리 묶음이 지나온 길을 보면 답이 나옵니다.',
    '칩이 많아질수록 칩 사이의 거리가 늘고, 그 거리마다 다른 물건과 다른 회사가 필요합니다. 그래서 이름이 같이 나옵니다.'],
    ['칩이 많아질수록'], h)

h = c.title('앞으로 볼 것', '세 가지')
cards = [('랙 안에 빛이 언제?', lambda: P.rack(70) + P.fiber(160), '마벨 스케일업 광 매출 · 지금 사실상 0'),
         ('랙 안을 어느 길로?', lambda: P.gate(150), 'NVLink · UALink · 이더넷'),
         ('한 고객에 얼마나?', lambda: P.hq(140), '아스테라 · 크리도 고객 비중')]
for i, (q, pic, s) in enumerate(cards):
    x = 80 + i * 600
    h += c.box(x, 220, 560, 500, f'<div style="display:flex;flex-direction:column;align-items:center;gap:30px;padding-top:50px">'
               f'<div style="height:220px;display:flex;align-items:center;gap:10px">{pic()}</div><div class="tx" style="font-size:40px">{q}</div><div class="tx" style="font-size:26px;color:#8d8a84">{s}</div></div>',
               at=i + 1, klass='pn')
h += c.text(80, 820, 1760, '<span class="cite" style="font-size:20px">투자 권유가 아닙니다 · 회사 발언은 각 실적 발표·공시 기준 · 실적 발표 인용은 녹취본</span>', at=4)
scene('E3', 5, '전체 그림', [
    '앞으로 볼 것은 셋입니다.',
    '첫째, 랙 안에 빛이 언제 들어오나. 마벨의 스케일업 광 매출이 그 신호입니다.',
    '둘째, 랙 안을 어느 길로 묶나. NVLink, UALink, 이더넷 가운데 고객이 무엇을 고르는지입니다.',
    '셋째, 한 고객에 얼마나 기대나. 큰 고객 하나의 주문이 바뀌면 부품 회사 실적이 크게 흔들릴 수 있습니다.',
    '다음에 AI 네트워크 회사 이름이 나오면, 이 지도에서 몇 층에 있는 회사인지부터 찾아보세요.'],
    ['첫째', '둘째', '셋째', '다음에'], h)


if __name__ == '__main__':
    for s in S:
        if s['L'] is not None:
            s['html'] = onmap(s['html'], s['L'])
    for s in S:
        n = c.max_state(s['html']) + 1
        if len(s['keys']) != n - 1:
            raise SystemExit(f"{s['id']}: {n} states but {len(s['keys'])} keys")
        text = ''.join(s['say']).replace(' ', '')
        pos = 0
        for k in s['keys']:
            j = text.find(k.replace(' ', ''), pos)
            if j < 0:
                raise SystemExit(f"{s['id']}: key not found in order: {k}")
            pos = j + 1
    out = dict(episode='network-learn-v1', media_dir=str(HERE / 'media'), scenes=S)
    (HERE / 'scenes.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), 'utf8')
    print(len(S), 'scenes', sum(len(s['say']) for s in S), 'sentences', sum(len(x) for s in S for x in s['say']), 'chars')
