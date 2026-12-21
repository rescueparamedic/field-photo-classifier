# -*- coding: utf-8 -*-
"""
사진/영상 자동 분류기 Standalone v3.7 Auto Sets

v3.7 추가 사항 (v3.6 기능은 모두 유지)
29) 사진 배분 방식 선택 추가: '번호 순환(기존)' / '연사 자동 추천'
   - 연사 자동 추천: 갤럭시 연사 파일명(YYYYMMDD_HHMMSS_NNN)으로 연사 1회를 묶음
   - 연사마다 흔들린 컷(같은 연사 선명도 중간값의 85% 미만)을 제외
   - 남은 컷 수가 가장 적은 연사를 기준으로 세트 수를 자동 추천(분류 전 확인창에서 변경 가능)
   - 연사 안에서 시간상 고르게 골라 세트마다 1장씩 배치, 세트 안 같은 연사 중복 없음
   - 제외/남는 컷은 삭제하지 않고 '00. 예비(제외컷)' 폴더에 보관, manifest로 원상복구 가능
   - 저장된 기본값이 없으면 기존과 같은 '번호 순환' 방식으로 동작
30) S1 안전성
   - 저장된 기본값이 없으면 처리 방식 기본은 '복사'(저장된 '이동'은 그대로 사용), 이동 실행 시 1회 확인
   - 설정 파일을 프로그램 폴더에 저장(기존 실행 위치 설정도 읽음), JSON은 임시파일→교체 방식으로 저장
   - 작업 기록(classification_journal_*.jsonl): 파일마다 시작/완료를 기록, 중간 종료 시 이 기록으로 원상복구
   - 끝나지 않은 작업 기록이 있는 폴더는 다시 분류하지 않고 원상복구를 먼저 안내
   - 원상복구 보호: 현장 폴더 밖 경로·분류 후 수정된 복사본·원본이 없는 복사본은 지우지 않고 보존
   - 분류 중 '분류 시작' 중복 실행 방지, 실패 폴더 이름·사유 표시

이전 버전 기록 (v3.4~v3.6)

수정 반영 사항
1) 드래그 박스 중심 UI로 단순화
   - 기존 보조 추가/초기화/선택 버튼 제거
   - 드래그한 폴더는 같은 박스 안에 바로 표시
2) 별도 폴더 목록 창/목록 영역 제거
   - 분류 대상은 드래그 박스 안에서만 확인
3) 사전 확인 화면 삭제
   - 핵심 액션은 분류 시작/원상복구/결과 열기로 정리
4) 사진/영상 폴더명 입력 항목을 분류 옵션 박스 내부로 통합
5) Bento Grid UI 적용
   - 큰 드롭존, 카드형 옵션, 낮은 시각 노이즈
6) 진행 상태/결과 로그 화면 제거
   - 분류 완료 시 팝업으로 간략 결과 표시
7) 영상 미분리 시 폴더 당 영상 수 기준으로 사진 폴더에 순차 배분
8) 생성 예시 문구 삭제 및 Bento Grid UI 정리
9) 영상 미분리 시 영상 폴더명 입력 비활성화
10) 선택 항목 말풍선 도움말 및 반응형 설명 문구 보강
11) 드래그 박스 내 직접 붙여넣기 안내 문구 제거
12) 드래그 박스 직접 입력 비활성화 및 드롭 전용 처리
13) 말풍선 도움말을 항목 위쪽에 표시하도록 위치 보정
14) 초기 화면 안에 주요 항목이 보이도록 레이아웃 압축
15) 드롭존 우측 상태 배지 제거
16) 창 크기 축소 시 전체 화면 세로 스크롤 지원
17) 권장 시작 화면 780x980 적용 및 스크롤바 필요 시에만 표시
18) v3.4 기준 Rounded Blue Soft UI 적용 - 모든 주요 카드/버튼/입력 항목 둥근 모서리, 파스텔 블루 톤, 첨부 이미지형 드롭존
19) 상단 Hero 영역 높이 축소 및 분류옵션/작업실행 카드 내부 항목 잘림 방지
20) 분류옵션 카드 높이/행간/스크롤 기준을 보정해 모든 항목이 잘리지 않도록 개선
21) 분류 완료 후 현장 폴더명에 분류완료 표시, 원상복구 후 표시 삭제
22) 분류 시작 버튼을 그린 계열 성공 액션 색상으로 변경
23) 사진폴더 내 영상 분류 시 1번 폴더부터 지정 수량만큼 순차 배분되도록 영상 처리 순서 보정
24) 말풍선 도움말을 밝은 배경/진한 글씨 조합으로 변경해 가독성 개선
25) 사진폴더 내 영상 분류 시 실패/스킵 파일 때문에 배분 번호가 밀리지 않도록 성공 배치 기준 카운터로 수정
26) 분류옵션 기본값 저장 버튼 추가 및 초기화 시 저장된 기본값으로 복원
27) 분류옵션 하단 설명 문구가 잘리지 않도록 카드 높이/문구 줄바꿈/하단 여백 보정
28) v3.5 Footer 추가 후 시작 화면에서 분류옵션 하단이 잘리지 않도록 기본 시작 화면을 820x1090으로 확대

EXE 빌드 예시
pyinstaller --onefile --windowed --name PhotoVideoClassifier photo_video_classifier_v2_modern.py

선택 설치: 실제 윈도우 탐색기 드래그 앤 드롭을 쓰려면
pip install tkinterdnd2
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import statistics
import threading
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Optional, Tuple

import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, ttk

try:
    from tkinterdnd2 import DND_FILES, TkinterDnD  # type: ignore
    DND_AVAILABLE = True
except Exception:
    DND_FILES = None
    TkinterDnD = None
    DND_AVAILABLE = False

try:
    from PIL import Image, ImageFilter, ImageStat  # type: ignore
    PIL_AVAILABLE = True
except Exception:
    Image = ImageFilter = ImageStat = None  # type: ignore
    PIL_AVAILABLE = False

APP_NAME = "사진/영상 자동 분류기"
APP_VERSION = "v3.7 Auto Sets"
APP_FOOTER_VERSION = "Version 3.7"
MANIFEST_VERSION = "standalone_v3.7_auto_sets"

DISTRIBUTION_SERIAL = "serial"   # 기존 v3.6: 파일명 마지막 숫자 순환
DISTRIBUTION_AUTO = "auto"       # v3.7: 연사 인식 + 흔들린 컷 제외 + 세트 수 자동 추천
DEFAULT_RESERVE_FOLDER_NAME = "00. 예비(제외컷)"
AUTO_BLUR_RATIO = 0.85           # 같은 연사 선명도 중간값 대비 이 비율 미만이면 흔들린 컷
AUTO_MIN_BURST_FOR_RECOMMEND = 5 # 이보다 짧은 연사는 세트 수 추천 계산에서 제외
BURST_NAME_RE = re.compile(r"^(?P<date>\d{8})_(?P<time>\d{6})_(?P<frame>\d{3})$")
WINDOW_TITLE = f"{APP_NAME} {APP_VERSION}"

PHOTO_EXTS = {".jpg", ".jpeg", ".png", ".heic", ".webp", ".bmp", ".gif", ".tif", ".tiff"}
VIDEO_EXTS = {".mp4", ".mov", ".avi", ".mkv", ".wmv", ".m4v", ".3gp", ".webm"}

DEFAULT_PHOTO_PREFIX = "사진_"
DEFAULT_VIDEO_FOLDER_NAME = "0. 영상"
MANIFEST_PREFIX = "classification_manifest"
BATCH_MANIFEST_PREFIX = "classification_batch_manifest"
JOURNAL_PREFIX = "classification_journal"
SETTINGS_FILE = "photo_video_classifier_settings.json"
COMPLETED_MARKER_TEXT = "분류완료"
COMPLETED_MARKER_SUFFIX = f" ({COMPLETED_MARKER_TEXT})"


@dataclass
class ClassificationOptions:
    folder_count: int = 30
    copy_mode: bool = True
    separate_video: bool = True
    photo_prefix: str = DEFAULT_PHOTO_PREFIX
    video_folder_name: str = DEFAULT_VIDEO_FOLDER_NAME
    video_per_folder: int = 1
    distribution_mode: str = DISTRIBUTION_SERIAL
    reserve_folder_name: str = DEFAULT_RESERVE_FOLDER_NAME
    auto_set_count: int = 0  # 연사 자동 추천에서 확정한 세트 수. 0이면 추천값 사용


@dataclass
class ClassificationResult:
    source_folder: str
    output_folder: str
    photo_count: int = 0
    video_count: int = 0
    skip_count: int = 0
    no_serial_count: int = 0
    error_count: int = 0
    first_photo_set: str = ""
    manifest_path: str = ""
    error_samples: Optional[List[str]] = None
    distribution_mode: str = DISTRIBUTION_SERIAL
    set_count: int = 0
    recommended_set_count: int = 0
    burst_count: int = 0
    reserve_count: int = 0
    blur_excluded_count: int = 0
    shortage_count: int = 0

    def as_dict(self) -> Dict[str, object]:
        data = asdict(self)
        data["error_samples"] = self.error_samples or []
        return data


def safe_folder_name(value: str, fallback: str) -> str:
    """윈도우 폴더명에 사용할 수 없는 문자를 제거합니다."""
    text = str(value or "").strip()
    text = re.sub(r"[\\/:*?\"<>|]", "_", text)
    text = text.strip(" .")
    return text or fallback


def app_base_dir() -> str:
    """프로그램 파일(.py 또는 .exe)이 있는 폴더. 바로가기·실행 위치가 달라도 설정이 같은 곳에 저장됩니다."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


def settings_path() -> str:
    return os.path.join(app_base_dir(), SETTINGS_FILE)


def atomic_write_json(path: str, payload: object) -> None:
    """임시 파일에 쓴 뒤 교체합니다. 쓰는 도중 꺼져도 기존 파일이 깨지지 않습니다."""
    tmp_path = f"{path}.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.flush()
        try:
            os.fsync(f.fileno())
        except Exception:
            pass
    os.replace(tmp_path, path)


