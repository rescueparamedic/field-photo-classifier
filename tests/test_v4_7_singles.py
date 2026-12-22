# -*- coding: utf-8 -*-
"""v4.7 한 장씩 찍은 사진: 같은 앵글끼리 묶어 앞 폴더부터 1장씩, 흔들린 컷 제외, 연사 결과는 v4.6과 동일."""
import collections
import os
import random
import shutil
import sys
import tempfile
import unittest
from datetime import datetime, timedelta

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module  # noqa: E402

m = load_module("clf_v47", os.environ.get("CLF_UI_PATH") or os.path.join(ROOT, "photo_video_classifier_v4_7_singles.py"))
old = load_module("clf_v46_ref", os.path.join(ROOT, "photo_video_classifier_v4_6_icon.py"))
T0 = datetime(2026, 12, 3, 10, 0, 0)


def scene(angle, seed, blur=False):
    r, j = random.Random(angle), random.Random(1000 + seed)
    im = Image.new("RGB", (440, 440), tuple(r.randrange(90, 250) for _ in range(3)))
    d = ImageDraw.Draw(im)
    for _ in range(14):
        x, y = r.randrange(390), r.randrange(390)
        d.rectangle((x, y, x + r.randrange(20, 120), y + r.randrange(20, 120)), fill=tuple(r.randrange(256) for _ in range(3)))
    x, y = j.randrange(5, 35), j.randrange(5, 35)  # 다시 겨눠 찍어 조금 움직임 + 밝기 차이
    im = ImageEnhance.Brightness(im.rotate(j.uniform(-2, 2)).crop((x, y, x + 400, y + 400))).enhance(j.uniform(0.88, 1.12))
    return im.filter(ImageFilter.GaussianBlur(9)) if blur else im


class SingleShotTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v47_")
        self.n = 0

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def site(self, shots, exif=None):
        """shots: [(파일명, 앵글, 흐림)]"""
        self.n += 1
        src = os.path.join(self.tmp, f"site{self.n}")
        os.makedirs(src)
        self.truth = {}
        for i, (name, angle, blur) in enumerate(shots):
            kw = {}
            if exif:
                ex = Image.Exif()
                ex[0x0132] = exif[i].strftime("%Y:%m:%d %H:%M:%S")
                kw["exif"] = ex
            scene(angle, i, blur).save(os.path.join(src, name), quality=88, **kw)
            self.truth[name] = angle
        return src

    def classify(self, src, folders, mod=m):
        res = mod.classify_photo_video_files_engine(src, mod.ClassificationOptions(
            folder_count=folders, copy_mode=True, distribution_mode=mod.DISTRIBUTION_SMART))
        out = collections.defaultdict(list)
        for d in sorted(os.listdir(src)):
            p = os.path.join(src, d)
            if os.path.isdir(p):
                out[d] = sorted(os.listdir(p))
        return res, out

    def angles(self, out, folder):
        return sorted(self.truth[f] for f in out[folder])

    def shots(self, counts, name=lambda t, i: f"{t:%Y%m%d_%H%M%S}.jpg", blur=()):
        t, i, out = T0, 0, []
        for angle, count in enumerate(counts):
            for _ in range(count):
                out.append((name(t, i), angle, i in blur))
                t += timedelta(seconds=3)
                i += 1
            t += timedelta(seconds=20)
        return out

    def test_each_front_folder_has_every_angle(self):
        _res, out = self.classify(self.site(self.shots([4, 4, 4, 4])), 20)
        self.assertEqual(sorted(out), ["사진_01", "사진_02", "사진_03", "사진_04"])
        for folder in out:
            self.assertEqual(self.angles(out, folder), [0, 1, 2, 3])

    def test_uneven_counts_never_repeat_an_angle_in_a_folder(self):
        _res, out = self.classify(self.site(self.shots([3, 5, 2, 6])), 4)
        for folder in ("사진_01", "사진_02"):
            self.assertEqual(self.angles(out, folder), [0, 1, 2, 3])
        for folder in [f for f in out if f.startswith("사진_")]:
            self.assertEqual(len(self.angles(out, folder)), len(set(self.angles(out, folder))))
        self.assertEqual(sum(map(len, out.values())), 16)

    def test_blurry_shot_goes_to_reserve(self):
        shots = self.shots([5, 5], blur={1, 7})
        _res, out = self.classify(self.site(shots), 10)
        self.assertEqual(out[m.DEFAULT_RESERVE_FOLDER_NAME], sorted([shots[1][0], shots[7][0]]))

    def test_iphone_names_messenger_names_and_one_frame_bursts(self):
        for name in (lambda t, i: f"IMG_{i + 98:d}.jpg", lambda t, i: f"KakaoTalk_20261203_101010123_{i:02d}.jpg",
                     lambda t, i: f"{t:%Y%m%d_%H%M%S}_001.jpg"):
            _res, out = self.classify(self.site(self.shots([3, 3, 3], name)), 20)
            self.assertEqual(sorted(out), ["사진_01", "사진_02", "사진_03"])
            for folder in out:
                self.assertEqual(self.angles(out, folder), [0, 1, 2])

    def test_shuffled_names_without_time(self):
        order = list(range(20))
        random.Random(3).shuffle(order)
        _res, out = self.classify(self.site(self.shots([5, 5, 5, 5], lambda t, i: f"photo{order[i]:02d}.jpg")), 20)
        self.assertEqual(len(out), 5)
        for folder in out:
            self.assertEqual(self.angles(out, folder), [0, 1, 2, 3])

    def test_same_angle_before_and_after_work_stays_separate(self):
        morning = [(f"{T0 + timedelta(seconds=3 * i):%Y%m%d_%H%M%S}.jpg", 0, False) for i in range(3)]
        evening = [(f"{T0 + timedelta(hours=5, seconds=3 * i):%Y%m%d_%H%M%S}.jpg", 0, False) for i in range(3)]
        _res, out = self.classify(self.site(morning + evening), 10)
        self.assertEqual(sorted(out), ["사진_01", "사진_02", "사진_03"])
        for files in out.values():
            self.assertEqual(sorted(f[9:11] for f in files), ["10", "15"])

    def test_capture_time_inside_photo_is_used(self):
        times = [T0, T0 + timedelta(seconds=4), T0 + timedelta(hours=5), T0 + timedelta(hours=5, seconds=4)]
        src = self.site([(f"IMG_{i}.jpg", 0, False) for i in range(1, 5)], exif=times)
        self.assertEqual(m.single_shot_time(os.path.join(src, "IMG_3.jpg")), times[2])
        _res, out = self.classify(src, 10)
        self.assertEqual({k: v for k, v in out.items()}, {"사진_01": ["IMG_1.jpg", "IMG_3.jpg"], "사진_02": ["IMG_2.jpg", "IMG_4.jpg"]})

    def test_unreadable_pictures(self):
        src = os.path.join(self.tmp, "heic")
        os.makedirs(src)
        for i, sec in enumerate((0, 3, 6, 60, 63)):  # 시각을 알면 시간 간격으로
            t = T0 + timedelta(seconds=sec)
            with open(os.path.join(src, f"IMG_{i}.HEIC"), "wb") as f:
                f.write(b"ftypheic" + bytes([i]) + b"Exif\0\0" + t.strftime("%Y:%m:%d %H:%M:%S").encode() + b"\0")
        for i in (101, 102):  # 시각도 모르면 예전처럼 번호 순서
            with open(os.path.join(src, f"IMG_{i}.HEIC"), "wb") as f:
                f.write(b"x%d" % i)
        _res, out = self.classify(src, 5)
        self.assertEqual(out["사진_01"], ["IMG_0.HEIC", "IMG_101.HEIC", "IMG_3.HEIC"])
        self.assertEqual(out["사진_02"], ["IMG_1.HEIC", "IMG_102.HEIC", "IMG_4.HEIC"])
        self.assertEqual(out["사진_03"], ["IMG_2.HEIC"])

    def test_burst_site_result_is_same_as_v4_6(self):
        shots = [(f"20261203_10{a:02d}00_{k + 1:03d}.jpg", a, k == 0) for a in range(3) for k in range(7)]
        src = self.site(shots)
        twin = os.path.join(self.tmp, "twin")
        shutil.copytree(src, twin)
        _r1, new_out = self.classify(src, 5)
        _r2, old_out = self.classify(twin, 5, old)
        self.assertEqual(new_out, old_out)

    def test_restore_after_move(self):
        src = self.site(self.shots([3, 4]))
        before = sorted(os.listdir(src))
        res = m.classify_photo_video_files_engine(src, m.ClassificationOptions(folder_count=3, copy_mode=False, distribution_mode=m.DISTRIBUTION_SMART))
        m.restore_photo_video_classification_engine(res.manifest_path)
        self.assertEqual([f for f in sorted(os.listdir(src)) if f.endswith(".jpg")], before)


if __name__ == "__main__":
    unittest.main()
