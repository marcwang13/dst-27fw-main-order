# DSTC Main Order 拆兩次收單（2026-12-10）：1st 樹狀圖＝cfg/dst.py 只留 batch='1st' 的款
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dst.py'), encoding='utf-8').read())
KEY='dst-27fw-1st'
def keep(x): return x.get('batch')=='1st'
TITLE='DESCENTE 27FW 1st Order 系列樹狀圖'; H1='27FW（27Q3Q4）1st Order 系列樹狀圖'
LINK='https://marcwang13.github.io/dst-27fw-main-order/'+('2nd/' if '1st'=='2nd' else '')
PDF='DESCENTE_27FW_1st_系列樹狀圖.pdf'; ROOTSUB='27Q3Q4 正式訂貨 1st Order'
BOOKS=[b for b in BOOKS if b['mc']=='APP']  # 1st 只有服裝
