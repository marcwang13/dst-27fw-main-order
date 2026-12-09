# -*- coding: utf-8 -*-
"""把原廠 27Q3Q4 DST APP 1st ORDER（1208 WHSL 版）套進 DSTC 訂貨系統。
用法：python3 -I tools/main_order_1208/apply_1208.py <原廠 xlsx 路徑>
做的事：
  1. APP 款色以原廠訂單表為準：款號（Pre→Final）、顏色、台灣建議售價 TW-SRP、韓幣價、月份、性別、布料／填充、英文品名
  2. 原廠「Change comment」翻成中文放 chg（卡片顯示「原廠變更」）
  3. 訂單表沒有的 APP 款（정규1차 미포함／DROP）從網站拿掉，清單寫在 dropped_1208.json
  4. 新款、換色、改設計的款，款式圖換成訂單表的 Final CAD（big/ 與 imgs.js），並拿掉 pc.js 的舊裁切框
  5. ACC／FTW 不在這份表：價格改 0（台灣定價待定），韓幣留在 krw
"""
import sys, os, re, json, hashlib, io, base64, collections, zipfile
import openpyxl
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1]

def load_js(path, var):
    s = open(path, encoding='utf-8').read()
    i = s.index('=', s.index(var)) + 1
    j = s.rindex(';')
    return s[:i], json.loads(s[i:j]), s[j:]

head, ITEMS, tail = load_js(os.path.join(ROOT, 'data.js'), 'window.SDR_ITEMS')
pc_src = open(os.path.join(ROOT, 'pc.js'), encoding='utf-8').read()
pc_i = pc_src.index('window.DSTC_PC=') + len('window.DSTC_PC=')
pc_j = pc_src.index(';', pc_i)
PC = json.loads(pc_src[pc_i:pc_j])

# ---------- 讀原廠表 ----------
wb = openpyxl.load_workbook(SRC, data_only=True)
ws = wb['정규1차_오더시트(1208)']
COLS = 'N P R S T U E G H L M AK AL AM AN AO'.split()
rows = []
for r in ws.iter_rows(min_row=8):
    d = {c.column_letter: c.value for c in r if c.column_letter in COLS}
    if d.get('P'):
        d['_row'] = r[0].row
        rows.append(d)

# 原廠表同款同色重複的列：依變更說明推回應有的顏色（SS322PSK73 第二列 BRWN 依「IVRY->BLK0」應為 BLK0），推不出就刪掉
FIXNOTE = {}
seen = set()
for r in list(rows):
    k = (r['P'], r['U'])
    if k in seen:
        sib = [x for x in rows if x['P'] == r['P']]
        txt = ' '.join(str(x['S'] or '') for x in sib)
        cand = [b for a, b in re.findall(r'\b([A-Z]{3}[A-Z0-9])\s*->\s*([A-Z]{3}[A-Z0-9])\b', txt) if b not in {x['U'] for x in sib}]
        if cand:
            FIXNOTE[(r['P'], cand[0])] = f"原廠表這色寫成 {r['U']}（與上一列重複），依變更說明判斷為 {cand[0]}，待原廠確認"
            r['U'] = cand[0]
        else:
            rows.remove(r)
            continue
    seen.add((r['P'], r['U']))

# Final CAD（Q 欄）
z = zipfile.ZipFile(SRC)
dr = z.read('xl/drawings/drawing1.xml').decode()
rels = dict(re.findall(r'Id="(rId\d+)"[^>]*Target="\.\./media/([^"]+)"', z.read('xl/drawings/_rels/drawing1.xml.rels').decode()))
CAD = {}
for c, rr, rid in re.findall(r'<xdr:from><xdr:col>(\d+)</xdr:col><xdr:colOff>-?\d+</xdr:colOff><xdr:row>(\d+)</xdr:row>.*?r:embed="(rId\d+)"', dr, re.S):
    if c == '16':
        CAD[int(rr) + 1] = rels[rid]

