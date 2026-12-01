"""AI 시대 소프트웨어 해자 편 썸네일 — 확정 스타일(광학 편 make_thumbs.py 그대로: Noto Sans KR Black·외곽선 없음·작은 이름 + 주어 붙은 주장 두 줄·왼쪽 정렬).
원본 화면: Salesforce 공식(드림포스 2026.09.15, 같은 주장 반복 대담) 젠슨 황, Bg2 Pod(2024.12.12) 사티아 나델라 — 04_assets/thumb/ 의 정지 화면.
실행: python projects/20261130-market-deep-ai-moat/02_script/make_thumbs.py
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

W, H = 1280, 720
PROJ = Path(__file__).resolve().parent.parent
TH = PROJ / "04_assets" / "thumb"
OUT = PROJ / "05_edit"
NOTO = r"C:\Windows\Fonts\NotoSansKR-VF.ttf"
GOLD, CRIMSON, WHITE, GREY = (246, 196, 38), (228, 62, 52), (250, 250, 250), (200, 202, 210)
BOXES = []


def font(size, weight="Black"):
    f = ImageFont.truetype(NOTO, size)
    f.set_variation_by_name(weight)
    return f


def txt(im, xy, s, size, fill=WHITE, weight="Black", track=-0.04, hl=None, hl_fill=GOLD, shadow=True, main=True, anchor="l"):
    f = font(size, weight)
    d = ImageDraw.Draw(im)
    adv = [d.textlength(c, font=f) + size * track for c in s]
    width = sum(adv) - size * track
    x, y = xy
    if anchor == "c":
        x -= width / 2
    hs = s.index(hl) if hl and hl in s else -1
    cols = [hl_fill if hs >= 0 and hs <= i < hs + len(hl) else fill for i in range(len(s))]
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ds = ImageDraw.Draw(sh)
        cx = x
        for c, a in zip(s, adv):
            ds.text((cx + 2, y + size * 0.06), c, font=f, fill=(0, 0, 0, 190))
            cx += a
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(size * 0.08)))
        d = ImageDraw.Draw(im)
    cx = x
    for c, a, col in zip(s, adv, cols):
        d.text((cx, y), c, font=f, fill=col)
        cx += a
    bb = (x, y + size * 0.15, x + width, y + size * 1.15)
    if main:
        BOXES.append(bb)
    return bb


def width_of(s, size, track=-0.05):
    f = font(size)
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    return sum(d.textlength(c, font=f) + size * track for c in s) - size * track


def grade(im):
    im = ImageEnhance.Contrast(im).enhance(1.12)
    im = ImageEnhance.Color(im).enhance(1.06)
    return im.filter(ImageFilter.UnsharpMask(2, 90, 2))


def left_dark(im, start=0.62, strength=0.9):
    m = Image.new("L", im.size, 0)
    dm = ImageDraw.Draw(m)
    for i in range(W):
        t = 1 - i / (W * start)
        dm.line([(i, 0), (i, H)], fill=int(255 * strength * max(0, min(1, t * 1.25))))
    return Image.composite(Image.new("RGB", im.size, (10, 10, 13)), im, m)


def bottom_dark(im, start=0.42, strength=0.92):
    m = Image.new("L", im.size, 0)
    dm = ImageDraw.Draw(m)
    for j in range(im.size[1]):
        dm.line([(0, j), (im.size[0], j)], fill=int(255 * strength * max(0, (j / im.size[1] - start) / (1 - start)) ** 0.8))
    return Image.composite(Image.new("RGB", im.size, (10, 10, 13)), im, m)


def frame(src, crop):
    s = Image.open(TH / src).convert("RGB")
    if src.startswith("pg_"):   # 원본 화면 오른쪽 위 방송 로고는 흐리게 (남의 로고를 썸네일에 크게 싣지 않음)
        box = (1080, 0, 1280, 70)
        s.paste(s.crop(box).filter(ImageFilter.GaussianBlur(14)), box[:2])
    cw, ch = crop[2] - crop[0], crop[3] - crop[1]
    ext = s.resize((cw, ch)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.45))
    ext.paste(s, (-crop[0], -crop[1]))
    return grade(ext.resize((W, H), Image.LANCZOS))


def credit(im, s):
    txt(im, (24, H - 34), s, 17, fill=(175, 177, 185), weight="Medium", track=0, shadow=False, main=False)


def region(src, box):
    """원본 화면의 한 부분(방송 띠 위)을 높이 720 으로 키워 오른쪽에 둔다"""
    s = Image.open(TH / src).convert("RGB").crop(box)
    w = int(s.width * H / s.height)
    s = grade(s.resize((w, H), Image.LANCZOS))
    bg = s.resize((W, H)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.4))
    bg.paste(s, (W - w, 0))
    return bg


def person(src, box, label, l1, l2, hl, hl_fill, cred, maxw=700, hl1=None, hl1_fill=CRIMSON):
    im = left_dark(region(src, box), start=0.66).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle([48, 214, 56, 252], fill=hl_fill)
    txt(im, (70, 206), label, 34, fill=GREY, weight="Bold", track=-0.02, main=False)
    size = 108
    while max(width_of(s, size) for s in (l1, l2)) > maxw:
        size -= 4
    txt(im, (44, 270), l1, size, track=-0.05, hl=hl1, hl_fill=hl1_fill)
    txt(im, (44, 270 + size * 1.18), l2, size, track=-0.05, hl=hl, hl_fill=hl_fill)
    credit(im, cred)
    return im.convert("RGB")


CS = "화면: Salesforce 공식(드림포스) 2026.09.15"
J3_BOX = ("jensen3.jpg", (460, 0, 1100, 720))
BG = "화면: Bg2 Pod 2024.12.12"
J_BOX = ("jensen2.jpg", (400, 0, 1040, 720))   # 2판: 드림포스 대담 중 카메라를 보는 장면(5297초) — 1판(5128초, 관객석 어깨)은 뜬금없다는 사용자 의견
N_BOX = ("nadella.jpg", (320, 30, 950, 720))


def _box(t):
    src, box = t
    if box is None:
        w, h = Image.open(TH / src).size
        box = (0, 0, w, h)
    return src, box


B_BOX = ("benioff.jpg", (922, 112, 1272, 610))
CB = "화면: Salesforce 공식(드림포스) 2026.09.15 · 해자 기간: 모닝스타 2026.03"


def thumb_a():
    # 3판(12-01 사용자: "나델라가 해자가 무너진다 했으니 나델라로하죠 인물은") — '무너진다'를 말한 BG2 대담, C 와 다른 순간(6초 손을 든 설명)
    return person(*_box(("nadella2.jpg", (300, 0, 940, 720))), "마이크로소프트 CEO 사티아 나델라", "소프트웨어 해자,", "AI에 무너지나?", "무너지나?", CRIMSON, BG)


def thumb_b():
    # 모닝스타가 세 회사의 해자 기간 가정을 20년 → 10년으로 (F8) — 이 영상의 '전'
    return person(*_box(B_BOX), "세일즈포스 · 서비스나우 · 어도비", "소프트웨어 해자 수명", "20년→10년, 반토막", "반토막", CRIMSON, CB)


def thumb_c():
    # 같은 소프트웨어인데 정반대 (F5·F22, 2025.12.31 → 2026.11.27 종가)
    return person(*_box(N_BOX), "같은 소프트웨어, 올해 주가", "서비스나우 −39%", "크라우드스트라이크 +85%", "+85%", GOLD,
                  BG + " · 주가: 야후 파이낸스 종가 2025.12.31→2026.11.27", hl1="−39%", hl1_fill=CRIMSON)


if __name__ == "__main__":
    qa, out = {}, []
    for k, fn in (("A", thumb_a), ("B", thumb_b), ("C", thumb_c)):
        BOXES.clear()
        im = fn()
        im.save(OUT / f"thumbnail_{k}.png")
        out.append(im)
        small = min((b[3] - b[1]) for b in BOXES) * 168 / W
        clash = [b for b in BOXES if b[2] > W - 200 and b[3] > H - 90]
        qa[k] = {"timestamp_overlap": bool(clash), "smallest_text_px_at_168w": round(small, 1), "ok": not clash and small >= 6,
                 "note": "2판 — 해자를 암시하는 직관 문구(질문·반토막·정반대 숫자), 확정 스타일 그대로"}
    (OUT / "thumbnail_qa.json").write_text(json.dumps(qa, ensure_ascii=False, indent=1), encoding="utf-8")
    sheet = Image.new("RGB", (660 + 180, 3 * 370 + 10), (30, 30, 32))
    for i, im in enumerate(out):
        sheet.paste(im.resize((640, 360)), (0, 10 + i * 370))
        sheet.paste(im.resize((168, 94)), (660, 10 + i * 370))
    sheet.save(OUT / "thumbnail_preview.png")
    print(qa)
