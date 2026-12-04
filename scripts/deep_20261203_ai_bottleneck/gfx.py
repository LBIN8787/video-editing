"""AI 병목 편 B 판 — '이해시키는' 설명 장면을 2D·3D(등각) 그래픽 클립으로 (매뉴얼 v183, 시장 템플릿 §2-2).

python scripts/deep_20261203_ai_bottleneck/gfx.py <프로젝트> [키 ...] [--frames 초,초]
  → 04_assets/footage/gfx_<키>.mp4 (소리 없음 · 시장 엔진 footage 장면이 내레이션·자막을 얹음)
박자·단어 시각은 02_script/gfx_timing.json (timing.py). 그림은 말하는 그 낱말에 바뀐다.
원칙: 그래픽이 이해, 작은 뜻 카드(큰 글씨 = 쉬운 뜻, 작은 글씨 = 용어)가 정리. 그래픽 속 글자는 이름표·숫자만.
색 약속: 금색 = 전기·전력, 청록 = 빛, 구리색 = 구리선, 흰색 = 기본, 빨강 = 막힘.
"""
import json, math, sys, subprocess, pathlib
from functools import lru_cache
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ytflow.stages import icons as _icons

W, H, FPS = 1920, 1080, 30
FONT = "C:/Windows/Fonts/NotoSansKR-VF.ttf"
# BGR
BG = (38, 30, 26)
WHITE = (240, 240, 240); GREY = (150, 150, 150); DIM = (90, 86, 82)
GOLD = (74, 184, 232); TEAL = (190, 200, 64); COPPER = (60, 120, 205); RED = (60, 70, 215); GREEN = (110, 200, 110)
PAPER = (234, 241, 244); INK = (60, 40, 30); NAVY = (120, 60, 30)


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def ap(t, t0, d=0.6):
    return ease((t - t0) / d) if d > 0 else float(t >= t0)


def blend(img, a, fn):
    if a <= 0.001:
        return
    if a >= 0.999:
        fn(img); return
    o = img.copy(); fn(o)
    cv2.addWeighted(o, a, img, 1 - a, 0, img)


S = 16
def P(x, y): return (int(round(x * S)), int(round(y * S)))
def line(img, a, b, col, th=3): cv2.line(img, P(*a), P(*b), col, th, cv2.LINE_AA, 4)
def circle(img, c, r, col, th=-1): cv2.circle(img, P(*c), int(r * S), col, th, cv2.LINE_AA, 4)
def poly(img, pts, col, fill=True, th=3):
    a = np.array([P(*p) for p in pts], np.int32)
    if fill: cv2.fillPoly(img, [a], col, cv2.LINE_AA, 4)
    else: cv2.polylines(img, [a], True, col, th, cv2.LINE_AA, 4)


def rrect(img, x0, y0, x1, y1, r, col, th=-1):
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
    if th < 0:
        cv2.rectangle(img, (int(x0 + r), int(y0)), (int(x1 - r), int(y1)), col, -1)
        cv2.rectangle(img, (int(x0), int(y0 + r)), (int(x1), int(y1 - r)), col, -1)
        for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)):
            circle(img, (cx, cy), r, col)
    else:
        for a, b in (((x0 + r, y0), (x1 - r, y0)), ((x0 + r, y1), (x1 - r, y1)), ((x0, y0 + r), (x0, y1 - r)), ((x1, y0 + r), (x1, y1 - r))):
            line(img, a, b, col, th)
        for cx, cy, s in ((x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90)):
            cv2.ellipse(img, P(cx, cy), (int(r * S), int(r * S)), s, 0, 90, col, th, cv2.LINE_AA, 4)


def arrow(img, a, b, col, th=4, k=18):
    line(img, a, b, col, th)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (2.6, -2.6):
        line(img, b, (b[0] + k * math.cos(ang + s), b[1] + k * math.sin(ang + s)), col, th)


def dashed(img, a, b, col, th=3, seg=16):
    L = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(1, int(L / seg))
    for i in range(0, n, 2):
        p0 = (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n)
        p1 = (a[0] + (b[0] - a[0]) * min(i + 1, n) / n, a[1] + (b[1] - a[1]) * min(i + 1, n) / n)
        line(img, p0, p1, col, th)


@lru_cache(maxsize=64)
def font(sz, wt):
    f = ImageFont.truetype(FONT, sz)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f


@lru_cache(maxsize=2048)
def tlayer(s, sz, col, wt):
    f = font(sz, wt)
    x0, y0, x1, y1 = f.getbbox(s)
    im = Image.new("RGBA", (x1 - x0 + 8, y1 - y0 + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - x0, 4 - y0), s, font=f, fill=(col[2], col[1], col[0], 255))
    a = np.asarray(im).astype(np.float32)
    return a[..., [2, 1, 0]], a[..., 3:4] / 255.0


def paste(img, rgb, al, x, y, a):
    h, w = rgb.shape[:2]
    x0, y0 = int(x), int(y)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xb <= xa or yb <= ya: return
    sub = img[ya:yb, xa:xb].astype(np.float32)
    r = rgb[ya - y0:yb - y0, xa - x0:xb - x0]; m = al[ya - y0:yb - y0, xa - x0:xb - x0] * a
    img[ya:yb, xa:xb] = (sub * (1 - m) + r * m).astype(np.uint8)


def text(img, s, x, y, sz=40, col=WHITE, a=1.0, wt=700, anchor="m"):
    if a <= 0.001 or not s: return
    rgb, al = tlayer(s, sz, col, wt)
    h, w = rgb.shape[:2]
    dx = {"m": -w / 2, "l": 0, "r": -w}[anchor]
    paste(img, rgb, al, x + dx, y - h / 2, a)


