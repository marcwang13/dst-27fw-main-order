# -*- coding: utf-8 -*-
"""從根目錄 ref.js 產生 ftw/ref.js（鞋類站專用的過往銷售參考）。
2026-12-20 Marc：給經銷商看的資料不寫我們賣出的件數，只用佔比／名次。
  - 只留 FTW 款（data.js batch='FTW'，key＝pre 或 style）
  - 每個區域：店均月銷 m 換成名次 rk（本次鞋款裡，同區域有數字的款依店均月銷排序，1＝最好賣）與 n（排名款數）
  - 拿掉參考店數 k
  - 銷售率 st、正價比例 fp 也拿掉（12/20 Marc：給經銷看，不寫正價售出、賣出率）；名次只留前 10 名
  - 尺寸 sz、顏色 c 是 %，照留
根目錄 ref.js 重產後要重跑：python3 tools/batch/build_ftw_ref.py
"""
import os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def js_obj(path, var):
    s = open(os.path.join(ROOT, path), encoding='utf-8').read()
    i = s.index(var + '=') + len(var) + 1
    return json.JSONDecoder().raw_decode(s[i:])[0]
items = js_obj('data.js', 'window.SDR_ITEMS')
ref = js_obj('ref.js', 'window.DSTC_REF')
keys = sorted({(x.get('pre') or x['style']) for x in items if x.get('batch') == 'FTW'})
S = {k: json.loads(json.dumps(ref['s'][k])) for k in keys if k in ref['s']}
for reg in ('n', 'c', 's', 'a'):
    ranked = sorted([k for k in S if S[k].get('t') != 'none' and S[k]['R'].get(reg)], key=lambda k: -S[k]['R'][reg]['m'])
    for i, k in enumerate(ranked):
        d = S[k]['R'][reg]
        d.pop('m', None); d.pop('k', None); d.pop('st', None); d.pop('fp', None)
        d['rk'] = i + 1 if i < 10 else None; d['n'] = len(ranked)  # 給經銷看：只秀前 10 名
out = {'meta': {'built': ref['meta'].get('built'), 'ftw': 1}, 's': S}
txt = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
assert '"m":' not in txt and '"k":' not in txt
open(os.path.join(ROOT, 'ftw', 'ref.js'), 'w', encoding='utf-8').write(
    '// 鞋類站過往銷售參考（tools/batch/build_ftw_ref.py 從 ref.js 產生，勿手改）。只有名次與佔比，不含件數、店數。\nwindow.DSTC_REF=' + txt + ';\n')
print('ftw/ref.js：', len(S), '款，FTW 款共', len(keys))
