# -*- coding: utf-8 -*-
"""v4.8 아이폰: HEIC 그림을 읽어 앵글 비교, 부품이 없을 때 예전 방식 + 안내, 라이브 포토 영상 구분."""
import os
import shutil
import struct
import sys
import tempfile
import tkinter as tk
import unittest
import zipfile
from datetime import datetime, timedelta, timezone
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module  # noqa: E402

m = load_module("clf_v48", os.environ.get("CLF_UI_PATH") or os.path.join(ROOT, "photo_video_classifier_v4_8_iphone.py"))


def mov(path, seconds, when=datetime(2026, 12, 3, 1, 0, 0, tzinfo=timezone.utc), version=0):
    created = int((when - datetime(1904, 1, 1, tzinfo=timezone.utc)).total_seconds())
    if version:
        body = struct.pack(">B3xQQIQ", 1, created, created, 600, int(seconds * 600))
    else:
        body = struct.pack(">B3xIIII", 0, created, created, 600, int(seconds * 600))
    mvhd = struct.pack(">I4s", 8 + len(body), b"mvhd") + body
    with open(path, "wb") as f:
        f.write(struct.pack(">I4s4s", 12, b"ftyp", b"qt  ") + struct.pack(">I4s", 8 + len(mvhd), b"moov") + mvhd)


class IphoneTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v48_")
        self.src = os.path.join(self.tmp, "site")
        os.makedirs(self.src)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def heic_site(self):
        self.truth = {}
        with zipfile.ZipFile(os.path.join(HERE, "heic_fixtures.zip")) as z:
            for item in z.namelist():
                angle, name = item.split("/")
                self.truth[name] = int(angle)
                with open(os.path.join(self.src, name), "wb") as f:
                    f.write(z.read(item))

    def classify(self, folders=20, separate=False, copy=True):
        res = m.classify_photo_video_files_engine(self.src, m.ClassificationOptions(
            folder_count=folders, copy_mode=copy, separate_video=separate, distribution_mode=m.DISTRIBUTION_SMART))
        return res, {d: sorted(os.listdir(os.path.join(self.src, d))) for d in sorted(os.listdir(self.src))
                     if os.path.isdir(os.path.join(self.src, d))}

    def test_heic_is_grouped_by_picture_and_blur_removed(self):
        self.heic_site()
        res, out = self.classify()
        self.assertEqual((res.error_count, res.heif_unread_count), (0, 0))
        for folder in ("사진_01", "사진_02", "사진_03"):
            self.assertEqual(sorted(self.truth[f] for f in out[folder]), [0, 1, 2])
        self.assertEqual(out[m.DEFAULT_RESERVE_FOLDER_NAME], ["IMG_1202.HEIC", "IMG_1206.HEIC", "IMG_1210.HEIC"])
        self.assertEqual(len(out), 4)

    def test_heic_time_is_read(self):
        self.heic_site()
        self.assertEqual(m.single_shot_time(os.path.join(self.src, "IMG_1202.HEIC")), datetime(2026, 12, 3, 10, 0, 8))

    def test_without_reader_still_sorts_every_photo_and_reports(self):
        self.heic_site()
        with mock.patch.object(m, "HEIF_AVAILABLE", False), mock.patch.object(m, "load_gray", lambda p: None):
            res, out = self.classify()
        self.assertEqual((res.error_count, res.heif_unread_count), (0, 12))
        self.assertEqual(sum(map(len, out.values())), 12)

    def test_live_photo_clip_goes_to_reserve_and_real_video_does_not(self):
        self.heic_site()
        mov(os.path.join(self.src, "IMG_1201.MOV"), 2.9)
        mov(os.path.join(self.src, "IMG_1203.MOV"), 3.0, version=1)
        mov(os.path.join(self.src, "IMG_1204.MOV"), 20)   # 이름이 같아도 길면 현장 영상
        mov(os.path.join(self.src, "IMG_1300.MOV"), 3)    # 짝 사진이 없으면 현장 영상
        with open(os.path.join(self.src, "IMG_1205.MOV"), "wb") as f:
            f.write(b"broken")                              # 길이를 모르면 현장 영상
        res, out = self.classify(separate=True)
        self.assertEqual((res.live_clip_count, res.video_count, res.error_count), (2, 3, 0))
        self.assertEqual(out[m.DEFAULT_VIDEO_FOLDER_NAME], ["IMG_1204.MOV", "IMG_1205.MOV", "IMG_1300.MOV"])
        self.assertTrue({"IMG_1201.MOV", "IMG_1203.MOV"} <= set(out[m.DEFAULT_RESERVE_FOLDER_NAME]))

    def test_move_and_restore_with_live_photos(self):
        self.heic_site()
        mov(os.path.join(self.src, "IMG_1201.MOV"), 2.9)
        before = {f: os.path.getsize(os.path.join(self.src, f)) for f in os.listdir(self.src)}
        res, _out = self.classify(copy=False)
        self.assertFalse(any(os.path.exists(os.path.join(self.src, f)) for f in before))
        m.restore_photo_video_classification_engine(res.manifest_path)
        self.assertEqual({f: os.path.getsize(os.path.join(self.src, f)) for f in before}, before)

    def test_video_before_after_uses_time_inside_iphone_photos(self):
        self.heic_site()
        local = datetime(2026, 12, 3, 10, 1, 30).astimezone()
        mov(os.path.join(self.src, "IMG_1290.MOV"), 20, local)
        mov(os.path.join(self.src, "IMG_1291.MOV"), 20, local + timedelta(hours=5))
        res, _out = self.classify()
        self.assertEqual((res.video_before_count, res.video_after_count), (1, 1))

    def test_finish_screen_tells_old_installer_users(self):
        keys = {"PVC_DATA_DIR": self.tmp, "PVC_FEEDBACK_URL": "http://127.0.0.1:9/x", "PVC_DESKTOP_DIR": self.tmp}
        with mock.patch.dict(os.environ, keys), mock.patch.object(m, "launcher_exe", lambda: "x.exe"), \
                mock.patch.object(m, "shortcut_startup", lambda: None), mock.patch.object(m, "open_path_in_explorer", lambda p: None):
            root = tk.Tk()
            try:
                app = m.PhotoVideoClassifierApp(root)
                for unread, expect in ((3, True), (0, False)):
                    r = m.ClassificationResult(source_folder=self.src, output_folder=self.src, error_samples=[])
                    r.heif_unread_count = unread
                    app._finish([r], [], "")
                    root.update()
                    self.assertEqual("새 설치 파일" in app.done_info["message"], expect)
                    self.assertEqual("새로 받기" in [t for t, _c in app.done_info["links"]], expect)
            finally:
                root.destroy()


if __name__ == "__main__":
    unittest.main()
