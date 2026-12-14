# -*- coding: utf-8 -*-
"""商品卡改版 A（2026-12-14 Marc 選定）：資訊分層。一次性 patch，錨點找不到就停。"""
import sys
p='index.html'; s=open(p,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: sys.exit(f'{k}!={c}: {o[:80]}')
    s=s.replace(o,n)

# ---------- JS ----------
rep("function groupHTML(its){\n  const it=its[0], open=S.open.has(it.id), total=ITEMS.filter(x=>x.style===it.style).length;",
r'''// ===== 12/14 商品卡改版 A：資訊分層 =====
function specA(it,total){ const c=[['版型',fitOf(it)],['系列',[it.sheet,it.theme&&it.theme!=='CORE'?it.theme:''].filter(Boolean).join('／')],['品類',it.cat],['性別',it.gen],['顏色',total+' 色']].filter(x=>x[1]);
  return `<div class="specA">${c.map(([l,v])=>`<div><small>${l}</small>${esc(v)}</div>`).join('')}</div>`; }
function kpiA(it){
  const r=refOf(it); if(!r) return '';
  if(r.t==='none') return `<div class="kpiA"><div class="src"><span class="tag nref">新款無對照</span> 過去秋冬找不到可以對照的舊款，沒有參考數字</div></div>`;
  const d=r.R[refReg], src=r.r[0];
  const tabs=REF_REG.map(([k,l])=>`<button type="button" data-refreg="${k}" aria-pressed="${k===refReg}">${l}</button>`).join('');
  const k=(l,v,u,t)=>`<div class="k"${t?` title="${t}"`:''}><small>${l}</small><b>${v}<i>${u}</i></b></div>`;
  const nums=d?k('店均月銷',d.m,'件','平均一家店一個月賣幾件')+k('此款銷售率',d.st==null?'–':d.st,d.st==null?'':'%','對照舊款 賣出 ÷（賣出＋目前庫存）')+k('參考店數',d.k,'家',''):`<div class="k none">${esc(refRegName())}舊款銷量太少，沒有數字</div>`;
  return `<div class="kpiA">${nums}<div class="src">過往參考・${REF_T[r.t]||esc(r.t)}${src?`<br><b>${esc(src[0])} ${esc(src[1])}</b> <small>（${esc(src[2])}）</small>${r.r.length>1?` <small>等 ${r.r.length} 款</small>`:''}`:''}</div><div class="rgA" role="group" aria-label="區域">${tabs}</div></div>`;
}
function colorBarA(it){ const p=refColor(it); if(p==null){ const d=refD(it); return d&&d.c?'<span class="newA" title="對照的舊款沒有這個顏色">此系列新色</span>':''; }
  return `<div class="barA" title="過往對照款賣出件數中，這個顏色的佔比（${refRegName()}）"><b>${p}%</b><span><i style="width:${Math.min(100,p)}%"></i></span></div>`; }
function szHeadA(it){
  if(S.chain) return '';
  const sh=shareFor(it);
  const cells=fullSizes(it).map(sz=>`<label class="sz${it.sizes.includes(sz)?'':' na'}"><span>${SZL(sz,it)}</span>${pctHTML(sh,sz)}</label>`).join('').replace((it.run==='U'?/(<label class="sz[^"]*"><span>M<small)/:/(?!)/),'<span class="szbr"></span>$1');
  return `<div class="szhA"><div class="l1">款式圖</div><div class="l2">顏色<br><small>此色銷售佔比</small></div><div class="order"><div class="sizes">${cells}</div>${sh?`<div class="szcap">▲ 尺寸銷售佔比（${esc(sh.ref?sh.k:'上季 '+sh.k)}）</div>`:''}</div></div>`;
}
function groupHTML(its){
  const it=its[0], open=S.open.has(it.id), total=ITEMS.filter(x=>x.style===it.style).length;''')

# 標頭內容換成 A
old_head_start='''  return `<div class="sgrp" data-unit="${esc(it.style)}">
    <div class="sg-h" data-id="${esc(it.id)}">'''
i=s.index(old_head_start); j=s.index("    ${its.map(rowHTML).join('')}",i)
new_head='''  return `<div class="sgrp cardA" data-unit="${esc(it.style)}">
    <div class="sg-h" data-id="${esc(it.id)}">
      ${grpPriceBlk(its)}
      <div class="t1">${monBadge(it)}<h3>${esc(it.zh||it.en)}</h3></div>
      <div class="enA">${esc(it.en)}${it.zh?'':''}・${esc(it.style||'')}${it.drop?' ／ '+esc(it.drop):''}${its.length<total?`・顯示 ${its.length}／${total} 色`:''}</div>
      ${specA(it,total)}
      ${(it.icon||refBadge(it))?`<div class="meta">${it.icon?`<span class="tag">${esc(it.icon)}</span>`:''}${refBadge(it)}</div>`:''}
      ${it.ov?`<p class="ov">${esc(it.ov)}</p>`:''}
      ${chgHTML(it)}
      ${kpiA(it)}
      <div class="btnrow">${(it.dt||it.tech||it.fab)?`<button class="more${open?' on':''}" data-more>${open?'收合細節與材質':'細節與材質'}</button>`:''}${(refOf(it)&&refOf(it).t!=='none')?`<button type="button" class="more ref-btn${refOpen.has(it.style)?' on':''}" data-ref aria-expanded="${refOpen.has(it.style)}">${refOpen.has(it.style)?'收合尺寸分布、熱賣色':'尺寸分布、熱賣色'}</button>`:''}</div>
      ${open?`<div class="detail">${it.dt?`<div><h4>商品特色與機能</h4><p>${esc(it.dt)}</p></div>`:''}${it.fab?`<div><h4>材質與版型</h4><p>${esc(it.fab)}</p></div>`:''}</div>`:''}
      ${refHTML(it)}
    </div>
    ${szHeadA(it)}
'''
s=s[:i]+new_head+s[j:]

# 單色款也用群組版型
rep("function unitHTML(its){ return its.length>1?groupHTML(its):itemHTML(its[0]); }","function unitHTML(its){ return groupHTML(its); }")

# 過往參考面板：A 版只留尺寸分布、熱賣色（數字與對照款已在標頭）
rep("    main=`<div class=\"ref-m\">${m}</div>${(sz||col)?`<div class=\"ref-g\">${sz||'<div></div>'}${col}</div>`:''}`;",
    "    main=(sz||col)?`<div class=\"ref-g\">${sz||'<div></div>'}${col}</div>`:'<p class=\"ref-empty\">沒有尺寸與顏色資料。</p>';")
rep("  return `<div class=\"ref on\"><div class=\"ref-b\" style=\"border-top:0\"><div class=\"ref-tabs\" role=\"group\" aria-label=\"區域\">${tabs}</div><h5 class=\"ref-h\">商品系列 銷售數據對照款式</h5><ul class=\"ref-l\">${refs}</ul>${main}</div></div>`;",
    "  return `<div class=\"ref on\"><div class=\"ref-b\" style=\"border-top:0\"><h5 class=\"ref-h\">對照款式（${esc(refRegName())}）</h5><ul class=\"ref-l\">${refs}</ul>${main}</div></div>`;")

# 顏色列：色名＋色號・SKU、此色佔比橫條；此款銷售率移到標頭
rep('''      <div class="cn">${esc(it.color)}</div>
      <div class="meta"><span class="tag c">${esc(it.cc||'')}</span>${refColorHTML(it)}${it.eb?`<span class="tag eb">${esc(ebLabel(it.eb))}</span>`:''}</div>
      <div class="code">${esc(it.sku||'')}</div>
      ${refStHTML(it)?`<div class="meta">${refStHTML(it)}</div>`:''}''',
'''      <div class="cn">${esc(it.color)}</div>
      <div class="code">${esc(it.cc||'')}・${esc(it.sku||'')}${ITEMS.filter(x=>x.style===it.style&&x.mon).map(x=>x.mon).some(m=>m!==it.mon)&&it.mon?`・<b class="monS">${esc(it.mon)} 上市</b>`:''}</div>
      ${colorBarA(it)}
      ${it.eb?`<div class="meta"><span class="tag eb">${esc(ebLabel(it.eb))}</span></div>`:''}''')

# ---------- CSS ----------
css=r'''
/* ===== 12/14 商品卡改版 A ===== */
.cardA .sg-h{gap:6px;padding:14px 16px}
.cardA .sg-h .t1 h3{font-size:19px}
.cardA .enA{font-size:12px;color:var(--muted);letter-spacing:.01em}
.specA{display:flex;flex-wrap:wrap;width:max-content;max-width:100%;border:1px solid var(--line);border-radius:6px;overflow:hidden;margin-top:4px;background:var(--surface)}
.specA div{padding:4px 12px;border-right:1px solid var(--line);font-size:13px;line-height:1.35}
.specA div:last-child{border-right:0}
.specA small{display:block;font-size:10.5px;color:var(--muted)}
.kpiA{display:flex;flex-wrap:wrap;align-items:stretch;margin:6px -16px 0;background:var(--bg);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.kpiA .k{padding:8px 16px;border-right:1px solid var(--line);min-width:96px}
.kpiA .k small{display:block;font-size:11px;color:var(--muted)}
.kpiA .k b{font-size:19px;font-weight:800;font-family:var(--f-disp)}
.kpiA .k b i{font-style:normal;font-size:12px;font-weight:500;color:var(--muted);margin-left:2px}
.kpiA .k.none{display:flex;align-items:center;color:var(--muted);font-size:12.5px}
.kpiA .src{flex:1;min-width:220px;padding:8px 16px;font-size:12px;color:var(--muted);line-height:1.55}
.kpiA .src b{color:var(--fg);font-weight:600}
.rgA{display:flex;align-items:center;gap:4px;padding:6px 14px}
.rgA button{font-size:12px;padding:3px 9px;border:1px solid var(--line);border-radius:4px;background:transparent;color:var(--muted);cursor:pointer}
.rgA button[aria-pressed="true"]{background:var(--acc);border-color:var(--acc);color:var(--acc-ink)}
.cardA .btnrow{margin-top:6px}
.szhA{display:grid;grid-template-columns:160px minmax(0,1fr) auto;align-items:end;gap:12px;padding:8px 12px;border-bottom:1px solid var(--line);background:color-mix(in srgb,var(--bg) 70%,var(--surface));font-size:11.5px;color:var(--muted)}
.szhA .l2 small{font-size:10.5px}
.szhA .sz{min-width:48px}
.szhA .sz span{color:var(--fg)}
.szhA .szcap{margin-top:3px}
.cardA .item.row .sz>span,.cardA .item.row .sz .pct,.cardA .item.row .szcap{display:none}
.cardA .item.row .sizes{align-items:center}
.cardA .item.row .code{font-size:11.5px}
.barA{display:flex;align-items:center;gap:8px;margin-top:6px;max-width:190px}
.barA b{font-size:15px;font-weight:800;min-width:40px;font-family:var(--f-disp)}
.barA span{flex:1;height:6px;border-radius:3px;background:color-mix(in srgb,var(--line) 80%,transparent);overflow:hidden}
.barA i{display:block;height:100%;background:#f2c94c}
.newA{display:inline-block;margin-top:6px;font-size:12px;padding:2px 8px;border-radius:4px;border:1px solid #2f9e6b;color:#6ee7a8;width:max-content}
.monS{color:#f2c94c;font-weight:700}
@media (max-width:760px){.szhA{display:none}.cardA .item.row .sz>span,.cardA .item.row .sz .pct{display:block}.kpiA .k{min-width:0;flex:1}.kpiA .src{min-width:100%;border-top:1px solid var(--line)}}
'''
rep('.brand .bt-due{', css+'.brand .bt-due{')
open(p,'w',encoding='utf-8').write(s)
print('ok')
