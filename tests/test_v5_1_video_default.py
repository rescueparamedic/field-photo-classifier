# -*- coding: utf-8 -*-
"""v5.1 영상 기본값: 새로 설치한 PC는 '폴더마다 전·후 1개', 저장해 둔 설정은 그대로."""
import json
import os
import shutil
import sys
import tempfile
import time
import tkinter as tk
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module, write_bytes  # noqa: E402

m = load_module("clf_v51", os.environ.get("CLF_UI_PATH") or os.path.join(os.path.dirname(HERE), "photo_video_classifier_v5_1_video_default.py"))


class VideoDefaultTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v51_")
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.data = os.path.join(self.tmp, "data")
        os.makedirs(self.data)
        old = os.getcwd()  # 예전 버전처럼 실행 위치의 설정 파일도 읽으므로 빈 폴더에서 시험
        os.chdir(self.data)
        self.addCleanup(os.chdir, old)
        for p in (mock.patch.dict(os.environ, {"PVC_DATA_DIR": self.data, "PVC_DESKTOP_DIR": self.data, "PVC_FEEDBACK_URL": "http://127.0.0.1:9/x"}),
                  mock.patch.object(m, "open_path_in_explorer", lambda p: None)):
            p.start()
            self.addCleanup(p.stop)
        self.root = None

    def tearDown(self):
        self.close()

    def close(self):
        if self.root is not None:
            self.root.update()
            self.root.destroy()
            self.root = None

    def open(self):
        self.close()
        self.root = tk.Tk()
        self.app = m.PhotoVideoClassifierApp(self.root)
        self.root.update()
        return self.app

    def save(self, text):
        with open(os.path.join(self.data, m.SETTINGS_FILE), "w", encoding="utf-8") as f:
            f.write(text)

    def test_new_pc_gets_before_after_and_saved_choice_wins(self):
        self.assertFalse(self.open().video_var.get())
        for saved in (True, False):
            self.save(json.dumps({"folder_count": 20, "separate_video": saved}))
            self.assertEqual(self.open().video_var.get(), saved)

    def test_saved_settings_without_this_value_keep_old_default(self):
        self.assertTrue(m.normalize_default_settings({"folder_count": 20})["separate_video"])
        self.assertTrue(m.normalize_default_settings({"separate_video": "???"})["separate_video"])

    def test_choice_survives_restart(self):
        app = self.open()
        app.open_settings()
        app.video_var.set(True)
        app.close_settings(save=True)
        self.assertTrue(self.open().video_var.get())

    def test_new_pc_puts_one_before_and_one_after_video_in_each_folder(self):
        site = os.path.join(self.tmp, "현장")
        for hour in (9, 15):
            for k in range(1, 5):
                write_bytes(os.path.join(site, f"20261203_{hour:02d}0000_{k:03d}.jpg"), f"{hour}{k}".encode())
        for name in ("090500", "090700", "150500", "150700"):
            write_bytes(os.path.join(site, f"20261203_{name}.mp4"), name.encode())
        app = self.open()
        app.folder_count_var.set("2")
        app.add_folders([site])
        app.run_classification()
        end = time.time() + 20
        while app.view != "done" and time.time() < end:
            self.root.update()
            time.sleep(0.02)
        self.assertEqual(app.done_info["title"], "끝났어요")
        result = app.last_output_paths[0]
        self.assertFalse(os.path.exists(os.path.join(result, m.DEFAULT_VIDEO_FOLDER_NAME)))
        for folder in ("사진_01", "사진_02"):
            contents = []
            for n in os.listdir(os.path.join(result, folder)):
                if n.lower().endswith(".mp4"):
                    with open(os.path.join(result, folder, n), "rb") as f:
                        contents.append(f.read()[:2])
            self.assertEqual(sorted(contents), [b"09", b"15"], folder)


if __name__ == "__main__":
    unittest.main()
