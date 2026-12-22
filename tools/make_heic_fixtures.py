# -*- coding: utf-8 -*-
"""테스트용 HEIC 묶음(tests/heic_fixtures.zip) 만들기. 도형 그림이며 실제 현장 사진이 아님.
쓰기 부품 pillow-heif가 필요하므로 별도 가상환경에서만 실행(설치 파일에는 넣지 않음)."""
import io
import os
import random
import zipfile
from datetime import datetime, timedelta

import pillow_heif
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def scene(angle, seed, blur):
    r, j = random.Random(angle), random.Random(1000 + seed)
    im = Image.new("RGB", (440, 440), tuple(r.randrange(90, 250) for _ in range(3)))
    d = ImageDraw.Draw(im)
    for _ in range(14):
        x, y = r.randrange(390), r.randrange(390)
        d.rectangle((x, y, x + r.randrange(20, 120), y + r.randrange(20, 120)), fill=tuple(r.randrange(256) for _ in range(3)))
    x, y = j.randrange(5, 35), j.randrange(5, 35)
    im = ImageEnhance.Brightness(im.rotate(j.uniform(-2, 2)).crop((x, y, x + 400, y + 400))).enhance(j.uniform(0.88, 1.12))
    return im.filter(ImageFilter.GaussianBlur(9)) if blur else im


def main():
    pillow_heif.register_heif_opener()
    t, number = datetime(2026, 12, 3, 10, 0, 0), 1201
    with zipfile.ZipFile(os.path.join(ROOT, "tests", "heic_fixtures.zip"), "w") as z:
        for angle in range(3):
            for shot in range(4):  # 같은 앵글은 8초 간격, 다음 앵글은 4초 만에: 시간만으로는 틀리는 경우. 앵글마다 두 번째 컷은 흐림
                exif = Image.Exif()
                exif[0x0132] = t.strftime("%Y:%m:%d %H:%M:%S")
                out = io.BytesIO()
                scene(angle, number, shot == 1).save(out, format="HEIF", quality=60, exif=exif)
                z.writestr(f"{angle}/IMG_{number}.HEIC", out.getvalue())
                number += 1
                t += timedelta(seconds=8 if shot < 3 else 4)


if __name__ == "__main__":
    main()
