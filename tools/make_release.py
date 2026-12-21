# -*- coding: utf-8 -*-
"""배포판 만들기: 가장 높은 버전의 photo_video_classifier_vX_Y*.py를 release/classifier.py로 복사하고
release/version.json(버전, sha256, 크기, 필요한 실행기 버전, 바뀐 점)을 만듭니다.

사용:  python tools/make_release.py "바뀐 점 한 줄"   [--min-launcher N]
이 release 폴더를 GitHub에 올리면, 각자 PC의 실행기가 다음 실행 때 새 버전을 받아 갑니다.
"""
import hashlib
import json
import os
import re
import shutil
import sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATTERN = re.compile(r"^photo_video_classifier_v(\d+)_(\d+)(?:_(\d+))?(?:_[^\\/]*)?\.py$", re.IGNORECASE)


def newest_program(folder: str = ROOT) -> str:
    found = []
    for name in os.listdir(folder):
        match = PATTERN.match(name)
        if match:
            found.append((tuple(int(x or 0) for x in match.groups()), name))
    if not found:
        raise SystemExit("photo_video_classifier_v*.py 파일이 없습니다")
    return os.path.join(folder, sorted(found)[-1][1])


def read_app_version(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        match = re.search(r'^APP_VERSION\s*=\s*"v?([\d.]+)"', fh.read(), re.MULTILINE)
    if not match:
        raise SystemExit("APP_VERSION을 찾지 못했습니다: " + path)
    return match.group(1)


def make_release(notes: str = "", min_launcher: int = 1, folder: str = ROOT, out_dir: str = "") -> dict:
    src = newest_program(folder)
    out_dir = out_dir or os.path.join(folder, "release")
    os.makedirs(out_dir, exist_ok=True)
    with open(src, "rb") as fh:
        data = fh.read()
    compile(data, src, "exec")  # 문법 오류가 있으면 배포하지 않음
    shutil.copyfile(src, os.path.join(out_dir, "classifier.py"))
    meta = {"version": read_app_version(src), "file": "classifier.py", "sha256": hashlib.sha256(data).hexdigest(),
            "size": len(data), "min_launcher": int(min_launcher), "source": os.path.basename(src),
            "released_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "notes": notes}
    with open(os.path.join(out_dir, "version.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, ensure_ascii=False, indent=2)
    return meta


if __name__ == "__main__":
    args = sys.argv[1:]
    level = 1
    if "--min-launcher" in args:
        i = args.index("--min-launcher")
        level = int(args[i + 1])
        del args[i:i + 2]
    print(json.dumps(make_release(" ".join(args), level), ensure_ascii=False, indent=2))
