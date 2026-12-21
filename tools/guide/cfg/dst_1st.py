# DESCENTE 27FW 服裝 Main Order 1st 下單指南（2026-12-21）
# ★ 品牌主打：品牌 27Q3Q4 Convention 各系列「主打／重點搭配」（story.js、樹狀圖系列介紹）；台灣主打款品牌還沒給，給了再換。
# ☆ 銷售推薦：專賣店（直營＋雷根＋動力）DESCENTE 服裝 2025/12–2026/11，只寫佔比與名次。
ROOT_REL = '../../..'
TREE = 'tree'
OUT = 'guide/index.html'
TITLE = 'DESCENTE 27FW 服裝下單指南（1st）'
WM = 'DESCENTE'
H1 = '27FW 服裝下單指南'
SUB = '27Q3Q4 APP Main Order 1st'
DEADLINE = '2026/12/17（四）'
ACC = '#1d3f6e'
G1, G2 = '★ 品牌主打', '☆ 銷售推薦'
L1 = '品牌本季各系列的主打款'
L2 = '依專賣店過往銷售挑出的好賣款'
WHY = dict(short='運動消費還在長', h2='為什麼值得下：運動的人變多，運動服飾是最大的一塊',
  stats=[dict(n='1,190', unit='億元', l='2025 年台灣運動經濟規模，運動用品與服飾佔 57.4%，是最大的一塊', src='未來流通研究所〈台灣運動經濟關鍵數據〉（2026/6/22）', url='https://www.mirai.com.tw/key-statistics-and-trends-in-taiwans-sports-economy-diagram/'),
         dict(n='35.6', unit='%', l='2025 年台灣規律運動人口比例，2014 年有調查以來最高', src='運動部〈114 年運動現況調查〉（中央社 2025/12/22）', url='https://www.fountmedia.io/article/336379'),
         dict(n='3.3', unit='%', l='2024–2029 年全球運動服飾預估年成長率', src='GlobalData《2029 全球運動服飾市場展望》（紡織資訊）', url='https://www.textilesinfo.tw/mod/news/index.php?REQUEST_ID=75d9f35204bd83598ebc3de0e835f5a50005113513f008e31d57a151b374189a')],
  concl='運動的人一年比一年多，買運動服飾的錢也最多。這季 DESCENTE 從夏末涼感訓練一路接到冬天輕量羽絨，Q3、Q4 都有主力可以賣。')
OURS = dict(short='去年 4 個重點', h2='專賣店賣得好的是什麼', lead='DESCENTE 服裝在專賣店的銷售，2025/12–2026/11。挑出會影響這次下單的 4 點。',
  pts=[('28%', 'PREMIUM TECH ESSENTIAL 是服裝第一大產品線，TOUGH 系列一個系列就佔服裝銷量 14%。', 'TOUGH、D-ESSENTIAL、D-TECH 要下足。'),
       ('43%', 'T 恤佔服裝銷量 43%，其次是外套 22%、長褲 14%。', 'T 恤款色下最深，外套挑 Q4 主力。'),
       ('58%', '中性款佔服裝銷量 58%，男女都能賣。', '中性款優先，女款挑 ALL DAY FIT、RUN FIT 主力。'),
       ('64%', '一年的服裝有 64% 賣在 6–11 月，正好是這張單的上市季。', '黑、白兩色佔銷量 65%，每款先確定黑或白；尺寸 L、XL 下最深。')])