# ---------- 對照表 ----------
CC_ZH = collections.defaultdict(collections.Counter)
for x in ITEMS:
    CC_ZH[x['cc']][re.sub(r'（.*?）', '', x['color'])] += 1
CC_ZH = {k: v.most_common(1)[0][0] for k, v in CC_ZH.items()}
CC_ZH.update({'GBLK': '亮面黑', 'LBEG': '淺米色', 'OAT0': '燕麥色', 'TEAL': '藍綠', 'DNVY': '深海軍藍', 'VLT0': '紫羅蘭',
              'PPL0': '紫色', 'MNT0': '薄荷綠', 'LBL0': '淺藍', 'CRM0': '奶油白', 'BEIG': '米色', 'CHCO': '炭灰', 'PUPL': '紫色'})
LINES = json.load(open(os.path.join(HERE, 'lines_map.json'), encoding='utf-8'))
MAT = {'KNIT': '針織', 'WOVEN': '梭織', 'HYBRID': '拼接（梭織＋針織）', 'SWEATER': '針織衫紗'}
FILL = {'Duck Down': '鴨絨', 'Goose Down': '鵝絨', 'Synthetic fill': '人造纖維棉'}
GEN = {1: '男', 2: '女', 3: '中性'}
MON = {7: '8月', 8: '9月', 9: '10月', 'O': '11月', 'N': '12月'}  # 系統沿用「韓國月份＋1」＝台灣到貨月
CAT = {'TS': '短袖T恤', 'TL': '長袖T恤', 'PT': '長褲', 'FP': '長褲', 'HP': '短褲', 'PS': 'POLO衫', 'JK': '外套', 'DJ': '羽絨外套',
       'KT': '外套', 'WT': '外套', 'KP': '長褲', 'KL': '內搭褲', 'LD': '羽絨外套', 'HT': '大學T', 'WB': '外套', 'PD': '外套',
       'DV': '背心', 'WP': '長褲', 'HJ': '外套', 'ST': '無袖上衣', 'SK': '裙子', 'HD': '連帽T', 'KH': '短褲', 'BR': '運動內衣'}

# 品名或設計改了的款：中文品名重寫（key＝Final 款號）
ZH_FIX = {
    'SS321UPS87': ('男款梭織機能半拉鍊短袖POLO衫', None),
    'SS322PTS74': ('女款羅紋亨利領短袖T恤', '短袖T恤'),
    'SS321TWT79': ('男款彈性梭織寬版立領運動外套', None),
    'SS321THT99': ('男款寬版半拉鍊長袖上衣', None),
    'SS322PKP93': ('女款刷毛靴型運動長褲', None),
    'SS421UDJN6': ('男款 PERTEX QUANTUM 厚連帽鵝絨外套', None),
    'SS322PTL73': ('女款船型領長袖T恤', None),
    'SS423SKTO3': ('SWISS SKI 雪花羊羔絨立領外套', None),
    'SS322PHJ93': ('女款鴨絨拼接雙向拉鍊運動外套', None),
    'SS321UFP86': ('男款柔軟針織直筒長褲', None),
    'SS323UHJ97': ('輕量針織立領拼接外套', None),
    'SS321UJK90': ('男款輕量鋪棉連帽外套', None),
    'SS421RKPO1': ('男款修身褲口拉鍊長褲', None),
    'SS311RHT93': ('男款 Active Insulation 長袖上衣', None),
    'SS422SDJO2': ('女款中長版中輕量大衣式羽絨外套', None),
    'SS321TPT82': ('男款雙層梭織寬版長褲', '長褲'),
    'SS321TWP79': ('男款彈性梭織寬鬆運動長褲', None),
    'SS322PKP82': ('女款 MICRO MODAL 打褶靴型褲', '長褲'),
    'SS322SPT92': ('女款鋪棉靴型雪褲', '長褲'),
    'SS322SHJ91': ('女款仿麂皮翻領羽絨拼接外套', '羽絨外套'),
}
NEW_OV = {
    'SS322PKP82': 'MICRO MODAL 柔軟布料，打褶線條拉長腿型的靴型褲（原廠新款）',
    'SS322SPT92': '鋪棉保暖的女款靴型長褲，秋冬雪地與日常都能穿（原廠新款）',
    'SS322SHJ91': '仿麂皮翻領搭配羽絨拼接的女款短外套（原廠新款）',
}

