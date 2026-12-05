"""기존 영상 대조판 — ASIC 편(20261201-market-deep-asic, 올린 영상)의 '원리 설명' 카드 장면 넷을 그래픽 + 뜻 카드로 바꿔 끼운다.
(2026-12-04 사용자: "양자만이 아니라 기존 영상에도 이 그래픽설명을 활용하여 대조해주세요" · 매뉴얼 v183 시장 템플릿 §2-2)

- 목소리·자막·위쪽 장 표시·제목은 원본 그대로(원본 final.mp4 의 프레임 위에서 가운데 판만 다시 그림).
- 바꾸는 장면: #7 칩의 3단 사다리 · #8 학습에서 추론으로 · #10 혹 탄의 사슬 · #15 황의 사슬 (원리 = 그래픽)
- 그대로 둔 카드: #2·#5·#18·#21·#22·#29 (누가·얼마·무엇 — 지도처럼 볼 정보 = 카드)
- 그래픽은 그 단어를 말하는 순간에 움직인다(원본 음성을 받아쓰기 → 대본 글자 위치를 시각으로).
python scripts/asic_20261201_gfx/asic_gfx.py <원본 final.mp4> <출력 폴더> [--frames]
"""
import json, math, sys, subprocess, pathlib
import numpy as np, cv2

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
_src = (ROOT / "scripts/pqc_20261203/explainer.py").read_text(encoding="utf-8")
_pre = _src[:_src.index("# ---------- 장면 ----------")]
_pre = _pre.replace("SPEC, VDIR, OUT = map(pathlib.Path, sys.argv[1:4])", "").replace(
    'ONLY = [float(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 and sys.argv[4] == "--frames" else None', "")
exec(_pre, globals())

PROJ = ROOT / "projects/20261201-market-deep-asic"
SRC = pathlib.Path(sys.argv[1]); OUTD = pathlib.Path(sys.argv[2]); OUTD.mkdir(parents=True, exist_ok=True)
FPS = 30
Y0, Y1 = 112, 940            # 다시 그리는 가운데 판 (위 = 장 표시·제목, 아래 = 자막은 원본)
PAPER, INK, INK2 = (226, 236, 244), (40, 34, 30), (120, 110, 100)
BLUE = (200, 140, 60)
WORDS, BEATS, SAYS, MISS, CUR = [], [], [], set(), [""]


def at(sub, k=None, d=None):
    """그 말을 하는 순간(장면 안 초) — 대본 글자 위치를 받아쓰기 단어 시각에 비례로 옮김."""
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


def side(img, p, items, y=128):
    cur = None
    for t0, big, small in items:
        if p >= t0: cur = (t0, big, small)
    if not cur: return
    t0, big, small = cur
    a = ap(p, t0, .45); dy = int(18 * (1 - a)); h = 150 if small else 112
    wd = max(tlayer(big, 34, INK)[0].shape[1], tlayer(small, 26, INK2, 500)[0].shape[1] if small else 0) + 70
    blend(img, a * .97, lambda o: (rrect(o, 56, y + dy, 56 + wd, y + h + dy, 14, PAPER), cv2.rectangle(o, (56, y + dy), (66, y + h + dy), AMBER, -1)))
    text(img, big, 92, y + 54 + dy, 34, INK, a, anchor="l")
    if small: text(img, small, 92, y + 108 + dy, 26, INK2, a, wt=500, anchor="l")


def shape(img, kind, cx, cy, r, col, th=-1):
    """요리(= 계산 방식) 모양 — 원·세모·네모·별. 모양이 바뀌면 '계산 방식이 바뀐 것'."""
    if kind == 0: circle(img, (cx, cy), r, col, th)
    else:
        n = {1: 3, 2: 4, 3: 10}[kind]
        pts = []
        for i in range(n):
            a = -math.pi / 2 + i * 2 * math.pi / n + (math.pi / 4 if kind == 2 else 0)
            rr = r * (.45 if kind == 3 and i % 2 else 1)
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        arr = np.array([P(*q) for q in pts], np.int32)
        if th < 0: cv2.fillPoly(img, [arr], col, cv2.LINE_AA, 4)
        else: cv2.polylines(img, [arr], True, col, th, cv2.LINE_AA, 4)


