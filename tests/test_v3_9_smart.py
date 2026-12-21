# -*- coding: utf-8 -*-
"""v3.9 테스트: 번호 순환 + 흔들린 컷 제외 + 앵글별 1장, 영상 작업 전/후 구분, 화면."""
import os
import struct
import sys
import tempfile
import shutil
import unittest
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module, write_bytes, snapshot  # noqa: E402

# 이 파일은 v3.9 자체(엔진 + v3.9 화면)를 검사합니다. v4.0 엔진은 같은 코드이며 test_v4_0_ui.py에서도 확인
m = load_module("clf_v39", os.path.join(os.path.dirname(HERE), "photo_video_classifier_v3_9_smart_split.py"))

import tkinter as tk  # noqa: E402

BLUR = {"blur"}


def fake_sharp(path):
    """파일 내용이 b'blur'면 흔들린 컷(선명도 낮음)으로 취급."""
    with open(path, "rb") as fh:
        return 10.0 if fh.read() == b"blur" else 100.0 + (hash(path) % 7)


def smart_opts(n, **kw):
    base = dict(folder_count=n, copy_mode=False, separate_video=False, distribution_mode=m.DISTRIBUTION_SMART)
    base.update(kw)
    return m.ClassificationOptions(**base)


def folder_of(root, name):
    for dirpath, _d, files in os.walk(root):
        if name in files:
            return os.path.basename(dirpath)
    return None


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v39_")
        self.site = os.path.join(self.tmp, "site")
        os.makedirs(self.site)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def burst(self, hhmmss, frames, blurred=()):
        for k in range(1, frames + 1):
            data = b"blur" if k in blurred else f"{hhmmss}-{k}".encode()
            write_bytes(os.path.join(self.site, f"20261203_{hhmmss}_{k:03d}.jpg"), data)

    def analysis(self):
        return m.analyze_auto_sets(self.site, sharpness_fn=fake_sharp)

    def run_smart(self, n, **kw):
        return m.classify_photo_video_files_engine(self.site, smart_opts(n, **kw), self.analysis())


class SmartPhotoTests(Base):
    def test_each_angle_one_per_folder_and_shortage_fills_front_folders(self):
        self.burst("100000", 6, blurred=(1,))   # 흔들림 1 → 쓸 수 있는 5장
        self.burst("110000", 3)                 # 3장뿐 → 폴더 1~3만
        res = self.run_smart(4)
        counts = {}
        for i in range(1, 5):
            d = os.path.join(self.site, f"사진_{i:02d}")
            names = sorted(os.listdir(d)) if os.path.isdir(d) else []
            counts[i] = names
            keys = [n[:15] for n in names]
            self.assertEqual(len(keys), len(set(keys)), "같은 앵글이 한 폴더에 2장 들어가면 안 됨")
        self.assertEqual([len(counts[i]) for i in range(1, 5)], [2, 2, 2, 1])
        self.assertEqual(folder_of(self.site, "20261203_100000_001.jpg"), m.DEFAULT_RESERVE_FOLDER_NAME)
        self.assertEqual(res.full_set_count, 3)
        self.assertEqual(res.blur_excluded_count, 1)
        self.assertEqual(res.reserve_count, 2)  # 흔들림 1 + 남는 컷 1
        self.assertEqual(res.photo_count, 9)

    def test_order_follows_frame_numbers(self):
        self.burst("100000", 3)
        self.run_smart(3)
        for k in range(1, 4):
            self.assertEqual(folder_of(self.site, f"20261203_100000_{k:03d}.jpg"), f"사진_{k:02d}")

    def test_non_burst_photos_keep_old_serial_rule_and_singles_rotate(self):
        for i in range(1, 6):
            write_bytes(os.path.join(self.site, f"IMG_{i:04d}.jpg"), f"i{i}".encode())
        for t in ("090000", "090100", "090200"):
            write_bytes(os.path.join(self.site, f"20261203_{t}.jpg"), t.encode())
        write_bytes(os.path.join(self.site, "메모.jpg"), b"x")
        res = self.run_smart(2)
        self.assertEqual(folder_of(self.site, "IMG_0003.jpg"), "사진_01")
        self.assertEqual(folder_of(self.site, "IMG_0004.jpg"), "사진_02")
        self.assertEqual([folder_of(self.site, f"20261203_{t}.jpg") for t in ("090000", "090100", "090200")],
                         ["사진_01", "사진_02", "사진_01"])
        self.assertEqual(folder_of(self.site, "메모.jpg"), "site")  # 번호 없는 사진은 그대로(예전과 동일)
        self.assertEqual(res.no_serial_count, 1)

    def test_stale_analysis_is_redone(self):
        self.burst("100000", 3)
        old = self.analysis()
        self.burst("120000", 2)
        res = m.classify_photo_video_files_engine(self.site, smart_opts(2), old)
        self.assertEqual(res.burst_count, 2)

    def test_move_then_restore_is_identical(self):
        self.burst("100000", 5, blurred=(2,))
        self.burst("101000", 4)
        write_bytes(os.path.join(self.site, "20261203_100500.mp4"), b"v1")
        write_bytes(os.path.join(self.site, "20261203_150500.mp4"), b"v2")
        before = snapshot(self.site)
        res = self.run_smart(3, copy_mode=False)
        self.assertEqual(res.error_count, 0)
        out = m.restore_photo_video_classification_engine(res.manifest_path)
        self.assertEqual(out["error_count"], 0)
        self.assertEqual(snapshot(self.site), before)
        left = sorted(n for n in os.listdir(self.site) if not n.startswith("classification_"))
        self.assertEqual(left, sorted(before))  # 사진_XX·예비 폴더가 남지 않음(복구 기록 파일만 남음)


