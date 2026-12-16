# -*- coding: utf-8 -*-
ICONS = '''<svg width="0" height="0" style="position:absolute"><defs>
<symbol id="i-grid" viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></symbol>
<symbol id="i-cart" viewBox="0 0 24 24"><circle cx="9" cy="21" r="1"/><circle cx="20" cy="21" r="1"/><path d="M1 1h4l2.7 13.4a2 2 0 0 0 2 1.6h9.7a2 2 0 0 0 2-1.6L23 6H6"/></symbol>
<symbol id="i-tag" viewBox="0 0 24 24"><path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0l-7.2-7.2A2 2 0 0 1 3 12V4a1 1 0 0 1 1-1h8a2 2 0 0 1 1.4.6l7.2 7.2a2 2 0 0 1 0 2.6z"/><circle cx="7.5" cy="7.5" r="1.2"/></symbol>
<symbol id="i-user" viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></symbol>
<symbol id="i-gear" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.9l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-2.9 1.2 2 2 0 1 1-4 0 1.7 1.7 0 0 0-2.9-1.2l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1A1.7 1.7 0 0 0 4.6 15a2 2 0 1 1 0-4 1.7 1.7 0 0 0 1.2-2.9l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1A1.7 1.7 0 0 0 11.5 4a2 2 0 1 1 4 0 1.7 1.7 0 0 0 2.9 1.2l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1A1.7 1.7 0 0 0 22 11a2 2 0 1 1 0 4z"/></symbol>
<symbol id="i-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></symbol>
<symbol id="i-bell" viewBox="0 0 24 24"><path d="M18 8a6 6 0 1 0-12 0c0 7-3 8-3 8h18s-3-1-3-8"/><path d="M13.7 21a2 2 0 0 1-3.4 0"/></symbol>
<symbol id="i-box" viewBox="0 0 24 24"><path d="M21 8v8a2 2 0 0 1-1 1.7l-7 4a2 2 0 0 1-2 0l-7-4A2 2 0 0 1 3 16V8a2 2 0 0 1 1-1.7l7-4a2 2 0 0 1 2 0l7 4A2 2 0 0 1 21 8z"/><path d="M3.3 7 12 12l8.7-5"/><path d="M12 22V12"/></symbol>
<symbol id="i-receipt" viewBox="0 0 24 24"><path d="M5 3h14v18l-3-2-2 2-2-2-2 2-2-2-3 2z"/><path d="M9 8h6M9 12h6"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-chev" viewBox="0 0 24 24"><path d="M15 18l-6-6 6-6"/></symbol>
<symbol id="i-star" viewBox="0 0 24 24"><path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></symbol>
<symbol id="i-x" viewBox="0 0 24 24"><path d="M18 6 6 18M6 6l12 12"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></symbol>
<symbol id="i-truck" viewBox="0 0 24 24"><rect x="1" y="3" width="15" height="13" rx="2"/><path d="M16 8h4l3 4v5h-7z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></symbol>
<symbol id="i-wallet" viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="3"/><path d="M16 12h4"/></symbol>
<symbol id="i-trend" viewBox="0 0 24 24"><path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/></symbol>
</defs></svg>'''

