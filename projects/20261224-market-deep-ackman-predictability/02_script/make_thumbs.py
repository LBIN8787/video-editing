"""애크먼 편 썸네일 A/B/C — 확정 스타일(Noto Sans KR Black · 외곽선 없음 · 작은 이름 + 주장 두 줄 · 왼쪽 정렬), 문구와 사진만 이 편으로.
python make_thumbs.py <사진 폴더> <NotoSansKR Black 글꼴> <저장 폴더>   (사진 thumb_A.jpg·B·C: 1920x1080 인터뷰 화면, 사람이 오른쪽에 오게 밀어 둠)"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
W, H = 1280, 720
SRC, NOTO, OUT = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); OUT.mkdir(parents=True, exist_ok=True)
GOLD, CRIMSON, WHITE, GREY = (246, 196, 38), (228, 62, 52), (250, 250, 250), (200, 202, 210)
CFG = json.loads((SRC / 'thumb.json').read_text('utf8')) if (SRC / 'thumb.json').exists() else {}   # {"A": {"box": [x0,y0,x1,y1], "shift": px}}


def width(s, size, track=-0.05):
    f = ImageFont.truetype(NOTO, size)
    return sum(f.getlength(c) + size * track for c in s) - size * track


def txt(im, xy, s, size, fill=WHITE, track=-0.05, hl='', hl_fill=GOLD):
    f = ImageFont.truetype(NOTO, size); hs = s.index(hl) if hl else -1
    for shadow in (True, False):
        layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer); x, y = xy
        for i, c in enumerate(s):
            col = hl_fill if hs >= 0 and hs <= i < hs + len(hl) else fill
            d.text((x + 2 * shadow, y + size * 0.06 * shadow), c, font=f, fill=(0, 0, 0, 190) if shadow else col)
            x += f.getlength(c) + size * track
        im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(size * 0.08)) if shadow else layer)


def make(k, l1, l2, hl, color):
    c = CFG.get(k, {}); s = Image.open(SRC / f'thumb_{k}.jpg').convert('RGB').crop(c.get('box', (480, 0, 1920, 1080)))
    s = s.resize((int(s.width * H / s.height), H), Image.LANCZOS)
    s = ImageEnhance.Color(ImageEnhance.Contrast(s).enhance(1.12)).enhance(1.06).filter(ImageFilter.UnsharpMask(2, 90, 2))
    im = s.resize((W, H)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.4)); im.paste(s, (W - s.width + c.get('shift', 0), 0))
    m = Image.new('L', (W, H)); d = ImageDraw.Draw(m)
    for i in range(W):
        d.line([(i, 0), (i, H)], fill=int(230 * max(0, min(1, (1 - i / (W * 0.62)) * 1.25))))
    im = Image.composite(Image.new('RGB', (W, H), (10, 10, 13)), im, m).convert('RGBA')
    ImageDraw.Draw(im).rectangle([48, 214, 56, 252], fill=color)
    txt(im, (70, 208), '빌 애크먼 · 퍼싱스퀘어 CEO', 34, GREY, -0.02)
    size = 112
    while max(width(l1, size), width(l2, size)) > 680: size -= 4
    txt(im, (44, 266), l1, size); txt(im, (44, 266 + size * 1.18), l2, size, hl=hl, hl_fill=color)
    im.convert('RGB').save(OUT / f'thumbnail_{k}.png')
    return im.convert('RGB')


ims = [make('A', '싸진 엔비디아', '왜 안 샀나', '안 샀나', CRIMSON),
       make('B', '“5년 뒤 이익률', '알기 어렵다”', '어렵다', CRIMSON),
       make('C', '마이크로소프트는', '왜 들고 있나', '들고 있나', GOLD)]
sheet = Image.new('RGB', (960, 180 + 0), (0, 0, 0))
for i, im in enumerate(ims): sheet.paste(im.resize((320, 180), Image.LANCZOS), (320 * i, 0))   # 휴대폰 목록 크기
sheet.save(OUT / 'preview.png')