class VideoSplitTests(Base):
    def vids(self, times):
        for t in times:
            write_bytes(os.path.join(self.site, f"20261203_{t}.mp4"), t.encode())

    def test_morning_and_afternoon_videos_one_each_per_folder(self):
        self.burst("103000", 4)
        self.vids(["100000", "100100", "100200", "100300", "100400", "140000", "140100", "140200", "140300", "140400"])
        res = self.run_smart(3)
        self.assertEqual((res.video_before_count, res.video_after_count, res.video_reserve_count), (5, 5, 4))
        for i, (b, a) in enumerate([("100000", "140000"), ("100100", "140100"), ("100200", "140200")], start=1):
            self.assertEqual(folder_of(self.site, f"20261203_{b}.mp4"), f"사진_{i:02d}")
            self.assertEqual(folder_of(self.site, f"20261203_{a}.mp4"), f"사진_{i:02d}")
        self.assertEqual(folder_of(self.site, "20261203_100400.mp4"), m.DEFAULT_RESERVE_FOLDER_NAME)
        self.assertIn("작업 전", res.video_split_reason)

    def test_real_site_pattern_all_videos_at_end_are_after(self):
        # 실제 현장 촬영 패턴: 사진 10:46~12:45, 영상 5개 모두 12:46
        self.burst("104623", 3)
        self.burst("124548", 3)
        self.vids(["124605", "124611", "124616", "124621", "124626"])
        res = self.run_smart(20)
        self.assertEqual((res.video_before_count, res.video_after_count), (0, 5))
        self.assertEqual(folder_of(self.site, "20261203_124626.mp4"), "사진_05")
        self.assertIn("작업 후", res.video_split_reason)

    def test_videos_at_start_are_before(self):
        self.vids(["090000", "090010"])
        self.burst("120000", 3)
        res = self.run_smart(3)
        self.assertEqual((res.video_before_count, res.video_after_count), (2, 0))

    def test_small_gap_inside_long_job_does_not_split(self):
        # 6시간 현장 끝에 40분 간격 영상 2개 → 둘 다 작업 후
        self.burst("090000", 3)
        self.vids(["143000", "151000"])
        res = self.run_smart(3)
        self.assertEqual((res.video_before_count, res.video_after_count), (0, 2))

    def test_short_site_cannot_split(self):
        self.burst("100000", 3)
        self.vids(["100100", "100200"])
        res = self.run_smart(3)
        self.assertEqual(res.video_unknown_count, 2)
        self.assertEqual(folder_of(self.site, "20261203_100200.mp4"), "사진_02")

    def test_separate_video_folder_still_supported(self):
        self.burst("100000", 3)
        self.vids(["090000", "150000"])
        res = self.run_smart(3, separate_video=True)
        self.assertEqual(folder_of(self.site, "20261203_150000.mp4"), m.DEFAULT_VIDEO_FOLDER_NAME)
        self.assertEqual(res.video_count, 2)

    def test_mp4_internal_creation_time(self):
        when = datetime(2026, 12, 3, 5, 0, 0)  # UTC
        secs = int((when - datetime(1904, 1, 1)).total_seconds())
        mvhd = struct.pack(">I4sB3xII", 8 + 4 + 8, b"mvhd", 0, secs, secs)
        moov = struct.pack(">I4s", 8 + len(mvhd), b"moov") + mvhd
        data = struct.pack(">I4s", 16, b"ftyp") + b"isom\0\0\0\0" + struct.pack(">I4s", 12, b"mdat") + b"abcd" + moov
        path = os.path.join(self.site, "clip.mp4")
        write_bytes(path, data)
        got, source = m.media_time(path)
        self.assertEqual(source, "영상 내부 시각")
        expected = when.replace(tzinfo=m.timezone.utc).astimezone().replace(tzinfo=None)
        self.assertEqual(got, expected)

    def test_split_function_gap(self):
        t0 = datetime(2026, 12, 3, 10)
        vids = [(f"v{i}", "", t0 + timedelta(minutes=i)) for i in range(3)] + \
               [(f"w{i}", "", t0 + timedelta(hours=4, minutes=i)) for i in range(2)]
        out = m.split_videos_before_after(vids, [])
        self.assertEqual(([v[0] for v in out["before"]], [v[0] for v in out["after"]]), (["v0", "v1", "v2"], ["w0", "w1"]))