def screen_overview(t):
    k = "".join(
        f'<div class="kpi"><div class="t"><span>{x[0]}</span><div class="b"><svg class="i"><use href="#{x[3]}"/></svg></div></div>'
        f'<b>{x[1]}<small>{x[2]}</small></b><div class="f"><span class="{x[4][0]}">{x[4][1]}</span><span>{x[5]}</span></div></div>'
        for x in t['kpis'])
    bars = "".join(
        f'<div class="col"><div class="v">{b[2]}</div><div class="bars"><div class="bar" style="height:{b[0]}%"></div><div class="bar alt" style="height:{b[1]}%"></div></div><div class="lb">{b[3]}</div></div>'
        for b in t['chart'])
    rows = "".join(
        f'<tr><td class="num">{r[0]}</td><td><div class="cust"><div class="av">{r[1][0]}</div>{r[1]}</div></td>'
        f'<td style="color:#7A8698">{r[2]}</td><td class="num">{r[3]} ج.م</td><td><span class="st {r[4]}">{r[5]}</span></td></tr>'
        for r in t['orders'][:4])
    low = "".join(
        f'<div class="it"><img src="img/{p[2]}.jpg"><div class="in"><b>{p[0]}</b><span>{p[1]}</span></div><span class="n{"" if p[3] else " g"}">{p[3] or "متوفر"}</span></div>'
        for p in t['low'])
    return f'''<div class="dash">
  <div class="a-side">
    <div class="lg"><div class="mk"><b>{t["mark"]}</b></div><div><h1>{t["name"]}</h1><span>لوحة التحكم</span></div></div>
    <div class="grp">الرئيسية</div>
    <a class="on"><svg class="i"><use href="#i-grid"/></svg>نظرة عامة</a>
    <a><svg class="i"><use href="#i-cart"/></svg>الأوردرات<span class="cnt">{t["n_orders"]}</span></a>
    <a><svg class="i"><use href="#i-box"/></svg>المنتجات<span class="cnt">{t["n_products"]}</span></a>
    <a><svg class="i"><use href="#i-user"/></svg>العملاء</a>
    <div class="grp">النظام</div>
    <a><svg class="i"><use href="#i-tag"/></svg>الكوبونات</a>
    <a><svg class="i"><use href="#i-receipt"/></svg>التقارير</a>
    <a><svg class="i"><use href="#i-gear"/></svg>الإعدادات</a>
    <div class="usr"><div class="av">م</div><div><b>محمد ع.</b><span>مدير المتجر</span></div></div>
  </div>
  <div class="a-main">
    <div class="a-top"><div><h2>نظرة عامة</h2><div class="crumb">الرئيسية · لوحة التحكم · {t["date"]}</div></div><div class="sp"></div>
      <div class="srch"><svg class="i"><use href="#i-search"/></svg><b>ابحث عن أوردر أو منتج…</b></div>
      <div class="ic"><svg class="i"><use href="#i-bell"/></svg><span class="dot"></span></div>
      <div class="ic"><svg class="i"><use href="#i-gear"/></svg></div></div>
    <div class="a-body">
      <div class="a-kpis">{k}</div>
      <div class="a-row" style="flex:1.15">
        <div class="pnl" style="flex:1.6">
          <div class="hd"><div><h3>المبيعات</h3><div class="sub">آخر 7 أيام · بالجنيه المصري</div></div>
            <div class="seg"><span class="on">أسبوع</span><span>شهر</span><span>سنة</span></div></div>
          <div class="chart">{bars}</div>
        </div>
        <div class="pnl" style="flex:1">
          <div class="hd"><div><h3>منتجات قليلة المخزون</h3><div class="sub">{t["low_note"]}</div></div><a class="more">عرض الكل</a></div>
          <div class="lst">{low}</div>
        </div>
      </div>
      <div class="a-row" style="flex:1">
        <div class="pnl" style="flex:1">
          <div class="hd"><div><h3>آخر الأوردرات</h3><div class="sub">محدثة لحظيًا</div></div><a class="more">كل الأوردرات</a></div>
          <table class="tb"><thead><tr><th>رقم الأوردر</th><th>العميل</th><th>التاريخ</th><th>الإجمالي</th><th>الحالة</th></tr></thead><tbody>{rows}</tbody></table>
        </div>
      </div>
    </div>
  </div>
</div>'''

