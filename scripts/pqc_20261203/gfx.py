"""시장 판의 '보여야 이해되는' 설명 장면 — 2D·3D 그래픽 클립을 박자 시각(gfx_timing.json)에 맞춰 그린다.
python gfx.py <프로젝트> [키 ...] [--frames]   → 04_assets/footage/gfx_*.mp4 (소리 없음, 시장 엔진 footage 장면이 내레이션·자막을 얹음)
그리기 도구는 explainer.py 의 앞부분(자물쇠·열쇠·격자·그래프)을 그대로 씀.
"""
import json, math, sys, subprocess, pathlib
import numpy as np, cv2

HERE = pathlib.Path(__file__).parent
_src = (HERE / "explainer.py").read_text(encoding="utf-8")
_pre = _src[:_src.index("# ---------- 장면 ----------")]
_pre = _pre.replace("SPEC, VDIR, OUT = map(pathlib.Path, sys.argv[1:4])", "").replace(
    'ONLY = [float(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 and sys.argv[4] == "--frames" else None', "")
exec(_pre, globals())
_mos = _src[_src.index("BX0, BY = 300, 380"):_src.index("SCENES = {")]

PROJ = pathlib.Path(sys.argv[1])
TM = json.loads((PROJ / "02_script/gfx_timing.json").read_text(encoding="utf-8"))
FD = PROJ / "04_assets/footage"
BGI = np.full((H, W, 3), BG, np.uint8)
BGI = (BGI * (1 - .25 * np.linspace(0, 1, H)[:, None, None])).astype(np.uint8)
CAP_Y = 860   # 아래 설명 한 줄 (자막 y≈953 위)


def cap(img, s, p, t0, col=WHITE, sz=40):
    text(img, s, 960, CAP_Y, sz, col, ap(p, t0, .5))


# ---------------- 장면들 (b = 박자 시작 시각들, D = 길이)
def g_lock(img, p, b, D):
    if p < b[1] - .2:
        k = ap(p, .1, .7)
        for i in range(10):
            x = 170 + ((p * 240 + i * 130) % 620)
            if x < 780: packet(img, x, 470 + 80 * math.sin(i * 1.7), WHITE, locked=False)
        for i in range(10):
            packet(img, 1140 + ((p * 240 + i * 130) % 620), 470 + 80 * math.sin(i * 2.3), TEAL)
        blend(img, k, lambda o: lock(o, 960, 450, 250, TEAL, glow=True))
        text(img, "로그인 · 메시지", 420, 650, 36, GREY, ap(p, .6)); text(img, "잠겨서 오감", 1460, 650, 36, TEAL, ap(p, .9))
        cap(img, "공개키 암호 = 인터넷의 자물쇠", p, b[0] + 4)
        return
    q = p - b[1]
    close = ap(q, .8, .8); op = ap(q, 5.5, .8)
    lock(img, 960, 400, 240, TEAL, open_=1 - close + op if p < b[2] else 0)
    key(img, 360 + 280 * ap(q, .2, .8), 400, 140, AMBER)
    text(img, "공개 열쇠 — 모두에게 공개", 520, 560, 36, AMBER, ap(q, .3)); text(img, "누구나 잠글 수 있음", 520, 610, 30, GREY, ap(q, .6))
    k2 = ap(q, 4.2, .6)
    blend(img, k2, lambda o: key(o, 1420 - 220 * ap(q, 4.6, .8), 400, 140, TEAL))
    text(img, "개인 열쇠 — 받는 사람 한 명만", 1420, 560, 36, TEAL, k2); text(img, "그 사람만 열 수 있음", 1420, 610, 30, GREY, k2)
    if p >= b[2]:
        r = p - b[2]
        blend(img, ap(r, .2), lambda o: (arrow(o, (620, 730), (1300, 730), GREEN, 6), dashed(o, (1300, 790), (620, 790), RED, 5)))
        text(img, "계산하기: 쉬움", 960, 700, 32, GREEN, ap(r, .3)); text(img, "거꾸로 풀기: 엄청나게 어려움", 960, 825, 32, RED, ap(r, .8))
    else:
        cap(img, "잠그는 열쇠는 공개 · 여는 열쇠는 한 사람만", p, b[1] + 2)


