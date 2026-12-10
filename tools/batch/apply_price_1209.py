# -*- coding: utf-8 -*-
"""套原廠 1209 定價版（27Q3Q4_DST_APP_1st_ORDER_Emers_1209定價_1st_WHSL）的台灣建議售價 TW-SRP（AO 欄）與韓幣價（T 欄）。
用法：python3 -I tools/batch/apply_price_1209.py <xlsx>；改動清單寫 price_1209_log.json"""
import sys, os, json, openpyxl
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))
ws = [w for w in openpyxl.load_workbook(sys.argv[1], data_only=True).worksheets if w.sheet_state == 'visible'][0]
src, by_style = {}, {}
for r in range(8, ws.max_row + 1):
    st, cc, krw, twd = ws.cell(r, 16).value, ws.cell(r, 21).value, ws.cell(r, 20).value, ws.cell(r, 41).value
    if st:
        src.setdefault((st, cc), (twd, krw)); by_style.setdefault(st, set()).add(twd)
p = os.path.join(ROOT, 'data.js'); s = open(p, encoding='utf-8').read()
a = s.index('window.SDR_ITEMS=') + len('window.SDR_ITEMS='); items, end = json.JSONDecoder().raw_decode(s[a:])
log = []
for x in items:
    if x['div'] != 'APP': continue
    v = src.get((x['style'], x['cc']))
    if not v:
        ps = by_style.get(x['style'], set())
        if len(ps) == 1: v = (list(ps)[0], x.get('krw'))
        else: log.append({'id': x['id'], 'note': '原廠表找不到，價格未動'}); continue
    twd, krw = v
    if twd and twd != x.get('price'):
        log.append({'id': x['id'], 'old': x.get('price'), 'new': twd}); x['price'] = twd
    if krw and krw != x.get('krw'): x['krw'] = krw
open(p, 'w', encoding='utf-8').write(s[:a] + json.dumps(items, ensure_ascii=False) + s[a + end:])
json.dump(log, open(os.path.join(HERE, 'price_1209_log.json'), 'w'), ensure_ascii=False, indent=1)
ch = [l for l in log if 'new' in l]
print('改價款色', len(ch), '款', len({l['id'].split('-')[0] for l in ch}), '漲', sum(l['new'] > (l['old'] or 0) for l in ch), '降', sum(l['new'] < (l['old'] or 0) for l in ch))
print([l for l in log if 'note' in l])