def load_settings() -> Dict[str, object]:
    # 새 위치(프로그램 폴더) 우선, 없으면 v3.6까지 쓰던 '실행 위치' 설정 파일을 읽습니다.
    for candidate in (settings_path(), SETTINGS_FILE):
        try:
            if os.path.exists(candidate):
                with open(candidate, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if isinstance(data, dict):
                    return data
        except Exception:
            continue
    return {}


def save_settings(settings: Dict[str, object]) -> None:
    atomic_write_json(settings_path(), settings)


def as_bool(value, default: bool = True) -> bool:
    """설정 파일의 bool/string 값을 안전하게 Boolean으로 변환합니다."""
    if isinstance(value, bool):
        return value
    text = str(value if value is not None else "").strip().lower()
    if text in {"true", "1", "yes", "y", "on", "사용", "예", "분리"}:
        return True
    if text in {"false", "0", "no", "n", "off", "미사용", "아니오", "미분리"}:
        return False
    return default


def normalize_default_settings(settings: Dict[str, object]) -> Dict[str, object]:
    """프로그램 기본 옵션 설정값을 검증 가능한 형태로 정규화합니다."""
    settings = settings if isinstance(settings, dict) else {}

    def positive_int(key: str, default: int) -> int:
        try:
            value = int(str(settings.get(key, default)).strip())
            return value if value >= 1 else default
        except Exception:
            return default

    # v3.7 S1: 저장된 값이 없으면 원본을 보존하는 '복사'가 기본입니다. 저장된 '이동'은 그대로 존중합니다.
    mode = str(settings.get("mode", "copy") or "copy").strip().lower()
    if mode not in {"move", "copy"}:
        mode = "copy"

    separate_video = as_bool(settings.get("separate_video", True), True)

    distribution_mode = str(settings.get("distribution_mode", DISTRIBUTION_SERIAL) or DISTRIBUTION_SERIAL).strip().lower()
    if distribution_mode not in {DISTRIBUTION_SERIAL, DISTRIBUTION_AUTO}:
        distribution_mode = DISTRIBUTION_SERIAL

    return {
        "distribution_mode": distribution_mode,
        "folder_count": positive_int("folder_count", 30),
        "mode": mode,
        "separate_video": separate_video,
        "photo_prefix": safe_folder_name(str(settings.get("photo_prefix", DEFAULT_PHOTO_PREFIX)), DEFAULT_PHOTO_PREFIX),
        "video_folder_name": safe_folder_name(str(settings.get("video_folder_name", DEFAULT_VIDEO_FOLDER_NAME)), DEFAULT_VIDEO_FOLDER_NAME),
        "video_per_folder": positive_int("video_per_folder", 1),
    }


def extract_serial_number(filename: str) -> Optional[int]:
    """파일명에서 마지막 숫자 묶음을 일련번호로 사용합니다."""
    name, _ = os.path.splitext(str(filename or ""))
    numbers = re.findall(r"\d+", name)
    if not numbers:
        return None
    try:
        return int(numbers[-1])
    except Exception:
        return None


def get_unique_path(target_path: str) -> str:
    """같은 이름의 파일이 이미 있으면 _1, _2를 붙여 덮어쓰기를 방지합니다."""
    target_path = str(target_path)
    if not os.path.exists(target_path):
        return target_path
    folder = os.path.dirname(target_path)
    name, ext = os.path.splitext(os.path.basename(target_path))
    count = 1
    while True:
        new_path = os.path.join(folder, f"{name}_{count}{ext}")
        if not os.path.exists(new_path):
            return new_path
        count += 1

def has_completed_marker(folder_path: str) -> bool:
    """폴더명 끝에 분류완료 표시가 있는지 확인합니다."""
    name = os.path.basename(str(folder_path or "").rstrip(os.sep))
    return name.endswith(COMPLETED_MARKER_SUFFIX) or name.endswith(COMPLETED_MARKER_TEXT)


def build_completed_folder_path(folder_path: str) -> str:
    """분류 완료 후 표시할 폴더 경로를 만듭니다. 이미 표시되어 있으면 원본 경로를 유지합니다."""
    folder_path = os.path.normpath(str(folder_path or ""))
    if not folder_path or has_completed_marker(folder_path):
        return folder_path
    parent = os.path.dirname(folder_path)
    name = os.path.basename(folder_path)
    return os.path.join(parent, f"{name}{COMPLETED_MARKER_SUFFIX}")


def replace_path_prefix(value: str, old_root: str, new_root: str) -> str:
    """manifest 내부 경로를 폴더명 변경 후의 새 경로로 안전하게 치환합니다."""
    value = str(value or "")
    if not value:
        return value
    old_root = os.path.normpath(str(old_root or ""))
    new_root = os.path.normpath(str(new_root or ""))
    try:
        value_norm = os.path.normpath(value)
        if os.path.normcase(value_norm) == os.path.normcase(old_root):
            return new_root
        if os.path.commonpath([value_norm, old_root]) == old_root:
            rel = os.path.relpath(value_norm, old_root)
            return os.path.join(new_root, rel)
    except Exception:
        pass
    return value


def rewrite_manifest_paths_after_folder_rename(manifest_path: str, old_root: str, new_root: str) -> str:
    """폴더명에 분류완료를 표시한 뒤 복구 기록의 경로도 새 폴더명 기준으로 보정합니다."""
    manifest_path = str(manifest_path or "")
    if not manifest_path:
        return manifest_path
    new_manifest_path = replace_path_prefix(manifest_path, old_root, new_root)
    read_manifest_path = manifest_path if os.path.exists(manifest_path) else new_manifest_path
    if not os.path.exists(read_manifest_path):
        return new_manifest_path
    with open(read_manifest_path, "r", encoding="utf-8") as f:
        payload = json.load(f)
    if isinstance(payload, dict):
        for key in ["source_folder", "output_folder"]:
            if key in payload:
                payload[key] = replace_path_prefix(str(payload.get(key, "")), old_root, new_root)
        payload["completed_marker"] = {
            "text": COMPLETED_MARKER_TEXT,
            "original_folder": os.path.normpath(old_root),
            "completed_folder": os.path.normpath(new_root),
            "applied_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        payload["created_dirs"] = [replace_path_prefix(x, old_root, new_root) for x in payload.get("created_dirs", []) or []]
        for item in payload.get("items", []) or []:
            if isinstance(item, dict):
                item["source"] = replace_path_prefix(str(item.get("source", "")), old_root, new_root)
                item["target"] = replace_path_prefix(str(item.get("target", "")), old_root, new_root)
    os.makedirs(os.path.dirname(new_manifest_path), exist_ok=True)
    if os.path.normcase(os.path.normpath(new_manifest_path)) != os.path.normcase(os.path.normpath(read_manifest_path)):
        try:
            os.replace(read_manifest_path, new_manifest_path)
        except Exception:
            pass
    atomic_write_json(new_manifest_path, payload)
    return new_manifest_path


def mark_classification_result_completed(result: ClassificationResult) -> ClassificationResult:
    """분류가 끝난 현장 폴더명에 '분류완료'를 표시하고 결과/manifest 경로를 동기화합니다."""
    old_root = os.path.normpath(str(result.source_folder or ""))
    if not old_root or not os.path.isdir(old_root) or has_completed_marker(old_root):
        return result
    new_root = build_completed_folder_path(old_root)
    if os.path.exists(new_root):
        new_root = get_unique_path(new_root)
    try:
        os.rename(old_root, new_root)
    except Exception:
        return result
    if result.manifest_path:
        result.manifest_path = rewrite_manifest_paths_after_folder_rename(result.manifest_path, old_root, new_root)
    result.source_folder = replace_path_prefix(result.source_folder, old_root, new_root)
    result.output_folder = replace_path_prefix(result.output_folder, old_root, new_root)
    result.first_photo_set = replace_path_prefix(result.first_photo_set, old_root, new_root)
    return result


def unmark_completed_folder(folder_path: str, original_folder: str = "") -> str:
    """원상복구 후 폴더명에서 '분류완료' 표시를 제거합니다."""
    folder_path = os.path.normpath(str(folder_path or ""))
    if not folder_path or not os.path.isdir(folder_path):
        return folder_path
    if original_folder:
        target = os.path.normpath(str(original_folder))
    else:
        parent = os.path.dirname(folder_path)
        name = os.path.basename(folder_path)
        if name.endswith(COMPLETED_MARKER_SUFFIX):
            clean_name = name[: -len(COMPLETED_MARKER_SUFFIX)]
        elif name.endswith(COMPLETED_MARKER_TEXT):
            clean_name = name[: -len(COMPLETED_MARKER_TEXT)].rstrip(" _-()")
        else:
            return folder_path
        target = os.path.join(parent, clean_name)
    if os.path.normcase(folder_path) == os.path.normcase(target):
        return folder_path
    if os.path.exists(target):
        target = get_unique_path(target)
    try:
        os.rename(folder_path, target)
        return target
    except Exception:
        return folder_path



def normalize_target_folder(folder_path: str, photo_prefix: str = DEFAULT_PHOTO_PREFIX, video_folder_name: str = DEFAULT_VIDEO_FOLDER_NAME) -> str:
    """사진_01 또는 0. 영상 같은 결과 하위폴더가 들어오면 부모 현장 폴더로 보정합니다."""
    path = str(folder_path or "").strip().strip('"').rstrip(os.sep)
    if not path:
        return ""
    if os.path.isfile(path):
        path = os.path.dirname(path)
    if not os.path.isdir(path):
        return ""

    name = os.path.basename(path)
    escaped_prefix = re.escape(photo_prefix)
    is_photo_output = bool(re.match(rf"^{escaped_prefix}\d{{2,4}}$", name))
    is_video_output = name == video_folder_name
    is_reserve_output = name == DEFAULT_RESERVE_FOLDER_NAME
    if is_photo_output or is_video_output or is_reserve_output:
        parent = os.path.dirname(path)
        if parent and os.path.isdir(parent):
            path = parent
    return os.path.normpath(path)


def is_subpath(child_path: str, parent_path: str) -> bool:
    try:
        child = os.path.normcase(os.path.normpath(str(child_path or "")))
        parent = os.path.normcase(os.path.normpath(str(parent_path or "")))
        if not child or not parent or child == parent:
            return False
        return os.path.commonpath([child, parent]) == parent
    except Exception:
        return False


def sanitize_target_folders(
    folders: Iterable[str],
    photo_prefix: str = DEFAULT_PHOTO_PREFIX,
    video_folder_name: str = DEFAULT_VIDEO_FOLDER_NAME,
) -> Dict[str, object]:
    cleaned: List[str] = []
    skipped = 0
    adjusted = 0
    for raw in folders or []:
        before = str(raw or "").strip()
        path = normalize_target_folder(before, photo_prefix, video_folder_name)
        if not path:
            skipped += 1
            continue
        try:
            if before and os.path.normcase(os.path.normpath(before.rstrip(os.sep))) != os.path.normcase(os.path.normpath(path)):
                adjusted += 1
        except Exception:
            pass
        if any(is_subpath(path, existing) for existing in cleaned):
            skipped += 1
            continue
        old_len = len(cleaned)
        cleaned = [existing for existing in cleaned if not is_subpath(existing, path)]
        skipped += old_len - len(cleaned)
        norm = os.path.normcase(os.path.normpath(path))
        if norm in {os.path.normcase(os.path.normpath(x)) for x in cleaned}:
            skipped += 1
            continue
        cleaned.append(path)
    return {"folders": cleaned, "skipped": skipped, "adjusted": adjusted}


# ---------------------------------------------------------------------------
# v3.7 연사 자동 추천 배분
# ---------------------------------------------------------------------------

def parse_burst_name(filename: str) -> Optional[Tuple[str, int]]:
    """갤럭시 연사 파일명(YYYYMMDD_HHMMSS_NNN)에서 (연사 키, 프레임 번호)를 읽습니다."""
    name, _ = os.path.splitext(os.path.basename(str(filename or "")))
    match = BURST_NAME_RE.match(name)
    if not match:
        return None
    return f"{match.group('date')}_{match.group('time')}", int(match.group("frame"))


def measure_sharpness(path: str) -> Optional[float]:
    """축소 디코딩한 흑백 이미지의 경계 성분 분산(클수록 선명). 읽을 수 없으면 None."""
    if not PIL_AVAILABLE:
        return None
    try:
        with Image.open(path) as im:  # type: ignore[union-attr]
            try:
                im.draft("L", (400, 400))  # JPEG는 1/2~1/8 크기로 빠르게 디코딩
            except Exception:
                pass
            gray = im.convert("L")
        if max(gray.size) > 800:
            gray.thumbnail((800, 800))
        return float(ImageStat.Stat(gray.filter(ImageFilter.FIND_EDGES)).var[0])  # type: ignore[union-attr]
    except Exception:
        return None


@dataclass
class AutoSetAnalysis:
    source_folder: str
    bursts: Dict[str, List[Dict[str, object]]]
    non_burst: List[Tuple[str, str]]
    blur_ratio: float = AUTO_BLUR_RATIO
    recommended_set_count: int = 0

    def usable(self, key: str) -> List[Dict[str, object]]:
        return usable_burst_frames(self.bursts.get(key, []), self.blur_ratio)

    def summary_lines(self) -> List[str]:
        lengths = [len(v) for v in self.bursts.values()]
        usable = [len(self.usable(k)) for k in self.bursts]
        lines = [f"연사 {len(self.bursts)}회 · 연사 사진 {sum(lengths)}장"]
        if lengths:
            lines.append(f"연사 길이 {min(lengths)}~{max(lengths)}장 · 흔들린 컷 제외 후 {min(usable)}~{max(usable)}장")
        if self.non_burst:
            lines.append(f"연사 파일명이 아닌 사진 {len(self.non_burst)}장 → 예비 폴더")
        return lines


def usable_burst_frames(frames: List[Dict[str, object]], blur_ratio: float = AUTO_BLUR_RATIO) -> List[Dict[str, object]]:
    """같은 연사 선명도 중간값 대비 blur_ratio 미만인 컷을 뺀 목록(프레임 순서 유지)."""
    values = [float(f["sharpness"]) for f in frames if f.get("sharpness") is not None]
    if len(values) < 3:
        return list(frames)
    threshold = statistics.median(values) * float(blur_ratio)
    return [f for f in frames if f.get("sharpness") is None or float(f["sharpness"]) >= threshold]


def recommend_set_count(analysis: AutoSetAnalysis) -> int:
    """흔들린 컷을 뺀 뒤 가장 짧은 연사 길이 = 모든 세트가 모든 연사를 1장씩 가질 수 있는 최대 세트 수."""
    usable_lengths = [len(analysis.usable(k)) for k in analysis.bursts]
    long_enough = [n for n in usable_lengths if n >= AUTO_MIN_BURST_FOR_RECOMMEND]
    if long_enough:
        return min(long_enough)
    return max(usable_lengths) if usable_lengths else 0


def analyze_auto_sets(
    source_folder: str,
    photo_files: Optional[List[Tuple[str, str]]] = None,
    sharpness_fn: Callable[[str], Optional[float]] = measure_sharpness,
    blur_ratio: float = AUTO_BLUR_RATIO,
    max_workers: Optional[int] = None,
) -> AutoSetAnalysis:
    """폴더 바로 아래 사진을 연사별로 묶고 선명도를 계산해 추천 세트 수를 구합니다. 파일은 변경하지 않습니다."""
    source_folder = str(source_folder or "").strip()
    if photo_files is None:
        photo_files = []
        for filename in sorted(os.listdir(source_folder)):
            path = os.path.join(source_folder, filename)
            if os.path.isfile(path) and os.path.splitext(filename)[1].lower() in PHOTO_EXTS:
                photo_files.append((filename, path))
    bursts: Dict[str, List[Dict[str, object]]] = {}
    non_burst: List[Tuple[str, str]] = []
    for filename, path in photo_files:
        parsed = parse_burst_name(filename)
        if parsed is None:
            non_burst.append((filename, path))
            continue
        key, frame = parsed
        bursts.setdefault(key, []).append({"filename": filename, "path": path, "frame": frame, "sharpness": None})
    all_frames = [f for frames in bursts.values() for f in frames]
    workers = max_workers or min(8, (os.cpu_count() or 2))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        scores = list(pool.map(lambda f: sharpness_fn(str(f["path"])), all_frames))
    for frame, score in zip(all_frames, scores):
        frame["sharpness"] = score
    for key in bursts:
        bursts[key].sort(key=lambda f: (int(f["frame"]), str(f["filename"]).lower()))
    ordered = dict(sorted(bursts.items(), key=lambda kv: kv[0]))
    analysis = AutoSetAnalysis(source_folder=source_folder, bursts=ordered, non_burst=non_burst, blur_ratio=blur_ratio)
    analysis.recommended_set_count = recommend_set_count(analysis)
    return analysis


def build_auto_set_plan(analysis: AutoSetAnalysis, set_count: int) -> Dict[str, object]:
    """연사마다 사용 가능 컷을 시간상 고르게 골라 세트 1..N에 1장씩 배치하는 계획을 만듭니다."""
    set_count = int(set_count)
    if set_count < 1:
        raise ValueError("세트 수는 1 이상이어야 합니다.")
    entries: List[Dict[str, object]] = []
    shortage = 0
    blur_excluded = 0
    for key, frames in analysis.bursts.items():
        usable = analysis.usable(key)
        usable_ids = {id(f) for f in usable}
        chosen: Dict[int, int] = {}  # id(frame) -> set number
        count = len(usable)
        if count >= set_count:
            for i in range(set_count):
                idx = (count - 1) // 2 if set_count == 1 else int(i * (count - 1) / (set_count - 1) + 0.5)
                chosen[id(usable[idx])] = i + 1
        else:
            for i, frame in enumerate(usable):
                chosen[id(frame)] = i + 1
            shortage += set_count - count
        for frame in frames:
            fid = id(frame)
            if fid in chosen:
                entries.append({"filename": frame["filename"], "path": frame["path"], "set": chosen[fid], "reason": "set", "burst": key})
            else:
                reason = "blur" if fid not in usable_ids else "extra"
                if reason == "blur":
                    blur_excluded += 1
                entries.append({"filename": frame["filename"], "path": frame["path"], "set": None, "reason": reason, "burst": key})
    for filename, path in analysis.non_burst:
        entries.append({"filename": filename, "path": path, "set": None, "reason": "not_burst", "burst": ""})
    return {"entries": entries, "shortage": shortage, "blur_excluded": blur_excluded, "set_count": set_count}


class PlacementJournal:
    """파일을 옮기기 '전'과 '후'를 한 줄씩 기록합니다(JSON Lines).
    프로그램이 중간에 꺼져도 이 기록으로 원상복구할 수 있습니다. 정상 종료 시 manifest 저장 후 삭제됩니다."""

    def __init__(self, path: str, header: Dict[str, object]):
        self.path = path
        self._file = open(path, "a", encoding="utf-8")
        self._since_sync = 0
        self.write({"op": "header", **header}, sync=True)

    def write(self, record: Dict[str, object], sync: bool = False) -> None:
        self._file.write(json.dumps(record, ensure_ascii=False) + "\n")
        self._file.flush()
        self._since_sync += 1
        if sync or self._since_sync >= 25:
            try:
                os.fsync(self._file.fileno())
            except Exception:
                pass
            self._since_sync = 0

    def close(self, delete: bool) -> None:
        try:
            try:
                os.fsync(self._file.fileno())
            except Exception:
                pass
            self._file.close()
        finally:
            if delete:
                try:
                    os.remove(self.path)
                except Exception:
                    pass


def find_unfinished_journals(folder: str) -> List[str]:
    try:
        return sorted(
            os.path.join(folder, name) for name in os.listdir(folder)
            if name.startswith(JOURNAL_PREFIX) and name.endswith(".jsonl")
        )
    except Exception:
        return []


def classify_photo_video_files_engine(
    source_folder: str,
    options: ClassificationOptions,
    auto_analysis: Optional[AutoSetAnalysis] = None,
) -> ClassificationResult:
    source_folder = str(source_folder or "").strip()
    if not source_folder or not os.path.isdir(source_folder):
        raise ValueError("선택한 원본 폴더가 존재하지 않습니다.")
    if int(options.folder_count or 0) < 1:
        raise ValueError("사진 분류 폴더 개수는 1개 이상이어야 합니다.")
    unfinished = find_unfinished_journals(source_folder)
    if unfinished:
        raise ValueError(
            "이 폴더에 중간에 끊긴 이전 분류 기록이 있습니다. 먼저 '원상복구'에서 아래 파일을 선택해 되돌리세요.\n"
            + os.path.basename(unfinished[-1])
        )

    photo_prefix = safe_folder_name(options.photo_prefix, DEFAULT_PHOTO_PREFIX)
    if not photo_prefix.endswith("_") and not photo_prefix.endswith(" "):
        # 사용자가 '현장사진'처럼 입력해도 현장사진_01 형태가 되도록 보정
        photo_prefix = f"{photo_prefix}_"
    video_folder_name = safe_folder_name(options.video_folder_name, DEFAULT_VIDEO_FOLDER_NAME)

    output_folder = source_folder
    video_folder = os.path.join(output_folder, video_folder_name) if options.separate_video else output_folder
    video_per_folder = max(1, int(getattr(options, "video_per_folder", 1) or 1))
    created_dirs: List[str] = []
    manifest: List[Dict[str, str]] = []
    result = ClassificationResult(source_folder=source_folder, output_folder=output_folder, error_samples=[])

    run_stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    journal_box: Dict[str, PlacementJournal] = {}
    mode_text = "copy" if options.copy_mode else "move"

    def journal() -> PlacementJournal:
        if "j" not in journal_box:
            journal_box["j"] = PlacementJournal(
                get_unique_path(os.path.join(output_folder, f"{JOURNAL_PREFIX}_{run_stamp}.jsonl")),
                {"version": MANIFEST_VERSION, "source_folder": source_folder, "output_folder": output_folder,
                 "copy_mode": bool(options.copy_mode), "started_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")},
            )
        return journal_box["j"]

    def ensure_dir(path: str) -> None:
        if not os.path.exists(path):
            journal().write({"op": "mkdir", "path": path}, sync=True)
            os.makedirs(path, exist_ok=True)
            created_dirs.append(path)
        else:
            os.makedirs(path, exist_ok=True)

    def place(file_path: str, target_path: str, kind: str, extra: Optional[Dict[str, object]] = None) -> None:
        """기록(시작) → 복사/이동 → 크기·수정시각 기록(완료). 복구 시 내용이 바뀐 결과 파일을 지키는 근거가 됩니다."""
        item: Dict[str, object] = {"source": file_path, "target": target_path, "type": kind, "mode": mode_text}
        if extra:
            item.update(extra)
        journal().write({"op": "start", **item})
        try:
            if options.copy_mode:
                shutil.copy2(file_path, target_path)
            else:
                shutil.move(file_path, target_path)
        except Exception:
            raise
        except BaseException:
            # 강제 중단: 기록 파일은 남겨 두고(삭제 안 함) 닫습니다. 원상복구에서 이 기록을 사용합니다.
            journal_box["j"].close(delete=False)
            raise
        try:
            st = os.stat(target_path)
            item["size"] = int(st.st_size)
            item["mtime_ns"] = int(st.st_mtime_ns)
        except Exception:
            pass
        journal().write({"op": "done", **item})
        manifest.append(item)  # type: ignore[arg-type]

    def sort_key(filename: str):
        serial = extract_serial_number(filename)
        return (0 if serial is not None else 1, serial if serial is not None else 10**12, str(filename).lower())

    source_files = []
    for filename in sorted(os.listdir(source_folder), key=sort_key):
        file_path = os.path.join(source_folder, filename)
        if not os.path.isfile(file_path):
            continue
        ext = os.path.splitext(filename)[1].lower()
        source_files.append((filename, file_path, ext))

    photo_files = [(filename, file_path, ext) for filename, file_path, ext in source_files if ext in PHOTO_EXTS]
    video_files = [(filename, file_path, ext) for filename, file_path, ext in source_files if ext in VIDEO_EXTS]
    other_files = [(filename, file_path, ext) for filename, file_path, ext in source_files if ext not in PHOTO_EXTS and ext not in VIDEO_EXTS]
    result.skip_count += len(other_files)

    distribution_mode = str(getattr(options, "distribution_mode", DISTRIBUTION_SERIAL) or DISTRIBUTION_SERIAL)
    folder_count = int(options.folder_count)
    auto_plan: Optional[Dict[str, object]] = None
    auto_summary: Dict[str, object] = {}
    reserve_folder_name = safe_folder_name(getattr(options, "reserve_folder_name", DEFAULT_RESERVE_FOLDER_NAME), DEFAULT_RESERVE_FOLDER_NAME)
    if distribution_mode == DISTRIBUTION_AUTO:
        # 계획을 먼저 완성한 뒤에만 파일을 옮깁니다. 계획 단계에서 실패하면 파일은 그대로입니다.
        if auto_analysis is None or os.path.normcase(os.path.normpath(auto_analysis.source_folder)) != os.path.normcase(os.path.normpath(source_folder)):
            auto_analysis = analyze_auto_sets(source_folder, [(f, p) for f, p, _ in photo_files])
        if not auto_analysis.bursts:
            raise ValueError("연사 파일명(예: 20261203_124536_001.jpg) 사진이 없어 자동 추천을 쓸 수 없습니다. '번호 순환' 방식을 선택하세요.")
        set_count = int(getattr(options, "auto_set_count", 0) or 0) or int(auto_analysis.recommended_set_count)
        auto_plan = build_auto_set_plan(auto_analysis, set_count)
        folder_count = set_count
        result.distribution_mode = DISTRIBUTION_AUTO
        result.set_count = set_count
        result.recommended_set_count = int(auto_analysis.recommended_set_count)
        result.burst_count = len(auto_analysis.bursts)
        result.shortage_count = int(auto_plan["shortage"])
        result.blur_excluded_count = int(auto_plan["blur_excluded"])
        auto_summary = {
            "set_count": set_count,
            "recommended_set_count": int(auto_analysis.recommended_set_count),
            "blur_ratio": auto_analysis.blur_ratio,
            "reserve_folder_name": reserve_folder_name,
            "shortage_slots": int(auto_plan["shortage"]),
            "bursts": [
                {"burst": key, "frames": len(frames), "usable": len(auto_analysis.usable(key))}
                for key, frames in auto_analysis.bursts.items()
            ],
        }
    else:
        result.set_count = folder_count

    if auto_plan is not None:
        for entry in auto_plan["entries"]:  # type: ignore[index]
            filename = str(entry["filename"])
            file_path = str(entry["path"])
            try:
                set_no = entry.get("set")
                if set_no:
                    target_folder = os.path.join(output_folder, f"{photo_prefix}{int(set_no):02d}")
                else:
                    target_folder = os.path.join(output_folder, reserve_folder_name)
                ensure_dir(target_folder)
                if set_no and not result.first_photo_set:
                    result.first_photo_set = target_folder
                target_path = get_unique_path(os.path.join(target_folder, filename))
                place(file_path, target_path, "photo", {
                    "set": int(set_no) if set_no else 0, "reason": str(entry.get("reason", "")), "burst": str(entry.get("burst", "")),
                })
                result.photo_count += 1
                if not set_no:
                    result.reserve_count += 1
            except Exception as exc:
                result.error_count += 1
                if len(result.error_samples or []) < 10:
                    result.error_samples.append(f"{filename}: {exc}")

    # 사진과 영상의 배분 기준을 분리합니다.
    # 영상은 사진 파일 개수/번호와 무관하게 항상 영상 목록의 0번 인덱스부터 계산해
    # 사진폴더 내 분류 선택 시 사진_01부터 지정 수량만큼 차근차근 들어갑니다.
    for filename, file_path, _ext in (photo_files if auto_plan is None else []):
        try:
            serial = extract_serial_number(filename)
            if serial is None:
                result.no_serial_count += 1
                continue
            folder_number = ((serial - 1) % int(options.folder_count)) + 1
            target_folder = os.path.join(output_folder, f"{photo_prefix}{folder_number:02d}")
            ensure_dir(target_folder)
            if not result.first_photo_set:
                result.first_photo_set = target_folder
            target_path = get_unique_path(os.path.join(target_folder, filename))
            place(file_path, target_path, "photo")
            result.photo_count += 1
        except Exception as exc:
            result.error_count += 1
            if len(result.error_samples or []) < 10:
                result.error_samples.append(f"{filename}: {exc}")

    # 영상 배분은 enumerate 인덱스가 아니라 실제로 배치에 성공한 영상 수를 기준으로 계산합니다.
    # 이렇게 해야 앞쪽 영상 파일에서 오류가 나거나 스킵되어도 사진_01부터 지정 수량이 채워진 뒤
    # 사진_02, 사진_03 순서로 넘어갑니다.
    placed_video_index = 0
    for filename, file_path, _ext in video_files:
        try:
            if options.separate_video:
                ensure_dir(video_folder)
                target_folder = video_folder
            else:
                folder_number = ((placed_video_index // video_per_folder) % folder_count) + 1
                target_folder = os.path.join(output_folder, f"{photo_prefix}{folder_number:02d}")
                ensure_dir(target_folder)
                if not result.first_photo_set:
                    result.first_photo_set = target_folder
            target_path = get_unique_path(os.path.join(target_folder, filename))
            place(file_path, target_path, "video")
            result.video_count += 1
            if not options.separate_video:
                placed_video_index += 1
        except Exception as exc:
            result.error_count += 1
            if len(result.error_samples or []) < 10:
                result.error_samples.append(f"{filename}: {exc}")

    if manifest or created_dirs:
        payload = {
            "version": MANIFEST_VERSION,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "source_folder": source_folder,
            "output_folder": output_folder,
            "distribution_mode": distribution_mode if auto_plan is not None else DISTRIBUTION_SERIAL,
            "auto_sets": auto_summary,
            "folder_count": folder_count,
            "copy_mode": bool(options.copy_mode),
            "separate_video": bool(options.separate_video),
            "photo_prefix": photo_prefix,
            "video_folder_name": video_folder_name,
            "video_per_folder": video_per_folder,
            "created_dirs": created_dirs,
            "items": manifest,
        }
        manifest_path = os.path.join(output_folder, f"{MANIFEST_PREFIX}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        try:
            atomic_write_json(manifest_path, payload)
        except BaseException:
            if "j" in journal_box:
                journal_box["j"].close(delete=False)
            raise
        result.manifest_path = manifest_path
    if "j" in journal_box:
        # manifest가 안전하게 저장된 뒤에만 작업 기록을 지웁니다.
        journal_box["j"].close(delete=bool(result.manifest_path))
    return result


def load_journal_as_payload(journal_path: str) -> Dict[str, object]:
    """중간에 끊긴 작업 기록(.jsonl)을 manifest와 같은 형태로 바꿉니다.
    '시작'만 있고 '완료'가 없는 항목도 포함합니다(실제 파일 상태로 다시 판단)."""
    header: Dict[str, object] = {}
    created_dirs: List[str] = []
    done: List[Dict[str, object]] = []
    pending: Dict[str, Dict[str, object]] = {}
    with open(journal_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except Exception:
                continue  # 마지막 줄이 쓰다 만 상태일 수 있음
            op = record.pop("op", "")
            if op == "header":
                header = record
            elif op == "mkdir":
                created_dirs.append(str(record.get("path", "")))
            elif op == "start":
                pending[str(record.get("target", ""))] = record
            elif op == "done":
                pending.pop(str(record.get("target", "")), None)
                done.append(record)
    items = done + [dict(v, unconfirmed=True) for v in pending.values()]
    return {
        "source_folder": header.get("source_folder", ""),
        "output_folder": header.get("output_folder", ""),
        "created_dirs": created_dirs,
        "items": items,
        "from_journal": True,
    }


def _is_inside(path: str, roots: List[str]) -> bool:
    if not roots:
        return True
    try:
        real = os.path.normcase(os.path.realpath(path))
        for root in roots:
            root_real = os.path.normcase(os.path.realpath(root))
            if os.path.commonpath([real, root_real]) == root_real:
                return True
    except Exception:
        return False
    return False


def _copy_result_unchanged(item: Dict[str, object], target: str, source: str) -> bool:
    """복사 결과가 분류 직후 그대로인지 확인합니다. 바뀌었으면 지우지 않습니다."""
    try:
        st = os.stat(target)
        if "size" in item and "mtime_ns" in item:
            return int(st.st_size) == int(item["size"]) and int(st.st_mtime_ns) == int(item["mtime_ns"])
        return int(st.st_size) == int(os.stat(source).st_size)  # v3.6 이전 기록: 원본과 크기 비교
    except Exception:
        return False


def restore_photo_video_classification_engine(manifest_path: str) -> Dict[str, object]:
    manifest_path = str(manifest_path or "").strip()
    if not manifest_path or not os.path.exists(manifest_path):
        raise ValueError("복구 기록 manifest 파일이 존재하지 않습니다.")
    if manifest_path.lower().endswith(".jsonl"):
        result = _restore_payload(load_journal_as_payload(manifest_path))
        if int(result.get("error_count", 0) or 0) == 0:
            try:
                os.replace(manifest_path, get_unique_path(manifest_path + ".restored"))
            except Exception:
                pass
        return result
    with open(manifest_path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    if isinstance(raw, dict) and raw.get("batch_manifests"):
        total = {"deleted_count": 0, "restored_count": 0, "missing_count": 0, "error_count": 0, "unmarked_count": 0,
                 "protected_count": 0, "error_samples": [], "protected_samples": []}
        for child_manifest in reversed(raw.get("batch_manifests") or []):
            if not child_manifest or not os.path.exists(child_manifest):
                total["missing_count"] += 1
                continue
            child_result = restore_photo_video_classification_engine(child_manifest)
            for key in ["deleted_count", "restored_count", "missing_count", "error_count", "unmarked_count", "protected_count"]:
                total[key] += int(child_result.get(key, 0) or 0)
            total["error_samples"].extend(child_result.get("error_samples", [])[:5])
            total["protected_samples"].extend(child_result.get("protected_samples", [])[:5])
        return total

    payload = raw if isinstance(raw, dict) else {"items": raw or [], "created_dirs": []}
    return _restore_payload(payload)


def _restore_payload(payload: Dict[str, object]) -> Dict[str, object]:
    deleted_count = restored_count = missing_count = error_count = protected_count = 0
    error_samples: List[str] = []
    protected_samples: List[str] = []
    roots = [str(x) for x in {payload.get("source_folder"), payload.get("output_folder")} if x]

    def protect(target: str, reason: str) -> None:
        nonlocal protected_count
        protected_count += 1
        if len(protected_samples) < 10:
            protected_samples.append(f"{os.path.basename(target)}: {reason}")

    for item in reversed(payload.get("items", []) or []):  # type: ignore[union-attr]
        source = str(item.get("source", "") or "")
        target = str(item.get("target", "") or "")
        mode = str(item.get("mode", "copy") or "copy")
        try:
            if not target or not os.path.exists(target):
                missing_count += 1
                continue
            if not _is_inside(target, roots) or not _is_inside(source, roots):
                protect(target, "기록된 현장 폴더 밖의 경로라 건드리지 않음")
                continue
            if source and os.path.normcase(os.path.abspath(source)) == os.path.normcase(os.path.abspath(target)):
                protect(target, "원본과 같은 경로")
                continue
            if mode == "copy":
                if not os.path.exists(source):
                    protect(target, "원본이 없어 복사본을 보존")
                elif not _copy_result_unchanged(item, target, source):
                    protect(target, "분류 후 수정된 파일이라 보존")
                else:
                    os.remove(target)
                    deleted_count += 1
            else:
                if item.get("unconfirmed") and os.path.exists(source):
                    # 이동이 시작만 되고 끝나지 않은 항목: 원본이 그대로 있으면 대상은 건드리지 않음
                    protect(target, "이동 완료가 확인되지 않아 보존")
                    continue
                os.makedirs(os.path.dirname(source), exist_ok=True)
                shutil.move(target, get_unique_path(source))
                restored_count += 1
        except Exception as exc:
            error_count += 1
            if len(error_samples) < 10:
                error_samples.append(f"{target}: {exc}")

    for created in reversed(payload.get("created_dirs", []) or []):  # type: ignore[union-attr]
        try:
            if os.path.isdir(created) and _is_inside(created, roots) and not os.listdir(created):
                os.rmdir(created)
        except Exception:
            pass
    unmarked_count = 0
    try:
        marker = payload.get("completed_marker", {}) if isinstance(payload, dict) else {}
        completed_folder = str(marker.get("completed_folder", "") or payload.get("source_folder", "") or payload.get("output_folder", ""))
        original_folder = str(marker.get("original_folder", "") or "")
        before = os.path.normpath(completed_folder) if completed_folder else ""
        after = unmark_completed_folder(before, original_folder) if before else before
        if before and after and os.path.normcase(before) != os.path.normcase(after):
            unmarked_count = 1
    except Exception:
        pass
    return {
        "deleted_count": deleted_count,
        "restored_count": restored_count,
        "missing_count": missing_count,
        "error_count": error_count,
        "unmarked_count": unmarked_count,
        "protected_count": protected_count,
        "error_samples": error_samples,
        "protected_samples": protected_samples,
    }




def parse_dropped_paths(raw: str) -> List[str]:
    """드롭/붙여넣기된 경로 문자열을 폴더 목록으로 변환합니다."""
    text = str(raw or "").strip()
    if not text:
        return []
    matches = re.findall(r"\{([^{}]+)\}", text)
    if matches:
        paths = matches
        rest = re.sub(r"\{[^{}]+\}", "\n", text)
        paths.extend([x.strip().strip('"') for x in rest.splitlines() if x.strip()])
        return paths
    if "\n" in text:
        return [x.strip().strip('"') for x in text.splitlines() if x.strip()]
    if ";" in text:
        return [x.strip().strip('"') for x in text.split(";") if x.strip()]
    return [text.strip('"')]


def open_path_in_explorer(path: str) -> None:
    path = str(path or "").strip()
    if not path:
        return
    if not os.path.exists(path):
        path = os.path.dirname(path)
    if not path or not os.path.exists(path):
        return
    try:
        if sys.platform.startswith("win"):
            os.startfile(path)  # type: ignore[attr-defined]
        elif sys.platform == "darwin":
            subprocess.Popen(["open", path])
        else:
            subprocess.Popen(["xdg-open", path])
    except Exception as exc:
        messagebox.showerror("열기 실패", str(exc))



class Tooltip:
    """마우스를 올리면 보이고 벗어나면 사라지는 간단한 말풍선 도움말."""

    def __init__(self, widget, text: str, delay_ms: int = 350):
        self.widget = widget
        self.text = str(text or "").strip()
        self.delay_ms = delay_ms
        self._after_id = None
        self._tip = None
        if self.text:
            widget.bind("<Enter>", self._schedule, add="+")
            widget.bind("<Leave>", self.hide, add="+")
            widget.bind("<ButtonPress>", self.hide, add="+")

    def _schedule(self, _event=None):
        self.hide()
        try:
            self._after_id = self.widget.after(self.delay_ms, self.show)
        except Exception:
            self.show()

    def show(self):
        if self._tip or not self.text:
            return
        try:
            self._tip = tk.Toplevel(self.widget)
            self._tip.wm_overrideredirect(True)
            label = tk.Label(
                self._tip,
                text=self.text,
                justify="left",
                bg="#F8FAFF",
                fg="#111827",
                padx=10,
                pady=7,
                font=("맑은 고딕", 9),
                wraplength=320,
                relief="solid",
                borderwidth=1,
                highlightthickness=1,
                highlightbackground="#BFDBFE",
            )
            label.pack()
            self._tip.update_idletasks()

            widget_x = self.widget.winfo_rootx()
            widget_y = self.widget.winfo_rooty()
            widget_w = max(1, self.widget.winfo_width())
            tip_w = max(1, self._tip.winfo_width())
            tip_h = max(1, self._tip.winfo_height())

            # 기본 위치는 항목 위쪽 중앙입니다. 마우스 커서가 말풍선을 가리지 않도록 아래쪽 표시를 피합니다.
            x = widget_x + max(0, (widget_w - tip_w) // 2)
            y = widget_y - tip_h - 10

            screen_w = self.widget.winfo_screenwidth()
            if x + tip_w > screen_w - 8:
                x = max(8, screen_w - tip_w - 8)
            if x < 8:
                x = 8
            if y < 8:
                y = widget_y + self.widget.winfo_height() + 10

            self._tip.wm_geometry(f"+{int(x)}+{int(y)}")
        except Exception:
            try:
                if self._tip:
                    self._tip.destroy()
            except Exception:
                pass
            self._tip = None

    def hide(self, _event=None):
        if self._after_id:
            try:
                self.widget.after_cancel(self._after_id)
            except Exception:
                pass
            self._after_id = None
        if self._tip:
            try:
                self._tip.destroy()
            except Exception:
                pass
            self._tip = None



class RoundedFrame(tk.Canvas):
    """Tkinter 기본 위젯만으로 둥근 카드/입력 배경을 그리는 컨테이너."""

    def __init__(self, parent, bg="#FFFFFF", radius=22, border="#DCE8FA", border_width=1, padding=18, **kwargs):
        super().__init__(parent, bg=parent.cget("bg") if hasattr(parent, "cget") else bg, highlightthickness=0, bd=0, **kwargs)
        self.fill = bg
        self.radius = int(radius)
        self.border = border
        self.border_width = int(border_width)
        self.padding = int(padding)
        self.inner = tk.Frame(self, bg=bg)
        self._window = self.create_window(self.padding, self.padding, window=self.inner, anchor="nw")
        self.bind("<Configure>", self._redraw, add="+")

    def _rounded_rect(self, x1, y1, x2, y2, r, **kwargs):
        points = [
            x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
            x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
            x1, y2, x1, y2 - r, x1, y1 + r, x1, y1,
        ]
        return self.create_polygon(points, smooth=True, splinesteps=18, **kwargs)

    def _redraw(self, _event=None):
        self.delete("bg_shape")
        w = max(2, self.winfo_width())
        h = max(2, self.winfo_height())
        inset = max(1, self.border_width)
        self._rounded_rect(
            inset, inset, w - inset, h - inset,
            min(self.radius, max(1, (h - inset * 2) // 2), max(1, (w - inset * 2) // 2)),
            fill=self.fill,
            outline=self.border,
            width=self.border_width,
            tags="bg_shape",
        )
        self.tag_lower("bg_shape")
        self.coords(self._window, self.padding, self.padding)
        self.itemconfigure(self._window, width=max(1, w - self.padding * 2), height=max(1, h - self.padding * 2))

    def set_fill(self, color: str):
        self.fill = color
        try:
            self.inner.configure(bg=color)
        except Exception:
            pass
        self._redraw()


class RoundedEntry(RoundedFrame):
    """둥근 입력 박스."""

    def __init__(self, parent, textvariable, colors, width=18, state="normal"):
        super().__init__(parent, bg=colors["surface_soft"], radius=14, border=colors["border"], border_width=1, padding=2, height=38)
        self.colors = colors
        self.entry = tk.Entry(
            self.inner,
            textvariable=textvariable,
            relief="flat",
            bd=0,
            bg=colors["surface_soft"],
            fg=colors["text"],
            insertbackground=colors["primary"],
            font=("맑은 고딕", 10),
            width=width,
            disabledbackground="#EEF4FF",
            disabledforeground=colors["muted2"],
        )
        self.entry.pack(fill="both", expand=True, padx=10, pady=7)
        self.entry.configure(state=state)
        self.entry.bind("<FocusIn>", self._focus_on, add="+")
        self.entry.bind("<FocusOut>", self._focus_off, add="+")

    def _focus_on(self, _event=None):
        self.border = self.colors["primary"]
        self._redraw()

    def _focus_off(self, _event=None):
        self.border = self.colors["border"]
        self._redraw()

    def configure(self, cnf=None, **kw):
        if cnf:
            kw.update(cnf)
        entry_keys = {"state", "textvariable", "width"}
        entry_kw = {k: v for k, v in kw.items() if k in entry_keys}
        canvas_kw = {k: v for k, v in kw.items() if k not in entry_keys}
        if entry_kw and hasattr(self, "entry"):
            self.entry.configure(**entry_kw)
        if canvas_kw:
            super().configure(**canvas_kw)

    config = configure

    def bind(self, sequence=None, func=None, add=None):
        try:
            super().bind(sequence, func, add)
        except Exception:
            pass
        try:
            self.entry.bind(sequence, func, add)
        except Exception:
            pass


class RoundedChoice(tk.Canvas):
    """둥근 pill 형태 선택 버튼. Radiobutton 대체."""

    def __init__(self, parent, text, variable, value, colors, command=None, width=122, height=34):
        super().__init__(parent, width=width, height=height, bg=parent.cget("bg"), highlightthickness=0, bd=0, cursor="hand2")
        self.text = text
        self.variable = variable
        self.value = value
        self.colors = colors
        self.command = command
        self._hover = False
        self.bind("<Button-1>", self._click, add="+")
        self.bind("<Enter>", lambda e: self._set_hover(True), add="+")
        self.bind("<Leave>", lambda e: self._set_hover(False), add="+")
        try:
            self.variable.trace_add("write", lambda *_: self._draw())
        except Exception:
            pass
        self.bind("<Configure>", self._draw, add="+")
        self._draw()

    def _equals(self):
        try:
            current = self.variable.get()
            return current == self.value or str(current) == str(self.value)
        except Exception:
            return False

    def _round_rect(self, x1, y1, x2, y2, r, **kwargs):
        pts = [x1+r,y1,x2-r,y1,x2,y1,x2,y1+r,x2,y2-r,x2,y2,x2-r,y2,x1+r,y2,x1,y2,x1,y2-r,x1,y1+r,x1,y1]
        return self.create_polygon(pts, smooth=True, splinesteps=16, **kwargs)

    def _draw(self, _event=None):
        self.delete("all")
        w,h=max(1,self.winfo_width()), max(1,self.winfo_height())
        active = self._equals()
        fill = self.colors["primary"] if active else (self.colors["hover"] if self._hover else self.colors["primary_pale"])
        outline = self.colors["primary"] if active else self.colors["border"]
        fg = "#FFFFFF" if active else self.colors["text"]
        dot = "●" if active else "○"
        self._round_rect(1,1,w-1,h-1,min(15,h//2), fill=fill, outline=outline, width=1)
        self.create_text(w/2, h/2, text=f"{dot} {self.text}", fill=fg, font=("맑은 고딕", 9, "bold" if active else "normal"))

    def _set_hover(self, flag):
        self._hover = flag
        self._draw()

    def _click(self, _event=None):
        try:
            self.variable.set(self.value)
        except Exception:
            pass
        if callable(self.command):
            self.command()
        self._draw()


class DropZoneCanvas(tk.Canvas):
    """첨부 이미지 스타일의 둥근 점선 드롭존."""

    def __init__(self, parent, colors, **kwargs):
        super().__init__(parent, bg=parent.cget("bg"), highlightthickness=0, bd=0, cursor="arrow", **kwargs)
        self.colors = colors
        self.text = ""
        self.hover = False
        self.bind("<Configure>", self._draw, add="+")

    def _round_rect(self, x1, y1, x2, y2, r, **kwargs):
        pts = [x1+r,y1,x2-r,y1,x2,y1,x2,y1+r,x2,y2-r,x2,y2,x2-r,y2,x1+r,y2,x1,y2,x1,y2-r,x1,y1+r,x1,y1]
        return self.create_polygon(pts, smooth=True, splinesteps=18, **kwargs)

    def set_text(self, text):
        self.text = str(text or "")
        self._draw()

    def set_hover(self, flag):
        self.hover = bool(flag)
        self._draw()

    def _draw_dashed_round(self, x1, y1, x2, y2, radius, dash=(12, 10), fill=None, outline=None, width=2):
        self._round_rect(x1, y1, x2, y2, radius, fill=fill or self.colors["surface_soft"], outline="")
        # Tkinter Canvas의 rounded polygon은 dash outline을 직접 지원하지 않아 arc/line 조합으로 점선 표현
        c = outline or self.colors["dash"]
        r = radius
        self.create_line(x1+r, y1, x2-r, y1, fill=c, width=width, dash=dash)
        self.create_line(x1+r, y2, x2-r, y2, fill=c, width=width, dash=dash)
        self.create_line(x1, y1+r, x1, y2-r, fill=c, width=width, dash=dash)
        self.create_line(x2, y1+r, x2, y2-r, fill=c, width=width, dash=dash)
        self.create_arc(x1, y1, x1+2*r, y1+2*r, start=90, extent=90, style="arc", outline=c, width=width)
        self.create_arc(x2-2*r, y1, x2, y1+2*r, start=0, extent=90, style="arc", outline=c, width=width)
        self.create_arc(x2-2*r, y2-2*r, x2, y2, start=270, extent=90, style="arc", outline=c, width=width)
        self.create_arc(x1, y2-2*r, x1+2*r, y2, start=180, extent=90, style="arc", outline=c, width=width)

    def _draw(self, _event=None):
        self.delete("all")
        w, h = max(10, self.winfo_width()), max(10, self.winfo_height())
        pad = 2
        fill = "#F8FBFF" if not self.hover else "#F0F7FF"
        outline = self.colors["primary"] if self.hover else self.colors["dash"]
        self._draw_dashed_round(pad, pad, w-pad, h-pad, 26, fill=fill, outline=outline, width=2)
        is_placeholder = self.text.strip().startswith("☁️⬆️") or "여기에 현장 폴더를 드래그" in self.text
        if is_placeholder:
            cx = w / 2
            cy = h / 2 - 4
            self.create_oval(cx-28, cy-50, cx+28, cy+6, fill="#E4ECFF", outline="")
            self.create_text(cx, cy-22, text="☁", fill=self.colors["primary"], font=("맑은 고딕", 20, "bold"))
            self.create_text(cx, cy+18, text="여기에 현장 폴더를 드래그하세요", fill=self.colors["text"], font=("맑은 고딕", 14, "bold"))
            self.create_text(cx, cy+43, text="여러 개의 폴더를 한 번에 드래그할 수 있습니다.", fill=self.colors["muted"], font=("맑은 고딕", 9))
            self.create_text(cx, cy+66, text="드롭 후 이 영역 안에 폴더명이 카드로 표시됩니다.", fill=self.colors["muted2"], font=("맑은 고딕", 9))
        else:
            left = 28
            top = 24
            self.create_text(left, top, text=self.text, fill=self.colors["text"], font=("맑은 고딕", 10), anchor="nw", width=max(260, w-56))



class ActionCardButton(tk.Canvas):
    """둥근 카드형 액션 버튼."""

    def __init__(self, parent, title: str, subtitle: str, icon: str, command, colors: Dict[str, str], variant: str = "primary"):
        super().__init__(parent, height=66, bg=parent.cget("bg"), highlightthickness=0, bd=0, cursor="hand2")
        self.colors = colors
        self.command = command
        self.variant = variant
        self.title = title
        self.subtitle = subtitle
        self.icon = icon
        if variant == "success":
            self.base_bg = colors.get("success", "#16A34A")
            self.hover_bg = colors.get("success_hover", "#15803D")
            self.fg = "#FFFFFF"
            self.sub_fg = "#DCFCE7"
            self.outline = colors.get("success", "#16A34A")
        else:
            self.base_bg = colors["primary"] if variant == "primary" else colors["surface_soft"]
            self.hover_bg = colors["primary_hover"] if variant == "primary" else colors["hover"]
            self.fg = "#FFFFFF" if variant == "primary" else colors["text"]
            self.sub_fg = "#EAF0FF" if variant == "primary" else colors["muted"]
            self.outline = colors["primary"] if variant == "primary" else colors["border"]
        self._hover = False
        self.bind("<Enter>", self._hover_on, add="+")
        self.bind("<Leave>", self._hover_off, add="+")
        self.bind("<Button-1>", self._click, add="+")
        self.bind("<Configure>", self._draw, add="+")
        self._draw()

    def _round_rect(self, x1, y1, x2, y2, r, **kwargs):
        pts = [x1+r,y1,x2-r,y1,x2,y1,x2,y1+r,x2,y2-r,x2,y2,x2-r,y2,x1+r,y2,x1,y2,x1,y2-r,x1,y1+r,x1,y1]
        return self.create_polygon(pts, smooth=True, splinesteps=18, **kwargs)

    def _draw(self, _event=None):
        self.delete("all")
        w, h = max(10, self.winfo_width()), max(10, self.winfo_height())
        bg = self.hover_bg if self._hover else self.base_bg
        outline = self.outline if self.variant in ("primary", "success") else self.colors["border"]
        self._round_rect(1, 1, w-1, h-1, 18, fill=bg, outline=outline, width=1)
        self.create_text(26, h/2, text=self.icon, fill=self.fg if self.variant in ("primary", "success") else self.colors["text"], font=("맑은 고딕", 19, "bold"), anchor="w")
        self.create_text(62, h/2-10, text=self.title, fill=self.fg, font=("맑은 고딕", 11, "bold"), anchor="w")
        self.create_text(62, h/2+13, text=self.subtitle, fill=self.sub_fg, font=("맑은 고딕", 9), anchor="w")

    def _hover_on(self, _event=None):
        self._hover = True
        self._draw()

    def _hover_off(self, _event=None):
        self._hover = False
        self._draw()

    def _click(self, _event=None):
        if callable(self.command):
            self.command()


class PhotoVideoClassifierApp:
    """AI Factory Design System v1.0 - Bento Workspace 기반 사진/영상 자동 분류기."""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title(WINDOW_TITLE)
        # 시작 창이 작업표시줄에 가리지 않도록 화면 높이에 맞춥니다(넘치는 내용은 세로 스크롤).
        screen_h = max(700, int(self.root.winfo_screenheight()))
        start_h = min(1150, screen_h - 90)
        start_x = max(0, (int(self.root.winfo_screenwidth()) - 820) // 2)
        self.root.geometry(f"820x{start_h}+{start_x}+10")
        self.root.minsize(760, 900)
        self.selected_folders: List[str] = []
        self.last_manifest_path = ""
        self.last_output_path = ""
        self.compact_mode = False
        self._resize_after = None
        self._scrollbar_visible = False

        settings = normalize_default_settings(load_settings())
        self.folder_count_var = tk.StringVar(value=str(settings.get("folder_count", 30)))
        self.mode_var = tk.StringVar(value=str(settings.get("mode", "copy")))
        self.distribution_var = tk.StringVar(value=str(settings.get("distribution_mode", DISTRIBUTION_SERIAL)))
        self._running = False
        self._move_confirmed = False
        self.video_var = tk.BooleanVar(value=as_bool(settings.get("separate_video", True), True))
        self.video_per_folder_var = tk.StringVar(value=str(settings.get("video_per_folder", 1)))
        self.photo_prefix_var = tk.StringVar(value=str(settings.get("photo_prefix", DEFAULT_PHOTO_PREFIX)))
        self.video_folder_var = tk.StringVar(value=str(settings.get("video_folder_name", DEFAULT_VIDEO_FOLDER_NAME)))
        self.status_var = tk.StringVar(value="폴더를 드래그하세요")
        self.summary_var = tk.StringVar(value="대상 0개")

        self._build_design_tokens()
        self._build_style()
        self._build_ui()
        self._build_footer()
        self.root.bind("<Configure>", self._on_resize)

    def _build_design_tokens(self) -> None:
        self.C = {
            "bg": "#F1F6FF",
            "surface": "#FFFFFF",
            "surface_soft": "#F8FBFF",
            "surface_tint": "#EAF3FF",
            "surface_blue": "#F3F8FF",
            "primary": "#3B6EF5",
            "primary_hover": "#2957D9",
            "primary_soft": "#E1ECFF",
            "primary_pale": "#F0F6FF",
            "text": "#111827",
            "muted": "#667085",
            "muted2": "#98A2B3",
            "border": "#DCE8FA",
            "border_soft": "#C7D8F8",
            "dash": "#BFD2F8",
            "hover": "#EEF6FF",
            "success": "#16A34A",
            "success_hover": "#15803D",
            "warning": "#F59E0B",
            "danger": "#DC2626",
            "tooltip": "#F8FAFF",
            "tooltip_text": "#111827",
            "tooltip_border": "#BFDBFE",
            "footer_text": "#6B7280",
            "footer_muted": "#8A94A6",
            "footer_border": "#D7E4F7",
        }
        self.T = {
            "radius_card": 24,
            "radius_inner": 22,
            "radius_button": 18,
            "radius_input": 14,
            "pad_outer": 24,
            "pad_card": 24,
        }

    def _add_tooltip(self, widget, text: str):
        try:
            Tooltip(widget, text)
        except Exception:
            pass
        return widget

    def _build_style(self) -> None:
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass
        self.root.configure(bg=self.C["bg"])
        style.configure("App.TFrame", background=self.C["bg"])
        style.configure("Card.TFrame", background=self.C["surface"])
        style.configure("Soft.TFrame", background=self.C["surface_tint"])
        style.configure("TLabel", background=self.C["bg"], foreground=self.C["text"], font=("맑은 고딕", 10))
        style.configure("Title.TLabel", background=self.C["surface_tint"], foreground=self.C["text"], font=("맑은 고딕", 22, "bold"))
        style.configure("Subtitle.TLabel", background=self.C["surface_tint"], foreground=self.C["muted"], font=("맑은 고딕", 9))
        style.configure("Eyebrow.TLabel", background=self.C["surface_tint"], foreground=self.C["primary"], font=("맑은 고딕", 9, "bold"))
        style.configure("CardTitle.TLabel", background=self.C["surface"], foreground=self.C["text"], font=("맑은 고딕", 16, "bold"))
        style.configure("CardLabel.TLabel", background=self.C["surface"], foreground=self.C["text"], font=("맑은 고딕", 10, "bold"))
        style.configure("CardMuted.TLabel", background=self.C["surface"], foreground=self.C["muted"], font=("맑은 고딕", 9))
        style.configure("TEntry", padding=(10, 8), fieldbackground=self.C["surface_soft"], bordercolor=self.C["border"])
        style.configure("TRadiobutton", background=self.C["surface"], foreground=self.C["text"], font=("맑은 고딕", 10))
        style.configure("Footer.TFrame", background=self.C["bg"])
        style.configure("FooterBrand.TLabel", background=self.C["bg"], foreground=self.C["footer_text"], font=("맑은 고딕", 10, "bold"))
        style.configure("FooterMain.TLabel", background=self.C["bg"], foreground=self.C["footer_text"], font=("맑은 고딕", 9, "bold"))
        style.configure("FooterSub.TLabel", background=self.C["bg"], foreground=self.C["footer_muted"], font=("맑은 고딕", 8))

    def _bento_card(self, parent, padding: int = 22, bg_key: str = "surface"):
        outer = RoundedFrame(
            parent,
            bg=self.C[bg_key],
            radius=self.T.get("radius_card", 24),
            border=self.C["border"],
            border_width=1,
            padding=padding,
        )
        return outer, outer.inner

    def _rounded_entry(self, parent, variable, width: int = 18):
        return RoundedEntry(parent, variable, self.C, width=width)

    def _build_footer(self) -> None:
        """프로그램 하단에 제작/소유권 정보를 표시합니다."""
        self.footer = ttk.Frame(self.root, style="Footer.TFrame", padding=(24, 6, 24, 8))
        self.footer.pack(side="bottom", fill="x")

        divider = tk.Frame(self.footer, bg=self.C["footer_border"], height=1)
        divider.pack(fill="x", pady=(0, 6))

        footer_text = tk.Frame(self.footer, bg=self.C["bg"])
        footer_text.pack(fill="x")
        footer_text.columnconfigure(0, weight=1)

        tk.Label(
            footer_text,
            text="━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
            bg=self.C["bg"],
            fg=self.C["footer_muted"],
            font=("맑은 고딕", 8),
        ).grid(row=0, column=0, sticky="ew")
        ttk.Label(footer_text, text="AI Factory", style="FooterBrand.TLabel", anchor="center").grid(row=1, column=0, sticky="ew", pady=(1, 0))
        ttk.Label(footer_text, text="Photo & Video Classifier", style="FooterMain.TLabel", anchor="center").grid(row=2, column=0, sticky="ew")
        ttk.Label(footer_text, text=APP_FOOTER_VERSION, style="FooterSub.TLabel", anchor="center").grid(row=3, column=0, sticky="ew")
        ttk.Label(footer_text, text="Designed & Developed by AI Factory", style="FooterSub.TLabel", anchor="center").grid(row=4, column=0, sticky="ew", pady=(2, 0))
        ttk.Label(footer_text, text="© 2026 AI Factory.  All Rights Reserved.", style="FooterSub.TLabel", anchor="center").grid(row=5, column=0, sticky="ew")
        tk.Label(
            footer_text,
            text="━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
            bg=self.C["bg"],
            fg=self.C["footer_muted"],
            font=("맑은 고딕", 8),
        ).grid(row=6, column=0, sticky="ew", pady=(1, 0))

    def _build_ui(self) -> None:
        self.scroll_container = tk.Frame(self.root, bg=self.C["bg"])
        self.scroll_container.pack(fill="both", expand=True)
        self.scroll_container.rowconfigure(0, weight=1)
        self.scroll_container.columnconfigure(0, weight=1)

        self.canvas = tk.Canvas(
            self.scroll_container,
            bg=self.C["bg"],
            highlightthickness=0,
            bd=0,
        )
        self.v_scrollbar = ttk.Scrollbar(self.scroll_container, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.v_scrollbar.set)
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.v_scrollbar.grid(row=0, column=1, sticky="ns")
        self.v_scrollbar.grid_remove()

        self.main = tk.Frame(self.canvas, bg=self.C["bg"], padx=24, pady=22)
        self.canvas_window = self.canvas.create_window((0, 0), window=self.main, anchor="nw")
        self.main.columnconfigure(0, weight=1)
        self.main.rowconfigure(1, weight=1)

        self.main.bind("<Configure>", self._update_scroll_region)
        self.canvas.bind("<Configure>", self._on_canvas_configure)
        self._bind_mousewheel(self.canvas)

        self._build_hero_header()

        self.body = tk.Frame(self.main, bg=self.C["bg"])
        self.body.grid(row=1, column=0, sticky="nsew")
        self.body.columnconfigure(0, weight=1)
        # 상단 드롭존은 필요한 높이만 사용하고, 하단 카드에는 충분한 공간을 확보합니다.
        self.body.rowconfigure(0, weight=0, minsize=270)
        self.body.rowconfigure(1, weight=1, minsize=520)

        self._build_drop_zone()
        self._build_bento_controls()
        self.root.after(120, self._update_scroll_region)

    def _update_scroll_region(self, _event=None) -> None:
        try:
            bbox = self.canvas.bbox("all")
            self.canvas.configure(scrollregion=bbox)
            self._update_scrollbar_visibility(bbox)
        except Exception:
            pass

    def _update_scrollbar_visibility(self, bbox=None) -> None:
        """콘텐츠가 현재 창보다 클 때만 세로 스크롤바를 표시합니다."""
        try:
            if bbox is None:
                bbox = self.canvas.bbox("all")
            if not bbox:
                content_height = 0
            else:
                content_height = max(0, int(bbox[3] - bbox[1]))
            canvas_height = max(1, int(self.canvas.winfo_height()))
            needs_scroll = content_height > canvas_height + 4
            if needs_scroll and not self._scrollbar_visible:
                self.v_scrollbar.grid()
                self._scrollbar_visible = True
            elif not needs_scroll and self._scrollbar_visible:
                self.v_scrollbar.grid_remove()
                self._scrollbar_visible = False
                self.canvas.yview_moveto(0)
        except Exception:
            pass

    def _on_canvas_configure(self, event=None) -> None:
        try:
            width = event.width if event is not None else self.canvas.winfo_width()
            self.canvas.itemconfigure(self.canvas_window, width=width)
            self._update_scroll_region()
        except Exception:
            pass

    def _bind_mousewheel(self, widget) -> None:
        def _on_mousewheel(event):
            try:
                if not self._scrollbar_visible:
                    return
                if hasattr(event, "num") and event.num in (4, 5):
                    delta = -1 if event.num == 4 else 1
                else:
                    delta = int(-1 * (event.delta / 120))
                self.canvas.yview_scroll(delta, "units")
            except Exception:
                pass
        for target in (self.root, widget):
            try:
                target.bind("<MouseWheel>", _on_mousewheel, add="+")
                target.bind("<Button-4>", _on_mousewheel, add="+")
                target.bind("<Button-5>", _on_mousewheel, add="+")
            except Exception:
                pass

    def _build_hero_header(self) -> None:
        self.hero_outer, hero = self._bento_card(self.main, padding=16, bg_key="surface_tint")
        self.hero_outer.configure(height=132)
        self.hero_outer.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        hero.columnconfigure(0, weight=1)
        ttk.Label(hero, text="AI FACTORY · MEDIA ORGANIZER", style="Eyebrow.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(hero, text="☁ 사진/영상 자동분류기", style="Title.TLabel").grid(row=1, column=0, sticky="w", pady=(4, 1))
        ttk.Label(
            hero,
            text="현장 폴더를 드롭하면 사진 세트와 영상을 자동으로 정리합니다.",
            style="Subtitle.TLabel",
        ).grid(row=2, column=0, sticky="w")
        self.stat_badge = RoundedFrame(hero, bg=self.C["primary"], radius=16, border=self.C["primary"], border_width=0, padding=0, width=110, height=44)
        self.stat_badge.grid(row=0, column=1, rowspan=3, sticky="e", padx=(18, 0))
        self.stat_label = tk.Label(
            self.stat_badge.inner,
            textvariable=self.summary_var,
            bg=self.C["primary"],
            fg="#FFFFFF",
            padx=18,
            pady=10,
            font=("맑은 고딕", 10, "bold"),
        )
        self.stat_label.pack(fill="both", expand=True)

    def _build_drop_zone(self) -> None:
        self.drop_outer, drop_inner = self._bento_card(self.body, padding=20, bg_key="surface")
        self.drop_outer.configure(height=264)
        self.drop_outer.grid(row=0, column=0, sticky="nsew", pady=(0, 14))
        drop_inner.columnconfigure(0, weight=1)
        drop_inner.rowconfigure(1, weight=1)

        header = tk.Frame(drop_inner, bg=self.C["surface"])
        header.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        header.columnconfigure(0, weight=1)
        tk.Label(header, text="현장 폴더 드래그", bg=self.C["surface"], fg=self.C["text"], font=("맑은 고딕", 16, "bold")).grid(row=0, column=0, sticky="w")

        self.drop_box = DropZoneCanvas(
            drop_inner,
            self.C,
            height=184,
        )
        self.drop_box.grid(row=1, column=0, sticky="nsew")
        self._set_drop_box_text(self._drop_placeholder())
        self.drop_box.bind("<Enter>", self._drop_hover_on, add="+")
        self.drop_box.bind("<Leave>", self._drop_hover_off, add="+")
        self._add_tooltip(self.drop_box, "여러 현장 폴더를 이 영역으로 드래그하면 목록에 바로 반영됩니다.")
        if DND_AVAILABLE:
            try:
                self.drop_box.drop_target_register(DND_FILES)
                self.drop_box.dnd_bind("<<Drop>>", self.on_drop_paths)
            except Exception:
                pass

    def _drop_hover_on(self, _event=None) -> None:
        try:
            if hasattr(self.drop_box, "set_hover"):
                self.drop_box.set_hover(True)
        except Exception:
            pass

    def _drop_hover_off(self, _event=None) -> None:
        try:
            if hasattr(self.drop_box, "set_hover"):
                self.drop_box.set_hover(False)
        except Exception:
            pass

    def _build_bento_controls(self) -> None:
        self.control_row = tk.Frame(self.body, bg=self.C["bg"])
        self.control_row.grid(row=1, column=0, sticky="nsew")
        self.control_row.columnconfigure(0, weight=3, uniform="control")
        self.control_row.columnconfigure(1, weight=2, uniform="control")
        self.control_row.rowconfigure(0, weight=1)
        self._build_option_card()
        self._build_action_card()

    def _build_option_card(self) -> None:
        self.opt_frame, opt = self._bento_card(self.control_row, padding=18)
        self.opt_frame.configure(height=520)
        self.opt_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        opt.columnconfigure(1, weight=1)
        option_header = tk.Frame(opt, bg=self.C["surface"])
        option_header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 12))
        option_header.columnconfigure(0, weight=1)
        tk.Label(option_header, text="분류 옵션", bg=self.C["surface"], fg=self.C["text"], font=("맑은 고딕", 15, "bold")).grid(row=0, column=0, sticky="w")
        self.save_defaults_button = tk.Button(
            option_header,
            text="기본값 저장",
            command=self.save_current_options_as_defaults,
            bg=self.C["primary_pale"],
            fg=self.C["primary"],
            activebackground=self.C["primary_soft"],
            activeforeground=self.C["primary_hover"],
            relief="flat",
            bd=0,
            padx=12,
            pady=6,
            font=("맑은 고딕", 9, "bold"),
            cursor="hand2",
        )
        self.save_defaults_button.grid(row=0, column=1, sticky="e")
        self._add_tooltip(self.save_defaults_button, "현재 분류 옵션 값을 프로그램 시작 기본값으로 저장합니다.")

        rows = [
            ("사진 폴더 개수", self.folder_count_var, "생성할 사진 폴더 개수를 설정합니다. 예: 30이면 사진_01부터 사진_30까지 사용합니다."),
            ("사진 폴더명", self.photo_prefix_var, "사진 폴더 앞 이름입니다. 입력값 뒤에 번호가 붙어 사진_01 형태로 생성됩니다."),
            ("영상 폴더명", self.video_folder_var, "영상 폴더를 별도로 만들 때 사용할 폴더명입니다. 사진폴더 내 분류 선택 시 사용하지 않습니다."),
        ]
        self.option_entries = {}
        for idx, (label, var, tip) in enumerate(rows, start=1):
            label_widget = tk.Label(opt, text=label, bg=self.C["surface"], fg=self.C["text"], font=("맑은 고딕", 10, "bold"), anchor="w")
            label_widget.grid(row=idx, column=0, sticky="w", pady=6, padx=(0, 14))
            entry = self._rounded_entry(opt, var, width=18)
            entry.grid(row=idx, column=1, sticky="ew", pady=6)
            self.option_entries[label] = entry
            self._add_tooltip(label_widget, tip)
            self._add_tooltip(entry, tip)
        self.video_folder_entry = self.option_entries.get("영상 폴더명")

        dist_label = tk.Label(opt, text="사진 배분", bg=self.C["surface"], fg=self.C["text"], font=("맑은 고딕", 10, "bold"), anchor="w")
        dist_label.grid(row=4, column=0, sticky="w", pady=(12, 6), padx=(0, 14))
        self._add_tooltip(dist_label, "번호 순환: 기존 방식(파일명 끝 번호 기준). 연사 자동 추천: 연사를 인식해 흔들린 컷을 빼고 모든 세트가 모든 앵글을 갖도록 세트 수를 추천합니다.")
        dist_box = tk.Frame(opt, bg=self.C["surface"])
        dist_box.grid(row=4, column=1, sticky="w", pady=(12, 6))
        serial_radio = RoundedChoice(dist_box, "번호 순환(기존)", self.distribution_var, DISTRIBUTION_SERIAL, self.C, width=132, height=34)
        serial_radio.pack(side="left")
        auto_radio = RoundedChoice(dist_box, "연사 자동 추천", self.distribution_var, DISTRIBUTION_AUTO, self.C, width=142, height=34)
        auto_radio.pack(side="left", padx=(10, 0))
        self._add_tooltip(serial_radio, "v3.6과 똑같이 파일명 끝 번호를 사진 폴더 개수로 순환 배분합니다.")
        self._add_tooltip(auto_radio, "분류 전 분석 후 추천 세트 수를 확인창에 보여줍니다. 이때 사진 폴더 개수 입력값 대신 확인한 세트 수를 씁니다. 흔들린 컷·남는 컷은 '00. 예비(제외컷)' 폴더에 보관합니다.")

        mode_label = tk.Label(opt, text="처리 방식", bg=self.C["surface"], fg=self.C["text"], font=("맑은 고딕", 10, "bold"), anchor="w")
        mode_label.grid(row=5, column=0, sticky="w", pady=(12, 6), padx=(0, 14))
        self._add_tooltip(mode_label, "이동은 원본 파일을 결과 폴더로 옮깁니다. 복사는 원본을 유지하고 결과 폴더에 복제합니다.")
        mode_box = tk.Frame(opt, bg=self.C["surface"])
        mode_box.grid(row=5, column=1, sticky="w", pady=(12, 6))
        move_radio = RoundedChoice(mode_box, "이동", self.mode_var, "move", self.C, width=84, height=34)
        move_radio.pack(side="left")
        copy_radio = RoundedChoice(mode_box, "복사", self.mode_var, "copy", self.C, width=84, height=34)
        copy_radio.pack(side="left", padx=(10, 0))
        self._add_tooltip(move_radio, "원본 파일을 분류된 위치로 이동합니다. 원상복구가 필요할 수 있습니다.")
        self._add_tooltip(copy_radio, "원본 파일을 그대로 두고 분류된 위치에 복사합니다.")

        video_label = tk.Label(opt, text="영상 폴더", bg=self.C["surface"], fg=self.C["text"], font=("맑은 고딕", 10, "bold"), anchor="w")
        video_label.grid(row=6, column=0, sticky="w", pady=(12, 6), padx=(0, 14))
        self._add_tooltip(video_label, "영상 파일을 별도 영상 폴더로 모을지, 사진 폴더 안에 함께 나눌지 선택합니다.")
        video_box = tk.Frame(opt, bg=self.C["surface"])
        video_box.grid(row=6, column=1, sticky="w", pady=(12, 6))
        self.video_separate_radio = RoundedChoice(video_box, "폴더 별도 생성", self.video_var, True, self.C, command=self.update_video_distribution_state, width=132, height=34)
        self.video_separate_radio.pack(side="left")
        self.video_inside_radio = RoundedChoice(video_box, "사진폴더 내 분류", self.video_var, False, self.C, command=self.update_video_distribution_state, width=142, height=34)
        self.video_inside_radio.pack(side="left", padx=(10, 0))
        self._add_tooltip(self.video_separate_radio, "모든 영상 파일을 지정한 영상 폴더명 안에 따로 정리합니다.")
        self._add_tooltip(self.video_inside_radio, "영상 파일을 사진_01, 사진_02 같은 사진 폴더 안에 설정 수량만큼 순서대로 나눕니다.")

        self.video_per_folder_label = tk.Label(opt, text="폴더 당 영상 수", bg=self.C["surface"], fg=self.C["text"], font=("맑은 고딕", 10, "bold"), anchor="w")
        self.video_per_folder_label.grid(row=7, column=0, sticky="w", pady=(8, 6), padx=(0, 14))
        self.video_per_folder_entry = self._rounded_entry(opt, self.video_per_folder_var, width=18)
        self.video_per_folder_entry.grid(row=7, column=1, sticky="ew", pady=(8, 6))
        self._add_tooltip(self.video_per_folder_label, "사진폴더 내 분류를 선택했을 때 사진 폴더 하나에 넣을 영상 개수입니다.")
        self._add_tooltip(self.video_per_folder_entry, "예: 2로 설정하면 영상 2개씩 사진_01, 사진_02 순서로 배분됩니다.")
        self.video_hint_label = tk.Label(
            opt,
            text="사진폴더 내 분류 선택 시 영상이 사진 폴더 1번부터 설정 수량만큼 순서대로 들어갑니다.",
            bg=self.C["surface"],
            fg=self.C["muted"],
            font=("맑은 고딕", 9),
            justify="left",
            anchor="nw",
            wraplength=430,
        )
        self.video_hint_label.grid(row=8, column=0, columnspan=2, sticky="ew", pady=(14, 10))
        opt.rowconfigure(8, minsize=48)
        self.video_var.trace_add("write", lambda *_: self.update_video_distribution_state())
        self.update_video_distribution_state()

    def _build_action_card(self) -> None:
        self.action_frame, actions = self._bento_card(self.control_row, padding=18)
        self.action_frame.configure(height=520)
        self.action_frame.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        actions.columnconfigure(0, weight=1)
        tk.Label(actions, text="작업 실행", bg=self.C["surface"], fg=self.C["text"], font=("맑은 고딕", 15, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 10))
        self.start_button = ActionCardButton(actions, "분류 시작", "선택한 현장 폴더를 정리합니다", "▶", self.run_classification, self.C, "success")
        self.start_button.grid(row=1, column=0, sticky="ew", pady=(0, 10))
        self.restore_button = ActionCardButton(actions, "원상복구", "복구 기록 기준으로 되돌립니다", "↺", self.run_restore, self.C, "secondary")
        self.restore_button.grid(row=2, column=0, sticky="ew", pady=(0, 10))
        self.reset_button = ActionCardButton(actions, "초기화", "선택 목록과 상태를 비웁니다", "✕", self.reset_workspace, self.C, "secondary")
        self.reset_button.grid(row=3, column=0, sticky="ew")
        for widget, tip in [
            (self.start_button, "현재 선택된 모든 폴더에 분류 옵션을 적용합니다."),
            (self.restore_button, "최근 분류 기록 또는 선택한 manifest 기준으로 원상복구합니다."),
            (self.reset_button, "폴더 선택 목록만 초기화합니다. 실제 파일은 삭제하지 않습니다."),
        ]:
            self._add_tooltip(widget, tip)

    def _on_resize(self, event=None) -> None:
        if event is not None and event.widget is not self.root:
            return
        if self._resize_after:
            self.root.after_cancel(self._resize_after)
        self._resize_after = self.root.after(80, self._apply_responsive_layout)

    def _apply_responsive_layout(self) -> None:
        width = max(self.root.winfo_width(), 1)
        compact = width < 720
        if compact == self.compact_mode:
            self._update_wraplengths(width)
            self._update_scroll_region()
            return
        self.compact_mode = compact
        if compact:
            self.control_row.columnconfigure(0, weight=1, uniform="")
            self.control_row.columnconfigure(1, weight=1, uniform="")
            self.control_row.rowconfigure(0, weight=1)
            self.control_row.rowconfigure(1, weight=1)
            self.opt_frame.grid(row=0, column=0, sticky="nsew", padx=0, pady=(0, 12))
            self.action_frame.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        else:
            self.control_row.columnconfigure(0, weight=3, uniform="control")
            self.control_row.columnconfigure(1, weight=2, uniform="control")
            self.control_row.rowconfigure(0, weight=1)
            self.control_row.rowconfigure(1, weight=0)
            self.opt_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10), pady=0)
            self.action_frame.grid(row=0, column=1, sticky="nsew", padx=(10, 0), pady=0)
        self._update_wraplengths(width)

    def _update_wraplengths(self, width: int) -> None:
        if self.compact_mode:
            option_width = max(300, min(620, width - 120))
        else:
            option_width = max(300, min(560, int(width * 0.48)))
        try:
            self.video_hint_label.configure(wraplength=option_width)
        except Exception:
            pass
        try:
            self.drop_box.configure(wraplength=max(300, width - 120))
        except Exception:
            pass
        try:
            self._update_scroll_region()
        except Exception:
            pass

    def _drop_placeholder(self) -> str:
        message = "☁️⬆️  여기에 현장 폴더를 드래그하세요.\n\n"
        message += "드래그한 폴더는 이 박스 안에 바로 표시됩니다.\n"
        message += "여러 개의 현장 폴더를 한 번에 드래그할 수 있습니다."
        if not DND_AVAILABLE:
            message += "\n\n※ 현재 실행 환경에는 tkinterdnd2가 없어 드래그 앤 드롭이 비활성화될 수 있습니다."
        return message

    def _set_drop_box_text(self, text: str) -> None:
        """드롭존을 입력 위젯이 아닌 표시 전용 캔버스로 갱신합니다."""
        try:
            if hasattr(self.drop_box, "set_text"):
                self.drop_box.set_text(text)
            else:
                self.drop_box.configure(text=text)
        except Exception:
            pass

    def _is_placeholder_text(self) -> bool:
        try:
            if hasattr(self.drop_box, "text"):
                return str(self.drop_box.text).strip().startswith("☁️⬆️  여기에 현장 폴더")
            return str(self.drop_box.cget("text")).strip().startswith("☁️⬆️  여기에 현장 폴더")
        except Exception:
            return False

    def _clear_placeholder_on_focus(self, _event=None) -> None:
        return None

    def _sync_on_focus_out(self, _event=None) -> None:
        return None

    def update_video_distribution_state(self) -> None:
        inside_photo_folders = not bool(self.video_var.get())
        video_count_state = "normal" if inside_photo_folders else "disabled"
        video_folder_state = "disabled" if inside_photo_folders else "normal"
        try:
            self.video_per_folder_entry.configure(state=video_count_state)
        except Exception:
            pass
        try:
            if self.video_folder_entry is not None:
                self.video_folder_entry.configure(state=video_folder_state)
        except Exception:
            pass
        if inside_photo_folders:
            self.video_hint_label.configure(text="사진폴더 내 분류 선택 시 영상이 사진 폴더 1번부터 설정 수량만큼 순서대로 들어갑니다.")
        else:
            self.video_hint_label.configure(text="폴더 별도 생성 선택 시 모든 영상은 지정한 영상 폴더명으로 따로 정리됩니다.")
        try:
            self._update_wraplengths(self.root.winfo_width())
        except Exception:
            pass

    def current_options(self) -> ClassificationOptions:
        count_text = self.folder_count_var.get().strip()
        if not count_text.isdigit() or int(count_text) < 1:
            raise ValueError("사진 폴더 개수는 1 이상의 숫자로 입력하세요.")
        separate_video = bool(self.video_var.get())
        video_per_folder_text = self.video_per_folder_var.get().strip()
        if separate_video:
            video_per_folder = 1
        else:
            if not video_per_folder_text.isdigit() or int(video_per_folder_text) < 1:
                raise ValueError("폴더 당 영상 수는 1 이상의 숫자로 입력하세요.")
            video_per_folder = int(video_per_folder_text)
        return ClassificationOptions(
            folder_count=int(count_text),
            copy_mode=self.mode_var.get() == "copy",
            separate_video=separate_video,
            photo_prefix=safe_folder_name(self.photo_prefix_var.get(), DEFAULT_PHOTO_PREFIX),
            video_folder_name=safe_folder_name(self.video_folder_var.get(), DEFAULT_VIDEO_FOLDER_NAME),
            video_per_folder=video_per_folder,
            distribution_mode=DISTRIBUTION_AUTO if self.distribution_var.get() == DISTRIBUTION_AUTO else DISTRIBUTION_SERIAL,
        )

    def option_dict_from_current_values(self) -> Dict[str, object]:
        options = self.current_options()
        return {
            "distribution_mode": options.distribution_mode,
            "folder_count": options.folder_count,
            "mode": "copy" if options.copy_mode else "move",
            "separate_video": options.separate_video,
            "photo_prefix": options.photo_prefix,
            "video_folder_name": options.video_folder_name,
            "video_per_folder": options.video_per_folder,
        }

    def apply_default_options_to_ui(self) -> None:
        defaults = normalize_default_settings(load_settings())
        self.folder_count_var.set(str(defaults.get("folder_count", 30)))
        self.mode_var.set(str(defaults.get("mode", "copy")))
        self.distribution_var.set(str(defaults.get("distribution_mode", DISTRIBUTION_SERIAL)))
        self.video_var.set(as_bool(defaults.get("separate_video", True), True))
        self.photo_prefix_var.set(str(defaults.get("photo_prefix", DEFAULT_PHOTO_PREFIX)))
        self.video_folder_var.set(str(defaults.get("video_folder_name", DEFAULT_VIDEO_FOLDER_NAME)))
        self.video_per_folder_var.set(str(defaults.get("video_per_folder", 1)))
        self.update_video_distribution_state()

    def save_current_options_as_defaults(self) -> None:
        try:
            option_data = self.option_dict_from_current_values()
            save_settings(option_data)
            self.status_var.set("기본값 저장 완료")
            self.show_result_dialog(
                "기본값 저장 완료",
                [
                    "현재 분류 옵션이 기본값으로 저장되었습니다.",
                    "다음 실행부터 저장된 값이 자동으로 표시됩니다.",
                ],
                "success",
            )
        except Exception as exc:
            messagebox.showerror("기본값 저장 실패", str(exc))

    def persist_settings(self) -> None:
        # v3.4 Default Options Save부터 기본값은 '기본값 저장' 버튼을 눌렀을 때만 변경합니다.
        return None

    def reset_workspace(self) -> None:
        self.selected_folders = []
        self.last_manifest_path = ""
        self.last_output_path = ""
        self.apply_default_options_to_ui()
        self.status_var.set("초기화 완료: 기본값을 불러왔습니다")
        self.summary_var.set("대상 0개")
        self.render_drop_box()

    def render_drop_box(self) -> None:
        if not self.selected_folders:
            self._set_drop_box_text(self._drop_placeholder())
            self.summary_var.set("대상 0개")
            return
        lines = ["선택된 현장 폴더", ""]
        for idx, folder in enumerate(self.selected_folders, start=1):
            lines.append(f"{idx:02d}. {folder}")
        lines.append("")
        lines.append("추가 폴더를 계속 드래그하면 이 목록에 바로 반영됩니다.")
        self._set_drop_box_text("\n".join(lines))
        self.summary_var.set(f"대상 {len(self.selected_folders)}개")

    def apply_sanitized_folders(self, folders: Iterable[str], show_message: bool = True) -> None:
        try:
            options = self.current_options()
            photo_prefix = options.photo_prefix
            video_folder_name = options.video_folder_name
        except Exception:
            photo_prefix = self.photo_prefix_var.get()
            video_folder_name = self.video_folder_var.get()
        result = sanitize_target_folders(list(self.selected_folders) + list(folders), photo_prefix, video_folder_name)
        self.selected_folders = list(result["folders"])
        self.render_drop_box()
        msg = f"대상 폴더 {len(self.selected_folders)}개"
        if result.get("skipped") or result.get("adjusted"):
            msg += f" / 보정 {result.get('adjusted')}개 / 제외 {result.get('skipped')}개"
        self.status_var.set(msg)
        unfinished = [os.path.basename(f) for f in self.selected_folders if find_unfinished_journals(f)]
        if unfinished:
            messagebox.showwarning(
                "중간에 끊긴 작업 발견",
                "아래 폴더에 이전 분류가 끝나지 않은 기록이 있습니다.\n'원상복구'를 눌러 폴더 안의 classification_journal_...jsonl 파일을 선택하면 되돌릴 수 있습니다.\n\n"
                + "\n".join(unfinished[:5]),
            )

    def sync_paths_from_drop_box(self, show_message: bool = False) -> None:
        # v3.1부터 드롭존은 직접 입력/붙여넣기 없이 폴더 드래그 전용으로 동작합니다.
        return None

    def on_drop_paths(self, event) -> str:
        paths = parse_dropped_paths(getattr(event, "data", ""))
        self.apply_sanitized_folders(paths)
        return "break"

    def show_result_dialog(self, title: str, lines: List[str], kind: str = "success") -> None:
        icon = "✓" if kind == "success" else "!"
        color = self.C["success"] if kind == "success" else self.C["danger"]
        try:
            dialog = tk.Toplevel(self.root)
            dialog.title(title)
            dialog.configure(bg=self.C["bg"])
            dialog.transient(self.root)
            dialog.grab_set()
            dialog.resizable(False, False)
            box = tk.Frame(dialog, bg=self.C["surface"], padx=26, pady=24, highlightbackground=self.C["border"], highlightthickness=1)
            box.pack(fill="both", expand=True, padx=18, pady=18)
            tk.Label(box, text=icon, bg=color, fg="#FFFFFF", width=3, height=1, font=("맑은 고딕", 18, "bold")).pack(anchor="center")
            tk.Label(box, text=title, bg=self.C["surface"], fg=self.C["text"], font=("맑은 고딕", 16, "bold")).pack(pady=(12, 10))
            tk.Label(box, text="\n".join(lines), bg=self.C["surface"], fg=self.C["muted"], justify="left", font=("맑은 고딕", 10)).pack(anchor="w")
            ok = tk.Button(box, text="확인", command=dialog.destroy, bg=self.C["primary"], fg="#FFFFFF", activebackground=self.C["primary_hover"], activeforeground="#FFFFFF", relief="flat", padx=28, pady=10, font=("맑은 고딕", 10, "bold"), cursor="hand2")
            ok.pack(fill="x", pady=(18, 0))
            dialog.update_idletasks()
            x = self.root.winfo_rootx() + (self.root.winfo_width() - dialog.winfo_width()) // 2
            y = self.root.winfo_rooty() + (self.root.winfo_height() - dialog.winfo_height()) // 2
            dialog.geometry(f"+{max(x, 0)}+{max(y, 0)}")
        except Exception:
            messagebox.showinfo(title, "\n".join(lines))

    def _ask_on_main(self, func):
        """작업 스레드에서 메인(UI) 스레드의 대화상자 결과를 기다립니다."""
        box: Dict[str, object] = {}
        event = threading.Event()

        def run():
            try:
                box["value"] = func()
            except Exception:
                box["value"] = None
            finally:
                event.set()

        self.root.after(0, run)
        event.wait()
        return box.get("value")

    def _confirm_auto_set_count(self, folder: str, analysis: "AutoSetAnalysis") -> Optional[int]:
        lines = [os.path.basename(folder), ""] + analysis.summary_lines()
        lines += ["", f"추천 세트 수: {analysis.recommended_set_count}개 (모든 세트가 모든 연사를 1장씩 가짐)",
                  "다른 숫자를 넣으면 부족한 칸은 비워 둡니다. 취소하면 이 폴더는 건너뜁니다."]
        return simpledialog.askinteger(
            "세트 수 확인",
            "\n".join(lines),
            parent=self.root,
            initialvalue=max(1, int(analysis.recommended_set_count or 1)),
            minvalue=1,
            maxvalue=999,
        )

    def run_classification(self) -> None:
        if self._running:
            messagebox.showinfo("분류 진행 중", "이미 분류가 진행 중입니다. 끝난 뒤 다시 실행하세요.")
            return
        self.sync_paths_from_drop_box(show_message=False)
        try:
            options = self.current_options()
            folders = list(self.selected_folders)
            if not folders:
                messagebox.showwarning("대상 없음", "분류할 폴더를 먼저 드래그하세요.")
                return
            self.persist_settings()
        except Exception as exc:
            messagebox.showerror("설정 오류", str(exc))
            return
        if not options.copy_mode and not self._move_confirmed:
            if not messagebox.askyesno(
                "이동 모드 확인",
                "처리 방식이 '이동'입니다.\n원본 사진·영상이 현장 폴더에서 사진_XX 폴더로 옮겨집니다(삭제는 아님).\n"
                "원상복구 기록이 남아 언제든 되돌릴 수 있습니다.\n\n이대로 진행할까요? (이번 실행 중에는 다시 묻지 않습니다)",
            ):
                return
            self._move_confirmed = True

        self.status_var.set("분류 준비 중")
        self._running = True

        def worker():
            results: List[ClassificationResult] = []
            batch_manifests: List[str] = []
            failed_count = 0
            cancelled_count = 0
            failure_samples: List[str] = []
            total = len(folders)
            for idx, folder in enumerate(folders, start=1):
                try:
                    folder_options = options
                    analysis = None
                    if options.distribution_mode == DISTRIBUTION_AUTO:
                        self.root.after(0, lambda i=idx, f=folder: self.status_var.set(f"사진 분석 중 {i}/{total}: {f}"))
                        analysis = analyze_auto_sets(folder)
                        if not analysis.bursts:
                            raise ValueError("연사 파일명(예: 20261203_124536_001.jpg) 사진이 없어 자동 추천을 쓸 수 없습니다. '번호 순환'을 선택하세요.")
                        chosen = self._ask_on_main(lambda f=folder, a=analysis: self._confirm_auto_set_count(f, a))
                        if not chosen:
                            cancelled_count += 1
                            continue
                        folder_options = ClassificationOptions(**{**asdict(options), "auto_set_count": int(chosen), "folder_count": int(chosen)})
                    self.root.after(0, lambda i=idx, f=folder: self.status_var.set(f"분류 중 {i}/{total}: {f}"))
                    result = classify_photo_video_files_engine(folder, folder_options, analysis)
                    result = mark_classification_result_completed(result)
                    results.append(result)
                    if result.manifest_path:
                        batch_manifests.append(result.manifest_path)
                except Exception as exc:
                    failed_count += 1
                    if len(failure_samples) < 5:
                        failure_samples.append(f"{os.path.basename(folder)}: {exc}")

            batch_manifest_path = ""
            try:
                if batch_manifests:
                    completed_folders = [r.source_folder for r in results] or folders
                    base = Path(completed_folders[0]) if len(completed_folders) == 1 else Path(os.path.commonpath(completed_folders))
                    if not base.is_dir():
                        base = base.parent
                    batch_manifest_path = str(base / f"{BATCH_MANIFEST_PREFIX}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
                    with open(batch_manifest_path, "w", encoding="utf-8") as f:
                        json.dump({
                            "version": MANIFEST_VERSION,
                            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "batch_manifests": batch_manifests,
                            "results": [r.as_dict() for r in results],
                        }, f, ensure_ascii=False, indent=2)
            except Exception:
                batch_manifest_path = batch_manifests[-1] if batch_manifests else ""

            def done():
                self._running = False
                self.last_manifest_path = batch_manifest_path or (batch_manifests[-1] if batch_manifests else "")
                self.last_output_path = results[-1].output_folder if results else ""
                if results:
                    self.selected_folders = [r.source_folder for r in results]
                    self.render_drop_box()
                photo_total = sum(r.photo_count for r in results)
                video_total = sum(r.video_count for r in results)
                error_total = sum(r.error_count for r in results) + failed_count
                no_serial_total = sum(r.no_serial_count for r in results)
                skip_total = sum(r.skip_count for r in results)
                folder_total = len(folders)
                self.status_var.set(f"분류 완료: 사진 {photo_total}개 / 영상 {video_total}개 / 오류 {error_total}개")
                lines = [
                    f"대상 폴더: {folder_total}개",
                    f"사진: {photo_total}개 · 영상: {video_total}개",
                    f"건너뜀: {skip_total + no_serial_total}개 · 오류: {error_total}개",
                ]
                for r in results:
                    if r.distribution_mode == DISTRIBUTION_AUTO:
                        name = os.path.basename(r.source_folder)
                        lines.append(f"[{name}] 세트 {r.set_count}개(추천 {r.recommended_set_count}) · 연사 {r.burst_count}회")
                        lines.append(f"   예비 폴더 {r.reserve_count}장 (흔들린 컷 {r.blur_excluded_count}장) · 빈 칸 {r.shortage_count}개")
                if cancelled_count:
                    lines.append(f"세트 수 확인에서 취소한 폴더: {cancelled_count}개 (변경 없음)")
                for sample in failure_samples:
                    lines.append(f"실패: {sample}")
                if results:
                    lines.append("폴더명: 분류완료 표시 적용")
                self.show_result_dialog("분류 완료", lines, "success" if error_total == 0 else "warning")
            self.root.after(0, done)

        def safe_worker():
            try:
                worker()
            except Exception as exc:
                def fail(e=exc):
                    self._running = False
                    messagebox.showerror("분류 실패", str(e))
                self.root.after(0, fail)

        threading.Thread(target=safe_worker, daemon=True).start()

    def format_result(self, result: ClassificationResult) -> str:
        lines = [
            "",
            f"[완료] {result.source_folder}",
            f"- 사진: {result.photo_count}개",
            f"- 영상: {result.video_count}개",
            f"- 번호 없는 사진: {result.no_serial_count}개",
            f"- 기타/건너뜀: {result.skip_count}개",
            f"- 오류: {result.error_count}개",
        ]
        if result.manifest_path:
            lines.append(f"- 복구기록: {result.manifest_path}")
        if result.error_samples:
            lines.append("- 오류 예시:")
            lines.extend([f"  · {x}" for x in result.error_samples])
        return "\n".join(lines) + "\n"

    def run_restore(self) -> None:
        manifest = self.last_manifest_path or filedialog.askopenfilename(
            title="복구 기록 선택 (manifest .json 또는 중단된 작업 기록 .jsonl)",
            filetypes=[("복구 기록", "*.json *.jsonl"), ("All files", "*.*")],
        )
        if not manifest:
            return
        if not messagebox.askyesno(
            "원상복구 확인",
            f"아래 기록 기준으로 분류 결과를 원상복구할까요?\n\n{os.path.basename(manifest)}\n\n"
            "분류 후 수정한 결과 파일, 원본이 없는 복사본, 현장 폴더 밖 경로는 지우지 않고 보존합니다.",
        ):
            return
        try:
            result = restore_photo_video_classification_engine(manifest)
            self.status_var.set("원상복구 완료")
            self.last_manifest_path = ""
            self.render_drop_box()
            self.show_result_dialog(
                "원상복구 완료",
                [
                    f"삭제: {result.get('deleted_count', 0)}개",
                    f"이동복구: {result.get('restored_count', 0)}개",
                    f"분류완료 표시 삭제: {result.get('unmarked_count', 0)}개",
                    f"보존(지우지 않음): {result.get('protected_count', 0)}개",
                    f"누락: {result.get('missing_count', 0)}개 · 오류: {result.get('error_count', 0)}개",
                ] + [f"  · {x}" for x in (result.get("protected_samples") or [])[:5]],
                "success" if int(result.get('error_count', 0) or 0) == 0 else "warning",
            )
        except Exception as exc:
            messagebox.showerror("복구 실패", str(exc))

def create_root() -> tk.Tk:
    if DND_AVAILABLE and TkinterDnD is not None:
        return TkinterDnD.Tk()
    return tk.Tk()


def main() -> None:
    root = create_root()
    PhotoVideoClassifierApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
