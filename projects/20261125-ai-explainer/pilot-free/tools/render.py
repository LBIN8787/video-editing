"""자유 편집 시범 렌더러 — 박자마다 그 문장만을 위한 화면 + 얇은 공통 층(색·자막·질감).
python render.py <beats.json> <out.mp4> [--only b01,b02] [--frames 3]   (--frames: 박자마다 확인용 정지 화면만)"""
import json, math, sys, subprocess, wave, argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

H = Path(__file__).parent
IMG, VOX = H / "img", H / "voice"
W, HH, FPS, GAP = 1920, 1080, 30, 0.22
NAVY, MINT, MUST, PAPER, CORAL = (19, 34, 58), (63, 224, 197), (242, 190, 46), (246, 240, 228), (240, 110, 90)
FONT = "C:/Windows/Fonts/NotoSansKR-VF.ttf"
# 고리 그림의 네 칸 위치(그림 비율 좌표) — loop_empty 를 보고 맞춤
LOOP_K = {"top": (0.49, 0.2), "right": (0.84, 0.44), "bottom": (0.5, 0.74), "left": (0.16, 0.44), "all": (0.5, 0.5)}
DOC_RECTS = {  # 캡처 화면 픽셀 좌표 (x,y,w,h)
    "doc_rand_title": [[226, 145, 604, 235]],
    "doc_rand_agenda": [[596, 369, 397, 21], [510, 395, 292, 21]],
}


def font(size, wt=800):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([wt])
    except Exception:
        pass
    return f


def ease(x):  # easeInOutCubic
    x = min(max(x, 0), 1)
    return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2


def back(x):  # easeOutBack
    x = min(max(x, 0), 1); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


_cache = {}


def load(name, size=(2400, 1350)):
    if name in _cache:
        return _cache[name]
    p = next(q for q in [IMG / f"{name}.png", IMG / f"{name}.jpg"] if q.exists())
    im = Image.open(p).convert("RGB")
    s = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    _cache[name] = im
    return im


def view(im, zoom, cx, cy, rot=0.0):
    """그림의 (cx,cy) 비율 지점을 화면 가운데에, zoom 배로. (커버 기준 zoom=1)"""
    base = max(W / im.width, HH / im.height)
    s = base * zoom
    vw, vh = W / s, HH / s
    x0 = min(max(cx * im.width - vw / 2, 0), im.width - vw)
    y0 = min(max(cy * im.height - vh / 2, 0), im.height - vh)
    if rot:
        a = math.radians(rot); ca, sa = math.cos(a), math.sin(a)
        mx, my = x0 + vw / 2, y0 + vh / 2
        # 화면 (u,v) → 그림: 중심 기준 회전 후 스케일
        A = ca / s; B = -sa / s; D = sa / s; E = ca / s
        C = mx - A * W / 2 - B * HH / 2; F = my - D * W / 2 - E * HH / 2
        return im.transform((W, HH), Image.AFFINE, (A, B, C, D, E, F), Image.BICUBIC)
    return im.transform((W, HH), Image.AFFINE, (1 / s, 0, x0, 0, 1 / s, y0), Image.BICUBIC)


# ---------------------------------------------------------------- 화면 종류
def frame_art(b, t, T, words):
    v = b["vis"]; im = load(v["img"]); fx, fy = v["focus"] if "focus" in v else LOOP_K[v.get("k", "all")]
    p = t / T; mv = v.get("move", "push")
    if mv == "push":
        return view(im, 1.0 + 0.12 * ease(p * 0.9) + 0.02 * p, 0.5 + (fx - 0.5) * p, 0.5 + (fy - 0.5) * p)
    if mv == "pull":
        return view(im, 1.16 - 0.14 * ease(p), fx, fy)
    if mv == "pan_lr":
        return view(im, 1.22, 0.3 + 0.4 * p, 0.5)
    if mv == "spin":
        return view(im, 1.25 + 0.1 * p, 0.5, 0.5, rot=7 * p)
    if mv == "tour":
        stops = [(wt(words, s["at"]), s) for s in v["stops"]]
        pts = [(0.0, (0.5, 0.5, 1.02))] + [(st, (*LOOP_K[s["k"]], 1.0 if s["k"] == "all" else 1.75)) for st, s in stops]
        cur = pts[0][1]
        for i, (st, tgt) in enumerate(pts[1:], 1):
            if t >= st - 0.35:
                prev = pts[i - 1][1]; e = ease((t - st + 0.35) / 0.7)
                cur = tuple(prev[j] + (tgt[j] - prev[j]) * e for j in range(3))
        fr = view(im, cur[2], cur[0], cur[1])
        act = [(st, s) for st, s in stops if t >= st and s.get("label")]
        if act:
            st, s = act[-1]
            draw_label(fr, s["label"], (110, 110), (t - st) / 0.25)
        return fr
    return view(im, 1, .5, .5)


