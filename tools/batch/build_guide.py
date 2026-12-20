# -*- coding: utf-8 -*-
"""FTW 鞋類下單指南 ftw/guide/index.html（2026-12-20，給 Marc 確認用，確認前不從收單站連過來）。
系列地圖讀 ftw/tree/index.html 的資料（系列、款式圖、星號），所以樹狀圖重跑後要再跑這支。
銷售重點寫死在 guide_tpl.html（專賣店 2025/12–2026/11，只寫佔比與名次）。12/20 Marc：給經銷看，不寫雙數、打折、正價、賣出率，不放資料說明；店點一律寫「專賣店」。
分級寫在 guide_tpl.html 的 GR：1＝★ 必下（品牌主打，config.js STARS brand）、2＝☆ 建議（銷售推薦）、其他＝可選；新增的建議款 Marc 確認後再同步到收單站與樹狀圖星號。
網頁原始碼經銷商看得到，模板裡不要寫內部註解。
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
html = open(os.path.join(ROOT, 'tools/batch/guide_tpl.html'), encoding='utf-8').read().replace('/*LINES*/', D)
assert '/*SALES*/' not in html
open(os.path.join(ROOT, 'ftw/guide/index.html'), 'w', encoding='utf-8').write(html)
print('ftw/guide/index.html 已產生')
