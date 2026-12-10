# -*- coding: utf-8 -*-
"""從根目錄 index.html（1st Main Order）產生 2nd/index.html（2nd Main Order）。
兩站功能完全一樣，只差：
  - 2nd 頁面 <base href="../">，圖片、data.js、big/、series/ 等共用根目錄檔案
  - 讀 2nd/config.js（BATCH='2nd'、DEADLINE、自己的 SUBMIT_URL）
  - localStorage／sessionStorage 鍵 dstc- → dstc2-（登入、草稿、已送出各自獨立）
  - 系列樹狀圖開 2nd/tree/
**根目錄 index.html 改了任何東西，都要重跑：python3 tools/batch/build_2nd.py**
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

rep('<head>\n', '<head>\n<base href="../">\n<!-- 由 tools/batch/build_2nd.py 從根目錄 index.html 產生，請勿直接修改 -->\n')
rep(r'<script src="config\.js\?v=([^"]+)"></script>', r'<script src="2nd/config.js?v=\1"></script>', regex=True)
k = len(re.findall(r"'dstc-", s))
if k < 8:
    sys.exit(f"'dstc- 鍵只找到 {k} 個，程式可能改過，請檢查")
s = s.replace("'dstc-", "'dstc2-")
rep(r"window\.open\('tree/\?v=", "window.open('2nd/tree/?v=", regex=True)

os.makedirs(os.path.join(ROOT, '2nd'), exist_ok=True)
open(os.path.join(ROOT, '2nd', 'index.html'), 'w', encoding='utf-8').write(s)
print('2nd/index.html 已產生')
