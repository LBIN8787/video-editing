"""시장 편 구간 — A/B 두 스타일. python render_m.py <beats.json> A|B <out.mp4|frames> [--only ..] [--frames N]"""
import json, math, argparse, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
import render as R
import render_b as RB
from render import W, HH, FPS, font, ease, back, view, wt, chunks

H = R.H
R.IMG = H / "img_m"; R.VOX = H / "voice_m"
_c = {}


def ldb(name):
    p = next(q for q in [H / "imgb_m" / f"{name}.png", H / "imgb" / f"{name}.png"] if q.exists())
    if p not in _c:
        im = Image.open(p).convert("RGB"); s = max(2400 / im.width, 1350 / im.height)
        _c[p] = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    return _c[p]


RB.ld = ldb
STOCKS, SLABEL = None, None


# ---------------------------------------------------------------- 공통: 주가 막대(위아래로 갈림)
def div(fr, v, t, theme):
    d = ImageDraw.Draw(fr, "RGBA")
    up, dn, ink, sub = ((63, 224, 197), (240, 110, 90), (246, 240, 228), (150, 170, 200)) if theme == "A" else \
        ((38, 120, 90), RB.RED, RB.INK, (110, 100, 90))
    x0, cx, row = 560, 1180, 118
    top = 290
    d.line([cx, top - 30, cx, top + row * 5 - 20], fill=(*ink, 160), width=3)
    frm = v.get("from", 0)
    for i, (name, val) in enumerate(STOCKS[:v["upto"]]):
        e = 1.0 if i < frm else ease((t - 0.25 - (i - frm) * 0.45) / 0.8)
        y = top + i * row
        d.text((x0 - 20, y + 20), name, font=font(48, 800), fill=(*ink, 255), anchor="rm")
        L = abs(val) / 85 * 560 * e
        col = up if val > 0 else dn
        if val < 0:
            d.rectangle([cx - L, y, cx, y + 62], fill=col)
            d.text((cx - L - 18, y + 31), f"{round(val * e)}%", font=font(52, 900), fill=col, anchor="rm") if e > 0.05 else None
        else:
            d.rectangle([cx, y, cx + L, y + 62], fill=col)
            d.text((cx + L + 18, y + 31), f"+{round(val * e)}%", font=font(52, 900), fill=col, anchor="lm") if e > 0.05 else None
    d.text((x0 - 20, top + row * 5 + 10), SLABEL, font=font(28, 500), fill=(*sub, 255), anchor="lm") if False else \
        d.text((W // 2, top + row * 5 + 20), SLABEL, font=font(28, 500), fill=(*sub, 255), anchor="mm")
    return fr


def a_div(b, v, t, T, words):
    bg = view(R.load("a_split"), 1.1, .5, .5)
    from PIL import ImageFilter
    bg = Image.blend(bg.filter(ImageFilter.GaussianBlur(16)), Image.new("RGB", (W, HH), R.NAVY), 0.8)
    return div(bg, v, t, "A")


def b_div(b, v, t, T, words):
    fr = RB.paper()
    RB.title(fr, {"title": v["title"]}, t, words, x=110, y=100, size=80)
    return div(fr, v, t, "B")


# ---------------------------------------------------------------- B: 세 겹 고리
RING = [("① 좌석", 360), ("② 데이터", 250), ("③ 습관", 140)]


def b_rings(b, v, t, T, words):
    fr = RB.paper(); d = ImageDraw.Draw(fr, "RGBA")
    cx, cy = 1130, 560
    for i, (name, r) in enumerate(RING):
        e = ease((t - 0.1 - i * 0.18) / 0.5) if b["id"] == "m04" else 1
        if e <= 0:
            continue
        on = v["on"][i]; cr = i in v.get("crack", [])
        col = RB.RED if cr else (RB.NAVYB if on else (190, 180, 165))
        wd = 26 if on else 14
        if cr:  # 끊긴 고리
            for a0 in range(0, 360, 24):
                d.arc([cx - r, cy - r, cx + r, cy + r], a0, a0 + 13, fill=(*col, 255), width=wd)
        else:
            d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * e, fill=(*col, 255), width=wd)
        ang = math.radians(-25 + i * 25); px, py = cx + r * math.cos(ang), cy + r * math.sin(ang)
        lx, ly = cx + 420, cy - 150 + i * 150
        d.line([px, py, lx - 20, ly], fill=(*col, 200), width=3)
        tag = name + (" — 흔들림" if cr else "")
        d.text((lx, ly), tag, font=font(42, 800), fill=(*col, 255 if on or cr else 160), anchor="lm")
    d.ellipse([cx - 60, cy - 60, cx + 60, cy + 60], fill=RB.INK)
    d.text((cx, cy), "SW", font=font(44, 900), fill=RB.CREAM, anchor="mm")
    RB.title(fr, v, t, words, x=110, y=430, size=104)
    return fr


# ---------------------------------------------------------------- B: 사슬 (창고 + 규칙 → AI)
def box(d, x, y, w, h, label, col, a=255):
    d.rounded_rectangle([x, y, x + w, y + h], 16, fill=(*col, a), outline=(*RB.INK, a), width=4)
    d.text((x + w / 2, y + h / 2), label, font=font(56, 800), fill=(255, 255, 255, a), anchor="mm")


def b_chain(b, v, t, T, words):
    fr = RB.paper(); d = ImageDraw.Draw(fr, "RGBA")
    st = v["state"]
    wx, wy = 800, 600  # 창고
    e0 = ease((t - 0.2) / 0.5) if st == 0 else 1
    box(d, wx, wy, 520, 200, "창고 (데이터)", RB.NAVYB, int(255 * e0))
    rx, ry = wx + 80, wy - 170
    if st >= 1 or (st == 0 and t > 0.8):
        e1 = 1 if st >= 1 else ease((t - 0.8) / 0.5)
        if st == 2:
            mv = ease((t - wt(words, v.get("at", "옮겨"))) / 0.9)
            ax, ay = 1380, 360
            rx, ry = rx + (ax + 40 - rx) * mv, ry + (ay + 220 - ry) * mv
        box(d, rx, ry, 360, 140, "업무 규칙", RB.RED, int(255 * e1))
    if st == 2:
        ea = ease((t - 0.1) / 0.5)
        box(d, 1380, 360, 440, 200, "AI 에이전트", (38, 120, 90), int(255 * ea))
    RB.title(fr, v, t, words, x=110, y=430, size=104)
    return fr


def b_photo(b, v, t, T, words):
    fr = RB.f_photo(b, v, t, T, words)
    if v.get("kick"):
        RB.text_block(fr, [v["kick"]], (120, 240), 50, (t - 0.05) / 0.5, wt_=800, hw=v["kick"], boxcol=(20, 20, 24))
    return fr


FA = {"art": lambda b, v, t, T, w: R.frame_art({**b, "vis": v}, t, T, w), "div": lambda b, v, t, T, w: a_div(b, v, t, T, w)}
FB = {"photo": b_photo, "engr": RB.f_engr, "rings": b_rings, "chain": b_chain, "div": b_div}


def make(style, b, t, T, n, timing):
    words = timing[b["id"]]["words"]; v = b[style]
    if style == "A":
        fr = FA[v["type"]](b, v, t, T, words)
        if b.get("popA"):
            R.draw_pop(fr, b["popA"], t, words)
        subs = chunks(b["text"], words); line = [s for s in subs if s[0] <= t + 0.05]
        if line and t < T - R.GAP + 0.1:
            R.draw_sub(fr, line[-1][1], b.get("hi", []))
        return R.finish(fr, n)
    fr = FB[v["t"]](b, v, t, T, words)
    subs = chunks(b["text"], words); line = [s for s in subs if s[0] <= t + 0.05]
    if line and t < T - R.GAP + 0.1:
        RB.draw_sub_b(fr, line[-1][1])
    return RB.fin(fr, n)


def main():
    global STOCKS, SLABEL
    ap = argparse.ArgumentParser(); ap.add_argument("beats"); ap.add_argument("style"); ap.add_argument("out")
    ap.add_argument("--only", default=""); ap.add_argument("--frames", type=int, default=0)
    a = ap.parse_args()
    data = json.loads(Path(a.beats).read_text(encoding="utf-8"))
    STOCKS, SLABEL = data["stocks"], data["stocks_label"]
    beats = data["beats"]
    if a.only:
        beats = [b for b in beats if b["id"] in a.only.split(",")]
    wav = H / f"voice_m_{a.style}.wav"; durs, timing = R.build_audio(beats, wav)
    if a.frames:
        od = Path(a.out); od.mkdir(exist_ok=True)
        for b, T in zip(beats, durs):
            for k in range(a.frames):
                t = T * (k + 0.7) / (a.frames + 0.2)
                Image.fromarray(make(a.style, b, t, T, k, timing)).save(od / f"{b['id']}_{k}.jpg", quality=85)
        return
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{HH}", "-r", str(FPS), "-i", "-",
                           "-i", str(wav), "-c:v", "libx264", "-preset", "medium", "-crf", "24", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    n = 0
    for b, T in zip(beats, durs):
        for i in range(round(T * FPS)):
            ff.stdin.write(make(a.style, b, i / FPS, T, n, timing).tobytes()); n += 1
        print(b["id"], flush=True)
    ff.stdin.close(); ff.wait(); print("→", a.out, n / FPS)


if __name__ == "__main__":
    main()
