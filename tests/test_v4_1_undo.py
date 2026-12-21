# -*- coding: utf-8 -*-
"""v4.1 되돌리기 기록 테스트: 정리 → 프로그램 종료 → 다시 켜서 첫 화면 '되돌리기' → 기록 목록에서 골라 원상복구."""
import json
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

m = load_module("clf_v41", os.environ.get("CLF_UI_PATH") or os.path.join(os.path.dirname(HERE), "photo_video_classifier_v4_1_undo_history.py"))


def make_site(root, name, n=2):
    site = os.path.join(root, name)
    for b in range(n):
        for k in range(1, 4):
            write_bytes(os.path.join(site, f"20261203_1{b}0000_{k:03d}.jpg"), f"{name}{b}{k}".encode())
    write_bytes(os.path.join(site, "20261203_093000.mp4"), b"v1")
    return site


class UndoHistoryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v41_")
        self.hist = os.path.join(self.tmp, "undo_history.json")
        self.site = make_site(self.tmp, "261203) 현장A")
        self.orig = {k: getattr(m, k) for k in ("load_settings", "save_settings", "open_path_in_explorer", "history_path")}
        m.load_settings = lambda: {"mode": "move", "folder_count": 2}
        m.save_settings = lambda s: None
        m.open_path_in_explorer = lambda p: None
        m.history_path = lambda: self.hist
        self.orig_yes = m.messagebox.askyesno
        m.messagebox.askyesno = lambda *a, **k: True
        self.root = None

    def tearDown(self):
        self.close_app()
        for k, v in self.orig.items():
            setattr(m, k, v)
        m.messagebox.askyesno = self.orig_yes
        shutil.rmtree(self.tmp, ignore_errors=True)

    def start_app(self):
        self.root = tk.Tk()
        self.root.withdraw()
        return m.PhotoVideoClassifierApp(self.root)

    def close_app(self):
        if self.root is not None:
            self.root.update()
            self.root.destroy()
            self.root = None

    def classify(self, app, site):
        app.add_folders([site])
        app.run_classification()
        end = time.time() + 15
        while app.view != "done" and time.time() < end:
            self.root.update()
            time.sleep(0.02)
        self.assertEqual(app.view, "done")

    def test_first_screen_has_small_undo_button(self):
        app = self.start_app()
        self.assertEqual(app.view, "empty")
        self.assertIn("되돌리기", app.undo_link.cget("text"))
        app.open_history()
        self.assertEqual(app.view, "history")
        self.assertEqual(app.history_rows, [])

    def test_restore_after_restart_from_history(self):
        before = snapshot(self.site)
        app = self.classify_and_restart()
        app.open_history()
        self.assertEqual(len(app.history_rows), 1)
        entry = app.history_rows[0]
        self.assertGreater(entry["photo_count"], 0)
        app._ask_restore(entry["manifest"], entry["folders"], "현장A")
        self.assertEqual(app.done_info["title"], "원래대로 돌려놨어요")
        self.assertEqual({k: v for k, v in snapshot(self.site).items() if not k.startswith("classification_")}, before)
        self.assertTrue(json.load(open(self.hist, encoding="utf-8"))[0]["restored"])
        app.open_history()
        self.assertEqual(app.history_rows, [], "되돌린 작업은 목록에서 빠져야 함")

    def classify_and_restart(self):
        app = self.start_app()
        self.classify(app, self.site)
        self.assertFalse(os.path.isdir(self.site), "정리 후 폴더명에 분류완료 표시")
        self.close_app()
        return self.start_app()

    def test_newest_first_and_missing_manifest_hidden(self):
        site_b = make_site(self.tmp, "261204) 현장B")
        app = self.start_app()
        self.classify(app, self.site)
        app.clear_folders()
        self.classify(app, site_b)
        app.open_history()
        self.assertEqual([os.path.basename(e["folders"][0]) for e in app.history_rows],
                         ["261204) 현장B" + m.COMPLETED_MARKER_SUFFIX, "261203) 현장A" + m.COMPLETED_MARKER_SUFFIX])
        os.remove(app.history_rows[0]["manifest"])
        app.show("empty")
        app.open_history()
        self.assertEqual(len(app.history_rows), 1)

    def test_pick_manifest_file_directly(self):
        before = snapshot(self.site)
        app = self.classify_and_restart()
        os.remove(self.hist)  # 기록 목록이 없어도(예전 버전 작업) 파일을 직접 골라 되돌림
        app.open_history()
        self.assertEqual(app.history_rows, [])
        done = self.site + m.COMPLETED_MARKER_SUFFIX
        manifest = m.find_latest_manifest(done)
        orig = m.filedialog.askopenfilename
        m.filedialog.askopenfilename = lambda **k: manifest
        try:
            app.choose_manifest_file()
        finally:
            m.filedialog.askopenfilename = orig
        self.assertEqual(app.done_info["title"], "원래대로 돌려놨어요")
        self.assertEqual({k: v for k, v in snapshot(self.site).items() if not k.startswith("classification_")}, before)

    def test_broken_history_file_is_ignored(self):
        with open(self.hist, "w", encoding="utf-8") as f:
            f.write("{깨진 파일")
        app = self.start_app()
        app.open_history()
        self.assertEqual(app.history_rows, [])
        self.classify(app, self.site)
        self.assertEqual(len(m.undoable_history()), 1)


if __name__ == "__main__":
    unittest.main()
