# -*- coding: utf-8 -*-
"""설치 파일 만들기: dist/현장사진분류기.exe (파이썬·부품을 한 파일에 담음. 받는 사람은 따로 설치할 것 없음).
준비: python -m pip install pillow tkinterdnd2 pyinstaller pi-heif
먼저 tools/make_release.py로 release 폴더를 최신으로 만든 뒤 실행하세요.  사용: python tools/build_exe.py
"""
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    with open(os.path.join(ROOT, "tools", "pyinstaller_hidden_imports.txt"), encoding="utf-8") as fh:
        hidden = fh.read().split()
    work = os.path.join(tempfile.gettempdir(), "pvc_pyi_build")
    cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--onefile", "--windowed",
           "--name", "현장사진분류기", "--icon", os.path.join(ROOT, "assets", "app_icon.ico"),
           "--add-data", f"{os.path.join(ROOT, 'release')};release", "--add-data", f"{os.path.join(ROOT, 'assets')};assets",
           "--collect-all", "tkinterdnd2", "--collect-all", "pi_heif", "--hidden-import", "_pi_heif", "--copy-metadata", "pi_heif", *hidden,
           "--distpath", os.path.join(ROOT, "dist"), "--workpath", work, "--specpath", work, os.path.join(ROOT, "updater_launcher.py")]
    subprocess.run(cmd, check=True)
    print("만듦:", os.path.join(ROOT, "dist", "현장사진분류기.exe"))


if __name__ == "__main__":
    main()
