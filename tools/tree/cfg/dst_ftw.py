# DSTC FTW 鞋類 Main Order（2026-12-19 從 2nd 拆出）：樹狀圖＝cfg/dst.py 只留 batch='FTW' 的款
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dst.py'), encoding='utf-8').read())
KEY='dst-27fw-ftw'
def keep(x): return x.get('batch')=='FTW'
TITLE='DESCENTE 27FW FTW 鞋類 Order 系列樹狀圖'; H1='27FW（27Q3Q4）FTW 鞋類 Order 系列樹狀圖'
LINK='https://marcwang13.github.io/dst-27fw-main-order/ftw/'
PDF='DESCENTE_27FW_FTW_系列樹狀圖.pdf'; ROOTSUB='27Q3Q4 正式訂貨 FTW 鞋類 Order'
# 鞋類站只有鞋款：只留鞋款大類（服裝、配件不顯示空卡）
BOOKS=[b for b in BOOKS if b['k']=='ftw']
for _b in BOOKS: _b['span']=1
# 2026-12-20 主打星號（跟 ftw/config.js 的 STARS 同步）；START＝下方「開始下單」列，按了記 localStorage dstcf-treeSeen，下單站就不再先導來這裡
STARS={
 'SS313RRN73':dict(k='brand',t='AW27 主力款，建議每間專賣店都要有'),
 'SS313RRN76':dict(k='brand',t='AW27 主力款，建議每間專賣店都要有'),
 'SS313RRN71':dict(k='brand',t='品牌本季重點 Delta Pro 系列'),
 'SS313RRN72':dict(k='brand',t='品牌本季重點 Delta Pro 系列'),
 'SS313LCR71':dict(k='brand',t='休閒鞋本季主打款'),
 'SS323LSD73':dict(k='sales',t='前代 TEMPER SLIDE 是去年賣第 5 名的鞋款，店裡已賣完'),
 'SS323LSD71':dict(k='sales',t='同款延續，拖鞋好入手、好加購'),
 'SS323LSD72':dict(k='sales',t='前代 ICING NAS 是去年賣最多的拖鞋'),
 'SS313RRN85':dict(k='sales',t='前代 RUN STEP 去年在店裡賣完'),
 'SS313RRN77':dict(k='sales',t='這系列唯一的穩定支撐款，緩震、穩定兩種客人都顧到'),
 'SS313RRN82':dict(k='sales',t='好穿好脫的免手穿設計，通勤、久站的客人最好推'),
 'SS323LSN71':dict(k='sales',t='CHRON 系列最好入手的一款，搭 CHRON RACER 陳列'),
 'SS323LCR75':dict(k='sales',t='厚底復古跑鞋是這系列去年最好賣的路線'),
 'SS323LSN73':dict(k='sales',t='同款延續，去年賣第 3 名的鞋款'),
 'SS323LCR78':dict(k='sales',t='同款延續，前代 FUTECT V2 店裡幾乎賣完'),
}
STAR_NOTE='★ 品牌主打：DESCENTE 品牌建議的本季重點款；☆ 銷售推薦：依專賣店過往銷售挑出的好賣款。'
START=dict(t='先看完本季鞋款輪廓，再開始下單',btn='開始下單',href='../',key='dstcf-treeSeen')