@lru_cache(maxsize=128)
def _ico(name, sz, col):
    im = _icons.icon(name, sz, (col[2], col[1], col[0]), 2.0)
    a = np.asarray(im).astype(np.float32)
    return a[..., [2, 1, 0]], a[..., 3:4] / 255.0


def icon(img, name, x, y, sz, col, a=1.0):
    if a <= 0.001: return
    rgb, al = _ico(name, sz, col)
    paste(img, rgb, al, x - sz / 2, y - sz / 2, a)


def card(img, x, y, big, small, a, w=None, accent=NAVY):
    """작은 뜻 카드 — 큰 글씨 = 쉬운 뜻, 작은 글씨 = 용어(이름표). §2-2"""
    if a <= 0.001: return
    rb, ab = tlayer(big, 34, accent, 800); rs, as_ = tlayer(small, 24, (110, 100, 95), 600)
    ww = w or max(rb.shape[1], rs.shape[1]) + 56
    hh = 108 if small else 72
    yy = y + 14 * (1 - a)
    def f(o):
        rrect(o, x - ww / 2 + 4, yy - hh / 2 + 6, x + ww / 2 + 4, yy + hh / 2 + 6, 12, (20, 16, 14))
        rrect(o, x - ww / 2, yy - hh / 2, x + ww / 2, yy + hh / 2, 12, PAPER)
    blend(img, a, f)
    if small:
        text(img, big, x, yy - 18, 34, accent, a, 800); text(img, small, x, yy + 26, 24, (110, 100, 95), a, 600)
    else:
        text(img, big, x, yy, 34, accent, a, 800)


def iso(x, y, z, ox, oy, k=1.0):
    """등각 투영: x 오른쪽 아래, y 왼쪽 아래, z 위."""
    return (ox + (x - y) * 0.866 * k, oy + (x + y) * 0.5 * k - z * k)


def cube(img, ox, oy, x, y, z, dx, dy, dz, col, k=1.0, edge=None):
    c = np.array(col, np.float32)
    top = [iso(x, y, z + dz, ox, oy, k), iso(x + dx, y, z + dz, ox, oy, k), iso(x + dx, y + dy, z + dz, ox, oy, k), iso(x, y + dy, z + dz, ox, oy, k)]
    left = [iso(x, y + dy, z, ox, oy, k), iso(x + dx, y + dy, z, ox, oy, k), iso(x + dx, y + dy, z + dz, ox, oy, k), iso(x, y + dy, z + dz, ox, oy, k)]
    right = [iso(x + dx, y, z, ox, oy, k), iso(x + dx, y + dy, z, ox, oy, k), iso(x + dx, y + dy, z + dz, ox, oy, k), iso(x + dx, y, z + dz, ox, oy, k)]
    poly(img, left, tuple(int(v) for v in c * 0.62)); poly(img, right, tuple(int(v) for v in c * 0.80)); poly(img, top, tuple(int(v) for v in c))
    if edge:
        for f_ in (top, left, right): poly(img, f_, edge, fill=False, th=2)


def clock(img, x, y, r, col, a, label="", turn=0.0, lab_col=WHITE):
    if a <= 0.001: return
    def f(o):
        circle(o, (x, y), r, (52, 44, 40)); circle(o, (x, y), r, col, 4)
        for i in range(12):
            ang = i / 12 * 2 * math.pi
            line(o, (x + (r - 10) * math.sin(ang), y - (r - 10) * math.cos(ang)), (x + (r - 4) * math.sin(ang), y - (r - 4) * math.cos(ang)), col, 2)
        ang = turn * 2 * math.pi
        line(o, (x, y), (x + (r - 16) * math.sin(ang), y - (r - 16) * math.cos(ang)), col, 5)
        circle(o, (x, y), 6, col)
    blend(img, a, f)
    if label: text(img, label, x, y + r + 34, 34, lab_col, a, 800)


def bar(img, x, y, w, h, k, col, a=1.0):
    if a <= 0.001 or k <= 0.001: return
    blend(img, a, lambda o: rrect(o, x, y, x + w * k, y + h, min(8, h / 2), col))


def stamp(img, s, x, y, a, col=RED, ang=-8):
    if a <= 0.001: return
    rgb, al = tlayer(s, 46, col, 900)
    h, w = rgb.shape[:2]
    pad = 18
    canvas = np.zeros((h + 2 * pad, w + 2 * pad, 3), np.float32); m = np.zeros((h + 2 * pad, w + 2 * pad, 1), np.float32)
    canvas[pad:pad + h, pad:pad + w] = rgb; m[pad:pad + h, pad:pad + w] = al
    cv2.rectangle(canvas, (4, 4), (w + 2 * pad - 5, h + 2 * pad - 5), col, 5); cv2.rectangle(m, (4, 4), (w + 2 * pad - 5, h + 2 * pad - 5), 1.0, 5)
    sc = 1.0 + 0.5 * (1 - ap(a, 0, 1))
    M = cv2.getRotationMatrix2D(((w + 2 * pad) / 2, (h + 2 * pad) / 2), ang, sc)
    canvas = cv2.warpAffine(canvas, M, (w + 2 * pad, h + 2 * pad)); m = cv2.warpAffine(m, M, (w + 2 * pad, h + 2 * pad))[..., None]
    paste(img, canvas, m, x - (w + 2 * pad) / 2, y - (h + 2 * pad) / 2, a)