def frame_doc(b, t, T, words):
    v = b["vis"]; name = v["img"]
    shot = load(name, size=(1, 1)) if False else Image.open(next(q for q in [IMG / f"{name}.png", IMG / f"{name}.jpg"] if q.exists())).convert("RGB")
    rects = DOC_RECTS.get(name)
    if rects is None:
        d = json.loads((IMG / "docs.json").read_text(encoding="utf-8"))[name]
        rects = [[x * d["scale"] for x in r] for r in d["rects"]]
    # 강조 위치를 중심으로 천천히 다가감
    xs = [r[0] for r in rects] + [r[0] + r[2] for r in rects]; ys = [r[1] for r in rects] + [r[1] + r[3] for r in rects]
    cx, cy = (min(xs) + max(xs)) / 2 / shot.width, (min(ys) + max(ys)) / 2 / shot.height
    p = t / T
    # 형광펜: 줄마다 차례로
    hl = Image.new("L", shot.size, 0); dr = ImageDraw.Draw(hl)
    total = sum(r[2] for r in rects); prog = ease((t - 0.35) / 0.9) * total
    for r in rects:
        wv = min(r[2], max(prog, 0)); prog -= r[2]
        if wv > 0:
            pad = r[3] * 0.18
            dr.rectangle([r[0] - 4, r[1] - pad, r[0] + wv + 4, r[1] + r[3] + pad], fill=255)
    # 형광펜은 곱하기(글자는 그대로 검게) + 종이 톤
    m = np.asarray(hl).astype(np.float32)[..., None] / 255.0
    tint = 1 - m * (1 - np.array(MUST) / 255.0)
    arr = np.asarray(shot).astype(np.float32) * tint * (np.array(PAPER) / 255.0)
    shot = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    bw = max(xs) - min(xs); base = max(W / shot.width, HH / shot.height)
    zt = max(1.0, min(2.4, 1250 / (bw * base)))
    e = ease(p)
    fr = view(shot, zt * (0.8 + 0.2 * e), 0.5 + (cx - 0.5) * (0.7 + 0.3 * e), 0.5 + (cy - 0.5) * (0.7 + 0.3 * e))
    if v.get("label"):
        draw_label(fr, v["label"], (90, 120), ease((t - 0.2) / 0.4), small=True)
    return fr


def frame_bars(b, t, T, words):
    v = b["vis"]; bg = view(load(v["bg"]), 1.1, .5, .5).filter(ImageFilter.GaussianBlur(14))
    bg = Image.blend(bg, Image.new("RGB", (W, HH), NAVY), 0.72)
    d = ImageDraw.Draw(bg); f1, f2 = font(54, 700), font(110, 900)
    for i, (name, val, col) in enumerate(v["bars"]):
        y = 330 + i * 250; e = ease((t - 0.2 - i * 0.5) / 1.1)
        c = MINT if col == "accent" else MUST
        d.text((220, y - 70), name, font=f1, fill=PAPER)
        d.rounded_rectangle([220, y, 220 + 1100, y + 90], 18, fill=(40, 58, 88))
        if e > 0:
            d.rounded_rectangle([220, y, 220 + max(1100 * val / 100 * e, 30), y + 90], 18, fill=c)
            d.text((220 + 1100 + 50, y - 22), f"{round(val * e)}%", font=f2, fill=c)
    return bg


# ---------------------------------------------------------------- 공통 층
def wt(words, key):
    for w in words:
        if key.split()[0] in w["w"] or w["w"] in key.split()[0]:
            return w["t"]
    return 0.0