def g_rsa(img, p, b, D):
    if p < b[1] - .2:
        text(img, "61 × 53", 560, 330, 84, WHITE, ap(p, .3))
        k = ap(p, 1.3, .5); blend(img, k, lambda o: arrow(o, (760, 310), (1130, 310), GREEN, 6))
        text(img, "곱하기: 쉬움", 945, 262, 32, GREEN, k); text(img, "3,233", 1340, 330, 84, WHITE, ap(p, 1.7))
        k2 = ap(p, 4.5, .5); blend(img, k2, lambda o: dashed(o, (1130, 390), (760, 390), RED, 5))
        text(img, "원래 두 소수로 쪼개기: 어려움", 945, 440, 32, RED, k2)
        k3 = ap(p, 9.5)
        if k3 > 0:
            dg = "".join(str(int(d)) for d in np.random.default_rng(int(p * 3)).integers(0, 10, 160))
            text(img, dg[:80], 960, 590, 30, GREY, k3, wt=400); text(img, dg[80:], 960, 635, 30, GREY, k3, wt=400)
            text(img, "실제로 쓰는 수: 600자리가 넘음", 960, 720, 42, WHITE, k3)
        cap(img, "RSA: 곱하긴 쉽고, 쪼개긴 어려운 문제", p, .8, OLD)
        return
    if p < b[2] - .2:
        q = p - b[1]
        xs = np.linspace(-1.35, 2.2, 300)
        ys2 = xs ** 3 - xs + 1
        pts = [(960 + x * 300, 470 - math.sqrt(y) * 170) for x, y in zip(xs, ys2) if y >= 0]
        pts2 = [(960 + x * 300, 470 + math.sqrt(y) * 170) for x, y in zip(xs, ys2) if y >= 0]
        k = ap(q, .1, 1.2); n = int(len(pts) * k)
        for a_, c_ in zip(pts[:n - 1], pts[1:n]): line(img, a_, c_, OLD, 4)
        for a_, c_ in zip(pts2[:n - 1], pts2[1:n]): line(img, a_, c_, OLD, 4)
        hops = [pts[40], pts2[120], pts[200], pts2[60], pts[150]]
        m = int(min(len(hops), max(0, (q - 1.5) / 1.0)))
        for i in range(m):
            circle(img, hops[i], 12, AMBER)
            if i: arrow(img, hops[i - 1], hops[i], AMBER, 3)
        text(img, "점을 옮기는 계산: 쉬움 · 어디서 출발했는지 되짚기: 어려움", 960, 780, 34, WHITE, ap(q, 3.5))
        cap(img, "타원곡선 암호: 곡선 위의 계산을 거꾸로 되짚기 어려운 문제", p, b[1] + .5, OLD, 36)
        return
    q = p - b[2]
    g = ap(q, .3)
    chip(img, 960, 210, 90, AMBER, glow=g)
    text(img, "양자컴퓨터 — 여러 경우를 한꺼번에 따지는 새 컴퓨터 (아직 작음)", 960, 370, 32, AMBER, g)
    for x, lab, t0 in ((620, "RSA", D - b[2] - 6.5), (1300, "타원곡선", D - b[2] - 5.5)):
        bb = ap(q, t0, .5)
        if bb > 0: blend(img, bb, lambda o, x=x: line(o, (960, 400), (x, 520), AMBER, 4))
        lock(img, x, 630, 200, OLD, crack=ap(q, t0 + .4, .8)); text(img, lab, x, 800, 36, OLD)
    cap(img, "충분히 커지면: 쇼어 알고리즘(1994)으로 둘 다 풂", p, D - 6.5, RED)


