"""B안 — 월텍남식 구조(얼굴 없이): 실사 사진 + 큰 헤드라인 / 미색 종이 위 판화·자체 도표 / 나무 바탕 위 원문.
같은 박자·같은 목소리. python render_b.py <beats.json> <out.mp4|frames> [--only ..] [--frames N]"""
import json, math, argparse, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render as R
from render import W, HH, FPS, font, ease, back, view, wt, chunks

IB = R.H / "imgb"
INK, RED, NAVYB, CREAM = (28, 24, 20), (196, 52, 40), (38, 56, 84), (241, 233, 216)

VIS_B = {
 "b01": {"t": "photo", "img": "p_office", "head": ["새 코드의 80%를", "AI가 썼다"], "hw": "80%", "at": "개발자들이"},
 "b02": {"t": "docw", "img": "doc_anth_title", "kick": "앤트로픽 공개 글"},
 "b03": {"t": "photo", "img": "p_server", "head": ["다음 모델을", "혼자 만든다면?"], "hw": "혼자", "at": "처음부터"},
 "b04": {"t": "engr", "img": "e_hands", "kick": "지금 일어나는 일", "title": ["AI가 AI를", "만든다"]},
 "b05": {"t": "engr", "img": "e_chess", "kick": "사람에게 남은 것", "title": ["단 한 칸"], "at": "한"},
 "b06": {"t": "photo", "img": "p_reach", "head": ["마지막 칸마저", "넘어갈까"], "hw": "마지막 칸", "at": "가장"},
 "b07": {"t": "loop", "own": [None] * 4, "kick": "AI가 만들어지는 과정", "title": ["고리 하나"]},
 "b08": {"t": "loop", "own": [None] * 4, "tour": ["문제를", "코드를", "결과를", "다음"]},
 "b09": {"t": "loop", "own": ["사람"] * 4, "title": ["모든 칸 = 사람"]},
 "b10": {"t": "photo", "img": "p_spiral", "head": ["돌수록", "더 빨라진다"], "hw": "더 빨라진다", "spin": 1},
 "b11": {"t": "loop", "own": ["AI"] * 4, "title": ["재귀적", "자기개선"], "at": "재귀적"},
 "b12": {"t": "loop", "own": ["?"] * 4, "title": ["지금 누가", "일하나"]},
 "b13": {"t": "loop", "own": [None] * 4, "title": ["칸마다 채워 보기"]},
 "b14": {"t": "loop", "own": [None, "AI", None, None], "focus": 1, "title": ["코드 = AI"]},
 "b15": {"t": "photo", "img": "p_lab", "head": ["격차의 97%를", "AI가 메웠다"], "hw": "97%", "at": "AI"},
 "b16": {"t": "bars", "title": ["같은 과제,", "다른 결과"], "bars": [["AI 에이전트", 97, RED], ["사람 연구자 2명", 23, NAVYB]]},
 "b17": {"t": "engr", "img": "e_footnote", "kick": "그런데", "title": ["회사가 직접", "붙인 각주"]},
 "b18": {"t": "docw", "img": "doc_anth_rubric", "kick": "앤트로픽 원문", "big": "문제 선택·채점 = 사람"},
 "b19": {"t": "docw", "img": "doc_rand_title", "kick": "랜드연구소 · 2026.10"},
 "b20": {"t": "docw", "img": "doc_rand_agenda", "kick": "랜드연구소 결론", "big": "공개된 사례 없음"},
 "b21": {"t": "loop", "own": ["사람", "AI", "AI", "AI"], "title": ["지금의 고리"]},
 "b22": {"t": "photo", "img": "p_hand", "head": ["무엇을 풀지 고르는 칸,", "아직 사람"], "hw": "아직 사람", "at": "무엇을"},
 "b23": {"t": "photo", "img": "p_reach", "head": ["이 칸도", "곧 넘어간다?"], "hw": "곧 넘어간다?", "at": "곧"},
}


def ld(name):
    p = next(q for q in [IB / f"{name}.png", R.IMG / f"{name}.png", R.IMG / f"{name}.jpg"] if q.exists())
    return R.load(p.stem) if p.parent == R.IMG else _ldb(p)


_c = {}


def _ldb(p):
    if p not in _c:
        im = Image.open(p).convert("RGB"); s = max(2400 / im.width, 1350 / im.height)
        _c[p] = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    return _c[p]


