"""Skydive v3 — reference grammar (docs/market-ref-ai-economics.md, 진행 구성 분석).
Every scene is one G30 board that grows: element data-at=k appears when the narration reaches keys[k-1].
Facts: only those source-checked on 12-16 (market-schedule-1216/skydive-qa/source-check.md). Hana and Jun are fictional."""
import json, sys
from pathlib import Path
sys.path.insert(0, 'E:/CodexWork/lab-1218-numbers')
from orchestration import market_canvas as c, market_canvas_pics as P

HERE = Path(__file__).resolve().parent
MED = (HERE / 'media').as_uri()
img = lambda f, w, css='': f'<img src="{MED}/{f}" style="width:{w}px;border-radius:8px;{css}">'

LAY = [('shop', '가게', '일을 맡기는 곳'), ('agent', '에이전트', '일을 맡아 처리하는 AI'),
       ('check', '실행·검사 서비스', '돌려 보고 확인하는 곳'), ('server', '클라우드 서버', '계산을 파는 곳')]
RY = [150, 342, 534, 726]; RH = 180


def stack(lit=None, w=600, x=60, at=0, dim=False, subs=None):
    sched = {}
    for i, k in (lit or {}).items():
        sched[i] = k
    rows = [(ic, nm, (subs or {}).get(i, sb)) for i, (ic, nm, sb) in enumerate(LAY)]
    return c.layers(rows, x, 150, w, RH, 12, at=at, lit=sched)


def hana_card(x, y, text, at, w=250):
    return c.box(x, y, w, None, f'<div style="font-size:16px;color:#8d8a84">하나네 가게 · 주문 확인</div><div style="font-size:21px;margin-top:4px">{text}</div>',
                 at=at, klass='scr')


def summary(fill, at=0, hi=None):
    """The return board: three questions of the episode. fill = {col: (state, html)}."""
    cols = [('한 건은 어디서 기다리나', 'clock'), ('오래 맡기면 어디가 밀리나', 'check'), ('돈은 누구에게 먼저 가나', 'won')]
    h = ''
    for i, (q, ic) in enumerate(cols):
        x = 60 + i * 612
        on = f'{hi[1]}:+on' if hi and hi[0] == i else None
        h += c.box(x, 150, 588, 760, f'<div style="padding:24px 26px;display:flex;gap:16px;align-items:center">{P.icon(ic, 54)}'
                   f'<div class="tx" style="font-size:30px">{q}</div></div>', at=at, klass='pn', cls=on)
        h += c.box(x + 26, 270, 536, 600, '<div style="height:100%;display:flex;align-items:center;justify-content:center;font-size:90px;color:#5d5b57">?</div>',
                   at=at, off=fill[i][0] if i in fill else None)
        if i in fill:
            h += c.box(x + 26, 250, 536, 640, fill[i][1], at=fill[i][0])
    return h


MINI = [('shop', '가게'), ('agent', '에이전트'), ('check', '실행·검사'), ('server', '서버')]


def onmap(h, lit, walk=True):
    """Persistent small layer map on the left; scene content scaled into the right 84%. lit = row index or list."""
    lit = lit if isinstance(lit, list) else [lit]
    ttl, rest = h.split('</div>', 1)
    ttl += '</div>'
    m = ''
    for i, (ic, nm) in enumerate(MINI):
        on = '0:+on' if i in lit else ''
        m += c.box(40, 160 + i * 182, 250, 160, f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;gap:10px">'
                   f'{P.icon(ic, 52)}<div style="font-size:24px">{nm}</div></div>', at=0, klass='pn', cls=on)
    if walk and max(lit) > 0:
        m += c.lines([f'M 300 240 L 318 240 L 318 {160 + max(lit) * 182 + 80} L 300 {160 + max(lit) * 182 + 80}'], at=0)
    return ttl + m + ('<div style="position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:1880px 150px;transform:scale(.83)">'
                      + rest + '</div>')


S = []


def scene(id, chapter, section, say, keys, html):
    S.append(dict(id=id, kind='G30', chapter=chapter, section=section, say=say, keys=keys, html=html))


# ───────────────────────── 여는 부분 ─────────────────────────
h = c.title('AI가 빨라졌다는 뉴스', '숫자의 벽')
h += c.box(560, 170, 800, None, img('sky1.png', 800), at=0)
h += c.text(560, 640, 800, 'OpenAI · 맥용 ChatGPT에 Skydive 추가 · 2026.12.14', klass='cite', css='text-align:center')
words = [(80, 220, '클릭 반응 17배 · 기존 빠른 모드 대비', 1), (1420, 230, '가장 빠르면 26배', 1), (110, 420, '시험 과제 11분 → 2분', 2),
         (1420, 430, '새 모델 · 하루 넘게 붙잡는 일', 3), (180, 640, '주 25시간 vs 2.7시간', 4), (1440, 660, '67.3% → 78.5%', 4),
         (700, 740, '기본 제공량 · 사용량 청구', 5)]
for x, y, t, k in words:
    h += c.tag(x, y, t, at=k)
scene('O1', 0, '여는 부분', [
    'AI가 빨라졌다는 뉴스가 나오면, 그 돈은 누구에게 먼저 갈까요? 오늘은 주문 확인 한 건을 들고 그 길을 끝까지 따라가 보겠습니다.',
    '이번 주에도 숫자가 쏟아졌습니다. 12월 14일, 오픈에이아이가 맥용 챗지피티에 스카이다이브를 붙였습니다. 화면을 실시간으로 보면서, 말이나 글로 받은 지시대로 마우스를 움직이는 기능입니다.',
    '클릭 반응은 기존 조작 기능의 빠른 모드보다, 기본 설정에서 17배, 가장 빠른 설정에서 26배 빨라졌다고 했습니다.',
    '컴퓨터 조작 시험의 과제 한 건은 11분에서 2분이 됐다고 합니다.',
    '이것과 따로, 사흘 앞서 나온 새 모델은 한 가지 일을 하루 넘게 붙잡을 수 있습니다.',
    '요금 한도로는 주 25시간과 2.7시간, 성적은 67.3%와 78.5%가 나옵니다.',
    '여기에 기본 제공량과 사용량 청구까지 붙습니다. 숫자는 많은데, 서로 이어지지가 않습니다.'],
    ['17배', '11분에서', '하루 넘게', '주 25시간', '기본 제공량'], h)

h = c.title('왜 막막한가', '숫자마다 세는 단위가 다르다')
units = [('agent', '배수', '클릭 반응 17배', 'b'), ('clock', '분·시간', '과제 2분 · 하루 넘게', 'g'),
         ('check', '퍼센트', '연구 문제 78.5%', 'p'), ('won', '사용량', '검사 15분 청구', 'gr')]
for i, (ic, u, ex, col) in enumerate(units):
    x = 80 + i * 450
    h += c.box(x, 190, 410, 330, f'<div style="display:flex;flex-direction:column;align-items:center;gap:14px;padding-top:34px">{P.icon(ic, 90)}'
               f'<div class="big {col}" style="font-size:52px">{u}</div><div class="sm">{ex}</div></div>', at=i + 1, klass='pn')
h += c.lines(['M 290 560 L 290 620 L 1630 620 L 1630 560', 'M 740 560 L 740 620', 'M 1190 560 L 1190 620'], at=5, color='#e0645a')
h += c.box(760, 640, 400, None, '<div class="tx r" style="text-align:center;font-size:34px">이어 주는 줄이 없다</div>', at=5)
h += c.pic(1460, 690, P.hana(110, mood='worry'), '', at=6)
h += c.say(1030, 760, 400, '그래서 이게 누구 매출이야?', at=6, tail=360)
scene('O2', 0, '여는 부분', [
    '이 숫자들은 서로 다른 것을 잽니다.',
    '클릭은 배수로 셉니다.',
    '일은 분과 시간으로 셉니다.',
    '성적은 퍼센트로, 요금은 사용량으로 셉니다.',
    '그런데 이 단위들을 한 줄로 잇는 설명은 발표문에서 찾기 어렵습니다.',
    '그래서 숫자를 다 읽고도, 이것이 누구의 매출로 이어지는지가 보이지 않습니다.'],
    ['배수로', '분과 시간', '퍼센트로', '요금은', '한 줄로', '누구의 매출'], h)

h = c.title('AI 일 한 건', '네 층, 한 줄')
h += stack({0: '1:+on,2:-on', 1: '2:+on,3:-on', 2: '3:+on,4:-on', 3: '4:+on,5:-on'}, w=760, x=60)
h += c.lines(['M 900 230 L 900 830'], at=5, color='#e8b44a', dash=False, width=5, arrow=True)
h += c.text(930, 480, 300, '<span class="g">돈은 아래로</span>', at=5, css='font-size:32px')
for i, (t, k) in enumerate([('화면 대기', 6), ('검사 줄', 6), ('남는 용량', 6)]):
    h += c.tag(1240, RY[i + 1] + 70, '줄: ' + t, at=k, k='r')
