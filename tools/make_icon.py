# -*- coding: utf-8 -*-
"""앱 아이콘(B안 '여러 폴더로 나누기': 흰 바탕 + 사진 한 장 -> 파랑·노랑·초록 폴더)을 여러 크기로 그려
assets/app_icon.ico, app_icon.png로 저장. 32 이하는 연결선과 폴더 탭을 뺀 단순한 그림."""
import base64
import os
import re
import textwrap
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "assets")
S = 4
W = 256 * S


def k(*v):
    return tuple(int(round(x * S)) for x in v)


def mask(fn):
    m = Image.new("L", (W, W), 0)
    fn(ImageDraw.Draw(m))
    return m


def rr(box, r, **kw):
    return mask(lambda d: d.rounded_rectangle(k(*box), radius=int(r * S), fill=255, **kw))


def grad(top, bottom, y0=0, y1=256):
    g = Image.new("RGB", (1, W))
    a, b = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (top, bottom)]
    for y in range(W):
        t = min(1, max(0, (y / S - y0) / (y1 - y0)))
        g.putpixel((0, y), tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3)))
    return g.resize((W, W))


def fill(im, m, top, bottom=None, y0=0, y1=256):
    im.paste(grad(top, bottom or top, y0, y1), mask=m)


def shadow(im, m, color, alpha, dy, blur, clip):
    sh = ImageChops.offset(m, 0, int(dy * S)).filter(ImageFilter.GaussianBlur(blur * S))
    sh = ImageChops.multiply(sh, clip).point(lambda v: int(v * alpha))
    im.paste(Image.new("RGB", (W, W), color), mask=sh)


def smooth_poly(pts, r):
    """모서리가 둥근 다각형."""
    m = mask(lambda d: d.polygon([k(*p) for p in pts], fill=255))
    m = m.filter(ImageFilter.GaussianBlur(r * S))
    return m.point(lambda v: 255 if v > 127 else 0)


def union(*ms):
    out = ms[0]
    for m in ms[1:]:
        out = ImageChops.lighter(out, m)
    return out


def scenery(im, box, clip, sky, hill1, hill2, sun, tiny):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    P = lambda a, b: (x0 + w * a, y0 + h * b)  # noqa: E731
    fill(im, clip, *sky, y0=y0, y1=y1)
    if not tiny:
        m = smooth_poly([P(.40, 1.3), P(.72, .42), P(1.15, 1.3)], 2)
        fill(im, ImageChops.multiply(m, clip), hill2)
    m = smooth_poly([P(-.15, 1.3), P(.34, .34), P(.86, 1.3)], 2)
    fill(im, ImageChops.multiply(m, clip), hill1)
    r = h * (.15 if tiny else .115)
    cx, cy = P(.78, .27)
    m = mask(lambda d: d.ellipse(k(cx - r, cy - r, cx + r, cy + r), fill=255))
    fill(im, ImageChops.multiply(m, clip), sun)


def folder(im, x, y, w, h, back, front, clip, tiny):
    fill(im, union(rr((x, y, x + w * .52, y + h * .5), h * .13), rr((x, y + h * .16, x + w, y + h), h * .14)), back)
    fill(im, rr((x, y + h * .32, x + w, y + h), h * .14), front)


def draw_icon(tiny):
    """색깔별로 나누기: 흰 바탕 + 사진 한 장 -> 세 폴더."""
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    tile = rr((8, 8, 248, 248), 56)
    fill(im, tile, "#D3DBE6")
    clip = rr((10, 10, 246, 246), 54)
    fill(im, clip, "#FFFFFF", "#EEF4FC")
    ph = (72, 36, 184, 120) if not tiny else (56, 32, 200, 126)
    card = rr(ph, 14)
    shadow(im, card, "#27496D", .28, 4, 6, clip)
    scenery(im, ph, card, ("#8CCBFF", "#5AAEFF"), "#FFFFFF", "#D6ECFF", "#FFD54A", tiny)
    cols = [("#1D6FE0", "#3D8BFF"), ("#E79A00", "#FFB826"), ("#159A60", "#27BD7B")]
    if tiny:
        for i, c in enumerate(cols):
            fill(im, rr((30 + i * 68, 146, 90 + i * 68, 216), 12), c[1])
    else:
        d = ImageDraw.Draw(im)
        ln = "#A9B8CA"
        d.line([k(128, 128), k(128, 158)], fill=ln, width=5 * S)
        d.line([k(63, 143), k(193, 143)], fill=ln, width=5 * S)
        for x in (63, 193):
            d.line([k(x, 143), k(x, 158)], fill=ln, width=5 * S)
            d.ellipse(k(x - 2.5, 140.5, x + 2.5, 145.5), fill=ln)
        for i, c in enumerate(cols):
            folder(im, 34 + i * 65, 164, 58, 50, c[0], c[1], clip, tiny)
    return im


def draw(size):
    return draw_icon(size <= 32).resize((size, size), Image.LANCZOS)


def embed():
    """가장 새 프로그램 파일 안의 APP_ICON_B64를 방금 만든 아이콘으로 바꿈(자동 업데이트로 함께 배포되도록)."""
    from make_release import newest_program
    path = newest_program()
    with open(os.path.join(OUT, "app_icon.ico"), "rb") as fh:
        text = "\n".join(textwrap.wrap(base64.b64encode(fh.read()).decode(), 160))
    with open(path, encoding="utf-8", newline="") as fh:
        source = fh.read()
    source, n = re.subn(r'(?m)^APP_ICON_B64 = """[^"]*"""', lambda _m: f'APP_ICON_B64 = """\n{text}\n"""', source)
    if n != 1:
        raise SystemExit("APP_ICON_B64를 찾지 못했습니다: " + path)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(source)
    print("프로그램에 넣음:", os.path.basename(path))


def main():
    os.makedirs(OUT, exist_ok=True)
    images = [draw(sz) for sz in (256, 128, 64, 48, 40, 32, 24, 20, 16)]
    images[0].save(os.path.join(OUT, "app_icon.ico"), format="ICO", sizes=[i.size for i in images], append_images=images[1:])
    images[0].save(os.path.join(OUT, "app_icon.png"))
    preview = Image.new("RGBA", (500, 288), (236, 236, 233, 255))
    x = 16
    for img in (images[0], images[2], images[3], images[5], images[8]):
        preview.paste(img, (x, 272 - img.height), img)
        x += img.width + 16
    preview.save(os.path.join(OUT, "app_icon_preview.png"))
    print("saved", [i.size for i in images])
    embed()


if __name__ == "__main__":
    main()