class SmartUiTests(Base):
    def setUp(self):
        super().setUp()
        self.burst("100000", 5, blurred=(1,))
        self.burst("110000", 6)
        write_bytes(os.path.join(self.site, "20261203_095000.mp4"), b"a")
        write_bytes(os.path.join(self.site, "20261203_113000.mp4"), b"b")
        # 사용자가 저장한 실제 기본값(프로그램 폴더의 설정 파일)에 영향받지 않도록 '저장값 없음'으로 고정
        self._orig_load_settings = m.load_settings
        m.load_settings = lambda: {}
        self.addCleanup(setattr, m, "load_settings", self._orig_load_settings)
        self.root = tk.Tk()
        self.root.withdraw()
        self.app = m.PhotoVideoClassifierApp(self.root)

    def tearDown(self):
        self.root.after(60)
        self.root.update()
        self.root.destroy()
        super().tearDown()

    def wait_analysis(self):
        for _ in range(200):
            self.root.update()
            if self.app.selected_folders and self.app.selected_folders[0] in self.app.analysis and not self.app._analyzing:
                return
            self.root.after(20)
        self.fail("분석이 끝나지 않음")

    def test_no_method_cards_and_no_video_count_setting(self):
        self.assertFalse(hasattr(self.app, "auto_card"))
        self.assertFalse(hasattr(self.app, "serial_card"))
        self.assertNotIn("video_per_folder", self.app.detail_entries)
        texts = [w.cget("text") for w in self.app.details.winfo_children() if isinstance(w, tk.Label)]
        self.assertNotIn("폴더 당 영상 수", texts)
        self.assertEqual(self.app.current_options().distribution_mode, m.DISTRIBUTION_SMART)

    def test_hint_and_start_text_after_folder_added(self):
        self.app.video_var.set(False)
        self.app.folder_count_var.set("3")
        self.app.apply_sanitized_folders([self.site])
        self.wait_analysis()
        self.assertEqual(self.app.start_button.title, "▶ 3개 폴더로 나누기")
        hint = self.app.count_hint.cget("text")
        self.assertTrue(hint.startswith("✓"), hint)
        self.app.folder_count_var.set("8")
        self.assertIn("빠집니다", self.app.count_hint.cget("text"))
        self.assertIn("작업 전 1 · 작업 후 1", self.app.video_hint.cget("text"))


if __name__ == "__main__":
    unittest.main()