# ---------- 시각 ----------
class T:
    def __init__(self, tm):
        self.b = [b[0] for b in tm["beats"]]; self.D = tm["dur"]; self.words = tm["words"]

    def w(self, k, key, frac=0.0):
        """박자 k 에서 key 로 시작(또는 포함)하는 첫 낱말의 시작 시각. 못 찾으면 박자 길이 × frac."""
        ws = self.words[k] if k < len(self.words) else []
        for alt in key.split("|"):   # 받아쓰기는 낱말이 조금씩 다름 (ASIC→SIC, 컨베이어→컴베이어)
            for s, t0, t1 in ws:
                if s and (s.startswith(alt) or alt in s):
                    return t0
        b0 = self.b[k]; b1 = self.b[k + 1] if k + 1 < len(self.b) else self.D
        print(f"   ⚠️ 낱말 '{key}' 못 찾음 (박자 {k}) → {frac:.2f}", file=sys.stderr)
        return b0 + (b1 - b0) * frac


# ---------- 장면 ----------
FLOOR = 640


def g_factory(img, t, T):
    """#4 AI 데이터센터 = 공장 — 기계(칩)·작업대(HBM)·컨베이어(광)·전기(전력)"""
    w = T.w
    tf, tm, ta, tb, tc, tp = w(0, "공장", .02), w(0, "기계", .15), w(0, "SIC|ASIC", .35), w(0, "작업대", .55), w(0, "베이어|컨베이어", .72), w(0, "전력", .9)
    t1 = T.b[1]
    sh = ap(t, t1 + 0.2, 1.0)                      # 둘째 박자: 공장이 위로 줄고 시계 넷
    k = 1 - 0.32 * sh; oy = -150 * sh
    X = lambda x: 960 + (x - 960) * k
    Y = lambda y: 470 + (y - 470) * k + oy + 120 * (1 - sh)
    # 공장 외곽 (지붕 톱니)
    af = ap(t, tf, .8)
    def fac(o):
        pts = [(X(240), Y(FLOOR + 40)), (X(240), Y(250)), (X(480), Y(180)), (X(480), Y(250)), (X(720), Y(180)), (X(720), Y(250)),
               (X(960), Y(180)), (X(960), Y(250)), (X(1200), Y(180)), (X(1200), Y(250)), (X(1440), Y(180)), (X(1440), Y(250)), (X(1680), Y(250)), (X(1680), Y(FLOOR + 40))]
        cv2.polylines(o, [np.array([P(*p) for p in pts], np.int32)], False, (120, 112, 104), 3, cv2.LINE_AA, 4)
        line(o, (X(200), Y(FLOOR + 40)), (X(1720), Y(FLOOR + 40)), (120, 112, 104), 3)
    blend(img, af, fac)
    # 기계 둘 (칩)
    for i, (cx, lab, tt) in enumerate(((700, "GPU", tm), (1220, "맞춤 칩 · ASIC", ta))):
        a = ap(t, tt, .5)
        def mach(o, cx=cx):
            rrect(o, X(cx - 110), Y(FLOOR - 220), X(cx + 110), Y(FLOOR), 14, (70, 62, 58))
            rrect(o, X(cx - 110), Y(FLOOR - 220), X(cx + 110), Y(FLOOR), 14, WHITE, 3)
        blend(img, a, mach)
        icon(img, "microchip", X(cx), Y(FLOOR - 120), int(110 * k), WHITE, a)
        text(img, lab, X(cx), Y(FLOOR - 250), int(30 * k + 2), GREY, a, 700)
    # 작업대 (HBM: 얇은 판을 쌓은 탑) — 기계 바로 옆
    ab = ap(t, tb, .5)
    for cx in (700, 1220):
        for j in range(5):
            aj = ap(t, tb + j * 0.08, .3) * ab
            blend(img, aj, lambda o, cx=cx, j=j: (rrect(o, X(cx + 135), Y(FLOOR - 26 - j * 30), X(cx + 205), Y(FLOOR - 4 - j * 30), 4, (150, 120, 70)),
                                                    rrect(o, X(cx + 135), Y(FLOOR - 26 - j * 30), X(cx + 205), Y(FLOOR - 4 - j * 30), 4, (220, 190, 120), 2)))
    # 컨베이어 (빛): 기계 → 기계, 빛 꾸러미가 흐름
    ac = ap(t, tc, .6)
    if ac > 0:
        y0 = Y(FLOOR - 60)
        blend(img, ac, lambda o: (line(o, (X(915), y0), (X(1105), y0), TEAL, 6), line(o, (X(1435), y0), (X(1620), y0), TEAL, 6),
                                  line(o, (X(330), y0), (X(585), y0), TEAL, 6)))
        for seg in ((330, 585), (915, 1105), (1435, 1620)):
            for q in range(4):
                u = ((t - tc) * 0.45 + q / 4) % 1
                blend(img, ac, lambda o, u=u, seg=seg: circle(o, (X(seg[0] + (seg[1] - seg[0]) * u), y0), 9 * k, (230, 255, 200)))
    # 전기: 왼쪽 밖 송전 → 바닥 금색 선, 펄스
    ae = ap(t, tp, .6)
    if ae > 0:
        yb = Y(FLOOR + 22)
        blend(img, ae, lambda o: line(o, (X(120), yb), (X(1700), yb), GOLD, 7))
        icon(img, "zap", X(150), Y(FLOOR - 40), int(80 * k), GOLD, ae)
        for q in range(6):
            u = ((t - tp) * 0.35 + q / 6) % 1
            blend(img, ae, lambda o, u=u: circle(o, (X(120 + 1580 * u), yb), 10 * k, (160, 230, 255)))
    # 이름표 (첫 박자 동안)
    la = 1 - sh
    if la > 0.01:
        text(img, "기계 = 칩", X(700), Y(FLOOR + 90), 34, WHITE, ap(t, tm + .3) * la, 800)
        text(img, "작업대 = 메모리 (HBM)", X(1000), Y(FLOOR + 150), 30, (150, 200, 230), ap(t, tb + .3) * la, 700)
        text(img, "컨베이어 = 광통신 (빛)", X(1470), Y(FLOOR + 90), 30, TEAL, ap(t, tc + .3) * la, 700)
        text(img, "전기 = 전력", X(330), Y(FLOOR + 150), 30, GOLD, ap(t, tp + .3) * la, 700)
    # 둘째 박자: 칸마다 시계
    if sh > 0:
        tq = w(1, "몇", .3); tc2 = w(1, "시계", .85)
        names = (("칩", WHITE), ("메모리", (150, 200, 230)), ("광통신", TEAL), ("전력", GOLD))
        for i, (n, col) in enumerate(names):
            x = 420 + i * 360; a = ap(t, t1 + 0.6 + i * 0.25, .5)
            clock(img, x, 740, 70, col, a, n, turn=(t - tq) * 0.6 if t > tq else 0, lab_col=col)
        text(img, "다시 넉넉해지기까지 몇 년?", 960, 600, 44, WHITE, ap(t, tq, .6), 800)


