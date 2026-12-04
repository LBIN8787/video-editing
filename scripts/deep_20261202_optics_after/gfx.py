"""광학 실적 뒤 편 — '보여야 이해되는' 설명 장면 6개 (템플릿 §2-2, 13 §5-1 · 2026-12-04 사용자: "직관적으로 비전공자도 이해 할 수 있도록").
그래픽이 내레이션의 동사를 그 순간에 하고(건네다·좁아지다·흐려지다·끊기다·몰리다·켜지다), 오른쪽 위 작은 카드가 쉬운 뜻 한 줄 + 작은 이름표.
python scripts/deep_20261202_optics_after/gfx.py <프로젝트> [gfx_키 ...] [--frames]
  → 04_assets/footage/gfx_*.mp4 (소리 없음 — 시장 엔진 footage 장면이 내레이션·자막을 얹음)
박자 시각: 02_script/gfx_timing.json (timing.py). 박자 안의 낱말 시각은 문장 속 글자 위치로 어림.
그리기 도구는 견본(scripts/pqc_20261203/explainer.py)의 앞부분을 그대로 씀(_draw_src.py).
"""
import json, math, sys, subprocess, pathlib
import numpy as np, cv2

HERE = pathlib.Path(__file__).parent
_src = (HERE / "_draw_src.py").read_text(encoding="utf-8")
_pre = _src[:_src.index("# ---------- 장면 ----------")]
_pre = _pre.replace("SPEC, VDIR, OUT = map(pathlib.Path, sys.argv[1:4])", "").replace(
    'ONLY = [float(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 and sys.argv[4] == "--frames" else None', "")
exec(_pre, globals())

PROJ = pathlib.Path(sys.argv[1])
TM = json.loads((PROJ / "02_script/gfx_timing.json").read_text(encoding="utf-8"))
SPEC = json.loads((PROJ / "02_script/hybrid.json").read_text(encoding="utf-8"))
SAY = {s["clip"]["src"]: [b["say"] for b in s["beats"]] for s in SPEC["scenes"] if s["type"] == "footage"}
FD = PROJ / "04_assets/footage"
BGI = np.full((H, W, 3), BG, np.uint8)
BGI = (BGI * (1 - .25 * np.linspace(0, 1, H)[:, None, None])).astype(np.uint8)
COPPER = (60, 125, 215)          # 구리 (BGR)
DIM = (70, 62, 56)
CAP_Y = 840
KEY = None                       # 지금 그리는 장면 키
BT = None                        # [[t0, d], ...]


def T(k, phrase, after=0.0):
    """박자 k 의 문장에서 phrase 가 시작하는 시각(초) — 글자 위치로 어림"""
    say = SAY[KEY][k]
    i = say.find(phrase)
    if i < 0:
        raise ValueError(f"{KEY} 박자 {k}: '{phrase}' 없음")
    t0, d = BT[k]
    return t0 + d * i / max(1, len(say)) + after


def corner(img, big, small, a):
    """오른쪽 위 작은 뜻 카드 — 쉬운 뜻 큰 글씨 + 용어·출처는 작은 이름표 (§2-2)"""
    if a <= .01:
        return
    def f(o):
        rrect(o, 1300, 120, 1870, 250, 14, (52, 40, 30)); rrect(o, 1300, 120, 1870, 250, 14, TEAL, 2)
    blend(img, a, f)
    text(img, big, 1585, 168, 34, WHITE, a)
    text(img, small, 1585, 218, 24, GREY, a, wt=400)


def cap(img, s, a, col=WHITE, sz=40):
    text(img, s, 960, CAP_Y, sz, col, a)


def flow(img, x0, x1, y, n, speed, p, col, r=7, spread=0.0, seed=0):
    """x0→x1 로 흘러가는 점들 (주고받는 데이터)"""
    L = x1 - x0
    for i in range(n):
        x = x0 + ((p * speed + i * L / n) % L)
        yy = y + spread * math.sin(i * 2.1 + seed)
        circle(img, (x, yy), r, col)


