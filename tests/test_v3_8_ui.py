# -*- coding: utf-8 -*-
"""v3.8 화면 테스트: 실제 Tk 창을 띄워 단계 표시·버튼 문구·폴더 추가/제거·세부설정 접기를 확인."""
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module, write_bytes  # noqa: E402

# 이 파일은 v3.8 화면 자체를 검사합니다(v3.9 화면 검사는 test_v3_9_smart.py)
m = load_module("clf_v38_ui", os.path.join(os.path.dirname(HERE), "photo_video_classifier_v3_8_step_ui.py"))

import tkinter as tk  # noqa: E402


class StepUiTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="ui_")
        self.site = os.path.join(self.tmp, "261203) 테스트 현장")
        for b in range(3):
            for k in range(1, 6):
                write_bytes(os.path.join(self.site, f"20261203_1200{b:02d}_{k:03d}.jpg"))
        write_bytes(os.path.join(self.site, "20261203_120500.mp4"))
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
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_initial_state_disables_start(self):
        self.assertEqual(self.app.badge1.state, "active")
        self.assertEqual(self.app.badge3.state, "wait")
        self.assertFalse(self.app.start_button.enabled)

    def test_add_folder_updates_steps_and_cards(self):
        self.app.apply_sanitized_folders([self.site])
        self.root.update_idletasks()
        self.assertEqual(self.app.badge1.state, "done")
        self.assertTrue(self.app.start_button.enabled)
        info = self.app.folder_info[self.site]
        self.assertEqual((info["photos"], info["videos"], info["bursts"]), (15, 1, 3))
        self.assertIn("연사 3회", self.app.auto_card.desc)
        self.app.distribution_var.set(m.DISTRIBUTION_AUTO)
        self.assertEqual(self.app.start_button.title, "▶ 세트 만들기")
        self.app.distribution_var.set(m.DISTRIBUTION_SERIAL)
        self.app.folder_count_var.set("12")
        self.assertEqual(self.app.start_button.title, "▶ 12개 세트 만들기")
        self.app.remove_folder(self.site)
        self.assertEqual(self.app.selected_folders, [])
        self.assertFalse(self.app.start_button.enabled)

    def test_details_toggle_and_mode_badge(self):
        self.assertFalse(self.app.details.winfo_ismapped())
        self.app.toggle_details(True)
        self.root.update()
        self.assertTrue(self.app.details.winfo_manager())
        self.app.mode_var.set("move")
        self.assertIn("이동", self.app.mode_badge.cget("text"))
        self.app.mode_var.set("copy")
        self.assertIn("복사", self.app.mode_badge.cget("text"))

    def test_options_roundtrip(self):
        self.app.distribution_var.set(m.DISTRIBUTION_AUTO)
        self.app.video_var.set(False)
        self.app.video_per_folder_var.set("2")
        opts = self.app.current_options()
        self.assertEqual((opts.distribution_mode, opts.separate_video, opts.video_per_folder, opts.copy_mode), ("auto", False, 2, True))
        self.app.folder_count_var.set("x")
        with self.assertRaises(ValueError):
            self.app.current_options()

    def test_completed_folder_is_not_offered_again(self):
        done = os.path.join(self.tmp, "261201) 끝난 현장 (분류완료)")
        write_bytes(os.path.join(done, "사진_01", "a.jpg"))
        self.app.apply_sanitized_folders([done])
        self.assertTrue(self.app.folder_info[done]["completed"])
        self.assertFalse(self.app.start_button.enabled)
        self.assertIn("분류 완료", self.app.start_button.title)
        self.app.apply_sanitized_folders([self.site])
        self.assertTrue(self.app.start_button.enabled)
        self.assertIn("사진 15장", self.app.start_button.subtitle)

    def test_engine_progress_callback(self):
        calls = []
        res = m.classify_photo_video_files_engine(self.site, m.ClassificationOptions(folder_count=5, copy_mode=True),
                                                  progress=lambda d, t: calls.append((d, t)))
        self.assertEqual(calls[-1], (16, 16))
        self.assertEqual(len(calls), 16)
        self.assertEqual(res.photo_count, 15)


if __name__ == "__main__":
    unittest.main()
