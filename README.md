# 현장 사진 분류기

집수리 현장에서 찍은 사진·영상을 폴더에 놓고 **[나누기]** 한 번 누르면 사진_01, 사진_02 … 폴더로 나눠 주는 Windows 프로그램입니다.

- 연사로 찍은 앵글별로 한 장씩 각 폴더에 배분, 흔들린 컷은 제외
- 작업 전/후 영상을 구분해 폴더마다 1개씩
- 끝나면 결과 폴더 자동 열기, 언제든 **되돌리기**
- 첫 화면 아래 **사용방법**에서 쓰는 법과 작동원리 보기
- 켤 때 시간·요일·날씨에 맞는 인사말(날씨: 기상청 공개 예보, 지역 번호만 보냄)
- 사진은 내 PC 안에서만 처리합니다(어디로도 보내지 않음)

## 설치
[Releases](../../releases/latest)에서 `FieldPhotoClassifier.exe`(현장사진분류기 설치 파일)를 받아 실행하세요. 처음 켜면 바탕화면에 '현장 사진 분류기' 아이콘이 생기고, 다음부터는 그 아이콘으로 켜면 됩니다. 켤 때마다 새 버전이 있으면 자동으로 업데이트됩니다.
처음 실행할 때 Windows가 "알 수 없는 게시자" 경고를 띄우면 **추가 정보 → 실행**을 누르세요.

- 아이폰 사진(HEIC)과 라이브 포토도 나눌 수 있습니다. v4.7 이하 설치 파일을 쓰고 있다면 새로 받아 주세요.

## 사용한 공개 소프트웨어
설치 파일에는 아이폰 사진을 읽기 위한 [pi-heif](https://github.com/bigcat88/pillow_heif)(BSD-3-Clause), [libheif](https://github.com/strukturag/libheif)·[libde265](https://github.com/strukturag/libde265)(LGPLv3)가 수정 없이 들어 있습니다. 라이선스 전문은 설치 파일 안 `pi_heif` 정보 폴더와 각 링크에 있습니다.

## 구조 (관리자용)
- `photo_video_classifier_vX_Y_*.py` — 프로그램 본체(버전별)
- `release/` — 배포 중인 버전(`classifier.py` + `version.json`). 실행기가 여기를 확인해 업데이트
- `updater_launcher.py` — 설치 파일(exe)이 되는 자동 업데이트 실행기
- `tools/make_release.py` — 새 버전 배포판 만들기
- `tests/` — 자동 테스트
