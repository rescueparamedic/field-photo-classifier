# -*- coding: utf-8 -*-
"""현장 사진 분류기 — 여러 사람용 실행기(자동 업데이트).

설치 파일(현장사진분류기.exe)이 이 코드입니다. 켤 때마다:
  1) 인터넷에서 최신 버전 정보(version.json)를 확인합니다(최대 몇 초, 인터넷이 없으면 건너뜀).
  2) 더 새 버전이 있으면 받아서 내용이 맞는지(sha256) 확인한 뒤 바꿉니다. 이전 버전은 남겨 둡니다.
  3) 프로그램을 실행합니다. 새 버전이 켜지다가 오류가 나면 자동으로 이전 버전으로 돌아가 실행합니다.

사용자별 데이터 폴더: %LOCALAPPDATA%\\FieldPhotoClassifier
  app\\classifier.py      지금 쓰는 프로그램      app\\classifier_prev.py  바로 전 버전
  app\\installed.json     설치된 버전 정보        update_log.txt           업데이트 기록
  설정(photo_video_classifier_settings.json), 되돌리기 기록(undo_history.json)도 이 폴더에 저장됩니다.
고객 사진은 어디로도 보내지 않습니다. 인터넷으로 받는 것은 프로그램 파일뿐입니다.

시험용 환경변수: PVC_UPDATE_URL(버전 정보 주소), PVC_DATA_DIR(데이터 폴더), PVC_BUNDLED_DIR(설치 파일에 든 기본 버전 폴더)
"""
import hashlib
import json
import os
import runpy
import shutil
import sys
import traceback
import urllib.request
from datetime import datetime

LAUNCHER_VERSION = 1  # 새 버전이 더 높은 실행기를 요구하면(min_launcher) 설치 파일을 새로 받아야 함
REPO = "rescueparamedic/field-photo-classifier"
DEFAULT_UPDATE_URL = f"https://raw.githubusercontent.com/{REPO}/main/release/version.json"
DOWNLOAD_PAGE = f"https://github.com/{REPO}/releases/latest"
CHECK_TIMEOUT = 4
DOWNLOAD_TIMEOUT = 30
APP_FILE = "classifier.py"
PREV_FILE = "classifier_prev.py"
INFO_FILE = "installed.json"


# ------------------------------------------------------------------ 경로
def update_url() -> str:
    return os.environ.get("PVC_UPDATE_URL", "").strip() or DEFAULT_UPDATE_URL


def data_dir() -> str:
    path = os.environ.get("PVC_DATA_DIR", "").strip()
    if not path:
        base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
        path = os.path.join(base, "FieldPhotoClassifier")
    os.makedirs(os.path.join(path, "app"), exist_ok=True)
    return path


def bundled_dir() -> str:
    """설치 파일 안에 들어 있는 기본 버전(release 폴더) 위치."""
    env = os.environ.get("PVC_BUNDLED_DIR", "").strip()
    if env:
        return env
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, "release")


def app_path(name: str = APP_FILE) -> str:
    return os.path.join(data_dir(), "app", name)


# ------------------------------------------------------------------ 기록·정보
def log(message: str) -> None:
    try:
        path = os.path.join(data_dir(), "update_log.txt")
        if os.path.isfile(path) and os.path.getsize(path) > 200_000:
            os.replace(path, path + ".old")
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} {message}\n")
    except OSError:
        pass


def version_tuple(text: object) -> tuple:
    parts = []
    for piece in str(text or "").lower().lstrip("v").split("."):
        digits = "".join(ch for ch in piece if ch.isdigit())
        parts.append(int(digits) if digits else 0)
    while parts and parts[-1] == 0:
        parts.pop()
    return tuple(parts)


def read_json(path: str) -> dict:
    try:
        with open(path, encoding="utf-8-sig") as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def write_json(path: str, data: dict) -> None:
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def installed_info() -> dict:
    return read_json(app_path(INFO_FILE))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def code_is_valid(data: bytes) -> bool:
    try:
        compile(data, APP_FILE, "exec")
        return True
    except (SyntaxError, ValueError):
        return False


# ------------------------------------------------------------------ 설치·업데이트
def install_code(data: bytes, version: str, source: str) -> None:
    """새 코드를 넣고, 지금 코드는 classifier_prev.py로 남김."""
    current, prev, new = app_path(), app_path(PREV_FILE), app_path(APP_FILE + ".new")
    info = installed_info()
    with open(new, "wb") as fh:
        fh.write(data)
    if os.path.isfile(current):
        shutil.copy2(current, prev)
        info["prev_version"] = info.get("version", "")
    os.replace(new, current)
    info.update({"version": version, "sha256": sha256_bytes(data), "source": source,
                 "installed_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")})
    write_json(app_path(INFO_FILE), info)
    log(f"설치: v{version} ({source})")


def refresh_assets() -> None:
    """설치 파일에 든 아이콘을 데이터 폴더에 맞춤. 프로그램 버전이 같아도 새 설치 파일이면 새 아이콘이 보이게."""
    assets = os.path.join(os.path.dirname(bundled_dir()), "assets")
    try:
        if os.path.isdir(assets):
            shutil.copytree(assets, os.path.join(data_dir(), "assets"), dirs_exist_ok=True)
    except OSError as exc:  # 다른 창이 쓰는 중이어도 프로그램은 켜져야 함
        log(f"아이콘 복사 건너뜀: {type(exc).__name__}")