# ============================================================ ① 병목: 주고받는 길
def g_road(img, p, D):
    b = [x[0] for x in BT]
    if p < b[1] - .2:
        # GPU 8개가 서로 결과를 건넴
        xs = [520 + i * 290 for i in range(4)]
        ys = [330, 560]
        k_in = ap(p, .2, .8)
        for j, y in enumerate(ys):
            for i, x in enumerate(xs):
                blend(img, k_in, lambda o, x=x, y=y: chip(o, x, y, 120, TEAL, glow=.4 + .4 * math.sin(p * 3 + x)))
        text(img, "GPU", xs[0] - 110, ys[0], 30, GREY, k_in)
        ka = ap(p, T(0, "각자 계산한"), .6)
        if ka > .01:
            for i in range(3):
                for y in ys:
                    flow(img, xs[i] + 70, xs[i + 1] - 70, y, 3, 160, p, AMBER, 7)
            for x in xs:
                for i in range(3):
                    yy = 400 + ((p * 120 + i * 30) % 90)
                    blend(img, ka, lambda o, x=x, yy=yy: circle(o, (x, yy), 7, AMBER))
            text(img, "계산 결과를 건네받아야 다음 계산", 960, 180, 36, WHITE, ka)
        k1 = ap(p, T(0, "1 대 1"), .8)
        if k1 > .01:
            def bar(o):
                rrect(o, 460, 690, 960, 760, 10, TEAL); rrect(o, 960, 690, 1460, 760, 10, AMBER)
            blend(img, k1, bar)
            text(img, "계산하는 시간", 710, 725, 34, BG, k1); text(img, "주고받는 시간", 1210, 725, 34, BG, k1)
            text(img, "≈ 1 : 1", 1560, 725, 40, WHITE, k1, anchor="l")
        corner(img, "주고받는 시간 ≈ 계산하는 시간", "딥시크 V3 기술 보고서", ap(p, T(0, "1 대 1"), .6))
        return
    if p < b[2] - .2:
        q = p - b[1]
        k = ap(q, .2, .8)
        # 같은 눈금: 랙 안 길 180px, 랙 밖 길 10px (18 : 1)
        Y1, Y2, X0, X1 = 380, 630, 300, 1640
        def roads(o):
            cv2.rectangle(o, (X0, Y1 - 90), (X1, Y1 + 90), (70, 82, 40), -1)
            cv2.rectangle(o, (X0, Y2 - 5), (X1, Y2 + 5), (40, 90, 120), -1)
        blend(img, k, roads)
        if k > .5:
            for row in range(6):
                flow(img, X0 + 10, X1 - 10, Y1 - 75 + row * 30, 14, 420, p, TEAL, 8, seed=row)
            flow(img, X0 + 10, X1 - 10, Y2, 2, 420, p, AMBER, 5)
        text(img, "랙 안 길 — GPU 하나가 1초에 1.8 TB", X0, Y1 - 125, 36, TEAL, k, anchor="l")
        k2 = ap(p, T(1, "랙 밖으로"), .6)
        text(img, "랙 밖 길 — 0.1 TB", X0, Y2 - 45, 36, AMBER, k2, anchor="l")
        k3 = ap(p, T(1, "18분의 1"), .6)
        if k3 > .01:
            blend(img, k3, lambda o: (line(o, (X1 + 40, Y1 - 90), (X1 + 40, Y2 + 5), WHITE, 3)))
            text(img, "18분의 1", X1 + 60, (Y1 + Y2) / 2, 40, WHITE, k3, anchor="l")
        k4 = ap(p, T(1, "넓은 고속도로"), .6)
        text(img, "고속도로 → 시골길", 960, 700, 36, GREY, k4 * (1 - ap(p, T(1, "그래서 업계는"), .4)))
        k5 = ap(p, T(1, "건물이 흩어지면"), .6)
        if k5 > .01:
            def bld(o):
                for x in (760, 1160):
                    cv2.rectangle(o, (x - 60, 690), (x + 60, 780), (90, 80, 70), -1)
                    for i in range(3):
                        cv2.rectangle(o, (x - 45 + i * 35, 710), (x - 25 + i * 35, 730), (150, 170, 190), -1)
                dashed(o, (820, 740), (1100, 740), AMBER, 4)
            blend(img, k5, bld)
            text(img, "건물 사이 길", 960, 810, 30, AMBER, k5)
        corner(img, "랙 안 길 : 랙 밖 길 = 18 : 1", "GPU 하나가 1초에 주고받는 양", ap(q, .6))
        return
    q = p - b[2]
    a = ap(q, .1, .6)
    text(img, "그런데 왜 넓은 길은 랙 안에만 있을까?", 960, 380, 54, WHITE, a)
    blend(img, ap(q, 1.5, .6), lambda o: (line(o, (560, 560), (900, 560), COPPER, 14), line(o, (1020, 560), (1360, 560), TEAL, 6)))
    text(img, "구리선", 730, 610, 34, COPPER, ap(q, 1.5)); text(img, "빛 (광섬유)", 1190, 610, 34, TEAL, ap(q, 1.5))


