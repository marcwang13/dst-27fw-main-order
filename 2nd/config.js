// 2nd Main Order 收單設定（2026-12-10 從 Main Order 拆出）。
// SUBMIT_URL：2nd 專用 Google Apps Script（綁「DESCENTE 27FW 正式訂貨 2nd 線上訂單」試算表）部署後的網址。
// 後台試算表：DESCENTE 27FW 正式訂貨 2nd 線上訂單（1NRsHMkK1fxZS5-dwPOiQYfnu4MNJFFd9EDXnX36A7Ck，系統帳號）；Apps Script「DESCENTE 27FW 正式訂貨 2nd 收單」
window.SDR_CONFIG = {
  BATCH: '2nd',
  DEADLINE: '2027/1/21（四）',
  // 下單指南（2026-12-21）：tools/guide/gen.py tools/guide/cfg/dst_2nd.py；頁首入口＋每次進站先跳出
  GUIDE: '2nd/guide/',
  GUIDE_TITLE: '服裝與配件下單指南',
  SUBMIT_URL: 'https://script.google.com/macros/s/AKfycbwYGIKH9gsM1zSuCkS5ZnoH9INUjZ8lXR6TyNSR7ARw8ibOxLTQu2flLcjQy_rNq1wj/exec'
};
