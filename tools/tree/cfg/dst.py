REPO='/home/claude/dst-27fw-main-order'; KEY='dst-27fw'
SALES_BRAND='DESCENTE'
SALES_CHAINS=('直營','動力','雷根')
def SALES_LINE(mc,cd):
    L=cd[5:6] if len(cd)>5 else ''
    if mc=='APP': return {'T':'TRAINING','G':'TRAINING','R':'RUNNING','I':'INSPIRED','S':'SNOW','U':'PREMIUM TECH ESSENTIAL','P':'WOMENS'}.get(L,'其他（過季服裝）')
    if mc=='FTW': return {'R':'FTW RUNNING','L':'FTW MOVEWEAR','H':'FTW MOVEWEAR'}.get(L,'其他（過季鞋款）')
    if mc=='ACC': return '配件'
TITLE='DESCENTE 27FW 系列樹狀圖'; WM='DESCENTE'; H1='27FW（27Q3Q4）系列樹狀圖'
LINK='https://marcwang13.github.io/dst-27fw-main-order/'; PDF='DESCENTE_27FW_系列樹狀圖.pdf'
ROOT='DESCENTE 27FW'; ROOTSUB='27Q3Q4 正式訂貨'; COLS=4
FOOT='資料來源：DESCENTE 27FW 正式訂貨系統（27Q3Q4 Convention Sheet、H2-27 Catalogue），2026/12 版。建議售價＝台灣建議售價（NTD）。角色標籤依韓國主力款標記、款色數與新款／改款判斷，為艾盟仕內部整理，供選貨參考。'
def series(x):
    if x['sheet']=='ACC 配件':
        m={'PREMIUM TECH ESSENTIAL':'PTE 配件','WOMENS':'WOMENS 配件','RUNNING':'RUNNING 配件','TRAINING':'TRAINING 配件','INSPIRED (WELSH)':'WELSH 配件','SNOW (SWISS SKI)':'SWISS SKI 配件',"W's SNOW":"W's SNOW 配件",'SNOW (PERTEX)':'PERTEX 配件'}
        return m[x['theme']]
    if x['sheet']=='TRAINING' and not x['theme']: return 'TRAINING 主線'
    if x['sheet']=='WOMENS SNOW' and x['theme']=='CORE': return 'WOMENS SNOW CORE'
    if x['sheet'].startswith('FTW'): return {'ELITE':'ELITE（DELTA）','PERFORMER':'PERFORMER（ENERZITE）'}.get(x['theme'],x['theme'])
    return x['theme']
def intro(name,v):
    for x in v:
        t=x.get('tech') or ''
        if '：' in t: return t.split('：',1)[1]
    return v[0].get('ov','')
def M(s): return lambda x:x['sheet']==s
BOOKS=[
 dict(k='app',t='服裝',sub='Apparel',season='27Q3＋27Q4',col='#0a3f94',span=1,mc='APP',lines=[
   dict(name='TRAINING',match=M('TRAINING'),t='訓練系列：涼感、F-360 人體工學版型到寬版 GIANT，Q3 透氣速乾、Q4 加入防風保暖。'),
   dict(name='RUNNING',match=M('RUNNING'),t='跑步系列：頂規 DELTA PRO、通風 HYPER-ENGINEERED、日常 DAILY RUN 到冬季 DAWN CHASER。'),
   dict(name='INSPIRED',match=M('INSPIRED'),t='威爾斯鐵人三項隊圖案的夏轉秋涼感系列。'),
   dict(name='PREMIUM TECH ESSENTIAL',match=M('PREMIUM TECH ESSENTIAL'),t='都會機能與日常系列：招牌 TOUGH 布、D-ESSENTIAL 日常套裝、D-TECH 通勤機能。'),
   dict(name='SNOW',snote='含 WOMENS SNOW',match=M('SNOW'),t='瑞士國家滑雪隊靈感的 SWISS SKI、超輕羽絨 DE:LIGHT 與 Polartec 中層。'),
   dict(name='WOMENS SNOW',sl='SNOW',snote='與 SNOW 合計',match=M('WOMENS SNOW'),t='女款冬季：去掉臃腫感的 NEW CONTOUR 羽絨。'),
   dict(name='WOMENS',match=M('WOMENS'),t='女款運動：GYM FIT 訓練、ALL DAY FIT 運動休閒、RUN FIT 跑步。'),
 ]),
 dict(k='acc',t='配件',sub='ACC',season='27Q3＋27Q4',col='#6b7f5a',mc='ACC',lines=[
   dict(name='配件',match=M('ACC 配件'),t='帽款、包款、跑步與保暖配件，跟著服裝系列分組；大部分是新款或改款。'),
 ]),
 dict(k='ftw',t='鞋款',sub='Footwear',season='27Q3＋27Q4',col='#8a5a2b',mc='FTW',lines=[
   dict(name='FTW RUNNING',match=M('FTW RUNNING'),t='跑鞋：競速 DELTA、日常 ENERZITE、好穿脫 EASY、越野 TRAIL。'),
   dict(name='FTW MOVEWEAR',match=M('FTW MOVEWEAR'),t='生活鞋：CHRON 復刻、復古跑鞋、球場鞋、機能休閒鞋與聯名。'),
 ]),
]
MAP=dict(t='服裝系列定位圖',d='橫軸是使用情境（日常 → 專業運動），縱軸是產品層級（依機能、材質與系列角色判斷）。圓點大小＝款色數，顏色＝角色。',
 xl=[['日常休閒',0.6],['都會通勤',2.6],['訓練',4.8],['跑步',7],['雪地',9.5]],yl=['基本','日常','主力','進階','頂規'])