# ============================================================ ② 구리: 그대로 보내지만 빠를수록 짧다
def wave(img, x0, x1, y, amp, freq, phase, col, decay=0.0, th=4, fade_to=None):
    pts = []
    for x in range(int(x0), int(x1), 4):
        d = (x - x0) / 100.0
        a = amp * math.exp(-decay * d)
        if fade_to and x > fade_to:
            break
        pts.append((x, y + a * math.sin(freq * (x - x0) / 40 - phase)))
    for i in range(len(pts) - 1):
        line(img, pts[i], pts[i + 1], col, th)


def g_copper(img, p, D):
    b = [x[0] for x in BT]
    if p < b[1] - .2:
        k = ap(p, .2, .8)
        def chips(o):
            chip(o, 300, 400, 150, TEAL); chip(o, 1620, 400, 150, TEAL)
            line(o, (380, 400), (1540, 400), COPPER, 12)
        blend(img, k, chips)
        text(img, "칩", 300, 510, 30, GREY, k); text(img, "칩", 1620, 510, 30, GREY, k)
        text(img, "구리선 = 전기 신호를 그대로", 960, 320, 34, COPPER, k)
        if k > .5:
            wave(img, 380, 1540, 400, 38, 2.2, p * 6, WHITE, th=3)
        kf = ap(p, T(0, "광섬유는 빛으로"), .6)
        if kf > .01:
            def fib(o):
                rrect(o, 380, 590, 520, 670, 10, (90, 80, 60)); rrect(o, 1400, 590, 1540, 670, 10, (90, 80, 60))
                line(o, (520, 630), (1400, 630), TEAL, 6)
            blend(img, kf, fib)
            text(img, "전기→빛", 450, 630, 26, WHITE, kf); text(img, "빛→전기", 1470, 630, 26, WHITE, kf)
            text(img, "광섬유는 양 끝에서 바꿔야 함", 960, 710, 30, TEAL, kf)
        for i, (ph, s) in enumerate((("따로 드는 전기", "전기 거의 안 씀"), ("고장 날 곳도", "고장 날 곳 적음"), ("값도", "값이 쌈"))):
            a = ap(p, T(0, ph), .5)
            x = 520 + i * 440
            blend(img, a, lambda o, x=x: (circle(o, (x - 120, 780), 22, GREEN), line(o, (x - 131, 780), (x - 122, 790), BG, 5), line(o, (x - 122, 790), (x - 106, 770), BG, 5)))
            text(img, s, x - 85, 780, 32, WHITE, a, anchor="l")
        corner(img, "구리 = 칩 신호를 바꾸지 않고 그대로", "그래서 싸고 · 전기 덜 먹고 · 덜 고장", ap(p, T(0, "그대로"), .6))
        return
    q = p - b[1]
    # 거리 자: 0 ~ 7m 는 넓게, 그 뒤는 줄임
    RX0, RY = 220, 700
    def mx(m):
        return RX0 + (m / 7.0) * 900 if m <= 7 else RX0 + 900 + min(1, (m - 7) / 300) * 560
    k = ap(q, .1, .6)
    def ruler(o):
        line(o, (RX0, RY), (mx(300), RY), GREY, 3)
        for m in (0, 1, 2, 7):
            line(o, (mx(m), RY - 12), (mx(m), RY + 12), GREY, 3)
        dashed(o, (mx(7) + 20, RY), (mx(300) - 20, RY), GREY, 3)
    blend(img, k, ruler)
    for m, s in ((0, "0"), (1, "1m"), (2, "2m"), (7, "7m")):
        text(img, s, mx(m), RY + 40, 28, GREY, k)
    text(img, "수백 m", mx(300), RY + 40, 28, GREY, k)
    t_fast = T(1, "두 배로")
    fast = ap(p, t_fast, 1.0)
    freq = 1.6 + 2.0 * fast
    decay = 0.10 + 0.85 * fast       # 100px 당 감쇠 — 느리면 7m 근처까지, 빠르면 1~2m 에서 사라짐
    end_m = 7 - 5.2 * fast           # 보이는 끝: 대략 7m → 1.8m
    text(img, "구리선", RX0 - 20, 330, 32, COPPER, k, anchor="r")
    line(img, (RX0, 330), (mx(7), 330), COPPER, 8) if k > .5 else None
    wave(img, RX0, mx(7), 330, 70, freq, p * 7, WHITE, decay=decay, th=3)
    text(img, "빠르게 보낼수록 → 금방 흐려짐", 960, 200, 36, WHITE, ap(p, T(1, "흐려집니다") - 1.5, .6))
    k12 = ap(p, T(1, "1~2미터"), .6)
    if k12 > .01:
        blend(img, k12, lambda o: (cv2.rectangle(o, (int(mx(1)), 410), (int(mx(2)), 450), COPPER, -1)))
        text(img, "그냥 구리선: 1~2m", mx(1.5), 480, 30, COPPER, k12)
    k7 = ap(p, T(1, "7미터"), .6)
    if k7 > .01:
        blend(img, k7, lambda o: (cv2.rectangle(o, (int(mx(2)), 520), (int(mx(7)), 560), (40, 90, 160), -1)))
        text(img, "신호를 다시 세우는 칩을 단 구리: 7m", mx(4.5), 585, 28, (120, 170, 230), k7)
    kl = ap(p, T(1, "빛은 광섬유"), .6)
    if kl > .01:
        blend(img, kl, lambda o: line(o, (RX0, 640), (mx(300), 640), TEAL, 6))
        wave(img, RX0, mx(300) * kl + RX0 * (1 - kl), 640, 18, 2.4, p * 7, TEAL, th=2)
        text(img, "빛: 수백 m 가도 거의 안 흐려짐", mx(150), 600, 28, TEAL, kl)
    corner(img, "빠르게 보낼수록 구리는 짧아진다", "지금 가장 빠른 연결 기준 1~2m", ap(q, .8))


