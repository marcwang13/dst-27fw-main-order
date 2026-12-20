"""FTW 鞋類：Early Buy 鞋類單（11/12–11/15，EB 鞋類試算表「明細」）已下過的款，在款上加備註寫出 EB 已下的顏色。
Marc 12/20：「super v6 那個就是代表 early buy 有下過，只是這次新訂單是新顏色，在那個款式上備注」。
只寫顏色，不寫數量。用法：python3 tools/ftw_1217/add_eb_note.py <eb_all.json>"""
import json, re, sys, collections
eb_rows = json.load(open(sys.argv[1]))['rows']
eb = collections.defaultdict(collections.OrderedDict)
for r in eb_rows:
    eb[r['款號']].setdefault(r['色碼 SKU'][-4:], r['顏色'])
src = open('data.js', encoding='utf-8').read()
m = re.search(r'^(window\.SDR_ITEMS=)(\[.*\])(;?\s*)$', src, re.S)
items = json.loads(m.group(2))
log = {}
for it in items:
    it.pop('ebf', None)
    if it.get('batch') != 'FTW' or it['style'] not in eb: continue
    cols = eb[it['style']]
    same = it.get('cc') in cols
    it['ebf'] = {'cols': list(cols.values()), 'same': same}
    log.setdefault(it['style'], {'en': it['en'], 'eb': list(cols.values()), 'ftw': []})['ftw'].append(it.get('color'))
open('data.js', 'w', encoding='utf-8').write(m.group(1) + json.dumps(items, ensure_ascii=False) + m.group(3))
json.dump(log, open('tools/ftw_1217/eb_note_20261220.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(log, ensure_ascii=False, indent=1))