P={
'COOLING':dict(role='長銷基本',map=1,ctx=4.6,tier=1,pos='夏季訓練涼感款，男款為主，韓國全列主力款。'),
'F-360':dict(role='主力',map=1,ctx=5.2,tier=2.3,pos='人體工學版型＋透氣系統的訓練主力，健身房與團課客群。'),
'SORONA':dict(role='補充款',map=1,ctx=4.2,tier=1.2,pos='輕度訓練到日常都能穿的彈性款，補男款基本盤。'),
'TRAINING 主線':dict(role='主力',map=1,ctx=4.9,tier=2,pos='訓練線款數最多，外套、長褲、羽絨都有，Q4 換季走量主力。'),
'GIANT':dict(role='潮流話題',map=1,ctx=3.6,tier=1.6,pos='寬版輪廓，給年輕、偏街頭穿搭的客人。'),
'DELTA PRO':dict(role='高單形象',map=1,ctx=7.6,tier=4,pos='跑步最高階競速線，形象陳列與重度跑者。'),
'HYPER-ENGINEERED RUN':dict(role='專業機能',map=1,ctx=7.2,tier=3,pos='分區通風的認真跑者系列，跑步專門店重點。'),
'DAILY RUN':dict(role='主力',map=1,ctx=6.6,tier=1.8,pos='日常跑步基本款，款色多、好搭，跑步線走量主力。'),
'DAWN CHASER V2':dict(role='專業機能',map=1,ctx=7.4,tier=3.2,pos='冬季、清晨訓練的保暖疊穿跑步系列。'),
'WELSH TRIATHLON':dict(role='新品',map=1,ctx=5.8,tier=2,pos='首度推出的威爾斯鐵人三項隊圖案，夏轉秋話題款。'),
'SWISS SKI':dict(role='主力',map=1,ctx=9.2,tier=2.6,pos='瑞士滑雪隊靈感的冬季主力，款數最多，品牌形象核心。'),
'DE:LIGHT':dict(role='高單形象',map=1,ctx=9.6,tier=3.6,pos='超輕量羽絨，冬季高單與形象陳列。'),
'POLARTEC POWER DRY':dict(role='試單觀察',map=1,ctx=8.6,tier=2.6,pos='可單穿可當中層的網眼刷毛，韓國未列主力，建議少量試單。'),
'SKI ESSENTIAL':dict(role='長銷基本',map=1,ctx=10,tier=2,pos='滑雪場景基本款長褲與外套。'),
'POLARTEC MICRO FLEECE':dict(role='長銷基本',map=1,ctx=8.4,tier=1.6,pos='微刷毛中層，秋冬好搭的基本款。'),
'NEW CONTOUR':dict(role='主力',map=1,ctx=2.4,tier=2.8,pos='女款冬季羽絨主力，重視造型的女性客群。'),
'WOMENS SNOW CORE':dict(role='補充款',map=1,ctx=2,tier=1.4,pos='女款鋪棉保暖基本款，補足下身。',intro='鋪棉保暖的女款羽絨與靴型長褲，秋冬雪地與日常都能穿（原廠新款）。'),
'TOUGH':dict(role='長銷基本',map=1,ctx=1.6,tier=1,pos='招牌 TOUGH 布長銷款，這季升級圖案並新增 TOUGH SHIELD。'),
'D-ESSENTIAL':dict(role='主力',map=1,ctx=1,tier=1.8,pos='日常套裝主力，Supima 棉毛圈與機能刷毛，男女都能賣。'),
'D-TECH':dict(role='主力',map=1,ctx=2.9,tier=3,pos='都會機能套裝與通勤羽絨，款數最多的服裝系列。'),
'GYM FIT':dict(role='補充款',map=1,ctx=5,tier=2.6,pos='女款貼身訓練，內搭褲、運動內衣，HYROX 客群。'),
'ALL DAY FIT':dict(role='主力',map=1,ctx=2.2,tier=1.9,pos='女款運動休閒主力，款數最多，運動與日常兩用。'),
'RUN FIT':dict(role='專業機能',map=1,ctx=6.4,tier=2.4,pos='中階女跑者的跑步系列。'),
'PTE 配件':dict(role='主力',pos='配件款數最多：可收納包、工裝包、通勤後背包、分季帽款與毛帽。',tag2='新款＋改款'),
'WOMENS 配件':dict(role='新品',pos='女款兩用包為主，大部分是新款。'),
'RUNNING 配件':dict(role='專業機能',pos='跑步包、跑帽、袖套小腿套，可跟跑步服成套。'),
'TRAINING 配件':dict(role='加購小物',pos='健身包與五片帽，訓練服的連帶加購。'),
'WELSH 配件':dict(role='加購小物',pos='威爾斯隊伍圖案帽款與頭巾，配合服裝系列。'),
'SWISS SKI 配件':dict(role='長銷基本',pos='SWISS SKI 帽款、毛帽與單肩包，全部是改款延續。'),
"W's SNOW 配件":dict(role='新品',pos='女款冬季毛帽、保暖配件與包款，多為新款。'),
'PERTEX 配件':dict(role='補充款',pos='PERTEX 鋪棉飛行帽、手套等防寒配件。'),
'ELITE（DELTA）':dict(role='高單形象',pos='競速跑鞋，給追求成績的跑者，跑鞋線形象款。'),
'PERFORMER（ENERZITE）':dict(role='主力',pos='把競速中底帶進日常跑鞋，跑鞋線主力。'),
'EASY':dict(role='入門走量',pos='好穿脫、緩震舒適的日常跑鞋，選擇多。'),
'TRAIL':dict(role='專業機能',pos='越野跑鞋，從短距離到超馬。'),
'SNEAKERS':dict(role='長銷基本',pos='日常球場鞋與寬楦免手穿款。'),
'SEASONAL':dict(role='補充款',pos='瑪莉珍、拖鞋與冬季鋪棉靴，季節性商品。'),
'CHRON':dict(role='主力',pos='經典檔案復刻跑鞋，生活鞋主力，這季加寬楦與真皮版。'),
'COLLABO':dict(role='聯名',pos='HATCHINGROOM 聯名限量鞋，話題款。'),
'UTILITY':dict(role='補充款',pos='免手穿、BOA 旋鈕的機能休閒鞋。'),
'CLASSIC RUNNING':dict(role='主力',pos='復古跑鞋款色最多，生活鞋走量主力。'),
}
SHORT={'HYPER-ENGINEERED RUN':'Hyper-Engineered Run','DAWN CHASER V2':'Dawn Chaser V2','WELSH TRIATHLON':'Welsh Triathlon','SWISS SKI':'Swiss Ski','POLARTEC POWER DRY':'Polartec Power Dry','SKI ESSENTIAL':'Ski Essential','POLARTEC MICRO FLEECE':'Polartec Micro Fleece','NEW CONTOUR':'New Contour','WOMENS SNOW CORE':'女款雪地 Core','TRAINING 主線':'Training 主線','DAILY RUN':'Daily Run','GYM FIT':'Gym Fit','ALL DAY FIT':'All Day Fit','RUN FIT':'Run Fit','COOLING':'Cooling','SORONA':'Sorona','GIANT':'Giant','TOUGH':'Tough','DELTA PRO':'Delta Pro'}