def g_harvest(img, p, b, D):
    if p < b[1] - .2:
        line(img, (300, 760), (1620, 760), GREY, 3); arrow(img, (1500, 760), (1660, 760), GREY, 3)
        text(img, "지금", 380, 800, 32, GREY); text(img, "양자컴퓨터가 생기는 날", 1500, 800, 32, RED, ap(p, 5))
        rrect(img, 280, 330, 560, 650, 18, GREY, 4); text(img, "몰래 모아 둔 잠긴 정보", 420, 295, 32, GREY)
        for i in range(int(min(12, p * 2))): packet(img, 320 + (i % 4) * 66, 610 - (i // 4) * 54, TEAL)
        k = ap(p, 7, 1.0)
        if k > 0:
            def f(o):
                rrect(o, 1380, 330, 1660, 650, 18, RED, 4)
                for i in range(12): packet(o, 1420 + (i % 4) * 66, 610 - (i // 4) * 54, WHITE, locked=False)
            blend(img, k, f); text(img, "한꺼번에 열림", 1520, 295, 32, RED, k)
            blend(img, k, lambda o: arrow(o, (600, 490), (1340, 490), RED, 4))
        cap(img, "수확 후 해독: 지금 모으고, 나중에 푼다", p, 9)
        return
    q = p - b[1]
    for x in (420, 1500): blend(img, .45, lambda o, x=x: lock(o, x, 480, 170, OLD, crack=1))
    text(img, "옛 자물쇠", 960 - 540, 640, 30, GREY, .7); text(img, "옛 자물쇠", 1500, 640, 30, GREY, .7)
    k = ap(q, .3, .8); blend(img, k, lambda o: lock(o, 960, 430, 300, TEAL, pattern=True, glow=True))
    text(img, "양자 내성 암호 = 양자컴퓨터를 견디는 새 자물쇠", 960, 700, 40, TEAL, ap(q, 2))
    text(img, "대표: ML-KEM (2024 미국 표준)", 960, 760, 34, WHITE, ap(q, 6))
    cap(img, "기대는 문제: 격자 문제", p, b[1] + 12, AMBER)


def g_lattice3d(img, p, b, D):
    sp = 95; rngs = range(-3, 4)
    pts = np.array([(i, j, k) for i in rngs for j in rngs for k in rngs], float) * sp
    rise = ap(p, 2.0, 2.5)   # 처음엔 평면(바둑판) → 입체로
    pts[:, 2] *= rise
    ay = .35 + p * .18; ax = .45
    Ry = np.array([[math.cos(ay), 0, math.sin(ay)], [0, 1, 0], [-math.sin(ay), 0, math.cos(ay)]])
    Rx = np.array([[1, 0, 0], [0, math.cos(ax), -math.sin(ax)], [0, math.sin(ax), math.cos(ax)]])
    def proj(v):
        v = v @ Ry.T @ Rx.T; z = v[..., 2] + 1300; f = 1200 / z
        return np.c_[960 + v[..., 0] * f, 450 + v[..., 1] * f], f
    xy, f = proj(pts)
    order = np.argsort(-f)
    for i in order[::-1]:
        s = f[i]; c = tuple(int(min(255, cc * (.45 + .6 * (s - .7)))) for cc in WHITE)
        circle(img, tuple(xy[i]), 3.5 * s + 1, c)
    if p >= b[1] - .1:
        q = p - b[1]
        P0 = np.array([sp, -sp, 0.]) * [1, 1, rise] + 0; T = P0 + np.array([38., 30., 26.])
        (t2, p2), _ = proj(np.array([T, P0]))[0], 0
        k = ap(q, .4, .4)
        if k > 0: circle(img, tuple(t2), 11, RED)
        if k > 0 and p < b[2]: text(img, "흔들어 놓은 점", t2[0] + 160, t2[1] - 120, 36, RED, k, anchor="l"); blend(img, k, lambda o: line(o, (t2[0] + 155, t2[1] - 105), (t2[0] + 12, t2[1] - 8), RED, 2))
        k2 = ap(q, 4.5, .5)
        if k2 > 0 and p < b[2]:
            blend(img, k2, lambda o: (line(o, tuple(t2), tuple(p2), GREEN, 4), circle(o, tuple(p2), 13, GREEN)))
            text(img, "원래 점 = 가장 가까운 점", p2[0] - 160, p2[1] + 140, 36, GREEN, k2, anchor="r")
    if p >= b[2] - .1:
        q = p - b[2]
        n = int(3 + 765 * ap(q, 1.0, 6))
        rrect(img, 1380, 140, 1800, 290, 18, (40, 30, 22)); text(img, f"{n}차원", 1590, 215, 70, AMBER)
        text(img, "방향이 3개 → 768개", 1590, 320, 30, GREY, ap(q, 1))
        cap(img, "가장 가까운 점 찾기 → 양자컴퓨터로도 너무 어렵다고 봄", p, b[2] + 8)
    elif p < b[1]:
        cap(img, "격자 = 점이 바둑판처럼 규칙적으로 깔린 공간", p, .8)


def g_blocks(img, p, b, D):
    if p < b[1] - .2:
        text(img, "블록 하나 = 256칸 (크기 고정) · 더 단단하게 = 블록을 더 붙임", 960, 170, 38, WHITE, ap(p, .3))
        for r, (name, k_) in enumerate((("가장 가벼운 단계", 2), ("중간 단계", 3), ("가장 단단한 단계", 4))):
            y = 320 + r * 180
            text(img, name, 360, y + 50, 34, TEAL, ap(p, 1 + r * 2.2), anchor="r")
            for bk in range(k_):
                kk = ap(p, 1.2 + r * 2.2 + bk * .3, .4); x0 = 420 + bk * 330
                blend(img, kk, lambda o, x0=x0, y=y: (rrect(o, x0, y, x0 + 300, y + 100, 10, (90, 80, 40)), rrect(o, x0, y, x0 + 300, y + 100, 10, TEAL, 3),
                                                      [line(o, (x0 + 300 * c / 16, y + 8), (x0 + 300 * c / 16, y + 92), (150, 160, 60), 1) for c in range(1, 16)]))
            text(img, f"블록 {k_}개", 420 + k_ * 330 + 30, y + 50, 32, GREY, ap(p, 1.6 + r * 2.2), anchor="l")
        return
    q = p - b[1]
    graph(img, q, ap(q, .1, 1.6) if q < 6 else 1.0, fixed=q > 6)


def g_scale(img, p, b, D):
    def dots(n, cols, x0, y0, sp, col, t0, dd):
        m = int(n * ap(p, t0, dd))
        for i in range(m): circle(img, (x0 + (i % cols) * sp, y0 + (i // cols) * sp), sp * .32, col)
    dots(840, 60, 280, 180, 18, AMBER, 1.0, 6)
    text(img, "새 풀이법의 한 단계에 필요한 준비물 ≈ 2의 840제곱 개", 280, 140, 34, AMBER, ap(p, .8), anchor="l")
    if p >= b[1] - .2:
        dots(266, 38, 280, 520, 18, OLD, b[1] + .5, 2.5)
        text(img, "관측 가능한 우주의 원자 ≈ 2의 266제곱 개", 280, 480, 34, OLD, ap(p, b[1] + .3), anchor="l")
        text(img, "점 하나 = 두 배", 1640, 520, 32, GREY, ap(p, b[1] + 3))
        cap(img, "우주의 원자를 다 써도 한 단계를 못 밟음", p, b[1] + 6)


exec(_mos, globals())
def g_mosca(img, p, b, D):
    st = 1 if p < b[1] - .2 else 2 if p < b[2] - .2 else 3
    q = p - (b[0] if st == 1 else b[1] if st == 2 else b[2])
    mosca(img, q, (b[1] - b[0]) if st == 1 else (b[2] - b[1]) if st == 2 else D - b[2], st)
    if st == 1:
        text(img, "예: 의료 기록·나라 기밀 = 수십 년", 300, 560, 32, GREY, ap(q, 8), anchor="l")
        text(img, "미셸 모스카 (캐나다 암호학자)", 960, 200, 34, GREY, ap(q, 1))


def g_hybrid(img, p, b, D):
    if p < b[1] - .2:
        rrect(img, 760, 150, 1160, 790, 14, (60, 46, 34)); rrect(img, 760, 150, 1160, 790, 14, GREY, 3)
        # 내레이션 순서에 맞춤: 13.7초 '새 자물쇠에 약점이 있어도 → 옛 자물쇠가 막고' → 17.4초 '옛 자물쇠가 뚫려도 → 새 자물쇠가 버팀'
        c2 = ap(p, 13.9, 1.0) * (1 - ap(p, 16.9, .5)); c1 = ap(p, 17.6, 1.0)
        lock(img, 960, 300, 180, OLD, crack=c1, glow=c2 > .5); text(img, "옛 방식", 1210, 300, 34, OLD, anchor="l")
        lock(img, 960, 580, 180, TEAL, pattern=True, crack=c2, glow=c1 > .5)
        text(img, "새 방식", 1210, 580, 34, TEAL, anchor="l")
        if 13.7 < p < 17.3: text(img, "새 자물쇠에 약점이 있어도 → 옛 자물쇠가 막음", 960, 95, 34, WHITE, ap(p, 13.8))
        if p > 17.4: text(img, "양자컴퓨터가 옛 자물쇠를 뚫어도 → 새 자물쇠가 버팀", 960, 95, 34, WHITE, ap(p, 17.5))
        cap(img, "하이브리드 = 두 자물쇠를 함께 · 둘 다 뚫려야 열림", p, 2, TEAL)
        return
    q = p - b[1]
    def br(o):
        rrect(o, 260, 220, 860, 660, 14, (235, 232, 226)); cv2.rectangle(o, (260, 250), (860, 290), (200, 196, 190), -1)
        for i in range(3): circle(o, (290 + i * 26, 245), 8, (120, 120, 200))
        rrect(o, 300, 320, 820, 360, 10, (210, 206, 200))
    def tm(o): rrect(o, 1060, 220, 1660, 660, 14, (20, 16, 12)); rrect(o, 1060, 220, 1660, 660, 14, GREY, 2)
    blend(img, ap(q, .2), br); blend(img, ap(q, .5), tm)
    text(img, "$ ssh 서버주소", 1100, 290, 30, GREEN, ap(q, .7), wt=400, anchor="l")
    text(img, "크롬 같은 주요 브라우저", 560, 720, 36, WHITE, ap(q, .2)); text(img, "OpenSSH (서버 접속 프로그램)", 1360, 720, 36, WHITE, ap(q, .5))
    for x in (560, 1360):
        blend(img, ap(q, 1.5, .4), lambda o, x=x: (circle(o, (x, 470), 60, GREEN), line(o, (x - 26, 470), (x - 6, 494), BG, 10), line(o, (x - 6, 494), (x + 30, 448), BG, 10)))
    cap(img, "이미 기본으로 켜져 있음: 옛 방식 + 새 방식", p, b[1] + 2, TEAL)


G = {k[2:]: v for k, v in list(globals().items()) if k.startswith("g_") and callable(v)}

keys = [a for a in sys.argv[2:] if not a.startswith("--")] or list(TM)
for k in keys:
    info = TM[k]; name = k.replace("gfx_", ""); D = info["dur"]; b = [x[0] for x in info["beats"]]
    if "--frames" in sys.argv:
        for i, tt in enumerate([b[j] + (b[j + 1] - b[j]) * .8 if j + 1 < len(b) else b[j] + (D - b[j]) * .8 for j in range(len(b))]):
            im = BGI.copy(); G[name](im, tt, b, D)
            cv2.imencode(".jpg", cv2.resize(im, (640, 360)))[1].tofile(str(HERE.parent.parent / "projects/20261203-market-pqc-lattice/04_assets" / f"_chk_{k}_{i}.jpg"))
        continue
    out = FD / f"{k}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", str(out)]
    pp = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fr in range(int(math.ceil((D + .5) * 30))):
        im = BGI.copy(); G[name](im, fr / 30, b, D); pp.stdin.write(im.tobytes())
    pp.stdin.close(); pp.wait(); print("ok", k, round(D, 1))
