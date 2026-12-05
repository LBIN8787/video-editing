"""그래픽 + 카드 판(v3) — '뜻 먼저' 대본에 맞춘 설명 장면 (2026-12-04 사용자: "그래픽과 카드를 같이쓰는게 더 좋네요",
매뉴얼 v183: 13 §5-1 '용어는 포장, 뜻이 본질' · 시장 템플릿 §2-2 '이해는 그래픽, 지도처럼 볼 정보는 카드').

gfx.py(A 판)에서 바뀐 것
- 그래픽이 박자가 아니라 **그 단어를 말하는 순간**에 움직인다(03_voice/*.words.json → gfx_timing.json 의 words).
- 그래픽 속 긴 설명 문장(아래 줄)을 뺐다 — 문장은 내레이션·자막이 맡고, 그래픽에는 이름표·숫자만.
- 왼쪽 위에 **뜻 카드** 하나: 쉬운 뜻을 크게, 용어는 작은 이름표로(뜻이 먼저, 이름은 뒤).
python gfx3.py <프로젝트> [키 ...] [--frames]  → 04_assets/footage/gfx3_*.mp4
"""
import json, math, sys, subprocess, pathlib
import numpy as np, cv2

HERE = pathlib.Path(__file__).parent
_src = (HERE / "explainer.py").read_text(encoding="utf-8")
_pre = _src[:_src.index("# ---------- 장면 ----------")]
_pre = _pre.replace("SPEC, VDIR, OUT = map(pathlib.Path, sys.argv[1:4])", "").replace(
    'ONLY = [float(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 and sys.argv[4] == "--frames" else None', "")
exec(_pre, globals())

PROJ = pathlib.Path(sys.argv[1])
TM = json.loads((PROJ / "02_script/gfx_timing.json").read_text(encoding="utf-8"))
FD = PROJ / "04_assets/footage"
BGI = np.full((H, W, 3), BG, np.uint8)
BGI = (BGI * (1 - .25 * np.linspace(0, 1, H)[:, None, None])).astype(np.uint8)
PAPER, INK, INK2 = (226, 236, 244), (40, 34, 30), (120, 110, 100)
WORDS, BEATS, MISS, CUR, SAYS = [], [], set(), [''], []


def at(sub, k=None, d=None):
    """그 말(대본의 부분 문자열)을 하는 순간(장면 안 초). 대본 글자 위치를 받아쓰기 단어 시각에 비례로 옮긴다
    (받아쓰기는 '곱셈→곱쌤'처럼 틀리므로 글자를 맞추지 않고 위치만 씀). 못 찾으면 d, 없으면 그 박자 시작 + 0.8."""
    for bi, say in enumerate(SAYS):
        if k is not None and bi != k:
            continue
        t = say.replace(" ", ""); i = t.find(sub.replace(" ", ""))
        ws = WORDS[bi] if bi < len(WORDS) else []
        if i < 0 or not ws:
            continue
        cum, tot = [], 0
        for w, s0, e0 in ws:
            n = len((w or "").replace(" ", "")) or 1; cum.append((tot, n, s0, e0)); tot += n
        x = i / max(1, len(t)) * tot
        for c0, n, s0, e0 in cum:
            if x < c0 + n:
                return s0 + (e0 - s0) * (x - c0) / n
        return ws[-1][2]
    MISS.add((CUR[0], sub, k))
    if d is not None:
        return d
    return (BEATS[k] if k is not None else 0) + .8