# ============================================================ ③ 신뢰성: 하나 끊기면 전체가 멈춘다
GRID = [(560 + c * 160, 290 + r * 130) for r in range(4) for c in range(6)]
EDGES = [(i, i + 1) for i in range(24) if (i % 6) != 5] + [(i, i + 6) for i in range(18)]
BROKEN = (8, 9)


def g_flap(img, p, D):
    b = [x[0] for x in BT]
    if p < b[1] - .2:
        tb = T(0, "연결 하나만")
        brk = ap(p, tb, .3)
        stop = ap(p, tb + 1.2, .8)
        for (i, j) in EDGES:
            col = RED if (i, j) == BROKEN and brk > .5 else (TEAL if stop < .5 else DIM)
            if (i, j) == BROKEN and brk > .5 and int(p * 4) % 2:
                continue
            line(img, GRID[i], GRID[j], col, 8 if (i, j) == BROKEN else 5)
        for (x, y) in GRID:
            chip(img, x, y, 44, TEAL if stop < .5 else DIM, glow=.2 if stop < .5 else 0)
        if stop > .3:
            text(img, "전체 멈춤", 960, 210, 48, RED, stop)
        k4 = ap(p, T(0, "419번"), .6)
        text(img, "54일 학습 · 예상 못 한 중단 419번 (메타)", 960, 790, 34, WHITE, k4 * (1 - ap(p, tb - .3, .3)))
        corner(img, "연결 하나 끊기면 → 전체가 멈출 수 있음", "그래서 '안 끊기는 것'이 중요", ap(p, tb, .6))
        return
    if p < b[2] - .2:
        q = p - b[1]
        k = ap(q, .2, .8)
        base = 640
        for i, (lab, col, x) in enumerate((("구리 연결", COPPER, 760), ("빛 연결", TEAL, 1160))):
            h = 80 + 300 * ap(q, .6 + i * .3, 3.0)
            blend(img, k, lambda o, x=x, h=h, col=col: cv2.rectangle(o, (x - 90, int(base - h)), (x + 90, base), col, -1))
            text(img, lab, x, base + 40, 34, col, k)
            blend(img, ap(q, 2, .5), lambda o, x=x, h=h: arrow(o, (x, base - h - 20), (x, base - h - 90), WHITE, 4))
        text(img, "구리도 빛도 같이 큼", 960, 200, 44, WHITE, ap(q, 1))
        corner(img, "구리 회사와 빛 회사가 같이 큼", "앰페놀 데이터센터 쪽 매출 +117%", ap(p, T(1, "117%"), .6))
        return
    q = p - b[2]
    for (i, j) in EDGES:
        line(img, GRID[i], GRID[j], TEAL, 5)
    for (x, y) in GRID:
        chip(img, x, y, 44, TEAL, glow=.2)
    text(img, "빠른 것보다 안 끊기는 것", 960, 200, 46, WHITE, ap(q, .5))