def text_block(fr, lines, xy, size, e, color=(255, 255, 255), hw=None, shadow=True, wt_=900, gap=1.18, boxcol=None):
    if e <= 0:
        return
    d = ImageDraw.Draw(fr, "RGBA"); f = font(size, wt_); x, y = xy
    for i, ln in enumerate(lines):
        ei = ease((e - i * 0.18) / 0.8)
        if ei <= 0:
            continue
        yy = y + i * size * gap + (1 - ei) * 40
        a = int(255 * ei)
        if hw and hw in ln:  # 강조 단어 뒤에 빨간 상자
            j = ln.index(hw); x0 = x + d.textlength(ln[:j], font=f); x1 = x0 + d.textlength(hw, font=f)
            d.rectangle([x0 - 10, yy + size * 0.12, x1 + 10, yy + size * 1.18], fill=(*(boxcol or RED), int(230 * ei)))
        if shadow:
            d.text((x + 4, yy + 5), ln, font=f, fill=(0, 0, 0, int(150 * ei)))
        d.text((x, yy), ln, font=f, fill=(*color, a))


def f_photo(b, v, t, T, words):
    im = ld(v["img"]); p = t / T
    fr = view(im, 1.25 + 0.1 * p, 0.5, 0.5, rot=5 * p) if v.get("spin") else view(im, 1.04 + 0.08 * p, 0.55, 0.5)
    a = np.asarray(fr).astype(np.float32)
    grad = np.linspace(0.45, 1.0, W)[None, :, None] ** 0.8  # 왼쪽을 어둡게(헤드라인 자리)
    fr = Image.fromarray((a * grad).clip(0, 255).astype(np.uint8))
    st = wt(words, v["at"]) if v.get("at") else 0.15
    text_block(fr, v["head"], (120, 330), 112, (t - st) / 0.7, hw=v.get("hw"))
    return fr


def paper():
    return view(ld("t_paper"), 1.0, .5, .5)


def title(fr, v, t, words, x=110, y=360, size=120):
    st = wt(words, v["at"]) if v.get("at") else 0.1
    if v.get("kick"):
        text_block(fr, [v["kick"]], (x, y - 85), 50, (t - 0.05) / 0.6, color=INK, shadow=False, wt_=700)
    text_block(fr, v["title"], (x, y), size, (t - st) / 0.7, color=INK, shadow=False)


def f_engr(b, v, t, T, words):
    fr = view(ld(v["img"]), v.get("z", 1.02) + 0.06 * t / T, v.get("fx", 0.55), 0.5)
    title(fr, v, t, words)
    return fr


POS = [(0, -1), (1, 0), (0, 1), (-1, 0)]
NAMES = ["문제 고르기", "코드 짜기", "실험·결과", "다음 모델"]


def f_loop(b, v, t, T, words):
    fr = paper(); d = ImageDraw.Draw(fr, "RGBA")
    cx, cy, r = 1240, 540, 300
    # 고리 화살표
    prog = ease(t / 1.0) if b["id"] == "b07" else 1
    d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * prog, fill=(*INK, 200), width=7)
    for k in range(4):
        ang = math.radians(-90 + 90 * k + 45)
        ax, ay = cx + r * math.cos(ang), cy + r * math.sin(ang)
        tg = ang + math.pi / 2; s = 22
        d.polygon([(ax + s * math.cos(tg), ay + s * math.sin(tg)), (ax + s * math.cos(tg + 2.5), ay + s * math.sin(tg + 2.5)),
                   (ax + s * math.cos(tg - 2.5), ay + s * math.sin(tg - 2.5))], fill=INK)
    act = None
    if v.get("tour"):
        ts = [wt(words, w) for w in v["tour"]]
        act = max([i for i, s in enumerate(ts) if t >= s - 0.1], default=None)
        if t > ts[-1] + 1.6:
            act = None
    if v.get("focus") is not None:
        act = v["focus"]
    fb, fs = font(46, 800), font(36, 700)
    for k, (dx, dy) in enumerate(POS):
        x, y = cx + dx * r, cy + dy * r
        on = act is None or act == k
        own = v["own"][k]
        col = RED if own == "AI" else NAVYB if own == "사람" else (120, 112, 100)
        sc = 1.12 if act == k else 1.0
        w2, h2 = 150 * sc, 62 * sc
        d.rounded_rectangle([x - w2, y - h2, x + w2, y + h2], 14, fill=(*CREAM, 255) if on else (*CREAM, 200),
                            outline=(*INK, 255 if on else 90), width=4)
        d.text((x, y - 18 * sc), NAMES[k], font=fb, fill=(*INK, 255 if on else 90), anchor="mm")
        if own:
            e = back(min(max((t - 0.2 - 0.15 * k) / 0.3, 0), 1))
            bw = 70 if own != "?" else 46
            d.rounded_rectangle([x - bw * e, y + 18, x + bw * e, y + 58], 10, fill=(*col, 255))
            if e > 0.6:
                d.text((x, y + 38), own, font=fs, fill=(255, 255, 255), anchor="mm")
    if v.get("title"):
        title(fr, v, t, words, x=110, y=430, size=104)
    return fr


