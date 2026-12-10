# -*- coding: utf-8 -*-
"""DSTC Main Order 拆成 1st／2nd 兩次收單（2026-12-10 Marc 指示）。
用法：python3 -I tools/batch/apply_batch.py <原廠 27Q3Q4_DST_APP_1st_ORDER xlsx>

規則：
  - 原廠表「정규1차_오더시트」有篩選 SEASON=3，篩選後看得到的款＝1st（184 款）
  - 被篩掉的 season 4 款、表上沒有的 ACC 配件、FTW 鞋款＝2nd
  - data.js 每個款色加 batch 欄位（'1st'／'2nd'），網頁依 config.js 的 BATCH 只載入自己那批
  - 名單寫在 batch_1st.json（款號）供核對
"""
import sys, os, json, collections
import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))

wb = openpyxl.load_workbook(sys.argv[1])
ws = [w for w in wb.worksheets if w.sheet_state == 'visible'][0]
vis, hid = set(), set()
for r in range(8, ws.max_row + 1):
    st = ws.cell(r, 16).value  # P：Final Sty No.
    if not st:
        continue
    (hid if ws.row_dimensions[r].hidden else vis).add(st)
if vis & hid:
    sys.exit(f'同款號有篩選內外兩種：{sorted(vis & hid)}')

p = os.path.join(ROOT, 'data.js')
s = open(p, encoding='utf-8').read()
a = s.index('window.SDR_ITEMS=') + len('window.SDR_ITEMS=')
items, end = json.JSONDecoder().raw_decode(s[a:])
miss = []
for x in items:
    if x['div'] == 'APP':
        if x['style'] in vis:
            x['batch'] = '1st'
        elif x['style'] in hid:
            x['batch'] = '2nd'
        else:
            x['batch'] = '2nd'; miss.append(x['id'])
    else:
        x['batch'] = '2nd'
if miss:
    print('APP 款不在原廠表（歸 2nd）：', miss)
open(p, 'w', encoding='utf-8').write(s[:a] + json.dumps(items, ensure_ascii=False) + s[a + end:])
json.dump({'1st': sorted(vis), '2nd_app_q4': sorted(hid)}, open(os.path.join(HERE, 'batch_1st.json'), 'w'), ensure_ascii=False, indent=1)

c = collections.defaultdict(lambda: [set(), 0])
for x in items:
    k = (x['batch'], x['div']); c[k][0].add(x['style']); c[k][1] += 1
for k in sorted(c):
    print(k, len(c[k][0]), '款', c[k][1], '款色')