def g_optic(img, t, T):
    """#10 광통신 — 늘리는 속도는 빠름(1년에 ×2), 그래도 2027 주문 다 참 / 짧은 거리는 구리가 대신 / 새 공장 2028 → 1~2년"""
    w = T.w; t1 = T.b[1]
    if t < t1 - 0.25:
        tx2, tfull = w(0, "2배|두", .35), w(0, "2027", .6)
        # 왼쪽: 생산능력 막대 1년 전 → 지금
        a0 = ap(t, 0.3, .6)
        text(img, "레이저 재료(인듐인) 생산능력", 520, 250, 34, GREY, a0, 700)
        bar(img, 220, 330, 300, 70, a0, (110, 110, 110), a0); text(img, "1년 전", 190, 365, 30, GREY, a0, 700, "r")
        k2 = ap(t, tx2, 1.0)
        bar(img, 220, 440, 300 + 300 * k2, 70, ap(t, tx2 - .3, .3), TEAL, 1.0); text(img, "지금", 190, 475, 30, TEAL, ap(t, tx2 - .3, .3), 700, "r")
        text(img, "× 2", 220 + 600 * k2 + 60, 475, 52, TEAL, ap(t, tx2 + .8, .4), 900)
        # 오른쪽: 2027 달력이 주문으로 참
        af = ap(t, tfull - .6, .5)
        text(img, "2027년 물량", 1430, 250, 34, GREY, af, 700)
        for i in range(12):
            r, c = divmod(i, 4); x = 1210 + c * 115; y = 300 + r * 115
            blend(img, af, lambda o, x=x, y=y: rrect(o, x, y, x + 96, y + 96, 10, (70, 62, 58)))
            fa = ap(t, tfull + i * 0.12, .25)
            blend(img, fa, lambda o, x=x, y=y: (rrect(o, x + 10, y + 10, x + 86, y + 86, 8, (120, 140, 70)),))
            icon(img, "package", x + 48, y + 48, 44, WHITE, fa)
        stamp(img, "주문 다 참", 1440, 690, ap(t, tfull + 1.8, .4))
        card(img, 720, 700, "빨리 늘려도, 아직 모자람", "생산능력 1년에 두 배 · 2027년 주문은 이미 끝", ap(t, w(0, "빨리", .85), .5))
        return
    # 둘째 박자: 장 두 개 (등각 3D) — 안쪽 짧은 거리 = 구리, 장과 장 사이 = 빛
    q = t - t1
    tcu, tlu, tclk = w(1, "구리", .35), w(1, "루멘텀", .6), w(1, "시계", .9)
    a = ap(q, 0, .6)
    for ox in (620, 1180):
        def rack(o, ox=ox):
            for j in range(6):
                cube(o, ox, 640, 0, 0, j * 50, 150, 110, 42, (80, 74, 70), 1.0, (150, 140, 130))
        blend(img, a, rack)
    # 장 안: 구리선 (층과 층 사이 짧은 연결)
    ac = ap(t, tcu - .3, .5)
    for ox in (620, 1180):
        for j in range(5):
            p0 = iso(150, 55, j * 50 + 30, ox, 640); p1 = iso(150, 55, j * 50 + 80, ox, 640)
            blend(img, ac, lambda o, p0=p0, p1=p1: (line(o, (p0[0] + 18, p0[1]), (p1[0] + 18, p1[1]), COPPER, 6), circle(o, (p0[0] + 18, p0[1]), 6, COPPER)))
    text(img, "장 안 · 짧은 거리 = 구리선", 620, 270, 36, COPPER, ac, 800)
    # 장과 장 사이: 빛
    pa = iso(150, 0, 300, 620, 640); pb = iso(0, 110, 300, 1180, 640)
    al = ap(q, .5, .6)
    mid = ((pa[0] + pb[0]) / 2, min(pa[1], pb[1]) - 120)
    def light(o):
        pts = [(pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u - math.sin(u * math.pi) * 130) for u in np.linspace(0, 1, 30)]
        for p_, q_ in zip(pts[:-1], pts[1:]): line(o, p_, q_, TEAL, 6)
    blend(img, al, light)
    u = ((t - t1) * 0.5) % 1
    blend(img, al, lambda o: circle(o, (pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u - math.sin(u * math.pi) * 130), 10, (230, 255, 200)))
    text(img, "장과 장 사이 = 빛", mid[0] + 120, mid[1] - 40, 36, TEAL, al, 800)
    # 새 레이저 공장 2028 → 시계
    alu = ap(t, tlu, .5)
    icon(img, "factory", 1640, 330, 110, WHITE, alu); text(img, "새 레이저 공장 (미국)", 1640, 420, 30, GREY, alu, 700)
    text(img, "2028년 가동", 1640, 470, 40, WHITE, ap(t, w(1, "2028", .7), .4), 900)
    clock(img, 1640, 640, 70, TEAL, ap(t, tclk, .5), "1~2년", turn=0.18, lab_col=TEAL)
    card(img, 760, 840, "대신할 길이 있고, 공장도 짓는 중", "광통신 시계 1~2년 (가설)", ap(t, tclk + .4, .5), w=680)