def f_bars(b, v, t, T, words):
    fr = paper(); d = ImageDraw.Draw(fr)
    title(fr, v, t, words, x=110, y=400, size=104)
    base, top, x0 = 860, 260, 1000
    for i, (name, val, col) in enumerate(v["bars"]):
        e = ease((t - 0.3 - i * 0.6) / 1.0); x = x0 + i * 330; hgt = (base - top) * val / 100 * e
        d.rectangle([x, base - hgt, x + 220, base], fill=col)
        d.text((x + 110, base + 40), name, font=font(40, 700), fill=INK, anchor="mm")
        if e > 0:
            d.text((x + 110, base - hgt - 50), f"{round(val * e)}%", font=font(80, 900), fill=col, anchor="mm")
    d.line([x0 - 40, base, x0 + 620, base], fill=INK, width=4)
    return fr


def f_docw(b, v, t, T, words):
    wood = view(ld("t_wood"), 1.0, .5, .5)
    # 원문(형광펜 포함)을 종이처럼: render.frame_doc 의 줌 화면을 작게 기울여 올림
    inner = R.frame_doc({"vis": {"img": v["img"], "focus": 0}}, t, T, words)
    pw, ph = 1500, 844
    pg = inner.resize((pw, ph), Image.LANCZOS).convert("RGBA")
    pg = pg.rotate(-1.6, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", pg.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), mask=pg.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    e = ease(t / 0.5); ox, oy = 330, int(60 + (1 - e) * 60)
    wood = wood.convert("RGBA"); wood.alpha_composite(sh, (ox + 18, oy + 26)); wood.alpha_composite(pg, (ox, oy))
    fr = wood.convert("RGB")
    text_block(fr, [v["kick"]], (70, 690), 54, (t - 0.1) / 0.5, wt_=800, hw=v["kick"], boxcol=(20, 20, 24))
    if v.get("big"):
        text_block(fr, [v["big"]], (70, 780), 86, (t - 0.9) / 0.6, hw=v["big"])
    return fr


FB = {"photo": f_photo, "engr": f_engr, "loop": f_loop, "bars": f_bars, "docw": f_docw}


def draw_sub_b(fr, line):
    f = font(56, 700); d = ImageDraw.Draw(fr)
    w = d.textlength(line, font=f)
    d.text(((W - w) / 2, HH - 140), line, font=f, fill=(255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0))


rng = np.random.default_rng(5)
GR = [rng.normal(0, 4, (HH // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1) for _ in range(3)]
yy, xx = np.mgrid[0:HH, 0:W]
BAND = (1 - 0.45 * ((yy - (HH - 220)) / 220).clip(0, 1) ** 1.3)[..., None]


def fin(fr, n):
    return (np.asarray(fr).astype(np.float32) * BAND + GR[n % 3]).clip(0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("beats"); ap.add_argument("out")
    ap.add_argument("--only", default=""); ap.add_argument("--frames", type=int, default=0)
    a = ap.parse_args()
    beats = json.loads(Path(a.beats).read_text(encoding="utf-8"))["beats"]
    if a.only:
        beats = [b for b in beats if b["id"] in a.only.split(",")]
    wav = R.H / "voice_b.wav"; durs, timing = R.build_audio(beats, wav)

    def make(b, t, T, n):
        words = timing[b["id"]]["words"]; v = VIS_B[b["id"]]
        fr = FB[v["t"]](b, v, t, T, words)
        subs = chunks(b["text"], words); line = [s for s in subs if s[0] <= t + 0.05]
        if line and t < T - R.GAP + 0.1:
            draw_sub_b(fr, line[-1][1])
        return fin(fr, n)

    if a.frames:
        od = Path(a.out); od.mkdir(exist_ok=True)
        for b, T in zip(beats, durs):
            for k in range(a.frames):
                t = T * (k + 0.7) / (a.frames + 0.2)
                Image.fromarray(make(b, t, T, k)).save(od / f"{b['id']}_{k}.jpg", quality=85)
        return
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{HH}", "-r", str(FPS), "-i", "-",
                           "-i", str(wav), "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-shortest", a.out], stdin=subprocess.PIPE)
    n = 0
    for b, T in zip(beats, durs):
        for i in range(round(T * FPS)):
            ff.stdin.write(make(b, i / FPS, T, n).tobytes()); n += 1
        print(b["id"], flush=True)
    ff.stdin.close(); ff.wait(); print("→", a.out, n / FPS)


if __name__ == "__main__":
    main()
