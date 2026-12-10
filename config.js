// 收單設定：把 Google Apps Script 部署後的網址貼在 SUBMIT_URL。
// 留空時，網站會進入「傳單模式」：經銷商下載 Excel 訂單本後用 LINE / Email 傳給業務。
window.SDR_CONFIG = {
  // 1st／2nd 兩次收單（2026-12-10）：本站＝1st Main Order，2nd 在 2nd/ 資料夾
  BATCH: '1st',
  DEADLINE: '2026/12/17（四）',
  SUBMIT_URL: 'https://script.google.com/macros/s/AKfycbxvudd7CBJzFcuxFbhq1_huI9BwEY3zXGxW-_ODDJrs2SSTNJmPVLJYULRk_uiDaqzy/exec'
};
