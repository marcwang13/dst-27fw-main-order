// 2nd Main Order 收單設定（2026-12-10 從 Main Order 拆出）。
// SUBMIT_URL：2nd 專用 Google Apps Script（綁「DESCENTE 27FW 正式訂貨 2nd 線上訂單」試算表）部署後的網址。
// 留空時，網站會進入「傳單模式」：經銷商下載 Excel 訂單本後用 LINE / Email 傳給業務。
window.SDR_CONFIG = {
  BATCH: '2nd',
  DEADLINE: '2027/1/21（四）',
  SUBMIT_URL: ''
};