h += c.box(1300, 160, 540, None, '<div class="sm">걸린 판돈</div><div class="tx" style="font-size:32px;margin-top:6px">실행 용량을 파는<br><span class="g">클라우드·서버 회사의 다음 매출</span></div>', at=7, klass='pn', css='padding:22px 26px')
scene('O3', 0, '여는 부분', [
    '그런데 사실은 간단합니다. AI가 하는 일 한 건은 네 층을 지납니다.',
    '맨 위는 일을 맡기는 가게입니다.',
    '그 아래 에이전트, 곧 일을 맡아 스스로 처리하는 AI입니다.',
    '그 아래 그 일을 실제로 돌리고 검사하는 서비스가 있고,',
    '맨 아래 계산을 파는 클라우드 서버가 있습니다.',
    '돈은 위에서 아래로 내려갑니다.',
    '그리고 층마다 일을 붙잡는 줄이 따로 있습니다.',
    '걸린 판돈은 실행 용량을 파는 클라우드와 서버 회사의 다음 매출입니다.'],
    ['맨 위는', '에이전트, 곧', '돌리고 검사', '맨 아래', '돈은 위에서', '줄이 따로', '걸린 판돈'], h)

h = c.title('오늘의 판', '질문 셋')
h += summary({}, at=0, hi=None)
for i in range(3):
    h += c.box(86 + i * 612, 880, 536, 8, '', at=i + 1, css='background:#e8b44a;border-radius:4px')
scene('O4', 0, '여는 부분', [
    '오늘은 질문 세 개에 답합니다.',
    '하나, 한 건은 어디서 기다리나.', '둘, 오래 맡기면 어디가 밀리나.', '셋, 돈은 누구에게 먼저 가나.',
    '마지막에는 빨라진 것이 오히려 서버를 덜 사게 만드는 경우도 보겠습니다. 시작하겠습니다.'],
    ['하나, 한 건', '둘, 오래', '셋, 돈은'], h)

# ───────────────────────── 1장 · 배경: 주문 확인 한 건 (에이전트 층) ─────────────────────────
h = c.title('하나네 가게', '가상의 인물')
h += c.pic(170, 260, P.hana(220), '하나 · 온라인 가게 사장', at=0)
h += c.box(560, 230, 360, 520, '<div style="text-align:center;font-size:22px;padding:18px">주문 확인</div>'
           '<div class="scr" style="margin:0 18px;font-size:22px">#2041 · 결제 확인됨?<br>#2042 · 재고 있음?<br>#2043 · 주소 확인?</div>'
           '<div style="margin:22px 18px;font-size:20px;color:#8d8a84;text-align:center">오늘 확인할 주문 · 수백 건</div>',
           at=1, klass='pn', css='border-radius:30px;border-color:#ebe8e1')