GR = {
 # ★ 品牌主打（品牌 Convention）
 'SS323IWT71': [1, 'WELSH TRIATHLON 品牌重點搭配：機械彈性梭織外套＋短褲套裝。第一次推出的鐵人三項隊圖案。'],
 'SS323IHP71': [1, 'WELSH TRIATHLON 品牌重點搭配，跟同系列外套成套陳列。'],
 'SS323ITS71': [1, 'WELSH TRIATHLON 品牌重點：涼感經編 T 恤，夏轉秋最好推的一件。'],
 'SS323TTS70': [1, 'TRAINING 品牌主打 F-360 人體工學版型＋ABS 通風，中性款好入手。'],
 'SS321TTS75': [1, 'TRAINING 品牌主打 F-360 與通風系列，提花版型是這條線的代表款。'],
 'SS321RTS75': [1, 'HYPER-ENGINEERED RUN 品牌主打通風，工程提花依散熱分區配網孔。'],
 'SS321UPT89': [1, 'D-TECH 品牌主打錐形褲，都會通勤套裝的主角。'],
 'SS422SDJO4': [1, 'NEW CONTOUR 品牌重點搭配：菱格絎縫羽絨外套，女款冬季主力。'],
 # ☆ 銷售推薦（專賣店）
 'SS323UTS72': [2, 'TOUGH 是服裝賣最多的系列，佔服裝銷量約 14%。這季升級成高密度 TOUGH SHIELD。'],
 'SS322UTS71': [2, 'TOUGH 女款半短版，跟中性款一起陳列，女客也顧到。'],
 'SS313UTS77': [2, 'ESSENTIAL 短 T 是專賣店前幾名的款，中性版型好搭。'],
 'SS323UKH71': [2, '梭織短褲去年在專賣店賣得很好，CRAFT ESSENTIAL 男女尺寸都有。'],
 'SS323UFP81': [2, 'D-ESSENTIAL 套裝的長褲，換季好賣，搭同系列連帽 T。'],
 'SS313TTS71': [2, 'COOLING 系列佔服裝銷量約 6%，涼感短 T 是長銷款。'],
 'SS311TTS72': [2, '背後印花短 T 是去年賣前 3 名的款式路線。'],
 'SS323RTS71': [2, '跑步線佔服裝銷量約 15%，速乾短 T 款色最多、最好賣。'],
 'SS321TTS99': [2, '寬版短 T 去年在專賣店賣得好，GIANT 給年輕客群。'],
 'SS311TPS71': [2, 'POLO 佔服裝銷量約 6%，涼感 POLO 通勤、訓練都能穿。'],
}
HOW = {
 'TRAINING 主線': 'Q4 換季走量，雙層梭織外套、長褲成套下；HEAT 系列長袖補冬季。',
 'F-360': '品牌主打的訓練版型，T 恤先下，再補 POLO 與短褲。',
 'COOLING': '涼感長銷款，短 T 與 POLO 下足，夏轉秋好賣。',
 'SORONA': '補男款基本盤，POLO 先下。',
 'GIANT': '寬版輪廓給年輕客群，短 T 先下，有街頭客群的店再加連帽 T。',
 'DAILY RUN': '跑步線走量主力，速乾短 T、背後印花 T 下最深。',
 'HYPER-ENGINEERED RUN': '認真跑者的通風系列，跑步客多的店重點陳列。',
 'DELTA PRO': '競速形象款，跑步專門店做形象。',
 'DAWN CHASER V2': '冬季清晨練跑，有跑者客群的店少量下。',
 'WELSH TRIATHLON': '品牌主打的新系列，外套＋短褲成套下，配涼感 T。',
 'D-TECH': '都會通勤套裝，錐形褲先下，再補立領外套與 POLO。',
 'D-ESSENTIAL': '日常套裝主力，連帽 T＋長褲成套下，短褲夏轉秋好賣。',
 'TOUGH': '服裝賣最多的系列，中性與女款都下足。',
 'DE:LIGHT': '超輕量羽絨，冬季形象與高單，專賣店每款 1–2 色。',
 'SWISS SKI': '冬季品牌形象核心，T 恤、POLO 好入手。',
 'POLARTEC MICRO FLEECE': '秋冬好搭的中層，外套先下。',
 'POLARTEC POWER DRY': '可單穿可當中層，先下 1–2 款看反應。',
 'SKI ESSENTIAL': '冬季長褲基本款，北部、有雪場客群的店加。',
 'NEW CONTOUR': '女款冬季主力，菱格羽絨外套先下，背心補價位。',
 'ALL DAY FIT': '女款運動休閒主力，款最多；先下長褲、外套，再挑羅紋上衣。',
 'RUN FIT': '中階女跑者，短褲、外套先下。',
 'GYM FIT': '貼身訓練與 HYROX 客群，有女性訓練客的店加。',
}
STORES = [
 ('品牌專賣店', 'DESCENTE 單品牌店、坪數夠的旗艦', ['★ 品牌主打 8 款全下，WELSH TRIATHLON 成套陳列。', '☆ 銷售推薦 10 款全下，TOUGH、ESSENTIAL 短 T 下最深。', '每條產品線至少上 2 個系列，Q3 涼感、Q4 羽絨都看得到。', 'DE:LIGHT 羽絨每款 1–2 色做冬季形象。']),
 ('運動多品牌店、百貨櫃', '跟其他運動品牌放在同一區', ['TOUGH、D-ESSENTIAL、COOLING 這類好解釋的先下。', '跑步：DAILY RUN 速乾 T、背後印花 T。', '訓練：F-360 T 恤、COOLING POLO。', '冬季挑 SWISS SKI 或 POLARTEC 1–2 款。']),
 ('社區店、小坪數店', '款少、要好賣、好解釋', ['短 T、短褲先下，黑、白為主。', 'TOUGH SHIELD、SORONA COOL 短 T 下主力碼。', '長褲挑 CRAFT ESSENTIAL 直筒長褲。', '款少色精，尺寸下在 L、XL。']),
]
CHECK = ['★ 品牌主打有沒有排進去？WELSH TRIATHLON 外套＋短褲要成套下。', '☆ 銷售推薦優先：TOUGH、ESSENTIAL、COOLING 短 T。', '中性款下足，再依客群補女款。', '顏色：每款先確定有黑或白，再加流行色。', '尺寸：主力 L、XL；下單頁每款都有過往尺寸佔比可以參考。']
