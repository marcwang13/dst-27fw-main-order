# -*- coding: utf-8 -*-
"""FTW 1217：新款色補款式圖與實體圖（在 apply_ftw_1217.py 之後跑；重跑安全）。
- 款式圖：同款多色 CAD 加 pc.js 裁切框（新色借同一張 CAD 裁出該色）；TERRAIN-D BOA 用原廠 1217 訂單表內嵌 CAD（src_img/CAD_*.jpg）
- 實體圖：延續款（原廠表 C/O）用韓國官網現行款商品照（src_img/SS123*.jpg，來源 dk-on.com 商品頁），寫進 rp.js（DSTC_RP／DSTC_RPI），說明註明現行款號
  已拿款式圖逐張目視比對（鞋型、鞋底、logo、配色）
"""
import os, json, io, base64, hashlib
from PIL import Image, ImageOps, ImageChops
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'src_img')

def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, s): open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(s)
def jsobj(s, var):
    i = s.index(var + '=') + len(var) + 1
    o, e = json.JSONDecoder().raw_decode(s[i:]); return i, i + e, o

# ---- 裁切框（x0,y0,x1,y1，0–1） ----
PCADD = {
    'SS323LCR79-TBLK': ('57dfc4934412', [0.26, 0.0, 0.70, 0.48]),
    'SS323LCR79-WHT0': ('57dfc4934412', [0.0, 0.52, 0.45, 1.0]),
    'SS323LCR79-CRM0': ('57dfc4934412', [0.57, 0.52, 1.0, 1.0]),
    'SS323LSN73-WHBK': ('45377e105622', [0.29, 0.0, 0.75, 0.42]),
    'SS323LSN73-NVWH': ('45377e105622', [0.0, 0.55, 0.45, 1.0]),
    'SS323LSN73-PCWH': ('45377e105622', [0.54, 0.55, 1.0, 1.0]),
    'SS423LBTO1-BLK0': ('c03eaf1f8176', [0.30, 0.0, 0.73, 0.48]),
    'SS423LBTO1-LGRY': ('c03eaf1f8176', [0.0, 0.50, 0.43, 1.0]),
    'SS423LBTO1-DGRY': ('c03eaf1f8176', [0.58, 0.50, 1.0, 1.0]),
}
NEWCAD = {'SS323LCR85-BEG0': 'CAD_SS323LCR85_BEG0.jpg', 'SS323LCR85-TUP0': 'CAD_SS323LCR85_TUP0.jpg'}
OFFICIAL = {   # 款色 id → (檔名, 韓國現行款號)
    'SS323LCR79-TBLK': ('SS123LCR12_TBLK_N01.jpg', 'SS123LCR12'), 'SS323LCR79-WHT0': ('SS123LCR12_WHT0_N01.jpg', 'SS123LCR12'),
    'SS323LSN73-WHBK': ('SS123LSN13_WHBK_N01.jpg', 'SS123LSN13'), 'SS323LSN73-NVWH': ('SS123LSN13_NVWH_N01.jpg', 'SS123LSN13'),
    'SS323LSN74': ('SS123LSN16_SND0_N01.jpg', 'SS123LSN16'), 'SS323LSN75': ('SS123LSN15_BKBE_N01.jpg', 'SS123LSN15'),
    'SS323RRN81-BLK0': ('SS123RRN11_BLK0_N01.jpg', 'SS123RRN11'), 'SS323RRN81-BEG0': ('SS123RRN11_BEG0_N01.jpg', 'SS123RRN11'),
}

def trim(im, pad=24):
    bg = Image.new('RGB', im.size, (255, 255, 255))
    box = ImageChops.difference(im, bg).convert('L').point(lambda v: 255 if v > 18 else 0).getbbox()
    if not box: return im
    x0, y0, x1, y1 = box
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))

s = rd('data.js'); i = s.index('['); j = s.rindex(']') + 1; ITEMS = json.loads(s[i:j]); BY = {x['id']: x for x in ITEMS}
pc = rd('pc.js'); a, b, PC = jsobj(pc, 'window.DSTC_PC')
imgs = rd('imgs.js'); _, _, IMG = jsobj(imgs, 'window.SDR_IMG')
add_thumbs = {}
for iid, (h, box) in PCADD.items():
    if iid in BY:
        BY[iid]['doll'] = h; PC[iid] = box
for iid, fn in NEWCAD.items():
    im = trim(Image.open(os.path.join(SRC, fn)).convert('RGB'), 8)
    raw = open(os.path.join(SRC, fn), 'rb').read(); h = 'f' + hashlib.sha1(raw).hexdigest()[:11]
    big = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS) if im.width < 1200 else im
    big.save(os.path.join(ROOT, 'big', h + '.jpg'), quality=90)
    th = im.copy(); th.thumbnail((300, 300), Image.LANCZOS); bb = io.BytesIO(); th.save(bb, 'JPEG', quality=85)
    if h not in IMG: add_thumbs[h] = 'data:image/jpeg;base64,' + base64.b64encode(bb.getvalue()).decode()
    if iid in BY: BY[iid]['doll'] = h; PC.pop(iid, None)
rp = rd('rp.js')
_, _, RP = jsobj(rp, 'window.DSTC_RP'); _, _, RPI = jsobj(rp, 'window.DSTC_RPI')
for iid, (fn, code) in OFFICIAL.items():
    if iid not in BY: continue
    key = 'rp_dk_' + os.path.splitext(fn)[0].lower()
    im = trim(Image.open(os.path.join(SRC, fn)).convert('RGB'))
    im.save(os.path.join(ROOT, 'big', key + '.jpg'), quality=90)
    RP[key] = [im.width, im.height]
    RPI[iid] = [[key, f'韓國官網商品照（現行款號 {code}，同款同色）']]
s = s[:i] + json.dumps(ITEMS, ensure_ascii=False) + s[j:]; wr('data.js', s)
wr('pc.js', pc[:a] + json.dumps(PC, ensure_ascii=False) + pc[b:])
if add_thumbs:
    k = imgs.rindex('}'); wr('imgs.js', imgs[:k] + ''.join(f',"{h}":"{d}"' for h, d in add_thumbs.items()) + imgs[k:])
def setobj(src, var, o):
    x, y, _ = jsobj(src, var); return src[:x] + json.dumps(o, ensure_ascii=False) + src[y:]
rp = setobj(rp, 'window.DSTC_RP', RP); rp = setobj(rp, 'window.DSTC_RPI', RPI); wr('rp.js', rp)
print('款式圖', len(PCADD) + len(NEWCAD), '／官網實體圖', len(OFFICIAL), '／新縮圖', len(add_thumbs))