def side(img, p, items):
    """뜻 카드 — items: [(시작 시각, 쉬운 뜻, 용어 이름표)] 가장 최근 것 하나만, 바뀔 때 살짝 올라오며."""
    cur = None
    for t0, big, small in items:
        if p >= t0:
            cur = (t0, big, small)
    if not cur:
        return
    t0, big, small = cur
    a = ap(p, t0, .45); dy = int(18 * (1 - a))
    h = 150 if small else 112
    wd = max(tlayer(big, 34, INK)[0].shape[1], tlayer(small, 26, INK2, 500)[0].shape[1] if small else 0) + 70
    def f(o):
        rrect(o, 56, 74 + dy, 56 + wd, 74 + h + dy, 14, PAPER)
        cv2.rectangle(o, (56, 74 + dy), (66, 74 + h + dy), AMBER, -1)
    blend(img, a * .97, f)
    text(img, big, 92, 74 + 54 + dy, 34, INK, a, anchor="l")
    if small:
        text(img, small, 92, 74 + 108 + dy, 26, INK2, a, wt=500, anchor="l")


# ---------------- 장면들 (b = 박자 시작 시각들, D = 길이)
def g_lock(img, p, b, D):
    side(img, p, [(at("담겨", 0), "정보는 잠긴 상자에 담겨 오간다", ""),
                  (at("공개키", 1), "아무나 잠그고, 받는 사람만 연다", "이 방식의 이름: 공개키 암호"),
                  (at("한쪽", 2), "한쪽은 쉽고, 거꾸로는 너무 어렵다", "")])
    if p < b[1] - .2:
        t_in = at("담겨", 0)
        k = ap(p, .3, .7)
        for i in range(10):
            x = 170 + ((p * 240 + i * 130) % 620)
            if x < 780: packet(img, x, 520 + 70 * math.sin(i * 1.7), WHITE, locked=False)
        for i in range(10):
            packet(img, 1140 + ((p * 240 + i * 130) % 620), 520 + 70 * math.sin(i * 2.3), TEAL)
        blend(img, k, lambda o: lock(o, 960, 500, 250, TEAL, glow=True))
        text(img, "로그인 · 메시지", 420, 700, 34, GREY, ap(p, .6)); text(img, "잠겨서 오감", 1460, 700, 34, TEAL, ap(p, t_in))
        ti = at("가로채도", 0)
        ki = ap(p, ti, .5)
        if ki > 0:   # 중간에서 가로챈 사람 — 상자는 잠겨 있어 못 엶
            blend(img, ki, lambda o: (circle(o, (1460, 300), 34, RED), circle(o, (1460, 395), 54, RED),
                                      dashed(o, (1460, 450), (1440, 505), RED, 3)))
            text(img, "가로채도 못 엶", 1460, 225, 32, RED, ki)
        return
    q = p - b[1]
    t_amber, t_teal = at("잠그는", 1) - b[1], at("여는", 1) - b[1]
    close = ap(q, t_amber + .6, .7); op = ap(q, t_teal + 1.2, .7)
    lock(img, 960, 470, 240, TEAL, open_=1 - close + op if p < b[2] else 0)
    key(img, 360 + 280 * ap(q, t_amber, .8), 470, 140, AMBER)
    text(img, "잠그는 열쇠", 520, 620, 34, AMBER, ap(q, t_amber)); text(img, "모두에게 나눠 줌", 520, 668, 28, GREY, ap(q, at("누구에게나", 1) - b[1]))
    kc = ap(q, at("누구에게나", 1) - b[1], .8)   # 복사된 잠그는 열쇠가 여러 사람에게
    for i, (x, y) in enumerate(((180, 300), (300, 250), (180, 760), (300, 800))):
        if kc > 0: blend(img, kc * .7, lambda o, x=x, y=y: key(o, 360 + (x - 360) * kc, 470 + (y - 470) * kc, 80, AMBER))
    k2 = ap(q, t_teal, .6)
    blend(img, k2, lambda o: key(o, 1420 - 220 * ap(q, t_teal + .4, .8), 470, 140, TEAL))
    text(img, "여는 열쇠", 1420, 620, 34, TEAL, k2); text(img, "받는 사람 한 명만", 1420, 668, 28, GREY, k2)
    if p >= b[2]:
        r = p - b[2]
        tq, te, th = at("거꾸로", 2) - b[2], at("한쪽", 2) - b[2], at("되짚기", 2) - b[2]
        kq = ap(r, tq, .5)
        if r < te: text(img, "잠그는 열쇠로 여는 열쇠를 만들 수 있나?", 960, 790, 34, WHITE, kq)
        blend(img, ap(r, te, .5), lambda o: arrow(o, (620, 760), (1300, 760), GREEN, 6))
        text(img, "이 방향: 쉬움", 960, 730, 32, GREEN, ap(r, te))
        blend(img, ap(r, th, .5), lambda o: dashed(o, (1300, 820), (620, 820), RED, 5))
        text(img, "거꾸로: 엄청나게 어려움", 960, 865, 32, RED, ap(r, th))


