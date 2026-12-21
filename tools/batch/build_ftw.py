# -*- coding: utf-8 -*-
"""從根目錄 index.html（1st Main Order）產生 ftw/index.html（FTW 鞋類 Main Order）。
2026-12-19：原廠 12/17 寄「DST AW27 _ FTW Main Order (WHSL)」，鞋類獨立成一張單。
跟 2nd 一樣，功能與 1st 完全相同，只差：
  - <base href="../">，圖片、data.js、big/ 共用根目錄檔案
  - 讀 ftw/config.js（BATCH='FTW'、DEADLINE、自己的 SUBMIT_URL）
  - localStorage／sessionStorage 鍵 dstc- → dstcf-（登入、草稿、已送出各自獨立）
  - 系列樹狀圖開 ftw/tree/
  - 過往銷售參考讀 ftw/ref.js（先跑 build_ftw_ref.py）
**根目錄 index.html 改了任何東西，都要重跑：python3 tools/batch/build_2nd.py 和 build_ftw.py**
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

def rep(pat, new, n=1, regex=False):
    global s
    c = len(re.findall(pat, s)) if regex else s.count(pat)
    if c != n:
        sys.exit(f'錨點數量不對（{c}≠{n}）：{pat[:80]}')
    s = re.sub(pat, new, s) if regex else s.replace(pat, new)

rep('<head>\n', '<head>\n<base href="../">\n<!-- 由 tools/batch/build_ftw.py 從根目錄 index.html 產生，請勿直接修改 -->\n')
rep(r'<script src="config\.js\?v=([^"]+)"></script>', r'<script src="ftw/config.js?v=\1-f20261221a"></script>', regex=True)
k = len(re.findall(r"'dstc-", s))
if k < 8:
    sys.exit(f"'dstc- 鍵只找到 {k} 個，程式可能改過，請檢查")
s = s.replace("'dstc-", "'dstcf-")
rep(r"window\.open\('tree/\?v=", "window.open('ftw/tree/?v=", regex=True)
# 2026-12-20 鞋類站讀 ftw/ref.js（只有名次與佔比，不含件數、店數；tools/batch/build_ftw_ref.py 產生）
rep(r'<script src="ref\.js\?v=([^"]+)"></script>', r'<script src="ftw/ref.js?v=\1-f20261220"></script>', regex=True)

os.makedirs(os.path.join(ROOT, 'ftw'), exist_ok=True)
open(os.path.join(ROOT, 'ftw', 'index.html'), 'w', encoding='utf-8').write(s)
print('ftw/index.html 已產生')
