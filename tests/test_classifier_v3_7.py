# -*- coding: utf-8 -*-
"""v3.7 분류기 테스트 (표준 unittest, 실제 사용자 폴더는 사용하지 않음).

실행:  python -m unittest discover -s tests -v
v3.6 동일성 비교 테스트는 환경변수 V36_PATH 에 v3.6 원본 경로가 있을 때만 실행됩니다.
"""
import importlib.util
import json
import os
import random
import shutil
import sys
import tempfile
import unittest

from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
# 검사 대상: 환경변수 CLF_PATH, 없으면 최신 v4.4 파일 (엔진의 예전 방식 serial/auto도 계속 검사)
V37_PATH = os.environ.get("CLF_PATH") or os.path.join(os.path.dirname(HERE), "photo_video_classifier_v5_1_video_default.py")
V36_PATH = os.environ.get("V36_PATH", "")


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


m = load_module("clf_v37", V37_PATH)


def write_bytes(path, data=b"x"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)


def make_jpeg(path, seed, blurred=False):
    rnd = random.Random(seed)
    img = Image.new("L", (96, 96))
    img.putdata([rnd.randint(0, 255) for _ in range(96 * 96)])
    img = img.resize((192, 192), Image.NEAREST)
    if blurred:
        img = img.filter(ImageFilter.GaussianBlur(4))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.convert("RGB").save(path, "JPEG", quality=90)


def snapshot(root):
    """root 아래 모든 파일의 (상대경로, 내용) 집합."""
    out = {}
    for dirpath, _dirs, files in os.walk(root):
        for name in files:
            if name.startswith("classification_manifest"):
                continue
            full = os.path.join(dirpath, name)
            with open(full, "rb") as f:
                out[os.path.relpath(full, root)] = f.read()
    return out


class TempDirTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="clf_test_")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


class SerialModeRegressionTests(TempDirTest):
    """기존 '번호 순환' 결과가 v3.6과 같아야 한다."""

    def build_fixture(self, root):
        for i in range(1, 901):
            write_bytes(os.path.join(root, f"IMG_{i:04d}.jpg"), f"p{i}".encode())
        for i in range(1, 11):
            write_bytes(os.path.join(root, f"VID_{i:04d}.mp4"), f"v{i}".encode())
        write_bytes(os.path.join(root, "noserial.jpg"))
        write_bytes(os.path.join(root, "memo.txt"))

    def test_900_photos_into_30_folders(self):
        root = os.path.join(self.tmp, "site")
        self.build_fixture(root)
        opts = m.ClassificationOptions(folder_count=30, copy_mode=True, separate_video=True)
        res = m.classify_photo_video_files_engine(root, opts)
        self.assertEqual((res.photo_count, res.video_count, res.no_serial_count, res.skip_count, res.error_count), (900, 10, 1, 1, 0))
        for n in range(1, 31):
            self.assertEqual(len(os.listdir(os.path.join(root, f"사진_{n:02d}"))), 30)
        self.assertTrue(os.path.exists(os.path.join(root, "사진_01", "IMG_0031.jpg")))
        self.assertEqual(len(os.listdir(os.path.join(root, "0. 영상"))), 10)
        self.assertFalse(os.path.exists(os.path.join(root, m.DEFAULT_RESERVE_FOLDER_NAME)))

    @unittest.skipUnless(V36_PATH and os.path.exists(V36_PATH), "V36_PATH 미지정")
    def test_identical_to_v36_for_all_option_combinations(self):
        v36 = load_module("clf_v36", V36_PATH)
        combos = [
            dict(folder_count=30, copy_mode=True, separate_video=True),
            dict(folder_count=20, copy_mode=False, separate_video=False, video_per_folder=1),
            dict(folder_count=7, copy_mode=True, separate_video=False, video_per_folder=2),
        ]
        for combo in combos:
            with self.subTest(combo=combo):
                a = os.path.join(self.tmp, f"a_{len(os.listdir(self.tmp))}")
                b = a + "_b"
                self.build_fixture(a)
                self.build_fixture(b)
                ra = v36.classify_photo_video_files_engine(a, v36.ClassificationOptions(**combo))
                rb = m.classify_photo_video_files_engine(b, m.ClassificationOptions(**combo))
                self.assertEqual(snapshot(a), snapshot(b))
                for key in ["photo_count", "video_count", "skip_count", "no_serial_count", "error_count"]:
                    self.assertEqual(getattr(ra, key), getattr(rb, key))

    def test_default_settings_keep_serial_mode(self):
        self.assertEqual(m.normalize_default_settings({})["distribution_mode"], "serial")
        self.assertEqual(m.normalize_default_settings({"distribution_mode": "weird"})["distribution_mode"], "serial")
        self.assertEqual(m.normalize_default_settings({"distribution_mode": "auto"})["distribution_mode"], "auto")
        self.assertEqual(m.ClassificationOptions().distribution_mode, "serial")