def g_rsa(img, p, b, D):
    if p < b[1] - .2:
        side(img, p, [(at("곱셈", 0, 1.0), "곱하긴 쉽고, 다시 쪼개긴 어렵다", ""), (at("RSA", 0), "곱하긴 쉽고, 다시 쪼개긴 어렵다", "이 방식의 이름: RSA")])
        t1, t2, t3, t4 = at("61", 0, 2), at("물으면", 0), at("나눠", 0), at("600", 0)
        text(img, "61 × 53", 560, 330, 84, WHITE, ap(p, t1 - .3))
        k = ap(p, t1 + .9, .5); blend(img, k, lambda o: arrow(o, (760, 310), (1130, 310), GREEN, 6))
        text(img, "곱하기: 금방", 945, 262, 32, GREEN, k); text(img, "3,233", 1340, 330, 84, WHITE, ap(p, t1 + 1.3))
        k2 = ap(p, t2 - .3, .5); blend(img, k2, lambda o: dashed(o, (1130, 400), (760, 400), RED, 5))
        text(img, "? × ? = 3,233", 945, 450, 36, RED, k2)
        if p > t3 and p < t4 - .2:   # 작은 수부터 하나씩 나눠 봄
            n = int((p - t3) / .32)
            ds = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
            for i, dv in enumerate(ds[:n + 1]):
                ok = dv in (53,)
                text(img, f"÷{dv}", 330 + (i % 8) * 180, 560 + (i // 8) * 70, 34, GREEN if ok else GREY, 1, wt=500)
        k3 = ap(p, t4 - .2)
        if k3 > 0:
            dg = "".join(str(int(d)) for d in np.random.default_rng(int(p * 3)).integers(0, 10, 160))
            text(img, dg[:80], 960, 590, 30, GREY, k3, wt=400); text(img, dg[80:], 960, 635, 30, GREY, k3, wt=400)
            text(img, "실제로 쓰는 수: 600자리가 넘음", 960, 720, 42, WHITE, k3)
        return
    if p < b[2] - .2:
        side(img, p, [(b[1] + .3, "점을 옮기긴 쉽고, 되짚긴 어렵다", ""), (at("타원곡선", 1), "점을 옮기긴 쉽고, 되짚긴 어렵다", "이 방식의 이름: 타원곡선 암호")])
        q = p - b[1]
        xs = np.linspace(-1.35, 2.2, 300); ys2 = xs ** 3 - xs + 1
        pts = [(1000 + x * 300, 520 - math.sqrt(y) * 170) for x, y in zip(xs, ys2) if y >= 0]
        pts2 = [(1000 + x * 300, 520 + math.sqrt(y) * 170) for x, y in zip(xs, ys2) if y >= 0]
        k = ap(q, .1, 1.2); n = int(len(pts) * k)
        for a_, c_ in zip(pts[:n - 1], pts[1:n]): line(img, a_, c_, OLD, 4)
        for a_, c_ in zip(pts2[:n - 1], pts2[1:n]): line(img, a_, c_, OLD, 4)
        hops = [pts[40], pts2[120], pts[200], pts2[60], pts[150]]
        th = at("옮기기", 1) - b[1]
        m = int(min(len(hops), max(0, (q - th) / .45)))
        for i in range(m):
            circle(img, hops[i], 12, AMBER)
            if i: arrow(img, hops[i - 1], hops[i], AMBER, 3)
        if m: text(img, "출발", hops[0][0] - 40, hops[0][1] - 40, 28, AMBER, 1, anchor="r")
        tr = at("되짚기", 1) - b[1]
        kr = ap(q, tr, .5)
        if kr > 0:
            text(img, "끝 점만 보고: 몇 번 옮겼지?", 1000, 830, 34, RED, kr)
            text(img, "?", hops[0][0] - 10, hops[0][1] + 10, 64, RED, kr)
        return
    q = p - b[2]
    side(img, p, [(b[2] + .3, "새 기계는 두 문제를 금방 푼다", ""), (at("쇼어", 2), "새 기계는 두 문제를 금방 푼다", "그 풀이법: 쇼어 알고리즘 (1994)")])
    tq = at("양자컴퓨터", 2) - b[2]
    g = ap(q, tq, .6)
    chip(img, 960, 250, 90, AMBER, glow=g)
    text(img, "양자컴퓨터 (아직은 작음)", 960, 400, 32, AMBER, g)
    tc = at("금방", 2) - b[2]
    for x, lab, dt in ((620, "곱셈 자물쇠 (RSA)", 0), (1300, "곡선 자물쇠", .6)):
        bb = ap(q, tc + dt, .5)
        if bb > 0: blend(img, bb, lambda o, x=x: line(o, (960, 430), (x, 540), AMBER, 4))
        lock(img, x, 650, 200, OLD, crack=ap(q, tc + dt + .4, .8)); text(img, lab, x, 820, 32, OLD)


def g_harvest(img, p, b, D):
    side(img, p, [(at("거둬", 0), "지금 모아 두고, 나중에 연다", "이 방식의 이름: 수확 후 해독"),
                  (at("표준으로", 1), "양자컴퓨터도 풀기 어려운 새 자물쇠", "대표: ML-KEM (2024 미국 표준)"),
                  (at("격자", 1), "새 자물쇠는 '점들의 바둑판'에 기댄다", "그 이름: 격자")])
    if p < b[1] - .2:
        line(img, (300, 820), (1620, 820), GREY, 3); arrow(img, (1500, 820), (1660, 820), GREY, 3)
        to = at("한꺼번에", 0)
        text(img, "지금", 380, 860, 30, GREY); text(img, "양자컴퓨터가 생기는 날", 1500, 860, 30, RED, ap(p, to - .5))
        tm = at("모아", 0)
        for i in range(8):   # 처음부터 잠긴 정보가 오감 — 모으기 전
            x = 620 + ((p * 200 + i * 150) % 1100)
            if p < tm or i % 2: packet(img, x, 300 + 40 * math.sin(i * 1.3), TEAL)
        rrect(img, 280, 400, 560, 720, 18, GREY, 4); text(img, "몰래 모은 잠긴 정보", 420, 365, 30, GREY, ap(p, tm - .3))
        for i in range(int(min(12, max(0, p - tm) * 3))): packet(img, 320 + (i % 4) * 66, 680 - (i // 4) * 54, TEAL)
        k = ap(p, to, 1.0)
        if k > 0:
            def f(o):
                rrect(o, 1380, 400, 1660, 720, 18, RED, 4)
                for i in range(12): packet(o, 1420 + (i % 4) * 66, 680 - (i // 4) * 54, WHITE, locked=False)
            blend(img, k, f); text(img, "한꺼번에 열림", 1520, 365, 30, RED, k)
            blend(img, k, lambda o: arrow(o, (600, 560), (1340, 560), RED, 4))
        return
    q = p - b[1]
    for x in (420, 1500): blend(img, .45, lambda o, x=x: lock(o, x, 520, 170, OLD, crack=1))
    text(img, "옛 자물쇠", 420, 680, 30, GREY, .7); text(img, "옛 자물쇠", 1500, 680, 30, GREY, .7)
    ts = at("표준으로", 1) - b[1]
    k = ap(q, ts - .3, .8); blend(img, k, lambda o: lock(o, 960, 480, 300, TEAL, pattern=True, glow=True))
    text(img, "새 자물쇠", 960, 740, 38, TEAL, k)
    tl = at("격자", 1) - b[1]
    kl = ap(q, tl, .8)
    if kl > 0:   # 새 자물쇠 무늬의 점들이 바둑판으로 빛남 — 다음 장면(격자)으로 이음
        for i in range(-3, 4):
            for j in range(-2, 3):
                circle(img, (960 + i * 34, 520 + j * 30), 5 * kl + 1, AMBER)


def g_lattice3d(img, p, b, D):
    sp = 95; rngs = range(-3, 4)
    pts = np.array([(i, j, k) for i in rngs for j in rngs for k in rngs], float) * sp
    rise = ap(p, at("입체로", 0, 2.0), 2.0)
    pts[:, 2] *= rise
    ay = .35 + p * .16; ax = .45
    Ry = np.array([[math.cos(ay), 0, math.sin(ay)], [0, 1, 0], [-math.sin(ay), 0, math.cos(ay)]])
    Rx = np.array([[1, 0, 0], [0, math.cos(ax), -math.sin(ax)], [0, math.sin(ax), math.cos(ax)]])
    def proj(v):
        v = v @ Ry.T @ Rx.T; z = v[..., 2] + 1300; f = 1200 / z
        return np.c_[1000 + v[..., 0] * f, 500 + v[..., 1] * f], f
    xy, f = proj(pts)
    for i in np.argsort(f):
        s = f[i]; c = tuple(int(min(255, cc * (.45 + .6 * (s - .7)))) for cc in WHITE)
        circle(img, tuple(xy[i]), 3.5 * s + 1, c)
    side(img, p, [(at("바둑판", 0, .5), "점이 바둑판처럼 규칙적으로 깔린 것", ""), (at("격자라고", 0), "점이 바둑판처럼 규칙적으로 깔린 것", "이 배열의 이름: 격자"),
                  (at("찍어", 1), "살짝 벗어난 점의 원래 자리를 찾아라", "이 문제의 이름: 격자 문제"),
                  (at("768", 2), "방향이 768개 — 둘러볼 곳이 너무 많다", "")])
    if b[1] - .1 <= p:
        P0 = np.array([sp, -sp, 0.]); T = P0 + np.array([38., 30., 26.])
        t2, p2 = proj(np.array([T, P0]))[0]
        k = ap(p, at("찍어", 1), .4)
        if k > 0: circle(img, tuple(t2), 11, RED)
        if k > 0 and p < b[2]:
            text(img, "벗어난 점", t2[0] + 160, t2[1] - 120, 34, RED, k, anchor="l")
            blend(img, k, lambda o: line(o, (t2[0] + 155, t2[1] - 105), (t2[0] + 12, t2[1] - 8), RED, 2))
        k2 = ap(p, at("눈으로", 1), .5)
        if k2 > 0 and p < b[2]:
            blend(img, k2, lambda o: (line(o, tuple(t2), tuple(p2), GREEN, 4), circle(o, tuple(p2), 13, GREEN)))
            text(img, "원래 점", p2[0] - 160, p2[1] + 140, 34, GREEN, k2, anchor="r")
    if p >= b[2] - .1:
        q = p - b[2]
        t0, t1 = at("수백", 2) - b[2], at("768", 2) - b[2]
        n = int(3 + 765 * ap(q, t0, max(.8, t1 - t0)))
        rrect(img, 1440, 150, 1840, 290, 18, (40, 30, 22)); text(img, f"방향 {n}개", 1640, 220, 54, AMBER)
        tn = at("이웃", 2) - b[2]
        kn = ap(q, tn, .6)
        if kn > 0:   # 후보가 사방에 깜빡임 — 어디가 원래 자리인지 모름
            rr = np.random.default_rng(int(p * 6))
            for _ in range(40):
                i = rr.integers(0, len(xy)); circle(img, tuple(xy[i]), 9, GREEN if rr.random() < .5 else AMBER)
            text(img, "어느 게 원래 점?", 1640, 340, 32, WHITE, kn)


def g_blocks(img, p, b, D):
    side(img, p, [(at("256칸", 0), "같은 크기 블록을 이어 붙여 짓는다", "블록 하나 = 256칸"),
                  (at("아주", 1, b[1] + 1), "새 공격은 '거대한 블록'에서만 빠르다", ""),
                  (at("거대한", 1), "지금 쓰는 크기에선 오히려 더 느리다", "")])
    if p < b[1] - .2:
        t0 = at("256칸", 0); t_more = at("더", 0, t0 + 4)
        if p < t0 - .3:
            k = ap(p, .2, .6) * (1 - ap(p, t0 - .9, .6))
            blend(img, k, lambda o: lock(o, 960, 480, 260, TEAL, pattern=True))
            text(img, "새 공격으로 왜 못 열까?", 960, 720, 40, WHITE, k * ap(p, .8))
            return
        for r, (name, k_) in enumerate((("가벼운 단계", 2), ("중간 단계", 3), ("단단한 단계", 4))):
            y = 360 + r * 170; ts = t0 if r == 0 else t_more + (r - 1) * .9
            text(img, name, 360, y + 50, 32, TEAL, ap(p, ts), anchor="r")
            for bk in range(k_):
                kk = ap(p, ts + .2 + bk * .25, .4); x0 = 420 + bk * 330
                blend(img, kk, lambda o, x0=x0, y=y: (rrect(o, x0, y, x0 + 300, y + 100, 10, (90, 80, 40)), rrect(o, x0, y, x0 + 300, y + 100, 10, TEAL, 3),
                                                      [line(o, (x0 + 300 * c / 16, y + 8), (x0 + 300 * c / 16, y + 92), (150, 160, 60), 1) for c in range(1, 16)]))
            text(img, f"블록 {k_}개", 420 + k_ * 330 + 30, y + 50, 30, GREY, ap(p, ts + .6), anchor="l")
        return
    q = p - b[1]
    tmp = BGI.copy()
    graph(tmp, ap(q, .1, 1.6) if q < 6 else 1.0, fixed=q > at("256칸으로", 1, b[1] + 6) - b[1])
    sm = cv2.resize(tmp[60:900], None, fx=.84, fy=.84, interpolation=cv2.INTER_AREA)
    y0, x0 = 250, 250; hh, ww = sm.shape[:2]; ww = min(ww, W - x0); hh = min(hh, H - y0)
    img[y0:y0 + hh, x0:x0 + ww] = sm[:hh, :ww]


def g_scale(img, p, b, D):
    side(img, p, [(at("840", 0), "한 걸음에 필요한 재료: 2를 840번 곱한 수", ""),
                  (at("266", 1), "우주의 원자: 2를 266번 곱한 수", ""),
                  (at("첫걸음", 1), "우주를 다 써도 첫걸음도 못 뗀다", "")])
    def dots(n, cols, x0, y0, sp, col, t0, dd):
        m = int(n * ap(p, t0, dd))
        for i in range(m): circle(img, (x0 + (i % cols) * sp, y0 + (i // cols) * sp), sp * .32, col)
    t8 = at("840", 0); tc = at("복사", 0)
    if p < tc:   # 첫머리: '한 걸음' 화살표 하나
        blend(img, ap(p, .3, .6), lambda o: arrow(o, (760, 560), (1160, 560), AMBER, 8))
        text(img, "계산 한 걸음", 960, 500, 36, AMBER, ap(p, .5))
    dots(840, 60, 280, 330, 18, AMBER, tc, max(1.0, t8 - tc + 1))
    text(img, "필요한 재료: 2를 840번 곱한 수", 280, 290, 32, AMBER, ap(p, t8 - .5), anchor="l")
    text(img, "점 하나 = 두 배", 1640, 290, 28, GREY, ap(p, t8 + 1))
    if p >= b[1] - .2:
        t2 = at("266", 1)
        dots(266, 38, 280, 640, 18, OLD, t2 - .3, 2.0)
        text(img, "우주 전체의 원자: 2를 266번 곱한 수", 280, 600, 32, OLD, ap(p, t2 - .3), anchor="l")


def g_mosca(img, p, b, D):
    BX, BY, xw, yw, zw = 300, 420, 620, 520, 900
    side(img, p, [(at("비밀이어야", 0, 1), "얼마나 오래 비밀이어야 하나 + 바꾸는 시간", ""),
                  (at("길면", 1), "이 합이 남은 시간보다 길면 이미 늦다", ""),
                  (at("모스카", 1), "이 합이 남은 시간보다 길면 이미 늦다", "정리한 사람: 암호학자 미셸 모스카"),
                  (at("장담", 2), "AI: 남은 시간을 아무도 장담 못 한다", "")])
    t_sec = at("비밀이어야", 0, 1)
    if p < t_sec - .3:   # 첫머리: 옛 자물쇠 + '왜 지금 급할까?'
        k = ap(p, .2, .6) * (1 - ap(p, t_sec - .9, .6))
        blend(img, k, lambda o: lock(o, 960, 480, 240, OLD))
        text(img, "옛 자물쇠는 왜 지금 급할까?", 960, 700, 40, WHITE, k * ap(p, .8))
        return
    kx = ap(p, t_sec - .2, 1.0); ky = ap(p, at("더합니다", 0), 1.0)
    cv2.rectangle(img, (BX, BY), (int(BX + xw * kx), BY + 90), AMBER, -1)
    text(img, "비밀로 둘 기간", BX + xw / 2, BY - 40, 30, AMBER, kx)
    text(img, "예: 의료 기록·나라 기밀 = 수십 년", BX, BY + 130, 28, GREY, ap(p, at("의료", 0)), anchor="l")
    if ky > 0:
        cv2.rectangle(img, (BX + xw, BY), (int(BX + xw + yw * ky), BY + 90), TEAL, -1)
        text(img, "+ 다 바꾸는 시간", BX + xw + yw / 2, BY - 40, 30, TEAL, ky)
    if p >= b[1] - .2:
        tz = at("남은", 1)
        kz = ap(p, tz - .2, 1.0)
        zz = zw + (math.sin(p * 3.1) * 140 + math.sin(p * 7.3) * 60) * ap(p, at("장담", 2, b[2] + 1), 1) if p >= b[2] else zw
        cv2.rectangle(img, (BX, BY + 200), (int(BX + zz * kz), BY + 290), OLD, -1)
        text(img, "양자컴퓨터가 나올 때까지 남은 시간", BX + 20, BY + 330, 30, OLD, kz, anchor="l")
        if p >= b[2]: text(img, "?", BX + zz + 40, BY + 245, 60, RED, ap(p, at("장담", 2, b[2] + 1)))
        kr = ap(p, at("늦은", 1), .5)
        if kr > 0:
            blend(img, kr * (.55 + .25 * math.sin(p * 5)), lambda o: cv2.rectangle(o, (int(BX + zz), BY - 6), (BX + xw + yw, BY + 96), RED, -1))
            text(img, "이미 늦음", BX + (zz + xw + yw) / 2, BY + 45, 38, WHITE, kr)


def g_hybrid(img, p, b, D):
    side(img, p, [(at("두", 0, 1), "문에 자물쇠 두 개 — 둘 다 뚫려야 열린다", ""),
                  (at("하이브리드", 0), "옛 방식 + 새 방식을 함께 건다", "이 방식의 이름: 하이브리드"),
                  (b[1] + .3, "이미 기본으로 켜져 있다", "")])
    if p < b[1] - .2:
        rrect(img, 760, 200, 1160, 840, 14, (60, 46, 34)); rrect(img, 760, 200, 1160, 840, 14, GREY, 3)
        tw, tc = at("약점", 0), at("뚫려도", 0)
        c2 = ap(p, tw, 1.0) * (1 - ap(p, tc - .4, .5)); c1 = ap(p, tc, 1.0)
        lock(img, 960, 350, 180, OLD, crack=c1, glow=c2 > .5); text(img, "옛 자물쇠", 1210, 350, 34, OLD, anchor="l")
        lock(img, 960, 630, 180, TEAL, pattern=True, crack=c2, glow=c1 > .5)
        text(img, "새 자물쇠", 1210, 630, 34, TEAL, anchor="l")
        if c2 > .5: text(img, "막음 →", 740, 350, 32, GREEN, ap(p, tw + .6), anchor="r")
        if c1 > .5: text(img, "버팀 →", 740, 630, 32, GREEN, ap(p, tc + .6), anchor="r")
        return
    q = p - b[1]
    def br(o):
        rrect(o, 260, 260, 860, 700, 14, (235, 232, 226)); cv2.rectangle(o, (260, 290), (860, 330), (200, 196, 190), -1)
        for i in range(3): circle(o, (290 + i * 26, 285), 8, (120, 120, 200))
        rrect(o, 300, 360, 820, 400, 10, (210, 206, 200))
    def tm(o): rrect(o, 1060, 260, 1660, 700, 14, (20, 16, 12)); rrect(o, 1060, 260, 1660, 700, 14, GREY, 2)
    blend(img, ap(q, .2), br); blend(img, ap(q, at("서버", 1, b[1] + 3) - b[1] - .3), tm)
    text(img, "$ ssh 서버주소", 1100, 330, 30, GREEN, ap(q, at("서버", 1, b[1] + 3) - b[1]), wt=400, anchor="l")
    text(img, "크롬 같은 브라우저", 560, 760, 34, WHITE, ap(q, .2)); text(img, "서버 접속 프로그램 (OpenSSH)", 1360, 760, 34, WHITE, ap(q, at("서버", 1, b[1] + 3) - b[1]))
    for x, t0 in ((560, at("기본으로", 1, b[1] + 4) - b[1]), (1360, at("기본으로", 1, b[1] + 4) - b[1] + .3)):
        blend(img, ap(q, t0, .4), lambda o, x=x: (circle(o, (x, 510), 60, GREEN), line(o, (x - 26, 510), (x - 6, 534), BG, 10), line(o, (x - 6, 534), (x + 30, 488), BG, 10)))


G = {k[2:]: v for k, v in list(globals().items()) if k.startswith("g_") and callable(v)}

keys = [a for a in sys.argv[2:] if not a.startswith("--")] or list(TM)
for k in keys:
    info = TM[k]; name = k.replace("gfx3_", "").replace("gfx_", ""); D = info["dur"]; b = [x[0] for x in info["beats"]]
    WORDS[:] = info.get("words") or [[] for _ in b]; BEATS[:] = b; CUR[0] = k; SAYS[:] = info.get("says") or []
    if "--frames" in sys.argv:
        ck = PROJ / "04_assets/_chk"; ck.mkdir(parents=True, exist_ok=True)
        for tt in np.arange(1.0, D, 3.0):
            im = BGI.copy(); G[name](im, float(tt), b, D)
            cv2.imencode(".jpg", cv2.resize(im, (640, 360)))[1].tofile(str(ck / f"{k}_{tt:05.1f}.jpg"))
        continue
    out = FD / f"{k}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", str(out)]
    pp = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fr in range(int(math.ceil((D + .5) * 30))):
        im = BGI.copy(); G[name](im, fr / 30, b, D); pp.stdin.write(im.tobytes())
    pp.stdin.close(); pp.wait(); print("ok", k, round(D, 1))
if MISS: print('못 찾은 단어', sorted(MISS, key=str))