def draw_label(fr, text, xy, e, sub=None, small=False):
    if e <= 0:
        return
    f = font(46 if small else 78, 800); d = ImageDraw.Draw(fr)
    bb = d.textbbox((0, 0), text, font=f); w, h = bb[2] - bb[0], bb[3] - bb[1]
    x, y = xy if xy else ((W - w) // 2, 150)
    s = back(e)
    box = Image.new("RGBA", (w + 70, h + (60 if not sub else 110)), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
    bd.rounded_rectangle([0, 0, box.width - 1, box.height - 1], 22, fill=(*NAVY, 235), outline=MINT, width=4)
    bd.text((35, 22 - bb[1]), text, font=f, fill=PAPER)
    if sub:
        bd.text((35, h + 40), sub, font=font(36, 500), fill=MINT)
    box = box.resize((max(1, int(box.width * s)), max(1, int(box.height * s))), Image.LANCZOS)
    fr.paste(box, (x + (w + 70 - box.width) // 2, y), box)


def draw_pop(fr, pop, t, words):
    st = wt(words, pop["at"]); e = (t - st) / 0.28
    if e <= 0:
        return
    if pop.get("style") == "label":
        draw_label(fr, pop["text"], None, min(e, 1), sub=pop.get("sub"))
        return
    s = back(min(e, 1)); f = font(int(250 * s), 900); d = ImageDraw.Draw(fr)
    bb = d.textbbox((0, 0), pop["text"], font=f); w = bb[2] - bb[0]
    x, y = W - w - 140, 120
    d.text((x + 10, y + 12), pop["text"], font=f, fill=NAVY)
    d.text((x, y), pop["text"], font=f, fill=MINT, stroke_width=6, stroke_fill=NAVY)


def chunks(text, words, maxc=24):
    out, cur = [], []
    for w in words:
        if cur and len(" ".join(x["w"] for x in cur + [w])) > maxc:
            out.append(cur); cur = []
        cur.append(w)
        if w["w"].endswith((".", ",", "?")) and len(" ".join(x["w"] for x in cur)) > 10:
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return [(c[0]["t"], " ".join(x["w"] for x in c)) for c in out]


def draw_sub(fr, line, hi):
    f = font(58, 800); d = ImageDraw.Draw(fr)
    spans = []  # 강조 구간
    for h in hi:
        i = line.find(h)
        if i >= 0:
            spans.append((i, i + len(h)))
    bb = d.textbbox((0, 0), line, font=f); w = bb[2] - bb[0]
    x, y = (W - w) // 2, HH - 150
    pos = 0
    while pos < len(line):
        sp = next((s for s in spans if s[0] == pos), None)
        end = sp[1] if sp else min([s[0] for s in spans if s[0] > pos] + [len(line)])
        seg = line[pos:end]
        d.text((x, y), seg, font=f, fill=MUST if sp else (255, 255, 255), stroke_width=7, stroke_fill=(10, 16, 28))
        x += d.textlength(seg, font=f); pos = end


rng = np.random.default_rng(3)
GRAIN = [rng.normal(0, 7, (HH // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1) for _ in range(4)]
yy, xx = np.mgrid[0:HH, 0:W]
VIG = (1 - 0.28 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - HH / 2) / (HH / 2)) ** 2) ** 1.4).clip(0.6, 1)[..., None]
BAND = (1 - 0.68 *((yy - (HH - 260)) / 260).clip(0, 1) ** 1.2)[..., None]  # 자막 뒤 아래쪽 어둡게
VIG = VIG * BAND


def finish(fr, n):
    a = np.asarray(fr).astype(np.float32)
    a = a * VIG + GRAIN[n % 4]
    return a.clip(0, 255).astype(np.uint8)


# ---------------------------------------------------------------- 소리
def build_audio(beats, out_wav):
    timing = json.loads((VOX / "timing.json").read_text(encoding="utf-8"))
    pcm, durs = [], []
    for b in beats:
        wv = VOX / f"{b['id']}.wav"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(VOX / f"{b['id']}.mp3"), "-ac", "1", "-ar", "48000", str(wv)], check=True)
        with wave.open(str(wv)) as r:
            x = np.frombuffer(r.readframes(r.getnframes()), np.int16)
        x = np.concatenate([x, np.zeros(int(48000 * GAP), np.int16)])
        pcm.append(x); durs.append(len(x) / 48000)
    with wave.open(str(out_wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(np.concatenate(pcm).tobytes())
    return durs, timing


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("beats"); ap.add_argument("out")
    ap.add_argument("--only", default=""); ap.add_argument("--frames", type=int, default=0)
    a = ap.parse_args()
    beats = json.loads(Path(a.beats).read_text(encoding="utf-8"))["beats"]
    if a.only:
        beats = [b for b in beats if b["id"] in a.only.split(",")]
    wav = H / "voice.wav"; durs, timing = build_audio(beats, wav)
    F = {"art": frame_art, "doc": frame_doc, "bars": frame_bars}
    if a.frames:
        od = Path(a.out); od.mkdir(exist_ok=True)
        for b, T in zip(beats, durs):
            words = timing[b["id"]]["words"]; subs = chunks(b["text"], words)
            for k in range(a.frames):
                t = T * (k + 0.7) / (a.frames + 0.2)
                fr = F[b["vis"]["type"]](b, t, T, words)
                if b.get("pop"): draw_pop(fr, b["pop"], t, words)
                line = [s for s in subs if s[0] <= t + 0.05]
                if line: draw_sub(fr, line[-1][1], b.get("hi", []))
                Image.fromarray(finish(fr, k)).save(od / f"{b['id']}_{k}.jpg", quality=85)
        print("frames →", od); return
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{HH}", "-r", str(FPS), "-i", "-",
                           "-i", str(wav), "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-shortest", a.out], stdin=subprocess.PIPE)
    n = 0
    for b, T in zip(beats, durs):
        words = timing[b["id"]]["words"]; subs = chunks(b["text"], words); f = F[b["vis"]["type"]]
        for i in range(round(T * FPS)):
            t = i / FPS
            fr = f(b, t, T, words)
            if i < 5:  # 박자 바뀔 때 짧은 펀치
                k = 1 + 0.035 * (1 - i / 5); fr = fr.resize((int(W * k), int(HH * k)), Image.BILINEAR).crop(
                    (int((W * k - W) / 2), int((HH * k - HH) / 2), int((W * k - W) / 2) + W, int((HH * k - HH) / 2) + HH))
            if b.get("pop"): draw_pop(fr, b["pop"], t, words)
            line = [s for s in subs if s[0] <= t + 0.05]
            if line and t < T - GAP + 0.1: draw_sub(fr, line[-1][1], b.get("hi", []))
            ff.stdin.write(finish(fr, n).tobytes()); n += 1
        print(b["id"], f"{T:.1f}s", flush=True)
    ff.stdin.close(); ff.wait()
    print("→", a.out, n / FPS, "초")


if __name__ == "__main__":
    main()