def g_memory(img, t, T):
    """#13 메모리 — 2년 뒤 물건 절반에 주인 / 세 곳뿐 / 새 공장: 짓기 → 처음엔 적은 양 → 2~4년 / 끝 신호(가격)"""
    w = T.w; t1, t2 = T.b[1], T.b[2]
    if t < t1 - 0.25:
        tl = w(0, "장기", .55)
        for r, yr in enumerate(("2027년", "2028년")):
            y = 340 + r * 170
            text(img, yr, 330, y + 45, 38, WHITE, ap(t, 0.3 + r * .3), 800, "r")
            for i in range(10):
                x = 380 + i * 128; a = ap(t, 0.4 + r * .3 + i * 0.04, .3)
                # 메모리 덩어리 = 판을 쌓은 탑 (등각)
                blend(img, a, lambda o, x=x, y=y: [cube(o, x + 50, y + 80, 0, 0, j * 12, 46, 46, 10, (150, 120, 70), 1.0) for j in range(5)])
                if i < 6:   # 절반 넘게 = 10 중 6
                    ta = ap(t, tl + 0.15 * i + r * 0.08, .3)
                    blend(img, ta, lambda o, x=x, y=y: rrect(o, x + 8, y - 6, x + 104, y + 110, 12, GOLD, 4))
        text(img, "절반 넘게, 벌써 주인이 정해짐", 960, 760, 46, GOLD, ap(t, tl + 1.2, .5), 900)
        card(img, 960, 860, "2년 뒤에 만들 물건까지 미리 팔렸다", "장기계약 (SK하이닉스, 2026.10)", ap(t, w(0, "2년", .8), .5), w=820)
        return
    if t < t2 - 0.25:
        th1, th2, tmi, tclk, t30 = w(1, "하나", .1), w(1, "둘", .35), w(1, "몇", .6), w(1, "그래서", .8), w(1, "2030", .92)
        # ① 세 곳뿐
        a1 = ap(t, th1, .5); k2 = ap(t, th2, .7)
        x1 = 960 - 540 * k2; s1 = 1 - 0.12 * k2
        for i, n in enumerate(("SK하이닉스", "삼성전자", "마이크론")):
            x = x1 + (i - 1) * 190 * s1; ai = ap(t, th1 + 1.0 + i * 0.35, .4)
            icon(img, "factory", x, 380, int(120 * s1), WHITE, ai); text(img, n, x, 380 + 90 * s1, int(32 * s1), WHITE, ai, 800)
        text(img, "① 만드는 곳이 세 곳뿐", x1, 220, int(40 * s1), WHITE, a1, 800)
        # ② 새 공장 — 짓기(수년) → 첫 생산 → 처음엔 적은 양 → 늘어남
        if k2 > 0:
            gx0, gx1, gy = 820, 1760, 640
            text(img, "② 크게 늘리려면 새 공장", 1290, 220, 40, WHITE, k2, 800)
            blend(img, k2, lambda o: (line(o, (gx0, gy), (gx1, gy), (120, 112, 104), 3), arrow(o, (gx1 - 10, gy), (gx1 + 20, gy), (120, 112, 104), 3)))
            text(img, "시간 →", gx1 - 30, gy + 34, 26, GREY, k2, 600)
            tb_ = th2 + 2.0
            kb = ap(t, tb_, 1.6)
            bar(img, gx0, gy - 48, 400 * kb, 36, 1.0, (100, 100, 100), k2)
            text(img, "짓는 데 수년", gx0 + 200, gy - 80, 30, GREY, ap(t, tb_ + .3, .4), 700)
            tr = th2 + 5.2
            kr = ap(t, tr, 2.2)
            if kr > 0:
                xs = np.linspace(0, 1, 60)
                pts = [(gx0 + 400 + 520 * u, gy - 10 - 300 * (u ** 2.6)) for u in xs[: max(2, int(60 * kr))]]
                blend(img, 1.0, lambda o: [line(o, p_, q_, (150, 200, 230), 6) for p_, q_ in zip(pts[:-1], pts[1:])])
                circle(img, (gx0 + 400, gy - 10), 10, (150, 200, 230))
                text(img, "첫 생산", gx0 + 400, gy + 36, 28, (150, 200, 230), kr, 700)
                text(img, "처음엔 적은 양", gx0 + 560, gy - 80, 28, (150, 200, 230), ap(t, tr + .8, .4), 700)
            am = ap(t, tmi, .5)
            blend(img, am, lambda o: (dashed(o, (gx0 + 400, gy - 130), (gx0 + 700, gy - 130), WHITE, 3), line(o, (gx0 + 700, gy - 140), (gx0 + 700, gy - 120), WHITE, 3)))
            text(img, "몇 분기 지나야 의미 있는 양", gx0 + 560, gy - 170, 28, WHITE, am, 700)
            clock(img, 1180, 800, 56, (150, 200, 230), ap(t, tclk, .5), "", turn=0.3)
            text(img, "메모리 시계 2~4년", 1180 + 220, 800, 40, (150, 200, 230), ap(t, tclk + .2, .5), 900)
            card(img, 420, 640, "SK하이닉스: 2030년까지 모자람", "회사의 전망", ap(t, t30 - .2, .5), w=600)
        return
    # 셋째 박자: 끝 신호 — 일반 D램 값 (점선 = 그럴 수도)
    ttf, t28 = w(2, "트렌드", .25), w(2, "2028", .5)
    a = ap(t, t2, .5)
    gx0, gx1, gy0, gy1 = 380, 1540, 260, 680
    blend(img, a, lambda o: (line(o, (gx0, gy1), (gx1, gy1), (120, 112, 104), 3), line(o, (gx0, gy0), (gx0, gy1), (120, 112, 104), 3)))
    text(img, "일반 D램 값", gx0, gy0 - 40, 32, GREY, a, 700); text(img, "높은 값", gx0 + 375, gy0 + 20, 28, WHITE, ap(t, t2 + .8, .4), 700)
    for i, yr in enumerate(("2026", "2027", "2028", "2029")):
        text(img, yr, gx0 + 150 + i * 300, gy1 + 36, 28, GREY, a, 600)
    up = [(gx0 + u * 750, gy0 + 60) for u in np.linspace(0, 1, 40)]
    ka = ap(t, t2 + .3, 1.2)
    blend(img, 1.0, lambda o: [line(o, p_, q_, WHITE, 6) for p_, q_ in zip(up[:-1], up[1: max(2, int(40 * ka))])])
    kd = ap(t, t28, 1.2)
    p_end = up[-1]
    if kd > 0:
        dn = [(p_end[0] + u * 400, p_end[1] + 220 * u * u) for u in np.linspace(0, kd, 20)]
        for p_, q_ in zip(dn[:-1], dn[1:]):
            dashed(img, p_, q_, GOLD, 5, 10)
        text(img, "2028년 초부터 내려갈 수도", gx0 + 1000, gy0 + 10, 34, GOLD, ap(t, t28 + .5, .4), 800)
    card(img, 960, 830, "공급이 따라잡으면, 값이 먼저 움직인다", "트렌드포스 전망 (2026.11)", ap(t, w(2, "공급이", .75), .5), w=860)


