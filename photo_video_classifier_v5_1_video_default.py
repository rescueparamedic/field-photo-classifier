# -*- coding: utf-8 -*-
"""
사진/영상 자동 분류기 Standalone v5.1 Video Default (현장 사진 분류기)

v5.1 변경 사항
47) 영상 기본값을 '폴더마다 전·후 1개'로 변경
   - 사용방법 창의 '영상은 작업 전·후로 나눠요' 설명과 처음 설정이 달랐음
   - 설정을 저장한 적이 없는 PC에만 적용. 저장해 둔 설정은 '한 폴더에 모으기'를 포함해 그대로 따름

v5.0 변경 사항 (분류·안전 기능은 v4.11 그대로, 화면 디자인만 교체)
46) 종이색 바탕에 솟고 파인 입체 화면
   - 화면마다 왼쪽 위에 큰 글씨 하나, 주황색은 눌러야 할 버튼과 끝 표시에만 사용
   - 첫 화면·나누기 전 화면에 종이 위로 솟은 큰 폴더. 버튼·설정 아이콘은 볼록하게, 선택 버튼·글 적는 칸은 파이게
   - 설정은 상자와 선 대신 여백으로 구분하고 폴더 수만 크게
   - 끝 화면은 글 → 체크 → 버튼 순서로 나타남
   - 블랙 화면도 같은 입체 디자인

v4.11 변경 사항
45) 설치하고 처음 켤 때 사용방법 창을 저절로 띄움
   - 처음 한 번만 인사말 대신 사용방법 창이 뜨고, 그다음부터는 인사말이 뜸(사용방법은 버튼을 누를 때만)
   - 이미 쓰던 PC(설정·기록 파일이 있음)는 업데이트해도 저절로 뜨지 않음
   - 창이 실제로 뜬 뒤에 '봤음'을 greeting.json에 적으므로, 뜨기 전에 꺼지면 다음에 다시 띄움

v4.10 변경 사항
44) 사용방법 창
   - 첫 화면 아래 '되돌리기 · 개선 요청' 오른쪽에 같은 글씨의 '사용방법' → [사용방법] / [작동원리] 두 칸짜리 설명 창
   - [닫기]·Enter·Esc로 닫음. 창을 열어 둔 채 폴더를 놓으면 설명 창은 저절로 닫힘

v4.9 변경 사항
43) 시작 인사말
   - 프로그램을 켜면 시간대·요일·날씨에 맞는 인사말 창을 보여 줌. 문구는 무작위이고 최근에 본 것은 피함. [닫기]·Enter·Esc로 닫음
   - 날씨는 기상청 공개 예보(가입·비용 없음). 지역 번호만 보내며, 1.3초 안에 못 받으면 날씨 없이 인사
   - 날씨 지역은 처음에 서울이고, 인사말 창의 날씨 글자를 눌러 바꿈(greeting.json에 저장)
   - 인사말에 문제가 생겨도 프로그램은 평소대로 켜지고, 창을 닫지 않아도 사진을 나눌 수 있음

v4.8 변경 사항
42) 아이폰 사진
   - HEIC/HEIF 그림을 직접 읽어 JPG와 똑같이 앵글을 비교하고 흔들린 컷을 뺌(읽기 전용 부품 pi-heif, 새 설치 파일에 들어 있음)
   - 예전 설치 파일에는 부품이 없으므로 시간 간격으로만 묶고, 끝 화면에서 새 설치 파일을 안내함
   - 라이브 포토에 딸린 짧은 영상(사진과 이름이 같은 5초 이하 .MOV)은 현장 영상으로 세지 않고 예비 폴더에 넣음
   - 영상 작업 전/후 구분에 사진 속 촬영 시각을 사용(아이폰 파일 이름에는 시각이 없음)

v4.7 변경 사항
41) 한 장씩 찍은 사진도 앵글별로 나누기 (연사 분류는 그대로)
   - 연사가 아닌 사진을 찍은 순서로 보면서, 바로 앞 사진과 비슷하면 같은 앵글로 묶음(3분 넘게 떨어지면 다른 앵글)
   - 묶은 뒤에는 연사와 똑같이: 많이 흔들린 컷을 빼고 앞 폴더부터 1장씩, 남는 컷은 예비 폴더
   - 한 장짜리 연사(_001만 있는 사진)도 한 장씩 찍은 사진으로 봄
   - 시각도 없고 이름 순서도 섞인 사진(메신저로 받은 사진 등)은 순서와 상관없이 비슷한 것끼리 묶음
   - 그림을 읽을 수 없는 형식(HEIC 등)은 찍은 시각 간격(6초)으로 묶고, 시각도 모르면 예전처럼 번호 순서로 나눔

v4.6 변경 사항
40) 아이콘도 자동 업데이트
   - 아이콘 그림을 이 파일 안에 넣어, 예전 설치 파일(exe)을 쓰는 PC도 프로그램이 업데이트되면 창 아이콘이 바뀜
   - 바탕화면 바로가기 중 이 프로그램의 설치 파일을 가리키는 것만 그림을 새것으로 바꿈
     (사용자가 직접 고른 그림, 다른 프로그램·관리자용 바로가기는 건드리지 않음)

v4.5 변경 사항
39) 바탕화면 바로가기
   - 설치 파일(exe)로 처음 실행하면 exe를 사용자 폴더(%LOCALAPPDATA%/FieldPhotoClassifier)에 복사하고
     바탕화면에 '현장 사진 분류기' 아이콘을 한 번 만들어 줌(다운로드 폴더를 정리해도 아이콘이 깨지지 않게)
   - 사용자가 아이콘을 지우면 자동으로 다시 만들지 않음. 설정의 [바탕화면에 만들기]로 언제든 다시 만들 수 있음
   - 이미 같은 이름의 다른 바로가기(예: 관리자용)가 있으면 덮어쓰지 않음. 관리자 PC·파이썬 실행에서는 자동 생성 안 함
   - 실패해도 프로그램은 평소대로 켜짐

v4.4 변경 사항 (기능은 v4.3 그대로, 화면 다듬기)
38) 도형을 부드럽게: 버튼·카드·원·아이콘을 4배로 그려 줄이는 방식(안티앨리어싱)으로 계단 모양 제거
   - 모든 화면을 같은 규칙으로: 내용은 가운데, 주 버튼은 아래(높이 52), 좌우 여백 24, 모서리 14
   - 위쪽 중복 제목 제거, 설정 아이콘을 가는 '조절 막대'로, 링크는 밑줄 없는 글자 버튼
   - 끝 화면: 진한 초록 원 대신 옅은 초록 원 + 가는 체크
   - 준비 화면: 폴더 표시 + 현장 이름을 가운데, '20개 폴더 · 원본은 그대로' 알약 버튼 + 아래 [나누기]
   - 설정: 하나의 둥근 판 안에 줄 단위로 정리, 폴더 수는 −/+ 원형 버튼
   - 블랙 화면일 때 창 제목 표시줄도 어둡게

v4.3 변경 사항
37) 개선 요청 창: 첫 화면 아래 '개선 요청' → 내용(+이름 선택) 적고 [보내기] → 대표 구글 시트에 한 줄 추가
   - 인터넷이 없거나 보내기에 실패하면 PC에 보관했다가 다음에 프로그램을 켤 때 자동으로 다시 보냄
   - 보내는 것: 요청 글, 이름(선택), 프로그램 버전, 보낸 시각, 무작위 PC 번호(같은 PC 구분용). 사진·파일·경로는 보내지 않음
   - 관리자 PC(feedback_profile.json에 "admin": true)에만 '요청 모아보기' 버튼이 보임 → 구글 시트 열기

v4.2 변경 사항
36) 여러 사람용 설치 프로그램(자동 업데이트 런처)에서 실행될 수 있게 함
   - 런처가 환경변수 PVC_DATA_DIR로 사용자별 데이터 폴더를 알려 주면 설정·되돌리기 기록·아이콘을 그곳에 저장
     (업데이트로 프로그램 파일이 바뀌어도 설정·기록은 그대로). 지정이 없으면 예전처럼 프로그램 파일 옆
   - 설정 화면 아래에 지금 버전 표시

v4.1 변경 사항
35) 첫 화면 아래 작은 '되돌리기' 버튼
   - 정리할 때마다 그 작업의 복구 기록(json) 위치를 프로그램 폴더의 undo_history.json에 남김
   - 프로그램을 다시 켜도 '되돌리기'를 누르면 기록을 읽어 와 최근 작업 목록을 보여 주고, 고른 작업을 원래대로 되돌림
   - 목록에 없는 예전 작업(v3.x 등)은 '기록 파일 직접 고르기'로 classification_manifest_*.json을 골라 되돌림

v4.0 변경 사항 (분류 엔진·안전 기능은 v3.9 그대로)
34) 화면을 '버튼 하나'로 단순화: 폴더 놓기 → [나누기] → 정리하는 중(회전 모션) → 끝
   - 숫자·표·진행 과정은 보이지 않음. 끝나면 결과 폴더를 자동으로 엶
   - 설정(폴더 수, 원본 그대로/옮기기, 영상 넣는 방식, 폴더 이름, 화면 색)은 톱니바퀴를 눌렀을 때만 보임
   - 화면 색: 화이트 / 블랙 (설정에서 선택, 저장됨)
   - 이미 정리된 폴더를 놓으면 '결과 폴더 열기 / 되돌리기', 끊긴 작업이 있으면 바로 되돌리기 제안
   - 앱 아이콘(assets/app_icon.ico) 적용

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

import base64
import hashlib
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import queue
import statistics
import struct
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, asdict, field
from datetime import datetime, timedelta, timezone
from operator import mul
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
    from PIL import Image, ImageChops, ImageFilter, ImageStat  # type: ignore
    PIL_AVAILABLE = True
except Exception:
    Image = ImageChops = ImageFilter = ImageStat = None  # type: ignore
    PIL_AVAILABLE = False

try:
    import pi_heif  # type: ignore
    pi_heif.register_heif_opener()
    HEIF_AVAILABLE = PIL_AVAILABLE
except Exception:
    HEIF_AVAILABLE = False

APP_NAME = "사진/영상 자동 분류기"
APP_VERSION = "v5.1"
APP_FOOTER_VERSION = "Version 4.4"
MANIFEST_VERSION = "standalone_v5.1_video_default"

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
# 한 장씩 찍은 사진(v4.7). 값은 실제 현장 사진을 다시 찍은 것처럼 바꿔 재서 정함
ANGLE_SAME_SIMILARITY = 0.92     # 두 사진이 이만큼 비슷하면 같은 앵글(실측: 같은 앵글 놓침 0.9%, 이웃 앵글 합침 7.2%)
ANGLE_MAX_GAP_SECONDS = 180      # 비슷해도 이보다 오래 떨어지면 다른 앵글(작업 전/후를 섞지 않음)
ANGLE_BLIND_GAP_SECONDS = 6      # 그림을 못 읽을 때: 이 시간 안에 이어 찍은 사진을 같은 앵글로 봄
SINGLE_BLUR_RATIO = 0.55         # 다시 겨눠 찍으면 선명도가 원래 조금씩 달라서 연사(0.85)보다 너그럽게
SIGNATURE_SIZE = 24
SIGNATURE_SHIFT = 4
BURST_NAME_RE = re.compile(r"^(?P<date>\d{8})_(?P<time>\d{6})_(?P<frame>\d{3})$")
WINDOW_TITLE = f"{APP_NAME} {APP_VERSION}"

HEIF_EXTS = {".heic", ".heif"}
LIVE_CLIP_MAX_SECONDS = 5.0      # 라이브 포토 영상은 약 3초
PHOTO_EXTS = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp", ".bmp", ".gif", ".tif", ".tiff"}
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
    live_clip_count: int = 0          # 라이브 포토에 딸린 영상(예비 폴더)
    heif_unread_count: int = 0        # 부품이 없어 그림을 못 읽은 아이폰 사진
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
    """설정·기록을 둘 폴더. 자동 업데이트 런처가 PVC_DATA_DIR을 주면 그 폴더(사용자별),
    아니면 프로그램 파일(.py 또는 .exe)이 있는 폴더."""
    data_dir = os.environ.get("PVC_DATA_DIR", "").strip()
    if data_dir and os.path.isdir(data_dir):
        return data_dir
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

    # 저장된 설정이 전혀 없으면 '폴더마다 전·후 1개'. 저장된 설정에 이 값만 빠졌거나 깨졌으면 예전 기본값(모으기)을 지킴
    keep_old = bool(settings)
    separate_video = as_bool(settings.get("separate_video", keep_old), keep_old)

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
        "theme": "black" if str(settings.get("theme", "white")).strip().lower() == "black" else "white",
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


def load_gray(path: str):
    """비교용으로 작게 읽은 흑백 그림(긴 변 800 이하). 읽을 수 없으면 None."""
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
        return gray
    except Exception:
        return None


def gray_sharpness(gray) -> Optional[float]:
    try:
        return float(ImageStat.Stat(gray.filter(ImageFilter.FIND_EDGES)).var[0])  # type: ignore[union-attr]
    except Exception:
        return None


def measure_sharpness(path: str) -> Optional[float]:
    """축소 디코딩한 흑백 이미지의 경계 성분 분산(클수록 선명). 읽을 수 없으면 None."""
    gray = load_gray(path)
    return None if gray is None else gray_sharpness(gray)


@dataclass
class AutoSetAnalysis:
    source_folder: str
    bursts: Dict[str, List[Dict[str, object]]]
    non_burst: List[Tuple[str, str]]
    blur_ratio: float = AUTO_BLUR_RATIO
    recommended_set_count: int = 0
    blur_ratios: Dict[str, float] = field(default_factory=dict)  # 묶음별로 다른 흔들림 기준(한 장씩 찍은 묶음)

    def usable(self, key: str) -> List[Dict[str, object]]:
        return usable_burst_frames(self.bursts.get(key, []), self.blur_ratios.get(key, self.blur_ratio))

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


def _mvhd_times(path: str) -> Optional[Tuple[int, float]]:
    """mp4/mov의 mvhd에서 (1904년부터 초, 길이 초). 영상 본문은 읽지 않고 상자 머리만 건너뜁니다."""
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
            raw = fh.read(28 if version == 1 else 16)
        created = struct.unpack_from(">Q" if version == 1 else ">I", raw)[0]
        duration = -1.0
        try:
            scale, length = struct.unpack_from(">IQ", raw, 16) if version == 1 else struct.unpack_from(">II", raw, 8)
            duration = length / scale if scale else -1.0
        except struct.error:
            pass
        return int(created), duration
    except Exception:
        return None


def mp4_creation_time(path: str) -> Optional[datetime]:
    """mp4/mov 안의 mvhd 생성 시각(UTC)을 PC 현지 시각으로 읽습니다."""
    found = _mvhd_times(path)
    if not found or found[0] <= 0:
        return None
    try:
        utc = datetime(1904, 1, 1, tzinfo=timezone.utc) + timedelta(seconds=found[0])
        return utc.astimezone().replace(tzinfo=None) if utc.year >= 2000 else None
    except Exception:
        return None


def is_live_photo_clip(path: str, photo_stems: Iterable[str]) -> bool:
    """라이브 포토에 딸린 영상인지: 같은 이름의 사진이 있고 길이가 5초 이하인 .MOV. 길이를 모르면 현장 영상으로 봄."""
    stem, ext = os.path.splitext(os.path.basename(path))
    if ext.lower() != ".mov" or stem.lower() not in photo_stems:
        return False
    found = _mvhd_times(path)
    return bool(found) and 0 <= found[1] <= LIVE_CLIP_MAX_SECONDS  # type: ignore[index]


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


def gray_signature(gray) -> Optional[List[int]]:
    """앵글 비교용 작은 흑백 그림(24x24)."""
    try:
        small = gray.resize((48, 48), Image.BOX).filter(ImageFilter.GaussianBlur(1.5))  # type: ignore[union-attr]
        return list(small.resize((SIGNATURE_SIZE, SIGNATURE_SIZE), Image.BOX).tobytes())  # type: ignore[union-attr]
    except Exception:
        return None


def photo_signature(path: str) -> Optional[List[int]]:
    gray = load_gray(path)
    return None if gray is None else gray_signature(gray)


def signature_similarity(a: List[int], b: List[int], shift: int = SIGNATURE_SHIFT) -> float:
    """밝기 차이와 조금 움직인 것은 무시하고 두 그림이 얼마나 같은지(1.0 = 같음)."""
    n = SIGNATURE_SIZE
    best = -1.0
    for dy in range(-shift, shift + 1):
        rows = range(max(0, dy), min(n, n + dy))
        for dx in range(-shift, shift + 1):
            x0, x1 = max(0, dx), min(n, n + dx)
            va: List[int] = []
            vb: List[int] = []
            for y in rows:
                va += a[y * n + x0: y * n + x1]
                vb += b[(y - dy) * n + x0 - dx: (y - dy) * n + x1 - dx]
            k, sa, sb = len(va), sum(va), sum(vb)
            da = k * sum(map(mul, va, va)) - sa * sa
            db = k * sum(map(mul, vb, vb)) - sb * sb
            if da > 0 and db > 0:
                best = max(best, (k * sum(map(mul, va, vb)) - sa * sb) / (da * db) ** 0.5)
    return best


EXIF_TIME_RE = re.compile(rb"((?:19|20)\d\d:[01]\d:[0-3]\d [0-2]\d:[0-5]\d:[0-5]\d)\x00")


def single_shot_time(path: str) -> Optional[datetime]:
    """한 장 사진의 촬영 시각: 파일명 → 사진 속 촬영 정보(아이폰 등). 복사하면 바뀌는 파일 수정 시각은 쓰지 않음."""
    found = time_from_name(path)
    if found is not None:
        return found
    try:
        with open(path, "rb") as fh:
            times = EXIF_TIME_RE.findall(fh.read(4_000_000 if os.path.splitext(path)[1].lower() in HEIF_EXTS else 131_072))
        return datetime.strptime(min(times).decode("ascii"), "%Y:%m:%d %H:%M:%S") if times else None
    except Exception:
        return None


def _natural_key(filename: str) -> List[Tuple[int, int, str]]:
    return [(0, int(p), "") if p.isdigit() else (1, 0, p) for p in re.split(r"(\d+)", str(filename).lower()) if p]


def group_single_photos(photos: List[Tuple[str, str]]) -> Tuple[List[List[Dict[str, object]]], List[Tuple[str, str]]]:
    """한 장씩 찍은 사진을 찍은 순서대로 보며 같은 앵글끼리 묶습니다. 파일은 읽기만 합니다.
    결과: (앵글 묶음들, 그림도 시각도 몰라서 묶지 못한 사진)."""
    def read(item: Tuple[str, str]) -> Dict[str, object]:
        filename, path = item
        gray = load_gray(path)  # 아이폰 사진은 여는 데 오래 걸려서 한 번만 읽음
        return {"filename": filename, "path": path, "time": single_shot_time(path),
                "sig": None if gray is None else gray_signature(gray), "sharpness": None if gray is None else gray_sharpness(gray)}

    with ThreadPoolExecutor(max_workers=min(8, (os.cpu_count() or 2))) as pool:
        shots = list(pool.map(read, photos))
    unknown = [(str(s["filename"]), str(s["path"])) for s in shots if s["sig"] is None and s["time"] is None]
    shots = [s for s in shots if s["sig"] is not None or s["time"] is not None]
    shots.sort(key=lambda s: (s["time"] is None, s["time"] or datetime.min, _natural_key(str(s["filename"]))))

    def same_angle(group: List[Dict[str, object]], shot: Dict[str, object]) -> bool:
        last = group[-1]
        gap = None
        if last["time"] is not None and shot["time"] is not None:
            gap = (shot["time"] - last["time"]).total_seconds()  # type: ignore[operator]
            if gap > ANGLE_MAX_GAP_SECONDS:
                return False
        if last["sig"] is None or shot["sig"] is None:
            return gap is not None and gap <= ANGLE_BLIND_GAP_SECONDS
        return any(p["sig"] is not None and signature_similarity(p["sig"], shot["sig"]) >= ANGLE_SAME_SIMILARITY  # type: ignore[arg-type]
                   for p in reversed(group[-2:]))

    groups: List[List[Dict[str, object]]] = []
    for shot in shots:
        if groups and same_angle(groups[-1], shot):
            groups[-1].append(shot)
        else:
            groups.append([shot])
    timed = [g for g in groups if g[0]["time"] is not None]
    return timed + _regroup_if_shuffled([g for g in groups if g[0]["time"] is None]), unknown


def _regroup_if_shuffled(groups: List[List[Dict[str, object]]]) -> List[List[Dict[str, object]]]:
    """시각을 모르는 사진의 이름 순서가 뒤섞여 있으면(대부분 짝을 못 찾음) 순서와 상관없이 같은 앵글을 찾아 묶음.
    순서가 맞는 사진까지 이렇게 하면 비슷한 작업 전/후가 섞이므로, 묶음이 절반보다 훨씬 줄어들 때만 사용."""
    total = sum(len(g) for g in groups)
    if total < 6 or sum(1 for g in groups if len(g) == 1) * 2 < len(groups):
        return groups
    merged: List[List[Dict[str, object]]] = []
    for group in groups:
        sig = group[0]["sig"]
        home = next((m for m in merged if any(
            signature_similarity(p["sig"], sig, 0) >= 0.25 and signature_similarity(p["sig"], sig) >= ANGLE_SAME_SIMILARITY  # type: ignore[arg-type]
            for p in m[:5])), None)
        if home is None:
            merged.append(list(group))
        else:
            home.extend(group)
    return merged if len(merged) <= 0.4 * total else groups


def build_smart_plan(analysis: "AutoSetAnalysis", folder_count: int) -> Dict[str, object]:
    """앵글(연사 1회 또는 한 장씩 찍은 같은 앵글 묶음)마다 흔들린 컷을 빼고 폴더 1..N에 1장씩,
    모자라면 앞 폴더부터 있는 만큼만."""
    folder_count = int(folder_count)
    if folder_count < 1:
        raise ValueError("사진 폴더 개수는 1 이상이어야 합니다.")
    bursts = {k: v for k, v in analysis.bursts.items() if len(v) > 1}
    singles = [(str(v[0]["filename"]), str(v[0]["path"])) for v in analysis.bursts.values() if len(v) == 1]
    no_serial: List[str] = []
    for filename, path in analysis.non_burst:
        if extract_serial_number(filename) is None:
            no_serial.append(filename)
        else:
            singles.append((filename, path))
    groups, unknown = group_single_photos(singles) if singles else ([], [])
    ratios: Dict[str, float] = {}
    for i, group in enumerate(groups, 1):
        key = f"single_{i:03d}"
        bursts[key] = [{"filename": s["filename"], "path": s["path"], "frame": n, "sharpness": s["sharpness"]} for n, s in enumerate(group, 1)]
        ratios[key] = SINGLE_BLUR_RATIO
    merged = AutoSetAnalysis(source_folder=analysis.source_folder, bursts=bursts, non_burst=[],
                             blur_ratio=analysis.blur_ratio, blur_ratios=ratios)
    plan = build_auto_set_plan(merged, folder_count) if bursts else {
        "entries": [], "shortage": 0, "blur_excluded": 0, "set_count": folder_count}
    entries: List[Dict[str, object]] = list(plan["entries"])  # type: ignore[call-overload]
    for filename, path in unknown:
        serial = extract_serial_number(filename) or 0
        entries.append({"filename": filename, "path": path, "set": ((serial - 1) % folder_count) + 1, "reason": "serial", "burst": ""})
    plan["entries"] = entries
    plan["no_serial"] = no_serial
    plan["single_groups"] = [len(g) for g in groups]
    plan["full_set_count"] = min([folder_count] + [len(merged.usable(k)) for k in bursts])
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
    live_files: List[Tuple[str, str, str]] = []
    if smart:
        # 계획을 먼저 완성한 뒤에만 파일을 옮깁니다. 계획 단계에서 실패하면 파일은 그대로입니다.
        if not analysis_matches(auto_analysis, source_folder, [f for f, _p, _e in photo_files]):
            auto_analysis = analyze_auto_sets(source_folder, [(f, p) for f, p, _ in photo_files])
        auto_plan = build_smart_plan(auto_analysis, folder_count)
        result.distribution_mode = DISTRIBUTION_SMART
        stems = {os.path.splitext(f)[0].lower() for f, _p, _e in photo_files}
        live_files = [v for v in video_files if is_live_photo_clip(v[1], stems)]
        live_names = {f for f, _p, _e in live_files}
        video_files = [v for v in video_files if v[0] not in live_names]
        if not HEIF_AVAILABLE:
            result.heif_unread_count = sum(1 for _f, _p, e in photo_files if e in HEIF_EXTS)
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
            "single_groups": auto_plan["single_groups"],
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
    progress_state["total"] = photo_total + len(video_files) + len(live_files)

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
        photo_times = [single_shot_time(p) or media_time(p)[0] for _f, p, _e in photo_files]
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

    for filename, file_path, _ext in live_files:
        try:
            target_folder = os.path.join(output_folder, reserve_folder_name)
            ensure_dir(target_folder)
            place(file_path, get_unique_path(os.path.join(target_folder, filename)), "video", {"video_group": "live", "set": 0})
            result.live_clip_count += 1
        except Exception as exc:
            result.error_count += 1
            if len(result.error_samples or []) < 10:
                result.error_samples.append(f"{filename}: {exc}")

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


import tkinter.font as tkfont

# light/shade: 입체 그림의 빛·그림자 색과 세기, hi/lo: 솟은 면의 왼쪽 위·오른쪽 아래 색, soft: 볼록한 카드·원의 고른 색
THEMES: Dict[str, Dict[str, object]] = {
    "white": {"bg": "#EBE7DF", "fg": "#2B2723", "muted": "#655E55", "faint": "#8A8277", "soft": "#EFEBE3", "track": "#DCD6CA",
              "hi": "#F6F3EC", "lo": "#DDD7CC", "light": "#FFFFFF", "light_a": 0.9, "shade": "#A89C8A", "shade_a": 0.6,
              "btn": "#C2441F", "btn_fg": "#FFFFFF", "btn_hover": "#D05330", "btn_off": "#C9BFB2", "mark": "#C2441F", "warn": "#A86400"},
    "black": {"bg": "#1F1C1A", "fg": "#F1EDE5", "muted": "#ADA499", "faint": "#837A70", "soft": "#2D2926", "track": "#3E3934",
              "hi": "#3B3632", "lo": "#26221F", "light": "#4A443E", "light_a": 0.55, "shade": "#0A0908", "shade_a": 0.85,
              "btn": "#C2441F", "btn_fg": "#FFFFFF", "btn_hover": "#D05330", "btn_off": "#4A443E", "mark": "#EC7548", "warn": "#F0B23E"},
}
UI_FONT = "맑은 고딕"
PAD = 28          # 글과 버튼이 시작하는 창 좌우 여백
BTN_H = 52        # 주 버튼 높이(모든 화면 공통)
RADIUS = 18       # 버튼·카드 모서리


def app_icon_path() -> str:
    return os.path.join(app_base_dir(), "assets", "app_icon.ico")


APP_ICON_PATH = app_icon_path()
SPINNER_MIN_SECONDS = 1.2  # 너무 빨리 끝나도 '정리하는 중' 모션이 잠깐은 보이도록


def round_rect(canvas: tk.Canvas, x1, y1, x2, y2, r, **kw):
    """(Pillow가 없을 때만 쓰는) 계단 모양이 생기는 기본 둥근 사각형."""
    r = max(0, min(r, (x2 - x1) / 2, (y2 - y1) / 2))
    pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
           x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return canvas.create_polygon(pts, smooth=True, splinesteps=24, **kw)


# ---------------------------------------------------------------- 부드러운 그림(안티앨리어싱)
# 도형을 4배 크기로 그린 뒤 줄여서 가장자리를 매끈하게 만듭니다. Pillow가 없으면 기본 그림으로 대신합니다.
try:
    from PIL import ImageDraw as _ImageDraw, ImageTk as _ImageTk  # type: ignore
    AA_AVAILABLE = PIL_AVAILABLE
except Exception:
    _ImageDraw = _ImageTk = None  # type: ignore
    AA_AVAILABLE = False
_SS = 4


def _rgb(color: str) -> Tuple[int, int, int]:
    color = color.lstrip("#")
    return int(color[0:2], 16), int(color[2:4], 16), int(color[4:6], 16)


def aa_photo(widget: tk.Misc, w: int, h: int, bg: str, paint, key=None):
    """paint(draw, s)로 그린 그림을 매끈하게 줄인 PhotoImage. key가 있으면 창마다 한 번만 그림."""
    w, h = max(1, int(w)), max(1, int(h))
    cache = None
    if key is not None:
        root = widget._root()
        cache = root.__dict__.setdefault("_aa_cache", {})
        full = (key, w, h, bg)
        if full in cache:
            return cache[full]
    image = Image.new("RGB", (w * _SS, h * _SS), _rgb(bg))
    paint(_ImageDraw.Draw(image), _SS)
    photo = _ImageTk.PhotoImage(image.resize((w, h), Image.LANCZOS), master=widget)
    if cache is not None:
        cache[full] = photo
    return photo


def _rr(d, s, box, r, fill=None, outline=None, width=0.0):
    x1, y1, x2, y2 = box
    d.rounded_rectangle([x1 * s, y1 * s, x2 * s - 1, y2 * s - 1], radius=r * s, fill=fill, outline=outline,
                        width=max(0, int(round(width * s))))


def _stroke(d, s, points, color, width, round_caps=True):
    pts = [(x * s, y * s) for x, y in points]
    d.line(pts, fill=color, width=int(round(width * s)), joint="curve")
    if round_caps:
        r = width * s / 2
        for x, y in (pts[0], pts[-1]):
            d.ellipse([x - r, y - r, x + r, y + r], fill=color)


def paint_icon(d, s, name: str, color: str, size: float) -> None:
    """선 아이콘: settings(조절 막대), close, folder, check, warn, plus, minus, back."""
    c, k = size / 2, size / 24
    w = 1.8 * k
    if name == "settings":
        for y, knob in ((8, 15), (16, 9)):
            _stroke(d, s, [(4 * k, y * k), (20 * k, y * k)], color, w)
            r = 2.6 * k
            d.ellipse([(knob * k - r) * s, (y * k - r) * s, (knob * k + r) * s, (y * k + r) * s], fill=color)
    elif name == "close":
        _stroke(d, s, [(7 * k, 7 * k), (17 * k, 17 * k)], color, w)
        _stroke(d, s, [(17 * k, 7 * k), (7 * k, 17 * k)], color, w)
    elif name in ("plus", "minus"):
        _stroke(d, s, [(7 * k, c), (17 * k, c)], color, w)
        if name == "plus":
            _stroke(d, s, [(c, 7 * k), (c, 17 * k)], color, w)
    elif name == "chevron":
        _stroke(d, s, [(10 * k, 7 * k), (15 * k, 12 * k), (10 * k, 17 * k)], color, w)
    elif name == "folder":
        _rr(d, s, (3 * k, 5 * k, 11 * k, 10 * k), 1.6 * k, fill=color)
        _rr(d, s, (3 * k, 7 * k, 21 * k, 19 * k), 2.2 * k, fill=color)


# ---------------------------------------------------------------- 입체 그림(v5.0)
# 왼쪽 위에서 빛이 온다고 보고, 솟은 모양은 왼쪽 위에 밝은 빛·오른쪽 아래에 그림자를, 파인 모양은 반대로 안쪽에 넣음.
SHADOW = 12       # 그림자가 번지는 자리(캔버스를 모양보다 이만큼 크게 잡음)
DISC = 112        # 끝·정리 중 화면의 볼록한 원 지름
TITLE_SIZE = 22   # 화면마다 하나뿐인 큰 글씨


def _mix(a: str, b: str, t: float) -> str:
    return "#%02X%02X%02X" % tuple(int(round(x + (y - x) * t)) for x, y in zip(_rgb(a), _rgb(b)))


def shape_mask(w: int, h: int, draw):
    """draw(d, s)로 흰색(255)으로 그린 모양을 매끈하게 줄인 흑백 그림."""
    big = Image.new("L", (int(w) * _SS, int(h) * _SS), 0)
    draw(_ImageDraw.Draw(big), _SS)
    return big.resize((int(w), int(h)), Image.LANCZOS)


def _moved(mask, dx: float, dy: float, blur: float, outside: int = 0):
    out = Image.new("L", mask.size, outside)
    out.paste(mask, (int(round(dx)), int(round(dy))))
    return out.filter(ImageFilter.GaussianBlur(blur))


def _shade(image, mask, color: str, strength: float) -> None:
    image.paste(_rgb(color), mask=mask.point(lambda v: int(v * strength)))


def raise_shape(image, T: Dict[str, object], mask, fill=None, depth: float = 1.0, bevel: bool = False) -> None:
    """모양을 종이 위로 솟게 그림. fill=(왼쪽 위 색, 오른쪽 아래 색)."""
    _shade(image, _moved(mask, -5 * depth, -5 * depth, 6 * depth), T["light"], T["light_a"])
    _shade(image, _moved(mask, 6 * depth, 7 * depth, 7.5 * depth), T["shade"], T["shade_a"])
    hi, lo = fill or (T["hi"], T["lo"])
    left, top, right, bottom = mask.getbbox() or (0, 0, 1, 1)
    down = Image.linear_gradient("L").resize((right - left, bottom - top), Image.BILINEAR)
    across = Image.linear_gradient("L").transpose(Image.TRANSPOSE).resize(down.size, Image.BILINEAR)
    slope = Image.blend(down, across, 0.5)
    body = Image.composite(Image.new("RGB", slope.size, _rgb(lo)), Image.new("RGB", slope.size, _rgb(hi)), slope)
    image.paste(body, (left, top), mask.crop((left, top, right, bottom)))
    if bevel:  # 버튼 가장자리의 가는 빛과 그늘
        inside = ImageChops.invert(mask)
        _shade(image, ImageChops.multiply(_moved(inside, 1, 1, 0.8, 255), mask), "#FFFFFF", 0.28)
        _shade(image, ImageChops.multiply(_moved(inside, -1, -2, 1.3, 255), mask), "#5A1A08", 0.35)


def sink_shape(image, T: Dict[str, object], mask, depth: float = 1.0) -> None:
    """모양을 종이 안으로 파이게 그림(안쪽에만 그림자)."""
    outside = ImageChops.invert(mask)
    _shade(image, ImageChops.multiply(_moved(outside, 5 * depth, 5 * depth, 5.5 * depth, 255), mask), T["shade"], T["shade_a"])
    _shade(image, ImageChops.multiply(_moved(outside, -5 * depth, -5 * depth, 5.5 * depth, 255), mask), T["light"], T["light_a"])


def soft_photo(widget: tk.Misc, w: int, h: int, bg: str, paint, key):
    """paint(image)로 그린 입체 그림. 같은 그림은 창마다 한 번만 만들고, 오래된 것은 버림."""
    w, h = max(1, int(w)), max(1, int(h))
    cache = widget._root().__dict__.setdefault("_soft_cache", {})
    full = (key, w, h, bg)
    if full not in cache:
        while len(cache) >= 80:
            cache.pop(next(iter(cache)))
        image = Image.new("RGB", (w, h), _rgb(bg))
        paint(image)
        cache[full] = _ImageTk.PhotoImage(image, master=widget)
    return cache[full]


def disc_photo(widget: tk.Misc, T: Dict[str, object], size: int, margin: int):
    """볼록한 원(정리 중·끝·인사말 그림의 바탕). 가운데는 고른 색이라 위에 그림을 얹기 쉬움."""
    if not AA_AVAILABLE:
        return None
    n = size + 2 * margin
    return soft_photo(widget, n, n, widget.cget("bg"), lambda im: raise_shape(im, T, shape_mask(
        n, n, lambda d, s: d.ellipse([margin * s, margin * s, (n - margin) * s - 1, (n - margin) * s - 1], fill=255)),
        fill=(T["soft"], T["soft"])), key=("disc", size))


def short_text(widget: tk.Misc, text: str, size: int, bold: bool, width: int) -> str:
    """한 줄에 안 들어가면 끝을 …로 줄임."""
    font = tkfont.Font(root=widget, family=UI_FONT, size=size, weight="bold" if bold else "normal")
    if font.measure(text) <= width:
        return text
    while text and font.measure(text + "…") > width:
        text = text[:-1]
    return text.rstrip() + "…"


class BigButton(tk.Canvas):
    """볼록한 주황 주 버튼. 그림자가 잘리지 않게 캔버스가 버튼보다 사방 SHADOW만큼 큼."""

    def __init__(self, parent, text: str, command, T: Dict[str, object], height: int = BTN_H, size: int = 11, reveal_ms: int = 0):
        super().__init__(parent, height=height + 2 * SHADOW, bg=parent.cget("bg"), highlightthickness=0, bd=0, cursor="hand2", takefocus=1)
        self.text, self.command, self.T, self.size = text, command, T, size
        self._hover = False
        self.enabled = True
        self._hidden = reveal_ms > 0  # 끝 화면에서 글 → 체크 → 버튼 순서로 보이게(누르는 것은 처음부터 됨)
        if self._hidden:
            job = self.after(reveal_ms, self._reveal)
            self.bind("<Destroy>", lambda _e: self.after_cancel(job))
        self.bind("<Configure>", lambda _e: self._draw())
        self.bind("<Enter>", lambda _e: self._set_hover(True))
        self.bind("<Leave>", lambda _e: self._set_hover(False))
        self.bind("<Button-1>", lambda _e: self.invoke())
        self.bind("<Return>", lambda _e: self.invoke())
        self.bind("<space>", lambda _e: self.invoke())

    def invoke(self):
        if self.enabled and callable(self.command):
            self.command()

    def _reveal(self):
        self._hidden = False
        self._draw()

    def _set_hover(self, flag):
        self._hover = flag
        self._draw()

    def _draw(self):
        self.delete("all")
        if self._hidden:
            return
        T, m = self.T, SHADOW
        w, h = max(10 + 2 * m, self.winfo_width()), max(10 + 2 * m, self.winfo_height())
        fill = T["btn_off"] if not self.enabled else T["btn_hover"] if self._hover else T["btn"]
        if AA_AVAILABLE:
            def paint(image):
                raise_shape(image, T, shape_mask(w, h, lambda d, s: _rr(d, s, (m, m, w - m, h - m), RADIUS, fill=255)),
                            fill=(_mix(fill, "#FFFFFF", 0.1), _mix(fill, "#000000", 0.1)), depth=0.7, bevel=True)
            self._img = soft_photo(self, w, h, self.cget("bg"), paint, key=("btn", fill))
            self.create_image(0, 0, image=self._img, anchor="nw")
        else:
            round_rect(self, m, m, w - m, h - m, RADIUS, fill=fill, outline="")
        self.create_text(w / 2, h / 2, text=self.text, fill=T["btn_fg"], font=(UI_FONT, self.size, "bold"))


class IconButton(tk.Canvas):
    """볼록한 동그란 아이콘 버튼(설정·닫기·더하기·빼기). size는 동그라미 지름, 캔버스는 그림자만큼 더 큼."""

    MARGIN = 9

    def __init__(self, parent, T: Dict[str, object], icon: str, command, size: int = 40, glyph: int = 20):
        n = size + 2 * self.MARGIN
        super().__init__(parent, width=n, height=n, bg=parent.cget("bg"), highlightthickness=0, bd=0, cursor="hand2")
        self.T, self.icon, self.command, self.size, self.glyph = T, icon, command, size, glyph
        self._hover = False
        self.bind("<Enter>", lambda _e: self._set(True))
        self.bind("<Leave>", lambda _e: self._set(False))
        self.bind("<Button-1>", lambda _e: self.command())
        self._draw()

    def _set(self, flag):
        self._hover = flag
        self._draw()

    def _draw(self):
        self.delete("all")
        T, m, g = self.T, self.MARGIN, self.glyph
        n = self.size + 2 * m
        color = T["fg"] if self._hover else T["muted"]
        if AA_AVAILABLE:
            def paint(image):
                raise_shape(image, T, shape_mask(n, n, lambda d, s: d.ellipse([m * s, m * s, (n - m) * s - 1, (n - m) * s - 1], fill=255)), depth=0.5)
                off = (n - g) / 2
                image.paste(_rgb(color), mask=shape_mask(n, n, lambda d, s: paint_icon(_OffsetDraw(d, off * s), s, self.icon, 255, g)))
            self._img = soft_photo(self, n, n, self.cget("bg"), paint, key=("icon", self.icon, color, g, T["hi"]))
            self.create_image(0, 0, image=self._img, anchor="nw")
        else:
            self.create_oval(m, m, n - m, n - m, fill=T["soft"], outline=T["lo"])
            text = {"settings": "⚙", "close": "✕", "plus": "+", "minus": "−"}.get(self.icon, "?")
            self.create_text(n / 2, n / 2, text=text, fill=color, font=(UI_FONT, 12))


class _OffsetDraw:
    """ImageDraw를 (dx, dy)만큼 옮겨 그리는 얇은 감싸개(아이콘 가운데 맞춤용)."""

    def __init__(self, draw, dx, dy=None):
        self.d, self.dx, self.dy = draw, dx, dx if dy is None else dy

    def _shift(self, xy):
        if xy and isinstance(xy[0], (tuple, list)):
            return [(x + self.dx, y + self.dy) for x, y in xy]
        out = list(xy)
        for i in range(0, len(out), 2):
            out[i] += self.dx
            out[i + 1] += self.dy
        return out

    def line(self, xy, **kw):
        return self.d.line(self._shift(xy), **kw)

    def ellipse(self, xy, **kw):
        return self.d.ellipse(self._shift(xy), **kw)

    def rounded_rectangle(self, xy, **kw):
        return self.d.rounded_rectangle(self._shift(xy), **kw)

    def polygon(self, xy, **kw):
        return self.d.polygon(self._shift(xy), **kw)


class Spinner(tk.Canvas):
    """'정리하는 중' 회전 모션: 볼록한 원 위로 끝이 둥근 주황 호가 늘었다 줄며 돌아감."""

    MARGIN = 20

    def __init__(self, parent, T: Dict[str, object], size: int = DISC):
        n = size + 2 * self.MARGIN
        super().__init__(parent, width=n, height=n, bg=parent.cget("bg"), highlightthickness=0, bd=0)
        self.T, self.size = T, size
        self.angle = 90
        self.extent = 70
        self._job = None
        self._grow = 1
        self._base = disc_photo(self, T, size, self.MARGIN)

    def start(self):
        if self._job is None:
            self._tick()

    def stop(self):
        if self._job is not None:
            try:
                self.after_cancel(self._job)
            except Exception:
                pass
            self._job = None

    def _tick(self):
        self.angle = (self.angle - 7) % 360
        self.extent += 2 * self._grow
        if self.extent >= 250 or self.extent <= 40:
            self._grow *= -1
        n, wdt, r = self.size + 2 * self.MARGIN, 5, 26
        c = n / 2
        self.delete("all")
        if AA_AVAILABLE:
            self.create_image(0, 0, image=self._base, anchor="nw")
            start, end, z = -self.angle, -self.angle + self.extent, 2 * r + 2  # 움직이는 부분만 작게 다시 그림

            def paint(d, s):
                box = [s, s, (z - 1) * s, (z - 1) * s]
                d.ellipse(box, outline=self.T["track"], width=int(wdt * s))
                d.arc(box, start=start, end=end, fill=self.T["mark"], width=int(wdt * s))
                rr = r - wdt / 2  # 호 양 끝을 둥글게
                for a in (start, end):
                    x, y = z / 2 + rr * math.cos(math.radians(a)), z / 2 + rr * math.sin(math.radians(a))
                    d.ellipse([(x - wdt / 2) * s, (y - wdt / 2) * s, (x + wdt / 2) * s, (y + wdt / 2) * s], fill=self.T["mark"])
            self._img = aa_photo(self, z, z, self.T["soft"], paint)
            self.create_image(c, c, image=self._img)
        else:
            self.create_oval(c - r, c - r, c + r, c + r, outline=self.T["track"], width=wdt)
            self.create_arc(c - r, c - r, c + r, c + r, start=self.angle, extent=-self.extent, style="arc", outline=self.T["mark"], width=wdt)
        self._job = self.after(16, self._tick)


class StatusMark(tk.Canvas):
    """끝 표시: 볼록한 원 위에 체크(ok) / 느낌표(warn)가 그려지듯 나타남."""

    MARGIN = 20

    def __init__(self, parent, T: Dict[str, object], kind: str = "ok", size: int = DISC):
        n = size + 2 * self.MARGIN
        super().__init__(parent, width=n, height=n, bg=parent.cget("bg"), highlightthickness=0, bd=0)
        self.T, self.kind, self.size = T, kind, size
        self._base = disc_photo(self, T, size, self.MARGIN)
        self.scale = 0.0
        self._draw()
        self._job = self.after(180, self._pop)
        self.bind("<Destroy>", lambda _e: self.after_cancel(self._job))

    def _pop(self):
        self.scale = min(1.0, self.scale + 0.1)
        self._draw()
        if self.scale < 1.0:
            self._job = self.after(16, self._pop)

    def _draw(self):
        self.delete("all")
        T, z = self.T, 60
        c = (self.size + 2 * self.MARGIN) / 2
        ink = T["mark"] if self.kind == "ok" else T["warn"]
        if not AA_AVAILABLE:
            self.create_oval(c - self.size / 2, c - self.size / 2, c + self.size / 2, c + self.size / 2, fill=T["soft"], outline=T["lo"])
            self.create_text(c, c, text="✓" if self.kind == "ok" else "!", fill=ink, font=(UI_FONT, 26, "bold"))
            return
        self.create_image(0, 0, image=self._base, anchor="nw")
        t = self.scale
        if t <= 0:
            return

        def paint(d, s):
            if self.kind == "ok":  # 짧은 획을 먼저, 이어서 긴 획
                a, b, e = (14, 31), (25, 42), (46, 18)
                k = min(1.0, t / 0.35)
                points = [a, (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)]
                if t > 0.35:
                    k = (t - 0.35) / 0.65
                    points = [a, b, (b[0] + (e[0] - b[0]) * k, b[1] + (e[1] - b[1]) * k)]
                _stroke(d, s, points, ink, 5.4)
            else:
                _stroke(d, s, [(30, 13), (30, 13 + 20 * t)], ink, 5.4)
                d.ellipse([26.6 * s, 41 * s, 33.4 * s, 47.8 * s], fill=ink)
        self._img = aa_photo(self, z, z, T["soft"], paint)
        self.create_image(c, c, image=self._img)


def folder_mask(w: int, h: int, x: float, y: float, fw: float):
    """폴더 모양(왼쪽 위 이름표가 솟은 모양). fw는 폴더 너비, 높이는 0.8배."""
    k = fw / 100

    def draw(d, s):
        d = _OffsetDraw(d, x * s, y * s)
        _rr(d, s, (0, 0, 42 * k, 40 * k), 9 * k, fill=255)
        d.polygon([(px * k * s, py * k * s) for px, py in ((30, 0), (35, 0.3), (39, 2), (42, 4.6), (47, 11), (52, 14), (52, 40), (30, 40))], fill=255)
        _rr(d, s, (0, 11 * k, 100 * k, 80 * k), 9 * k, fill=255)
        d.polygon([(0, 9 * k * s), (20 * k * s, 9 * k * s), (20 * k * s, 40 * k * s), (0, 40 * k * s)], fill=255)
    return shape_mask(w, h, draw)


class FolderArt(tk.Canvas):
    """종이 위로 솟은 큰 폴더. 남는 자리에 맞춰 크기가 바뀌고, 창이 아주 낮으면 그리지 않음."""

    def __init__(self, parent, T: Dict[str, object], biggest: int = 230):
        super().__init__(parent, bg=parent.cget("bg"), highlightthickness=0, bd=0, height=10)
        self.T, self.biggest = T, biggest
        self.bind("<Configure>", lambda _e: self._draw())

    def _draw(self):
        self.delete("all")
        w, h = self.winfo_width(), self.winfo_height()
        fw = min(self.biggest, w * 0.62, (h - 44) / 0.8)
        if fw < 60:
            return
        x, y = w - PAD - 6 - fw, (h - fw * 0.8) / 2
        if AA_AVAILABLE:
            self._img = soft_photo(self, w, h, self.cget("bg"), lambda im: raise_shape(im, self.T, folder_mask(w, h, x, y, fw)), key=("folder", int(fw)))
            self.create_image(0, 0, image=self._img, anchor="nw")
        else:
            round_rect(self, x, y, x + fw, y + fw * 0.8, 16, fill=self.T["lo"], outline="")


class DropArea(tk.Canvas):
    """처음 화면: 큰 글씨 안내 + 오른쪽으로 살짝 넘어가는 볼록한 큰 폴더. 어디를 눌러도 폴더 고르기."""

    def __init__(self, parent, T: Dict[str, object], command):
        super().__init__(parent, bg=parent.cget("bg"), highlightthickness=0, bd=0, cursor="hand2")
        self.T, self.command = T, command
        self._hover = False
        self.bind("<Configure>", lambda _e: self._draw())
        self.bind("<Button-1>", lambda _e: self.command())
        self.bind("<Enter>", lambda _e: self._set(True))
        self.bind("<Leave>", lambda _e: self._set(False))

    def _set(self, flag):
        self._hover = flag
        self._draw()

    def _draw(self):
        self.delete("all")
        T = self.T
        w, h = max(40, self.winfo_width()), max(40, self.winfo_height())
        fw = min(w * 0.76, (h - 158) / 0.8, 520)
        x, y = w - fw * 0.76, 142 - (4 if self._hover else 0)  # 마우스를 올리면 폴더가 살짝 떠오름
        if fw >= 60:
            if AA_AVAILABLE:
                self._img = soft_photo(self, w, h, self.cget("bg"),
                                       lambda im: raise_shape(im, T, folder_mask(w, h, x, y, fw), depth=1.25 if self._hover else 1.0),
                                       key=("drop", self._hover))
                self.create_image(0, 0, image=self._img, anchor="nw")
            else:
                round_rect(self, x, y, x + fw, y + fw * 0.8, 20, fill=T["lo"], outline="")
        self.create_text(PAD + 2, 2, text="현장 폴더를\n여기에 놓으세요", fill=T["fg"], font=(UI_FONT, TITLE_SIZE, "bold"), anchor="nw")
        hint = "눌러서 골라도 돼요" if DND_AVAILABLE else "눌러서 폴더를 고르세요"
        self.create_text(PAD + 2, 98, text=hint, fill=T["muted"], font=(UI_FONT, 10), anchor="nw")


class Segmented(tk.Canvas):
    """파인 홈 안에서 고른 항목만 볼록하게 솟아 보이는 선택 버튼."""

    H = 36

    def __init__(self, parent, T: Dict[str, object], variable, options: List[Tuple[str, object]]):
        self.T, self.variable, self.options = T, variable, options
        self.font = tkfont.Font(family=UI_FONT, size=9)
        self.bold = tkfont.Font(family=UI_FONT, size=9, weight="bold")
        self.widths = [self.bold.measure(label) + 22 for label, _v in options]
        super().__init__(parent, width=sum(self.widths) + 8, height=self.H, bg=parent.cget("bg"), highlightthickness=0, bd=0, cursor="hand2")
        self.bind("<Button-1>", self._click)
        self._draw()

    def _click(self, event):
        x = 4
        for (label, value), width in zip(self.options, self.widths):
            if x <= event.x < x + width:
                self.variable.set(value)
                self._draw()
                return
            x += width

    def _draw(self):
        self.delete("all")
        T = self.T
        w, h = sum(self.widths) + 8, self.H
        sel = next((i for i, (_l, v) in enumerate(self.options) if self.variable.get() == v), -1)
        if AA_AVAILABLE:
            def paint(image):
                sink_shape(image, T, shape_mask(w, h, lambda d, s: _rr(d, s, (0, 0, w, h), 13, fill=255)), depth=0.45)
                if sel >= 0:
                    x = 4 + sum(self.widths[:sel])
                    raise_shape(image, T, shape_mask(w, h, lambda d, s: _rr(d, s, (x, 4, x + self.widths[sel], h - 4), 10, fill=255)), depth=0.25)
            self._img = soft_photo(self, w, h, self.cget("bg"), paint, key=("seg", tuple(self.widths), sel))
            self.create_image(0, 0, image=self._img, anchor="nw")
        else:
            round_rect(self, 0, 0, w, h, 13, fill=T["track"], outline="")
        x = 4
        for i, ((label, _value), width) in enumerate(zip(self.options, self.widths)):
            on = i == sel
            self.create_text(x + width / 2, h / 2, text=label, fill=T["fg"] if on else T["muted"], font=self.bold if on else self.font)
            x += width


class RoundPanel(tk.Canvas):
    """위젯을 담는 둥근 판(.inner에 위젯을 넣음). raised=True면 볼록한 카드, 아니면 글을 적는 파인 칸.
    expand=True면 주어진 크기를 채우고, 아니면 안쪽 위젯 높이에 맞춤."""

    def __init__(self, parent, T: Dict[str, object], radius: int = 16, pad: int = 8, expand: bool = False, raised: bool = False):
        super().__init__(parent, bg=parent.cget("bg"), highlightthickness=0, bd=0, height=60)
        self.T, self.radius, self.expand, self.raised = T, radius, expand, raised
        self.edge = SHADOW + 4 if raised else 0
        self.pad = pad + self.edge
        self.inner = tk.Frame(self, bg=T["soft"] if raised else parent.cget("bg"))
        self._win = self.create_window(self.pad, self.pad, window=self.inner, anchor="nw")
        self.bind("<Configure>", self._layout)
        if not expand:
            self.inner.bind("<Configure>", self._fit)

    def _fit(self, _e=None):
        want = self.inner.winfo_reqheight() + 2 * self.pad
        if int(self.cget("height")) != want:
            self.configure(height=want)

    def _layout(self, _e=None):
        w, h, T, e = self.winfo_width(), self.winfo_height(), self.T, self.edge
        if w < 2 * self.pad + 4 or h < 2 * self.pad + 4:  # 아직 자리가 안 잡힘
            return
        self.delete("bg")
        if AA_AVAILABLE:
            def paint(image):
                mask = shape_mask(w, h, lambda d, s: _rr(d, s, (e, e, w - e, h - e), self.radius, fill=255))
                if self.raised:
                    raise_shape(image, T, mask, fill=(T["soft"], T["soft"]))
                else:
                    sink_shape(image, T, mask, depth=0.5)
            self._img = soft_photo(self, w, h, self.cget("bg"), paint, key=("panel", self.raised, self.radius))
            self.create_image(0, 0, image=self._img, anchor="nw", tags="bg")
        else:
            round_rect(self, e, e, w - e, h - e, self.radius, fill=T["soft"], outline=T["lo"], tags="bg")
        self.tag_lower("bg")
        self.itemconfigure(self._win, width=w - 2 * self.pad)
        if self.expand:
            self.itemconfigure(self._win, height=h - 2 * self.pad)


class RowCard(tk.Canvas):
    """되돌리기 목록 한 줄: 볼록한 카드 + 제목 + 작은 설명 + 오른쪽 화살표."""

    def __init__(self, parent, T: Dict[str, object], title: str, sub: str, command, height: int = 68):
        super().__init__(parent, height=height, bg=parent.cget("bg"), highlightthickness=0, bd=0, cursor="hand2")
        self.T, self.title, self.sub, self.command = T, title, sub, command
        self._hover = False
        self.bind("<Configure>", lambda _e: self._draw())
        self.bind("<Enter>", lambda _e: self._set(True))
        self.bind("<Leave>", lambda _e: self._set(False))
        self.bind("<Button-1>", lambda _e: self.command())

    def _set(self, flag):
        self._hover = flag
        self._draw()

    def _draw(self):
        self.delete("all")
        T, mx, my = self.T, SHADOW, 7
        w, h = max(60, self.winfo_width()), max(30, self.winfo_height())
        ink = T["fg"] if self._hover else T["muted"]
        if AA_AVAILABLE:
            def paint(image):
                raise_shape(image, T, shape_mask(w, h, lambda d, s: _rr(d, s, (mx, my, w - mx, h - my), RADIUS, fill=255)), depth=0.5)
                image.paste(_rgb(ink), mask=shape_mask(w, h, lambda d, s: paint_icon(
                    _OffsetDraw(d, (w - mx - 32) * s, (h / 2 - 9) * s), s, "chevron", 255, 18)))
            self._img = soft_photo(self, w, h, self.cget("bg"), paint, key=("row", ink))
            self.create_image(0, 0, image=self._img, anchor="nw")
        else:
            round_rect(self, mx, my, w - mx, h - my, RADIUS, fill=T["soft"], outline=T["lo"])
        self.create_text(mx + 18, h / 2 - 10, text=short_text(self, self.title, 10, True, w - 2 * mx - 60), fill=T["fg"], font=(UI_FONT, 10, "bold"), anchor="w")
        self.create_text(mx + 18, h / 2 + 10, text=self.sub, fill=T["muted"], font=(UI_FONT, 9), anchor="w")


def set_dark_titlebar(root: tk.Misc, dark: bool) -> None:
    """윈도우 제목 표시줄도 블랙 화면일 때 어둡게(Windows 10 2004 이상)."""
    if not sys.platform.startswith("win"):
        return
    try:
        import ctypes
        root.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(root.winfo_id())
        value = ctypes.c_int(1 if dark else 0)
        for attribute in (20, 19):
            if ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, attribute, ctypes.byref(value), ctypes.sizeof(value)) == 0:
                break
        # 제목 표시줄을 바로 다시 그리게 함(테두리 다시 계산 + 비활성→활성 신호)
        ctypes.windll.user32.SetWindowPos(hwnd, 0, 0, 0, 0, 0, 0x0001 | 0x0002 | 0x0004 | 0x0020)
        ctypes.windll.user32.RedrawWindow(hwnd, None, None, 0x0400 | 0x0001 | 0x0100)  # RDW_FRAME|INVALIDATE|UPDATENOW
        active = ctypes.windll.user32.GetForegroundWindow() == hwnd
        ctypes.windll.user32.SendMessageW(hwnd, 0x0086, 0 if active else 1, 0)  # WM_NCACTIVATE
        ctypes.windll.user32.SendMessageW(hwnd, 0x0086, 1 if active else 0, 0)
    except Exception:
        pass


def find_latest_manifest(folder: str) -> str:
    """정리된 현장 폴더 안의 가장 최근 복구 기록(classification_manifest_*.json)."""
    try:
        names = [n for n in os.listdir(folder) if n.startswith(MANIFEST_PREFIX) and n.endswith(".json")]
    except Exception:
        return ""
    if not names:
        return ""
    return os.path.join(folder, sorted(names)[-1])


HISTORY_FILE = "undo_history.json"
HISTORY_LIMIT = 60
HISTORY_SHOW = 6


def history_path() -> str:
    """작업 기록 목록 파일(프로그램 폴더). 고객 사진은 들어가지 않고 폴더·기록 파일 경로만 저장."""
    return os.path.join(app_base_dir(), HISTORY_FILE)


def load_history() -> List[Dict[str, object]]:
    try:
        with open(history_path(), "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        return []
    return [e for e in data if isinstance(e, dict) and e.get("manifest")] if isinstance(data, list) else []


def _same_path(a: object, b: object) -> bool:
    return os.path.normcase(os.path.normpath(str(a or ""))) == os.path.normcase(os.path.normpath(str(b or "")))


def add_history(manifest: str, folders: List[str], photo_count: int = 0, video_count: int = 0) -> None:
    """정리 1건을 기록 목록에 추가(실패해도 정리 결과에는 영향 없음)."""
    if not manifest:
        return
    try:
        entries = [e for e in load_history() if not _same_path(e.get("manifest"), manifest)]
        entries.append({"manifest": os.path.normpath(manifest), "folders": [os.path.normpath(f) for f in folders if f],
                        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "photo_count": int(photo_count),
                        "video_count": int(video_count), "restored": False})
        atomic_write_json(history_path(), entries[-HISTORY_LIMIT:])
    except Exception:
        pass


def mark_history_restored(manifest: str) -> None:
    try:
        entries = load_history()
        hit = False
        for e in entries:
            if _same_path(e.get("manifest"), manifest):
                e["restored"] = True
                e["restored_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                hit = True
        if hit:
            atomic_write_json(history_path(), entries)
    except Exception:
        pass


def undoable_history() -> List[Dict[str, object]]:
    """되돌릴 수 있는 작업: 아직 안 되돌렸고 기록 파일이 그 자리에 있는 것, 최신순."""
    return [e for e in reversed(load_history()) if not e.get("restored") and os.path.isfile(str(e.get("manifest")))]


# ---------------------------------------------------------------- 개선 요청
FEEDBACK_URL = "https://script.google.com/macros/s/AKfycbyJFD2uYtQNssKmDwtiOu2qSMWWhjPD_gs1kl3UXFe-SI8ni9DmeeJ5x5cGyJxJHu20Vg/exec"  # 구글 Apps Script 웹 앱 주소(설치 후 채움). 환경변수 PVC_FEEDBACK_URL이 있으면 그것을 씀
ADMIN_SHEET_URL = "https://docs.google.com/spreadsheets/d/1X9Qkp3zdfi2F-HxQ7qM--YPf8qmeXNGqlyuOv9o2ce4/edit?gid=300756976#gid=300756976"  # 개선 요청 구글 시트 주소(관리자 PC에서만 버튼으로 보임)
FEEDBACK_PROFILE_FILE = "feedback_profile.json"
FEEDBACK_OUTBOX_FILE = "feedback_outbox.json"
FEEDBACK_MAX = 2000


def feedback_url() -> str:
    return os.environ.get("PVC_FEEDBACK_URL", "").strip() or FEEDBACK_URL


def _read_json_file(path: str, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, type(default)) else default
    except Exception:
        return default


def feedback_profile() -> Dict[str, object]:
    """이 PC의 무작위 번호·이름·관리자 여부. 처음이면 번호를 만들어 저장."""
    path = os.path.join(app_base_dir(), FEEDBACK_PROFILE_FILE)
    profile = _read_json_file(path, {})
    if not profile.get("client_id"):
        import uuid
        profile["client_id"] = uuid.uuid4().hex[:12]
        try:
            atomic_write_json(path, profile)
        except Exception:
            pass
    return profile


def save_feedback_profile(**changes) -> None:
    profile = feedback_profile()
    profile.update(changes)
    try:
        atomic_write_json(os.path.join(app_base_dir(), FEEDBACK_PROFILE_FILE), profile)
    except Exception:
        pass


def is_admin() -> bool:
    return feedback_profile().get("admin") is True



# ------------------------------------------------------------------ 바탕화면 바로가기 (v4.5)
SHORTCUT_TITLE = "현장 사진 분류기"
DOWNLOAD_PAGE = "https://github.com/rescueparamedic/field-photo-classifier/releases/latest"
INSTALLED_EXE_NAME = "FieldPhotoClassifier.exe"


def launcher_exe() -> str:
    """이 프로그램을 켠 설치 파일(exe) 위치. 파이썬으로 직접 켠 경우(관리자 PC)는 빈 값."""
    override = os.environ.get("PVC_LAUNCHER_EXE", "").strip()  # 테스트용
    if override:
        return override
    if getattr(sys, "frozen", False) and sys.platform.startswith("win"):
        return sys.executable
    return ""


def desktop_dir() -> str:
    override = os.environ.get("PVC_DESKTOP_DIR", "").strip()  # 테스트용
    if override:
        return override
    try:
        import ctypes
        buf = ctypes.create_unicode_buffer(260)
        if ctypes.windll.shell32.SHGetFolderPathW(None, 0x10, None, 0, buf) == 0 and buf.value:  # 실제 바탕화면(OneDrive로 옮겨진 경우 포함)
            return buf.value
    except Exception:
        pass
    return os.path.join(os.path.expanduser("~"), "Desktop")


def _same_file(a: str, b: str) -> bool:
    try:
        return os.path.normcase(os.path.abspath(a)) == os.path.normcase(os.path.abspath(b)) or os.path.samefile(a, b)
    except OSError:
        return False


def install_exe_copy(src: str) -> str:
    """exe를 사용자 폴더에 복사(새 설치 파일이면 교체)하고 바로가기가 가리킬 경로를 돌려줌."""
    target = os.path.join(app_base_dir(), INSTALLED_EXE_NAME)
    if _same_file(src, target):
        return target
    try:
        if os.path.isfile(target):
            a, b = os.stat(src), os.stat(target)
            if a.st_mtime <= b.st_mtime:  # 다운로드 폴더에 남은 예전 설치 파일로 켜도 새것을 덮어쓰지 않음
                return target
        tmp = target + ".new"
        shutil.copy2(src, tmp)
        os.replace(tmp, target)
        return target
    except Exception:
        return target if os.path.isfile(target) else src


def _powershell(script: str, env_extra: Dict[str, str]) -> str:
    env = dict(os.environ, **env_extra)
    flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    done = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script], env=env,
                          capture_output=True, timeout=30, creationflags=flags)
    return done.stdout.decode("utf-8", "replace").strip()


def shortcut_target(lnk: str) -> str:
    try:
        return _powershell("[Console]::OutputEncoding=[Text.Encoding]::UTF8;"
                           "(New-Object -ComObject WScript.Shell).CreateShortcut($env:PVC_LNK).TargetPath", {"PVC_LNK": lnk})
    except Exception:
        return ""


def write_shortcut(lnk: str, target: str) -> bool:
    script = ("$s=(New-Object -ComObject WScript.Shell).CreateShortcut($env:PVC_LNK);"
              "$s.TargetPath=$env:PVC_TGT;$s.WorkingDirectory=(Split-Path $env:PVC_TGT);"
              "$s.IconLocation=$env:PVC_ICON+',0';$s.Description=$env:PVC_DESC;$s.Save()")
    try:
        if os.path.isfile(lnk):
            os.remove(lnk)
        _powershell(script, {"PVC_LNK": lnk, "PVC_TGT": target, "PVC_DESC": SHORTCUT_TITLE, "PVC_ICON": shortcut_icon_path() or target})
    except Exception:
        return False
    return os.path.isfile(lnk)


def make_desktop_shortcut(auto: bool = False) -> str:
    """바탕화면 바로가기 만들기. 결과: made / exists / no_exe / failed.
    auto=True(처음 실행): 같은 이름이 이미 있으면 건드리지 않음.
    버튼: 우리 exe를 가리키거나 깨진 바로가기는 새로 고치고, 다른 프로그램(관리자용 등)을 가리키면 이름을 달리해 만듦."""
    exe = launcher_exe()
    if not exe or not os.path.isfile(exe):
        return "no_exe"
    target = install_exe_copy(exe)
    desktop = desktop_dir()
    lnk = os.path.join(desktop, SHORTCUT_TITLE + ".lnk")
    if os.path.isfile(lnk):
        if auto:
            return "exists"
        current = shortcut_target(lnk)
        ours = bool(current) and (_same_file(current, target) or os.path.basename(current).lower() == INSTALLED_EXE_NAME.lower())
        if current and os.path.isfile(current) and not ours:
            lnk = os.path.join(desktop, SHORTCUT_TITLE + " (자동 업데이트).lnk")
    try:
        os.makedirs(desktop, exist_ok=True)
    except Exception:
        pass
    return "made" if write_shortcut(lnk, target) else "failed"


def auto_shortcut_once() -> str:
    """설치 파일로 처음 켰을 때 한 번만 바로가기를 만듦. 이미 했거나 관리자 PC면 건너뜀."""
    exe = launcher_exe()
    if not exe or is_admin():
        return "skip"
    profile = feedback_profile()
    if profile.get("shortcut_auto_done"):
        install_exe_copy(exe)  # 새 설치 파일로 켰다면 바로가기가 가리키는 exe도 새것으로
        return "skip"
    result = make_desktop_shortcut(auto=True)
    if result in ("made", "exists"):
        save_feedback_profile(shortcut_auto_done=True)
    return result


# ------------------------------------------------------------------ 아이콘 자동 교체 (v4.6)
# assets/app_icon.ico와 같은 그림. 직접 고치지 말고 tools/make_icon.py를 실행하면 새로 들어감
APP_ICON_B64 = """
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
"""


def _write_if_changed(path: str, data: bytes) -> bool:
    try:
        with open(path, "rb") as fh:
            if fh.read() == data:
                return True
    except OSError:
        pass
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = path + ".new"
        with open(tmp, "wb") as fh:
            fh.write(data)
        os.replace(tmp, path)
        return True
    except OSError:
        return False


def ensure_app_icon() -> None:
    """설치해서 쓰는 PC의 창 아이콘을 이 버전의 그림으로 맞춤(관리자 PC의 프로젝트 폴더는 건드리지 않음)."""
    if os.environ.get("PVC_DATA_DIR", "").strip():
        _write_if_changed(app_icon_path(), base64.b64decode(APP_ICON_B64))


def shortcut_icon_path() -> str:
    """바로가기용 아이콘 파일. 그림이 바뀌면 파일 이름도 바뀌어서 윈도우가 기억해 둔 옛 그림을 쓰지 않음."""
    data = base64.b64decode(APP_ICON_B64)
    path = os.path.join(app_base_dir(), "assets", f"shortcut_{hashlib.sha256(data).hexdigest()[:8]}.ico")
    return os.path.abspath(path) if _write_if_changed(path, data) else ""


def refresh_shortcut_icons() -> str:
    """이미 있는 바탕화면 바로가기의 그림을 새것으로. 그림이 바뀐 뒤 한 번만 실행. 결과: skip / done / failed."""
    if not launcher_exe():
        return "skip"
    icon = shortcut_icon_path()
    if not icon:
        return "failed"
    if feedback_profile().get("shortcut_icon") == os.path.basename(icon):
        return "skip"
    script = ("$ErrorActionPreference='Stop';$sh=New-Object -ComObject WScript.Shell;"
              "Get-ChildItem -LiteralPath $env:PVC_DESK -Filter *.lnk|ForEach-Object{$l=$sh.CreateShortcut($_.FullName);"
              "if($l.TargetPath -and (Split-Path $l.TargetPath -Leaf) -eq $env:PVC_EXE){"
              "$i=$l.IconLocation -replace ',-?\\d+$','';"
              "if(-not $i -or (Split-Path $i -Leaf) -eq $env:PVC_EXE -or $i -like '*\\assets\\shortcut_*.ico'){"
              "$l.IconLocation=$env:PVC_ICON+',0';$l.Save()}}};'OK'")
    try:
        if _powershell(script, {"PVC_DESK": desktop_dir(), "PVC_EXE": INSTALLED_EXE_NAME, "PVC_ICON": icon}) != "OK":
            return "failed"
    except Exception:
        return "failed"
    save_feedback_profile(shortcut_icon=os.path.basename(icon))
    return "done"


def shortcut_startup() -> None:
    auto_shortcut_once()
    refresh_shortcut_icons()


def _outbox_path() -> str:
    return os.path.join(app_base_dir(), FEEDBACK_OUTBOX_FILE)


def load_outbox() -> List[Dict[str, object]]:
    return [x for x in _read_json_file(_outbox_path(), []) if isinstance(x, dict)]


def _post_feedback(item: Dict[str, object], timeout: float = 15) -> bool:
    url = feedback_url()
    if not url:
        return False
    import urllib.request
    body = json.dumps(item, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(url, data=body, headers={"Content-Type": "text/plain; charset=utf-8",
                                                               "User-Agent": "FieldPhotoClassifier"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            answer = json.loads(response.read().decode("utf-8", "replace") or "{}")
        return bool(answer.get("ok"))
    except Exception:
        return False


def make_feedback(text: str, name: str = "") -> Dict[str, object]:
    return {"app": "FieldPhotoClassifier", "text": str(text).strip()[:FEEDBACK_MAX], "name": str(name).strip()[:40],
            "version": APP_VERSION, "client_id": str(feedback_profile().get("client_id", "")),
            "sent_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}


_OUTBOX_LOCK = threading.Lock()


def send_feedback(item: Dict[str, object]) -> bool:
    """바로 보내 보고, 실패하면 보관함에 넣음. 보냈으면 True."""
    if _post_feedback(item):
        return True
    with _OUTBOX_LOCK:
        box = load_outbox()
        box.append(item)
        atomic_write_json(_outbox_path(), box[-200:])
    return False


def flush_outbox() -> int:
    """보관함에 남은 요청을 다시 보냄. 보낸 개수를 돌려줌."""
    with _OUTBOX_LOCK:
        box = load_outbox()
        if not box or not feedback_url():
            return 0
        left = [item for item in box if not _post_feedback(item)]
        if len(left) != len(box):
            if left:
                atomic_write_json(_outbox_path(), left)
            else:
                try:
                    os.remove(_outbox_path())
                except OSError:
                    pass
        return len(box) - len(left)


# ------------------------------------------------------------------ 시작 인사말 (v4.9)
GREETING_FILE = "greeting.json"          # 날씨 지역, 최근 문구, 최근 날씨(이 PC에만 저장)
GREETING_REMEMBER = 14                   # 최근에 나온 문구는 다시 고르지 않음
GREETING_WAIT_SECONDS = 1.3              # 날씨를 이만큼만 기다리고, 늦으면 날씨 없이 인사
WEATHER_CACHE_MINUTES = 40
WEATHER_URL = "https://www.weather.go.kr/w/rss/dfs/hr1-forecast.do?zone={}"  # 기상청 공개 동네예보(가입·비용 없음)
# 지역: (기상청 번호, 응답에 들어 있어야 할 지역 이름). 번호가 틀리면 기상청이 서울 날씨를 주므로 이름까지 확인
WEATHER_REGIONS = {
    "서울": ("1114055000", "서울특별시 중구"), "경기": ("4111573000", "경기도 수원"), "인천": ("2820051000", "인천광역시"),
    "강원": ("5111060000", "강원특별자치도 춘천"), "충북": ("4311152500", "충청북도 청주"), "충남": ("4413358000", "충청남도 천안"),
    "대전": ("3017064000", "대전광역시"), "세종": ("3611055000", "세종특별자치시"), "전북": ("5211356000", "전북특별자치도 전주"),
    "광주": ("1227051000", "남구 양림동"), "전남": ("1211051000", "목포시"), "경북": ("4711156000", "경상북도 포항"),
    "경남": ("4812351000", "경상남도 창원"), "대구": ("2711059500", "대구광역시"), "부산": ("2647061000", "부산광역시"),
    "울산": ("3114056000", "울산광역시"), "제주": ("5011059000", "제주특별자치도"),
}

GREETING_TITLES = {
    "dawn": ["대표님, 일찍 나오셨네요!", "새벽을 여는 대표님, 멋지세요!", "대표님의 부지런함에 박수를!", "좋은 새벽이에요, 대표님~",
             "남들보다 한발 먼저, 역시 대표님!", "오늘도 1등으로 출발하셨네요!"],
    "morning": ["대표님 오늘도 즐겁게 시작하세요^^!", "좋은 아침이에요, 대표님!", "대표님, 오늘도 기분 좋게 출발~!", "활기찬 아침이에요, 대표님!",
                "오늘도 멋진 하루 되세요, 대표님!", "대표님, 오늘은 좋은 일만 가득!", "상쾌하게 시작해요, 대표님^^", "대표님 오셨네요! 오늘도 힘차게!"],
    "lunch": ["대표님, 점심은 맛있게 드셨어요?", "대표님, 든든하게 드시고 힘내세요!", "벌써 점심때네요, 대표님^^", "대표님, 오전도 멋지게 해내셨어요!",
              "맛있는 점심이 최고의 보약이죠!", "잠깐 쉬어 가세요, 대표님~"],
    "afternoon": ["대표님, 남은 시간도 화이팅하세요!", "오후도 힘차게 가볼까요, 대표님!", "대표님, 오늘도 정말 잘하고 계세요!", "조금만 더 힘내세요, 대표님^^",
                  "대표님, 시원한 음료 한 잔 어떠세요?", "좋은 오후예요, 대표님!", "대표님 손길에 집이 또 좋아졌네요!"],
    "evening": ["오늘도 고생 많으셨어요, 대표님~", "대표님, 오늘 하루도 최고였어요!", "수고하셨어요, 대표님^^", "대표님, 오늘도 멋지게 해내셨네요!",
                "하루 마무리, 저도 도와드릴게요!", "대표님 덕분에 오늘도 한 집이 웃었어요!"],
    "night": ["늦게까지 고생 많으셨어요, 대표님~", "대표님, 오늘도 정말 애쓰셨어요!", "늦은 시간까지 대단하세요, 대표님!", "대표님, 마무리는 저에게 맡기세요!",
              "고생하신 대표님께 박수를 보내요!", "이 시간까지 수고 많으셨어요^^"],
}
GREETING_BODIES = {
    "dawn": ["하루를 길게 쓰시는 만큼 좋은 일도 두 배로 생길 거예요.", "사진 정리는 금방 끝내 드릴게요. 따뜻한 차 한 잔 하세요~", "고요한 시간에 시작한 하루, 술술 풀릴 거예요!",
             "일찍 시작한 만큼 여유로운 하루 되세요!"],
    "morning": ["오늘 만나는 고객님마다 웃는 얼굴이실 거예요!", "사진 정리는 저에게 맡기고 가볍게 출발하세요~", "오늘 현장도 술술 풀릴 거예요!", "대표님 손이 닿는 집마다 환해질 거예요.",
                "오늘은 왠지 좋은 연락이 올 것 같아요!", "안전하게, 즐겁게! 오늘도 응원할게요."],
    "lunch": ["맛있는 식사로 충전하고 오후도 가볍게 가요!", "드시는 동안 사진은 제가 싹 정리해 둘게요~", "잠깐의 휴식이 오후를 더 가볍게 해 줄 거예요.", "잘 먹고 잘 쉬는 것도 실력이에요!"],
    "afternoon": ["사진 정리는 순식간에 끝내 드릴게요!", "오늘 하신 일, 고객님이 오래 고마워하실 거예요.", "이제 절반 넘게 왔어요. 마무리까지 기분 좋게!", "꼼꼼한 대표님 솜씨, 사진에도 다 담겨 있어요.",
                  "허리 한 번 쭉 펴고, 남은 일도 가볍게 가요!"],
    "evening": ["빠르게 작업해드릴게요!", "사진은 제가 빠르게 정리할게요. 편히 쉬세요~", "오늘 흘린 땀만큼 좋은 소식이 찾아올 거예요.", "맛있는 저녁 드시고 푹 쉬세요!",
                "금방 끝내 드릴게요. 오늘 저녁은 여유롭게 보내세요^^"],
    "night": ["빠르게 작업해드릴게요. 얼른 쉬셔야죠!", "금방 끝낼게요. 오늘은 푹 주무세요~", "오늘 애쓰신 만큼 내일은 더 좋은 일이 있을 거예요.", "사진 정리는 순식간이에요. 편안한 밤 보내세요!"],
}
# 요일 문구: (낮에 볼 때, 저녁·밤에 볼 때)
GREETING_WEEKDAYS = {
    0: (["월요일부터 기운이 좋은데요? 이번 주도 술술 풀릴 거예요!", "새로운 한 주, 좋은 현장만 가득하길 바라요!"], ["월요일을 잘 넘기셨으니 이번 주는 순조로울 거예요!"]),
    1: (["화요일엔 화이팅! 오늘도 응원할게요."], ["화요일도 깔끔하게 마무리! 푹 쉬세요~"]),
    2: (["벌써 한 주의 한가운데예요. 정말 잘하고 계세요!"], ["수요일까지 잘 달려오셨어요. 이제 주말이 더 가까워요!"]),
    3: (["목요일이에요. 주말이 저만치 보이네요!"], ["하루만 더 하면 금요일이에요. 오늘도 수고하셨어요!"]),
    4: (["신나는 금요일! 오늘은 기분 좋게 마무리해요~", "드디어 금요일이에요. 발걸음도 가볍게!"], ["불금이네요! 이번 주도 정말 고생 많으셨어요~"]),
    5: (["토요일에도 열심이신 대표님, 정말 존경스러워요!"], ["토요일 저녁이에요. 맛있는 거 드시고 푹 쉬세요~"]),
    6: (["일요일에도 나오셨네요! 얼른 끝내고 쉬실 수 있게 도울게요."], ["편안한 일요일 저녁 되세요. 내일도 응원할게요!"]),
}
# 날씨 문구: (낮에 볼 때, 저녁·밤에 볼 때)
GREETING_WEATHERS = {
    "rain": (["비 오는 날엔 천천히, 안전하게! 마음만은 맑음이에요~", "빗소리 들으며 따뜻한 커피 한 잔 어떠세요?", "비가 와도 대표님 하루는 반짝반짝할 거예요!"],
             ["비가 오네요. 돌아가는 길 천천히 조심히 가세요~", "빗소리 들으며 오늘은 푹 쉬세요."]),
    "snow": (["눈이 와요! 길 미끄러우니 천천히, 안전 운전하세요~", "하얀 눈처럼 기분 좋은 소식이 올 거예요!"],
             ["눈길 조심히 들어가세요. 따뜻한 저녁 되시고요~", "눈 오는 밤이네요. 따뜻하게 푹 쉬세요!"]),
    "umbrella": (["비 소식이 있어요. 우산 하나 챙기시면 든든할 거예요!"], ["비 소식이 있어요. 창문 한번 살피고 편히 쉬세요~"]),
    "hot": (["더운 날씨네요. 시원한 물 자주 드시고 쉬엄쉬엄 하세요!", "이 더위에도 멋지게 일하시는 대표님, 최고예요!"],
            ["더운 하루 고생 많으셨어요. 시원하게 샤워하고 푹 쉬세요!"]),
    "cold": (["많이 춥죠? 따뜻하게 입고, 마음은 더 훈훈하게!", "추운 날엔 따뜻한 국물이 최고예요. 든든히 드세요~"],
             ["추운 날 정말 고생하셨어요. 따뜻하게 몸 녹이세요~"]),
    "clear": (["날씨도 맑고, 일하기 딱 좋은 날이네요!", "하늘이 맑아요. 대표님 하루도 맑음!", "맑은 하늘처럼 시원하게 풀리는 하루 되세요~"],
              ["맑은 밤이에요. 별처럼 빛난 하루, 고생하셨어요!"]),
    "cloudy": (["구름이 있어도 대표님 하루는 맑음이에요!", "선선하게 일하기 좋은 하늘이네요. 오늘도 가볍게!"], ["포근한 구름 이불 덮고 오늘은 푹 쉬세요~"]),
}


def greeting_slot(now: datetime) -> str:
    h = now.hour
    for start, name in ((22, "night"), (18, "evening"), (14, "afternoon"), (11, "lunch"), (7, "morning"), (4, "dawn")):
        if h >= start:
            return name
    return "night"


def weather_mood(weather: Optional[Dict[str, object]]) -> str:
    """날씨 → 문구 종류. 비·눈 > 더위·추위 > 비 소식 > 맑음·구름."""
    if not weather:
        return ""
    kind, temp = str(weather.get("kind", "")), weather.get("temp")
    if kind in ("rain", "snow"):
        return kind
    if isinstance(temp, (int, float)):
        if temp >= 30:
            return "hot"
        if temp <= -3:
            return "cold"
    if float(weather.get("pop", 0) or 0) >= 60:  # type: ignore[arg-type]
        return "umbrella"
    return kind if kind in GREETING_WEATHERS else ""


def compose_greeting(now: datetime, weather: Optional[Dict[str, object]] = None, recent: Iterable[str] = (), rng=random) -> Dict[str, str]:
    """시간대 인사 + (날씨·요일·응원 중 하나). 최근에 본 문구는 피해서 무작위로 고릅니다."""
    slot = greeting_slot(now)
    late = 1 if slot in ("evening", "night") else 0
    seen = set(recent)

    def pick(pool: List[str]) -> str:
        return rng.choice([t for t in pool if t not in seen] or pool)

    day = (now - timedelta(hours=4)).weekday()  # 새벽 4시 전은 전날의 늦은 밤으로 봄
    choices = [(4, GREETING_BODIES[slot]), (3, GREETING_WEEKDAYS[day][late])]
    mood = weather_mood(weather)
    if mood:
        choices.append((3 if mood in ("clear", "cloudy") else 7, GREETING_WEATHERS[mood][late]))
    fresh = [(w, p) for w, p in choices if any(t not in seen for t in p)] or choices
    pool = rng.choices([p for _w, p in fresh], weights=[w for w, _p in fresh])[0]
    icon = mood if mood in ("rain", "snow") else "moon" if late or now.hour < 6 else "cloud" if mood in ("cloudy", "umbrella") else "sun"
    return {"title": pick(GREETING_TITLES[slot]), "body": pick(pool), "icon": icon, "slot": slot}


def parse_weather(xml_text: str, expected_place: str, now: datetime) -> Optional[Dict[str, object]]:
    """기상청 동네예보에서 지금과 가장 가까운 시각의 날씨. 다른 지역 응답이거나 3시간 넘게 어긋나면 None."""
    def field(block: str, name: str) -> str:  # 예전 설치 파일에 xml 부품이 없을 수 있어 직접 읽음
        match = re.search(rf"<{name}>\s*([^<]*?)\s*</{name}>", block)
        return match.group(1) if match else ""

    try:
        if expected_place not in field(xml_text, "category"):
            return None
        base = datetime.strptime(field(xml_text, "tm")[:8], "%Y%m%d")
        rows = []
        for data in re.findall(r"<data\b.*?</data>", xml_text, re.DOTALL):
            when = base + timedelta(days=int(field(data, "day") or 0), hours=int(field(data, "hour") or 0))
            rows.append((abs((when - now).total_seconds()), data))
        gap, data = min(rows, key=lambda r: r[0])
        if gap > 3 * 3600:
            return None
        rain, sky = int(field(data, "pty") or 0), int(field(data, "sky") or 0)
        kind = "snow" if rain in (2, 3, 6, 7) else "rain" if rain else "clear" if sky == 1 else "cloudy"
        return {"kind": kind, "temp": float(field(data, "temp")), "text": field(data, "wfKor"),
                "pop": float(field(data, "pop") or 0)}
    except Exception:
        return None


def fetch_weather(region: str, now: Optional[datetime] = None, timeout: float = 4) -> Optional[Dict[str, object]]:
    """지역 번호만 보내고 예보를 받음. 인터넷이 없거나 실패하면 None(인사말은 날씨 없이 나감)."""
    if region not in WEATHER_REGIONS:
        return None
    zone, place = WEATHER_REGIONS[region]
    try:
        import urllib.request
        url = os.environ.get("PVC_WEATHER_URL", "").strip() or WEATHER_URL  # 환경변수는 테스트용
        request = urllib.request.Request(url.format(zone), headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=timeout) as response:
            text = response.read(500_000).decode("utf-8", "replace")
        return parse_weather(text, place, now or datetime.now())
    except Exception:
        return None


def balance_lines(widget: tk.Misc, text: str, size: int, bold: bool, width: int) -> str:
    """한 줄에 안 들어가면 문장이 끝나는 곳(없으면 띄어쓰기) 중 가운데와 가장 가까운 곳에서 줄을 바꿈."""
    font = tkfont.Font(root=widget, family=UI_FONT, size=size, weight="bold" if bold else "normal")
    if font.measure(text) <= width:
        return text
    spaces = [i for i, c in enumerate(text) if c == " "]
    fits = [i for i in spaces if max(font.measure(text[:i]), font.measure(text[i + 1:])) <= width]
    ends = [i for i in fits if text[i - 1] in ".!?~^,"]
    best = min(ends or fits or [0], key=lambda i: abs(i - len(text) / 2))
    return text[:best] + "\n" + text[best + 1:] if best else text


def load_greeting_state() -> Dict[str, object]:
    state = _read_json_file(os.path.join(app_base_dir(), GREETING_FILE), {})
    return state if isinstance(state, dict) else {}


def save_greeting_state(**changes) -> None:
    try:
        atomic_write_json(os.path.join(app_base_dir(), GREETING_FILE), {**load_greeting_state(), **changes})
    except Exception:
        pass  # 저장이 안 돼도 인사와 정리는 그대로


def needs_first_guide() -> bool:
    """설치하고 처음 켠 것인지. 프로그램이 기록 파일을 만들기 전에(창을 만들기 전에) 불러야 함."""
    try:
        state = load_greeting_state()
        if "guide_shown" not in state:
            used = any(os.path.exists(os.path.join(app_base_dir(), name)) for name in
                       (GREETING_FILE, FEEDBACK_PROFILE_FILE, FEEDBACK_OUTBOX_FILE, HISTORY_FILE, SETTINGS_FILE))
            save_greeting_state(guide_shown=used)
            return not used
        return state["guide_shown"] is False
    except Exception:
        return False


class GreetingIcon(tk.Canvas):
    """해·구름·비·눈·달 그림."""

    def __init__(self, parent, T: Dict[str, object], kind: str, size: int = 84):
        margin = 18
        full = size + 2 * margin
        super().__init__(parent, width=full, height=full, bg=parent.cget("bg"), highlightthickness=0, bd=0)
        dark = _rgb(T["bg"])[0] < 128
        tint = T["soft"]
        sun, cloud, water, moon = "#FFB51F", "#A9C6EA" if not dark else "#7F9FC8", "#3D8BFF", "#7C6FE0" if not dark else "#A99FF5"
        if not AA_AVAILABLE:
            self.create_oval(margin, margin, full - margin, full - margin, fill=tint, outline=T["lo"])
            self.create_text(full / 2, full / 2, text={"sun": "☀", "moon": "☾", "rain": "☂", "snow": "❄"}.get(kind, "☁"),
                             fill=moon if kind == "moon" else sun if kind == "sun" else water, font=(UI_FONT, 26))
            return

        def paint(d, s):
            u = size / 84 * s

            def dot(x, y, r, fill):
                d.ellipse([(x - r) * u, (y - r) * u, (x + r) * u, (y + r) * u], fill=fill)

            def cloud_at(x, y):
                dot(x - 11, y + 2, 9, cloud)
                dot(x + 1, y - 5, 12, cloud)
                dot(x + 13, y + 3, 8, cloud)
                d.rounded_rectangle([(x - 20) * u, (y + 1) * u, (x + 21) * u, (y + 11) * u], radius=5 * u, fill=cloud)

            dot(42, 42, 42, tint)
            if kind == "sun":
                dot(42, 42, 12, sun)
                for i in range(8):
                    a = math.pi * i / 4
                    _stroke(d, u, [(42 + 18 * math.cos(a), 42 + 18 * math.sin(a)), (42 + 23.5 * math.cos(a), 42 + 23.5 * math.sin(a))], sun, 4)
            elif kind == "moon":
                dot(41, 42, 18, moon)
                dot(49, 36, 15.5, tint)
                dot(58, 30, 2.2, sun)
                dot(62, 43, 1.6, sun)
            else:
                if kind == "cloud":
                    dot(52, 33, 10, sun)
                cloud_at(41, 44 if kind == "cloud" else 38)
                if kind == "rain":
                    for x in (31, 42, 53):
                        _stroke(d, u, [(x, 55), (x - 3, 62)], water, 3.4)
                elif kind == "snow":
                    for x, y in ((31, 57), (42, 62), (53, 57)):
                        dot(x, y, 2.8, water)
        # 그림은 원 안에 들어가는 가운데 네모만 잘라 얹음
        box = int(size * 0.66)
        off = (size - box) / 2
        self._base = disc_photo(self, T, size, margin)
        self._img = aa_photo(self, box, box, tint, lambda d, s: paint(_OffsetDraw(d, -off * s), s), key=("greeting", kind))
        self.create_image(0, 0, image=self._base, anchor="nw")
        self.create_image(full / 2, full / 2, image=self._img)


# ------------------------------------------------------------------ 사용방법 창 (v4.10)
# 실제 동작과 맞아야 하는 글: 분류 방식을 바꾸면 여기도 함께 고칠 것
GUIDE_PAGES = {
    "사용방법": [
        ("폴더를 넣어요", "현장 사진이 든 폴더를 창에 끌어다 놓으세요. 창을 눌러서 골라도 돼요."),
        ("나누기를 눌러요", "다 나누면 결과 폴더가 저절로 열려요."),
        ("폴더째 골라 써요", f"{DEFAULT_PHOTO_PREFIX}01, {DEFAULT_PHOTO_PREFIX}02… 폴더마다 현장 사진이 앵글별로 한 장씩 들어 있어요."),
        ("되돌릴 수 있어요", "마음에 안 들면 첫 화면의 '되돌리기'를 누르세요."),
        ("내 방식대로 바꿔요", "폴더 수와 영상 넣는 방법은 오른쪽 위 설정에서 바꿔요."),
    ],
    "작동원리": [
        ("같은 앵글끼리 모아요", "연사로 찍은 사진과, 이어서 찍은 비슷한 사진을 한 앵글로 묶어요."),
        ("흔들린 사진을 빼요", "같은 앵글 안에서 선명도를 비교해 많이 흐린 사진을 골라내요."),
        ("폴더마다 한 장씩 나눠요", f"남는 사진과 흔들린 사진은 지우지 않고 '{DEFAULT_RESERVE_FOLDER_NAME.replace(' ', chr(160))}' 폴더에 모아 둬요."),
        ("영상은 작업 전·후로 나눠요", "찍은 시각을 보고 나누기 때문에 가끔 다를 수 있어요."),
        ("사진은 내 PC에만 있어요", "사진을 인터넷으로 보내지 않아요. 설정이 '그대로 두기'면 원본도 그대로예요."),
    ],
}


class PhotoVideoClassifierApp:
    """v4.0 버튼 하나 화면: 폴더 놓기 → 나누기 → (정리하는 중 모션) → 끝 + 결과 폴더 자동 열기."""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("현장 사진 분류기")
        sw, sh = int(self.root.winfo_screenwidth()), int(self.root.winfo_screenheight())
        self.root.geometry(f"400x560+{max(0, (sw - 400) // 2)}+{max(0, (sh - 560) // 3)}")
        self.root.minsize(360, 520)
        ensure_app_icon()
        try:
            if os.path.isfile(APP_ICON_PATH):
                self.root.iconbitmap(default=APP_ICON_PATH)
        except Exception:
            pass
        settings = normalize_default_settings(load_settings())
        self.folder_count_var = tk.StringVar(value=str(settings.get("folder_count", 30)))
        self.mode_var = tk.StringVar(value=str(settings.get("mode", "copy")))
        self.video_var = tk.BooleanVar(value=as_bool(settings.get("separate_video", True), True))
        self.photo_prefix_var = tk.StringVar(value=str(settings.get("photo_prefix", DEFAULT_PHOTO_PREFIX)))
        self.video_folder_var = tk.StringVar(value=str(settings.get("video_folder_name", DEFAULT_VIDEO_FOLDER_NAME)))
        self.theme_var = tk.StringVar(value=str(settings.get("theme", "white")))
        self.selected_folders: List[str] = []
        self.view = "empty"
        self.prev_view = "empty"
        self.done_info: Dict[str, object] = {}
        self.last_manifest_path = ""
        self.last_output_paths: List[str] = []
        self._running = False
        self._move_confirmed = False
        self._result_q: "queue.Queue" = queue.Queue()
        self._started_at = 0.0
        self._settings_snapshot: Dict[str, object] = {}
        self.spinner: Optional[Spinner] = None
        self.theme_var.trace_add("write", self._preview_theme)
        threading.Thread(target=flush_outbox, daemon=True).start()  # 지난번에 못 보낸 개선 요청 다시 보내기
        threading.Thread(target=shortcut_startup, daemon=True).start()  # 바탕화면 아이콘 만들기·새 그림으로 바꾸기
        self._shortcut_status = ""
        self.weather_region = "서울"
        self.greeting_window: Optional[tk.Toplevel] = None
        self.guide_window: Optional[tk.Toplevel] = None
        if DND_AVAILABLE:
            try:
                self.root.drop_target_register(DND_FILES)
                self.root.dnd_bind("<<Drop>>", self.on_drop_paths)
            except Exception:
                pass
        self.render()

    # ---------------------------------------------------------------- 공통
    @property
    def T(self) -> Dict[str, object]:
        return THEMES.get(self.theme_var.get(), THEMES["white"])

    def _label(self, parent, text, size=10, bold=False, color=None, **kw):
        return tk.Label(parent, text=text, bg=parent.cget("bg"), fg=color or self.T["fg"],
                        font=(UI_FONT, size, "bold" if bold else "normal"), **kw)

    def _link(self, parent, text, command, size=9):
        """밑줄 없는 글자 버튼: 평소 회색, 마우스를 올리면 진하게."""
        link = self._label(parent, text, size, color=self.T["muted"], cursor="hand2")
        link.bind("<Button-1>", lambda _e: command())
        link.bind("<Enter>", lambda _e: link.configure(fg=self.T["fg"]))
        link.bind("<Leave>", lambda _e: link.configure(fg=self.T["muted"]))
        return link

    def _links_row(self, parent, items):
        """'되돌리기  개선 요청'처럼 여백으로 나눈 글자 버튼 줄."""
        row = tk.Frame(parent, bg=parent.cget("bg"))
        made = []
        for i, (text, command) in enumerate(items):
            link = self._link(row, text, command)
            link.pack(side="left", padx=(20 if i else 0, 0))
            made.append(link)
        return row, made

    def _title(self, parent, text):
        """화면마다 하나뿐인 큰 글씨. 긴 현장 이름은 두 줄에 들어가게 글씨를 줄임."""
        for size in (TITLE_SIZE, 18, 15, 13):
            font = tkfont.Font(root=self.root, family=UI_FONT, size=size, weight="bold")
            if font.measure(text) <= 1.75 * (400 - 2 * PAD):
                break
        label = self._label(parent, text, size, True, wraplength=400 - 2 * PAD, justify="left", anchor="w")
        label.pack(anchor="w", padx=PAD)
        return label

    def summary_text(self) -> str:
        count = self.folder_count_var.get().strip() or "?"
        keep = "원본은 그대로예요" if self.mode_var.get() == "copy" else "원본을 옮겨요"
        return f"{count}개 폴더로 나눠요. {keep}"

    def render(self) -> None:
        """현재 화면(view)을 처음부터 다시 그립니다. 화면이 단순해서 매번 새로 그려도 가볍습니다."""
        if self.spinner is not None:
            self.spinner.stop()
            self.spinner = None
        for child in self.root.winfo_children():
            if not isinstance(child, tk.Toplevel):
                child.destroy()
        T = self.T
        self.root.configure(bg=T["bg"])
        dark = self.theme_var.get() == "black"
        if getattr(self, "_titlebar_dark", None) != dark:
            self._titlebar_dark = dark
            set_dark_titlebar(self.root, dark)
            self.root.after(150, lambda d=dark: set_dark_titlebar(self.root, d))
        top = tk.Frame(self.root, bg=T["bg"], height=76)
        top.pack(fill="x", padx=(PAD, PAD - IconButton.MARGIN))
        top.pack_propagate(False)
        titles = {"settings": "설정", "history": "되돌리기", "feedback": "개선 요청"}
        if self.view in titles:
            self._label(top, titles[self.view], 14, True).pack(side="left")
            close = (lambda: self.close_settings(save=False)) if self.view == "settings" else (lambda: self.show("empty"))
            IconButton(top, T, "close", close).pack(side="right")
        elif self.view != "working":
            IconButton(top, T, "settings", self.open_settings).pack(side="right")
        self.body = tk.Frame(self.root, bg=T["bg"])
        self.body.pack(fill="both", expand=True)  # 폴더 그림이 창 끝까지 닿도록 좌우 여백은 화면마다 둠
        getattr(self, f"_view_{self.view}")(self.body)

    def show(self, view: str) -> None:
        self.close_guide()
        self.view = view
        self.render()

    # ---------------------------------------------------------------- 화면들
    def _view_empty(self, body):
        foot = tk.Frame(body, bg=self.T["bg"])
        foot.pack(side="bottom", fill="x", padx=PAD, pady=(6, 22))
        items = [("되돌리기", self.open_history), ("개선 요청", self.open_feedback), ("사용방법", self.open_guide)]
        if is_admin() and ADMIN_SHEET_URL:
            items.append(("요청 모아보기", self.open_admin_sheet))
        row, links = self._links_row(foot, items)
        row.pack(anchor="w")
        self.undo_link, self.feedback_link, self.guide_link = links[:3]
        if len(links) > 3:
            self.admin_link = links[3]
        DropArea(body, self.T, self.choose_folder).pack(fill="both", expand=True)

    def open_feedback(self) -> None:
        if self._running:
            return
        self.show("feedback")

    def open_admin_sheet(self) -> None:
        import webbrowser
        webbrowser.open(ADMIN_SHEET_URL)

    def _view_feedback(self, body):
        T = self.T
        BigButton(body, "보내기", self.submit_feedback, T).pack(side="bottom", fill="x", padx=PAD - SHADOW, pady=(0, 14))
        self._label(body, "고객 주소·전화번호 같은 개인정보는 적지 말아 주세요.", 8, color=T["muted"]).pack(side="bottom", anchor="w", padx=PAD, pady=(0, 4))
        name_row = tk.Frame(body, bg=T["bg"])
        name_row.pack(side="bottom", fill="x", padx=PAD, pady=(12, 10))
        self._label(name_row, "이름 (선택)", 9, color=T["muted"]).pack(side="left")
        self.feedback_name_var = tk.StringVar(value=str(feedback_profile().get("name", "")))
        name_box = RoundPanel(name_row, T, radius=12, pad=7)
        name_box.configure(width=170)
        name_box.pack(side="right")
        tk.Entry(name_box.inner, textvariable=self.feedback_name_var, width=14, font=(UI_FONT, 10), bg=T["bg"], fg=T["fg"],
                 insertbackground=T["fg"], relief="flat", highlightthickness=0).pack(fill="x", padx=6, ipady=2)
        self._label(body, "고쳤으면 하는 점, 있었으면 하는 기능을 적어 주세요.", 9, color=T["muted"]).pack(anchor="w", padx=PAD, pady=(0, 12))
        area = RoundPanel(body, T, radius=RADIUS, pad=12, expand=True)
        area.pack(fill="both", expand=True, padx=PAD)
        self.feedback_text = tk.Text(area.inner, wrap="word", font=(UI_FONT, 10), bg=T["bg"], fg=T["fg"], height=4,
                                     insertbackground=T["fg"], relief="flat", highlightthickness=0, padx=6, pady=4, spacing2=3)
        self.feedback_text.pack(fill="both", expand=True)
        self.feedback_text.focus_set()

    def submit_feedback(self) -> None:
        text = self.feedback_text.get("1.0", "end").strip()
        if not text:
            messagebox.showinfo("개선 요청", "내용을 적어 주세요.")
            return
        name = self.feedback_name_var.get().strip()
        save_feedback_profile(name=name)
        item = make_feedback(text, name)
        self._feedback_sending = True
        self.show("working")
        self._feedback_sending = False
        self._feedback_q: "queue.Queue" = queue.Queue()
        threading.Thread(target=lambda: self._feedback_q.put(send_feedback(item)), daemon=True).start()
        self._started_at = time.monotonic()
        self.root.after(100, self._poll_feedback)

    def _poll_feedback(self) -> None:
        try:
            sent = self._feedback_q.get_nowait()
        except queue.Empty:
            self.root.after(100, self._poll_feedback)
            return
        self.done_info = {"ok": True, "title": "보냈어요" if sent else "보관해 두었어요",
                          "message": "고맙습니다. 검토 후 반영할게요" if sent else "인터넷이 연결되면 다음에 켤 때 자동으로 보낼게요",
                          "button": "처음으로", "button_command": self.clear_folders, "links": []}
        self.show("done")

    def open_history(self) -> None:
        if self._running:
            return
        self.show("history")

    def _view_history(self, body):
        T = self.T
        entries = undoable_history()[:HISTORY_SHOW]
        self.history_rows = entries
        foot = tk.Frame(body, bg=T["bg"])
        foot.pack(side="bottom", fill="x", padx=PAD, pady=(6, 22))
        self._link(foot, "기록 파일 직접 고르기", self.choose_manifest_file).pack(anchor="w")
        if not entries:
            self._title(body, "되돌릴 작업이 없어요")
            self._label(body, "예전 작업은 아래 '기록 파일 직접 고르기'로\n현장 폴더 안의 classification_manifest 파일을 고르세요",
                        9, color=T["muted"], justify="left").pack(anchor="w", padx=PAD, pady=(10, 0))
            return
        self._label(body, "원래대로 돌릴 작업을 누르세요", 9, color=T["muted"]).pack(anchor="w", padx=PAD, pady=(0, 6))
        for entry in entries:
            self._history_row(body, entry)

    def _history_row(self, parent, entry) -> None:
        folders = [str(f) for f in entry.get("folders", []) or []]
        name = os.path.basename(folders[0]) if folders else os.path.basename(os.path.dirname(str(entry.get("manifest"))))
        if name.endswith(COMPLETED_MARKER_SUFFIX):
            name = name[: -len(COMPLETED_MARKER_SUFFIX)]
        if len(folders) > 1:
            name += f" 외 {len(folders) - 1}곳"
        when = str(entry.get("created_at", ""))
        try:
            dt = datetime.strptime(when, "%Y-%m-%d %H:%M")
            when = f"{dt.month}월 {dt.day}일 {dt:%H:%M}"
        except Exception:
            pass
        sub = when + (f" · 사진 {entry.get('photo_count')}장" if entry.get("photo_count") else "")
        RowCard(parent, self.T, name, sub,
                lambda m=str(entry.get("manifest")), f=folders, n=name: self._ask_restore(m, f, n)).pack(fill="x", padx=PAD - SHADOW)

    def choose_manifest_file(self) -> None:
        path = filedialog.askopenfilename(title="되돌릴 작업의 기록 파일 고르기",
                                          filetypes=[("정리 기록 파일", "classification_*.json classification_*.jsonl"), ("모든 json", "*.json")])
        if path:
            self._ask_restore(path, [os.path.dirname(path)], os.path.basename(os.path.dirname(path)))

    def _view_ready(self, body):
        T = self.T
        self.start_button = BigButton(body, "나누기", self.run_classification, T, height=BTN_H + 2, size=13)
        self.start_button.pack(side="bottom", fill="x", padx=PAD - SHADOW, pady=(0, 14))
        self._title(body, os.path.basename(self.selected_folders[0]) if self.selected_folders else "")
        if len(self.selected_folders) > 1:
            self._label(body, f"외 {len(self.selected_folders) - 1}곳 함께", 10, color=T["muted"]).pack(anchor="w", padx=PAD, pady=(4, 0))
        self._link(body, self.summary_text(), self.open_settings, 10).pack(anchor="w", padx=PAD, pady=(8, 0))
        self._link(body, "다른 폴더로 바꾸기", self.clear_folders, 10).pack(anchor="w", padx=PAD, pady=(2, 0))
        FolderArt(body, T).pack(fill="both", expand=True)

    def _view_working(self, body):
        self._title(body, "보내는 중" if getattr(self, "_feedback_sending", False) else "정리하는 중")
        first = os.path.basename(self.selected_folders[0]) if self.selected_folders else ""
        self._label(body, first, 10, color=self.T["muted"], wraplength=340, justify="left").pack(anchor="w", padx=PAD, pady=(8, 0))
        self.spinner = Spinner(body, self.T)
        self.spinner.place(relx=0.5, rely=0.5, anchor="center")
        self.spinner.start()

    def _view_done(self, body):
        info, T = self.done_info, self.T
        bottom = tk.Frame(body, bg=T["bg"])
        bottom.pack(side="bottom", fill="x", pady=(0, 22 if info.get("links") else 14))
        if info.get("button"):
            BigButton(bottom, str(info["button"]), info.get("button_command"), T, reveal_ms=420).pack(fill="x", padx=PAD - SHADOW)
        if info.get("links"):
            row, _links = self._links_row(bottom, list(info.get("links", [])))
            row.pack(anchor="w", padx=PAD, pady=(4, 0))
        self._title(body, str(info.get("title", "끝났어요")))
        if info.get("message"):
            self._label(body, str(info["message"]), 10, color=T["muted"], wraplength=340, justify="left").pack(anchor="w", padx=PAD, pady=(8, 0))
        rest = tk.Frame(body, bg=T["bg"])
        rest.pack(fill="both", expand=True)
        StatusMark(rest, T, "ok" if info.get("ok", True) else "warn").place(relx=0.5, rely=0.5, anchor="center")

    def _view_settings(self, body):
        T = self.T
        self._label(body, f"버전 {APP_VERSION}", 8, color=T["faint"]).pack(side="bottom", anchor="w", padx=PAD, pady=(0, 14))
        BigButton(body, "완료", lambda: self.close_settings(save=True), T).pack(side="bottom", fill="x", padx=PAD - SHADOW)
        # 가장 자주 바꾸는 폴더 수만 볼록한 카드에 크게
        card = RoundPanel(body, T, radius=24, pad=6, raised=True)
        card.pack(fill="x", padx=PAD - card.edge)
        words = tk.Frame(card.inner, bg=T["soft"])
        words.pack(side="left", padx=(14, 0))
        self._label(words, "폴더 수", 9, color=T["muted"]).pack(anchor="w")
        entry = tk.Entry(words, textvariable=self.folder_count_var, width=3, font=(UI_FONT, 28, "bold"),
                         bg=T["soft"], fg=T["fg"], insertbackground=T["fg"], relief="flat", highlightthickness=0)
        entry.pack(anchor="w")
        self.count_entry = entry
        IconButton(card.inner, T, "plus", lambda: self._step_count(1)).pack(side="right", padx=(0, 2))
        IconButton(card.inner, T, "minus", lambda: self._step_count(-1)).pack(side="right")

        def row(text):
            r = tk.Frame(body, bg=T["bg"], height=45)
            r.pack(fill="x", padx=PAD)
            r.pack_propagate(False)
            self._label(r, text, 10, color=T["muted"]).pack(side="left")
            return r

        Segmented(row("원본"), T, self.mode_var, [("그대로 두기", "copy"), ("옮기기", "move")]).pack(side="right")
        Segmented(row("영상"), T, self.video_var, [("폴더마다 전·후 1개", False), ("한 폴더에 모으기", True)]).pack(side="right")
        name_box = RoundPanel(row("폴더 이름"), T, radius=12, pad=7)
        name_box.configure(width=130)
        name_box.pack(side="right")
        tk.Entry(name_box.inner, textvariable=self.photo_prefix_var, width=8, justify="right", font=(UI_FONT, 10),
                 bg=T["bg"], fg=T["fg"], insertbackground=T["fg"], relief="flat", highlightthickness=0).pack(fill="x", padx=6)
        Segmented(row("화면 색"), T, self.theme_var, [("화이트", "white"), ("블랙", "black")]).pack(side="right")
        self.shortcut_link = None
        if launcher_exe():
            labels = {"": "바탕화면에 만들기", "working": "만드는 중…", "made": "만들었어요 ✓", "failed": "만들지 못했어요"}
            self.shortcut_link = self._link(row("바로가기"), labels.get(self._shortcut_status, labels[""]), self.create_shortcut_now, 10)
            self.shortcut_link.pack(side="right")

    def create_shortcut_now(self) -> None:
        """설정의 [바탕화면에 만들기]."""
        if self._shortcut_status == "working":
            return
        self._shortcut_status = "working"
        box: Dict[str, str] = {}

        def work():
            box["result"] = make_desktop_shortcut(auto=False)

        def poll():
            if "result" not in box:
                self.root.after(100, poll)
                return
            self._shortcut_status = "made" if box["result"] == "made" else "failed"
            if self.view == "settings":
                self.render()

        threading.Thread(target=work, daemon=True).start()
        if self.view == "settings":
            self.render()
        self.root.after(100, poll)


    # ---------------------------------------------------------------- 설정
    def _preview_theme(self, *_):
        if self.view == "settings":
            self.root.after(1, self.render)

    def _step_count(self, delta: int) -> None:
        text = self.folder_count_var.get().strip()
        value = int(text) if text.isdigit() else 0
        self.folder_count_var.set(str(max(1, min(999, value + delta))))

    def open_settings(self) -> None:
        if self._running or self.view == "settings":
            return
        self._settings_snapshot = {k: v.get() for k, v in self._setting_vars().items()}
        self.prev_view = self.view
        self.show("settings")

    def _setting_vars(self):
        return {"folder_count": self.folder_count_var, "mode": self.mode_var, "separate_video": self.video_var,
                "photo_prefix": self.photo_prefix_var, "theme": self.theme_var}

    def close_settings(self, save: bool = True) -> None:
        if save:
            text = self.folder_count_var.get().strip()
            if not text.isdigit() or int(text) < 1:
                messagebox.showwarning("폴더 수 확인", "폴더 수는 1 이상의 숫자로 넣어 주세요.")
                return
            try:
                save_settings(self.option_dict_from_current_values())
            except Exception as exc:
                messagebox.showerror("설정 저장 실패", str(exc))
                return
        else:
            for key, var in self._setting_vars().items():
                var.set(self._settings_snapshot.get(key, var.get()))
        self.show(self.prev_view if self.prev_view != "settings" else "empty")

    def current_options(self) -> ClassificationOptions:
        text = self.folder_count_var.get().strip()
        if not text.isdigit() or int(text) < 1:
            raise ValueError("폴더 수는 1 이상의 숫자로 넣어 주세요. (오른쪽 위 톱니바퀴)")
        return ClassificationOptions(
            folder_count=int(text), copy_mode=self.mode_var.get() == "copy", separate_video=bool(self.video_var.get()),
            photo_prefix=safe_folder_name(self.photo_prefix_var.get(), DEFAULT_PHOTO_PREFIX),
            video_folder_name=safe_folder_name(self.video_folder_var.get(), DEFAULT_VIDEO_FOLDER_NAME),
            video_per_folder=1, distribution_mode=DISTRIBUTION_SMART,
        )

    def option_dict_from_current_values(self) -> Dict[str, object]:
        o = self.current_options()
        return {"distribution_mode": DISTRIBUTION_SMART, "folder_count": o.folder_count, "mode": "copy" if o.copy_mode else "move",
                "separate_video": o.separate_video, "photo_prefix": o.photo_prefix, "video_folder_name": o.video_folder_name,
                "video_per_folder": 1, "theme": "black" if self.theme_var.get() == "black" else "white"}

    # ---------------------------------------------------------------- 시작 인사말
    def start_popup(self, first_time: bool) -> None:
        """처음 켰으면 사용방법, 그다음부터는 인사말."""
        if first_time:
            try:
                self.open_guide()
                save_greeting_state(guide_shown=True)
                return
            except Exception:
                self.close_guide()
        self.start_greeting()

    def start_greeting(self) -> None:
        """날씨를 잠깐 기다렸다가 인사말 창을 띄움. 실패해도 프로그램에는 영향 없음."""
        try:
            state = load_greeting_state()
            self.weather_region = str(state.get("region", "")) if state.get("region") in WEATHER_REGIONS else "서울"
            cached, now = state.get("weather"), time.time()
            if (isinstance(cached, dict) and cached.get("region") == self.weather_region
                    and 0 <= now - float(cached.get("at", 0) or 0) < WEATHER_CACHE_MINUTES * 60):
                self.root.after(150, lambda: self._show_greeting(cached))
                return
            self._load_weather(self._show_greeting, GREETING_WAIT_SECONDS)
        except Exception:
            pass

    def _load_weather(self, done, wait_seconds: float) -> None:
        box: Dict[str, object] = {}
        region = self.weather_region

        def work():
            weather = fetch_weather(region)
            if weather:
                weather.update(region=region, at=time.time())
            box["weather"] = weather

        threading.Thread(target=work, daemon=True).start()
        deadline = time.monotonic() + wait_seconds

        def poll():
            if "weather" not in box and time.monotonic() < deadline:
                self.root.after(50, poll)
                return
            weather = box.get("weather")
            if isinstance(weather, dict):
                save_greeting_state(weather=weather)
            done(weather)
        self.root.after(50, poll)

    def _show_greeting(self, weather=None) -> None:
        if self.guide_window is not None:  # 그사이 사용방법을 열었으면 가리지 않음
            return
        try:
            recent = [str(x) for x in load_greeting_state().get("recent", []) or []]  # type: ignore[union-attr]
            greeting = compose_greeting(datetime.now(), weather, recent)
            save_greeting_state(recent=(recent + [greeting["title"], greeting["body"]])[-GREETING_REMEMBER:])
            self._open_greeting(greeting, weather)
        except Exception:
            self.close_greeting()

    def _open_greeting(self, greeting: Dict[str, str], weather) -> None:
        self.close_greeting()
        T = self.T
        top, body = self._new_popup("오늘의 인사")
        self.greeting_window = top
        tk.Frame(body, bg=T["bg"], width=300, height=1).pack()  # 문구 길이와 상관없이 같은 너비
        GreetingIcon(body, T, greeting["icon"]).pack()
        self._label(body, balance_lines(self.root, greeting["title"], 13, True, 300), 13, True, wraplength=300, justify="center").pack(pady=(4, 6))
        self._label(body, balance_lines(self.root, greeting["body"], 10, False, 290), 10, color=T["muted"], wraplength=290, justify="center").pack()
        line = f"{self.weather_region} · {weather['text']} {round(float(weather['temp']))}°  ▾" if weather else f"날씨 지역: {self.weather_region}  ▾"
        self.greeting_region = self._link(body, line, self._choose_region, 8)
        self.greeting_region.pack(pady=(14, 4))
        self._show_popup(top, body, self.close_greeting)

    def _new_popup(self, title: str):
        """본 창 위에 뜨는 작은 창(인사말·사용방법 공통). 내용을 넣은 뒤 _show_popup으로 보여 줌."""
        top = tk.Toplevel(self.root, bg=self.T["bg"])
        top.withdraw()
        top.title(title)
        top.resizable(False, False)
        top.transient(self.root)
        body = tk.Frame(top, bg=self.T["bg"])
        body.pack(padx=PAD - SHADOW, pady=(18, 12))
        return top, body

    def _show_popup(self, top, body, close) -> None:
        button = BigButton(body, "닫기", close, self.T)
        button.configure(width=300 + 2 * SHADOW)
        button.pack(fill="x")
        for key in ("<Return>", "<Escape>"):
            top.bind(key, lambda _e: close())
        top.protocol("WM_DELETE_WINDOW", close)
        top.update_idletasks()
        w, h = top.winfo_reqwidth(), top.winfo_reqheight()
        x = self.root.winfo_rootx() + (self.root.winfo_width() - w) // 2
        y = self.root.winfo_rooty() + max(0, (self.root.winfo_height() - h) // 2 - 16)
        top.geometry(f"{w}x{h}+{x}+{y}")
        top.deiconify()
        set_dark_titlebar(top, self.theme_var.get() == "black")
        top.lift()
        top.focus_set()

    # ---------------------------------------------------------------- 사용방법
    def open_guide(self) -> None:
        self.close_greeting()
        self.close_guide()
        T = self.T
        top, body = self._new_popup("사용방법")
        self.guide_window = top
        self.guide_page = tk.StringVar(master=top, value="사용방법")
        Segmented(body, T, self.guide_page, [(name, name) for name in GUIDE_PAGES]).pack()
        stack = tk.Frame(body, bg=T["bg"])  # 두 쪽을 겹쳐 두어 바꿔도 창 크기가 그대로
        stack.pack(fill="x", padx=SHADOW, pady=(16, 6))
        pages = {}
        for name, steps in GUIDE_PAGES.items():
            page = pages[name] = tk.Frame(stack, bg=T["bg"])
            page.grid(row=0, column=0, sticky="nsew")
            for i, (title, text) in enumerate(steps):
                row = tk.Frame(page, bg=T["bg"])
                row.pack(fill="x", pady=(0 if i == 0 else 12, 0))
                self._label(row, str(i + 1), 10, True, color=T["faint"], width=2, anchor="nw").pack(side="left", anchor="n")
                words = tk.Frame(row, bg=T["bg"])
                words.pack(side="left", fill="x", expand=True)
                self._label(words, title, 10, True, anchor="w").pack(fill="x")
                self._label(words, balance_lines(self.root, text, 9, False, 280), 9, color=T["muted"], anchor="w", justify="left", wraplength=280).pack(fill="x")
        self.guide_pages = pages
        self.guide_page.trace_add("write", lambda *_: pages[self.guide_page.get()].tkraise())
        pages["사용방법"].tkraise()
        self._show_popup(top, body, self.close_guide)

    def close_guide(self) -> None:
        top, self.guide_window = self.guide_window, None
        if top is not None:
            try:
                top.destroy()
            except Exception:
                pass

    def close_greeting(self) -> None:
        top, self.greeting_window = self.greeting_window, None
        if top is not None:
            try:
                top.destroy()
            except Exception:
                pass

    def _choose_region(self) -> None:
        menu = tk.Menu(self.greeting_window, tearoff=0, font=(UI_FONT, 10))
        for i, name in enumerate(WEATHER_REGIONS):
            menu.add_command(label=("✓ " if name == self.weather_region else "    ") + name, columnbreak=i == 9,
                             command=lambda n=name: self.set_weather_region(n))
        link = self.greeting_region
        try:
            menu.tk_popup(link.winfo_rootx(), link.winfo_rooty() + link.winfo_height())
        finally:
            menu.grab_release()

    def set_weather_region(self, name: str) -> None:
        self.weather_region = name
        save_greeting_state(region=name, weather=None)
        self.greeting_region.configure(text=f"{name} 날씨 확인 중…")
        window = self.greeting_window

        def done(weather):
            if self.greeting_window is window and window is not None:  # 그사이 닫았으면 다시 띄우지 않음
                self._show_greeting(weather)
        self._load_weather(done, 4)

    # ---------------------------------------------------------------- 폴더 넣기
    def choose_folder(self) -> None:
        path = filedialog.askdirectory(title="현장 폴더 선택", mustexist=True)
        if path:
            self.add_folders([path])

    def on_drop_paths(self, event) -> str:
        if self.view in ("working", "settings"):
            return "break"
        self.add_folders(parse_dropped_paths(getattr(event, "data", "")))
        return "break"

    def clear_folders(self) -> None:
        self.selected_folders = []
        self.show("empty")

    def add_folders(self, folders: Iterable[str]) -> None:
        if self._running:
            return
        base = [] if self.view == "done" else list(self.selected_folders)
        result = sanitize_target_folders(base + list(folders), safe_folder_name(self.photo_prefix_var.get(), DEFAULT_PHOTO_PREFIX),
                                         safe_folder_name(self.video_folder_var.get(), DEFAULT_VIDEO_FOLDER_NAME))
        folders = list(result["folders"])
        for folder in list(folders):
            journals = find_unfinished_journals(folder)
            if journals:
                folders.remove(folder)
                if messagebox.askyesno("끊긴 작업 발견", f"{os.path.basename(folder)}\n\n지난번 정리가 중간에 끊겼어요.\n지금 원래대로 되돌릴까요?"):
                    self._restore(journals[-1], [folder])
                    return
        done = [f for f in folders if has_completed_marker(f)]
        todo = [f for f in folders if not has_completed_marker(f)]
        if not todo and done:
            folder = done[-1]
            self.selected_folders = []
            manifest = find_latest_manifest(folder)
            links = [("다른 현장", self.clear_folders)]
            if manifest:
                links.insert(0, ("되돌리기", lambda m=manifest, f=folder: self._ask_restore(m, [f])))
            self.done_info = {"ok": True, "title": "이미 정리된 폴더예요", "message": os.path.basename(folder),
                              "button": "결과 폴더 열기", "button_command": lambda f=folder: open_path_in_explorer(f), "links": links}
            self.show("done")
            return
        self.selected_folders = todo
        self.show("ready" if todo else "empty")

    # ---------------------------------------------------------------- 실행
    def run_classification(self) -> None:
        if self._running or not self.selected_folders:
            return
        try:
            options = self.current_options()
        except Exception as exc:
            messagebox.showerror("설정 확인", str(exc))
            return
        if not options.copy_mode and not self._move_confirmed:
            if not messagebox.askyesno("원본 옮기기 확인", "설정이 '원본 옮기기'입니다.\n사진·영상이 현장 폴더에서 사진_XX 폴더로 옮겨집니다(삭제 아님).\n끝난 뒤 '되돌리기'로 언제든 원래대로 돌릴 수 있어요.\n\n진행할까요?"):
                return
            self._move_confirmed = True
        folders = list(self.selected_folders)
        self._running = True
        self._started_at = time.monotonic()
        self.show("working")
        threading.Thread(target=self._worker, args=(folders, options), daemon=True).start()
        self.root.after(100, self._poll_result)

    def _worker(self, folders: List[str], options: ClassificationOptions) -> None:
        results: List[ClassificationResult] = []
        failures: List[str] = []
        manifests: List[str] = []
        for folder in folders:
            try:
                result = mark_classification_result_completed(classify_photo_video_files_engine(folder, options))
                results.append(result)
                if result.manifest_path:
                    manifests.append(result.manifest_path)
            except Exception as exc:
                failures.append(f"{os.path.basename(folder)}: {exc}")
        batch = ""
        if len(manifests) > 1:
            try:
                base = Path(os.path.commonpath([r.source_folder for r in results]))
                batch = str(base / f"{BATCH_MANIFEST_PREFIX}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
                atomic_write_json(batch, {"version": MANIFEST_VERSION, "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                          "batch_manifests": manifests, "results": [r.as_dict() for r in results]})
            except Exception:
                batch = ""
        elif manifests:
            batch = manifests[0]
        self._result_q.put((results, failures, batch))

    def _poll_result(self) -> None:
        try:
            results, failures, manifest = self._result_q.get_nowait()
        except queue.Empty:
            self.root.after(100, self._poll_result)
            return
        wait_ms = int(max(0.0, SPINNER_MIN_SECONDS - (time.monotonic() - self._started_at)) * 1000)
        self.root.after(wait_ms, lambda: self._finish(results, failures, manifest))

    def _finish(self, results, failures, manifest) -> None:
        self._running = False
        self.last_manifest_path = manifest
        self.last_output_paths = [r.output_folder for r in results]
        errors = sum(r.error_count for r in results)
        ok = not failures and errors == 0 and bool(results)
        details = list(failures) + [s for r in results for s in (r.error_samples or [])][:10]
        links = []
        if manifest:
            links.append(("되돌리기", lambda m=manifest, f=list(self.last_output_paths): self._ask_restore(m, f)))
        links.append(("다른 현장", self.clear_folders))
        message = "결과 폴더를 열어 두었어요"
        if any(r.heif_unread_count for r in results) and launcher_exe():
            message += "\n아이폰 사진은 새 설치 파일을 받아야 더 정확하게 나눠요"
            links.append(("새로 받기", self.open_download_page))
        if ok:
            self.done_info = {"ok": True, "title": "끝났어요", "message": message,
                              "button": "결과 폴더 열기", "button_command": self.open_results, "links": links}
        else:
            problem = len(failures) + errors
            self.done_info = {"ok": False, "title": "확인이 필요해요",
                              "message": f"정리하지 못한 항목 {problem}개" + (" · 나머지는 정리했어요" if results else ""),
                              "button": "자세히 보기", "button_command": lambda d=details: messagebox.showinfo("확인이 필요한 항목", "\n".join(d) or "-"),
                              "links": ([("결과 폴더 열기", self.open_results)] if results else []) + links}
        if manifest:
            add_history(manifest, self.last_output_paths, sum(r.photo_count for r in results), sum(r.video_count for r in results))
        self.selected_folders = []
        self.show("done")
        if results:
            self.open_results()

    def open_download_page(self) -> None:
        import webbrowser
        webbrowser.open(DOWNLOAD_PAGE)

    def open_results(self) -> None:
        for path in self.last_output_paths[:3]:
            open_path_in_explorer(path)

    # ---------------------------------------------------------------- 되돌리기
    def _ask_restore(self, manifest: str, folders=None, name: str = "") -> None:
        if isinstance(folders, str):
            folders = [folders] if folders else None
        folders = list(self.last_output_paths) if folders is None else list(folders)
        what = f"'{name}' 정리를" if name else "정리한 결과를"
        if messagebox.askyesno("되돌리기", f"{what} 원래대로 되돌릴까요?\n(정리 후 고친 파일은 지우지 않고 남겨 둡니다)"):
            self._restore(manifest, folders)

    def _restore(self, manifest: str, folders=None) -> None:
        if isinstance(folders, str):
            folders = [folders] if folders else None
        folders = list(self.last_output_paths) if folders is None else list(folders)
        try:
            out = restore_photo_video_classification_engine(manifest)
        except Exception as exc:
            messagebox.showerror("되돌리기 실패", str(exc))
            return
        self.last_manifest_path = ""
        restored = [f[: -len(COMPLETED_MARKER_SUFFIX)] if f.endswith(COMPLETED_MARKER_SUFFIX) else f for f in folders]
        restored = [f for f in restored if os.path.isdir(f)]
        if int(out.get("error_count", 0) or 0) == 0:
            mark_history_restored(manifest)
        ok = int(out.get("error_count", 0) or 0) == 0
        kept = int(out.get("protected_count", 0) or 0)
        self.done_info = {"ok": ok, "title": "원래대로 돌려놨어요" if ok else "일부만 되돌렸어요",
                          "message": (f"고친 파일 {kept}개는 지우지 않고 남겨 뒀어요" if kept else "")
                          + ("" if ok else f"\n되돌리지 못한 항목 {out.get('error_count')}개"),
                          "button": "폴더 열기" if restored else "", "button_command": lambda r=restored: [open_path_in_explorer(p) for p in r[:3]],
                          "links": [("다른 현장", self.clear_folders)]}
        self.show("done")


def create_root() -> tk.Tk:
    if DND_AVAILABLE and TkinterDnD is not None:
        return TkinterDnD.Tk()
    return tk.Tk()


def main() -> None:
    if sys.platform.startswith("win"):
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("AIFactory.PhotoVideoClassifier")  # 작업 표시줄에 앱 아이콘
        except Exception:
            pass
    first_time = needs_first_guide()
    root = create_root()
    app = PhotoVideoClassifierApp(root)
    root.after(200, lambda: app.start_popup(first_time))
    root.mainloop()


if __name__ == "__main__":
    main()
