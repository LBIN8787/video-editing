"""스카이다이브 학습형 재제작 편 썸네일 (2026-12-19, 17일 편 틀 그대로, B 는 이 영상의 학습판 화면) — 확정 스타일(소처 편 make_thumbs.py 틀: Noto Sans KR Black·외곽선 없음·작은 이름 + 주장 두 줄·왼쪽 정렬).
당사자 얼굴이 없는 제품 소식이라, 그림은 이 영상의 3D 장면(직접 만든 그래픽)과 OpenAI 발표 화면.
긍정·숫자 강조는 노랑, 부정·위험은 빨강.
실행: python projects/20261219-market-deep-skydive-learn/02_script/make_thumbs.py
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


def txt(im, xy, s, size, fill=WHITE, weight="Black", track=-0.04, hl=None, hl_fill=GOLD, main=True):
    f = font(size, weight)
    d = ImageDraw.Draw(im)
    adv = [d.textlength(c, font=f) + size * track for c in s]
    width = sum(adv) - size * track
    x, y = xy
    hs = s.index(hl) if hl and hl in s else -1
    cols = [hl_fill if hs >= 0 and hs <= i < hs + len(hl) else fill for i in range(len(s))]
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
    if main:
        BOXES.append((x, y + size * 0.15, x + width, y + size * 1.15))


def width_of(s, size, track=-0.05):
    f = font(size)
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    return sum(d.textlength(c, font=f) + size * track for c in s) - size * track


def grade(im):
    im = ImageEnhance.Contrast(im).enhance(1.12)
    im = ImageEnhance.Color(im).enhance(1.08)
    return im.filter(ImageFilter.UnsharpMask(2, 90, 2))


def left_dark(im, start=0.6, strength=0.92):
    m = Image.new("L", im.size, 0)
    dm = ImageDraw.Draw(m)
    for i in range(W):
        t = 1 - i / (W * start)
        dm.line([(i, 0), (i, H)], fill=int(255 * strength * max(0, min(1, t * 1.25))))
    return Image.composite(Image.new("RGB", im.size, (10, 12, 18)), im, m)


def plate(src, box, shift=0):
    """그림의 한 부분(box, 원본 비율)을 높이 720 으로 키워 오른쪽에 붙이고, 나머지는 같은 그림을 흐려 채운다"""
    s = Image.open(TH / src).convert("RGB")
    if box:
        s = s.crop(tuple(int(v * s.width) if i % 2 == 0 else int(v * s.height) for i, v in enumerate(box)))
    w = int(s.width * H / s.height)
    s = grade(s.resize((w, H), Image.LANCZOS))
    bg = s.resize((W, H)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.4))
    bg.paste(s, (W - w + shift, 0))
    return bg


def card(src, box, shift, label, l1, l2, hl, hl_fill, cred, l1_hl=None, maxw=700):
    im = left_dark(plate(src, box, shift)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle([48, 190, 56, 228], fill=hl_fill)
    txt(im, (70, 182), label, 34, fill=GREY, weight="Bold", track=-0.02, main=False)
    size = 116
    while max(width_of(s, size) for s in (l1, l2)) > maxw:
        size -= 4
    txt(im, (44, 250), l1, size, track=-0.05, hl=l1_hl, hl_fill=GOLD)
    txt(im, (44, 250 + size * 1.18), l2, size, track=-0.05, hl=hl, hl_fill=hl_fill)
    txt(im, (24, H - 34), cred, 17, fill=(175, 177, 185), weight="Medium", track=0, main=False)
    return im.convert("RGB")


# 상자는 원본 크기에 대한 비율 (x0, y0, x1, y1)
THUMBS = {
    # 숫자 대비: 클릭은 17배인데 대기는 그대로 (영상 S06·S07·S11)
    "A": lambda: card("S11_clean.png", (0.40, 0.22, 1.0, 0.80), 160, "오픈AI 스카이다이브",
                      "클릭은 17배", "대기는 그대로", "그대로", CRIMSON, "그림: 이 영상의 3D 장면(가상)", l1_hl="17배"),
    # 따라가는 한 건의 끝: 돈은 검사 서비스 → 서버 순 (영상 S17)
    "B": lambda: card("S17_clean.png", (0.30, 0.27, 1.0, 0.82), 80, "주문 확인 한 건을 따라가 보니",
                      "AI 돈은", "누가 먼저 버나?", "먼저", GOLD, "그림: 이 영상의 3D 장면(가상)"),
    # 사건 화면: 발표 + 누가 먼저 (영상 S01, 처음 질문)
    "C": lambda: card("sky1.png", (0.16, 0.0, 1.0, 1.0), 120, "GPT-6.3 아스트라 · 스카이다이브",
                      "AI가 빨라지면", "누가 먼저 버나", "먼저", GOLD, "화면: OpenAI 「Meet Skydive」 2026.12.14"),
}

if __name__ == "__main__":
    qa, out = {}, []
    for k, fn in THUMBS.items():
        BOXES.clear()
        im = fn()
        im.save(OUT / f"thumbnail_{k}.png")
        out.append(im)
        small = min((b[3] - b[1]) for b in BOXES) * 168 / W
        clash = [b for b in BOXES if b[2] > W - 200 and b[3] > H - 90]
        qa[k] = {"timestamp_overlap": bool(clash), "smallest_text_px_at_168w": round(small, 1), "ok": not clash and small >= 6}
    (OUT / "thumbnail_qa.json").write_text(json.dumps(qa, ensure_ascii=False, indent=1), encoding="utf-8")
    sheet = Image.new("RGB", (660 + 180, 3 * 370 + 10), (30, 30, 32))
    for i, im in enumerate(out):
        sheet.paste(im.resize((640, 360)), (0, 10 + i * 370))
        sheet.paste(im.resize((168, 94)), (660, 10 + i * 370))
    sheet.save(OUT / "thumbnail_preview.png")
    print(qa)