def turbine(img, x, y, s, col, a=1.0):
    def f(o):
        rrect(o, x - 16 * s, y - 10 * s, x + 16 * s, y + 10 * s, 4 * s, col)
        circle(o, (x - 16 * s, y), 10 * s, col)
    blend(img, a, f)


def g_queue(img, t, T):
    """#16 터빈 줄 — 1GW ≈ 원전 1기, 줄 122GW ≈ 원전 100기 안팎, 석 달에 5 → 마지막은 6년쯤 (가장 길게 잡은 가설)"""
    w = T.w; t1 = T.b[1]
    t1g, t100, t5 = w(0, "1기가와트는", .02), w(0, "100기", .4), w(0, "5기가와트", .8)
    # 원전 1기 = 1GW (왼쪽 위)
    a = ap(t, t1g, .5)
    def tower(o):
        pts = [(170, 330), (190, 250), (180, 200), (260, 200), (250, 250), (270, 330)]
        poly(o, pts, (90, 84, 80)); poly(o, pts, WHITE, fill=False, th=3)
    blend(img, a, tower); text(img, "원전 1기 ≈ 1GW", 220, 380, 32, WHITE, a, 800)
    # 줄: 12 × 10 = 120 (≈122)
    COLS, ROWS = 12, 10
    gx, gy, dx, dy = 520, 230, 92, 52
    done = 0
    if t > t1:
        tq = w(1, "섭|석", .2); t6 = w(1, "6년", .32)
        done = int(np.clip((t - tq) / max(0.5, t6 - tq) * 24, 0, 24))   # 분기마다 5대씩, 24분기
    n_show = int(np.clip((t - t100 + 0.5) / 1.6 * 120, 0, 120)) if t > t100 - 0.5 else 0
    for i in range(min(n_show, 120)):
        r, c = divmod(i, COLS)
        gone = i < done * 5
        col = (120, 112, 104) if not gone else (55, 50, 48)
        turbine(img, gx + c * dx, gy + r * dy, 1.0, col if not (i < 5 and t > t5 and not t > t1) else GOLD)
    text(img, "줄: 122GW ≈ 원전 100기 안팎", 1030, 175, 34, WHITE, ap(t, t100 + .4, .5), 800)
    # 5 빠져나감 (첫 박자 끝)
    if t5 < t < t1 + 0.3:
        k = ap(t, t5 + .2, 1.2)
        for i in range(5):
            turbine(img, gx + i * dx - 300 * k, gy - 0, 1.0, GOLD, 1 - ap(t, t5 + 1.4, .5) * 0)
        text(img, "석 달에 나가는 양: 5GW", 760, 790, 38, GOLD, ap(t, t5 + .3, .4), 900)
    if t > t1:
        tq = w(1, "섭|석", .2); t6 = w(1, "6년", .32); t32, tres, tyr = w(1, "2032", .5), w(1, "가설", .78), w(1, "몇", .9)
        qn = done
        text(img, f"{qn}분기", 300, 560, 64, WHITE, ap(t, tq, .3), 900)
        text(img, f"≈ {qn / 4:.1f}년", 300, 640, 44, GOLD, ap(t, tq, .3), 800)
        text(img, "석 달에 5씩 빠지면", 300, 490, 28, GREY, ap(t, tq, .3), 700)
        # 2032 자리까지 팔림 — 시간 띠
        a32 = ap(t, t32, .5)
        bx0, bx1, by = 520, 1620, 880
        blend(img, a32, lambda o: line(o, (bx0, by), (bx1, by), (120, 112, 104), 3))
        for i, yr in enumerate(range(2026, 2033)):
            x = bx0 + (bx1 - bx0) * i / 6
            text(img, str(yr), x, by + 30, 26, GOLD if yr == 2032 else GREY, a32, 700)
            blend(img, a32, lambda o, x=x: line(o, (x, by - 8), (x, by + 8), (120, 112, 104), 3))
        bar(img, bx0, by - 26, (bx1 - bx0), 16, ap(t, t32 + .2, 1.0), GOLD, a32)
        text(img, "2032년 받을 자리까지 팔림", 1070, by - 56, 30, GOLD, ap(t, t32 + .6, .4), 800)
        ar = ap(t, tres, .5)
        blend(img, ar, lambda o: dashed(o, (bx0 + (bx1 - bx0) * 0.5, by - 90), (bx1, by - 90), WHITE, 3))
        text(img, "예약·증산 → 더 짧을 수도", 1350, by - 120, 28, WHITE, ar, 700)
        stamp(img, "몇 분기 아닌 몇 년", 280, 780, ap(t, tyr, .4), GOLD, -6)


