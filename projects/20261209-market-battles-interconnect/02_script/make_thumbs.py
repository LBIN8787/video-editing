"""연결 싸움 편 썸네일(칩 병목 편 make_thumbs.py 틀 그대로, 인물·문구만 교체) — 원래 설명: 칩 병목 편 썸네일 — 확정 스타일(ASIC 편 make_thumbs.py 그대로: Noto Sans KR Black·외곽선 없음·작은 이름 + 주어 붙은 주장 두 줄·왼쪽 정렬).
한 사람 + 그 사람의 주장 한 줄 (A/B/C 서로 다른 사람·사진). 원본 화면: Dwarkesh 팟캐스트 — 04_assets/thumb/ 의 정지 화면(영상에 쓴 인터뷰).
젠슨 황은 ASIC 편(jan_4)과 다른 장면. 실행: python projects/20261206-market-deep-chip-bottleneck/02_script/make_thumbs.py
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


def txt(im, xy, s, size, fill=WHITE, weight="Black", track=-0.04, hl=None, hl_fill=GOLD, shadow=True, main=True):
    f = font(size, weight)
    d = ImageDraw.Draw(im)
    adv = [d.textlength(c, font=f) + size * track for c in s]
    width = sum(adv) - size * track
    x, y = xy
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


def region(src, box):
    """원본 화면의 한 부분을 높이 720 으로 키워 오른쪽에 둔다"""
    s = Image.open(TH / src).convert("RGB").crop(box)
    w = int(s.width * H / s.height)
    s = grade(s.resize((w, H), Image.LANCZOS))
    bg = s.resize((W, H)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.4))
    bg.paste(s, (W - w, 0))
    return bg


def credit(im, s):
    txt(im, (24, H - 34), s, 17, fill=(175, 177, 185), weight="Medium", track=0, shadow=False, main=False)


def person(src, box, label, l1, l2, hl, hl_fill, cred, maxw=700):
    im = left_dark(region(src, box), start=0.66).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle([48, 214, 56, 252], fill=hl_fill)
    txt(im, (70, 206), label, 34, fill=GREY, weight="Bold", track=-0.02, main=False)
    size = 108
    while max(width_of(s, size) for s in (l1, l2)) > maxw:
        size -= 4
    txt(im, (44, 270), l1, size, track=-0.05)
    txt(im, (44, 270 + size * 1.18), l2, size, track=-0.05, hl=hl, hl_fill=hl_fill)
    credit(im, cred)
    return im.convert("RGB")


def thumb_a():
    return person("ullal.jpg", (0, 0, 1920, 2300), "아리스타 CEO 제이슈리 울랄", "랙 안 연결도", "이더넷으로 간다", "이더넷", GOLD,
                  "사진: Wikimedia Commons CC BY-SA 4.0 · 발언: 아리스타 3분기 콜 2026.11.03(보도)")


def thumb_b():
    return person("jh1.jpg", (0, 0, 1745, 2000), "엔비디아 주장 (CPO 스위치)", "광 모듈 한 포트가", "25W에서 5W로", "5W로", CRIMSON,
                  "사진: Wikimedia Commons CC BY 4.0 · 엔비디아 설명(회사 주장, 독립 측정 아님)")


def thumb_c():
    return person("jh2.jpg", (350, 150, 1920, 1550), "델오로 2026년 2분기 순위", "인피니밴드 엔비디아도", "이더넷은 2위", "2위", GOLD,
                  "사진: Wikimedia Commons CC BY 4.0 · 순위: Dell'Oro AI 백엔드 스위치 2026.09.03")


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
                 "note": "확정 스타일(Noto Black·외곽선 없음·주어+주장, 한 사람) — make_thumbs.py (연결 싸움)"}
    (OUT / "thumbnail_qa.json").write_text(json.dumps(qa, ensure_ascii=False, indent=1), encoding="utf-8")
    sheet = Image.new("RGB", (660 + 180, 3 * 370 + 10), (30, 30, 32))
    for i, im in enumerate(out):
        sheet.paste(im.resize((640, 360)), (0, 10 + i * 370))
        sheet.paste(im.resize((168, 94)), (660, 10 + i * 370))
    sheet.save(OUT / "thumbnail_preview.png")
    print(qa)
