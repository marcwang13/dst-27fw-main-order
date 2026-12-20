# -*- coding: utf-8 -*-
"""FTW 鞋類下單指南 ftw/guide/index.html（2026-12-20，給 Marc 確認用，確認前不從收單站連過來）。
系列地圖讀 ftw/tree/index.html 的資料（系列、款式圖、星號），所以樹狀圖重跑後要再跑這支。
銷售數字：WHL 系統 DESCENTE 鞋類 2025/12–2026/11，直營＋雷根＋動力（tools/tree/sales.py 同一批資料），這裡寫死，更新時重算。
市場數字：每一筆都附來源連結。"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
t = open(os.path.join(ROOT, 'ftw/tree/index.html'), encoding='utf-8').read()
a = t.index('const B=') + 8
B = json.JSONDecoder().raw_decode(t[a:])[0]
d = open(os.path.join(ROOT, 'data.js'), encoding='utf-8').read(); i = d.index('window.SDR_ITEMS=')
ITEMS = json.JSONDecoder().raw_decode(d[i + 17:])[0]
def fallback(no):  # 樹狀圖沒抓到款式圖時，用 data.js 同款號的款式圖
    for x in ITEMS:
        if x.get('style') == no and x.get('doll') and os.path.exists(os.path.join(ROOT, 'big', x['doll'] + '.jpg')):
            return '../../big/' + x['doll'] + '.jpg'
    return ''
ORDER = {'FTW RUNNING': ['ELITE（DELTA）', 'PERFORMER（ENERZITE）', 'EASY', 'TRAIL'],
         'FTW MOVEWEAR': ['CHRON', 'CLASSIC RUNNING', 'SNEAKERS', 'UTILITY', 'SEASONAL', 'COLLABO']}
lines = []
for b in B:
    for l in b['lines']:
        ser = {s['name']: s for s in l['series']}
        lines.append(dict(name=l['name'], t=l['t'], series=[dict(name=n, role=ser[n]['role'], styles=ser[n]['styles'], colors=ser[n]['colors'],
            pmin=ser[n]['pmin'], pmax=ser[n]['pmax'], pos=ser[n]['pos'],
            sty=[dict(no=y['no'], zh=y['zh'], c=y['c'], img=('../tree/' + y['img']) if y['img'] else fallback(y['no']), star=y.get('star')) for y in ser[n]['sty']])
            for n in ORDER[l['name']] if n in ser]))
D = json.dumps(lines, ensure_ascii=False)
def public_sales():
    # 2026-12-20 Marc：不要讓經銷看到我們賣出幾雙，網頁裡只放佔比、正價比例、賣出率、名次（連原始碼也不放雙數、金額）
    g = json.load(open(os.path.join(ROOT, 'tools/batch/guide_sales.json'), encoding='utf-8'))
    T = sum(v for _, v in g['month']) or 1
    ser = sorted(g['series'].items(), key=lambda x: -x[1]['q'])
    szT = sum(v for _, v in g['size']['U']) or 1
    return dict(total=dict(fp=g['total']['fp'], st=g['total']['st']),
                series={k: dict(rk=i + 1, share=v['share'], fp=v['fp'], st=v['st']) for i, (k, v) in enumerate(ser)},
                fams=[dict(name=f['name'], series=f['series'], share=f['share'], fp=f['fp'], st=f['st']) for f in g['fams']],
                month=[[k, round(v / T * 100, 1)] for k, v in g['month']],
                size=[[k, round(v / szT * 100, 1)] for k, v in g['size']['U'] if v / szT >= 0.004],
                band=[[k, p] for k, p, _ in g['band']],
                color=[[k, round(v / g['total']['q'] * 100)] for k, v in g['color']])
html = open(os.path.join(ROOT, 'tools/batch/guide_tpl.html'), encoding='utf-8').read().replace('/*LINES*/', D).replace('/*SALES*/', json.dumps(public_sales(), ensure_ascii=False))
open(os.path.join(ROOT, 'ftw/guide/index.html'), 'w', encoding='utf-8').write(html)
print('ftw/guide/index.html 已產生')