def g_why(img, t, T):
    """#17 전력이 돈으로 잘 풀리지 않는 세 가지 — 대신할 것 없음 / 허가·동의 / 큰 변압기 2년 반~3년"""
    w = T.w
    th1, th2, th3, tyr = w(0, "하나", .1), w(0, "둘", .4), w(0, "셋", .7), w(0, "2년", .9)
    xs = (400, 960, 1520)
    # ① 칩은 바꿔 끼울 수 있지만, 전기는 대신할 것이 없다
    a = ap(t, th1, .5)
    tchip = w(0, "칩은", .2)
    kc = ap(t, tchip, .8)
    blend(img, a, lambda o: rrect(o, xs[0] - 230, 230, xs[0] + 230, 640, 18, (52, 44, 40)))
    text(img, "① 대신할 것이 없다", xs[0], 190, 36, WHITE, a, 800)
    icon(img, "microchip", xs[0] - 60, 330, 90, WHITE, a)
    icon(img, "refresh-cw", xs[0] + 10, 330, 44, GREEN, kc)
    icon(img, "cpu", xs[0] + 80, 330, 90, WHITE, kc)
    text(img, "칩은 바꿔 끼움", xs[0], 410, 28, GREEN, kc, 700)
    tno = w(0, "없습니다", .3)
    kn = ap(t, tno, .5)
    icon(img, "zap", xs[0], 500, 80, GOLD, a)
    text(img, "전기는 대신할 것 없음", xs[0], 580, 28, GOLD, kn, 800)
    # ② 허가·지역 동의 — 돈으로 당길 수 없음
    a2 = ap(t, th2, .5)
    blend(img, a2, lambda o: rrect(o, xs[1] - 230, 230, xs[1] + 230, 640, 18, (52, 44, 40)))
    text(img, "② 허가와 동의", xs[1], 190, 36, WHITE, a2, 800)
    icon(img, "file-text", xs[1] - 60, 330, 90, WHITE, a2)
    stamp(img, "허가", xs[1] + 60, 330, ap(t, th2 + 1.2, .4), RED, -12)
    for i in range(3):
        icon(img, "house", xs[1] - 70 + i * 70, 460, 56, WHITE, ap(t, th2 + 1.8 + i * .2, .3))
    tmon = w(0, "돈을", .5)
    km = ap(t, tmon, .5)
    icon(img, "banknote", xs[1] - 40, 550, 56, GREEN, km); text(img, "더 내도 그대로", xs[1] + 50, 550, 28, RED, km, 800)
    # ③ 큰 변압기 — 주문에서 도착까지 2년 반~3년 (보도된 조사)
    a3 = ap(t, th3, .5)
    blend(img, a3, lambda o: rrect(o, xs[2] - 230, 230, xs[2] + 230, 640, 18, (52, 44, 40)))
    text(img, "③ 큰 변압기도", xs[2], 190, 36, WHITE, a3, 800)
    tv = w(0, "변압기도", .8)
    av = ap(t, tv, .5)
    blend(img, av, lambda o: (cube(o, xs[2] - 10, 400, 0, 0, 0, 90, 70, 100, (90, 84, 80), 1.0, (160, 150, 140)),
                              [line(o, (xs[2] - 70 + i * 26, 270), (xs[2] - 70 + i * 26, 296), (160, 150, 140), 4) for i in range(5)]))
    ky = ap(t, tyr, 1.4)
    bar(img, xs[2] - 120, 515, 240, 26, ky, GOLD, av)
    text(img, "주문 → 도착", xs[2] - 120, 495, 24, GREY, av, 600, "l")
    text(img, "2년 반 ~ 3년", xs[2], 580, 32, GOLD, ap(t, tyr + .3, .4), 900)
    text(img, "보도된 조사", xs[2], 610, 22, GREY, ap(t, tyr + .3, .4), 600)
    card(img, 960, 780, "돈을 넣어도 빨리 안 풀리는 칸", "전력: 대신할 것 없음 · 허가 · 장비 대기", ap(t, tyr + 1.4, .5), w=780)


