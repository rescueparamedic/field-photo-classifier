# -*- coding: utf-8 -*-
"""v4.10 사용방법 창: 첫 화면 버튼 위치·글씨, 두 쪽 전환, 닫기, 창 크기, 다른 창과의 관계, 설명과 실제 이름 일치."""
import os
import runpy
import shutil
import sys
import tempfile
import tkinter as tk
import unittest
from datetime import datetime
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module  # noqa: E402

m = load_module("clf_v410", os.environ.get("CLF_UI_PATH") or os.path.join(ROOT, "photo_video_classifier_v4_10_guide.py"))


def texts(widget):
    found = [widget.cget("text")] if isinstance(widget, tk.Label) else []
    for child in widget.winfo_children():
        found += texts(child)
    return found


class GuideTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v410_")
        patch = mock.patch.dict(os.environ, {"PVC_DATA_DIR": self.tmp, "PVC_DESKTOP_DIR": self.tmp, "PVC_FEEDBACK_URL": "http://127.0.0.1:9/x",
                                             "PVC_WEATHER_URL": "http://127.0.0.1:9/{}"})
        patch.start()
        self.addCleanup(patch.stop)
        self.root = tk.Tk()
        self.app = m.PhotoVideoClassifierApp(self.root)
        self.root.update()

    def tearDown(self):
        self.root.update()
        self.root.destroy()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_link_is_right_of_feedback_with_same_font(self):
        guide, feedback, undo = self.app.guide_link, self.app.feedback_link, self.app.undo_link
        self.assertEqual(guide.cget("text"), "사용방법")
        self.assertEqual((guide.cget("font"), guide.cget("fg")), (feedback.cget("font"), feedback.cget("fg")))
        self.assertLess(undo.winfo_rootx(), feedback.winfo_rootx())
        self.assertLess(feedback.winfo_rootx(), guide.winfo_rootx())
        self.assertEqual(guide.winfo_rooty(), feedback.winfo_rooty())

    def test_admin_row_still_fits(self):
        m.save_feedback_profile(admin=True)
        self.app.show("empty")
        self.root.update()
        self.assertEqual(self.app.admin_link.cget("text"), "요청 모아보기")
        self.assertLessEqual(self.app.admin_link.winfo_rootx() + self.app.admin_link.winfo_width(),
                             self.root.winfo_rootx() + self.root.winfo_width() - m.PAD)

    def test_click_opens_both_pages_and_closes(self):
        self.app.guide_link.event_generate("<Button-1>")
        self.app.guide_link.event_generate("<ButtonRelease-1>")
        self.root.update()
        self.assertIsNotNone(self.app.guide_window)
        for name, steps in m.GUIDE_PAGES.items():
            self.app.guide_page.set(name)
            self.root.update()
            shown = [x.replace("\n", " ") for x in texts(self.app.guide_pages[name])]
            for title, text in steps:
                self.assertIn(title, shown)
                self.assertIn(text, shown)
            page = self.app.guide_pages[name]
            top = self.root.winfo_containing(page.winfo_rootx() + 40, page.winfo_rooty() + 8)
            if top is not None and str(top).startswith(str(self.app.guide_window)):
                self.assertTrue(str(top).startswith(str(page)))
        self.app.close_guide()
        self.app.close_guide()
        self.assertIsNone(self.app.guide_window)

    def test_popup_fits_main_window_in_both_themes(self):
        for theme in ("white", "black"):
            self.app.theme_var.set(theme)
            self.app.show("empty")
            self.app.open_guide()
            self.root.update()
            self.assertLessEqual(self.app.guide_window.winfo_width(), self.root.winfo_width())
            self.assertLessEqual(self.app.guide_window.winfo_height(), self.root.winfo_height())

    def test_replaces_greeting_and_closes_when_folder_is_dropped(self):
        self.app._open_greeting(m.compose_greeting(datetime.now()), None)
        self.app.open_guide()
        self.assertIsNone(self.app.greeting_window)
        self.app._show_greeting(None)  # 늦게 도착한 인사말은 설명을 가리지 않음
        self.assertIsNone(self.app.greeting_window)
        self.app.selected_folders = [self.tmp]
        self.app.show("ready")
        self.assertIsNone(self.app.guide_window)

    def test_text_uses_real_folder_names(self):
        words = " ".join(text for steps in m.GUIDE_PAGES.values() for _t, text in steps).replace(chr(160), " ")
        self.assertIn(m.DEFAULT_RESERVE_FOLDER_NAME, words)
        self.assertIn(m.DEFAULT_PHOTO_PREFIX + "01", words)

    def test_version_4_10_is_newer_than_4_9(self):
        newer = runpy.run_path(os.path.join(ROOT, "updater_launcher.py"), run_name="launcher")["version_tuple"]
        self.assertGreater(newer("4.10"), newer("4.9"))
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        from make_release import newest_program, read_app_version
        self.assertGreaterEqual(newer(read_app_version(newest_program())), newer("4.10"))


if __name__ == "__main__":
    unittest.main()