def person(img, x, y, s, col, a=1.0):
    blend(img, a, lambda o: (circle(o, (x, y - s * .9), s * .38, col), rrect(o, x - s * .45, y - s * .45, x + s * .45, y + s * .55, s * .2, col)))


def belt(img, p, x0, x1, y, kind, speed=260, col=TEAL, stop=None):
    rrect(img, x0, y + 34, x1, y + 52, 8, GREY)
    for i in range(14):
        q = p if stop is None else min(p, stop)
        x = x0 + ((q * speed + i * 120) % (x1 - x0))
        shape(img, kind, x, y, 24, col)


# ---------------- 장면 (b = 박자 시작 시각들, D = 길이) — 말은 원본 그대로, 그림이 그 말을 함
def s07(img, p, b, D):   # 칩의 3단 사다리: CPU 셰프 몇 명 → GPU 조리사 수천 명 → 맞춤 칩 전용 라인 → 메뉴가 바뀌면
    side(img, p, [(at("CPU", 0), "무엇이든 하는 일꾼 몇 명", "이 칩의 이름: CPU"),
                  (at("조리사", 1), "같은 동작을 수천 명이 한꺼번에", "이 칩의 이름: GPU"),
                  (at("전용", 2), "한 가지 일만 하는 전용 라인 — 그만큼 싸다", "이 칩의 이름: 맞춤 칩(ASIC)"),
                  (at("바뀌면", 3), "일이 바뀌면 라인을 새로 깔아야 — 수년", "")])
    # 왼쪽: CPU — 셰프 넷이 각자 다른 요리
    kc = ap(p, at("CPU", 0) - .3)
    for i in range(4):
        x, y = 300 + (i % 2) * 150, 430 + (i // 2) * 170
        person(img, x, y, 56, WHITE, kc)
        kind = int((p * .8 + i) % 4); blend(img, kc, lambda o, x=x, y=y, kind=kind: shape(o, kind, x + 60, y - 70, 20, AMBER))
    text(img, "CPU", 375, 800, 40, WHITE, kc); text(img, "몇 명 · 무엇이든", 375, 850, 28, GREY, kc, wt=500)
    # 가운데: GPU — 수천 명이 같은 동작을 한꺼번에(점들이 동시에 깜빡)
    kg = ap(p, at("수십억", 1) - .3)
    if kg > 0:
        pulse = .5 + .5 * math.sin(p * 6)
        idle = p >= at("준비", 2)      # '어떤 메뉴든 받을 준비' — 이 일엔 안 쓰는 부분
        for i in range(30):
            for j in range(16):
                x, y = 760 + i * 13.5, 380 + j * 24
                col = (GREY if (idle and (i > 22 or j > 12)) else tuple(int(c * (.55 + .45 * pulse)) for c in TEAL))
                blend(img, kg, lambda o, x=x, y=y, col=col: circle(o, (x, y), 4.5, col))
        text(img, "GPU", 960, 800, 40, TEAL, kg); text(img, "수천 명 · 같은 동작을 한꺼번에", 960, 850, 28, GREY, kg, wt=500)
        if idle: text(img, "이 일엔 안 쓰는 부분", 1100, 345, 26, GREY, ap(p, at("준비", 2)), wt=500)
        blend(img, kg, lambda o: arrow(o, (500, 560), (720, 560), GREY, 4))
    # 오른쪽: 맞춤 칩 — 한 메뉴만 찍어 내는 라인
    ka = ap(p, at("전용", 2) - .3)
    if ka > 0:
        stop = at("바뀌면", 3) if p >= b[3] else None
        blend(img, ka, lambda o: belt(o, p, 1300, 1820, 520, 0, 320, AMBER, stop))
        blend(img, ka, lambda o: arrow(o, (1210, 560), (1290, 560), GREY, 4))
        text(img, "맞춤 칩 (ASIC)", 1560, 800, 40, AMBER, ka); text(img, "한 메뉴 전용 라인", 1560, 850, 28, GREY, ka, wt=500)
        text(img, "같은 요리 × 수억 그릇", 1560, 440, 28, AMBER, ap(p, at("수억", 2)), wt=500)
    if p >= b[3]:   # 메뉴가 바뀜 → 라인이 안 맞음
        tm = at("바뀌면", 3); km = ap(p, tm, .5)
        shape(img, 3, 1560, 650, 40, RED) if km > 0 else None
        text(img, "새 메뉴", 1680, 650, 30, RED, km, anchor="l")
        ky = ap(p, at("수년", 3), .5)
        if ky > 0:
            blend(img, ky, lambda o: (line(o, (1330, 720), (1790, 720), RED, 4), circle(o, (1330, 720), 8, RED), circle(o, (1790, 720), 8, RED)))
            text(img, "새 라인 설계: 보통 수년", 1560, 750, 28, RED, ky)


def s08(img, p, b, D):   # 학습(요리법을 바꿔 봄) vs 추론(같은 메뉴를 수억 그릇) → 비트코인은 계산이 안 바뀜, AI 는 바뀜
    side(img, p, [(at("학습", 0), "모델을 만드는 일 — 요리법을 계속 바꿔 봄", "이 일의 이름: 학습"),
                  (at("추론", 0), "만든 모델로 매일 답을 냄 — 같은 일 반복", "이 일의 이름: 추론"),
                  (at("늘수록", 1), "쓰는 사람이 늘수록 '반복' 쪽이 커진다", ""),
                  (at("비트코인", 2), "계산이 안 바뀌면 전용 칩이 이긴다", ""),
                  (at("계속", 2, b[2] + 8), "AI 는 계산 방식이 계속 바뀐다", "")])
    if p < b[2] - .2:
        kl = ap(p, at("학습", 0) - .3); kr = ap(p, at("추론", 0) - .3)
        rrect(img, 240, 330, 900, 780, 20, (50, 44, 40)); rrect(img, 1020, 330, 1680, 780, 20, (50, 44, 40))
        text(img, "학습", 570, 380, 40, TEAL, kl)
        kind = int(p * 1.2) % 4   # 요리법이 계속 바뀜
        blend(img, kl, lambda o: shape(o, kind, 570, 560, 90, TEAL))
        text(img, "요리법을 계속 바꿔 봄", 570, 730, 30, GREY, kl, wt=500)
        text(img, "추론", 1350, 380, 40, AMBER, kr)
        grow = ap(p, at("늘수록", 1), 4.0) if p >= b[1] - .2 else 0
        n = int(6 + 60 * grow)
        for i in range(n):
            x, y = 1110 + (i % 11) * 48, 470 + (i // 11) * 48
            blend(img, kr, lambda o, x=x, y=y: shape(o, 0, x, y, 17, AMBER))
        text(img, "같은 요리를 수억 그릇", 1350, 730, 30, GREY, kr, wt=500)
        if p >= b[1] - .2:
            ke = ap(p, at("전용", 1), .5)
            text(img, "→ 여기선 전용 라인이 유리", 1350, 820, 32, AMBER, ke)
        return
    q = p - b[2]
    rows = (("비트코인 채굴", 0, lambda t: 0, GREEN, at("비트코인", 2)), ("AI 모델", 1, lambda t: int(t * 1.5) % 4, RED, at("AI모델", 2, b[2] + 8)))
    for r, (name, _, kind_at, col, t0) in enumerate(rows):
        y = 420 + r * 250; k = ap(p, t0 - .2)
        text(img, name, 330, y, 34, WHITE, k, anchor="r")
        for j, lab in enumerate(("CPU", "GPU", "전용 칩")):
            if r == 1 and j == 2: continue
            x = 560 + j * 420
            kk = ap(p, t0 + j * .7, .4) * k
            blend(img, kk, lambda o, x=x: rrect(o, x - 120, y - 60, x + 120, y + 60, 14, (60, 54, 48)))
            text(img, lab, x, y - 90, 28, GREY, kk, wt=500)
            blend(img, kk, lambda o, x=x, j=j: shape(o, kind_at(p + j), x, y, 36, col))
            if j < 2 and not (r == 1 and j == 1): blend(img, kk, lambda o, x=x: arrow(o, (x + 130, y), (x + 290, y), GREY, 3))
        if r == 0: text(img, "계산이 그대로 → 전용 칩이 이김", 1500, y + 100, 28, GREEN, ap(p, at("바뀌지", 2)), wt=500)
        else: text(img, "계산이 계속 바뀜 → ?", 1100, y, 34, RED, ap(p, at("계속", 2, b[2] + 9)), anchor="l")


def chipbox(img, x, y, w, h, used, col, a=1.0, grid=(8, 6)):
    blend(img, a, lambda o: (rrect(o, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 14, (60, 54, 48)), rrect(o, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 14, col, 3)))
    gx, gy = grid
    for i in range(gx):
        for j in range(gy):
            on = used(i, j)
            cx, cy = x - w / 2 + (i + .5) * w / gx, y - h / 2 + (j + .5) * h / gy
            if on is None: continue
            blend(img, a, lambda o, cx=cx, cy=cy, on=on: rrect(o, cx - w / gx * .38, cy - h / gy * .36, cx + w / gx * .38, cy + h / gy * .36, 4, col if on else (95, 88, 82)))


def s10(img, p, b, D):   # 혹 탄: 고객의 모델에 맞춰 칩을 설계 → 쓸데없는 회로가 빠짐 → 같은 전기로 더 많이 → 조건 둘
    side(img, p, [(at("자기", 0), "고객 회사의 계산에 딱 맞게 칩을 설계", ""),
                  (at("쓸데없는", 1), "필요 없는 부분을 빼니 같은 전기로 더 많이", ""),
                  (at("절반", 1), "회사의 말: GPU 의 절반 비용 — 검증 안 됨", ""),
                  (at("조건", 2), "조건: 고객이 크고, 같은 모델을 오래", "")])
    if p < b[2] - .2:
        km = ap(p, at("자기", 0) - .3)
        text(img, "고객의 AI 모델", 400, 360, 30, GREY, km, wt=500)
        blend(img, km, lambda o: shape(o, 1, 400, 520, 90, AMBER))
        kc = ap(p, at("맞춰", 0) - .2)
        blend(img, kc, lambda o: arrow(o, (520, 520), (720, 520), GREY, 4))
        # 범용 GPU 와 맞춤 칩: 맞춤 칩은 모델 모양(세모)에 필요한 칸만
        tri = lambda i, j: (j >= 5 - i if i < 4 else j >= i - 2) if True else True
        cut = p >= at("쓸데없는", 1)
        used = (lambda i, j: (True if tri(i, j) else (None if cut else False)))
        chipbox(img, 960, 520, 400, 300, used, AMBER, kc)
        text(img, "그 모델에 맞춘 칩", 960, 720, 30, AMBER, kc)
        if cut: text(img, "안 쓰는 회로를 뺌", 960, 330, 28, GREY, ap(p, at("쓸데없는", 1)), wt=500)
        kp = ap(p, at("같은전기로", 1) - .2)
        if kp > 0:
            blend(img, kp, lambda o: arrow(o, (1180, 520), (1330, 520), GREY, 4))
            # 같은 전기(번개 한 개) → 계산 막대: 범용 vs 맞춤
            text(img, "같은 전기로 하는 계산", 1600, 360, 28, WHITE, kp, wt=500)
            g = ap(p, at("같은전기로", 1), 1.5)
            for r, (lab, ln, col) in enumerate((("범용", .5, GREY), ("맞춤", .85, AMBER))):
                y = 450 + r * 110
                text(img, lab, 1390, y, 28, col, kp, anchor="l")
                blend(img, kp, lambda o, y=y, ln=ln, col=col: cv2.rectangle(o, (1470, y - 22), (int(1470 + 330 * ln * g), y + 22), col, -1))
            text(img, "회사 주장: 절반 비용 (밖에서 검증 안 됨)", 1600, 680, 26, GREY, ap(p, at("절반", 1)), wt=500)
        return
    # 조건 둘
    q = p - b[2]
    for r, (lab, t0) in enumerate((("칩을 따로 만들 만큼 큰 고객", at("커야", 2, b[2] + 3)), ("같은 모델을 오래 돌림", at("오래", 2, b[2] + 6)))):
        y = 420 + r * 220; k = ap(p, t0 - .2)
        blend(img, k, lambda o, y=y: (rrect(o, 460, y - 50, 560, y + 50, 12, GREEN, 4)))
        if p > t0 + .4: blend(img, ap(p, t0 + .4, .3), lambda o, y=y: (line(o, (480, y), (505, y + 25), GREEN, 8), line(o, (505, y + 25), (545, y - 30), GREEN, 8)))
        text(img, lab, 600, y, 40, WHITE, k, anchor="l")
        if r == 1:
            for j in range(6): blend(img, k * ap(p, t0 + j * .25, .3), lambda o, j=j, y=y: shape(o, 1, 1300 + j * 80, y, 26, AMBER))
            text(img, "시간 →", 1500, y + 60, 26, GREY, k, wt=500)
        else:
            blend(img, k, lambda o, y=y: (circle(o, (1400, y - 10), 60, AMBER), circle(o, (1530, y + 10), 28, GREY)))


def s15(img, p, b, D):   # 황: 프로그램할 수 있는 칩 → 새 계산법을 바로 시험 → AI 가 빨리 바뀜 → 전용 라인은 낡음 → 모든 클라우드에
    side(img, p, [(at("프로그램", 0), "새 계산법을 바로 시험할 수 있는 칩", "이 칩: GPU"),
                  (at("빨리", 0), "그래서 AI 의 계산 방식이 빨리 바뀐다", ""),
                  (at("맞지", 1), "바뀐 모델에 전용 칩이 안 맞을 수 있다", ""),
                  (at("누구나", 2), "GPU 는 누구나 사서 빌려준다 — 모든 클라우드에", "")])
    if p < b[1] - .2:
        kg = ap(p, at("프로그램", 0) - .3)
        chipbox(img, 560, 520, 360, 280, lambda i, j: True, TEAL, kg)
        text(img, "GPU", 560, 720, 36, TEAL, kg)
        for i in range(5):   # 코드 줄이 흘러 들어감
            y = 380 + i * 34; x = 180 + ((p * 220 + i * 90) % 180)
            blend(img, kg * .8, lambda o, x=x, y=y: line(o, (x, y), (x + 60 + 30 * (i % 3), y), GREEN, 5))
        kt = ap(p, at("시험", 0) - .2)
        if kt > 0:
            blend(img, kt, lambda o: arrow(o, (760, 520), (1000, 520), GREY, 4))
            kind = int(p * 2.2) % 4
            blend(img, kt, lambda o: shape(o, kind, 1180, 520, 80, AMBER))
            text(img, "새 계산법을 바로 시험", 1180, 700, 30, AMBER, kt, wt=500)
        kf = ap(p, at("빨리", 0) - .2)
        text(img, "AI 가 빨리 바뀜", 1560, 520, 40, WHITE, kf)
        blend(img, kf, lambda o: arrow(o, (1300, 520), (1420, 520), GREY, 4))
        return
    if p < b[2] - .2:
        kl = ap(p, b[1] + .2)
        chipbox(img, 700, 520, 400, 300, lambda i, j: (j >= 5 - i if i < 4 else j >= i - 2) or None, AMBER, kl)
        text(img, "옛 모델(세모)에 맞춘 전용 칩", 700, 720, 30, AMBER, kl, wt=500)
        km = ap(p, at("바뀌면", 1) - .2, .6)
        blend(img, km, lambda o: shape(o, 3, 1300, 520, 100, RED))
        text(img, "새 모델", 1300, 680, 30, RED, km)
        kx = ap(p, at("맞지", 1), .5)
        if kx > 0:
            blend(img, kx, lambda o: (line(o, (930, 440), (1080, 600), RED, 8), line(o, (930, 600), (1080, 440), RED, 8)))
            text(img, "수년 걸려 깐 라인이 안 맞음", 1005, 820, 32, RED, kx)
        return
    # 모든 클라우드에 GPU / 맞춤 칩은 만든 회사만
    clouds = ("구글", "아마존", "마이크로소프트", "오라클")
    for i, nm in enumerate(clouds):
        x = 330 + i * 300; k = ap(p, at("구글", 2, b[2] + 6) + i * .35)
        blend(img, k, lambda o, x=x: rrect(o, x - 120, 360, x + 120, 560, 16, (60, 54, 48)))
        text(img, nm, x, 400, 26, GREY, k, wt=500)
        chipbox(img, x, 490, 120, 90, lambda a_, b_: True, TEAL, k, grid=(4, 3))
    text(img, "GPU — 누구나 사서 빌려줌", 780, 620, 32, TEAL, ap(p, at("누구나", 2)))
    kc = ap(p, at("직접", 2) - .2)
    blend(img, kc, lambda o: rrect(o, 1460, 360, 1760, 560, 16, (60, 54, 48)))
    text(img, "만든 회사만", 1610, 400, 26, GREY, kc, wt=500)
    chipbox(img, 1610, 490, 120, 90, lambda a_, b_: (b_ >= 2 - a_ if a_ < 2 else b_ >= a_ - 1) or None, AMBER, kc, grid=(4, 3))
    text(img, "맞춤 칩 — 직접 운영", 1610, 620, 32, AMBER, kc)


SC = {7: s07, 8: s08, 10: s10, 15: s15}

# ---------------- 시간·받아쓰기
TL = json.loads((PROJ / "05_edit/hybrid_timeline.json").read_text(encoding="utf-8"))
HJ = {s["id"]: s for s in json.loads((PROJ / "02_script/hybrid.json").read_text(encoding="utf-8"))["scenes"]}
st, t = {}, 0.0
for s in TL:
    st[s["scene"]] = (t, s["dur"], s["beats"]); t += s["dur"]
from ytflow.stages import align
plan = {}
for n in SC:
    t0, d, bt = st[n]; words = []
    for k, (bs, bd) in enumerate(bt):
        wav = OUTD / f"s{n:02d}_{k}.wav"
        if not wav.exists():
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0 + bs:.3f}", "-t", f"{bd:.3f}", "-i", str(SRC), "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)
        ws = align.transcribe(wav, "ko")
        words.append([[w.get("word"), bs + float(w["start"]), bs + float(w["end"])] for w in ws])
    plan[n] = {"t0": t0, "dur": d, "beats": [x[0] for x in bt], "words": words, "says": [x["say"] for x in HJ[n]["beats"]]}
