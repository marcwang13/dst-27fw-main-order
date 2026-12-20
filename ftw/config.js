// FTW 鞋類 Main Order 收單設定（2026-12-19 從 2nd 拆出：原廠 12/17「DST AW27 _ FTW Main Order (WHSL)」，鞋類獨立成一張單）。
// SUBMIT_URL：FTW 專用 Google Apps Script（綁「DESCENTE 27FW 正式訂貨 FTW 線上訂單」試算表，系統帳號）部署後的網址；留空＝傳單模式。
// TREE_FIRST：第一次進站先導到系列樹狀圖（看本季下單輪廓），按「開始下單」回來後記在 localStorage，之後直接進下單頁。2026-12-20
// STARS：主打星號，key＝款號。k:'brand' 品牌主打（來源：品牌部 Mark 11/9「Descente _ 27Q3Q4 FTW pre-order」、12/17「DST AW27 _ FTW Main Order (WHSL)」信）；
//        k:'sales' 銷售推薦（依專賣店銷售數據）。樹狀圖 tools/tree/cfg/dst_ftw.py 的 STARS 要同步。
window.SDR_CONFIG = {
  BATCH: 'FTW',
  DEADLINE: '2027/1/13（三）',
  SUBMIT_URL: 'https://script.google.com/macros/s/AKfycbw-p3ZDfWPsqH9B4SrQxzH7qO1fyD_aFMwbGrV0H9LFZw5aeHWdLOaZ8gYOWAEFRtDm_A/exec',
  TREE_FIRST: 'ftw/tree/',
  STARS: {
    SS313RRN73: { k: 'brand', t: 'AW27 主力款，建議每間專賣店都要有' },
    SS313RRN76: { k: 'brand', t: 'AW27 主力款，建議每間專賣店都要有（Early Buy 款，這次是新顏色）' },
    SS313RRN71: { k: 'brand', t: '品牌本季重點放在 Delta Pro 系列' },
    SS313RRN72: { k: 'brand', t: '品牌本季重點放在 Delta Pro 系列' },
    SS313LCR71: { k: 'brand', t: '休閒鞋本季主打款' },
    // 2026-12-20 銷售推薦
    SS323LSD73: { k: 'sales', t: '前代 TEMPER SLIDE 是去年賣第 5 名的鞋款，店裡已賣完' },
    SS323LSD71: { k: 'sales', t: '同款延續，拖鞋好入手、好加購' },
    SS323LSD72: { k: 'sales', t: '前代 ICING NAS 是去年賣最多的拖鞋' },
    SS313RRN85: { k: 'sales', t: '前代 RUN STEP 去年在店裡賣完' }
  }
};