for i in range(5):
    h += c.pic(950 + (i % 3) * 80, 560 + (i // 3) * 80, P.parcel(76), at=1)
h += c.pic(1300, 330, c.icon if False else P.icon('agent', 110), '에이전트에게 맡길까?', at=2)
h += c.pic(1580, 300, P.jun(200), '준 · 동업자', at=3)
h += c.say(1080, 120, 620, '그래서 한 건이 실제로 얼마나 빨라져?<br>우리 돈은 결국 누구한테 가?', at=4, tail=540)
h += c.tag(220, 860, '한 건이 얼마나 빨라지나 ?', at=5)
h += c.tag(600, 860, '돈은 누구에게 가나 ?', at=5)
scene('B1', 1, '주문 확인 한 건', [
    '하나 씨를 소개합니다. 온라인 가게를 하는 가상의 인물입니다.',
    '하나 씨는 매일 아침 주문 수백 건의 결제와 재고, 주소를 하나씩 확인합니다.',
    '이 일을 스카이다이브 같은 에이전트에게 맡길까 고민 중입니다.',
    '그때 동업자 준 씨가 묻습니다.',
    '그래서 한 건이 실제로 얼마나 빨라지는데? 우리가 내는 돈은 결국 누구한테 가?',
    '하나 씨는 답을 모릅니다. 그래서 주문 확인 한 건을 들고, 네 층을 위에서부터 내려가 보겠습니다.'],
    ['매일 아침', '에이전트에게', '준 씨가', '얼마나 빨라지는데', '답을 모릅니다'], h)

h = c.title('17배', '무엇을 잰 숫자인가')
h += stack({1: '0:+on'})
h += c.pic(360, 160, P.hana(70, phone=True), at=0)
h += hana_card(440, 168, '#2041 · 결제 확인됨?', at=0, w=200)
h += c.lines(['M 640 300 L 640 420'], at=0)
h += c.slot(690, 342, 300, 180, '클릭 반응', '17배<div style="font-size:22px;font-weight:400">가장 빠르면 26배</div>', fill_at=2)
h += c.slot(690, 534, 300, 180, '데스크톱 과제 한 건', '11분 → 2분', fill_at=4)
h += c.slot(690, 726, 300, 180, '2분의 구성', '미공개', fill_at=5, q=True)
h += c.clip(1030, 160, 820, 'Skydive는 새 정보를 보고, [[본 것에 따라 클릭]]한다.', 'OpenAI · Meet Skydive · 2026.12.14', at=1)
h += c.box(1030, 330, 820, None, img('sky2.png', 820), at=1)
h += c.text(1030, 830, 820, '같은 GPT-6.1 Terra, 기존 조작 기능의 빠른 모드와 비교 · OSWorld 2.1', at=3, klass='cite')
scene('B2', 1, '주문 확인 한 건', [
    '첫 층은 에이전트입니다. 먼저 17배가 무엇을 잰 숫자인지 봅니다.',
    '오픈에이아이는 스카이다이브가 새 정보를 보고, 본 것에 따라 클릭한다고 설명합니다. 예전에는 화면을 찍고, 보내고, 움직이기를 한 단계씩 했다면, 이제는 화면을 계속 보면서 움직입니다.',
    '그래서 새 화면이 뜬 뒤 클릭하기까지의 반응이, 기본 설정에서 17배, 가장 빠른 설정에서 26배 빨라졌습니다.',
    '비교 대상은 같은 지피티 6.1 테라 모델로 돌린 기존 조작 기능의 빠른 모드입니다.',
    '과제 단위로 잰 결과도 있습니다. 컴퓨터 조작 시험 모음인 오에스월드 2.1의 데스크톱 과제에서, 성공률은 비슷했고 과제당 시간은 약 11분에서 2분으로 줄었습니다.',
    '다만 두 숫자는 재는 대상이 다르고, 남은 2분이 무엇으로 이뤄졌는지는 발표에 나오지 않습니다. 그래서 하나 씨의 한 건으로 직접 나눠 보겠습니다.'],
    ['설명합니다', '17배', '비교 대상', '11분에서 2분', '재는 대상이'], h)

h = c.title('남은 시간', '오픈에이아이가 직접 꼽은 한계')
h += c.clip(80, 160, 900, '한계: [[웹페이지가 뜨는 시간]], [[미리보기 생성]], 그리고 [[앱이 정한 호출 제한]]', 'OpenAI · Meet Skydive · 알려진 한계 · 2026.12.14', at=0)
h += c.box(90, 400, 380, None, P.laptop(380), at=1)
h += c.box(150, 430, 260, 150, '<div style="height:100%;display:flex;align-items:center;justify-content:center;gap:12px;font-size:24px">'
           '<span style="width:34px;height:34px;border:5px solid #555;border-top-color:#e8b44a;border-radius:50%;display:inline-block"></span>로딩 중</div>', at=1, klass='scr')
h += c.text(120, 680, 330, '페이지가 뜨기를 기다림', at=1, klass='lbl')
h += c.box(560, 420, 300, 210, '<div class="scr" style="height:100%;display:flex;flex-direction:column;gap:10px">'
           '<div style="height:70px;background:#2a2a2a;border-radius:4px"></div><div style="height:14px;width:70%;background:#3a3a3a"></div>'
           '<div style="height:14px;width:50%;background:#3a3a3a"></div></div>', at=2)
h += c.text(560, 680, 300, '미리보기 만드는 중', at=2, klass='lbl')
h += c.pic(1000, 410, P.gate(220), '1분에 받아 주는 요청 수', at=3)
for i in range(4):
    h += c.pic(1260 + i * 70, 520, P.job(60), at=4)
h += c.box(1220, 160, 620, None, '<div class="tx">클릭을 아무리 빨리 해도,<br><span class="g">다음 화면이 오기 전에는 고를 수 없다</span></div>', at=5, klass='pn', css='padding:24px')
scene('B3', 1, '주문 확인 한 건', [
    '그 전에, 오픈에이아이가 직접 적어 둔 한계부터 봅니다. 기다림이 생길 수 있는 자리입니다.',
    '첫째, 웹페이지가 뜨는 시간입니다.',
    '둘째, 미리보기를 만드는 시간입니다.',
    '셋째, 앱이 정한 호출 제한입니다. 호출 제한은 앱이 1분에 받아 주는 요청 수를 정해 둔 것을 말합니다.',
    '그 수를 넘으면, 요청은 막히거나 늦춰집니다.',
    '클릭을 아무리 빨리 해도, 다음 화면이 오기 전에는 고를 수가 없습니다. 이 한계들이 남은 시간의 얼마를 차지하는지는 발표에 나오지 않습니다.'],
    ['웹페이지가', '미리보기를', '호출 제한입니다', '막히거나', '아무리 빨리'], h)

h = c.title('하나 씨의 한 건', '어디서 시간을 쓰나')
h += stack({1: '0:+on'})
h += c.pic(360, 160, P.hana(70, phone=True), at=0)
h += hana_card(440, 168, '#2041 · 결제 확인됨?', at=0, w=200)
h += c.lines(['M 640 300 L 640 420'], at=0)
h += c.slot(690, 150, 300, 180, '한 건', '10초 → <span class="g">5초</span>', fill_at=5, q=True)
h += c.slot(690, 342, 300, 180, '조작', '6초', fill_at=1)
h += c.slot(690, 534, 300, 372, '화면 대기', '4초', fill_at=2)
h += c.tag(1040, 150, '가상 숫자', at=1, k='r')
blk = lambda x, y, n, col, at, lab, off=None: c.box(x, y, n * 70, 70, f'<div style="height:100%;display:flex;align-items:center;justify-content:center;font-size:26px">{lab}</div>', at=at, off=off, css=f'background:{col};border-radius:8px')
h += c.text(1040, 230, 120, '이전', at=1, klass='sm')
h += blk(1160, 210, 6, '#2f5f8f', 1, '조작 6초')
h += blk(1580, 210, 4, '#8a6418', 2, '대기 4초')
h += c.text(1040, 330, 120, '이후', at=3, klass='sm')
h += blk(1160, 310, 1, '#2f5f8f', 3, '1초')
h += blk(1230, 310, 4, '#8a6418', 4, '대기 4초')
h += c.pic(1560, 300, P.hourglass(70), at=4)
h += c.box(1040, 450, 780, None, '<div class="eq">한 건 = 조작 + <span class="g">대기</span></div>'
           '<div class="tx" style="margin-top:14px">10초 = 6초 + 4초<br>5초 = 1초 + <span class="g">4초</span></div>', at=5)
h += c.box(1040, 700, 780, None, '<div class="tx">대기의 몫 <span class="g">40% → 80%</span><br><span class="m">조작 1초를 다 없애도 줄어드는 건 1초뿐</span></div>', at=6, klass='pn', css='padding:20px 24px')
scene('B4', 1, '주문 확인 한 건', [
    '하나 씨의 주문 확인 한 건으로 계산해 보겠습니다. 숫자는 가상입니다. 한 건에 조작이 6초,',
    '다음 화면을 기다리는 대기가 4초, 합쳐서 10초입니다.',
    '에이전트가 조작을 1초로 줄였습니다.',
    '그런데 화면 대기 4초는 그대로입니다.',
    '그래서 한 건은 5초가 됩니다. 조작은 6배 빨라졌는데, 한 건은 2배 빨라졌습니다.',
    '대기의 몫은 한 건의 40%에서 80%가 됐습니다. 이제 남은 조작 1초를 다 없애도 줄어드는 건 1초뿐입니다. 다음 개선의 여지는 기다리는 4초 쪽에 있습니다.'],
    ['조작이 6초', '대기가 4초', '1초로', '그대로', '5초가', '40%에서'], h)

h = c.title('속도의 값', '같은 한도로 몇 시간')
h += c.pic(110, 190, P.receipt(200, 5), '프로 500 요금제 · 주간 한도', at=0)
h += c.clip(110, 640, 560, '한도를 모두 쓰면 기본 설정은 [[주 25시간]], 가장 빠른 설정은 [[주 2.7시간]]', 'OpenAI · Skydive 사용 한도 안내', at=1, size=23)
h += c.pic(780, 200, P.hourglass(170), '기본 설정', cap='주 25시간', at=2)
h += c.pic(1140, 330, P.hourglass(60), '가장 빠른 설정', cap='주 2.7시간', at=3)
h += c.box(1400, 200, 440, None, '<div class="tx">빠를수록 같은 한도가<br><span class="g">빨리 닳는다</span></div><div class="sm" style="margin-top:12px">주당 · 동작하거나 듣는 동안 차감</div>', at=4, klass='pn', css='padding:24px')
h += c.box(780, 620, 1060, None, '<div class="tx">그래서 볼 숫자는 속도가 아니라<br><span class="g">같은 한도로 끝낸 일의 수</span></div>', at=5, klass='pn', css='padding:24px')
scene('B5', 1, '주문 확인 한 건', [
    '속도에는 값도 붙습니다. 개인용 프로 500 요금제에는 주간 한도가 있습니다.',
    '오픈에이아이 안내로는, 이 한도를 모두 스카이다이브에 쓰면,',
    '기본 설정으로 일주일에 25시간을 쓸 수 있고,',
    '가장 빠른 설정으로는 2.7시간입니다.',
    '빠를수록 같은 한도가 빨리 닳는다는 뜻입니다. 차를 세게 밟으면 기름이 빨리 닳는 것과 같습니다.',
    '그래서 속도만 볼 게 아니라, 같은 한도로 끝낸 일의 수를 함께 봐야 합니다.'],
    ['안내로는', '25시간', '2.7시간', '빨리 닳는', '끝낸 일의 수'], h)

h = c.title('핵심', '에이전트 층')
h += stack({1: '0:+on'}, w=1100)
h += c.box(400, 352, 740, 160, '<div style="display:flex;gap:40px;align-items:center;height:100%;padding-left:10px">'
           f'<div style="text-align:center"><div class="b" style="font-size:36px">17배</div><div class="sm">클릭 반응 · 기본 설정</div></div>'
           f'<div style="text-align:center">{P.hourglass(60)}<div class="sm">대기 4초 그대로</div></div>'
           f'<div style="text-align:center">{P.receipt(50, 3)}<div class="sm">한도는 빨리 닳음</div></div></div>', at=0)
h += c.slot(1190, 342, 300, 180, '한 건', '10초 → 5초', fill_at=0, q=True)
h += c.box(1190, 560, 660, None, '<div class="tx" style="font-size:32px">클릭이 빨라질수록,<br>한 건의 시간은<br><span class="g">기다리는 자리</span>가 정한다</div><div class="sm r" style="margin-top:10px;font-size:24px">하나 씨의 가상 계산</div>', at=1, klass='pn', css='padding:26px')
scene('B6', 1, '주문 확인 한 건', [
    '에이전트 층을 정리하면 이렇습니다.',
    '에이전트의 클릭이 빨라질수록, 하나 씨의 가상 한 건에서는 시간을 클릭이 아니라 기다리는 자리가 정했습니다.'],
    ['클릭이 아니라'], h)

h = c.title('오늘의 판', '첫 칸')
h += summary({0: (1, f'<div style="display:flex;flex-direction:column;align-items:center;gap:18px;padding-top:30px">{P.hourglass(110)}'
                     '<div class="big g" style="font-size:54px">10초 → 5초</div><div class="tx" style="text-align:center">조작은 6배 빨라져도<br>대기 4초가 남는다</div></div>')}, hi=(0, 0))
scene('B7', 1, '주문 확인 한 건', [
    '판의 첫 칸이 찹니다. 한 건은 화면을 기다리는 자리에서 기다립니다. 하나 씨의 답은 10초에서 5초입니다.'],
    ['첫 칸'], h)

# ───────────────────────── 2장 · 실행·검사 서비스 ─────────────────────────
h = c.title('수수께끼', '일을 하루 넘게 맡기면')
h += c.box(80, 170, 820, None, img('astra_demo.png', 820), at=0)
h += c.text(80, 640, 820, 'OpenAI · GPT-6.3 Astra 시연 · 2026.12.11', klass='cite', at=0)
h += c.box(980, 170, 860, None, '<div class="sm">지속 모드 · 코덱스·응답 API</div><div class="tx" style="font-size:32px;margin-top:6px">한 요청을 끊지 않고<br><span class="g">몇 시간, 때로는 하루 넘게</span></div>', at=1, klass='pn', css='padding:24px')
h += c.pic(1000, 400, P.flask(90), '수학 연구 문제', at=2)
h += c.box(1180, 430, 640, None, '<div class="tx">기존 최대 노력 <span class="m">67.3%</span> → 지속 모드 <span class="g">78.5%</span></div><div class="sm" style="margin-top:8px">OpenAI 내부 평가 · 문제당 최대 24시간</div>', at=2)
h += c.tag(1000, 580, '일반 기업 업무 성공률 근거는 아직 없음', at=3, k='r')
h += c.tag(1000, 640, '하루 = 요청이 이어진 시간 ≠ 장비가 계산한 시간', at=3, k='r')
h += c.box(980, 700, 860, None, '<div class="tx" style="font-size:32px">AI가 일을 오래 붙잡게 되면,<br><span class="g">그다음엔 어디가 막힐까?</span></div>', at=4)
scene('C1', 2, '오래 맡기면', [
    '에이전트 층은 끝났습니다. 한 층 내려가, 일을 실제로 돌리고 검사하는 쪽입니다. 화면은 사흘 앞서 나온 새 모델, 지피티 6.3 아스트라가 입체 모형을 기술 도면으로 바꾸는 시연입니다.',
    '이 모델은 개발자용 창구인 코덱스와 응답 에이피아이에서 지속 모드를 씁니다. 한 요청을 끊지 않고, 몇 시간, 때로는 하루 넘게 이어 가는 설정입니다.',
    '오래 맡길 이유가 된 숫자는 하나입니다. 오픈에이아이 내부의 어려운 수학 연구 문제 평가에서, 기존 최대 노력 설정은 67.3%, 문제당 최대 24시간을 준 지속 모드는 78.5%였습니다.',
    '다만 일반 기업 업무의 성공률로 넓힐 근거는 아직 없습니다. 또 하루라는 시간은 요청이 이어진 시간이고, 장비가 실제로 계산한 시간은 따로 재야 합니다.',
    '그렇다면 수수께끼가 생깁니다. AI가 일을 오래 붙잡게 되면, 그다음엔 어디가 막힐까요?'],
    ['지속 모드를', '하나입니다', '근거는 아직', '수수께끼'], h)

h = c.title('한 팀의 사례', '코드가 빨라지자 밀린 곳')
h += c.clip(80, 160, 820, '5개월 동안 약 [[1,500건]]의 코드 변경을 합쳤고, 병목은 [[사람의 품질 검수 능력]]이 됐다', 'OpenAI · Harness engineering (두 신제품 이전 사례)', at=0)
h += c.pic(110, 420, P.team(300), '오픈에이아이의 한 개발팀', at=1)
for i in range(18):
    h += c.pic(500 + (i % 9) * 62, 440 + (i // 9) * 70, P.job(56, c='#2fa596'), at=2)
h += c.text(500, 600, 560, '코덱스가 쓴 코드 변경 · 5개월 약 1,500건', at=2, klass='lbl')
h += c.lines(['M 1080 500 L 1260 500'], at=3, arrow=True)
h += c.pic(1300, 380, P.desk_person(260), '사람의 검수', at=3)
for i in range(6):
    h += c.pic(1140 + i * 0, 700, '', at=3)
h += c.tag(1340, 330, '병목', at=4, k='r')
h += c.box(980, 160, 860, None, '<div class="tx">코드를 쓰는 손은 빨라졌는데,<br><span class="g">확인하는 눈이 따라가지 못했다</span></div>', at=4, klass='pn', css='padding:22px')
scene('C2', 2, '오래 맡기면', [
    '그 답을 한 팀의 사례가 보여 줍니다.',
    '오픈에이아이에서 코덱스로 새 소프트웨어를 만든 개발팀입니다.',
    '이 팀은 5개월 동안 약 1,500건의 코드 변경을 합쳤습니다.',
    '그러자 병목은 AI가 아니라 사람의 품질 검수 능력이 됐다고 밝혔습니다.',
    '코드를 쓰는 손은 빨라졌는데, 확인하는 눈이 따라가지 못한 겁니다. 두 신제품이 나오기 전의 사례입니다.'],
    ['개발팀', '1,500건', '병목은', '확인하는 눈'], h)

h = c.title('전체 그림', '검사는 어디서 하나')
h += c.box(80, 170, 540, 560, '', at=1, klass='pn')
h += c.pic(170, 200, P.desk_person(320), '사람의 검토', cap='눈으로 확인', at=1)
h += c.box(690, 170, 540, 560, '', at=2, klass='pn')
h += c.pic(760, 210, P.laptop(400), at=2)
h += c.box(842, 236, 236, 140, '<div style="font-family:Mono;font-size:15px;line-height:1.5;color:#7fd3c3">$ app start<br>screen ok<br>log: 0 errors<br>p95 182ms</div>', at=2, klass='scr')
h += c.text(690, 520, 540, '앱을 켜서 화면·기록·성능을<br>에이전트가 직접 읽게', at=2, klass='lbl')
h += c.box(1300, 170, 540, 560, '', at=3, klass='pn')
for i in range(8):
    h += c.pic(1340 + (i % 4) * 120, 220 + (i // 4) * 120, P.job(90, c='#a987e8', mark='ok' if i < 5 else ''), at=3)
h += c.text(1300, 520, 540, '컴퓨터로 돌리는 검사<br><span class="m">고칠 때마다 다시 돌린다</span>', at=3, klass='lbl')
h += c.box(560, 770, 800, None, '<div class="tx" style="text-align:center">검사가 늘면, <span class="g">그 검사를 돌릴 자리</span>도 필요해진다</div>', at=4)
scene('C3', 2, '오래 맡기면', [
    '이 팀은 어떻게 했을까요? 검사가 일어나는 자리는 세 군데입니다.',
    '사람이 눈으로 하는 검토가 있고,',
    '이 팀은 코드를 고칠 때마다 앱을 따로 켜고, 화면과 기록, 성능을 에이전트도 직접 읽게 바꿨습니다.',
    '그렇게 사람의 검토 옆에, 컴퓨터로 돌리는 검사가 늘었습니다.',
    '검사가 늘면, 그 검사를 돌릴 자리도 필요해집니다.'],
    ['눈으로', '앱을 따로', '컴퓨터로', '돌릴 자리'], h)

h = c.title('일반식', '검사 줄은 얼마나 길어지나')
h += c.box(120, 160, 1700, None, '<div class="eq" style="text-align:center">밀린 검사 = ( <span class="p">들어오는 수</span> − <span class="t">처리하는 수</span> ) × <span class="g">시간</span></div>', at=1)
h += c.pic(140, 330, P.hana(110), at=0)
h += c.say(280, 300, 460, '프로그램을 고칠 때마다<br>검사를 돌려요', at=0, tail=30)
h += c.box(150, 520, 520, 220, '', at=2, klass='pn')
for i in range(6):
    h += c.pic(170 + i * 80, 560, P.job(66), at=2)
h += c.text(150, 680, 520, '1분에 <span class="p">6건</span> 들어옴', at=2, klass='lbl')
h += c.box(700, 520, 520, 220, '', at=3, klass='pn')
for i in range(4):
    h += c.pic(740 + i * 110, 560, P.job(66, c='#2fa596', mark='ok'), at=3)
h += c.text(700, 680, 520, '1분에 <span class="t">4건</span> 처리', at=3, klass='lbl')
h += c.box(1250, 520, 560, 220, '', at=4, klass='pn')
for i in range(4):
    h += c.pic(1290 + i * 120, 560, P.job(66, c='#e0645a'), at=4 if i < 2 else 5)
h += c.text(1250, 680, 560, '<span class="g">1분 2건 → 2분 4건</span> 밀림', at=4, klass='lbl')
h += c.box(150, 780, 780, None, '<div class="tx">잠깐 몰렸다 풀리면 → <span class="m">기다리면 된다</span></div>', at=6)
h += c.box(980, 780, 860, None, '<div class="tx">매일 같은 시간에 쌓이면 → <span class="g">동시에 더 돌릴 용량을 산다</span></div>', at=7)
h += c.tag(1500, 300, '가상 숫자', at=2, k='r')
scene('C4', 2, '오래 맡기면', [
    '하나 씨도 주문 확인 프로그램을 고칠 때마다 검사를 돌린다고 해 보겠습니다.',
    '검사 줄의 길이는 식 하나로 셉니다. 들어오는 수에서 처리하는 수를 빼고, 시간을 곱합니다.',
    '숫자는 가상입니다. 1분에 6건이 들어오고,',
    '4건을 처리하면,',
    '1분마다 2건이 쌓입니다.',
    '2분이 지나면 4건이 밀립니다.',
    '잠깐 몰렸다 풀리는 줄이면 기다리면 됩니다.',
    '하지만 매일 같은 시간에 쌓이는 줄이라면, 동시에 더 돌리는 용량을 살 이유가 생깁니다.'],
    ['식 하나로', '6건이', '4건을', '2건이 쌓', '4건이 밀', '잠깐', '매일 같은'], h)

h = c.title('핵심', '실행·검사 층')
h += stack({2: '0:+on'}, w=1100)
h += c.box(470, 544, 700, 160, '<div style="display:flex;gap:36px;align-items:center;height:100%">'
           f'<div style="text-align:center">{P.flask(50)}<div class="sm">하루 넘게 맡김</div></div>'
           f'<div style="text-align:center">{P.desk_person(90)}<div class="sm">사람 검수가 병목</div></div>'
           f'<div style="text-align:center"><div class="r" style="font-size:30px">2분 4건</div><div class="sm">밀린 검사</div></div></div>', at=0)
h += c.box(1190, 160, 660, None, '<div class="tx" style="font-size:32px">일을 오래 맡길수록<br>줄은 <span class="g">검사하는 쪽</span>에 설 수 있고,<br>매일 반복될 때 용량에 돈을 쓴다</div><div class="sm r" style="margin-top:10px;font-size:24px">한 팀 사례에서 세운 가설</div>', at=1, klass='pn', css='padding:26px')
scene('C5', 2, '오래 맡기면', [
    '실행과 검사 층을 정리합니다.',
    '일을 오래 맡길수록 줄은 검사하는 쪽에 설 수 있고, 그 줄이 매일 반복될 때 용량에 돈을 쓰게 됩니다. 다만 이것은 한 팀의 사례에서 세운 가설입니다.'],
    ['오래 맡길수록'], h)

h = c.title('오늘의 판', '둘째 칸')
fill0 = (0, f'<div style="display:flex;flex-direction:column;align-items:center;gap:18px;padding-top:30px">{P.hourglass(110)}<div class="big g" style="font-size:54px">10초 → 5초</div><div class="tx" style="text-align:center">대기 4초가 남는다</div></div>')
fill1 = (1, f'<div style="display:flex;flex-direction:column;align-items:center;gap:18px;padding-top:30px">{P.desk_person(170)}<div class="big g" style="font-size:50px">검사 줄</div><div class="tx" style="text-align:center">매일 쌓이면<br>용량을 산다 (가설)</div></div>')
h += summary({0: fill0, 1: fill1}, hi=(1, 0))
scene('C6', 2, '오래 맡기면', ['둘째 칸이 찹니다. 오래 맡기면, 줄은 검사하는 쪽에서 밀릴 수 있습니다.'], ['둘째 칸'], h)

# ───────────────────────── 3장 · 돈은 누구에게 먼저 ─────────────────────────
h = c.title('수수께끼', '일을 더 맡기는 회사가 늘었나')
h += c.clip(80, 160, 860, '적어도 한 부문에서 에이전트 활용이 [[확대 단계 이상]]이라는 응답', '맥킨지 · 2025 → 2026 설문 6쪽 (두 제품 이전 · 사용 건수가 아닌 응답)', at=0)
h += c.pic(140, 380, P.hq(170), '매출 10억 달러 이상', at=1)
h += c.box(360, 420, 560, None, '<div class="tx" style="font-size:40px"><span class="m">27%</span> → <span class="g">40%</span></div>', at=1)
h += c.pic(170, 640, P.branch(110), '그보다 작은 기업', at=2)
h += c.box(360, 660, 560, None, '<div class="tx" style="font-size:40px"><span class="m">21%</span> → 22%</div>', at=2)
h += c.box(1000, 160, 840, None, '<div class="tx" style="font-size:32px">큰 회사는 늘었다.<br>그런데 <span class="g">이 답이 곧 계산량일까?</span></div>', at=3, klass='pn', css='padding:26px')
scene('D1', 3, '돈은 누구에게 먼저', [
    '이제 셋째 질문, 돈은 누구에게 먼저 가는지입니다. 우선 일을 더 맡기는 회사가 늘었는지부터 봅니다. 맥킨지의 올해 조사입니다.',
    '적어도 한 부문에서 에이전트 활용이 확대 단계 이상이라는 응답은, 매출 10억 달러 이상 기업에서 2025년 27%에서 2026년 40%로 늘었고,',
    '그보다 작은 기업은 21%에서 22%로 거의 그대로였습니다. 두 제품이 나오기 전의 설문이고, 사용 건수가 아니라 응답입니다.',
    '큰 회사는 늘었습니다. 그런데 이 답이 곧 컴퓨터를 더 쓴다는 뜻일까요?'],
    ['27%에서', '21%에서', '큰 회사는'], h)

h = c.title('같은 답', '다른 계산량')
h += c.box(80, 170, 820, 560, '', at=0, klass='pn')
h += c.pic(200, 220, P.hq(170), '본사 한 부서', at=0)
h += c.pic(500, 260, P.receipt(110, 3), '주 1회 보고서', at=1)
h += c.box(1020, 170, 820, 560, '', at=2, klass='pn')
for i in range(8):
    h += c.pic(1060 + (i % 4) * 100, 210 + (i // 4) * 110, P.branch(80), at=2)
for i in range(16):
    h += c.pic(1470 + (i % 6) * 58, 220 + (i // 6) * 64, P.parcel(54), at=3)
h += c.text(1020, 470, 820, '전국 지점 · 매일 주문 확인 수백 번', at=3, klass='lbl')
h += c.tag(380, 620, '설문 답: 활용 확대', at=4); h += c.tag(1320, 620, '설문 답: 활용 확대', at=4)
h += c.box(260, 780, 1400, None, '<div class="eq" style="text-align:center;font-size:40px">계산량 = <span class="p">맡기는 횟수</span> × <span class="t">한 번에 드는 계산</span></div>', at=5)
scene('D2', 3, '돈은 누구에게 먼저', [
    '같은 확대라는 답 안에도 차이가 클 수 있습니다. 본사 한 부서가',
    '매주 보고서 한 번을 맡기는 경우와,',
    '전국 지점이',
    '매일 주문 확인 수백 번을 맡기는 경우를 보겠습니다.',
    '설문에는 둘 다 똑같이 활용을 늘렸다고 답합니다.',
    '컴퓨터가 얼마나 더 필요한지는, 얼마나 자주 맡기는지와 한 번에 드는 계산이 함께 정합니다.'],
    ['매주', '전국 지점', '매일 주문', '똑같이', '함께 정합니다'], h)

h = c.title('검사 한 번', '청구서가 되기까지')
h += c.clip(80, 160, 860, '실패한 [[5분]] 실행과 다시 돌린 [[10분]] 실행 → 사용량 [[15분]]', 'GitHub 문서 · Actions 요금 예시 · 비공개 저장소 · 기본 Linux 검사 컴퓨터', at=0, size=23)
h += c.pic(100, 400, P.job(130, mark='x'), '처음 실행 · 5분 · 실패', at=1)
h += c.text(300, 440, 80, '<span style="font-size:60px">+</span>', at=2)
h += c.pic(400, 400, P.job(130, c='#2fa596', mark='ok'), '고친 뒤 · 10분', at=2)
h += c.text(600, 440, 80, '<span style="font-size:60px">=</span>', at=3)
h += c.pic(700, 370, P.receipt(150, 4), '사용량 15분', at=3)
h += c.tag(100, 640, '실패한 5분도 들어간다', at=3, k='r')
h += c.box(1000, 170, 840, 330, '<div class="sm">요금제 기본 제공량 · 추가 요금 없이 쓰는 몫</div>'
           '<div style="margin-top:22px;height:60px;border:3px solid #4caf6a;border-radius:8px;position:relative">'
           '<div style="position:absolute;left:0;top:0;bottom:0;width:62%;background:#2b5c3a;border-radius:5px"></div></div>'
           '<div class="tx" style="margin-top:20px">안이라면 <span class="gr">돈은 더 나가지 않는다</span></div>', at=4, klass='pn', css='padding:24px')
h += c.box(1000, 540, 840, 300, '<div style="height:60px;border:3px solid #e0645a;border-radius:8px;position:relative;margin-top:10px">'
           '<div style="position:absolute;left:0;top:0;bottom:0;width:100%;background:#5c2b2b;border-radius:5px"></div></div>'
           '<div class="tx" style="margin-top:20px">넘겨서 계속 돌리면 → <span class="g">추가 요금</span></div>', at=5, klass='pn', css='padding:24px')
scene('D3', 3, '돈은 누구에게 먼저', [
    '그럼 검사 한 번이 어떻게 돈이 될까요? 하나 씨가 주문 확인 프로그램을 깃허브에서 검사한다면, 깃허브 문서에 예가 있습니다. 공개하지 않은 코드 보관함인 비공개 저장소에서, 기본 사양 리눅스 검사 컴퓨터로,',
    '검사가 5분 만에 실패하고,',
    '고친 뒤 10분을 다시 돌리면,',
    '사용량에는 15분이 잡힙니다. 실패한 5분도 들어갑니다.',
    '다만 요금제의 기본 제공량, 즉 추가 요금 없이 쓰는 사용량 안이라면 돈은 더 나가지 않습니다.',
    '기본 제공량을 넘겨 유료로 계속 돌릴 때, 비로소 추가 요금이 생깁니다.'],
    ['5분 만에', '10분을', '15분이', '기본 제공량, 즉', '넘겨 유료로'], h)

h = c.title('돈의 길', '누가 먼저 받나')
h += stack({0: '0:+on,2:-on', 2: '2:+on,5:-on', 3: '5:+on'}, w=1780)
h += c.pic(420, 158, P.hana(68), at=0)
h += c.box(520, 180, 300, None, '<div class="tx">하나네 가게</div><div class="sm">기본 제공량을 넘김</div>', at=0)
h += c.pic(900, 180, P.coins(90), at=1)
h += c.lines(['M 960 300 L 960 560'], at=1, color='#e8b44a', dash=False, width=5, arrow=True)
h += c.box(560, 575, 420, None, '<div class="tx">검사 서비스</div><div class="g" style="font-size:28px">추가 매출 ①</div>', at=2)
h += c.box(1100, 560, 520, 150, '<div class="sm">이미 빌려 둔 용량</div><div style="margin-top:14px;height:44px;border:3px solid #ebe8e1;border-radius:8px;position:relative">'
           '<div style="position:absolute;left:0;top:0;bottom:0;width:45%;background:#2fa596;border-radius:5px"></div></div>', at=3, off=4)
h += c.tag(1100, 730, '여유가 남아 있으면 새 서버 주문 없음', at=3, off=4)
h += c.box(1100, 560, 520, 150, '<div class="sm r">빌려 둔 용량 · 바닥남</div><div style="margin-top:14px;height:44px;border:3px solid #e0645a;border-radius:8px;position:relative">'
           '<div style="position:absolute;left:0;top:0;bottom:0;width:100%;background:#e0645a;border-radius:5px"></div></div>', at=4)
h += c.lines(['M 1360 720 L 1360 790'], at=5, color='#e8b44a', dash=False, width=5, arrow=True)
h += c.pic(1440, 740, P.rack(70), at=5)
h += c.box(560, 770, 760, None, '<div class="tx">서버 공급자: <span class="g">여유가 바닥난 뒤 주문 ②</span></div>', at=5)
scene('D4', 3, '돈은 누구에게 먼저', [
    '이제 돈의 길을 따라가 보겠습니다. 하나 씨의 검사가 기본 제공량을 넘겨 유료로 계속 돌아간다고 해 보겠습니다.',
    '하나 씨가 낸 돈은 아래로 내려갑니다.',
    '먼저 검사 서비스를 파는 쪽에 추가 매출이 생깁니다.',
    '서버를 파는 회사는 한 단계가 더 남았습니다. 검사 서비스가 이미 빌려 둔 용량으로 감당한다면, 매출이 늘어도 새 서버 주문은 없습니다.',
    '그 여유 용량이 바닥나야,',
    '비로소 맨 아래 서버 주문이 움직입니다.'],
    ['아래로 내려', '추가 매출', '한 단계가', '바닥나야', '맨 아래 서버'], h)

h = c.title('핵심', '돈의 순서')
h += stack({2: '0:+on'}, w=1100)
h += c.box(470, 544, 700, 160, '<div style="display:flex;gap:36px;align-items:center;height:100%">'
           f'<div style="text-align:center">{P.job(60, mark="x")}<div class="sm">실패도 사용량</div></div>'
           f'<div style="text-align:center">{P.coins(60)}<div class="sm">넘기면 추가 요금</div></div>'
           f'<div style="text-align:center">{P.rack(36)}<div class="sm">여유가 바닥나야</div></div></div>', at=0)
h += c.box(1190, 160, 660, None, '<div class="tx" style="font-size:32px">고객의 돈은 <span class="g">검사 서비스에 먼저</span>,<br>서버 주문은<br>그 여유가 바닥난 뒤</div><div class="sm" style="margin-top:10px;font-size:24px">기본 제공량을 넘긴 경우</div>', at=1, klass='pn', css='padding:26px')
scene('D4K', 3, '돈은 누구에게 먼저', [
    '돈의 길을 정리합니다.',
    '기본 제공량을 넘긴 고객의 돈은 검사 서비스에 먼저 들어가고, 서버 주문은 그 서비스의 여유가 바닥난 뒤에 움직입니다.'],
    ['기본 제공량을 넘긴'], h)

h = c.title('오늘의 판', '셋째 칸')
fill2 = (1, f'<div style="display:flex;flex-direction:column;align-items:center;gap:16px;padding-top:24px">{P.coins(100)}'
         '<div class="tx" style="text-align:center;font-size:30px">① 검사 서비스<br><span class="m">기본 제공량을 넘기면</span></div>'
         '<div class="tx" style="text-align:center;font-size:30px">② 서버 공급자<br><span class="m">여유 용량이 바닥난 뒤</span></div></div>')
h += summary({0: (0, fill0[1]), 1: (0, fill1[1]), 2: fill2}, hi=(2, 0))
scene('D5', 3, '돈은 누구에게 먼저', [
    '셋째 칸이 찹니다. 기본 제공량을 넘긴 고객의 돈은 검사 서비스에 먼저 들어가고, 맨 아래 서버 주문은 그 서비스의 여유 용량이 바닥난 뒤에야 움직입니다.'],
    ['셋째 칸'], h)

# ───────────────────────── 4장 · 서버 ─────────────────────────
h = c.title('수수께끼', '빨라지면 서버를 덜 살 수도 있다')
h += stack({3: '0:+on'}, w=600)
h += c.clip(700, 160, 1140, '과거 거래 자료로 전략을 시험하는 데 [[약 3시간]] → 같은 계산을 다시 쓰고 데이터를 메모리에 두자 [[약 3~5분]]', 'OpenAI 고객 사례 · 서드 모먼트 (다른 모델 · 서버 비용 절감액은 비공개)', at=1, size=23)
h += c.pic(760, 420, P.hourglass(170), '이전 · 약 3시간', at=2)
h += c.pic(1080, 520, P.hourglass(60), '이후 · 약 3~5분', at=3)
h += c.pic(1360, 430, P.rack(90, lit=False), '같은 일에 계산이 덜 든다', at=3)
h += c.box(700, 760, 1140, None, '<div class="tx">빨라진 이유가 <span class="g">계산을 줄여서</span>라면, 서버는 덜 필요할 수 있다</div>', at=4)
scene('E1', 4, '서버를 덜 살 수도', [
    '맨 아래층, 서버입니다. 빨라지면 서버를 더 사야 할 것 같지만, 오히려 덜 살 수도 있습니다.',
    '투자 연구 회사 서드 모먼트의 사례입니다. 오픈에이아이가 소개한, 다른 모델을 쓴 한 고객의 사례입니다.',
    '과거 거래 자료로 전략을 시험하는 데 약 3시간이 걸렸는데,',
    '같은 계산 결과를 다시 쓰고 데이터를 메모리에 놓는 방식을 바꾸자, 약 3분에서 5분 사이로 줄었습니다. 서버 비용이 얼마나 줄었는지는 공개되지 않았습니다.',
    '빨라진 이유가 계산을 줄인 데 있다면, 서버는 덜 필요할 수 있습니다.'],
    ['서드 모먼트', '약 3시간', '3분에서', '계산을 줄인'], h)

h = c.title('맞나?', '오픈에이아이 밖의 자료')
h += c.clip(80, 160, 900, '세션이 쉬고 있으면 자원을 회수 · 여러 차례 주고받는 작업에서 청구 메모리 [[세션당 최대 68% 감소]]', 'AWS · 새 에이전트 실행 환경 발표 · 2026.11.12', at=0, size=23)
h += c.pic(120, 430, P.cloud(260), '세션 = 작업마다 열어 두는 실행 공간', at=1)
h += c.pic(500, 400, P.hourglass(110), '외부 응답을 기다리는 중', at=2)
h += c.pic(760, 380, P.rack(90, lit=False), 'CPU 청구 0', at=2)
h += c.clip(1040, 160, 800, '외부 응답을 기다리는 동안 [[CPU를 쓰지 않으면 CPU 청구는 없다]]', 'AWS · 요금 문서', at=2, size=23)
h += c.box(1040, 460, 800, None, '<div class="tx">화면을 기다리는 시간을<br>계산 시간으로 잡으면 <span class="r">수요를 부풀린다</span></div>', at=3, klass='pn', css='padding:24px')
scene('E2', 4, '서버를 덜 살 수도', [
    '맞을까요? 오픈에이아이 밖에도 참고할 자료가 있습니다. AWS가 11월 12일 내놓은 새 에이전트 실행 환경은, 여러 차례 주고받는 작업에서 청구 메모리가 세션당 최대 68% 줄었다고 발표했습니다.',
    '세션은 에이전트가 작업마다 열어 두는 실행 공간입니다. 세션이 쉬고 있으면, 그 자원을 회수합니다.',
    '요금 문서상 외부 응답을 기다리는 동안 실제로 쓰는 일반 연산 칩, 곧 CPU가 없으면, CPU 청구는 0입니다.',
    '그러니 화면을 기다리는 시간을 계산 시간으로 잡으면, 수요를 부풀리게 됩니다.'],
    ['세션은', 'CPU 청구는', '부풀리게'], h)

h = c.title('일반식', '몇 건부터 전체 계산이 늘어나나')
h += stack({3: '0:+on'}, w=560)
h += c.pic(440, 162, P.hana(60, phone=True), at=0)
h += c.lines(['M 500 300 L 500 740'], at=0)
h += c.box(660, 160, 1180, None, '<div class="eq" style="text-align:center;font-size:40px">전체 계산 = <span class="t">건당 계산</span> × <span class="p">맡긴 일</span></div>', at=0)
h += c.tag(1580, 250, '가상 숫자', at=1, k='r')
dot = lambda n, col: '<div style="display:flex;flex-wrap:wrap;gap:3px;width:170px;margin-top:10px">' + ''.join(f'<i style="width:7px;height:7px;border-radius:2px;background:{col}"></i>' for _ in range(n)) + '</div>'
h += c.box(660, 310, 570, 300, f'<div style="display:flex;gap:22px;align-items:center">{P.rack(60)}<div><div class="sm">지금 · 주문 확인 100건</div>'
           f'<div class="tx" style="margin:8px 0">10번 × 100건 = <span class="g">1,000번</span></div>{dot(100, "#2fa596")}</div></div>', at=1, klass='pn', css='padding:22px')
h += c.box(1270, 310, 570, 300, f'<div style="display:flex;gap:22px;align-items:center">{P.rack(60)}<div><div class="sm">건당 4번으로 줄이면</div>'
           f'<div class="tx" style="margin:8px 0">4번 × <span class="g">250건</span> = 1,000번</div>{dot(100, "#a987e8")}</div></div>', at=2, klass='pn', css='padding:22px')
h += c.box(660, 640, 570, 150, f'<div style="display:flex;gap:18px;align-items:center">{P.rack(40)}{P.rack(40)}<div class="tx">300건 → <span class="r">1,200번</span><div class="sm">서버가 더 필요</div></div></div>', at=3, klass='pn', css='padding:18px')
h += c.box(1270, 640, 570, 150, f'<div style="display:flex;gap:18px;align-items:center">{P.rack(40, lit=False)}<div class="tx">200건 → <span class="gr">800번</span><div class="sm">기존 서버로 충분</div></div></div>', at=4, klass='pn', css='padding:18px')
h += c.box(660, 815, 1180, None, '<div class="tx" style="text-align:center">맡긴 일이 <span class="g">2.5배</span>를 넘게 늘어야, 효율을 이기고 계산이 늘어난다</div>', at=5)
scene('E3', 4, '서버를 덜 살 수도', [
    '서버가 더 필요한지는 식 하나로 갈립니다. 하나 씨의 주문 확인이 서버 층까지 내려왔다고 해 보겠습니다. 전체 계산은 건당 계산 곱하기 맡긴 일입니다.',
    '숫자는 가상입니다. 한 건에 10번 계산하던 주문 확인을 100건 맡기면 1,000번입니다.',
    '건당 4번으로 줄이면, 250건을 맡겨야 같은 1,000번이 됩니다.',
    '300건이면 1,200번으로 늘어나고,',
    '200건이면 800번으로 줄어듭니다.',
    '맡긴 일이 2.5배를 넘게 늘어야, 효율을 이기고 전체 계산이 늘어납니다.'],
    ['10번 계산', '4번으로', '300건이면', '200건이면', '2.5배'], h)

h = c.title('서버 밖의 줄', '서버를 늘려도 줄지 않는다')
h += c.pic(100, 300, P.rack(100), at=0)
h += c.pic(230, 300, P.rack(100), at=1)
h += c.pic(360, 300, P.rack(100), at=1)
h += c.tag(120, 250, '서버 추가', at=1)
for i in range(6):
    h += c.pic(560 + i * 80, 380, P.job(66, c='#e0645a'), at=0)
h += c.pic(1040, 300, P.stamp(150), '환불마다 하나 씨의 승인', at=2)
h += c.pic(1210, 290, P.hana(90, mood='worry'), at=2)
h += c.pic(1420, 300, P.gate(200), '분당 요청 수 제한', at=3)
h += c.box(560, 680, 1280, None, '<div class="tx">먼저 달라질 수 있는 것은 서버 주문이 아니라<br><span class="g">승인 절차와 호출 한도 계약</span></div>', at=4, klass='pn', css='padding:24px')
scene('E4', 4, '서버를 덜 살 수도', [
    '줄이 서버 밖에 서 있으면 어떻게 될까요?',
    '서버를 더 사도, 줄은 풀리지 않습니다. 계산대를 열 개로 늘려도 결재 도장이 하나뿐이면 손님은 그대로 기다립니다.',
    '예를 들어 하나네 가게에서 환불 한 건마다 하나 씨의 승인이 필요하거나,',
    '주문 확인 서비스가 분당 요청 수를 막아 두면 그렇습니다.',
    '그때 먼저 달라질 수 있는 것은 서버 주문이 아니라, 승인 절차와 호출 한도 계약입니다.'],
    ['더 사도', '하나 씨의 승인', '분당 요청', '승인 절차와'], h)

h = c.title('읽는 법', '대기 시간이 줄었다는 소식')
h += c.box(80, 170, 860, 560, '', at=1, klass='pn', css='border-color:#4caf6a')
h += c.text(110, 190, 800, '<span class="gr">동시에 더 돌리는 상품을 사서</span> 빨라졌다', at=1)
for i in range(4):
    h += c.pic(140 + i * 110, 300, P.rack(80), at=1)
h += c.tag(110, 620, '유료 수요의 신호', at=1, k='gr')
h += c.box(980, 170, 860, 560, '', at=2, klass='pn', css='border-color:#6aa8e6')
h += c.text(1010, 190, 800, '<span class="b">같은 계산을 두 번 안 하게</span> 바꿔서 빨라졌다', at=2)
h += c.pic(1040, 300, P.rack(80), at=2)
h += c.pic(1200, 330, P.hourglass(70), at=2)
h += c.tag(1010, 620, '기존 장비로 버틸 여지', at=2)
h += c.box(80, 780, 1760, None, '<div class="tx" style="text-align:center">가르려면 <span class="g">요금표와 고객 사례</span>를 함께 · 효율이 수요보다 빨리 좋아지면 장비 주문은 늦어진다</div>', at=3)
scene('E5', 4, '서버를 덜 살 수도', [
    '그래서 대기 시간이 줄었다는 소식도 해석이 갈립니다.',
    '고객이 동시에 더 돌리는 상품을 사서 빨라졌다면, 유료 수요의 신호입니다.',
    '같은 계산을 두 번 하지 않게 바꿔서 빨라졌다면, 기존 장비로 버틸 여지가 커집니다.',
    '둘을 가르려면 요금표와 고객 사례를 함께 봐야 합니다. 정리하면, 효율이 수요보다 빨리 좋아지면 장비 주문은 늦어집니다.'],
    ['상품을 사서', '두 번 하지', '가르려면'], h)

h = c.title('핵심', '서버 층')
h += stack({3: '0:+on'}, w=1100)
h += c.box(470, 736, 700, 160, '<div style="display:flex;gap:30px;align-items:center;height:100%">'
           f'<div style="text-align:center;width:210px;font-size:20px">{P.hourglass(50)}<div class="sm">대기 중 CPU 안 쓰면<br>청구 없음 (AWS)</div></div>'
           f'<div style="text-align:center;width:200px">{P.rack(32, lit=False)}<div class="sm">계산을 줄이면<br>덜 살 수도</div></div>'
           f'<div style="text-align:center;width:200px">{P.stamp(54)}<div class="sm">줄이 밖에 있으면<br>서버로 안 풀림</div></div></div>', at=0)
h += c.box(1190, 160, 660, None, '<div class="tx" style="font-size:32px">서버 주문이 늘려면<br><span class="g">맡긴 일이 효율보다 빨리 늘고</span>,<br>줄이 서버 안에 서고,<br>빌려 둔 여유가 바닥나야 한다</div><div class="sm" style="margin-top:12px">조건 · 어느 쪽이 먼저일지는 열려 있음</div>', at=1, klass='pn', css='padding:26px')
scene('E6', 4, '서버를 덜 살 수도', [
    '서버 층을 정리합니다.',
    '서버 주문이 늘려면, 맡긴 일이 효율보다 빨리 늘고, 줄이 서버 안에 서 있고, 빌려 둔 여유가 바닥나야 합니다. 어느 쪽이 먼저일지는 아직 열려 있습니다.'],
    ['맡긴 일이 효율'], h)

# ───────────────────────── 끝 ─────────────────────────
h = c.title('하나 씨의 답', '준 씨의 질문으로')
h += c.pic(90, 280, P.jun(170), at=0)
h += c.say(40, 150, 330, '한 건이 얼마나 빨라져?<br>돈은 누구한테 가?', at=0, tail=120)
h += c.pic(1650, 280, P.hana(170, mood='smile'), at=4)
h += c.box(380, 230, 1180, 150, '<div style="display:flex;gap:24px;align-items:center">'+P.hourglass(54)+'<div><div class="sm">① 한 건 · <span class="r">가상 계산</span></div><div class="tx" style="font-size:32px">조작 6초 → 1초, 화면 대기 4초는 그대로 → <span class="g">10초에서 5초</span></div></div></div>', at=1, klass='pn', css='padding:20px 26px')
h += c.box(380, 400, 1180, 150, '<div style="display:flex;gap:24px;align-items:center">'+P.job(64)+'<div><div class="sm">② 검사 · <span class="r">가상 · GitHub 예시처럼 실패 5분 + 재실행 10분</span></div><div class="tx" style="font-size:32px">실패까지 사용량에 잡혀 기본 제공량을 넘기면 <span class="g">검사 서비스 매출</span></div></div></div>', at=2, klass='pn', css='padding:20px 26px')
h += c.box(380, 570, 1180, 150, '<div style="display:flex;gap:24px;align-items:center">'+P.rack(40)+'<div><div class="sm">③ 서버</div><div class="tx" style="font-size:32px">검사 서비스의 여유 용량이 <span class="g">바닥난 뒤</span>에야 서버 주문</div></div></div>', at=3, klass='pn', css='padding:20px 26px')
h += c.box(380, 750, 1180, None, '<div class="tx">기다림이 사람의 승인이나 앱의 한도에 있으면 → <span class="g">승인 절차와 호출 한도 계약</span>이 먼저</div>', at=5)
scene('F1', 5, '처음 질문으로', [
    '처음 질문으로 돌아갑니다. 준 씨가 물었습니다. 한 건이 얼마나 빨라지고, 돈은 누구한테 가느냐고요.',
    '하나 씨의 가상 계산에서, 조작이 6초에서 1초로 줄어도 화면 대기 4초가 남아, 한 건은 10초에서 5초가 됐습니다.',
    '그 주문 확인 프로그램을 고칠 때마다 검사를 돌리고, 깃허브 예시처럼 실패한 실행까지 사용량에 잡혀 기본 제공량을 넘긴다면, 하나 씨의 돈은 검사 서비스에 먼저 들어갑니다.',
    '서버 회사의 매출은 그 서비스의 여유 용량이 바닥난 뒤에야 움직입니다.',
    '그래서 하나 씨의 답은 이렇습니다. 한 건의 기다림이 어느 층에 서 있느냐에 따라, 돈이 먼저 가는 곳이 달라집니다.',
    '그리고 기다림이 사람의 승인이나 앱의 한도에 있다면, 먼저 달라지는 것은 서버가 아니라 승인 절차와 호출 한도 계약입니다.'],
    ['6초에서 1초', '깃허브 예시처럼', '바닥난 뒤', '하나 씨의 답', '사람의 승인'], h)

h = c.title('양쪽 근거', '이 답이 틀릴 수 있는 경우')
h += c.pic(750, 330, '<div style="transform:scaleX(-1)">' + P.scale(420, tilt=0.0) + '</div>', at=0)
h += c.box(60, 160, 640, 740, '<div class="gr tx" style="font-size:30px">이 답을 받치는 것</div>', at=0, klass='pn', css='padding:22px;border-color:#4caf6a')
for i, t in enumerate(['OpenAI가 꼽은 한계: 화면 로딩·호출 제한', '한 팀의 병목은 사람의 검수', '검사 사용량은 실패까지 청구']):
    h += c.box(90, 250 + i * 130, 580, None, f'<div class="tx" style="font-size:26px">{t}</div>', at=1, klass='pn', css='padding:16px')
h += c.box(1220, 160, 640, 740, '<div class="r tx" style="font-size:30px">틀릴 수 있는 경우</div>', at=2, klass='pn', css='padding:22px;border-color:#e0645a')
for i, t in enumerate(['계산을 줄이는 개선이 수요보다 빠르다', '대기 중엔 CPU 청구가 없다', '시험 뒤 한도를 다 써서 사용이 준다']):
    h += c.box(1250, 250 + i * 130, 580, None, f'<div class="tx" style="font-size:26px">{t}</div>', at=2 + i, klass='pn', css='padding:16px')
h += c.box(1250, 670, 580, None, '<div class="tx m" style="font-size:24px">어느 쪽인지는 아직 아무도 모른다</div>', at=5)
scene('F2', 5, '처음 질문으로', [
    '이 답에는 받치는 근거와, 틀릴 수 있는 경우가 함께 있습니다.',
    '받치는 쪽은 앞에서 본 세 가지입니다. 오픈에이아이가 직접 꼽은 한계에 화면 로딩과 호출 제한이 있었고, 한 팀의 병목은 사람의 검수였고, 검사 사용량은 실패한 실행까지 청구됩니다.',
    '틀릴 수 있는 경우도 셋입니다. 첫째, 계산을 줄이는 개선이 수요보다 빠른 경우.',
    '둘째, 대기 중에는 CPU 청구가 없어, 기다림이 계산 수요로 이어지지 않는 경우.',
    '셋째, 시험 기간 뒤 한도를 다 써서 사용이 줄어드는 경우입니다.',
    '어느 쪽이 맞는지는 아직 아무도 모릅니다.'],
    ['받치는 쪽은', '틀릴 수 있는', '둘째', '셋째', '아직 아무도'], h)

h = c.title('다음에 볼 숫자', '셋')
sig = [('check', '사람 손 없이 끝낸 일', '같은 고객이 시험 뒤에도 매주 늘리나'), ('won', '기본 제공량 초과', '돈을 더 내나'),
       ('clock', '검사 순서 대기', '그러고도 평소에 기다리나')]
for i, (ic, a, b) in enumerate(sig):
    h += c.box(80 + i * 600, 220, 560, 500, f'<div style="display:flex;flex-direction:column;align-items:center;gap:22px;padding:40px 20px">{P.icon(ic, 110)}'
               f'<div class="tx g" style="font-size:34px;text-align:center">{a}</div><div class="sm" style="text-align:center;font-size:26px">{b}</div></div>', at=i + 1, klass='pn')
h += c.text(80, 780, 1760, '투자 권유가 아닙니다 · 해석의 틀입니다', at=3, klass='cite', css='text-align:center;font-size:26px')
scene('F3', 5, '처음 질문으로', [
    '그래서 다음에 볼 것은 셋입니다.',
    '같은 고객이 시험이 끝난 뒤에도, 사람 손 없이 끝낸 일을 매주 늘리는지,',
    '기본 제공량을 넘겨 돈을 더 내는지,',
    '그러고도 평소에 검사 순서를 기다리는지입니다.'],
    ['시험이 끝난', '돈을 더', '검사 순서'], h)

h = c.title('전체 그림', '한 장으로')
h += stack({}, w=1580, x=60)
F4R = [(P.hana(64), '하나 씨의 가상 한 건 <span class="g">10초 → 5초</span>', '대기 4초가 남는다'),
       (P.hourglass(70), '클릭 반응 <span class="b">17배</span> · 기본 설정, 기존 빠른 모드 대비', '화면 대기는 따로 남을 수 있다 · 2분의 구성은 미공개'),
       (P.job(80, mark='x'), '실패까지 사용량 · 기본 제공량을 넘긴 돈이 <span class="g">먼저</span>', '오래 맡기면 검사 줄 (가설)'),
       (P.rack(46), '여유 용량이 바닥난 뒤에야 주문', '효율이 수요보다 빠르면 <span class="r">늦어진다</span>')]
for i, (pic, a, b) in enumerate(F4R):
    h += c.box(470, RY[i] + 18, 1140, RH - 36, f'<div style="display:flex;gap:26px;align-items:center;height:100%">{pic}'
               f'<div><div class="tx" style="font-size:30px">{a}</div><div class="sm" style="font-size:24px;margin-top:6px">{b}</div></div></div>', at=i + 1)
h += c.lines(['M 1700 190 L 1700 880'], at=5, color='#e8b44a', dash=False, width=6, arrow=True)
h += c.text(1730, 470, 150, '<span class="g" style="font-size:30px">돈은<br>아래로</span>', at=5)
h += c.pic(60, 60, '', at=6)
h += c.say(1080, 30, 600, '이 한 건은 지금<br>어느 층에서 기다리고 있나?', at=6, tail=520)
scene('F4', 5, '처음 질문으로', [
    '네 층으로 다시 보면 이렇습니다.',
    '가게에서는, 하나 씨의 가상 한 건이 10초에서 5초가 되고 대기 4초가 남았습니다.',
    '에이전트는 기본 설정에서 클릭 반응이 17배 빨라졌지만, 화면을 기다리는 시간은 따로 남을 수 있습니다.',
    '실행과 검사 서비스에는, 기본 제공량을 넘긴 사용량이 있으면 그 돈이 먼저 옵니다. 오래 맡기면 검사 줄이 설 수 있다는 건 아직 가설입니다.',
    '클라우드 서버는 그 여유가 바닥난 뒤에야 주문을 받고, 효율이 수요보다 빨리 좋아지면 그 주문은 늦어집니다.',
    '돈은 위에서 아래로 내려갑니다.',
    '그러니 다음에 AI가 빨라졌다는 뉴스를 보면, 하나 씨처럼 물어보시면 됩니다. 이 한 건은 지금 어느 층에서 기다리고 있나.'],
    ['가게에서는', '에이전트는', '실행과 검사', '서버는', '돈은 위에서', '하나 씨처럼'], h)


if __name__ == '__main__':
    import re
    LIT = dict(C1=2, C2=2, C3=2, C4=2, D1=0, D2=0, D3=[0, 2], E2=3, E4=3, E5=3)
    for s in S:
        if s['id'] in LIT:
            s['html'] = onmap(s['html'], LIT[s['id']])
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
    out = dict(episode='skydive-learn-v3', media_dir=str(HERE / 'media'), scenes=S)
    (HERE / 'scenes.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), 'utf8')
    print(len(S), 'scenes', sum(len(s['say']) for s in S), 'sentences', sum(len(x) for s in S for x in s['say']), 'chars')