# ============================================================ ④ 쏠림: 원 하나가 반으로
def donut(img, cx, cy, r, frac, col, a, k):
    if a <= .01:
        return
    def f(o):
        cv2.circle(o, (cx, cy), r, DIM, 60, cv2.LINE_AA)
        cv2.ellipse(o, (cx, cy), (r, r), -90, 0, 360 * frac * k, col, 60, cv2.LINE_AA)
    blend(img, a, f)


def g_share(img, p, D):
    a1 = ap(p, T(0, "크리도는"), .5)
    donut(img, 620, 540, 190, .50, RED, a1, ap(p, T(0, "약 절반"), 1.0))
    text(img, "크리도", 620, 290, 40, WHITE, a1)
    text(img, "고객 한 곳", 620, 520, 36, RED, ap(p, T(0, "약 절반"), .6)); text(img, "약 50%", 620, 570, 44, WHITE, ap(p, T(0, "약 절반"), .6))
    a2 = ap(p, T(0, "시에나는"), .5)
    donut(img, 1300, 540, 190, .417, AMBER, a2, ap(p, T(0, "41.7%"), 1.0))
    text(img, "시에나", 1300, 290, 40, WHITE, a2)
    text(img, "고객 두 곳", 1300, 520, 36, AMBER, ap(p, T(0, "41.7%"), .6)); text(img, "41.7%", 1300, 570, 44, WHITE, ap(p, T(0, "41.7%"), .6))
    cap(img, "매출은 대형 클라우드 몇 곳의 내년 지출로 정해짐", ap(p, T(0, "이 업종의"), .6))
    corner(img, "매출이 고객 몇 곳에 몰림", "크리도 2분기 · 시에나 2025 회계연도", ap(p, T(0, "약 절반"), .6))


# ============================================================ ⑤ 전체는 덜 커져도, 연결 몫이 커지면
def g_slice(img, p, D):
    b = [x[0] for x in BT]
    if p < b[1] - .2:
        k = ap(p, .2, .6)
        text(img, "대형 클라우드 투자 증가율 (2028년)", 900, 200, 36, WHITE, k)
        for i, (lab, lo, hi, col, ph) in enumerate((("마벨의 가정", 15, 20, TEAL, "마벨의 장기"), ("골드만삭스 해먼드", 12, 12, AMBER, "12% 안팎"))):
            x = 740 + i * 440
            a = ap(p, T(0, "골드만삭스") if i else .5, .6)
            h = 18 * hi
            blend(img, a, lambda o, x=x, h=h, col=col: cv2.rectangle(o, (x - 80, int(640 - h)), (x + 80, 640), col, -1))
            text(img, f"{lo}~{hi}%" if lo != hi else f"{hi}% 안팎", x, 640 - h - 40, 38, WHITE, a)
            text(img, lab, x, 690, 32, col, a)
        cap(img, "방향은 같다: 증가율은 내려온다", ap(p, T(0, "방향은 같습니다"), .6))
        return
    q = p - b[1]
    base, xs = 700, (640, 960, 1280)
    tot = (330, 360, 385)          # 전체: 덜 커짐 (예시)
    sl = (0.12, 0.17, 0.23)        # 연결 몫: 커짐 (예시)
    grow = ap(p, T(1, "연결에 쓰는 몫"), 2.0)
    for i, x in enumerate(xs):
        a = ap(q, .2 + i * .4, .5)
        h = tot[i]
        s = sl[0] + (sl[i] - sl[0]) * grow
        blend(img, a, lambda o, x=x, h=h, s=s: (cv2.rectangle(o, (x - 90, base - h), (x + 90, base), (95, 85, 75), -1),
                                                    cv2.rectangle(o, (x - 90, int(base - h * s)), (x + 90, base), AMBER, -1)))
    text(img, "투자 전체", 1420, base - 330, 32, GREY, ap(q, 1), anchor="l")
    text(img, "그중 연결에 쓰는 몫", 1420, base - 50, 32, AMBER, ap(q, 1.4), anchor="l")
    text(img, "전체는 덜 커져도", 960, 200, 40, WHITE, ap(q, .8))
    text(img, "연결 몫이 커지면 → 연결 회사 매출은 계속 클 수 있음", 960, 790, 34, AMBER, ap(p, T(1, "연결에 쓰는 몫"), .6))
    text(img, "개념 그림 · 크기와 몫은 예시", 1500, 740, 24, GREY, ap(q, 1), wt=400)
    corner(img, "질문: 투자 안에서 연결의 몫이 커지나", "증가율이 꺾여도 갈리는 곳", ap(p, T(1, "그 몫이"), .6))


