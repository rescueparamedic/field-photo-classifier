/** @OnlyCurrentDoc — 이 스크립트가 붙어 있는 시트 하나에만 접근(다른 시트·파일 권한 요청 안 함) */
/**
 * 현장 사진 분류기 — 개선 요청 받는 곳 (구글 시트 > 확장 프로그램 > Apps Script 에 붙여 넣기)
 *
 * 프로그램이 보낸 개선 요청을 이 시트의 '개선요청' 탭에 한 줄씩 추가합니다.
 * 시트는 대표님만 볼 수 있습니다(시트 공유 설정 그대로). 이 코드는 "추가"만 하고 읽기·삭제는 하지 않습니다.
 *
 * 칸: 받은 시각 | 보낸 시각 | 이름 | 요청 내용 | 프로그램 버전 | 보낸 PC 번호 | 상태 | 검토 결과(Claude) | 대표 결정 | 반영 버전
 * 상태 흐름: 접수 → 검토 완료 → 승인/보류/거절 → 개발 중 → 배포
 */
const SHEET_NAME = '개선요청';
const HEADER = ['받은 시각', '보낸 시각', '이름', '요청 내용', '프로그램 버전', '보낸 PC 번호', '상태', '검토 결과(Claude)', '대표 결정', '반영 버전'];
const MAX_TEXT = 2000;

function getSheet_() {
  const book = SpreadsheetApp.getActiveSpreadsheet();
  let sheet = book.getSheetByName(SHEET_NAME);
  if (!sheet) {
    sheet = book.insertSheet(SHEET_NAME);
    sheet.appendRow(HEADER);
    sheet.setFrozenRows(1);
    sheet.getRange(1, 1, 1, HEADER.length).setFontWeight('bold');
    sheet.setColumnWidth(4, 420);
    sheet.setColumnWidth(8, 420);
  }
  return sheet;
}

function clean_(value, max) {
  // 수식으로 실행되지 않게 맨 앞의 = + - @ 앞에 ' 를 붙임
  let text = String(value == null ? '' : value).slice(0, max);
  if (/^[=+\-@]/.test(text)) text = "'" + text;
  return text;
}

function reply_(ok, message) {
  return ContentService.createTextOutput(JSON.stringify({ ok: ok, message: message }))
    .setMimeType(ContentService.MimeType.JSON);
}

function doPost(e) {
  let data;
  try {
    data = JSON.parse(e.postData.contents);
  } catch (err) {
    return reply_(false, 'bad json');
  }
  if (!data || data.app !== 'FieldPhotoClassifier' || !String(data.text || '').trim()) {
    return reply_(false, 'rejected');
  }
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    getSheet_().appendRow([
      new Date(),
      clean_(data.sent_at, 40),
      clean_(data.name, 40),
      clean_(data.text, MAX_TEXT),
      clean_(data.version, 20),
      clean_(data.client_id, 40),
      '접수', '', '', ''
    ]);
  } finally {
    lock.releaseLock();
  }
  return reply_(true, 'saved');
}

/** 설치 확인용: 웹 주소를 브라우저로 열면 'ok'가 보입니다. */
function doGet() {
  return reply_(true, 'ok');
}
