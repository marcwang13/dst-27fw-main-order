# -*- coding: utf-8 -*-
"""index.html 加 1st／2nd 批次支援（一次性；錨點找不到就停）。
批次設定在 config.js：BATCH（'1st'／'2nd'）、DEADLINE（交單截止文字）。"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit(f'錨點數量不對（{c}≠{n}）：{old[:80]}')
    s = s.replace(old, new)

# 1) data.js 載入後依批次過濾；標題、頁首、截止日
rep('<script src="story.js?v=20261204a"></script>\n',
    '<script src="story.js?v=20261204a"></script>\n'
    '<script>\n'
    '/* 1st／2nd 兩次收單：只留本批款色（config.js 的 BATCH）。2026-12-10 */\n'
    '(function(){ var C=window.SDR_CONFIG||{}, B=C.BATCH||\'1st\'; window.DSTC_BATCH=B; window.DSTC_DEADLINE=C.DEADLINE||\'\';\n'
    '  window.SDR_ITEMS=(window.SDR_ITEMS||[]).filter(function(x){ return (x.batch||\'1st\')===B; });\n'
    '  document.title=\'DESCENTE 27FW 正式訂貨 \'+B+\' Order（27Q3Q4）\';\n'
    '  var em=document.querySelector(\'.brand em\'); if(em) em.innerHTML=\'<b class="bt-due">\'+B+\' Order・交單截止 \'+window.DSTC_DEADLINE+\'</b>\';\n'
    '})();\n'
    '</script>\n')

# 截止日樣式
rep('.brand em{font-style:normal;color:color-mix(in srgb,var(--brand-ink) 70%,transparent);font-size:13px}',
    '.brand em{font-style:normal;color:color-mix(in srgb,var(--brand-ink) 70%,transparent);font-size:13px}\n'
    '.brand .bt-due{display:inline-block;padding:3px 10px;border:1px solid #f2c94c;border-radius:999px;color:#f2c94c;font-weight:700;letter-spacing:.02em;white-space:nowrap}')

# 2) 分頁只列本批有商品的
rep("$('#tabs').innerHTML = TAB_ORDER.map(s=>btn(s,'tab')).join('');",
    "$('#tabs').innerHTML = TAB_ORDER.filter(s=>ITEMS.some(i=>i.sheet===s)).map(s=>btn(s,'tab')).join('');")

# 3) 訂單編號：DSTC1ST-／DSTC2ND-
rep("`DSTC27-${String(now.getFullYear()).slice(2)}",
    "`DSTC${(window.DSTC_BATCH||'1st').toUpperCase()}-${String(now.getFullYear()).slice(2)}")

# 4) 檔名：Excel 訂單本、交單彙整
rep('`DESCENTE_27Q3Q4_訂單本${', '`DESCENTE_27Q3Q4_${window.DSTC_BATCH||\'1st\'}_訂單本${', 3)
rep("const HO_BRAND='DESCENTE 27FW 27Q3Q4', HO_FILE='DESCENTE_27Q3Q4', HO_KEY='dstc-ho';",
    "const HO_BRAND='DESCENTE 27FW 27Q3Q4 '+(window.DSTC_BATCH||'1st'), HO_FILE='DESCENTE_27Q3Q4_'+(window.DSTC_BATCH||'1st'), HO_KEY='dstc-ho';")

open(p, 'w', encoding='utf-8').write(s)
print('ok')