# ============================================================ ⑥ 2000년: 깔아 둔 광섬유 대부분이 꺼져 있었다
def g_fiber(img, p, D):
    b = [x[0] for x in BT]
    if p < b[1] - .2:
        k = ap(p, .2, .8)
        lit = ap(p, T(0, "5% 안팎"), .8)
        LIT = {7, 23, 41, 66, 88}
        for i in range(100):
            x, y = 660 + (i % 10) * 66, 260 + (i // 10) * 50
            on = i in LIT and lit > .5
            blend(img, k, lambda o, x=x, y=y, on=on: circle(o, (x, y), 15 if on else 11, AMBER if on else DIM))
            if on:
                blend(img, lit * .35, lambda o, x=x, y=y: circle(o, (x, y), 30, AMBER))
        text(img, "광섬유 100가닥", 560, 480, 30, GREY, k, anchor="r")
        text(img, "2000년: 먼저 깔아 둔 광섬유", 960, 190, 40, WHITE, k)
        text(img, "100가닥 중 불이 켜진 것 약 5가닥 (2001년 보도)", 960, 800, 34, AMBER, lit)
        corner(img, "먼저 깔고, 대부분 놀았다", "2001년 켜진 광섬유 약 5% · 보도", lit)
        return
    q = p - b[1]
    k = ap(q, .2, .8)
    text(img, "지금: 설치하는 GPU 에 맞춰 연결을 삼", 960, 190, 38, WHITE, k)
    for i in range(8):
        x = 420 + i * 155
        a = ap(q, .4 + i * .15, .4)
        blend(img, a, lambda o, x=x: (cv2.rectangle(o, (x - 45, 300), (x + 45, 560), (95, 85, 75), -1)))
        for j in range(4):
            blend(img, a, lambda o, x=x, j=j: chip(o, x, 330 + j * 62, 40, TEAL, glow=.3))
        if i < 7:
            blend(img, a, lambda o, x=x: line(o, (x + 45, 430), (x + 110, 430), TEAL, 5))
    kr = ap(p, T(1, "위험의 자리가"), .6)
    text(img, "위험의 자리: 놀고 있는 광섬유 → 몇 안 되는 고객의 투자 결정", 960, 680, 36, AMBER, kr)
    text(img, "가설 (이 채널의 해석)", 960, 730, 26, GREY, kr, wt=400)
    corner(img, "지금 위험은 '몇 곳의 결정'", "2000년과 다른 점", kr)


G = {k[2:]: v for k, v in list(globals().items()) if k.startswith("g_") and callable(v)}

keys = [a for a in sys.argv[2:] if not a.startswith("--")] or list(TM)
for k in keys:
    info = TM[k]
    KEY, BT = k, info["beats"]
    name = k.replace("gfx_", "")
    D = info["dur"]
    ats = [float(x) for a_ in sys.argv if a_.startswith("--at=") for x in a_[5:].split(",")]
    if ats:   # 정해진 시각의 프레임만 (확인용)
        for tt in ats:
            im = BGI.copy(); G[name](im, tt, D)
            cv2.imencode(".jpg", cv2.resize(im, (960, 540)))[1].tofile(str(PROJ / "04_assets" / f"_at_{k}_{tt:05.1f}.jpg"))
        continue
    if "--frames" in sys.argv:
        b = [x[0] for x in BT]
        for i, tt in enumerate([b[j] + (b[j + 1] - b[j]) * f if j + 1 < len(b) else b[j] + (D - b[j]) * f for j in range(len(b)) for f in (.35, .85)]):
            im = BGI.copy(); G[name](im, tt, D)
            cv2.imencode(".jpg", cv2.resize(im, (640, 360)))[1].tofile(str(PROJ / "04_assets" / f"_chk_{k}_{i}.jpg"))
        print("frames", k)
        continue
    out = FD / f"{k}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", str(out)]
    pp = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fr in range(int(math.ceil((D + .5) * 30))):
        im = BGI.copy(); G[name](im, fr / 30, D); pp.stdin.write(im.tobytes())
    pp.stdin.close(); pp.wait(); print("ok", k, round(D, 1))
