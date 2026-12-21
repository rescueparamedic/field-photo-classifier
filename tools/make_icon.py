# -*- coding: utf-8 -*-
"""A안 아이콘(검은 둥근 사각형 + 흰 사진 + 아래 세 줄)을 여러 크기로 그려 assets/app_icon.ico, app_icon.png로 저장."""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "assets")


def draw(size, detail):
    s = 4  # 4배로 그린 뒤 줄여서 가장자리를 부드럽게
    W = 256 * s
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    k = lambda v: int(v * s)  # noqa: E731
    d.rounded_rectangle((k(8), k(8), k(248), k(248)), radius=k(56), fill="#111111")
    if detail == "tiny":
        d.rounded_rectangle((k(48), k(60), k(208), k(196)), radius=k(22), fill="#FFFFFF")
    else:
        d.rounded_rectangle((k(62), k(70), k(194), k(174)), radius=k(18), fill="#FFFFFF")
        mount = Image.new("L", (W, W), 0)
        md = ImageDraw.Draw(mount)
        md.polygon([(k(62), k(160)), (k(106), k(122)), (k(132), k(144)), (k(158), k(120)), (k(194), k(152)), (k(194), k(174)), (k(62), k(174))], fill=255)
        photo = Image.new("L", (W, W), 0)
        ImageDraw.Draw(photo).rounded_rectangle((k(62), k(70), k(194), k(174)), radius=k(18), fill=255)
        from PIL import ImageChops
        im.paste((17, 17, 17, 255), mask=ImageChops.multiply(mount, photo))
        if detail == "full":
            d.ellipse((k(86), k(92), k(110), k(116)), fill="#111111")
            d.rounded_rectangle((k(62), k(190), k(100), k(200)), radius=k(5), fill="#FFFFFF")
            d.rounded_rectangle((k(109), k(190), k(147), k(200)), radius=k(5), fill="#9A9A9A")
            d.rounded_rectangle((k(156), k(190), k(194), k(200)), radius=k(5), fill="#555555")
        else:
            d.rounded_rectangle((k(62), k(188), k(194), k(200)), radius=k(6), fill="#A8A8A8")
    return im.resize((size, size), Image.LANCZOS)


def main():
    os.makedirs(OUT, exist_ok=True)
    plan = [(256, "full"), (128, "full"), (64, "full"), (48, "mid"), (40, "mid"), (32, "mid"), (24, "tiny"), (20, "tiny"), (16, "tiny")]
    images = [draw(sz, det) for sz, det in plan]
    images[0].save(os.path.join(OUT, "app_icon.ico"), format="ICO", sizes=[(i.width, i.height) for i in images], append_images=images[1:])
    images[0].save(os.path.join(OUT, "app_icon.png"))
    preview = Image.new("RGBA", (256 + 16 + 64 + 16 + 48 + 16 + 32 + 16 + 16 + 32, 288), (236, 236, 233, 255))
    x = 16
    for img in (images[0], images[2], images[3], images[5], images[8]):
        preview.paste(img, (x, 272 - img.height), img)
        x += img.width + 16
    preview.save(os.path.join(OUT, "app_icon_preview.png"))
    print("saved", [i.size for i in images])


if __name__ == "__main__":
    main()
