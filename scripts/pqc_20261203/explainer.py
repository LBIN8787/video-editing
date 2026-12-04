"""설명 판 렌더러 — 모션그래픽만으로 '자물쇠 · 격자 · 그래프 · 타임라인'이 문장을 연기한다.
python explainer.py <explainer.json> <voice_dir> <out.mp4> [--frames t1,t2,...]
"""
import json, math, sys, subprocess, pathlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
SPEC, VDIR, OUT = map(pathlib.Path, sys.argv[1:4])
ONLY = [float(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 and sys.argv[4] == "--frames" else None
FONT = "C:/Windows/Fonts/NotoSansKR-VF.ttf"
BG = (26, 18, 12)
TEAL, AMBER, RED, WHITE, GREY, OLD, GREEN = (191, 212, 45), (36, 191, 251), (80, 80, 239), (238, 238, 238), (150, 140, 128), (184, 163, 148), (120, 200, 90)
rng = np.random.default_rng(3)

# ---------- 도구 ----------
_fc, _tc = {}, {}
def font(sz, wt):
    k = (sz, wt)
    if k not in _fc:
        f = ImageFont.truetype(FONT, sz); f.set_variation_by_axes([wt]); _fc[k] = f
    return _fc[k]

def tlayer(s, sz, col, wt=700):
    k = (s, sz, col, wt)
    if k not in _tc:
        f = font(sz, wt); bb = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((0, 0), s, font=f)
        im = Image.new("RGBA", (bb[2] - bb[0] + 12, bb[3] - bb[1] + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((6 - bb[0] + 2, 6 - bb[1] + 2), s, font=f, fill=(0, 0, 0, 150)); d.text((6 - bb[0], 6 - bb[1]), s, font=f, fill=(col[2], col[1], col[0], 255))
        a = np.array(im).astype(np.float32); _tc[k] = (a[..., 2::-1], a[..., 3:4] / 255)
    return _tc[k]

def text(img, s, x, y, sz=40, col=WHITE, a=1.0, wt=700, anchor="m"):
    if a <= 0.01 or not s: return
    rgb, al = tlayer(s, sz, col, wt); h, w = al.shape[:2]
    x0 = int(x - w / 2) if anchor == "m" else int(x) if anchor == "l" else int(x - w)
    y0 = int(y - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb: return
    rr, aa = rgb[ya - y0:yb - y0, xa - x0:xb - x0], al[ya - y0:yb - y0, xa - x0:xb - x0] * a
    roi = img[ya:yb, xa:xb].astype(np.float32); img[ya:yb, xa:xb] = (roi * (1 - aa) + rr * aa).astype(np.uint8)

def ease(x):
    x = min(max(x, 0.0), 1.0); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2

def ap(p, t0, d=0.6): return ease((p - t0) / d)

def blend(img, a, fn):
    if a <= 0.01: return
    if a >= .99: fn(img); return
    ov = img.copy(); fn(ov); cv2.addWeighted(ov, a, img, 1 - a, 0, img)

S16 = 16
def P(x, y): return (int(x * S16), int(y * S16))
def line(img, a, b, col, th=3): cv2.line(img, P(*a), P(*b), col, th, cv2.LINE_AA, 4)
def circle(img, c, r, col, th=-1): cv2.circle(img, P(*c), int(r * S16), col, th, cv2.LINE_AA, 4)

def rrect(img, x0, y0, x1, y1, r, col, th=-1):
    if th < 0:
        cv2.rectangle(img, (int(x0 + r), int(y0)), (int(x1 - r), int(y1)), col, -1, cv2.LINE_AA)
        cv2.rectangle(img, (int(x0), int(y0 + r)), (int(x1), int(y1 - r)), col, -1, cv2.LINE_AA)
        for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)): circle(img, (cx, cy), r, col)
    else:
        for a, b in (((x0 + r, y0), (x1 - r, y0)), ((x0 + r, y1), (x1 - r, y1)), ((x0, y0 + r), (x0, y1 - r)), ((x1, y0 + r), (x1, y1 - r))): line(img, a, b, col, th)
        for (cx, cy), st in (((x0 + r, y0 + r), 180), ((x1 - r, y0 + r), 270), ((x0 + r, y1 - r), 90), ((x1 - r, y1 - r), 0)):
            cv2.ellipse(img, P(cx, cy), (int(r * S16), int(r * S16)), 0, st, st + 90, col, th, cv2.LINE_AA, 4)

def arrow(img, a, b, col, th=4, k=0.25):
    cv2.arrowedLine(img, P(*a), P(*b), col, th, cv2.LINE_AA, 4, k * 60 / max(1, math.dist(a, b)))

def dashed(img, a, b, col, th=3, seg=16):
    n = int(math.dist(a, b) / seg)
    for i in range(0, n, 2):
        t0, t1 = i / n, min(1, (i + 1) / n)
        line(img, (a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0), (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1), col, th)

def lock(img, cx, cy, s, col, open_=0.0, crack=0.0, pattern=False, glow=False):
    bw, bh = s, s * .78
    x0, y0 = cx - bw / 2, cy - bh / 2 + s * .18
    lift = open_ * s * .28
    # 고리
    cv2.ellipse(img, P(cx, y0 - lift), (int(s * .3 * S16), int(s * .34 * S16)), 0, 180, 360, col, int(s * .09), cv2.LINE_AA, 4)
    line(img, (cx - s * .3, y0 - lift), (cx - s * .3, y0 + 4 - lift * (1 - open_)), col, int(s * .09))
    line(img, (cx + s * .3, y0 - lift), (cx + s * .3, y0 + 4), col, int(s * .09))
    if glow:
        g = np.zeros_like(img); rrect(g, x0 - 10, y0 - 10, x0 + bw + 10, y0 + bh + 10, s * .14, col)
        img[:] = cv2.add(img, cv2.convertScaleAbs(cv2.GaussianBlur(g, (0, 0), 18), alpha=.6))
    rrect(img, x0, y0, x0 + bw, y0 + bh, s * .12, col)
    if pattern:
        for i in range(5):
            for j in range(4):
                circle(img, (x0 + bw * (.18 + i * .16) + j * 6, y0 + bh * (.2 + j * .2)), max(2, s * .02), BG)
    circle(img, (cx, y0 + bh * .42), s * .07, BG)
    cv2.rectangle(img, (int(cx - s * .025), int(y0 + bh * .42)), (int(cx + s * .025), int(y0 + bh * .7)), BG, -1)
    if crack > 0:
        pts = [(cx - bw * .05, y0)]
        for k in range(1, 7):
            pts.append((cx + (-1) ** k * bw * .09, y0 + bh * k / 6))
        n = max(2, int(len(pts) * crack))
        for a, b in zip(pts[:n - 1], pts[1:n]): line(img, a, b, RED, 6)

def key(img, x, y, s, col):
    circle(img, (x, y), s * .28, col, max(3, int(s * .09))); line(img, (x + s * .28, y), (x + s, y), col, max(3, int(s * .1)))
    line(img, (x + s * .8, y), (x + s * .8, y + s * .22), col, max(3, int(s * .09))); line(img, (x + s * .95, y), (x + s * .95, y + s * .18), col, max(3, int(s * .09)))

def packet(img, x, y, col, locked=True):
    rrect(img, x - 26, y - 17, x + 26, y + 17, 6, col)
    if locked: circle(img, (x, y), 5, BG)

def chip(img, cx, cy, s, col, glow=0.0):
    if glow > 0:
        g = np.zeros_like(img); rrect(g, cx - s, cy - s, cx + s, cy + s, 20, col)
        img[:] = cv2.add(img, cv2.convertScaleAbs(cv2.GaussianBlur(g, (0, 0), 25), alpha=.7 * glow))
    rrect(img, cx - s * .7, cy - s * .7, cx + s * .7, cy + s * .7, 16, col, 4)
    for i in range(-2, 3):
        line(img, (cx + i * s * .25, cy - s * .7), (cx + i * s * .25, cy - s), col, 4); line(img, (cx + i * s * .25, cy + s * .7), (cx + i * s * .25, cy + s), col, 4)
        line(img, (cx - s * .7, cy + i * s * .25), (cx - s, cy + i * s * .25), col, 4); line(img, (cx + s * .7, cy + i * s * .25), (cx + s, cy + i * s * .25), col, 4)
    for r in (.2, .38):
        cv2.ellipse(img, P(cx, cy), (int(s * r * S16), int(s * r * .45 * S16)), 30, 0, 360, col, 3, cv2.LINE_AA, 4)
    circle(img, (cx, cy), s * .07, col)

# ---------- 격자 ----------
B1, B2 = np.array([78., 18.]), np.array([30., 74.])
LC = np.array([960., 470.])
LP = np.array([LC + i * B1 + j * B2 for i in range(-14, 15) for j in range(-8, 9)])
LP = LP[(LP[:, 0] > 120) & (LP[:, 0] < 1800) & (LP[:, 1] > 110) & (LP[:, 1] < 840)]
P0 = LC + 2 * B1 + 1 * B2; TGT = P0 + np.array([24., -21.])

def lattice(img, p, appear_t=0.0, col=WHITE, a=1.0, basis=True):
    d = np.linalg.norm(LP - LC, axis=1)
    for q, dd in zip(LP, d):
        k = ap(p, appear_t + dd / 1400, .35) * a
        if k > .02: circle(img, q, 4.5, tuple(int(c * k + BG[i] * (1 - k)) for i, c in enumerate(col)))
    if basis:
        k = ap(p, appear_t + .8, .5)
        if k > .02:
            arrow(img, tuple(LC), tuple(LC + B1 * k), AMBER, 5); arrow(img, tuple(LC), tuple(LC + B2 * k), AMBER, 5)

# ---------- 그래프 (블록 크기 vs 공격 비용) ----------
GX0, GY0, GX1, GY1 = 360, 820, 1560, 170
def known(x): return .04 + .92 * x ** 2.3
def new(x): return .34 + .32 * x
def gpt(x, y): return (GX0 + (GX1 - GX0) * x, GY0 - (GY0 - GY1) * y)
def graph(img, p, draw_k=1.0, fixed=False):
    arrow(img, (GX0, GY0), (GX1 + 40, GY0), GREY, 3); arrow(img, (GX0, GY0), (GX0, GY1 - 40), GREY, 3)
    text(img, "블록 하나의 크기 →", GX1 - 120, GY0 + 40, 30, GREY)
    text(img, "공격에 드는 계산 (위로 갈수록 어려움)", GX0 + 20, GY1 - 70, 30, GREY, anchor="l")
    xs = np.linspace(0, 1, 120)
    for f, col, lab, ly in ((known, OLD, "기존 공격", known(1) - .03), (new, AMBER, "새 양자 알고리즘", new(1) + .05)):
        n = int(len(xs) * draw_k)
        for a, b in zip(xs[:n - 1], xs[1:n]): line(img, gpt(a, f(a)), gpt(b, f(b)), col, 5)
        if draw_k > .95: text(img, lab, *gpt(1.02, ly), 30, col, anchor="l")
    xc = .79
    if draw_k > .95 and not fixed:
        k = ap(p, 1.4)
        blend(img, k * .9, lambda o: cv2.rectangle(o, tuple(int(v) for v in gpt(xc, 1.02)), tuple(int(v) for v in gpt(1, 0)), (60, 50, 30), -1))
        text(img, "이론상 더 빠른 구간", *gpt(.895, .98), 30, AMBER, k)
    if fixed:
        xf = .16
        dashed(img, gpt(xf, 0), gpt(xf, 1.02), TEAL, 4)
        text(img, "표준의 블록 = 256칸", gpt(xf, 0)[0] + 24, gpt(xf, .66)[1], 34, TEAL, anchor="l")
        k = ap(p, 1.2)
        circle(img, gpt(xf, new(xf)), 10, AMBER); circle(img, gpt(xf, known(xf)), 10, OLD)
        text(img, "여기서는 새 방법이 더 비쌈", gpt(xf, 0)[0] + 24, gpt(xf, .56)[1], 34, WHITE, k, anchor="l")
        k2 = ap(p, 2.6)
        blend(img, k2 * .6, lambda o: cv2.rectangle(o, tuple(int(v) for v in gpt(xc, 1.02)), tuple(int(v) for v in gpt(1, 0)), (60, 50, 30), -1))
        text(img, "이론의 영역", *gpt(.895, .98), 30, AMBER, k2)

# ---------- 장면 ----------
def sc_lock_intro(img, p, D):
    k = ap(p, 0, .7)
    for i in range(12):
        x = 160 + ((p * 260 + i * 120) % 660)
        y = 470 + 90 * math.sin(i * 1.7)
        if x < 790: packet(img, x, y, WHITE, locked=False)
    for i in range(12):
        x = 1130 + ((p * 260 + i * 120) % 640)
        y = 470 + 90 * math.sin(i * 2.3)
        packet(img, x, y, TEAL)
    blend(img, k, lambda o: lock(o, 960, 450, 260 * (.8 + .2 * k), TEAL, glow=True))
    text(img, "보내는 내용", 420, 690, 34, GREY, ap(p, .6)); text(img, "잠긴 내용", 1460, 690, 34, TEAL, ap(p, .9))

def sc_lock_keys(img, p, D):
    close = ap(p, .6, .8); op = ap(p, D * .42, .8)
    lock(img, 960, 420, 260, TEAL, open_=1 - close + op)
    kx = 380 + 260 * ap(p, .1, .7)
    key(img, kx, 420, 150, AMBER); text(img, "공개 열쇠: 누구나 잠금", 520, 560, 34, AMBER, ap(p, .3))
    k2 = ap(p, D * .3, .6)
    blend(img, k2, lambda o: key(o, 1400 - 200 * ap(p, D * .33, .7), 420, 150, TEAL))
    text(img, "개인 열쇠: 한 사람만 엶", 1420, 560, 34, TEAL, k2)
    text(img, "비밀 = 거꾸로 풀기 아주 어려운 수학 문제 하나", 960, 760, 44, WHITE, ap(p, D * .62))

def sc_rsa(img, p, D):
    text(img, "61 × 53", 560, 360, 84, WHITE, ap(p, .2))
    k = ap(p, .9, .5)
    blend(img, k, lambda o: arrow(o, (760, 340), (1130, 340), GREEN, 6))
    text(img, "곱하기: 쉬움", 945, 290, 32, GREEN, k)
    text(img, "3,233", 1340, 360, 84, WHITE, ap(p, 1.3))
    k2 = ap(p, D * .38, .5)
    blend(img, k2, lambda o: dashed(o, (1130, 420), (760, 420), RED, 5))
    text(img, "거꾸로 쪼개기: 어려움", 945, 470, 32, RED, k2)
    k3 = ap(p, D * .62)
    if k3 > 0:
        digits = "".join(str(int(d)) for d in np.random.default_rng(int(p * 4)).integers(0, 10, 160))
        text(img, digits[:80], 960, 640, 30, GREY, k3, wt=400); text(img, digits[80:], 960, 685, 30, GREY, k3, wt=400)
        text(img, "실제 RSA 의 수 = 617자리", 960, 780, 42, WHITE, k3)

def sc_shor(img, p, D):
    g = ap(p, .2)
    chip(img, 960, 200, 90, AMBER, glow=g)
    text(img, "큰 양자컴퓨터 + 쇼어 알고리즘", 960, 360, 36, AMBER, g)
    for x, lab, t0 in ((620, "RSA", .9), (1300, "타원곡선 암호", D * .58)):
        b = ap(p, t0, .5)
        if b > 0: blend(img, b, lambda o, x=x: line(o, (960, 395), (x, 520), AMBER, 4))
        lock(img, x, 640, 210, OLD, crack=ap(p, t0 + .4, .8))
        text(img, lab, x, 830, 38, OLD)

def sc_harvest(img, p, D):
    line(img, (300, 820), (1620, 820), GREY, 3); arrow(img, (1500, 820), (1660, 820), GREY, 3)
    text(img, "오늘", 380, 865, 32, GREY); text(img, "풀 수 있는 날", 1520, 865, 32, RED, ap(p, D * .45))
    rrect(img, 280, 380, 560, 700, 18, GREY, 4); text(img, "모아 둔 암호문", 420, 345, 32, GREY)
    n = int(min(12, p * 3))
    for i in range(n):
        packet(img, 320 + (i % 4) * 66, 660 - (i // 4) * 54, TEAL)
    for i in range(3):
        x = 900 - ((p * 300 + i * 200) % 600)
        if x > 560: packet(img, x, 520 + i * 30, TEAL)
    k = ap(p, D * .5, 1.0)
    if k > 0:
        def f(o):
            rrect(o, 1380, 380, 1660, 700, 18, RED, 4)
            for i in range(12):
                packet(o, 1420 + (i % 4) * 66, 660 - (i // 4) * 54, WHITE, locked=False)
        blend(img, k, f); arrow(img, (600, 540), (1340, 540), RED, 4) if k > .5 else None
        text(img, "한꺼번에 열림", 1520, 345, 32, RED, k)

def sc_nist(img, p, D):
    for x in (420, 1500):
        blend(img, .45, lambda o, x=x: lock(o, x, 520, 170, OLD, crack=1))
    k = ap(p, .3, .8)
    blend(img, k, lambda o: lock(o, 960, 470, 300, TEAL, pattern=True, glow=True))
    text(img, "새 자물쇠: 격자 암호 ML-KEM", 960, 780, 48, TEAL, ap(p, .8))
    text(img, "2024년 미국 표준 (NIST FIPS 203)", 960, 850, 32, GREY, ap(p, 1.2))

def sc_lattice2d(img, p, D):
    lattice(img, p, 0.1)
    text(img, "격자: 규칙적으로 깔린 점", 960, 900 - 0, 38, WHITE, ap(p, .8))

def sc_cvp(img, p, D):
    lattice(img, 99, 0, basis=False, a=.55)
    k = ap(p, .4, .4)
    if k > 0:
        circle(img, tuple(TGT), 11, RED); text(img, "흔들어 놓은 점", TGT[0] + 150, TGT[1] - 150, 38, RED, k, anchor="l"); blend(img, k, lambda o: line(o, (TGT[0] + 145, TGT[1] - 135), (TGT[0] + 12, TGT[1] - 10), RED, 2))
    r = 120 * ap(p, 1.2, D * .4)
    if r > 2: circle(img, tuple(TGT), r, RED, 2)
    k2 = ap(p, D * .55, .5)
    if k2 > 0:
        blend(img, k2, lambda o: (line(o, tuple(TGT), tuple(P0), GREEN, 4), circle(o, tuple(P0), 12, GREEN)))
        text(img, "원래 점 = 가장 가까운 점", P0[0] - 150, P0[1] + 150, 38, GREEN, k2, anchor="r"); blend(img, k2, lambda o: line(o, (P0[0] - 145, P0[1] + 135), (P0[0] - 12, P0[1] + 10), GREEN, 2))

def sc_highdim(img, p, D):
    for m in range(6):
        th = p * .08 * (1 + m * .3) + m * .5
        R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
        pts = (LP - LC) @ R.T * (1 + m * .05) + LC
        col = tuple(int(c * .35 + BG[i] * .65) for i, c in enumerate((WHITE, TEAL, AMBER)[m % 3]))
        for q in pts[::2]:
            if 80 < q[0] < 1840 and 60 < q[1] < 880: circle(img, q, 3, col)
    n = int(2 + 766 * ap(p, .5, D * .55))
    rrect(img, 1360, 120, 1800, 270, 18, (40, 30, 22))
    text(img, f"{n}차원", 1580, 195, 72, AMBER)
    text(img, "가장 가까운 점 찾기 → 양자컴퓨터로도 매우 어렵다고 봄", 960, 920 - 20, 36, WHITE, ap(p, D * .6))

def sc_papers(img, p, D):
    for i in range(4):
        k = ap(p, .2 + i * .25, .5)
        blend(img, k, lambda o, i=i: (rrect(o, 340 + i * 46, 300 + i * 34, 640 + i * 46, 700 + i * 34, 10, (235, 232, 226)),
                                      [line(o, (380 + i * 46, 360 + i * 34 + r * 34), (600 + i * 46, 360 + i * 34 + r * 34), (170, 165, 160), 3) for r in range(9)]))
    text(img, "논문 4편 · 2026.11.30", 560, 850, 38, WHITE, ap(p, 1.4))
    text(img, "찾은 것: 앤트로픽의 미공개 AI 모델", 560, 905, 30, GREY, ap(p, 1.8))
    k = ap(p, D * .5, .7)
    blend(img, k, lambda o: (arrow(o, (820, 470), (1240, 470), AMBER, 6), lock(o, 1480, 450, 260, TEAL, pattern=True)))
    text(img, "격자를 공격하는 새 양자 알고리즘", 1330, 760, 34, AMBER, k)

def sc_curve(img, p, D): graph(img, p, ap(p, .1, 1.4))
def sc_curve_fixed(img, p, D): graph(img, p, 1.0, fixed=True)

def sc_blocks(img, p, D):
    text(img, "블록 하나 = 256칸 (크기 고정) · 단단하게 = 블록 수를 늘림", 960, 150, 38, WHITE, ap(p, .2))
    for r, (name, k_) in enumerate((("ML-KEM-512", 2), ("ML-KEM-768", 3), ("ML-KEM-1024", 4))):
        y = 330 + r * 190
        text(img, name, 330, y + 50, 36, TEAL, ap(p, .4 + r * .5), anchor="r")
        for b in range(k_):
            kk = ap(p, .5 + r * .5 + b * .15, .4)
            x0 = 400 + b * 330
            blend(img, kk, lambda o, x0=x0, y=y: (rrect(o, x0, y, x0 + 300, y + 100, 10, (90, 80, 40)), rrect(o, x0, y, x0 + 300, y + 100, 10, TEAL, 3),
                                                  [line(o, (x0 + 300 * c / 16, y + 8), (x0 + 300 * c / 16, y + 92), (150, 160, 60), 1) for c in range(1, 16)]))
        text(img, f"블록 {k_}개", 400 + k_ * 330 + 40, y + 50, 32, GREY, ap(p, .9 + r * .5), anchor="l")

def sc_scale(img, p, D):
    def grid_dots(n, cols, x0, y0, sp, col, t0):
        k = ap(p, t0, 1.6); m = int(n * k)
        for i in range(m): circle(img, (x0 + (i % cols) * sp, y0 + (i // cols) * sp), sp * .32, col)
    grid_dots(266, 38, 280, 200, 18, OLD, .3)
    text(img, "관측 가능한 우주의 원자 ≈ 2의 266제곱", 280, 160, 34, OLD, ap(p, .3), anchor="l")
    grid_dots(840, 60, 280, 470, 18, AMBER, D * .45)
    text(img, "새 알고리즘 한 단계의 양자 상태 사본 ≈ 2의 840제곱", 280, 430, 34, AMBER, ap(p, D * .45), anchor="l")
    text(img, "점 하나 = 두 배", 1640, 160, 30, GREY, ap(p, .8))

def sc_no_impact(img, p, D):
    lock(img, 960, 420, 280, TEAL, pattern=True, glow=True)
    k = ap(p, .6, .5)
    blend(img, k, lambda o: (circle(o, (1170, 300), 56, GREEN), line(o, (1145, 300), (1165, 322), BG, 9), line(o, (1165, 322), (1200, 280), BG, 9)))
    text(img, "지금 쓰는 시스템: 실제 영향 없음", 960, 740, 48, WHITE, ap(p, .9))
    text(img, "앤트로픽 · 미리 검토한 암호학자 모임", 960, 810, 30, GREY, ap(p, 1.3))

YEARS = (2026, 2036)
def yx(y): return 260 + (y - YEARS[0]) / (YEARS[1] - YEARS[0]) * 1400
def sc_nsa(img, p, D):
    text(img, "NSA 권고 · 2026.12.02", 960, 170, 42, WHITE, ap(p, .2))
    line(img, (yx(2026), 560), (yx(2036), 560), GREY, 3)
    for y in range(2026, 2037, 2): text(img, str(y), yx(y), 600, 28, GREY, wt=400)
    pull = ap(p, D * .5, 1.2)
    for y, lab, ly in ((2027, "2027  새로 사는 시스템은 새 표준", 470), (2030, "2030  옛 국가안보 시스템 퇴출", 680), (2035, "2035  연방 기관 전환 마감", 470)):
        x = yx(y)
        circle(img, (x, 560), 12, TEAL); line(img, (x, 560), (x, ly + (20 if ly < 560 else -20)), TEAL, 2)
        text(img, lab, x, ly, 34, TEAL, ap(p, .4 + (y - 2027) * .08))
    k = ap(p, D * .42, .5)
    if k > 0:
        circle(img, (yx(2026.92), 560), 15, RED)
        text(img, "12.02  '즉시' 앞당겨라", yx(2026.92) - 20, 790, 46, RED, k, anchor="l")
        blend(img, k, lambda o: arrow(o, (yx(2026.92) + 20, 755), (yx(2026.92), 580), RED, 4))

def sc_secret(img, p, D):
    k = ap(p, .2)
    def env(o):
        rrect(o, 700, 300, 1220, 640, 14, (210, 205, 196))
        line(o, (700, 310), (960, 480), (150, 145, 140), 4); line(o, (1220, 310), (960, 480), (150, 145, 140), 4)
        circle(o, (960, 480), 54, RED)
    blend(img, k, env); text(img, "?", 960, 476, 64, WHITE, k)
    text(img, "AI 회사들이 정부에 알린 '발견'", 960, 230, 40, WHITE, ap(p, .6))
    text(img, "무엇인지: 공개 안 됨", 960, 730, 44, RED, ap(p, D * .6))

def sc_prince(img, p, D):
    text(img, "\u201cRSA나 타원곡선을 쓰는 건 전부라고 생각하라\u201d", 960, 200, 44, WHITE, ap(p, .3))
    text(img, "매슈 프린스, 클라우드플레어 CEO (X, 2026.12.02)", 960, 265, 28, GREY, ap(p, .6))
    for x, lab in ((660, "RSA"), (1260, "타원곡선")):
        g = .5 + .5 * math.sin(p * 4)
        lock(img, x, 560, 220, OLD); rrect(img, x - 140, 430, x + 140, 720, 20, RED, 3 + int(2 * g))
        text(img, lab, x, 790, 38, OLD)

def sc_split(img, p, D):
    line(img, (960, 160), (960, 860), GREY, 2)
    wob = 6 * math.sin(p * 9) * (1 - ap(p, 2.5, 1))
    lock(img, 520 + wob, 430, 240, TEAL, pattern=True)
    text(img, "새 자물쇠", 520, 690, 44, TEAL, ap(p, .2)); text(img, "흔들린 건 '이론'", 520, 760, 36, WHITE, ap(p, .5))
    k = ap(p, D * .4)
    blend(img, k, lambda o: lock(o, 1400, 430, 240, OLD))
    text(img, "옛 자물쇠", 1400, 690, 44, OLD, k); text(img, "급한 건 '시간'", 1400, 760, 36, RED, ap(p, D * .5))

def sc_hybrid(img, p, D):
    rrect(img, 760, 140, 1160, 900, 14, (60, 46, 34)); rrect(img, 760, 140, 1160, 900, 14, GREY, 3)
    cr = ap(p, D * .5, 1.0)
    lock(img, 960, 330, 200, OLD, crack=cr); text(img, "옛 방식 (X25519)", 1210, 350, 32, OLD, anchor="l")
    lock(img, 960, 640, 200, TEAL, pattern=True, glow=cr > .5); text(img, "새 방식 (ML-KEM-768)", 1210, 660, 32, TEAL, anchor="l")
    text(img, "하나가 뚫려도 → 다른 하나가 버팀", 960, 85, 40, WHITE, ap(p, D * .6))

def sc_default(img, p, D):
    k = ap(p, .2)
    def br(o):
        rrect(o, 260, 260, 860, 700, 14, (235, 232, 226)); cv2.rectangle(o, (260, 290), (860, 330), (200, 196, 190), -1)
        for i in range(3): circle(o, (290 + i * 26, 285), 8, (120, 120, 200))
        rrect(o, 300, 360, 820, 400, 10, (210, 206, 200))
    def tm(o):
        rrect(o, 1060, 260, 1660, 700, 14, (20, 16, 12)); rrect(o, 1060, 260, 1660, 700, 14, GREY, 2)
    blend(img, k, br); blend(img, ap(p, .5), tm)
    text(img, "$ ssh server", 1100, 330, 30, GREEN, ap(p, .7), wt=400, anchor="l")
    text(img, "주요 브라우저", 560, 760, 36, WHITE, k); text(img, "OpenSSH (서버 접속)", 1360, 760, 36, WHITE, ap(p, .5))
    text(img, "기본값: X25519 + ML-KEM-768", 960, 880 - 20, 42, TEAL, ap(p, D * .4))
    for x in (560, 1360):
        kk = ap(p, D * .5, .4)
        blend(img, kk, lambda o, x=x: (circle(o, (x, 520), 60, GREEN), line(o, (x - 26, 520), (x - 6, 544), BG, 10), line(o, (x - 6, 544), (x + 30, 498), BG, 10)))

BX0, BY = 300, 380
def mosca(img, p, D, stage):
    xw, yw, zw = 620, 520, 900
    kx = 1 if stage > 1 else ap(p, .3, 1.0)
    ky = 1 if stage > 1 else ap(p, D * .55, 1.0)
    cv2.rectangle(img, (BX0, BY), (int(BX0 + xw * kx), BY + 90), AMBER, -1)
    text(img, "비밀을 지켜야 하는 기간", BX0 + xw / 2, BY - 40, 32, AMBER, kx)
    if ky > 0:
        cv2.rectangle(img, (BX0 + xw, BY), (int(BX0 + xw + yw * ky), BY + 90), TEAL, -1)
        text(img, "+ 옮기는 데 걸리는 시간", BX0 + xw + yw / 2, BY - 40, 32, TEAL, ky)
    if stage >= 2:
        kz = 1 if stage > 2 else ap(p, .2, 1.0)
        zz = zw + (math.sin(p * 3.1) * 140 + math.sin(p * 7.3) * 60) * ap(p, .5, 1) if stage == 3 else zw
        cv2.rectangle(img, (BX0, BY + 170), (int(BX0 + zz * kz), BY + 260), OLD, -1)
        text(img, "그 컴퓨터가 올 때까지 남은 시간", BX0 + 20, BY + 300, 32, OLD, kz, anchor="l")
        if stage == 3: text(img, "?", BX0 + zz + 40, BY + 215, 60, RED, ap(p, .5))
        kr = ap(p, D * .45, .5) if stage == 2 else 1
        if kr > 0:
            blend(img, kr * (.55 + .25 * math.sin(p * 5)), lambda o: cv2.rectangle(o, (int(BX0 + zz), BY - 6), (BX0 + xw + yw, BY + 96), RED, -1))
            text(img, "이미 늦음", BX0 + (zz + xw + yw) / 2, BY + 45, 40, WHITE, kr)
    if stage == 3:
        text(img, "AI: 이 칸의 길이를 아무도 장담 못 함", 960, 840, 40, WHITE, ap(p, D * .35))

SCENES = {k[3:]: v for k, v in globals().items() if k.startswith("sc_")}
SCENES.update({"mosca1": lambda i, p, D: mosca(i, p, D, 1), "mosca2": lambda i, p, D: mosca(i, p, D, 2), "mosca3": lambda i, p, D: mosca(i, p, D, 3)})

# ---------- 시간표·자막 ----------
spec = json.loads(SPEC.read_text(encoding="utf-8")); tl = json.loads((VDIR / "timeline.json").read_text(encoding="utf-8"))
lines = [ln for sec in spec["sections"] for ln in sec["lines"]]
says = [e for e in tl["events"] if e["kind"] == "say"]; secs = [e for e in tl["events"] if e["kind"] == "section"]
assert len(says) == len(lines)
DUR = tl["duration"] + 1.0
cues = []
for k, (s, ln) in enumerate(zip(says, lines)):
    st = 0 if k == 0 else s["start"] - .2
    en = says[k + 1]["start"] - .2 if k + 1 < len(says) else DUR
    cues.append((st, en, ln["scene"]))
subs = []
for s in says:
    ch, st = "", None
    for k, (w, ws, we) in enumerate(s["words"]):
        if st is None: st = ws
        ch = (ch + " " + w).strip()
        if len(ch) >= 19 or k == len(s["words"]) - 1 or (w.endswith((",", ".", "?")) and len(ch) >= 10):
            subs.append([st, we, ch]); ch, st = "", None
for k in range(len(subs) - 1):
    subs[k][1] = min(subs[k][1] + .3, subs[k + 1][0])

BGI = np.full((H, W, 3), BG, np.uint8)
yy = np.linspace(0, 1, H)[:, None, None]; BGI = (BGI * (1 - .25 * yy)).astype(np.uint8)

def render_scene(t, idx):
    st, en, name = cues[idx]; img = BGI.copy(); SCENES[name](img, t - st, en - st); return img

def frame(t):
    i = max(k for k, c in enumerate(cues) if c[0] <= t) if t >= cues[0][0] else 0
    img = render_scene(t, i)
    if i > 0 and t - cues[i][0] < .35:
        prev = render_scene(t, i - 1); a = (t - cues[i][0]) / .35
        img = cv2.addWeighted(img, a, prev, 1 - a, 0)
    for s in secs:
        dt = t - s["start"]
        if 0 <= dt < 3.8: text(img, s["name"], 90, 70, 32, (200, 205, 210), min(1, dt / .5, (3.8 - dt) / .6) * .85, anchor="l")
    for st, en, tx in subs:
        if st <= t < en:
            text(img, tx, 960, 985, 48, WHITE, min(1, (t - st) / .12), wt=600); break
    if t > DUR - .8: img = (img * max(0, (DUR - t) / .8)).astype(np.uint8)
    return img

if ONLY:
    for tt in ONLY:
        cv2.imencode(".jpg", cv2.resize(frame(tt), (960, 540)))[1].tofile(str(OUT.parent / f"ex_{tt:06.1f}.jpg"))
    sys.exit()

cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
       "-i", str(VDIR / "narration.wav"), "-filter_complex", "[1:a]aformat=channel_layouts=stereo,aresample=44100,loudnorm=I=-16:TP=-1.5[a]",
       "-map", "0:v", "-map", "[a]", "-t", f"{DUR}", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", str(OUT)]
pp = subprocess.Popen(cmd, stdin=subprocess.PIPE)
nfr = int(DUR * FPS)
for f in range(nfr):
    pp.stdin.write(frame(f / FPS).tobytes())
    if f % 900 == 0: print(f"{f}/{nfr}", flush=True)
pp.stdin.close(); pp.wait(); print("done", OUT, DUR)
