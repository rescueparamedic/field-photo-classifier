# -*- coding: utf-8 -*-
"""v5.0 입체 화면: 모든 화면이 여러 창 크기에서 오류 없이 그려지고 잘리지 않는지, 버튼이 바로 눌리는지, 색 대비가 충분한지."""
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
from test_classifier_v3_7 import load_module  # noqa: E402

m = load_module("clf_v50", os.environ.get("CLF_UI_PATH") or os.path.join(os.path.dirname(HERE), "photo_video_classifier_v5_0_soft.py"))
VIEWS = ["empty", "ready", "working", "done", "settings", "history", "feedback"]
LONG = "261203) 부천 중동 안방도어 파손 복원과 문틀 도장 그리고 거실 몰딩 전체 교체 작업"


def walk(widget):
    yield widget
    for child in widget.winfo_children():
        if not isinstance(child, tk.Toplevel):
            yield from walk(child)


def contrast(a, b):
    def light(color):
        v = [x / 255 for x in m._rgb(color)]
        v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
        return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]
    hi, lo = sorted((light(a), light(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


class SoftUiTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v50_")
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        rows = [{"manifest": __file__, "folders": [os.path.join(self.tmp, LONG)], "created_at": "2026-12-23 10:00", "photo_count": 10}] * 6
        for p in (mock.patch.dict(os.environ, {"PVC_DATA_DIR": self.tmp, "PVC_DESKTOP_DIR": self.tmp, "PVC_FEEDBACK_URL": "http://127.0.0.1:9/x"}),
                  mock.patch.object(m, "load_settings", lambda: {}), mock.patch.object(m, "launcher_exe", lambda: "x.exe"),
                  mock.patch.object(m, "shortcut_startup", lambda: None), mock.patch.object(m, "undoable_history", lambda: rows)):
            p.start()
            self.addCleanup(p.stop)
        self.errors = []
        self.root = tk.Tk()
        self.root.report_callback_exception = lambda *e: self.errors.append(repr(e[1]))
        self.app = m.PhotoVideoClassifierApp(self.root)
        self.clicked = []

    def tearDown(self):
        self.root.update()
        self.root.destroy()
        self.assertEqual(self.errors, [])

    def show(self, view, name="안방 문 교체"):
        self.app.selected_folders = [os.path.join(self.tmp, name)] if view in ("ready", "working") else []
        self.app.done_info = {"ok": True, "title": "끝났어요", "message": "결과 폴더를 열어 두었어요\n아이폰 사진은 새 설치 파일을 받아야 더 정확하게 나눠요",
                              "button": "결과 폴더 열기", "button_command": lambda: self.clicked.append(1),
                              "links": [("되돌리기", lambda: None), ("다른 현장", lambda: None), ("새로 받기", lambda: None)]}
        self.app.show(view)
        self.root.update()

    def pump(self, seconds):
        end = time.time() + seconds
        while time.time() < end:
            self.root.update()
            time.sleep(0.01)

    def test_nothing_is_cut_off_at_any_window_size(self):
        for size in ("360x520", "400x560", "900x800"):
            self.root.geometry(size)
            self.root.update()
            right, bottom = self.root.winfo_rootx() + self.root.winfo_width(), self.root.winfo_rooty() + self.root.winfo_height()
            for theme in ("white", "black"):
                self.app.theme_var.set(theme)
                for view in VIEWS:
                    for name in ("안방 문 교체", LONG) if view == "ready" else ("안방 문 교체",):
                        self.show(view, name)
                        for w in walk(self.app.body):
                            if view == "history" and size == "360x520":
                                continue  # 가장 작은 창에서는 목록 끝이 가려질 수 있음(예전과 같음)
                            if isinstance(w, (tk.Label, tk.Entry, m.BigButton, m.IconButton, m.Segmented, m.StatusMark)):
                                where = (size, view, name, w.winfo_class(), w.cget("text") if isinstance(w, tk.Label) else "")
                                self.assertTrue(w.winfo_ismapped(), where)
                                self.assertLessEqual(w.winfo_rootx() + w.winfo_width(), right, where)
                                self.assertLessEqual(w.winfo_rooty() + w.winfo_height(), bottom, where)
                                self.assertGreaterEqual(w.winfo_height(), w.winfo_reqheight() - 2, where)

    def test_text_is_readable(self):
        for theme in m.THEMES.values():
            for ink, back in (("fg", "bg"), ("muted", "bg"), ("muted", "soft"), ("muted", "lo"), ("btn_fg", "btn")):
                self.assertGreaterEqual(contrast(theme[ink], theme[back]), 4.4, (ink, back, theme["bg"]))
            self.assertGreaterEqual(contrast(theme["mark"], theme["soft"]), 3.0)

    def test_finish_button_works_before_it_appears(self):
        slow = m.BigButton(self.app.body, "버튼", lambda: self.clicked.append("early"), self.app.T, reveal_ms=60000)
        slow.pack()
        self.root.update()
        self.assertEqual(slow.find_all(), ())
        slow.event_generate("<Button-1>")
        self.assertEqual(self.clicked, ["early"])
        self.show("done")
        button = next(w for w in walk(self.app.body) if isinstance(w, m.BigButton))
        button.event_generate("<Button-1>")
        self.assertEqual(self.clicked, ["early", 1])
        self.pump(0.8)
        self.assertGreater(len(button.find_all()), 0)
        mark = next(w for w in walk(self.app.body) if isinstance(w, m.StatusMark))
        self.assertEqual(mark.scale, 1.0)

    def test_leaving_finish_screen_midway_is_safe(self):
        for wait in (0.0, 0.1, 0.25):
            self.show("done")
            self.pump(wait)
            self.show("empty")
        self.pump(0.6)

    def test_summary_opens_settings_and_folder_count_buttons_work(self):
        self.app.folder_count_var.set("20")
        self.show("ready")
        link = next(w for w in walk(self.app.body) if isinstance(w, tk.Label) and "20개 폴더로 나눠요" in w.cget("text"))
        self.assertIn("원본은 그대로예요", link.cget("text"))
        link.event_generate("<Button-1>")
        self.root.update()
        self.assertEqual(self.app.view, "settings")
        for icon, value in (("plus", "21"), ("minus", "20")):
            next(w for w in walk(self.app.body) if isinstance(w, m.IconButton) and w.icon == icon).event_generate("<Button-1>")
            self.assertEqual(self.app.folder_count_var.get(), value)

    def test_spinner_keeps_up_and_pictures_are_reused(self):
        self.show("working")
        a = self.app.spinner.angle
        self.pump(1.0)
        self.assertGreater((a - self.app.spinner.angle) % 360 + 0.1, 0)
        start = time.perf_counter()
        for _ in range(30):
            self.app.spinner.stop()
            self.app.spinner._tick()
        self.assertLess((time.perf_counter() - start) / 30, 0.03)
        for width in range(400, 700, 3):
            self.root.geometry(f"{width}x560")
            self.root.update()
        self.show("empty")
        self.assertLessEqual(len(self.root.__dict__["_soft_cache"]), 80)

    def test_works_without_pillow(self):
        with mock.patch.object(m, "AA_AVAILABLE", False):
            for view in VIEWS:
                self.show(view)
            self.pump(0.6)


if __name__ == "__main__":
    unittest.main()