OV_FIX = {
    'SS322PTS74': '羅紋針織亨利領短袖T，單穿或疊穿都好搭',
    'SS321UPS87': '半拉鍊領口，挺爽機能梭織布；運動感與質感兼具',
    'SS321TWT79': '高透氣雙層梭織布，立領設計；雙色剪裁',
    'SS321THT99': '半拉鍊立領；親膚面吸濕速乾，羅紋袖口與下襬',
    'SS322PKP93': '靴型褲版型，修飾腿型又好活動',
    'SS322PTL73': '船型領設計，簡約好搭',
    'SS422SDJO2': '填充鴨絨（80:20）；中長版大衣式羽絨，減少副料，極簡有質感',
    'SS421RKPO1': '褲口拉鍊可通風、調整版型；布料改用 26FW SR421RKPO1 同款布',
}
FAB_SUB = {  # (舊字, 新字)
    'SS322PKP93': [('版型：寬褲', '版型：靴型')],
    'SS321TPT82': [('版型：直筒', '版型：寬版')],
    'SS321UFP86': [('材質：紋理彈性梭織貼合布＋刷毛內裡，溫暖舒適', '材質：柔軟刷毛針織（莫代爾），溫暖舒適')],
    'SS421UDJN6': [('鴨絨（80:20）', '鵝絨')],
}

VISUAL = re.compile(r'design|neck|fit change|zipper|pocket|hood|half zip|new style|length|lace|slit|shirring|waistband|hole|lettering|'
                    r'perforation|dot detail|logo|cutout|ventilation|mesh|woven position|placket|graphic|sunrise|back side detail|solid|'
                    r'color block|batek|spirit|string|hook closure', re.I)

def name_cc(code):
    n = CC_ZH.get(code)
    return f'{n}({code})' if n else code

def zh_line(en):
    t = LINES.get(en, en)
    return re.sub(r'\b([A-Z]{3}[A-Z0-9])\b', lambda m: name_cc(m.group(1)) if m.group(1) in CC_ZH else m.group(1), t)

def split_comment(s):
    return [ln.strip().lstrip('-').strip() for ln in re.split(r'\n| / ', s or '') if ln.strip().lstrip('-').strip()]

def pairs_from(lines):
    """從變更說明找 舊色→新色 與『只是色號變更』"""
    out = []
    for ln in lines:
        code_only = 'code change' in ln.lower()
        for a, b in re.findall(r'\b([A-Z]{3}[A-Z0-9])\s*(?:->|>|→)\s*([A-Z]{3}[A-Z0-9])\b', ln.upper()):
            out.append((a.replace('CHCO', 'CHC0'), b, code_only))
        m = re.match(r'(?:Color Code Change\s*:\s*)?([A-Z]{3}[A-Z0-9])\s*>\s*([A-Z]{3}[A-Z0-9])$', ln)
        if m and (m.group(1), m.group(2), True) not in out:
            out.append((m.group(1), m.group(2), True))
    return out

# ---------- 圖 ----------
imgs_src = open(os.path.join(ROOT, 'imgs.js'), encoding='utf-8').read()
new_thumbs = {}
def add_cad(media):
    raw = z.read('xl/media/' + media)
    h = 'f' + hashlib.sha1(raw).hexdigest()[:11]
    if h in new_thumbs:
        return h
    im = Image.open(io.BytesIO(raw))
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[-1]); im = bg
    else:
        im = im.convert('RGB')
    big = im
    if im.width < 1200:  # 原廠表內嵌圖很小，放大到 1200px 寬讓放大檢視不糊
        k = 1200 / im.width
        big = im.resize((1200, round(im.height * k)), Image.LANCZOS)
    big.save(os.path.join(ROOT, 'big', h + '.jpg'), quality=90)
    th = im.copy(); th.thumbnail((300, 300), Image.LANCZOS)
    b = io.BytesIO(); th.save(b, 'JPEG', quality=85)
    new_thumbs[h] = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    return h

