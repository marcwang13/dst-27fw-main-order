# 2026-12-20 FTW 站「實體圖」按鈕跳出的是原廠款式線稿（多色 CAD），不是實拍。
# FTW 款色 data.js 的 photos 原本放「原廠配色照」，鞋類這欄 39 張全是線稿 → 清空。
# 實體圖只留 rp.js 的韓國門市／官網實拍（DSTC_RPI）與同款借圖（DSTC_RPB）；沒有實拍的款色按鈕會顯示「沒有實體圖」。
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, 'data.js')
s = open(P, encoding='utf-8').read(); i = s.index('['); j = s.rindex(']') + 1
a = json.loads(s[i:j]); log = []
for x in a:
    if x.get('batch') == 'FTW' and x.get('photos'):
        log.append([x['id'], x['photos']]); x['photos'] = []
open(P, 'w', encoding='utf-8').write(s[:i] + json.dumps(a, ensure_ascii=False) + s[j:])
json.dump(log, open(os.path.join(os.path.dirname(__file__), 'dropped_cad_photos_20261220.json'), 'w'), ensure_ascii=False, indent=0)
print('cleared', len(log))
