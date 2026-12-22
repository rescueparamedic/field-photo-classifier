# -*- coding: utf-8 -*-
"""v4.5 바탕화면 바로가기: 첫 실행 한 번 자동 생성, 지우면 다시 안 만듦, 버튼으로 다시 만들기,
다른 프로그램(관리자용) 바로가기는 덮어쓰지 않음, exe는 사용자 폴더로 복사."""
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module  # noqa: E402

m = load_module("clf_v45", os.environ.get("CLF_UI_PATH") or os.path.join(os.path.dirname(HERE), "photo_video_classifier_v4_5_shortcut.py"))


@unittest.skipUnless(sys.platform.startswith("win"), "Windows 전용")
class ShortcutTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v45_")
        self.data = os.path.join(self.tmp, "data"); os.makedirs(self.data)
        self.desk = os.path.join(self.tmp, "바탕 화면"); os.makedirs(self.desk)
        self.dl = os.path.join(self.tmp, "다운로드"); os.makedirs(self.dl)
        self.exe = os.path.join(self.dl, "FieldPhotoClassifier.exe")
        with open(self.exe, "wb") as f:
            f.write(b"MZ fake launcher v1")
        self.keys = ("PVC_DATA_DIR", "PVC_DESKTOP_DIR", "PVC_LAUNCHER_EXE")
        self.old = {k: os.environ.get(k) for k in self.keys}
        os.environ.update(PVC_DATA_DIR=self.data, PVC_DESKTOP_DIR=self.desk, PVC_LAUNCHER_EXE=self.exe)
        self.lnk = os.path.join(self.desk, "현장 사진 분류기.lnk")
        self.installed = os.path.join(self.data, "FieldPhotoClassifier.exe")

    def tearDown(self):
        for k, v in self.old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_first_run_makes_shortcut_to_installed_copy(self):
        self.assertEqual(m.auto_shortcut_once(), "made")
        self.assertTrue(os.path.isfile(self.lnk))
        self.assertTrue(os.path.isfile(self.installed))
        self.assertTrue(os.path.samefile(m.shortcut_target(self.lnk), self.installed))
        os.remove(self.exe)  # 다운로드 폴더를 정리해도
        self.assertTrue(os.path.isfile(m.shortcut_target(self.lnk)))  # 바로가기는 살아 있음

    def test_deleted_shortcut_is_not_recreated_automatically(self):
        m.auto_shortcut_once()
        os.remove(self.lnk)
        self.assertEqual(m.auto_shortcut_once(), "skip")
        self.assertFalse(os.path.exists(self.lnk))

    def test_button_recreates(self):
        m.auto_shortcut_once()
        os.remove(self.lnk)
        self.assertEqual(m.make_desktop_shortcut(), "made")
        self.assertTrue(os.path.isfile(self.lnk))
        self.assertEqual(m.make_desktop_shortcut(), "made")  # 여러 번 눌러도 하나
        self.assertEqual(len([n for n in os.listdir(self.desk) if n.endswith(".lnk")]), 1)

    def test_other_programs_shortcut_is_kept(self):
        other = os.path.join(self.tmp, "pythonw.exe")
        open(other, "wb").close()
        self.assertTrue(m.write_shortcut(self.lnk, other))  # 관리자용 바로가기 흉내
        self.assertEqual(m.auto_shortcut_once(), "exists")
        self.assertTrue(os.path.samefile(m.shortcut_target(self.lnk), other))
        self.assertEqual(m.make_desktop_shortcut(), "made")
        self.assertTrue(os.path.samefile(m.shortcut_target(self.lnk), other))
        alt = os.path.join(self.desk, "현장 사진 분류기 (자동 업데이트).lnk")
        self.assertTrue(os.path.samefile(m.shortcut_target(alt), self.installed))

    def test_admin_and_python_run_skip(self):
        m.save_feedback_profile(admin=True)
        self.assertEqual(m.auto_shortcut_once(), "skip")
        os.environ.pop("PVC_LAUNCHER_EXE")
        m.save_feedback_profile(admin=False)
        self.assertEqual(m.auto_shortcut_once(), "skip")
        self.assertEqual(m.make_desktop_shortcut(), "no_exe")
        self.assertEqual(os.listdir(self.desk), [])

    def test_newer_installer_replaces_copy(self):
        m.auto_shortcut_once()
        with open(self.exe, "wb") as f:
            f.write(b"MZ fake launcher v2 longer")
        m.auto_shortcut_once()
        with open(self.installed, "rb") as f:
            self.assertIn(b"v2", f.read())

    def test_old_installer_does_not_replace_newer_copy(self):
        m.auto_shortcut_once()
        with open(self.installed, "wb") as f:
            f.write(b"MZ newer installer")
        os.utime(self.exe, (1_700_000_000, 1_700_000_000))
        m.auto_shortcut_once()
        with open(self.installed, "rb") as f:
            self.assertEqual(f.read(), b"MZ newer installer")


if __name__ == "__main__":
    unittest.main()
