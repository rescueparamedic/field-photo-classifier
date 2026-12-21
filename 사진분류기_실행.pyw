# -*- coding: utf-8 -*-
"""현장 사진 분류기 실행기 (바탕화면 바로가기가 이 파일을 실행합니다).

같은 폴더에 있는 photo_video_classifier_vX_Y_*.py 중 버전이 가장 높은 파일을 찾아 실행합니다.
새 버전 파일(예: v3_9)이 이 폴더에 생기면 바로가기를 고치지 않아도 다음 실행부터 자동으로 그 버전이 열립니다.
특정 버전을 고정하고 싶으면 같은 폴더의 '실행버전_고정.txt'에 파일 이름 한 줄을 적으세요(지우면 다시 최신 자동).
"""
import os
import re
import runpy
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
PATTERN = re.compile(r"^photo_video_classifier_v(\d+)_(\d+)(?:_(\d+))?(?:_[^\\/]*)?\.py$", re.IGNORECASE)
PIN_FILE = os.path.join(HERE, "실행버전_고정.txt")
LOG_FILE = os.path.join(HERE, "실행오류_기록.txt")


def pick_program() -> str:
    if os.path.isfile(PIN_FILE):
        with open(PIN_FILE, encoding="utf-8-sig") as fh:
            name = fh.read().strip()
        if name:
            path = os.path.join(HERE, os.path.basename(name))
            if not os.path.isfile(path):
                raise FileNotFoundError(f"'실행버전_고정.txt'에 적힌 파일이 없습니다: {name}")
            return path
    found = []
    for name in os.listdir(HERE):
        match = PATTERN.match(name)
        if match:
            version = tuple(int(x or 0) for x in match.groups())
            found.append((version, os.path.getmtime(os.path.join(HERE, name)), name))
    if not found:
        raise FileNotFoundError("이 폴더에서 photo_video_classifier_v*.py 파일을 찾지 못했습니다.\n" + HERE)
    found.sort()
    return os.path.join(HERE, found[-1][2])


def main() -> None:
    path = ""
    try:
        path = pick_program()
        sys.path.insert(0, HERE)
        os.chdir(HERE)
        runpy.run_path(path, run_name="__main__")
    except SystemExit:
        raise
    except BaseException:
        detail = traceback.format_exc()
        try:
            with open(LOG_FILE, "a", encoding="utf-8") as fh:
                fh.write(f"\n=== {os.path.basename(path) or '(파일 선택 전)'}\n{detail}")
        except OSError:
            pass
        try:
            import tkinter as tk
            from tkinter import messagebox

            root = tk.Tk()
            root.withdraw()
            messagebox.showerror(
                "사진 분류기 실행 실패",
                f"실행 파일: {os.path.basename(path) or '없음'}\n\n{detail[-1500:]}\n\n같은 내용이 '실행오류_기록.txt'에 저장되었습니다.",
            )
            root.destroy()
        except Exception:
            pass


if __name__ == "__main__":
    main()
