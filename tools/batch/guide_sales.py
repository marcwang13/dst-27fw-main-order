# 下單指南第三段用的鞋類銷售統計：python3 tools/batch/guide_sales.py tools/batch/guide_sales.json
# 資料：WHL 系統 直營（internal/data/direct_chain_*）＋經銷專賣店 雷根、動力（dealer/data/chain_*）POS 銷售與庫存，DESCENTE 鞋類 2025/12–2026/11。
# 正價售出＝成交價 ≥ 原價 9 折；賣出率＝期間賣出 ÷（賣出＋目前庫存）。
import json,collections,re,sys
W='/home/claude/emers-whl-system/'
SRC={'直營':('internal/data/direct_chain_sales.json','internal/data/direct_chain_stock.json'),'雷根':('dealer/data/chain_leigen_sales.json','dealer/data/chain_leigen_stock.json'),'動力':('dealer/data/chain_dongli_sales.json','dealer/data/chain_dongli_stock.json')}
CLS={'衣':'APP','配':'ACC','鞋':'FTW'}
M=[('ELITE',r'DELTA'),('PERFORMER',r'ENERZITE'),('EASY',r'RUN STEP|GLIDE|ALPHA|EZ-'),('TRAIL',r'SOMMET|SOREVO|GEKSEN|TRAIL|ULTRARIDGE'),('CHRON',r'CHRON'),('CLASSIC RUNNING',r'DMARATHON|RITMO|URBAN|FLO-GEN|MONO|FLOWEL|RETRO|HYBRID'),('SNEAKERS',r'EDGE|DRIBBLE|D\.WIDE|COURT'),('UTILITY',r'FUTECT|CREPE|PRIME|TERRAIN|STOPPER|UTILITY'),('SEASONAL',r'ICING|TEMPER|DUOREST|SLIDE|MULE|BOOT|ARCTIC|PUFF')]
CODE={'LCR':'CLASSIC RUNNING','LSN':'SNEAKERS','LSD':'SEASONAL','LBT':'SEASONAL','LND':'SEASONAL'}
def series(i,code):
    n=((i.get('z') or '')+' '+(i.get('en') or '')).upper()
    for s,p in M:
        if re.search(p,n): return s
    c=(i.get('style') or code or '')
    seg=c[5:8] if len(c)>=8 else ''
    if seg in CODE: return CODE[seg]
    if seg=='RRN' or i.get('t') in ('慢跑鞋','運動鞋/跑鞋','訓練鞋'): return '跑鞋（其他）'
    if seg=='TRN': return '跑鞋（其他）'
    return '休閒鞋（其他）'
def fam(i):
    n=(i.get('en') or re.sub(r'[\u4e00-\u9fff（）()]+',' ',i.get('z') or '')).upper()
    n=re.sub(r'\s*-\d+$','',n).strip()
    return n or (i.get('style') or '')[:10]
def normsz(s):
    try:
        v=float(str(s).strip()); v=v/10 if v>100 else v
        return v if 20<=v<=31 else None
    except: return None
d0,d1='2025-12-01','2026-11-30'
S=collections.defaultdict(lambda:collections.Counter())  # series -> q,a,o,full,stk
F=collections.defaultdict(lambda:collections.Counter()); Fs={}; Fst=collections.defaultdict(set)
mon=collections.Counter(); szM=collections.Counter(); szW=collections.Counter(); szU=collections.Counter(); band=collections.Counter(); bandq=collections.Counter(); col=collections.Counter()
stores=set(); sold_styles=set(); stock_by_style=collections.Counter(); tot=collections.Counter()
style_series={}; style_fam={}
for ch,(fs,fk) in SRC.items():
    d=json.load(open(W+fs)); it=d['items']
    for r in d['rows']:
        if not(d0<=r[1]<=d1): continue
        i=it.get(r[2])
        if not i or i.get('b')!='DESCENTE' or (i.get('mc') or CLS.get(i.get('cls')))!='FTW': continue
        q=r[4] or 0; a=r[5] or 0; o=(r[6] if len(r)>6 else a) or 0
        s=series(i,r[2]); f=fam(i); st=(i.get('style') or r[2])[:10]
        style_series[st]=s; style_fam[st]=f
        full=q>0 and o>0 and a>=o*0.9-0.5
        for C in (S[s],F[f],tot):
            C['q']+=q; C['a']+=a; C['o']+=o; C['fq']+=q if full else 0
        Fs[f]=s; Fst[f].add(st); sold_styles.add(st); stores.add(ch+r[0]); mon[r[1][:7]]+=q
        v=normsz(r[3])
        if v:
            g=i.get('gx') or ''
            (szW if '女' in g else szM if '男' in g else szU)[v]+=q
        up=o/q if q else 0
        b='~2,999' if up<3000 else '3,000–4,499' if up<4500 else '4,500–5,999' if up<6000 else '6,000–7,999' if up<8000 else '8,000+'
        band[b]+=a; bandq[b]+=q
        col[(i.get('color') or '')[:4]]+=q
    K=json.load(open(W+fk)); ki=K['items']
    for r in K['rows']:
        i=ki.get(r[1]) or {}
        if i.get('b')!='DESCENTE' or (i.get('mc') or CLS.get(i.get('cls')))!='FTW': continue
        st=(i.get('style') or r[1])[:10]
        if r[3]>0: stock_by_style[st]+=r[3]
# sell-through per series/family for styles sold in period
for st in sold_styles:
    S[style_series[st]]['stk']+=stock_by_style[st]; F[style_fam[st]]['stk']+=stock_by_style[st]; tot['stk']+=stock_by_style[st]
def row(C): 
    q=C['q']; return dict(q=int(q),share=round(q/tot['q']*100,1),amt=round(C['a']),fp=round(C['fq']/q*100) if q else None,disc=round(C['a']/C['o']*100) if C['o'] else None,st=round(q/(q+C['stk'])*100) if q+C['stk']>0 else None)
out=dict(total=row(tot)|{'stores':len(stores),'stores_by':{c:len({s for s in stores if s.startswith(c)}) for c in SRC}},series={k:row(v) for k,v in S.items()},
 fams=sorted([dict(name=k,series=Fs[k],**row(v)) for k,v in F.items() if v['q']>=40],key=lambda x:-x['q']),
 month=sorted([[k,int(v)] for k,v in mon.items()]),
 size={'M':sorted([[k,int(v)] for k,v in szM.items()]),'W':sorted([[k,int(v)] for k,v in szW.items()]),'U':sorted([[k,int(v)] for k,v in szU.items()])},
 band=[[k,round(band[k]/tot['a']*100),int(bandq[k])] for k in ['~2,999','3,000–4,499','4,500–5,999','6,000–7,999','8,000+']],
 color=[[k,int(v)] for k,v in col.most_common(10)])
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
print(json.dumps(out['total'],ensure_ascii=False)); 
for k,v in sorted(out['series'].items(),key=lambda x:-x[1]['q']): print(k,v)
for f in out['fams'][:25]: print(f)
print(out['band']); print({k:sum(x[1] for x in v) for k,v in out['size'].items()}); print(out['color'])
