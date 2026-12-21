# -*- coding: utf-8 -*-
"""
사진/영상 자동 분류기 Standalone v3.9 Smart Split

v3.9 변경 사항 (복사/이동·작업 기록·원상복구 등 안전 기능은 그대로)
32) '연사 자동 추천'을 따로 두지 않고 '번호 순환'에 합침 (화면의 방식 선택 카드 제거)
   - 사진 폴더 개수(N)는 사용자가 정함. 앵글(연사 1회)마다 흔들린 컷을 빼고 폴더 1..N에 1장씩 돌아가며 배정
   - 흔들린 컷 빼고 남은 장수가 N보다 적은 앵글은 앞 폴더부터 남은 장수만큼만 배정(뒤 폴더는 그 앵글 없음)
   - 흔들린 컷·남는 컷은 '00. 예비(제외컷)'에 보관(삭제 안 함)
   - 연사 파일명이 아닌 사진: 번호가 있으면 예전 번호 순환, 촬영시각 파일명(YYYYMMDD_HHMMSS) 단일 사진은 시간순으로 돌아가며 배정
33) 영상: 작업 전 / 작업 후 자동 구분 후 폴더마다 작업 전 1개 + 작업 후 1개
   - 영상 내용으로는 신뢰할 수 있게 구분할 수 없어 촬영 시각으로 구분
     (파일명 시각 → 영상 내부 생성 시각(mp4/mov) → 파일 수정 시각 순으로 읽음)
   - 영상 사이에 큰 시간 간격(30분 이상, 현장 전체 시간의 25% 이상)이 있으면 그 앞=작업 전, 뒤=작업 후
   - 간격이 없으면 사진까지 포함한 현장 시간의 앞쪽 절반=작업 전, 뒤쪽 절반=작업 후
   - 폴더 수보다 많은 영상은 '00. 예비(제외컷)'에 보관
   - '폴더 당 영상 수' 설정 삭제

v3.8 추가 사항 (v3.7 엔진·안전 기능은 그대로)
31) 화면을 '1 폴더 넣기 → 2 나누는 방식 → 3 시작' 단계 안내형으로 교체
   - 폴더 선택 버튼 추가(드래그 앤 드롭이 안 될 때 대안), 폴더별 사진/영상/연사 수 미리보기, 폴더 개별 제거
   - 자주 안 바꾸는 설정(복사/이동, 영상, 폴더 이름, 폴더 수)은 '세부 설정'에 접어 둠
   - 진행률 막대와 결과 요약을 창 안에 표시, 오류가 있을 때만 팝업, 폴더 1개 성공 시 결과 폴더 자동 열기

v3.7 기록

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
import queue
import statistics
import struct
import threading
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta, timezone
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
APP_VERSION = "v3.9"
APP_FOOTER_VERSION = "Version 3.9"
MANIFEST_VERSION = "standalone_v3.9_smart_split"

DISTRIBUTION_SERIAL = "serial"   # 기존 v3.6: 파일명 마지막 숫자 순환
DISTRIBUTION_AUTO = "auto"       # v3.7: 연사 인식 + 흔들린 컷 제외 + 세트 수 자동 추천
DISTRIBUTION_SMART = "smart"     # v3.9: 번호 순환 + 흔들린 컷 제외 + 앵글별 1장 + 영상 작업 전/후
VIDEO_BEFORE = "before"
VIDEO_AFTER = "after"
VIDEO_UNKNOWN = "unknown"
VIDEO_GROUP_LABEL = {VIDEO_BEFORE: "작업 전", VIDEO_AFTER: "작업 후", VIDEO_UNKNOWN: "구분 안 됨"}
VIDEO_SPLIT_GAP_MINUTES = 30     # 영상 사이 간격이 이 값 이상이고
VIDEO_SPLIT_GAP_SHARE = 0.25     # 현장 전체 촬영 시간의 이 비율 이상이면 작업 전/후 경계로 봄
TIMESTAMP_NAME_RE = re.compile(r"^(?:VID_|IMG_|PXL_)?(\d{8})_(\d{6})")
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
    # video_per_folder: v3.9 '번호 순환(smart)'에서는 쓰지 않음(작업 전 1 + 작업 후 1 고정). 예전 방식 호환용으로만 남김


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
    full_set_count: int = 0          # 모든 앵글이 1장씩 다 들어간 폴더 수(1번부터)
    video_before_count: int = 0
    video_after_count: int = 0
    video_unknown_count: int = 0
    video_reserve_count: int = 0
    video_split_reason: str = ""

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
    if distribution_mode not in {DISTRIBUTION_SERIAL, DISTRIBUTION_AUTO, DISTRIBUTION_SMART}:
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


def time_from_name(filename: str) -> Optional[datetime]:
    """파일명 앞쪽 YYYYMMDD_HHMMSS(갤럭시 등)를 촬영 시각으로 읽습니다."""
    name = os.path.splitext(os.path.basename(str(filename or "")))[0]
    match = TIMESTAMP_NAME_RE.match(name)
    if not match:
        return None
    try:
        return datetime.strptime(match.group(1) + match.group(2), "%Y%m%d%H%M%S")
    except ValueError:
        return None


def mp4_creation_time(path: str) -> Optional[datetime]:
    """mp4/mov 안의 mvhd 생성 시각(UTC)을 PC 현지 시각으로 읽습니다. 영상 본문은 읽지 않고 상자 머리만 건너뜁니다."""
    try:
        with open(path, "rb") as fh:
            total = os.fstat(fh.fileno()).st_size

            def find(start: int, end: int, want: bytes):
                pos = start
                while pos + 8 <= end:
                    fh.seek(pos)
                    head = fh.read(8)
                    if len(head) < 8:
                        return None
                    size, kind = struct.unpack(">I4s", head)
                    header = 8
                    if size == 1:
                        size = struct.unpack(">Q", fh.read(8))[0]
                        header = 16
                    elif size == 0:
                        size = end - pos
                    if size < header:
                        return None
                    if kind == want:
                        return pos + header, pos + size
                    pos += size
                return None

            moov = find(0, total, b"moov")
            mvhd = find(moov[0], moov[1], b"mvhd") if moov else None
            if not mvhd:
                return None
            fh.seek(mvhd[0])
            version = fh.read(4)[0]
            raw = fh.read(8 if version == 1 else 4)
            seconds = struct.unpack(">Q" if version == 1 else ">I", raw)[0]
        if seconds <= 0:
            return None
        utc = datetime(1904, 1, 1, tzinfo=timezone.utc) + timedelta(seconds=seconds)
        if utc.year < 2000:
            return None
        return utc.astimezone().replace(tzinfo=None)
    except Exception:
        return None


def media_time(path: str) -> Tuple[Optional[datetime], str]:
    """촬영 시각과 근거: 파일명 → 영상 내부 시각 → 파일 수정 시각."""
    found = time_from_name(path)
    if found is not None:
        return found, "파일명"
    if os.path.splitext(path)[1].lower() in {".mp4", ".mov", ".m4v", ".3gp"}:
        found = mp4_creation_time(path)
        if found is not None:
            return found, "영상 내부 시각"
    try:
        return datetime.fromtimestamp(os.path.getmtime(path)), "파일 수정 시각"
    except Exception:
        return None, ""


def split_videos_before_after(videos: List[Tuple[str, str, datetime]], photo_times: Iterable[datetime]) -> Dict[str, object]:
    """영상을 촬영 시각으로 작업 전/후로 나눕니다. videos=(파일명, 경로, 시각). 파일은 건드리지 않습니다."""
    items = sorted(videos, key=lambda v: (v[2], str(v[0]).lower()))
    out: Dict[str, object] = {VIDEO_BEFORE: [], VIDEO_AFTER: [], VIDEO_UNKNOWN: [], "method": "none", "reason": ""}
    if not items:
        return out
    timeline = [t for t in photo_times if t is not None] + [v[2] for v in items]
    start, end = min(timeline), max(timeline)
    span = end - start
    min_gap = max(timedelta(minutes=VIDEO_SPLIT_GAP_MINUTES), span * VIDEO_SPLIT_GAP_SHARE)
    fmt = lambda t: t.strftime("%H:%M")  # noqa: E731
    if len(items) >= 2:
        gap, idx = max((items[i + 1][2] - items[i][2], i) for i in range(len(items) - 1))
        if gap >= min_gap:
            out[VIDEO_BEFORE] = items[: idx + 1]
            out[VIDEO_AFTER] = items[idx + 1:]
            out["method"] = "gap"
            out["reason"] = (f"{fmt(items[idx][2])}까지 = 작업 전, {fmt(items[idx + 1][2])}부터 = 작업 후 "
                             f"(영상 사이 {int(gap.total_seconds() // 60)}분 간격)")
            return out
    if span < timedelta(minutes=VIDEO_SPLIT_GAP_MINUTES):
        out[VIDEO_UNKNOWN] = items
        out["method"] = "unknown"
        out["reason"] = "현장 전체 촬영 시간이 짧아 작업 전/후를 구분하지 못함 → 시간 순서대로 1개씩"
        return out
    first, last = items[0][2], items[-1][2]
    center = first + (last - first) / 2
    middle = start + span / 2
    group = VIDEO_AFTER if center >= middle else VIDEO_BEFORE
    out[group] = items
    out["method"] = "timeline"
    when = fmt(first) if fmt(first) == fmt(last) else f"{fmt(first)}~{fmt(last)}"
    out["reason"] = (f"영상이 모두 {when} 촬영 · 현장 {fmt(start)}~{fmt(end)} 중 "
                     f"{'뒤쪽' if group == VIDEO_AFTER else '앞쪽'} → 모두 {VIDEO_GROUP_LABEL[group]}")
    return out


def analysis_matches(analysis: Optional["AutoSetAnalysis"], source_folder: str, photo_names: Iterable[str]) -> bool:
    """미리 해 둔 분석이 지금 폴더 내용과 같은지(파일이 바뀌었으면 다시 분석)."""
    if analysis is None:
        return False
    if os.path.normcase(os.path.normpath(analysis.source_folder)) != os.path.normcase(os.path.normpath(source_folder)):
        return False
    known = {str(f["filename"]) for frames in analysis.bursts.values() for f in frames} | {n for n, _p in analysis.non_burst}
    return known == set(photo_names)


def build_smart_plan(analysis: "AutoSetAnalysis", folder_count: int) -> Dict[str, object]:
    """v3.9 번호 순환: 앵글(연사)마다 흔들린 컷을 빼고 폴더 1..N에 1장씩, 모자라면 앞 폴더부터 있는 만큼만."""
    folder_count = int(folder_count)
    if folder_count < 1:
        raise ValueError("사진 폴더 개수는 1 이상이어야 합니다.")
    plan = build_auto_set_plan(analysis, folder_count) if analysis.bursts else {
        "entries": [], "shortage": 0, "blur_excluded": 0, "set_count": folder_count}
    entries = [e for e in plan["entries"] if e.get("reason") != "not_burst"]  # type: ignore[union-attr]
    singles: List[Tuple[datetime, str, str]] = []
    no_serial: List[str] = []
    for filename, path in analysis.non_burst:
        shot = time_from_name(filename)
        if shot is not None:
            singles.append((shot, filename, path))
            continue
        serial = extract_serial_number(filename)
        if serial is None:
            no_serial.append(filename)
            continue
        entries.append({"filename": filename, "path": path, "set": ((serial - 1) % folder_count) + 1, "reason": "serial", "burst": ""})
    singles.sort(key=lambda s: (s[0], s[1].lower()))
    for i, (_shot, filename, path) in enumerate(singles):
        entries.append({"filename": filename, "path": path, "set": (i % folder_count) + 1, "reason": "single", "burst": ""})
    usable_lengths = [len(analysis.usable(k)) for k in analysis.bursts]
    plan["entries"] = entries
    plan["no_serial"] = no_serial
    plan["full_set_count"] = min([folder_count] + usable_lengths)
    return plan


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


def quick_folder_summary(folder: str) -> Dict[str, object]:
    """화면 미리보기용: 사진/영상 수, 연사 횟수, 번호 있는 사진 수, 끊긴 작업 기록 여부. 파일 내용은 읽지 않습니다."""
    photos = videos = numbered = size = 0
    bursts = set()
    try:
        for name in os.listdir(folder):
            path = os.path.join(folder, name)
            if not os.path.isfile(path):
                continue
            ext = os.path.splitext(name)[1].lower()
            if ext in PHOTO_EXTS:
                photos += 1
                if extract_serial_number(name) is not None:
                    numbered += 1
                parsed = parse_burst_name(name)
                if parsed:
                    bursts.add(parsed[0])
            elif ext in VIDEO_EXTS:
                videos += 1
            else:
                continue
            try:
                size += os.path.getsize(path)
            except Exception:
                pass
    except Exception:
        pass
    return {"photos": photos, "videos": videos, "bursts": len(bursts), "numbered": numbered,
            "size_mb": round(size / 1_000_000), "unfinished": bool(find_unfinished_journals(folder)),
            "completed": has_completed_marker(folder)}


def classify_photo_video_files_engine(
    source_folder: str,
    options: ClassificationOptions,
    auto_analysis: Optional[AutoSetAnalysis] = None,
    progress: Optional[Callable[[int, int], None]] = None,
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
    progress_state = {"done": 0, "total": 0}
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
        progress_state["done"] += 1
        if progress is not None:
            try:
                progress(progress_state["done"], progress_state["total"])
            except Exception:
                pass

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
    smart = distribution_mode == DISTRIBUTION_SMART
    if smart:
        # 계획을 먼저 완성한 뒤에만 파일을 옮깁니다. 계획 단계에서 실패하면 파일은 그대로입니다.
        if not analysis_matches(auto_analysis, source_folder, [f for f, _p, _e in photo_files]):
            auto_analysis = analyze_auto_sets(source_folder, [(f, p) for f, p, _ in photo_files])
        auto_plan = build_smart_plan(auto_analysis, folder_count)
        result.distribution_mode = DISTRIBUTION_SMART
        result.set_count = folder_count
        result.recommended_set_count = int(auto_analysis.recommended_set_count)
        result.burst_count = len(auto_analysis.bursts)
        result.shortage_count = int(auto_plan["shortage"])
        result.blur_excluded_count = int(auto_plan["blur_excluded"])
        result.full_set_count = int(auto_plan["full_set_count"])
        result.no_serial_count += len(auto_plan["no_serial"])  # type: ignore[arg-type]
        auto_summary = {
            "set_count": folder_count,
            "recommended_set_count": int(auto_analysis.recommended_set_count),
            "full_set_count": result.full_set_count,
            "blur_ratio": auto_analysis.blur_ratio,
            "reserve_folder_name": reserve_folder_name,
            "shortage_slots": int(auto_plan["shortage"]),
            "bursts": [
                {"burst": key, "frames": len(frames), "usable": len(auto_analysis.usable(key))}
                for key, frames in auto_analysis.bursts.items()
            ],
        }
    elif distribution_mode == DISTRIBUTION_AUTO:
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
        photo_total = len(auto_plan["entries"])  # type: ignore[arg-type]
    else:
        photo_total = sum(1 for f, _p, _e in photo_files if extract_serial_number(f) is not None)
    progress_state["total"] = photo_total + len(video_files)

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
    video_plan: Dict[str, Tuple[Optional[int], str]] = {}
    if smart:
        photo_times = [media_time(p)[0] for _f, p, _e in photo_files]
        timed = []
        for filename, file_path, _ext in video_files:
            shot, _source = media_time(file_path)
            timed.append((filename, file_path, shot or datetime.fromtimestamp(0)))
        split = split_videos_before_after(timed, [t for t in photo_times if t is not None])
        result.video_split_reason = str(split["reason"])
        for group in (VIDEO_BEFORE, VIDEO_AFTER, VIDEO_UNKNOWN):
            for i, (filename, _path, _shot) in enumerate(split[group]):  # type: ignore[arg-type]
                video_plan[filename] = ((i + 1) if i < folder_count else None, group)
        auto_summary["videos"] = {
            "method": split["method"], "reason": split["reason"],
            "groups": {g: [v[0] for v in split[g]] for g in (VIDEO_BEFORE, VIDEO_AFTER, VIDEO_UNKNOWN)},  # type: ignore[union-attr]
        }

    placed_video_index = 0
    for filename, file_path, _ext in video_files:
        if smart:
            try:
                set_no, group = video_plan.get(filename, (None, VIDEO_UNKNOWN))
                if options.separate_video:
                    target_folder = video_folder
                elif set_no:
                    target_folder = os.path.join(output_folder, f"{photo_prefix}{int(set_no):02d}")
                else:
                    target_folder = os.path.join(output_folder, reserve_folder_name)
                ensure_dir(target_folder)
                if set_no and not options.separate_video and not result.first_photo_set:
                    result.first_photo_set = target_folder
                target_path = get_unique_path(os.path.join(target_folder, filename))
                place(file_path, target_path, "video", {"video_group": group, "set": int(set_no or 0)})
                result.video_count += 1
                if group == VIDEO_BEFORE:
                    result.video_before_count += 1
                elif group == VIDEO_AFTER:
                    result.video_after_count += 1
                else:
                    result.video_unknown_count += 1
                if not set_no and not options.separate_video:
                    result.video_reserve_count += 1
            except Exception as exc:
                result.error_count += 1
                if len(result.error_samples or []) < 10:
                    result.error_samples.append(f"{filename}: {exc}")
            continue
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
            "video_rule": "smart_before_after" if smart else "per_folder_count",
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
            disabledbackground=colors.get("disabled_bg", "#EEF4FF"),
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


class RoundedBox(tk.Canvas):
    """내용 높이에 맞춰 자동으로 늘어나는 둥근 카드(실선 또는 점선). 고정 높이 때문에 잘리는 문제를 막습니다."""

    def __init__(self, parent, fill: str, border: str, radius: int = 16, padding: int = 16,
                 border_width: int = 1, dash: Optional[Tuple[int, int]] = None):
        super().__init__(parent, bg=parent.cget("bg"), highlightthickness=0, bd=0, height=2 * padding + 10)
        self.fill = fill
        self.border = border
        self.radius = radius
        self.padding = padding
        self.border_width = border_width
        self.dash = dash
        self.inner = tk.Frame(self, bg=fill)
        self._win = self.create_window(padding, padding, window=self.inner, anchor="nw")
        self.bind("<Configure>", self._on_canvas, add="+")
        self.inner.bind("<Configure>", self._on_inner, add="+")

    def _on_canvas(self, event=None):
        width = event.width if event is not None else self.winfo_width()
        self.itemconfigure(self._win, width=max(1, width - 2 * self.padding))
        self._redraw()

    def _on_inner(self, _event=None):
        height = self.inner.winfo_reqheight() + 2 * self.padding
        if int(float(self.cget("height"))) != height:
            self.configure(height=height)
        self._redraw()

    def _redraw(self):
        self.delete("shape")
        w = max(4, self.winfo_width())
        h = max(4, int(float(self.cget("height"))))
        r = min(self.radius, h // 2, w // 2)
        x1, y1, x2, y2 = 1, 1, w - 2, h - 2
        if self.dash:
            self.create_rectangle(x1 + r, y1, x2 - r, y2, fill=self.fill, outline="", tags="shape")
            self.create_rectangle(x1, y1 + r, x2, y2 - r, fill=self.fill, outline="", tags="shape")
            for (ax, ay, start) in ((x1, y1, 90), (x2 - 2 * r, y1, 0), (x2 - 2 * r, y2 - 2 * r, 270), (x1, y2 - 2 * r, 180)):
                self.create_arc(ax, ay, ax + 2 * r, ay + 2 * r, start=start, extent=90, style="pieslice", fill=self.fill, outline="", tags="shape")
                self.create_arc(ax, ay, ax + 2 * r, ay + 2 * r, start=start, extent=90, style="arc", outline=self.border, width=self.border_width, tags="shape")
            for coords in ((x1 + r, y1, x2 - r, y1), (x1 + r, y2, x2 - r, y2), (x1, y1 + r, x1, y2 - r), (x2, y1 + r, x2, y2 - r)):
                self.create_line(*coords, fill=self.border, width=self.border_width, dash=self.dash, tags="shape")
        else:
            pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
                   x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
            self.create_polygon(pts, smooth=True, splinesteps=16, fill=self.fill, outline=self.border,
                                width=self.border_width, tags="shape")
        self.tag_lower("shape")

    def set_colors(self, fill: Optional[str] = None, border: Optional[str] = None) -> None:
        if fill:
            self.fill = fill
            self._recolor(self.inner, fill)
        if border:
            self.border = border
        self._redraw()

    def _recolor(self, widget, color: str) -> None:
        try:
            widget.configure(bg=color)
        except Exception:
            pass
        for child in widget.winfo_children():
            if getattr(child, "keep_bg", False):
                continue
            if isinstance(child, (tk.Frame, tk.Label)):
                self._recolor(child, color)


class StepBadge(tk.Canvas):
    """단계 번호 원. done=초록 체크, active=주황 숫자, wait=회색 숫자."""

    COLORS = {"done": ("#10B981", "#FFFFFF"), "active": ("#F59E0B", "#FFFFFF"), "wait": ("#E7E5E4", "#78716C")}

    def __init__(self, parent, number: int):
        super().__init__(parent, width=42, height=42, bg=parent.cget("bg"), highlightthickness=0, bd=0)
        self.number = number
        self.set_state("wait")

    def set_state(self, state: str) -> None:
        self.state = state
        fill, fg = self.COLORS.get(state, self.COLORS["wait"])
        self.delete("all")
        self.create_oval(2, 2, 40, 40, fill=fill, outline="")
        self.create_text(21, 21, text="✓" if state == "done" else str(self.number), fill=fg, font=("맑은 고딕", 14, "bold"))


class ChoiceCard(tk.Canvas):
    """큰 선택 카드(제목 + 배지 + 설명 2줄). variable 값이 value와 같으면 선택 상태."""

    def __init__(self, parent, variable, value, title: str, badge: str, colors: Dict[str, str], height: int = 82):
        super().__init__(parent, height=height, bg=parent.cget("bg"), highlightthickness=0, bd=0, cursor="hand2")
        self.variable = variable
        self.value = value
        self.title = title
        self.badge = badge
        self.desc = ""
        self.C = colors
        self._hover = False
        self.bind("<Button-1>", lambda _e: self.variable.set(self.value), add="+")
        self.bind("<Enter>", lambda _e: self._set_hover(True), add="+")
        self.bind("<Leave>", lambda _e: self._set_hover(False), add="+")
        self.bind("<Configure>", lambda _e: self._draw(), add="+")
        try:
            self.variable.trace_add("write", lambda *_: self._draw())
        except Exception:
            pass

    def set_desc(self, text: str) -> None:
        self.desc = text
        self._draw()

    def _set_hover(self, flag: bool) -> None:
        self._hover = flag
        self._draw()

    def _draw(self) -> None:
        self.delete("all")
        w, h = max(10, self.winfo_width()), max(10, self.winfo_height())
        on = str(self.variable.get()) == str(self.value)
        fill = self.C["amber_pale"] if on else (self.C["hover"] if self._hover else self.C["surface"])
        border = self.C["amber"] if on else self.C["line"]
        r = 14
        pts = [2 + r, 2, w - 3 - r, 2, w - 3, 2, w - 3, 2 + r, w - 3, h - 3 - r, w - 3, h - 3, w - 3 - r, h - 3,
               2 + r, h - 3, 2, h - 3, 2, h - 3 - r, 2, 2 + r, 2, 2]
        self.create_polygon(pts, smooth=True, splinesteps=16, fill=fill, outline=border, width=2 if on else 1)
        title_id = self.create_text(16, 20, text=self.title, anchor="w", fill=self.C["text"], font=("맑은 고딕", 11, "bold"))
        if self.badge:
            x2 = self.bbox(title_id)[2] + 8
            badge_id = self.create_text(x2 + 9, 20, text=self.badge, anchor="w", fill="#FFFFFF", font=("맑은 고딕", 8, "bold"))
            bx1, by1, bx2, by2 = self.bbox(badge_id)
            self.create_rectangle(bx1 - 7, by1 - 2, bx2 + 7, by2 + 2, fill=self.C["amber"], outline="")
            self.tag_raise(badge_id)
        self.create_text(16, 33, text=self.desc, anchor="nw", fill=self.C["muted"], font=("맑은 고딕", 9), width=max(80, w - 30))


class PillButton(tk.Canvas):
    """점선/실선 알약 버튼."""

    def __init__(self, parent, text: str, command, colors: Dict[str, str], dashed: bool = True, height: int = 40):
        super().__init__(parent, height=height, bg=parent.cget("bg"), highlightthickness=0, bd=0, cursor="hand2")
        self.text = text
        self.command = command
        self.C = colors
        self.dashed = dashed
        self._hover = False
        self.bind("<Button-1>", lambda _e: self.command() if callable(self.command) else None, add="+")
        self.bind("<Enter>", lambda _e: self._set(True), add="+")
        self.bind("<Leave>", lambda _e: self._set(False), add="+")
        self.bind("<Configure>", lambda _e: self._draw(), add="+")

    def _set(self, flag: bool) -> None:
        self._hover = flag
        self._draw()

    def _draw(self) -> None:
        self.delete("all")
        w, h = max(10, self.winfo_width()), max(10, self.winfo_height())
        r = (h - 4) // 2
        fill = self.C["amber_pale"] if self._hover else self.C["surface"]
        self.create_oval(2, 2, 2 + 2 * r, 2 + 2 * r, fill=fill, outline="")
        self.create_oval(w - 3 - 2 * r, 2, w - 3, 2 + 2 * r, fill=fill, outline="")
        self.create_rectangle(2 + r, 2, w - 3 - r, 2 + 2 * r, fill=fill, outline="")
        dash = (5, 4) if self.dashed else None
        color = self.C["dash"]
        self.create_arc(2, 2, 2 + 2 * r, 2 + 2 * r, start=90, extent=180, style="arc", outline=color, width=1.5, dash=dash)
        self.create_arc(w - 3 - 2 * r, 2, w - 3, 2 + 2 * r, start=270, extent=180, style="arc", outline=color, width=1.5, dash=dash)
        self.create_line(2 + r, 2, w - 3 - r, 2, fill=color, width=1.5, dash=dash)
        self.create_line(2 + r, 2 + 2 * r, w - 3 - r, 2 + 2 * r, fill=color, width=1.5, dash=dash)
        self.create_text(w / 2, h / 2, text=self.text, fill=self.C["brown"], font=("맑은 고딕", 10, "bold"))


class BigStartButton(tk.Canvas):
    """3단계의 큰 시작 버튼(제목 + 무엇이 만들어지는지 한 줄 설명)."""

    def __init__(self, parent, command, colors: Dict[str, str]):
        super().__init__(parent, height=70, bg=parent.cget("bg"), highlightthickness=0, bd=0, cursor="hand2")
        self.command = command
        self.C = colors
        self.title = ""
        self.subtitle = ""
        self.enabled = True
        self._hover = False
        self.bind("<Button-1>", self._click, add="+")
        self.bind("<Enter>", lambda _e: self._set(True), add="+")
        self.bind("<Leave>", lambda _e: self._set(False), add="+")
        self.bind("<Configure>", lambda _e: self._draw(), add="+")

    def set_text(self, title: str, subtitle: str, enabled: bool = True) -> None:
        self.title, self.subtitle, self.enabled = title, subtitle, enabled
        self.configure(cursor="hand2" if enabled else "arrow")
        self._draw()

    def _set(self, flag: bool) -> None:
        self._hover = flag
        self._draw()

    def _click(self, _event=None) -> None:
        if self.enabled and callable(self.command):
            self.command()

    def _draw(self) -> None:
        self.delete("all")
        w, h = max(10, self.winfo_width()), max(10, self.winfo_height())
        if not self.enabled:
            fill, fg, sub = "#D6D3D1", "#FFFFFF", "#F5F5F4"
        else:
            fill = self.C["dark_hover"] if self._hover else self.C["dark"]
            fg, sub = "#FFFFFF", "#D1D5DB"
        r = 16
        pts = [1 + r, 1, w - 2 - r, 1, w - 2, 1, w - 2, 1 + r, w - 2, h - 2 - r, w - 2, h - 2, w - 2 - r, h - 2,
               1 + r, h - 2, 1, h - 2, 1, h - 2 - r, 1, 1 + r, 1, 1]
        self.create_polygon(pts, smooth=True, splinesteps=16, fill=fill, outline="")
        self.create_text(w / 2, h / 2 - 10, text=self.title, fill=fg, font=("맑은 고딕", 14, "bold"))
        self.create_text(w / 2, h / 2 + 15, text=self.subtitle, fill=sub, font=("맑은 고딕", 9))


class ProgressBar(tk.Canvas):
    def __init__(self, parent, colors: Dict[str, str]):
        super().__init__(parent, height=12, bg=parent.cget("bg"), highlightthickness=0, bd=0)
        self.C = colors
        self.fraction = 0.0
        self.bind("<Configure>", lambda _e: self._draw(), add="+")

    def set(self, fraction: float) -> None:
        self.fraction = max(0.0, min(1.0, float(fraction)))
        self._draw()

    def _draw(self) -> None:
        self.delete("all")
        w, h = max(10, self.winfo_width()), max(6, self.winfo_height())
        self.create_line(h / 2, h / 2, w - h / 2, h / 2, fill=self.C["track"], width=h - 2, capstyle="round")
        if self.fraction > 0:
            x = h / 2 + (w - h) * self.fraction
            self.create_line(h / 2, h / 2, max(h / 2 + 1, x), h / 2, fill=self.C["amber"], width=h - 2, capstyle="round")


class PhotoVideoClassifierApp:
    """v3.9 단계 안내형 화면: 1 폴더 넣기 → 2 몇 개 폴더로 → 3 시작."""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title(WINDOW_TITLE)
        screen_h = max(700, int(self.root.winfo_screenheight()))
        start_h = min(960, screen_h - 90)
        start_x = max(0, (int(self.root.winfo_screenwidth()) - 820) // 2)
        self.root.geometry(f"820x{start_h}+{start_x}+10")
        self.root.minsize(700, 620)
        self.selected_folders: List[str] = []
        self.folder_info: Dict[str, Dict[str, object]] = {}
        self.last_manifest_path = ""
        self.last_output_path = ""
        self._scrollbar_visible = False
        self._running = False
        self._move_confirmed = False
        self._details_open = False
        self.analysis: Dict[str, AutoSetAnalysis] = {}
        self.video_preview: Dict[str, Dict[str, object]] = {}
        self._analyzing: set = set()
        self._analysis_queue: "queue.Queue" = queue.Queue()
        self._analysis_polling = False

        settings = normalize_default_settings(load_settings())
        self.folder_count_var = tk.StringVar(value=str(settings.get("folder_count", 30)))
        self.mode_var = tk.StringVar(value=str(settings.get("mode", "copy")))
        # v3.9: 배분 방식은 하나(번호 순환 + 흔들린 컷 제외 + 앵글별 1장)로 고정
        self.distribution_var = tk.StringVar(value=DISTRIBUTION_SMART)
        self.video_var = tk.BooleanVar(value=as_bool(settings.get("separate_video", True), True))
        self.video_per_folder_var = tk.StringVar(value=str(settings.get("video_per_folder", 1)))
        self.photo_prefix_var = tk.StringVar(value=str(settings.get("photo_prefix", DEFAULT_PHOTO_PREFIX)))
        self.video_folder_var = tk.StringVar(value=str(settings.get("video_folder_name", DEFAULT_VIDEO_FOLDER_NAME)))
        self.status_var = tk.StringVar(value="")
        self.summary_var = tk.StringVar(value="대상 0개")

        self._build_design_tokens()
        self._build_ui()
        for var in (self.mode_var, self.video_var, self.folder_count_var):
            var.trace_add("write", lambda *_: self.refresh_view())
        self.update_video_distribution_state()
        self.refresh_view()

    # ------------------------------------------------------------------ 디자인
    def _build_design_tokens(self) -> None:
        self.C = {
            "bg": "#FFFDF8", "surface": "#FFFFFF", "line": "#F1E6CF", "hover": "#FFFAF0",
            "amber": "#F59E0B", "amber_pale": "#FFFBEB", "brown": "#8A7350", "brown_dark": "#92400E",
            "text": "#1C1917", "muted": "#78716C", "muted2": "#A8A29E", "dash": "#E7D7B5",
            "dark": "#1F2937", "dark_hover": "#111827", "green": "#10B981", "green_pale": "#F0FDF4",
            "green_line": "#BBF7D0", "green_text": "#15803D", "red": "#DC2626", "red_pale": "#FEF2F2",
            "red_line": "#FECACA", "track": "#F5F0E6", "badge_bg": "#1F2937", "badge_fg": "#FDE68A",
            # 기존 위젯(RoundedEntry/RoundedChoice/Tooltip) 호환 키
            "surface_soft": "#FFFDF8", "border": "#E7E5E4", "primary": "#F59E0B", "primary_pale": "#FFFFFF",
            "primary_hover": "#D97706", "primary_soft": "#FEF3C7", "muted_entry": "#A8A29E", "disabled_bg": "#F5F5F4",
        }
        self.C["muted2"] = "#A8A29E"
        self.F = {
            "hero": ("맑은 고딕", 19, "bold"), "h": ("맑은 고딕", 12, "bold"), "body": ("맑은 고딕", 9),
            "bold": ("맑은 고딕", 10, "bold"), "small": ("맑은 고딕", 8), "label": ("맑은 고딕", 9, "bold"),
        }

    def _add_tooltip(self, widget, text: str):
        try:
            Tooltip(widget, text)
        except Exception:
            pass
        return widget

    def _label(self, parent, text="", font=None, fg=None, **kw):
        return tk.Label(parent, text=text, bg=parent.cget("bg"), fg=fg or self.C["text"], font=font or self.F["body"],
                        anchor="w", justify="left", **kw)

    # ------------------------------------------------------------------ 레이아웃
    def _build_ui(self) -> None:
        self.root.configure(bg=self.C["bg"])
        container = tk.Frame(self.root, bg=self.C["bg"])
        container.pack(fill="both", expand=True)
        container.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)
        self.canvas = tk.Canvas(container, bg=self.C["bg"], highlightthickness=0, bd=0)
        self.v_scrollbar = ttk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.v_scrollbar.set)
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.v_scrollbar.grid(row=0, column=1, sticky="ns")
        self.v_scrollbar.grid_remove()
        self.main = tk.Frame(self.canvas, bg=self.C["bg"], padx=28, pady=20)
        self.canvas_window = self.canvas.create_window((0, 0), window=self.main, anchor="nw")
        self.main.columnconfigure(0, weight=1)
        self.main.bind("<Configure>", self._update_scroll_region)
        self.canvas.bind("<Configure>", self._on_canvas_configure)
        self._bind_mousewheel()

        self._build_hero()
        self._build_step1()
        self._build_step2()
        self._build_step3()
        foot = self._label(self.main, f"AI Factory · Photo & Video Classifier {APP_VERSION} · © 2026 AI Factory",
                           font=self.F["small"], fg=self.C["muted2"])
        foot.configure(anchor="center", justify="center")
        foot.grid(row=9, column=0, sticky="ew", pady=(14, 0))

        if DND_AVAILABLE:
            for widget in (self.root, self.canvas, self.main):
                try:
                    widget.drop_target_register(DND_FILES)
                    widget.dnd_bind("<<Drop>>", self.on_drop_paths)
                except Exception:
                    pass

    def _build_hero(self) -> None:
        hero = tk.Frame(self.main, bg=self.C["bg"])
        hero.grid(row=0, column=0, sticky="ew", pady=(0, 16))
        hero.columnconfigure(0, weight=1)
        self._label(hero, "오늘 현장 사진, 3단계로 정리", font=self.F["hero"]).grid(row=0, column=0, sticky="w")
        self._label(hero, "USB로 옮긴 현장 폴더를 넣고 → 몇 개 폴더로 나눌지 정하고 → 시작", fg=self.C["brown"]).grid(row=1, column=0, sticky="w", pady=(2, 0))
        self.mode_badge = tk.Label(hero, text="", font=("맑은 고딕", 9, "bold"), padx=12, pady=6, cursor="hand2")
        self.mode_badge.grid(row=0, column=1, rowspan=2, sticky="e")
        self.mode_badge.bind("<Button-1>", lambda _e: self.toggle_details(True))
        self._add_tooltip(self.mode_badge, "복사: 원본을 그대로 두고 결과 폴더에 복제합니다. 이동: 원본을 결과 폴더로 옮깁니다. 바꾸려면 2단계의 세부 설정을 여세요.")

    def _step_row(self, row: int, number: int):
        frame = tk.Frame(self.main, bg=self.C["bg"])
        frame.grid(row=row, column=0, sticky="ew", pady=(0, 14))
        frame.columnconfigure(1, weight=1)
        badge = StepBadge(frame, number)
        badge.grid(row=0, column=0, sticky="n", padx=(0, 14))
        box = RoundedBox(frame, fill=self.C["surface"], border=self.C["line"], radius=16, padding=18)
        box.grid(row=0, column=1, sticky="ew")
        box.inner.columnconfigure(0, weight=1)
        return badge, box.inner

    def _build_step1(self) -> None:
        self.badge1, body = self._step_row(1, 1)
        self._label(body, "현장 폴더 넣기", font=self.F["h"]).grid(row=0, column=0, sticky="w")
        hint = "폴더를 끌어다 놓거나 버튼으로 고르세요. 여러 현장을 한 번에 넣을 수 있어요."
        if not DND_AVAILABLE:
            hint = "[폴더 선택]으로 현장 폴더를 고르세요. (이 PC에는 끌어다 놓기 기능(tkinterdnd2)이 없습니다)"
        self._label(body, hint, fg=self.C["muted"]).grid(row=1, column=0, sticky="w", pady=(2, 10))
        self.folder_list = tk.Frame(body, bg=self.C["surface"])
        self.folder_list.grid(row=2, column=0, sticky="ew")
        self.folder_list.columnconfigure(0, weight=1)
        buttons = tk.Frame(body, bg=self.C["surface"])
        buttons.grid(row=3, column=0, sticky="ew", pady=(4, 0))
        buttons.columnconfigure(0, weight=1, uniform="pick")
        buttons.columnconfigure(1, weight=1, uniform="pick")
        PillButton(buttons, "＋ 폴더 선택", self.choose_folder, self.C, dashed=False).grid(row=0, column=0, sticky="ew", padx=(0, 6))
        self.drop_pill = PillButton(buttons, "또는 여기로 드래그" if DND_AVAILABLE else "드래그 미지원", None, self.C, dashed=True)
        self.drop_pill.configure(cursor="arrow")
        self.drop_pill.grid(row=0, column=1, sticky="ew", padx=(6, 0))
        if DND_AVAILABLE:
            for widget in (self.drop_pill, body):
                try:
                    widget.drop_target_register(DND_FILES)
                    widget.dnd_bind("<<Drop>>", self.on_drop_paths)
                except Exception:
                    pass

    def _build_step2(self) -> None:
        self.badge2, body = self._step_row(2, 2)
        self._label(body, "몇 개 폴더로 나눌까요?", font=self.F["h"]).grid(row=0, column=0, sticky="w")
        self._label(body, "블로그 글 1개 = 폴더 1개. 같은 앵글 사진이 폴더마다 1장씩 다르게 들어갑니다.", fg=self.C["muted"]).grid(row=1, column=0, sticky="w", pady=(2, 10))
        count_row = tk.Frame(body, bg=self.C["surface"])
        count_row.grid(row=2, column=0, sticky="w")
        self.folder_count_entry = RoundedEntry(count_row, self.folder_count_var, self.C, width=6)
        self.folder_count_entry.pack(side="left", ipadx=10)
        self._label(count_row, "개 폴더", font=self.F["bold"]).pack(side="left", padx=(8, 0))
        self._add_tooltip(self.folder_count_entry, "만들 사진 폴더(사진_01, 사진_02 …) 개수입니다.")
        self.count_hint = self._label(body, "", fg=self.C["brown"], font=self.F["label"])
        self.count_hint.grid(row=3, column=0, sticky="ew", pady=(8, 0))

        rules = RoundedBox(body, fill=self.C["amber_pale"], border=self.C["line"], radius=12, padding=12)
        rules.grid(row=4, column=0, sticky="ew", pady=(10, 0))
        rules.inner.columnconfigure(0, weight=1)
        self.rule_labels = []
        for i in range(3):
            label = self._label(rules.inner, "", fg=self.C["text"])
            label.grid(row=i, column=0, sticky="ew", pady=1)
            self.rule_labels.append(label)
        self.video_hint = self._label(body, "", fg=self.C["muted"])
        self.video_hint.grid(row=5, column=0, sticky="ew", pady=(8, 0))

        self.details_toggle = tk.Label(body, text="", bg=self.C["surface"], fg=self.C["brown_dark"], font=self.F["label"], cursor="hand2", anchor="w")
        self.details_toggle.grid(row=6, column=0, sticky="w", pady=(12, 0))
        self.details_toggle.bind("<Button-1>", lambda _e: self.toggle_details())
        self.details = tk.Frame(body, bg=self.C["surface"])
        self.details.columnconfigure(1, weight=1)
        self._build_details(self.details)
        self.toggle_details(False)

    def _detail_label(self, parent, row: int, text: str, tip: str):
        label = tk.Label(parent, text=text, bg=self.C["surface"], fg=self.C["text"], font=self.F["label"], anchor="w", width=12)
        label.grid(row=row, column=0, sticky="w", pady=6)
        self._add_tooltip(label, tip)
        return label

    def _build_details(self, d) -> None:
        tk.Frame(d, bg=self.C["line"], height=1).grid(row=0, column=0, columnspan=2, sticky="ew", pady=(10, 8))
        self._detail_label(d, 1, "처리 방식", "복사: 원본 유지(권장). 이동: 원본을 결과 폴더로 옮김. 둘 다 원상복구 기록이 남습니다.")
        box = tk.Frame(d, bg=self.C["surface"])
        box.grid(row=1, column=1, sticky="w")
        RoundedChoice(box, "복사 (원본 보존)", self.mode_var, "copy", self.C, width=140, height=32).pack(side="left")
        RoundedChoice(box, "이동", self.mode_var, "move", self.C, width=84, height=32).pack(side="left", padx=(8, 0))

        self._detail_label(d, 2, "영상", "폴더마다 작업 전 1개 + 작업 후 1개를 넣을지, 영상을 한 폴더에 모을지 고릅니다.")
        box = tk.Frame(d, bg=self.C["surface"])
        box.grid(row=2, column=1, sticky="w")
        RoundedChoice(box, "폴더마다 작업 전·후 1개씩", self.video_var, False, self.C, command=self.update_video_distribution_state, width=190, height=32).pack(side="left")
        RoundedChoice(box, "영상 폴더에 모으기", self.video_var, True, self.C, command=self.update_video_distribution_state, width=150, height=32).pack(side="left", padx=(8, 0))

        rows = [
            (5, "사진 폴더명", self.photo_prefix_var, "결과 폴더 앞 이름입니다. 예: 사진_ → 사진_01, 사진_02 …", "prefix"),
            (6, "영상 폴더명", self.video_folder_var, "'영상 폴더에 모으기'일 때 영상을 모을 폴더 이름입니다.", "video_folder"),
        ]
        self.detail_entries: Dict[str, RoundedEntry] = {}
        for row, text, var, tip, key in rows:
            self._detail_label(d, row, text, tip)
            entry = RoundedEntry(d, var, self.C, width=16)
            entry.grid(row=row, column=1, sticky="w", pady=4, ipadx=40)
            self._add_tooltip(entry, tip)
            self.detail_entries[key] = entry
        self.video_folder_entry = self.detail_entries["video_folder"]
        save = tk.Label(d, text="💾 지금 설정을 기본값으로 저장", bg=self.C["surface"], fg=self.C["brown_dark"], font=self.F["label"], cursor="hand2")
        save.grid(row=7, column=0, columnspan=2, sticky="w", pady=(10, 0))
        save.bind("<Button-1>", lambda _e: self.save_current_options_as_defaults())
        self._add_tooltip(save, "다음에 프로그램을 켤 때 이 설정으로 시작합니다.")

    def _build_step3(self) -> None:
        self.badge3, body = self._step_row(3, 3)
        self._label(body, "시작", font=self.F["h"]).grid(row=0, column=0, sticky="w")
        self.step3_hint = self._label(body, "끝나면 결과가 아래에 표시되고, 폴더가 하나면 결과 폴더가 자동으로 열립니다. 언제든 원상복구할 수 있어요.", fg=self.C["muted"])
        self.step3_hint.grid(row=1, column=0, sticky="ew", pady=(2, 10))
        self.start_button = BigStartButton(body, self.run_classification, self.C)
        self.start_button.grid(row=2, column=0, sticky="ew")

        self.progress_frame = tk.Frame(body, bg=self.C["surface"])
        self.progress_frame.columnconfigure(0, weight=1)
        self.progress_label = self._label(self.progress_frame, "", fg=self.C["muted"])
        self.progress_label.grid(row=0, column=0, sticky="w")
        self.progress_pct = self._label(self.progress_frame, "", fg=self.C["muted"])
        self.progress_pct.grid(row=0, column=1, sticky="e")
        self.progress_bar = ProgressBar(self.progress_frame, self.C)
        self.progress_bar.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(4, 0))

        self.result_box = RoundedBox(body, fill=self.C["green_pale"], border=self.C["green_line"], radius=12, padding=12)
        self.result_text = self._label(self.result_box.inner, "", fg=self.C["text"])
        self.result_text.pack(fill="x")

        links = tk.Frame(body, bg=self.C["surface"])
        links.grid(row=5, column=0, pady=(12, 0))
        for text, command, tip in (
            ("↺ 원상복구", self.run_restore, "최근 분류 기록 또는 고른 기록(.json/.jsonl) 기준으로 되돌립니다."),
            ("📂 결과 열기", self.open_result, "마지막 결과 폴더를 탐색기로 엽니다."),
            ("✕ 초기화", self.reset_workspace, "선택한 폴더 목록과 결과 표시만 비웁니다. 파일은 건드리지 않습니다."),
        ):
            link = tk.Label(links, text=text, bg=self.C["surface"], fg=self.C["muted"], font=self.F["label"], cursor="hand2", padx=12)
            link.pack(side="left")
            link.bind("<Button-1>", lambda _e, c=command: c())
            link.bind("<Enter>", lambda _e, w=link: w.configure(fg=self.C["text"]))
            link.bind("<Leave>", lambda _e, w=link: w.configure(fg=self.C["muted"]))
            self._add_tooltip(link, tip)

    # ------------------------------------------------------------------ 스크롤
    def _update_scroll_region(self, _event=None) -> None:
        try:
            bbox = self.canvas.bbox("all")
            self.canvas.configure(scrollregion=bbox)
            content_h = (bbox[3] - bbox[1]) if bbox else 0
            needs = content_h > self.canvas.winfo_height() + 4
            if needs and not self._scrollbar_visible:
                self.v_scrollbar.grid()
                self._scrollbar_visible = True
            elif not needs and self._scrollbar_visible:
                self.v_scrollbar.grid_remove()
                self._scrollbar_visible = False
                self.canvas.yview_moveto(0)
        except Exception:
            pass

    def _on_canvas_configure(self, event=None) -> None:
        try:
            self.canvas.itemconfigure(self.canvas_window, width=event.width if event else self.canvas.winfo_width())
            self._update_scroll_region()
        except Exception:
            pass

    def _bind_mousewheel(self) -> None:
        def on_wheel(event):
            if not self._scrollbar_visible:
                return
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        self.root.bind_all("<MouseWheel>", on_wheel, add="+")

    # ------------------------------------------------------------------ 화면 갱신
    def toggle_details(self, open_state: Optional[bool] = None) -> None:
        self._details_open = (not self._details_open) if open_state is None else bool(open_state)
        if self._details_open:
            self.details.grid(row=7, column=0, sticky="ew")
            self.details_toggle.configure(text="⚙ 세부 설정 접기 ▲")
        else:
            self.details.grid_remove()
            self.details_toggle.configure(text="⚙ 세부 설정 펼치기 (복사/이동 · 영상 넣는 방식 · 폴더 이름) ▼")
        self.root.after(30, self._update_scroll_region)

    def refresh_view(self) -> None:
        has_folders = bool(self.selected_folders)
        copy_mode = self.mode_var.get() == "copy"
        self.mode_badge.configure(text="원본 보존 모드 (복사)" if copy_mode else "이동 모드",
                                  bg=self.C["badge_bg"] if copy_mode else self.C["red"],
                                  fg=self.C["badge_fg"] if copy_mode else "#FFFFFF")
        self.badge1.set_state("done" if has_folders else "active")
        self.badge2.set_state("active" if has_folders else "wait")
        self.badge3.set_state("active" if has_folders else "wait")

        infos = [self.folder_info.get(f, {}) for f in self.selected_folders]
        todo = [i for i in infos if not i.get("completed")]
        photos = sum(int(i.get("photos", 0) or 0) for i in todo)
        bursts = sum(int(i.get("bursts", 0) or 0) for i in todo)
        all_done = has_folders and not todo
        count_text = self.folder_count_var.get().strip()
        count = int(count_text) if count_text.isdigit() and int(count_text) > 0 else 0
        self._refresh_step2(todo, count)
        count = count_text or "?"
        if not has_folders:
            self.start_button.set_text("▶ 분류 시작", "먼저 1단계에서 현장 폴더를 넣어 주세요", enabled=False)
        elif all_done:
            self.start_button.set_text("✓ 분류 완료", "결과 열기로 확인하세요 · 되돌리려면 원상복구 · 새 현장은 1단계에 추가", enabled=False)
        else:
            where = f"폴더 {len(todo)}개 · 사진 {photos}장"
            keep = "원본은 그대로(복사)" if copy_mode else "원본을 사진 폴더로 이동"
            self.start_button.set_text(f"▶ {count}개 폴더로 나누기", f"{where} · 흔들린 컷 제외 · {keep}", enabled=not self._running)
        self.summary_var.set(f"대상 {len(self.selected_folders)}개")

    def _refresh_step2(self, todo_infos, count: int) -> None:
        """2단계 안내 문구: 규칙 3줄 + 이 현장 분석 결과(폴더 수 추천·영상 작업 전/후 예상)."""
        n = count or 0
        self.rule_labels[0].configure(text="①  앵글(연사 1번)마다 폴더 1번부터 1장씩 돌아가며 넣습니다")
        self.rule_labels[1].configure(text="②  흔들린 컷은 빼서 '00. 예비(제외컷)'에 보관 · 장수가 모자란 앵글은 앞 폴더부터 있는 만큼만")
        if self.video_var.get():
            self.rule_labels[2].configure(text="③  영상은 '영상 폴더에 모으기' 설정 → 한 폴더에 모읍니다 (세부 설정에서 변경)")
        else:
            self.rule_labels[2].configure(text="③  영상은 폴더마다 작업 전 1개 + 작업 후 1개 (촬영 시간으로 구분)")
        targets = [f for f in self.selected_folders if not self.folder_info.get(f, {}).get("completed")]
        if not n:
            self.count_hint.configure(text="폴더 개수를 1 이상의 숫자로 넣어 주세요.", fg=self.C["red"])
        elif not targets:
            self.count_hint.configure(text="", fg=self.C["brown"])
        elif any(f in self._analyzing or f not in self.analysis for f in targets):
            self.count_hint.configure(text="흔들린 컷 분석 중… (몇 초)", fg=self.C["muted"])
        else:
            parts = []
            warn = False
            for folder in targets:
                analysis = self.analysis[folder]
                if not analysis.bursts:
                    parts.append(f"{os.path.basename(folder)[:18]}: 연사 없음 → 파일 번호로 순환")
                    continue
                usable = [len(analysis.usable(k)) for k in analysis.bursts]
                full = min(usable)
                if n <= full:
                    parts.append(f"✓ {n}개 폴더 모두에 앵글 {len(usable)}개가 1장씩 다 들어갑니다 (흔들린 컷 빼고 최대 {full}개까지 가능)")
                else:
                    warn = True
                    parts.append(f"! 앵글 {len(usable)}개가 다 들어가는 건 {full}번 폴더까지입니다. "
                                 f"{full + 1}~{n}번 폴더는 일부 앵글이 빠집니다 (권장 {full}개 이하)")
            self.count_hint.configure(text="\n".join(parts), fg=self.C["red"] if warn else self.C["green_text"])
        previews = [self.video_preview[f] for f in targets if f in self.video_preview]
        if self.video_var.get() or not previews:
            self.video_hint.configure(text="")
        else:
            lines = []
            for folder in targets:
                pv = self.video_preview.get(folder)
                if not pv or not (pv[VIDEO_BEFORE] or pv[VIDEO_AFTER] or pv[VIDEO_UNKNOWN]):
                    continue
                lines.append(f"영상 {len(pv[VIDEO_BEFORE]) + len(pv[VIDEO_AFTER]) + len(pv[VIDEO_UNKNOWN])}개 → "
                             f"작업 전 {len(pv[VIDEO_BEFORE])} · 작업 후 {len(pv[VIDEO_AFTER])}"
                             + (f" · 구분 안 됨 {len(pv[VIDEO_UNKNOWN])}" if pv[VIDEO_UNKNOWN] else "")
                             + f"  ({pv['reason']})")
            self.video_hint.configure(text="\n".join(lines))
        wrap = max(320, self.root.winfo_width() - 220)
        for label in (self.count_hint, self.video_hint, *self.rule_labels):
            label.configure(wraplength=wrap)
        for label in (self.count_hint, self.video_hint):
            if label.cget("text"):
                label.grid()
            else:
                label.grid_remove()

    def start_analysis(self, folders: List[str]) -> None:
        """폴더를 넣으면 뒤에서 흔들린 컷 분석·영상 시간 확인을 해 둡니다(파일은 읽기만). 분류 때 그대로 재사용."""
        for folder in folders:
            if folder in self._analyzing or folder in self.analysis or has_completed_marker(folder):
                continue
            self._analyzing.add(folder)

            def work(f=folder):
                analysis = None
                preview = None
                try:
                    analysis = analyze_auto_sets(f)
                    photo_times = [time_from_name(n) or media_time(os.path.join(f, n))[0]
                                   for n in os.listdir(f) if os.path.splitext(n)[1].lower() in PHOTO_EXTS]
                    videos = []
                    for n in sorted(os.listdir(f)):
                        path = os.path.join(f, n)
                        if os.path.isfile(path) and os.path.splitext(n)[1].lower() in VIDEO_EXTS:
                            shot = media_time(path)[0]
                            if shot is not None:
                                videos.append((n, path, shot))
                    preview = split_videos_before_after(videos, [t for t in photo_times if t is not None])
                except Exception:
                    pass

                # Tk 화면은 메인 스레드에서만 바꿉니다: 결과는 큐에 넣고 _poll_analysis가 꺼내 반영
                self._analysis_queue.put((f, analysis, preview))

            threading.Thread(target=work, daemon=True).start()
        if self._analyzing and not self._analysis_polling:
            self._analysis_polling = True
            self.root.after(100, self._poll_analysis)

    def _poll_analysis(self) -> None:
        changed = False
        while True:
            try:
                folder, analysis, preview = self._analysis_queue.get_nowait()
            except queue.Empty:
                break
            changed = True
            self._analyzing.discard(folder)
            if analysis is not None and folder in self.selected_folders:
                self.analysis[folder] = analysis
            if preview is not None and folder in self.selected_folders:
                self.video_preview[folder] = preview
        if changed:
            self.refresh_view()
            self.root.after(30, self._update_scroll_region)
        if self._analyzing:
            self.root.after(100, self._poll_analysis)
        else:
            self._analysis_polling = False

    def render_drop_box(self) -> None:
        for child in self.folder_list.winfo_children():
            child.destroy()
        for idx, folder in enumerate(self.selected_folders):
            info = self.folder_info.get(folder) or quick_folder_summary(folder)
            self.folder_info[folder] = info
            warn = bool(info.get("unfinished"))
            card = RoundedBox(self.folder_list, fill=self.C["red_pale"] if warn else self.C["green_pale"],
                              border=self.C["red_line"] if warn else self.C["green_line"], radius=12, padding=10)
            card.grid(row=idx, column=0, sticky="ew", pady=(0, 6))
            inner = card.inner
            inner.columnconfigure(1, weight=1)
            self._label(inner, "📁", font=("맑은 고딕", 12)).grid(row=0, column=0, rowspan=2, padx=(2, 8))
            self._label(inner, os.path.basename(folder) or folder, font=self.F["bold"]).grid(row=0, column=1, sticky="w")
            if info.get("completed"):
                detail = "결과: 이 폴더 안의 사진_XX 폴더 (분류 전 파일 목록은 원상복구로 되돌릴 수 있음)"
            else:
                detail = f"사진 {info.get('photos', 0)} · 영상 {info.get('videos', 0)} · {info.get('size_mb', 0)}MB"
            self._label(inner, detail, fg=self.C["muted"], font=self.F["small"]).grid(row=1, column=1, sticky="w")
            if warn:
                status, color = "끊긴 작업 있음 → 원상복구 먼저", self.C["red"]
            elif info.get("completed"):
                status, color = "✓ 분류 완료", self.C["green_text"]
            elif info.get("bursts"):
                status, color = f"앵글(연사) {info.get('bursts')}개 인식", self.C["green_text"]
            else:
                status, color = f"번호 있는 사진 {info.get('numbered', 0)}장", self.C["brown"]
            self._label(inner, status, fg=color, font=self.F["label"]).grid(row=0, column=2, rowspan=2, padx=(8, 6))
            remove = self._label(inner, "✕", fg=self.C["muted2"], font=self.F["bold"], cursor="hand2")
            remove.grid(row=0, column=3, rowspan=2, padx=(2, 4))
            remove.bind("<Button-1>", lambda _e, f=folder: self.remove_folder(f))
            self._add_tooltip(remove, "목록에서만 뺍니다(파일은 그대로).")
            self._add_tooltip(card, folder)
        self.refresh_view()
        self.root.after(30, self._update_scroll_region)

    # ------------------------------------------------------------------ 폴더 입력
    def choose_folder(self) -> None:
        path = filedialog.askdirectory(title="현장 폴더 선택", mustexist=True)
        if path:
            self.apply_sanitized_folders([path])

    def remove_folder(self, folder: str) -> None:
        if self._running:
            return
        self.selected_folders = [f for f in self.selected_folders if f != folder]
        self.render_drop_box()

    def apply_sanitized_folders(self, folders: Iterable[str], show_message: bool = True) -> None:
        if self._running:
            return
        result = sanitize_target_folders(list(self.selected_folders) + list(folders),
                                         safe_folder_name(self.photo_prefix_var.get(), DEFAULT_PHOTO_PREFIX),
                                         safe_folder_name(self.video_folder_var.get(), DEFAULT_VIDEO_FOLDER_NAME))
        self.selected_folders = list(result["folders"])
        for folder in self.selected_folders:
            self.folder_info[folder] = quick_folder_summary(folder)
        self.hide_result()
        self.render_drop_box()
        self.start_analysis(self.selected_folders)
        unfinished = [os.path.basename(f) for f in self.selected_folders if self.folder_info[f].get("unfinished")]
        if unfinished and show_message:
            messagebox.showwarning(
                "중간에 끊긴 작업 발견",
                "아래 폴더에 이전 분류가 끝나지 않은 기록이 있습니다.\n'원상복구'를 눌러 폴더 안의 classification_journal_...jsonl 파일을 선택하면 되돌릴 수 있습니다.\n\n"
                + "\n".join(unfinished[:5]),
            )

    def sync_paths_from_drop_box(self, show_message: bool = False) -> None:
        return None

    def on_drop_paths(self, event) -> str:
        self.apply_sanitized_folders(parse_dropped_paths(getattr(event, "data", "")))
        return "break"

    # ------------------------------------------------------------------ 옵션
    def update_video_distribution_state(self) -> None:
        inside = not bool(self.video_var.get())
        try:
            self.video_folder_entry.configure(state="disabled" if inside else "normal")
        except Exception:
            pass

    def current_options(self) -> ClassificationOptions:
        count_text = self.folder_count_var.get().strip()
        if not count_text.isdigit() or int(count_text) < 1:
            raise ValueError("2단계의 폴더 개수를 1 이상의 숫자로 입력하세요.")
        separate_video = bool(self.video_var.get())
        video_per_folder = 1
        return ClassificationOptions(
            folder_count=int(count_text),
            copy_mode=self.mode_var.get() == "copy",
            separate_video=separate_video,
            photo_prefix=safe_folder_name(self.photo_prefix_var.get(), DEFAULT_PHOTO_PREFIX),
            video_folder_name=safe_folder_name(self.video_folder_var.get(), DEFAULT_VIDEO_FOLDER_NAME),
            video_per_folder=video_per_folder,
            distribution_mode=DISTRIBUTION_SMART,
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
        self.distribution_var.set(DISTRIBUTION_SMART)
        self.video_var.set(as_bool(defaults.get("separate_video", True), True))
        self.photo_prefix_var.set(str(defaults.get("photo_prefix", DEFAULT_PHOTO_PREFIX)))
        self.video_folder_var.set(str(defaults.get("video_folder_name", DEFAULT_VIDEO_FOLDER_NAME)))
        self.video_per_folder_var.set(str(defaults.get("video_per_folder", 1)))
        self.update_video_distribution_state()

    def save_current_options_as_defaults(self) -> None:
        try:
            save_settings(self.option_dict_from_current_values())
            self.show_result_dialog("기본값 저장 완료", ["현재 설정이 기본값으로 저장되었습니다.", "다음 실행부터 이 설정으로 시작합니다."], "success")
        except Exception as exc:
            messagebox.showerror("기본값 저장 실패", str(exc))

    def persist_settings(self) -> None:
        return None

    def reset_workspace(self) -> None:
        if self._running:
            return
        self.selected_folders = []
        self.last_manifest_path = ""
        self.last_output_path = ""
        self.apply_default_options_to_ui()
        self.hide_result()
        self.render_drop_box()

    # ------------------------------------------------------------------ 결과 표시
    def show_result_dialog(self, title: str, lines: List[str], kind: str = "success") -> None:
        try:
            dialog = tk.Toplevel(self.root)
            dialog.title(title)
            dialog.configure(bg=self.C["bg"])
            dialog.transient(self.root)
            dialog.grab_set()
            dialog.resizable(False, False)
            box = tk.Frame(dialog, bg=self.C["surface"], padx=26, pady=22, highlightbackground=self.C["line"], highlightthickness=1)
            box.pack(fill="both", expand=True, padx=16, pady=16)
            color = self.C["green"] if kind == "success" else self.C["amber"]
            tk.Label(box, text="✓" if kind == "success" else "!", bg=color, fg="#FFFFFF", width=3, font=("맑은 고딕", 16, "bold")).pack()
            tk.Label(box, text=title, bg=self.C["surface"], fg=self.C["text"], font=("맑은 고딕", 14, "bold")).pack(pady=(10, 8))
            tk.Label(box, text="\n".join(lines), bg=self.C["surface"], fg=self.C["muted"], justify="left", font=("맑은 고딕", 10), wraplength=480).pack(anchor="w")
            tk.Button(box, text="확인", command=dialog.destroy, bg=self.C["dark"], fg="#FFFFFF", activebackground=self.C["dark_hover"],
                      activeforeground="#FFFFFF", relief="flat", padx=28, pady=9, font=("맑은 고딕", 10, "bold"), cursor="hand2").pack(fill="x", pady=(16, 0))
            dialog.update_idletasks()
            x = self.root.winfo_rootx() + (self.root.winfo_width() - dialog.winfo_width()) // 2
            y = self.root.winfo_rooty() + (self.root.winfo_height() - dialog.winfo_height()) // 3
            dialog.geometry(f"+{max(x, 0)}+{max(y, 0)}")
        except Exception:
            messagebox.showinfo(title, "\n".join(lines))

    def show_result(self, lines: List[str], ok: bool) -> None:
        self.result_box.set_colors(fill=self.C["green_pale"] if ok else self.C["red_pale"],
                                   border=self.C["green_line"] if ok else self.C["red_line"])
        self.result_text.configure(text="\n".join(lines), bg=self.result_box.fill, wraplength=max(300, self.root.winfo_width() - 200))
        self.result_box.grid(row=4, column=0, sticky="ew", pady=(12, 0))
        self.root.after(30, self._update_scroll_region)

    def hide_result(self) -> None:
        try:
            self.result_box.grid_remove()
        except Exception:
            pass

    def set_progress(self, text: str, done: int = 0, total: int = 0) -> None:
        self.progress_frame.grid(row=3, column=0, sticky="ew", pady=(12, 0))
        self.progress_label.configure(text=text)
        if total:
            self.progress_bar.set(done / total)
            self.progress_pct.configure(text=f"{int(done * 100 / total)}%")
        else:
            self.progress_pct.configure(text="")

    def hide_progress(self) -> None:
        self.progress_frame.grid_remove()

    def open_result(self) -> None:
        target = self.last_output_path or (self.selected_folders[-1] if self.selected_folders else "")
        if not target:
            messagebox.showinfo("결과 없음", "아직 분류한 결과가 없습니다.")
            return
        open_path_in_explorer(target)

    # ------------------------------------------------------------------ 실행
    def _ask_on_main(self, func):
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
        return simpledialog.askinteger("세트 수 확인", "\n".join(lines), parent=self.root,
                                       initialvalue=max(1, int(analysis.recommended_set_count or 1)), minvalue=1, maxvalue=999)

    def run_classification(self) -> None:
        if self._running:
            messagebox.showinfo("분류 진행 중", "이미 분류가 진행 중입니다. 끝난 뒤 다시 실행하세요.")
            return
        try:
            options = self.current_options()
            folders = [f for f in self.selected_folders if not has_completed_marker(f)]
            if not folders:
                messagebox.showwarning("대상 없음", "분류할 현장 폴더가 없습니다. 1단계에서 새 현장 폴더를 넣어 주세요.\n('(분류완료)' 표시가 붙은 폴더는 다시 분류하지 않습니다)")
                return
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

        self._running = True
        self.hide_result()
        self.refresh_view()
        self.set_progress("분류 준비 중…")

        def ui(func):
            self.root.after(0, func)

        def worker():
            results: List[ClassificationResult] = []
            batch_manifests: List[str] = []
            failed_count = 0
            cancelled_count = 0
            failure_samples: List[str] = []
            total = len(folders)
            for idx, folder in enumerate(folders, start=1):
                name = os.path.basename(folder)
                try:
                    folder_options = options
                    analysis = self.analysis.get(folder)
                    if options.distribution_mode == DISTRIBUTION_SMART and analysis is None:
                        ui(lambda i=idx, n=name: self.set_progress(f"흔들린 컷 분석 중 ({i}/{total}) {n}"))
                    if options.distribution_mode == DISTRIBUTION_AUTO:
                        ui(lambda i=idx, n=name: self.set_progress(f"사진 분석 중 ({i}/{total}) {n}"))
                        analysis = analyze_auto_sets(folder)
                        if not analysis.bursts:
                            raise ValueError("연사 파일명(예: 20261203_124536_001.jpg) 사진이 없어 자동 추천을 쓸 수 없습니다. '번호 순환'을 고르세요.")
                        chosen = self._ask_on_main(lambda f=folder, a=analysis: self._confirm_auto_set_count(f, a))
                        if not chosen:
                            cancelled_count += 1
                            continue
                        folder_options = ClassificationOptions(**{**asdict(options), "auto_set_count": int(chosen), "folder_count": int(chosen)})

                    def report(done, all_count, i=idx, n=name):
                        if done == all_count or done % 10 == 0:
                            ui(lambda: self.set_progress(f"분류 중 ({i}/{total}) {n} · {done}/{all_count}", done, all_count))

                    result = classify_photo_video_files_engine(folder, folder_options, analysis, progress=report)
                    result = mark_classification_result_completed(result)
                    results.append(result)
                    if result.manifest_path:
                        batch_manifests.append(result.manifest_path)
                except Exception as exc:
                    failed_count += 1
                    if len(failure_samples) < 5:
                        failure_samples.append(f"{name}: {exc}")

            batch_manifest_path = ""
            try:
                if batch_manifests:
                    completed = [r.source_folder for r in results] or folders
                    base = Path(completed[0]) if len(completed) == 1 else Path(os.path.commonpath(completed))
                    if not base.is_dir():
                        base = base.parent
                    batch_manifest_path = str(base / f"{BATCH_MANIFEST_PREFIX}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
                    atomic_write_json(batch_manifest_path, {
                        "version": MANIFEST_VERSION,
                        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "batch_manifests": batch_manifests,
                        "results": [r.as_dict() for r in results],
                    })
            except Exception:
                batch_manifest_path = batch_manifests[-1] if batch_manifests else ""

            def done():
                self._running = False
                self.hide_progress()
                self.last_manifest_path = batch_manifest_path or (batch_manifests[-1] if batch_manifests else "")
                self.last_output_path = results[-1].output_folder if results else ""
                if results:
                    renamed = {os.path.normcase(f): r.source_folder for f, r in zip(folders, results)}
                    self.selected_folders = [renamed.get(os.path.normcase(f), f) for f in self.selected_folders]
                    self.folder_info = {f: quick_folder_summary(f) for f in self.selected_folders}
                    self.analysis = {}
                    self.video_preview = {}
                    self.render_drop_box()
                photo_total = sum(r.photo_count for r in results)
                video_total = sum(r.video_count for r in results)
                error_total = sum(r.error_count for r in results) + failed_count
                skip_total = sum(r.skip_count + r.no_serial_count for r in results)
                lines = [f"완료: 폴더 {len(results)}/{len(folders)}개 · 사진 {photo_total}장 · 영상 {video_total}개 · 건너뜀 {skip_total} · 오류 {error_total}"]
                for r in results:
                    nm = os.path.basename(r.source_folder)
                    if r.distribution_mode == DISTRIBUTION_SMART:
                        if r.burst_count:
                            full = f"1~{r.full_set_count}번 폴더" if r.full_set_count >= 1 else "없음"
                            lines.append(f"• {nm}: 사진 폴더 {r.set_count}개 · 앵글 {r.burst_count}개 · 모든 앵글이 다 들어간 폴더: {full} · "
                                         f"예비 {r.reserve_count}장(흔들림 {r.blur_excluded_count})")
                        else:
                            lines.append(f"• {nm}: 사진 폴더 {r.set_count}개 (연사 없음 → 파일 번호로 순환)")
                        if r.video_count:
                            where = "영상 폴더" if options.separate_video else "폴더마다 1개씩"
                            extra = f" · 예비로 {r.video_reserve_count}개" if r.video_reserve_count else ""
                            unknown = f" · 구분 안 됨 {r.video_unknown_count}" if r.video_unknown_count else ""
                            lines.append(f"   영상: 작업 전 {r.video_before_count} · 작업 후 {r.video_after_count}{unknown} → {where}{extra}")
                            lines.append(f"   구분 기준: {r.video_split_reason}")
                    elif r.distribution_mode == DISTRIBUTION_AUTO:
                        lines.append(f"• {nm}: 세트 {r.set_count}개(추천 {r.recommended_set_count}) · 연사 {r.burst_count}회 · "
                                     f"예비 {r.reserve_count}장(흔들림 {r.blur_excluded_count}) · 빈 칸 {r.shortage_count}")
                    else:
                        lines.append(f"• {nm}: 사진 폴더 {r.set_count}개")
                if cancelled_count:
                    lines.append(f"세트 수 확인에서 취소한 폴더 {cancelled_count}개 (변경 없음)")
                for sample in failure_samples:
                    lines.append(f"실패 · {sample}")
                if results:
                    lines.append("현장 폴더 이름 끝에 '(분류완료)' 표시를 붙였습니다.")
                ok = error_total == 0
                self.show_result(lines, ok)
                self.refresh_view()
                if not ok:
                    self.show_result_dialog("확인이 필요한 항목", lines, "warning")
                elif len(results) == 1 and results[0].first_photo_set:
                    open_path_in_explorer(results[0].output_folder)
            ui(done)

        def safe_worker():
            try:
                worker()
            except Exception as exc:
                def fail(e=exc):
                    self._running = False
                    self.hide_progress()
                    self.refresh_view()
                    messagebox.showerror("분류 실패", str(e))
                ui(fail)

        threading.Thread(target=safe_worker, daemon=True).start()

    def format_result(self, result: ClassificationResult) -> str:
        lines = ["", f"[완료] {result.source_folder}", f"- 사진: {result.photo_count}개", f"- 영상: {result.video_count}개",
                 f"- 번호 없는 사진: {result.no_serial_count}개", f"- 기타/건너뜀: {result.skip_count}개", f"- 오류: {result.error_count}개"]
        if result.manifest_path:
            lines.append(f"- 복구기록: {result.manifest_path}")
        return "\n".join(lines) + "\n"

    def run_restore(self) -> None:
        if self._running:
            return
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
            self.last_manifest_path = ""
            refreshed = []
            for folder in self.selected_folders:
                if not os.path.isdir(folder) and has_completed_marker(folder):
                    folder = folder[: -len(COMPLETED_MARKER_SUFFIX)] if folder.endswith(COMPLETED_MARKER_SUFFIX) else folder
                refreshed.append(folder)
            self.selected_folders = [f for f in refreshed if os.path.isdir(f)]
            self.folder_info = {f: quick_folder_summary(f) for f in self.selected_folders}
            self.analysis = {}
            self.video_preview = {}
            self.render_drop_box()
            self.start_analysis(self.selected_folders)
            ok = int(result.get("error_count", 0) or 0) == 0
            lines = [
                "원상복구 완료",
                f"되돌림 {result.get('restored_count', 0)}개 · 복사본 삭제 {result.get('deleted_count', 0)}개 · "
                f"보존 {result.get('protected_count', 0)}개 · 누락 {result.get('missing_count', 0)} · 오류 {result.get('error_count', 0)}",
            ] + [f"  보존 · {x}" for x in (result.get("protected_samples") or [])[:5]]
            self.show_result(lines, ok)
            if not ok:
                self.show_result_dialog("원상복구 확인 필요", lines + list(result.get("error_samples") or [])[:5], "warning")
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
