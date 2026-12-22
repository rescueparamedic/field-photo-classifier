# -*- coding: utf-8 -*-
"""v4.6 아이콘 자동 교체: 프로그램 속 그림 = assets 그림, 창 아이콘 파일 교체, 우리 바로가기만 새 그림으로."""
import base64
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module  # noqa: E402

m = load_module("clf_v46", os.environ.get("CLF_UI_PATH") or os.path.join(ROOT, "photo_video_classifier_v4_6_icon.py"))


def set_link(lnk, target, icon):
    subprocess.run(["powershell", "-NoProfile", "-Command",
                    "$s=(New-Object -ComObject WScript.Shell).CreateShortcut($env:L);$s.TargetPath=$env:T;"
                    "if($env:I){$s.IconLocation=$env:I+',0'};$s.Save()"], env=dict(os.environ, L=lnk, T=target, I=icon), check=True)


def icon_of(lnk):
    return m._powershell("[Console]::OutputEncoding=[Text.Encoding]::UTF8;"
                         "(New-Object -ComObject WScript.Shell).CreateShortcut($env:L).IconLocation", {"L": lnk})


@unittest.skipUnless(sys.platform.startswith("win"), "Windows 전용")
class IconTests(unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp(prefix="v46_"))
        self.data, self.desk = os.path.join(self.tmp, "data"), os.path.join(self.tmp, "바탕 화면")
        os.makedirs(os.path.join(self.data, "assets")); os.makedirs(self.desk)
        self.exe = os.path.join(self.tmp, "FieldPhotoClassifier.exe")
        self.other = os.path.join(self.tmp, "pythonw.exe")
        self.custom = os.path.join(self.tmp, "my.ico")
        for p in (self.exe, self.other, self.custom):
            with open(p, "wb") as f:
                f.write(b"MZ")
        new = dict(PVC_DATA_DIR=self.data, PVC_DESKTOP_DIR=self.desk, PVC_LAUNCHER_EXE=self.exe)
        self.old = {k: os.environ.get(k) for k in new}
        os.environ.update(new)
        self.icon = os.path.join(self.data, "assets", "app_icon.ico")

    def tearDown(self):
        for k, v in self.old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(self.tmp, ignore_errors=True)

    def lnk(self, name):
        return os.path.join(self.desk, name + ".lnk")

    def test_embedded_icon_is_the_assets_icon(self):
        with open(os.path.join(ROOT, "assets", "app_icon.ico"), "rb") as f:
            self.assertEqual(base64.b64decode(m.APP_ICON_B64), f.read())

    def test_window_icon_is_replaced_only_in_installed_data_folder(self):
        with open(self.icon, "wb") as f:
            f.write(b"old")
        os.environ.pop("PVC_DATA_DIR")
        m.ensure_app_icon()
        with open(self.icon, "rb") as f:
            self.assertEqual(f.read(), b"old")
        os.environ["PVC_DATA_DIR"] = self.data
        m.ensure_app_icon()
        with open(self.icon, "rb") as f:
            self.assertEqual(f.read(), base64.b64decode(m.APP_ICON_B64))

    def test_only_our_shortcuts_change(self):
        set_link(self.lnk("현장 사진 분류기 (자동 업데이트)"), self.exe, self.exe)
        set_link(self.lnk("직접 만든 바로가기"), self.exe, "")
        set_link(self.lnk("그림을 고른 바로가기"), self.exe, self.custom)
        set_link(self.lnk("현장 사진 분류기"), self.other, self.custom)
        self.assertEqual(m.refresh_shortcut_icons(), "done")
        new = m.shortcut_icon_path() + ",0"
        self.assertEqual(icon_of(self.lnk("현장 사진 분류기 (자동 업데이트)")).lower(), new.lower())
        self.assertEqual(icon_of(self.lnk("직접 만든 바로가기")).lower(), new.lower())
        self.assertEqual(icon_of(self.lnk("그림을 고른 바로가기")).lower(), (self.custom + ",0").lower())
        self.assertEqual(icon_of(self.lnk("현장 사진 분류기")).lower(), (self.custom + ",0").lower())
        self.assertEqual(m.refresh_shortcut_icons(), "skip")

    def test_new_shortcut_uses_new_icon(self):
        m.shortcut_startup()
        self.assertEqual(icon_of(self.lnk("현장 사진 분류기")).lower(), (m.shortcut_icon_path() + ",0").lower())

    def test_empty_desktop_and_python_run(self):
        self.assertEqual(m.refresh_shortcut_icons(), "done")
        os.environ.pop("PVC_LAUNCHER_EXE")
        self.assertEqual(m.refresh_shortcut_icons(), "skip")


if __name__ == "__main__":
    unittest.main()