def ensure_bundled() -> None:
    """처음 실행이거나 설치 파일에 든 버전이 더 새것이면 그것을 넣음(인터넷 없이도 실행되도록)."""
    meta = read_json(os.path.join(bundled_dir(), "version.json"))
    code_path = os.path.join(bundled_dir(), str(meta.get("file", APP_FILE)))
    if not meta or not os.path.isfile(code_path):
        return
    info = installed_info()
    if os.path.isfile(app_path()) and version_tuple(info.get("version")) >= version_tuple(meta.get("version")):
        return
    with open(code_path, "rb") as fh:
        data = fh.read()
    if sha256_bytes(data) == meta.get("sha256") and code_is_valid(data):
        install_code(data, str(meta.get("version")), "설치 파일")


def fetch(url: str, timeout: float) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "FieldPhotoClassifier-launcher", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def check_for_update() -> str:
    """새 버전을 확인하고 설치합니다. 결과를 짧은 말로 돌려줍니다(기록·시험용)."""
    try:
        meta = json.loads(fetch(update_url(), CHECK_TIMEOUT).decode("utf-8-sig"))
    except Exception as exc:  # 인터넷 없음, 주소 오류 등 → 지금 버전으로 계속
        log(f"확인 건너뜀: {type(exc).__name__}")
        return "offline"
    info = installed_info()
    remote = str(meta.get("version", ""))
    if version_tuple(remote) <= version_tuple(info.get("version")) and os.path.isfile(app_path()):
        return "latest"
    if remote in info.get("skip_versions", []):
        return "skipped"
    if int(meta.get("min_launcher", 1) or 1) > LAUNCHER_VERSION:
        log(f"v{remote}는 새 설치 파일이 필요함")
        return "need_installer"
    try:
        base = update_url().rsplit("/", 1)[0]
        data = fetch(f"{base}/{meta.get('file', APP_FILE)}", DOWNLOAD_TIMEOUT)
    except Exception as exc:
        log(f"받기 실패 v{remote}: {type(exc).__name__}")
        return "download_failed"
    if sha256_bytes(data) != meta.get("sha256") or not code_is_valid(data):
        log(f"받은 파일 확인 실패 v{remote} → 설치 안 함")
        return "bad_file"
    install_code(data, remote, "인터넷 업데이트")
    return "updated"


def rollback(bad_version: str) -> bool:
    """새 버전이 켜지지 않으면 이전 버전으로 되돌리고, 그 버전은 다시 받지 않음."""
    prev, current = app_path(PREV_FILE), app_path()
    if not os.path.isfile(prev):
        return False
    info = installed_info()
    shutil.copy2(prev, current)
    skip = list(info.get("skip_versions", []))
    if bad_version and bad_version not in skip:
        skip.append(bad_version)
    with open(current, "rb") as fh:
        restored_sha = sha256_bytes(fh.read())
    info.update({"version": info.get("prev_version", ""), "sha256": restored_sha, "skip_versions": skip, "prev_version": ""})
    write_json(app_path(INFO_FILE), info)
    os.remove(prev)
    log(f"되돌림: v{bad_version} 실행 오류 → v{info['version']}")
    return True


# ------------------------------------------------------------------ 실행
def run_app() -> None:
    os.environ["PVC_DATA_DIR"] = data_dir()
    os.chdir(data_dir())
    runpy.run_path(app_path(), run_name="__main__")


def show_message(title: str, text: str, error: bool = False) -> None:
    """윈도우 기본 알림창(프로그램 창과 따로 놀지 않도록 tkinter를 쓰지 않음)."""
    try:
        import ctypes
        ctypes.windll.user32.MessageBoxW(None, text, title, 0x10 if error else 0x40)
    except Exception:
        pass


def main() -> None:
    try:
        refresh_assets()
        ensure_bundled()
        status = check_for_update()
        if status == "need_installer" and not installed_info().get("told_installer"):
            show_message("새 설치 파일 안내", f"새 버전을 쓰려면 설치 파일을 새로 받아야 해요.\n\n{DOWNLOAD_PAGE}\n\n지금은 쓰던 버전으로 실행합니다.")
            info = installed_info()
            info["told_installer"] = True
            write_json(app_path(INFO_FILE), info)
    except Exception:
        log("업데이트 단계 오류(무시하고 실행):\n" + traceback.format_exc())
    if not os.path.isfile(app_path()):
        show_message("실행할 수 없음", "프로그램 파일이 없습니다. 인터넷에 연결한 뒤 다시 실행해 주세요.", error=True)
        return
    version = str(installed_info().get("version", ""))
    try:
        run_app()
    except SystemExit:
        raise
    except BaseException:
        log(f"v{version} 실행 오류:\n" + traceback.format_exc())
        if rollback(version):
            show_message("이전 버전으로 실행", "새 버전이 켜지지 않아 이전 버전으로 실행합니다.\n(이 문제는 기록해 두었습니다)")
            run_app()
        else:
            show_message("실행 오류", "프로그램을 켜지 못했습니다.\n기록 파일: " + os.path.join(data_dir(), "update_log.txt"), error=True)


if __name__ == "__main__":
    main()