def screen_orders(t):
    rows = "".join(
        f'<tr{" class=row-on" if i==1 else ""}><td class="oid">{r[0]}</td><td>{r[1]}</td><td style="color:#7A8698">{r[2]}</td>'
        f'<td class="money">{r[3]} ج.م</td><td><span class="st {r[4]}">{r[5]}</span></td>'
        f'<td><span class="src{" web" if i not in t.get("wa_idx",[]) else ""}">{"واتساب" if i in t.get("wa_idx",[]) else "الموقع"}</span></td>'
        f'<td style="text-align:left"><svg class="i" style="width:15px;height:15px;stroke:#7A8698"><use href="#i-chev"/></svg></td></tr>'
        for i, r in enumerate(t['orders2']))
    items = "".join(
        f'<div class="pitem"><img src="img/{p[1]}.jpg"><div class="in"><b>{p[0]}</b><span>{p[2]}</span></div><b style="font-size:11px">{p[3]} ج.م</b></div>'
        for p in t['drawer_items'])
    return f'''<div class="dash">
  <div class="a-side">
    <div class="lg"><div class="mk"><b>{t["mark"]}</b></div><div><h1>{t["name"]}</h1><span>لوحة التحكم</span></div></div>
    <div class="grp">الرئيسية</div>
    <a><svg class="i"><use href="#i-grid"/></svg>نظرة عامة</a>
    <a class="on"><svg class="i"><use href="#i-cart"/></svg>الأوردرات<span class="cnt">{t["n_orders"]}</span></a>
    <a><svg class="i"><use href="#i-box"/></svg>المنتجات<span class="cnt">{t["n_products"]}</span></a>
    <a><svg class="i"><use href="#i-user"/></svg>العملاء</a>
    <div class="grp">النظام</div>
    <a><svg class="i"><use href="#i-tag"/></svg>الكوبونات</a>
    <a><svg class="i"><use href="#i-receipt"/></svg>التقارير</a>
    <a><svg class="i"><use href="#i-gear"/></svg>الإعدادات</a>
    <div class="usr"><div class="av">م</div><div><b>محمد ع.</b><span>مدير المتجر</span></div></div>
  </div>
  <div class="a-main">
    <div class="a-top"><div><h2>الأوردرات</h2><div class="crumb">الرئيسية · الأوردرات · {t["n_orders"]} أوردر</div></div><div class="sp"></div>
      <div class="srch"><svg class="i"><use href="#i-search"/></svg><b>ابحث برقم الأوردر أو اسم العميل…</b></div>
      <div class="ic"><svg class="i"><use href="#i-bell"/></svg><span class="dot"></span></div></div>
    <div class="a-body">
      <div style="display:flex;align-items:center;gap:10px">
        <div class="flt"><span class="c on">الكل<span class="n">{t["n_orders"]}</span></span><span class="c">قيد التجهيز<span class="n">{t["f_wait"]}</span></span><span class="c">تم الشحن<span class="n">{t["f_ship"]}</span></span><span class="c">تم التسليم<span class="n">{t["f_ok"]}</span></span><span class="c">ملغي<span class="n">{t["f_cancel"]}</span></span></div>
        <div style="flex:1"></div>
        <div class="a-search"><svg class="i"><use href="#i-search"/></svg><b>ابحث…</b></div>
        <div class="flt"><span class="c">آخر 30 يوم</span><span class="c">تصدير CSV</span></div>
      </div>
      <div class="a-row" style="flex:1">
        <div class="pnl" style="flex:1">
          <table class="tb2"><thead><tr><th>رقم الأوردر</th><th>العميل</th><th>التاريخ</th><th>الإجمالي</th><th>الحالة</th><th>المصدر</th><th></th></tr></thead><tbody>{rows}</tbody></table>
        </div>
        <div class="drawer">
          <div class="dh"><h3>{t["drawer_id"]}</h3><div class="x"><svg class="i"><use href="#i-x"/></svg></div></div>
          <div class="blk">
            <div class="r"><span>العميل</span><b>{t["drawer_cust"]}</b></div>
            <div class="r"><span>التاريخ</span><b>{t["drawer_date"]}</b></div>
            <div class="r"><span>طريقة الدفع</span><b>{t["drawer_pay"]}</b></div>
            <div class="r"><span>العنوان</span><b style="font-size:10.5px;text-align:left">{t["drawer_addr"]}</b></div>
          </div>
          <div class="blk">
            {items}
          </div>
          <div class="blk">
            <div class="r"><span>المجموع الفرعي</span><b>{t["drawer_sub"]} ج.م</b></div>
            <div class="r"><span>التوصيل</span><b>{t["drawer_ship"]} ج.م</b></div>
            <div class="r tot"><span>الإجمالي</span><b>{t["drawer_total"]} ج.م</b></div>
          </div>
          <div class="blk" style="border:none;padding:0">
            <div class="step"><div class="dot"></div><div class="tx"><b>تم إنشاء الأوردر</b><span>{t["drawer_date"]} · 2:14 م</span></div></div>
            <div class="step"><div class="dot"></div><div class="tx"><b>قيد التجهيز في المخزن</b><span>م. سيد · بدأ التجهيز</span></div></div>
            <div class="step"><div class="dot off"></div><div class="tx"><b>خرج للتوصيل</b><span>متوقع {t["drawer_eta"]}</span></div></div>
          </div>
          <div class="acts"><div class="a1">تأكيد الشحن</div><div class="a2">طباعة الفاتورة</div></div>
        </div>
      </div>
    </div>
  </div>
</div>'''

def build(t):
    html = f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<link rel="stylesheet" href="admin.css"><style>:root{{--a-ink:{t["ink"]};--a-side:{t["side"]};--a-brand:{t["brand"]};--a-onbrand:{t["onbrand"]};--a-brand2:{t["brand2"]};--a-soft:{t["soft"]};--a-bg:{t["bg"]};--a-panel:#fff;--a-line:{t["line"]};--a-mut:{t["mut"]}}}</style></head><body>
{ICONS}
{screen_overview(t)}
{screen_orders(t)}
</body></html>'''
    from gen_admin2 import screen_product, screen_trash
    if t.get('pf') and t.get('trash'):
        html = html.replace('</body></html>', screen_product(t) + screen_trash(t) + '</body></html>')
    if t.get('seasons'):
        from gen_admin3 import screen_seasons
        html = html.replace('</body></html>', screen_seasons(t) + '</body></html>')
    open(t['file'],'w').write(html)
    print('wrote', t['file'], len(html))