# ---------- 套用 ----------
ITEMS0 = json.loads(json.dumps(ITEMS))  # 原始資料（借圖說明、拿掉清單用）
by_style = collections.defaultdict(list)
for x in ITEMS:
    by_style[x['style']].append(x)
groups = collections.OrderedDict()
for r in rows:
    groups.setdefault(r['P'], []).append(r)
# 款號沒變的先處理，舊款被兩個新款號共用時（例：PTL71 續做＋另開 PTS74），舊款資料留給同款號
proc = sorted(groups.items(), key=lambda kv: kv[1][0]['N'] != kv[0])
used_ids = set()

out_app, used_pre, log = [], set(), []
ids = {x['id'] for x in ITEMS}
borrow = {}       # 新 id → 借圖來源 id
cad_styles = []
for F, rs in proc:
    pre = rs[0]['N'] if rs[0]['N'] != 'NEW' else None
    derived = bool(pre) and pre != F and pre in groups  # 舊款號仍續做，這是另開的新款號
    sysit = by_style.get(pre, []) if pre else []
    if pre and sysit:
        used_pre.add(pre)
    sys_cc = {x['cc']: x for x in sysit}
    lines_en = []
    for r in rs:
        for ln in split_comment(r['S']):
            if ln not in lines_en:
                lines_en.append(ln)
    chg = [t for t in (zh_line(l) for l in lines_en) if t]
    pairs = pairs_from(lines_en)
    fin_cc = [r['U'] for r in rs]
    added = [c for c in fin_cc if c not in sys_cc]
    code_only_new = {b for a, b, co in pairs if co and a in sys_cc}
    use_cad = derived or (not sysit) or any(c not in code_only_new for c in added) or any(VISUAL.search(l) for l in lines_en)
    cad = None
    if use_cad and CAD.get(rs[0]['_row']):
        cad = add_cad(CAD[rs[0]['_row']]); cad_styles.append(F)
    tpl = sysit[0] if sysit else None
    for r in rs:
        c = r['U']
        base, how = sys_cc.get(c), 'same'
        if base is not None and (derived or base['id'] in used_ids):
            base, how = dict(base), 'new'
        if not base:
            src = next(((a, co) for a, b, co in pairs if b == c and a in sys_cc), None)
            if src and src[1]:
                base, how = sys_cc[src[0]], 'code'
            elif src:
                base, how = dict(sys_cc[src[0]]), 'swap'
            else:
                base, how = (dict(tpl) if tpl else None), 'new'
        if base is None:  # 原廠新款，系統沒有任何資料
            base = {'sheet': 'WOMENS SNOW' if r['M'] == 'SNOW' and r['E'] == 2 else r['M'], 'no': '', 'theme': 'CORE', 'ko': '',
                    'fab': '', 'tech': '', 'ov': '', 'dt': '', 'series': f"{r['M']}｜27Q3Q4 Convention", 'icon': '', 'note': '',
                    'run': 'W', 'div': 'APP', 'sizes': ['XS', 'S', 'M', 'L', 'XL'], 'doll': ''}
            how = 'brandnew'
            part = 'bottom' if r['L'] == 'BOTTOM' else 'top'
            ref = next((y for y in ITEMS0 if y['sheet'] == base['sheet'] and y['gen'] == GEN.get(int(r['E'])) and y.get('part') == part), None)
            if ref:
                base['sizes'], base['run'] = list(ref['sizes']), ref.get('run', 'W')
        it = base if how in ('same', 'code') else dict(base)
        if how in ('same', 'code'):
            used_ids.add(it['id'])
        if how in ('swap', 'new', 'brandnew'):
            nid = f'{F}-{c}'
            k = 2
            while nid in ids:
                nid = f'{F}-{c}-{k}'; k += 1
            ids.add(nid)
            src_id = base.get('id')
            it['id'] = nid
            it.pop('eb', None)
            if src_id:
                borrow[nid] = src_id
        it.pop('pre', None); it.pop('from', None)
        if derived:
            it['from'] = pre
        elif pre and pre != F:
            it['pre'] = pre
        it['style'], it['cc'], it['sku'] = F, c, F + c
        it['color'] = CC_ZH.get(c, c)
        it['price'] = int(r['AO']) if isinstance(r['AO'], (int, float)) and r['AO'] > 90 else 0
        it['krw'] = int(r['T']) if r['T'] else 0
        it['mon'] = MON.get(r['H'], it.get('mon', ''))
        it['gen'] = GEN.get(int(r['E']), it.get('gen'))
        it['en'] = re.sub(r'^\[Reorder\]\s*', '', str(r['R'])).strip()
        it['reorder'] = 1 if str(r['R']).startswith('[Reorder]') else 0
        it['part'] = 'bottom' if r['L'] == 'BOTTOM' else 'top'
        it['dlv'] = r['AL'].strftime('%Y/%m/%d') if hasattr(r['AL'], 'strftime') else ''
        fab = [l for l in (it.get('fab') or '').split('\n') if l and not l.startswith('布料類型') and not l.startswith('填充') and not l.startswith('中性版型')]
        head_l = [f"布料類型：{MAT.get(r['AK'], r['AK'])}"]
        if r['AM']:
            head_l.append(f"填充：{FILL.get(r['AM'], r['AM'])}")
        if r['AN'] == 'O':
            head_l.append('中性版型：男女都能穿')
        it['fab'] = '\n'.join(head_l + fab)
        it['chg'] = ([f'以 {pre} 為基礎另開的新款號（{pre} 照常下單）'] if derived else []) + chg + ([FIXNOTE[(F, c)]] if (F, c) in FIXNOTE else [])
        if F in ZH_FIX:
            it['zh'] = ZH_FIX[F][0]
            if ZH_FIX[F][1]:
                it['cat'] = ZH_FIX[F][1]
        elif how == 'brandnew' or not it.get('cat'):
            it['cat'] = CAT.get(r['G'], '')
        if F in NEW_OV:
            it['ov'] = NEW_OV[F]; it['dt'] = ''
        if F in OV_FIX:
            it['ov'] = OV_FIX[F]
        for a, b in FAB_SUB.get(F, []):
            it['fab'] = it['fab'].replace(a, b)
        joined = ' '.join(lines_en).lower()
        if 'goose' in joined and ('duck->goose' in joined.replace(' ', '') or 'duck down to goose' in joined or 'duck->goose' in joined):
            for k2 in ('zh', 'ov', 'dt', 'fab'):
                it[k2] = (it.get(k2) or '').replace('鴨絨', '鵝絨')
        if 'to duck down' in joined:
            for k2 in ('zh', 'ov', 'dt', 'fab'):
                it[k2] = (it.get(k2) or '').replace('鵝絨', '鴨絨').replace('90:10', '80:20')
        if cad:
            it['doll'] = cad
            PC.pop(it['id'], None)
        elif how in ('swap', 'new'):
            PC.pop(it['id'], None)
        log.append((F, c, how, it['id']))
        out_app.append(it)

