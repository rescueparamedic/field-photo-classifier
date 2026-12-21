# -*- coding: utf-8 -*-
"""v4.4 화면 다듬기 테스트: 모든 화면이 화이트/블랙에서 오류 없이 그려지는지, 부드러운 그림이 쓰이는지,
Pillow가 없는 PC에서도(기본 그림) 화면이 뜨는지, 정리 중 모션이 도는지."""
import os
import shutil
import sys
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module  # noqa: E402

import tkinter as tk  # noqa: E402

m = load_module("clf_v44", os.environ.get("CLF_UI_PATH") or os.path.join(os.path.dirname(HERE), "photo_video_classifier_v4_4_polish.py"))
VIEWS = ["empty", "ready", "working", "done", "settings", "history", "feedback"]


class PolishTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v44_")
        self.site = os.path.join(self.tmp, "261203) 현장")
        os.makedirs(self.site)
        self.old = {k: os.environ.get(k) for k in ("PVC_DATA_DIR", "PVC_FEEDBACK_URL")}
        os.environ["PVC_DATA_DIR"] = self.tmp
        os.environ["PVC_FEEDBACK_URL"] = "http://127.0.0.1:9/x"
        self.orig = {k: getattr(m, k) for k in ("load_settings", "save_settings", "AA_AVAILABLE")}
        m.load_settings = lambda: {}
        m.save_settings = lambda s: None
        self.root = tk.Tk()
        self.root.geometry("400x560")
        self.app = m.PhotoVideoClassifierApp(self.root)

    def tearDown(self):
        self.root.update()
        self.root.destroy()
        for k, v in self.orig.items():
            setattr(m, k, v)
        for k, v in self.old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(self.tmp, ignore_errors=True)

    def show_all(self):
        self.app.selected_folders = [self.site]
        self.app.done_info = {"ok": True, "title": "끝났어요", "message": "결과 폴더를 열어 두었어요", "button": "결과 폴더 열기",
                              "button_command": lambda: None, "links": [("되돌리기", lambda: None)]}
        for view in VIEWS:
            self.app.show(view)
            self.root.update()

    def images_drawn(self):
        def walk(w):
            yield w
            for c in w.winfo_children():
                yield from walk(c)
        return sum(1 for w in walk(self.root) if isinstance(w, tk.Canvas) and w.find_withtag("all")
                   and any(w.type(i) == "image" for i in w.find_all()))

    def test_all_views_both_themes_with_smooth_drawing(self):
        self.assertTrue(m.AA_AVAILABLE)
        for theme in ("white", "black"):
            self.app.theme_var.set(theme)
            self.show_all()
            self.app.show("settings")
            self.root.update()
            self.assertGreater(self.images_drawn(), 3, "버튼·판·선택 버튼이 부드러운 그림으로 그려져야 함")
            self.assertEqual(self.root.cget("bg"), m.THEMES[theme]["bg"])

    def test_without_pillow_still_works(self):
        m.AA_AVAILABLE = False
        self.show_all()
        self.app.show("empty")
        self.root.update()
        self.assertEqual(self.app.feedback_link.cget("text"), "개선 요청")

    def test_spinner_moves(self):
        self.app.selected_folders = [self.site]
        self.app.show("working")
        a = self.app.spinner.angle
        time.sleep(0.1)
        self.root.update()
        self.assertNotEqual(self.app.spinner.angle, a)

    def test_settings_controls_still_work(self):
        self.app.folder_count_var.set("20")
        self.app.open_settings()
        self.app._step_count(1)
        self.assertEqual(self.app.folder_count_var.get(), "21")
        self.app.theme_var.set("black")
        self.root.update()
        self.assertEqual(self.app.view, "settings")
        self.app.close_settings(save=False)
        self.assertEqual(self.app.theme_var.get(), "white")

    def test_dark_titlebar_call_is_safe(self):
        m.set_dark_titlebar(self.root, True)
        m.set_dark_titlebar(self.root, False)


if __name__ == "__main__":
    unittest.main()
