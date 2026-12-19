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