# 原廠表沒有的 APP 款
keep_ids = {x['id'] for x in out_app}
dropped = [x for x in ITEMS if x['div'] == 'APP' and x['id'] not in keep_ids]
non_app = [x for x in ITEMS if x['div'] != 'APP']
for x in non_app:
    if x.get('price') and x.get('krw') and x['price'] == x['krw']:
        x['price'] = 0  # ACC／FTW 台灣定價待定（韓幣留在 krw）

# 依原本分頁順序排：先系統舊順序，新款接在同分頁最後
order = {x['id']: i for i, x in enumerate(ITEMS)}
SHEETS = ['NEO-ARCHIVE', 'TRAINING', 'RUNNING', 'INSPIRED', 'SNOW', 'WOMENS SNOW', 'PREMIUM TECH ESSENTIAL', 'WOMENS', 'ACC 配件', 'FTW RUNNING', 'FTW MOVEWEAR']
def sk(x):
    o = order.get(x['id'])
    if o is None:
        # 跟同款其他色放一起
        sib = [order[y['id']] for y in out_app if y['style'] == x['style'] and y['id'] in order] or \
              [order[y['id']] for y in ITEMS0 if y['style'] == (x.get('from') or x.get('pre')) and y['id'] in order]
        o = (min(sib) + 0.5) if sib else 10 ** 6
    return (SHEETS.index(x['sheet']) if x['sheet'] in SHEETS else 99, o)
