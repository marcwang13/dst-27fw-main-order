# -*- coding: utf-8 -*-
"""原廠 12/17「DST AW27 _ FTW Main Order (WHSL)」（27FW_FTW_GLOBAL_ORDER_1217 WHSL.xlsx）套進 DSTC。
鞋類獨立成一張單：表上有的款色 batch 改成 'FTW'（等於從 2nd 拿掉），價格／尺寸／月份以表為準。
來源列已轉成 src_rows_1217.json（款號、色號、SIZE ASSORTMENT 白底＝有開、TW-SRP、NOTE、REMARK、上市日）。
  - NOTE「本季不開放」的款色 batch 改 'drop'（兩站都不出現），清單寫 dropped_1217.json
  - 2nd 裡的鞋款，表上沒有的（FTW Pre-order 已下的款色）留在 2nd，不動，清單寫 left_in_2nd.json
  - 表上有、系統沒有的新款色：沿用同款資料，款式圖另外補（tools/ftw_1217/newimg.json）
重跑安全：python3 -I tools/ftw_1217/apply_ftw_1217.py
"""
import os, json, re, collections
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(ROOT, 'data.js')
s = open(P, encoding='utf-8').read()
i = s.index('['); j = s.rindex(']') + 1
ITEMS = json.loads(s[i:j])
SRC = json.load(open(os.path.join(HERE, 'src_rows_1217.json'), encoding='utf-8'))
NEWIMG = json.load(open(os.path.join(HERE, 'newimg.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'newimg.json')) else {}
EXTRA = json.load(open(os.path.join(HERE, 'new_styles.json'), encoding='utf-8'))   # 新款（系統沒有的款）的中文資料
CCZH = json.load(open(os.path.join(HERE, 'cc_zh.json'), encoding='utf-8'))

# 原廠色號修正（表上筆誤）：LGRY0 → LGRY
CCFIX = {('SS423LBTO1', 'LGRY0'): ('LGRY', '原廠表色號寫 LGRY0，系統用 LGRY，待原廠確認')}
GEN = {'U': '中性', 'W': '女'}

def mon(d):
    m = re.match(r'(\d{1,2})/\d{1,2}/(\d{4})', d or '')
    if not m: return None
    k = int(m.group(1)) + 1   # 系統沿用「韓國上市月＋1＝台灣到貨月」，與既有 FTW 資料一致
    return f'{k}月'

def launch(d):
    m = re.match(r'(\d{1,2})/(\d{1,2})/(\d{4})', d or '')
    return f'{m.group(3)}/{int(m.group(1)):02d}/{int(m.group(2)):02d}' if m else ''

ftw_old = [x for x in ITEMS if x.get('div') == 'FTW']
by_sc = {(x['style'], x['cc']): x for x in ftw_old}
by_st = collections.defaultdict(list)
for x in ftw_old: by_st[x['style']].append(x)
# 單色款原本沒填色號（EDGE COURT CLASSY／VINTAGE），表上給了色號，視為同一筆
for st in ('SS323LSN74', 'SS323LSN75'):
    if (st, '') in by_sc:
        by_sc[(st, None)] = by_sc.pop((st, ''))

seen = collections.Counter()
used_ids = set(); out = []; dropped = []; log = []
for r in SRC:
    st, cc = r['style'], r['cc']
    note2 = []
    if (st, cc) in CCFIX:
        cc, n = CCFIX[(st, cc)]; note2.append(n)
    seen[(st, cc)] += 1
    if cc == 'TBD':
        cc = 'TBD' + (str(seen[(st, 'TBD')]) if seen[(st, 'TBD')] > 1 else '')
        note2.append('原廠新色，色號與顏色待原廠確認')
    base = by_sc.get((st, cc)) or by_sc.get((st, None))
    is_new = base is None
    if base is None:
        sib = by_st.get(st)
        base = dict(sib[0]) if sib else dict(EXTRA[st])
        for k in ('photos', 'eb', 'pre', 'from', 'reorder', 'dlv', 'chg'):
            base.pop(k, None)
        base['doll'] = NEWIMG.get(f'{st}-{cc}', '')
    it = base if not is_new else base
    if not is_new: by_sc.pop((st, cc), None) if (st, cc) in by_sc else by_sc.pop((st, None), None)
    it = dict(it)
    it['id'] = it.get('id') if not is_new else f'{st}-{cc}'
    if it['id'] in ('SS323LSN74', 'SS323LSN75'): pass   # id 綁圖，不改
    it['style'] = st; it['cc'] = cc; it['sku'] = st + cc
    it['color'] = it['color'] if (not is_new and it.get('color')) else CCZH.get(cc, '新色（待確認）' if cc.startswith('TBD') else cc)
    it['price'] = r['srp']
    it['sizes'] = r['sizes']
    it['gen'] = GEN.get(r['gen'], '中性')
    it['run'] = 'SH'
    m = mon(r['launch']);
    if m: it['mon'] = m
    it['launch'] = launch(r['launch'])
    it.pop('eb', None)
    notes = []
    if re.search(r'暫定', it.get('note') or '') or '가칭' in r['name']: notes.append('品名為原廠暫定名稱')
    if r['note']: notes.append('原廠備註：' + r['note'])
    if r['remark']: notes.append('原廠備註：全球專案款，原廠另外彙整訂量')
    notes += note2
    if r['run'] and not r['sizes']: notes.append('原廠表沒有開放尺寸，待確認')
    it['note'] = '；'.join(notes)
    it['fnote'] = r['note']
    it['batch'] = 'drop' if r['note'] == '本季不開放' else 'FTW'
    if is_new: log.append(f"新款色 {st} {cc}（{'新款' if st not in by_st else '同款新色'}）")
    if it['batch'] == 'drop': dropped.append({'id': it['id'], 'sku': it['sku'], 'zh': it['zh'], 'color': it['color'], 'note': r['note']})
    assert it['id'] not in used_ids, it['id']; used_ids.add(it['id'])
    out.append(it)

left = [x for x in by_sc.values()]
for x in left: log.append(f"表上沒有，留在 2nd：{x['sku']} {x['zh']} {x['color']}")

keep = [x for x in ITEMS if x.get('div') != 'FTW']
res = keep + out + [x for x in left]
open(P, 'w', encoding='utf-8').write(s[:i] + json.dumps(res, ensure_ascii=False) + s[j:])
json.dump(dropped, open(os.path.join(HERE, 'dropped_1217.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump([{'id': x['id'], 'sku': x['sku'], 'zh': x['zh'], 'color': x['color']} for x in left], open(os.path.join(HERE, 'left_in_2nd.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(log, open(os.path.join(HERE, 'apply_log_1217.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
c = collections.Counter(x['batch'] for x in out)
print('FTW 款色', c['FTW'], '款', len({x['style'] for x in out if x['batch'] == 'FTW'}), '／不開放', c['drop'], '／留在 2nd', len(left))
print('\n'.join(log))