class BurstParsingTests(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(m.parse_burst_name("20261203_124536_014.jpg"), ("20261203_124536", 14))
        self.assertEqual(m.parse_burst_name("20261203_124536_001.JPG"), ("20261203_124536", 1))
        self.assertIsNone(m.parse_burst_name("20261203_124536.jpg"))
        self.assertIsNone(m.parse_burst_name("IMG_0001.jpg"))
        self.assertIsNone(m.parse_burst_name("20261203_124536(1).jpg"))

    def test_reserve_subfolder_drop_maps_to_parent(self):
        tmp = tempfile.mkdtemp()
        try:
            sub = os.path.join(tmp, m.DEFAULT_RESERVE_FOLDER_NAME)
            os.makedirs(sub)
            self.assertEqual(os.path.normcase(m.normalize_target_folder(sub)), os.path.normcase(os.path.normpath(tmp)))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


def fake_analysis(lengths, blurry=None, non_burst=0):
    """lengths: 연사별 장수. blurry: {burst_index: [frame numbers]} 은 선명도 낮게."""
    blurry = blurry or {}
    bursts = {}
    for b, n in enumerate(lengths):
        key = f"20261203_10{b:04d}"
        bursts[key] = [
            {"filename": f"{key}_{k:03d}.jpg", "path": f"X:/{key}_{k:03d}.jpg", "frame": k,
             "sharpness": 10.0 if k in blurry.get(b, []) else 100.0}
            for k in range(1, n + 1)
        ]
    nb = [(f"other_{i}.jpg", f"X:/other_{i}.jpg") for i in range(non_burst)]
    a = m.AutoSetAnalysis(source_folder="X:/", bursts=bursts, non_burst=nb)
    a.recommended_set_count = m.recommend_set_count(a)
    return a


class AutoPlanTests(unittest.TestCase):
    def sets_by_burst(self, plan):
        out = {}
        for e in plan["entries"]:
            if e["set"]:
                out.setdefault(e["set"], []).append(e["burst"])
        return out

    def test_recommend_is_shortest_usable_burst(self):
        a = fake_analysis([20, 14, 18, 21])
        self.assertEqual(a.recommended_set_count, 14)

    def test_every_set_has_every_burst_once(self):
        a = fake_analysis([20, 14, 18, 21])
        plan = m.build_auto_set_plan(a, a.recommended_set_count)
        sets = self.sets_by_burst(plan)
        self.assertEqual(sorted(sets), list(range(1, 15)))
        for s, bursts in sets.items():
            self.assertEqual(sorted(bursts), sorted(a.bursts.keys()), f"set {s}")
        self.assertEqual(plan["shortage"], 0)
        reserve = [e for e in plan["entries"] if not e["set"]]
        self.assertEqual(len(reserve), (20 + 14 + 18 + 21) - 4 * 14)
        self.assertTrue(all(e["reason"] == "extra" for e in reserve))

    def test_every_photo_appears_exactly_once_in_plan(self):
        a = fake_analysis([20, 14, 18], non_burst=3)
        plan = m.build_auto_set_plan(a, 14)
        paths = [e["path"] for e in plan["entries"]]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertEqual(len(paths), 20 + 14 + 18 + 3)
        self.assertEqual(sum(1 for e in plan["entries"] if e["reason"] == "not_burst"), 3)

    def test_selection_is_spread_over_time(self):
        a = fake_analysis([20])
        plan = m.build_auto_set_plan(a, 5)
        frames = sorted(int(e["filename"][-7:-4]) for e in plan["entries"] if e["set"])
        self.assertEqual(frames[0], 1)
        self.assertEqual(frames[-1], 20)
        self.assertEqual(len(set(frames)), 5)

    def test_blurry_frames_go_to_reserve(self):
        a = fake_analysis([20, 18], blurry={0: [1, 2, 3], 1: [1]})
        self.assertEqual(a.recommended_set_count, 17)
        plan = m.build_auto_set_plan(a, a.recommended_set_count)
        blur = [e for e in plan["entries"] if e["reason"] == "blur"]
        self.assertEqual(len(blur), 4)
        self.assertTrue(all(e["set"] is None for e in blur))
        self.assertEqual(plan["blur_excluded"], 4)
        chosen = {e["filename"] for e in plan["entries"] if e["set"]}
        self.assertNotIn("20261203_100000_001.jpg", chosen)

    def test_larger_set_count_marks_shortage_without_duplicates(self):
        a = fake_analysis([20, 14])
        plan = m.build_auto_set_plan(a, 20)
        self.assertEqual(plan["shortage"], 6)
        for s, bursts in self.sets_by_burst(plan).items():
            self.assertEqual(len(bursts), len(set(bursts)))

    def test_short_bursts_do_not_drag_recommendation_down(self):
        a = fake_analysis([20, 18, 2])
        self.assertEqual(a.recommended_set_count, 18)

    def test_set_count_one_picks_middle(self):
        a = fake_analysis([9])
        plan = m.build_auto_set_plan(a, 1)
        chosen = [e["filename"] for e in plan["entries"] if e["set"]]
        self.assertEqual(chosen, ["20261203_100000_005.jpg"])


class AutoEngineTests(TempDirTest):
    def build_bursts(self, root, lengths, blurry_frames=(1,)):
        seed = 0
        for b, n in enumerate(lengths):
            for k in range(1, n + 1):
                seed += 1
                make_jpeg(os.path.join(root, f"20261203_1200{b:02d}_{k:03d}.jpg"), seed, blurred=(k in blurry_frames))
        write_bytes(os.path.join(root, "20261203_120100.mp4"), b"video1")
        write_bytes(os.path.join(root, "20261203_120200.mp4"), b"video2")

    def test_sharpness_detects_blur(self):
        sharp = os.path.join(self.tmp, "s.jpg")
        blur = os.path.join(self.tmp, "b.jpg")
        make_jpeg(sharp, 1)
        make_jpeg(blur, 1, blurred=True)
        self.assertGreater(m.measure_sharpness(sharp), 2 * m.measure_sharpness(blur))
        self.assertIsNone(m.measure_sharpness(os.path.join(self.tmp, "missing.jpg")))

    def test_move_auto_then_restore_returns_everything(self):
        root = os.path.join(self.tmp, "site")
        self.build_bursts(root, [12, 9, 10])
        before = snapshot(root)
        opts = m.ClassificationOptions(folder_count=30, copy_mode=False, separate_video=False, video_per_folder=1,
                                       distribution_mode=m.DISTRIBUTION_AUTO)
        res = m.classify_photo_video_files_engine(root, opts)
        # 프레임1 흔들림 제외 → 11, 8, 9장 사용 가능 → 추천 8세트
        self.assertEqual((res.recommended_set_count, res.set_count, res.burst_count), (8, 8, 3))
        self.assertEqual(res.blur_excluded_count, 3)
        self.assertEqual(res.photo_count, 31)
        self.assertEqual(res.reserve_count, 31 - 3 * 8)
        self.assertEqual(res.error_count, 0)
        for n in range(1, 9):
            files = [f for f in os.listdir(os.path.join(root, f"사진_{n:02d}")) if f.endswith(".jpg")]
            self.assertEqual(sorted(f[:15] for f in files), ["20261203_120000", "20261203_120001", "20261203_120002"])
        self.assertFalse(os.path.exists(os.path.join(root, "사진_09")))
        reserve = os.listdir(os.path.join(root, m.DEFAULT_RESERVE_FOLDER_NAME))
        self.assertIn("20261203_120000_001.jpg", reserve)
        # 영상은 사진폴더 1번부터 1개씩
        self.assertTrue(os.path.exists(os.path.join(root, "사진_01", "20261203_120100.mp4")))
        self.assertTrue(os.path.exists(os.path.join(root, "사진_02", "20261203_120200.mp4")))
        with open(res.manifest_path, encoding="utf-8") as f:
            payload = json.load(f)
        self.assertEqual(payload["distribution_mode"], "auto")
        self.assertEqual(payload["auto_sets"]["set_count"], 8)
        self.assertEqual(payload["folder_count"], 8)
        restore = m.restore_photo_video_classification_engine(res.manifest_path)
        self.assertEqual((restore["restored_count"], restore["error_count"], restore["missing_count"]), (33, 0, 0))
        self.assertEqual(snapshot(root), before)
        leftovers = [d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))]
        self.assertEqual(leftovers, [])

    def test_copy_auto_with_user_set_count_keeps_originals(self):
        root = os.path.join(self.tmp, "site")
        self.build_bursts(root, [12, 9])
        before = {k: v for k, v in snapshot(root).items()}
        opts = m.ClassificationOptions(folder_count=30, copy_mode=True, separate_video=True,
                                       distribution_mode=m.DISTRIBUTION_AUTO, auto_set_count=10)
        res = m.classify_photo_video_files_engine(root, opts)
        self.assertEqual(res.set_count, 10)
        self.assertEqual(res.shortage_count, 10 - 8)
        after = snapshot(root)
        for rel, data in before.items():
            self.assertEqual(after[rel], data)
        self.assertTrue(os.path.isdir(os.path.join(root, "0. 영상")))

    def test_auto_without_bursts_fails_before_touching_files(self):
        root = os.path.join(self.tmp, "site")
        for i in range(1, 6):
            write_bytes(os.path.join(root, f"IMG_{i:04d}.jpg"))
        before = snapshot(root)
        opts = m.ClassificationOptions(copy_mode=False, distribution_mode=m.DISTRIBUTION_AUTO)
        with self.assertRaises(ValueError):
            m.classify_photo_video_files_engine(root, opts)
        self.assertEqual(snapshot(root), before)
        self.assertEqual(sorted(os.listdir(root)), sorted(f"IMG_{i:04d}.jpg" for i in range(1, 6)))


if __name__ == "__main__":
    unittest.main()
