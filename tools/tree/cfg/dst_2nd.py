# DSTC Main Order 拆兩次收單（2026-12-10）：2nd 樹狀圖＝cfg/dst.py 只留 batch='2nd' 的款
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dst.py'), encoding='utf-8').read())
KEY='dst-27fw-2nd'
def keep(x): return x.get('batch')=='2nd'
TITLE='DESCENTE 27FW 2nd Order 系列樹狀圖'; H1='27FW（27Q3Q4）2nd Order 系列樹狀圖'
LINK='https://marcwang13.github.io/dst-27fw-main-order/'+('2nd/' if '2nd'=='2nd' else '')
PDF='DESCENTE_27FW_2nd_系列樹狀圖.pdf'; ROOTSUB='27Q3Q4 正式訂貨 2nd Order'