final = sorted(out_app, key=sk) + non_app
# 同款放一起（依款第一次出現的位置）
first = {}
for i, x in enumerate(final):
    first.setdefault(x['style'], i)
pos = {id(x): i for i, x in enumerate(final)}
final.sort(key=lambda x: (first[x['style']], pos[id(x)]))

open(os.path.join(ROOT, 'data.js'), 'w', encoding='utf-8').write(head + json.dumps(final, ensure_ascii=False) + tail)
open(os.path.join(ROOT, 'pc.js'), 'w', encoding='utf-8').write(pc_src[:pc_i] + json.dumps(PC, ensure_ascii=False) + pc_src[pc_j:])
if new_thumbs:
    k = imgs_src.rindex('}')
    add = ''.join(f',"{h}":"{d}"' for h, d in new_thumbs.items())
    open(os.path.join(ROOT, 'imgs.js'), 'w', encoding='utf-8').write(imgs_src[:k] + add + imgs_src[k:])
# 新 id 借同款舊色的實拍（rp.js DSTC_RPB）
rp_src = open(os.path.join(ROOT, 'rp.js'), encoding='utf-8').read()
def js_obj(var):
    i = rp_src.index(var + '=') + len(var) + 1
    dec = json.JSONDecoder(); obj, end = dec.raw_decode(rp_src, i)
    return obj, i, end
RPI = js_obj('window.DSTC_RPI')[0]
RPB, b0, b1 = js_obj('window.DSTC_RPB')
BYID = {x['id']: x for x in ITEMS0}
FIN = {x['id']: x for x in final}
nb = 0
for nid, sid in borrow.items():
    src = sid if RPI.get(sid) else (RPB.get(sid) or [None])[0]
    if not src or not RPI.get(src):
        continue
    a, s0 = FIN[nid], BYID.get(src) or FIN.get(src)
    RPB[nid] = [src, f"實際商品為 {a['color']}({a['cc']})，實體圖為同款 {s0['color']}({s0['cc']}) 款式供參考，顏色不同"]
    nb += 1
rp_src = rp_src[:b0] + json.dumps(RPB, ensure_ascii=False) + rp_src[b1:]
open(os.path.join(ROOT, 'rp.js'), 'w', encoding='utf-8').write(rp_src)
print('新增借圖', nb)
json.dump({'borrow': borrow}, open(os.path.join(HERE, 'borrow_1208.json'), 'w'), ensure_ascii=False, indent=1)
dropped = [x for x in ITEMS0 if x['id'] in {d['id'] for d in dropped}]
json.dump([{'id': x['id'], 'style': x['style'], 'sheet': x['sheet'], 'zh': x['zh'], 'cc': x['cc']} for x in dropped],
          open(os.path.join(HERE, 'dropped_1208.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(log, open(os.path.join(HERE, 'apply_log_1208.json'), 'w'), ensure_ascii=False, indent=0)
c = collections.Counter(h for _, _, h, _ in log)
print('APP 款色', len(out_app), '款', len(groups), dict(c))
print('拿掉 APP 款色', len(dropped), '款', len({x['style'] for x in dropped}))
print('Final CAD 款', len(cad_styles), '新圖', len(new_thumbs))
print('總款色', len(final))