def g_detour(img, t, T):
    """#23 파텔의 정리 + 돌아가는 길(자가 발전)"""
    w = T.w; t1 = T.b[1]
    if t < t1 - 0.25:
        tp, tas = w(0, "전력은", .2), w(0, "아슴|ASML|칩을", .55)
        bx0, bx1, by = 260, 1660, 520
        a = ap(t, 0.2, .5)
        blend(img, a, lambda o: (line(o, (bx0, by), (bx1, by), (120, 112, 104), 4), arrow(o, (bx1 - 20, by), (bx1 + 20, by), (120, 112, 104), 4)))
        for i, yr in enumerate(("2026", "2027", "2028", "2029", "2030")):
            x = bx0 + 120 + i * 320
            text(img, yr, x, by + 40, 30, GREY, a, 700)
        kp = ap(t, tp, .6)
        blend(img, kp, lambda o: rrect(o, bx0 + 60, by - 150, bx0 + 560, by - 40, 14, (60, 110, 140)))
        text(img, "전력 — 풀린다", bx0 + 310, by - 95, 38, GOLD, kp, 900)
        ka = ap(t, tas, .6)
        blend(img, ka, lambda o: rrect(o, bx0 + 700, by - 260, bx0 + 1180, by - 40, 14, (60, 60, 150)))
        icon(img, "cog", bx0 + 940, by - 190, 90, WHITE, ka)
        text(img, "가장 막히는 곳: 칩을 찍는 장비", bx0 + 940, by - 100, 30, WHITE, ka, 800)
        text(img, "ASML (2028~29)", bx0 + 940, by - 60, 28, (190, 190, 255), ka, 700)
        card(img, 960, 760, "병목은 한 자리에 머물지 않는다", "파텔(세미애널리시스) 2026.3", ap(t, tas + 2.0, .5), w=720)
        return
    tg, tself, tj = w(1, "전력망", .1), w(1, "자가", .55), w(1, "야누스", .75)
    # 왼쪽 송전탑 → 데이터센터 줄
    a = ap(t, t1, .5)
    icon(img, "network", 200, 420, 120, WHITE, a); text(img, "전력망", 200, 500, 30, GREY, a, 700)
    for i in range(6):
        x = 420 + i * 150
        icon(img, "server", x, 420, 80, (130, 125, 120), ap(t, tg + i * 0.12, .3))
    blend(img, ap(t, tg, .5), lambda o: dashed(o, (270, 420), (1240, 420), (120, 112, 104), 3))
    text(img, "줄 서기", 800, 340, 30, GREY, ap(t, tg + .4, .4), 700)
    # 맨 뒤 하나가 옆길로 → 옆에서 직접 만든 전기
    tdc = w(1, "바로", .25)
    kd = ap(t, tdc, 1.0)
    x = 1300 + 120 * kd; y = 420 + 200 * kd
    icon(img, "server", x, y, 96, WHITE, ap(t, tg + .8, .4))
    blend(img, kd, lambda o: arrow(o, (1240, 450), (x - 60, y - 40), WHITE, 3))
    tgen = w(1, "가스", .35)
    kg = ap(t, tgen, .5)
    icon(img, "flame", x + 150, y - 10, 70, GOLD, kg); text(img, "가스 엔진", x + 150, y + 50, 24, GOLD, kg, 700)
    icon(img, "battery-charging", x + 290, y - 10, 70, GOLD, ap(t, tgen + .6, .4)); text(img, "연료전지", x + 290, y + 50, 24, GOLD, ap(t, tgen + .6, .4), 700)
    ke = ap(t, tgen + 1.0, .4)
    if ke > 0:
        for q in range(3):
            u = ((t - tgen) * 0.8 + q / 3) % 1
            blend(img, ke, lambda o, u=u: circle(o, (x + 120 - 70 * u, y - 10), 7, (160, 230, 255)))
    stamp(img, "줄 건너뛰기", x + 140, y - 140, ap(t, tself, .4), GOLD, -6)
    # 야누스 헨더슨: 2027년 새 데이터센터 전력의 절반 가까이 (추산)
    kj = ap(t, tj, .6)
    cx, cy, r = 400, 760, 90
    def pie(o):
        circle(o, (cx, cy), r, (70, 62, 58))
        cv2.ellipse(o, P(cx, cy), (int(r * S), int(r * S)), -90, 0, 170 * ap(t, tj + .3, 1.0), GOLD, -1, cv2.LINE_AA, 4)
    blend(img, kj, pie)
    text(img, "2027년 새 데이터센터 전력", cx + 140, cy - 24, 30, WHITE, kj, 800, "l")
    text(img, "절반 가까이 자가 발전 (야누스 헨더슨 추산)", cx + 140, cy + 24, 28, GOLD, kj, 700, "l")
    card(img, 1450, 780, "전력망 줄 대신, 옆에서 직접 만든다", "자가 발전", ap(t, tself + .5, .5), w=640)


SCENES = {"factory": g_factory, "optic": g_optic, "memory": g_memory, "queue": g_queue, "why": g_why, "detour": g_detour}


def render(proj, key, only=None):
    tm = json.loads((proj / "02_script/gfx_timing.json").read_text(encoding="utf-8"))[f"gfx_{key}"]
    tt = T(tm); fn = SCENES[key]
    base = np.full((H, W, 3), BG, np.uint8)
    base = (base * (1 - .22 * np.linspace(0, 1, H)[:, None, None])).astype(np.uint8)
    out = proj / "04_assets/footage" / f"gfx_{key}.mp4"
    if only:
        for s in only:
            img = base.copy(); fn(img, s, tt)
            p = proj / "04_assets/footage" / f"gfx_{key}_{s:05.1f}.jpg"; cv2.imwrite(str(p), img); print(p)
        return
    n = int(math.ceil(tt.D * FPS)) + 2
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    for i in range(n):
        img = base.copy(); fn(img, i / FPS, tt); ff.stdin.write(img.tobytes())
    ff.stdin.close(); ff.wait()
    print(out, round(tt.D, 1), "초")


if __name__ == "__main__":
    proj = pathlib.Path(sys.argv[1]); args = sys.argv[2:]
    only = None
    if "--frames" in args:
        i = args.index("--frames"); only = [float(x) for x in args[i + 1].split(",")]; args = args[:i] + args[i + 2:]
    for k in (args or list(SCENES)):
        render(proj, k, only)
