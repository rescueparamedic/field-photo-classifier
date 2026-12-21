# -*- coding: utf-8 -*-
"""v4.0 '버튼 하나' 화면 테스트: 실제 Tk 창으로 폴더 놓기 → 나누기 → 정리 중 → 끝(결과 폴더 자동 열기), 설정, 화이트/블랙."""
import os
import shutil
import sys
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module, write_bytes, snapshot  # noqa: E402

import tkinter as tk  # noqa: E402

m = load_module("clf_v40", os.path.join(os.path.dirname(HERE), "photo_video_classifier_v4_0_simple.py"))


class SimpleUiTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v40_")
        self.site = os.path.join(self.tmp, "261203) 테스트 현장")
        for b in range(2):
            for k in range(1, 5):
                write_bytes(os.path.join(self.site, f"20261203_1{b}0000_{k:03d}.jpg"), f"{b}{k}".encode())
        write_bytes(os.path.join(self.site, "20261203_093000.mp4"), b"v1")
        write_bytes(os.path.join(self.site, "20261203_113000.mp4"), b"v2")
        self.saved = {}
        self.opened = []
        self.patches = {"load_settings": lambda: dict(self.saved), "save_settings": lambda s: self.saved.update(s),
                        "open_path_in_explorer": lambda p: self.opened.append(p)}
        self.orig = {k: getattr(m, k) for k in self.patches}
        for k, v in self.patches.items():
            setattr(m, k, v)
        self.orig_yes = m.messagebox.askyesno
        self.root = tk.Tk()
        self.root.withdraw()
        self.app = m.PhotoVideoClassifierApp(self.root)

    def tearDown(self):
        self.root.after(50)
        self.root.update()
        self.root.destroy()
        for k, v in self.orig.items():
            setattr(m, k, v)
        m.messagebox.askyesno = self.orig_yes
        shutil.rmtree(self.tmp, ignore_errors=True)

    def pump_until(self, cond, seconds=15):
        end = time.time() + seconds
        while time.time() < end:
            self.root.update()
            if cond():
                return
            time.sleep(0.02)
        self.fail("시간 안에 끝나지 않음")

    def test_flow_drop_run_spinner_done_and_auto_open(self):
        self.assertEqual(self.app.view, "empty")
        self.app.add_folders([self.site])
        self.assertEqual(self.app.view, "ready")
        self.app.folder_count_var.set("3")
        self.app.run_classification()
        self.assertEqual(self.app.view, "working")
        self.root.update()
        a1 = self.app.spinner.angle
        time.sleep(0.1)
        self.root.update()
        self.assertNotEqual(self.app.spinner.angle, a1, "정리 중 모션이 돌아가야 함")
        start = time.time()
        self.pump_until(lambda: self.app.view == "done")
        self.assertGreaterEqual(time.time() - start, 0.9, "모션이 너무 짧게 사라지면 안 됨")
        self.assertTrue(self.app.done_info["ok"])
        self.assertEqual(self.app.done_info["title"], "끝났어요")
        self.assertEqual(len(self.opened), 1, "끝나면 결과 폴더가 자동으로 열려야 함")
        self.assertTrue(self.opened[0].endswith(m.COMPLETED_MARKER_SUFFIX))
        self.assertTrue(os.path.isdir(os.path.join(self.opened[0], "사진_01")))

    def test_undo_restores_everything(self):
        before = snapshot(self.site)
        self.app.mode_var.set("move")
        m.messagebox.askyesno = lambda *a, **k: True
        self.app.add_folders([self.site])
        self.app.folder_count_var.set("2")
        self.app.run_classification()
        self.pump_until(lambda: self.app.view == "done")
        self.app._ask_restore(self.app.last_manifest_path, "")
        self.assertEqual(self.app.done_info["title"], "원래대로 돌려놨어요")
        self.assertEqual(snapshot(self.site), before)

    def test_completed_folder_offers_open_and_undo(self):
        self.app.add_folders([self.site])
        self.app.folder_count_var.set("2")
        self.app.run_classification()
        self.pump_until(lambda: self.app.view == "done")
        done_folder = self.opened[0]
        self.app.clear_folders()
        self.app.add_folders([done_folder])
        self.assertEqual(self.app.view, "done")
        self.assertEqual(self.app.done_info["title"], "이미 정리된 폴더예요")
        self.assertIn("되돌리기", [t for t, _c in self.app.done_info["links"]])

    def test_settings_hidden_until_gear_and_theme_saved(self):
        self.app.add_folders([self.site])
        self.assertFalse(hasattr(self.app, "count_entry"), "설정 항목은 처음엔 보이지 않아야 함")
        self.app.open_settings()
        self.assertEqual(self.app.view, "settings")
        self.app.theme_var.set("black")
        self.root.update()
        self.assertEqual(self.root.cget("bg"), m.THEMES["black"]["bg"])
        self.app.folder_count_var.set("7")
        self.app.close_settings(save=True)
        self.assertEqual(self.app.view, "ready")
        self.assertEqual((self.saved["theme"], self.saved["folder_count"], self.saved["distribution_mode"]), ("black", 7, "smart"))
        self.assertNotIn("video_per_folder_entry", vars(self.app))

    def test_settings_cancel_reverts(self):
        self.app.folder_count_var.set("20")
        self.app.open_settings()
        self.app.folder_count_var.set("5")
        self.app.theme_var.set("black")
        self.root.update()
        self.app.close_settings(save=False)
        self.root.update()
        self.assertEqual((self.app.folder_count_var.get(), self.app.theme_var.get()), ("20", "white"))
        self.assertEqual(self.saved, {})

    def test_theme_setting_normalized(self):
        self.assertEqual(m.normalize_default_settings({})["theme"], "white")
        self.assertEqual(m.normalize_default_settings({"theme": "BLACK"})["theme"], "black")
        self.assertEqual(m.normalize_default_settings({"theme": "x"})["theme"], "white")

    def test_icon_file_exists(self):
        self.assertTrue(os.path.isfile(m.APP_ICON_PATH))


if __name__ == "__main__":
    unittest.main()