(OUTD / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")

W_, H_ = 1920, 1080


def frames(t0, dur):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", str(SRC), "-t", f"{dur:.3f}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-r", str(FPS), "-"]
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    while True:
        buf = pr.stdout.read(W_ * H_ * 3)
        if len(buf) < W_ * H_ * 3: break
        yield np.frombuffer(buf, np.uint8).reshape(H_, W_, 3).copy()
    pr.wait()


for n, f in SC.items():
    pl = plan[n]; WORDS[:] = pl["words"]; BEATS[:] = pl["beats"]; SAYS[:] = pl["says"]; CUR[0] = n
    t0, D, b = pl["t0"], pl["dur"], pl["beats"]
    # 깨끗한 판: 장면 시작 0.5초 프레임(넘어오는 전환이 끝나고(카드가 나오기 전)의 가운데
    plate = next(frames(t0 + .5, .1))[Y0:Y1].copy()
    if "--frames" in sys.argv:
        for tt in np.arange(1.0, D, 3.0):
            im = next(frames(t0 + tt, .05)); im[Y0:Y1] = plate; f(im, float(tt), b, D)
            cv2.imencode(".jpg", cv2.resize(im, (640, 360)))[1].tofile(str(OUTD / f"chk_{n:02d}_{tt:05.1f}.jpg"))
        continue
    out = OUTD / f"s{n:02d}.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W_}x{H_}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    for i, im in enumerate(frames(t0, D)):
        im[Y0:Y1] = plate; f(im, i / FPS, b, D); enc.stdin.write(im.tobytes())
    enc.stdin.close(); enc.wait(); print("ok", n, round(D, 1))
if MISS: print("못 찾은 말", sorted(MISS, key=str))
