# -*- coding: utf-8 -*-
from gen_admin import ICONS


def _side(t, active):
    items = [('i-grid', 'نظرة عامة', '', 'overview'), ('i-cart', 'الأوردرات', t['n_orders'], 'orders'),
             ('i-box', 'المنتجات', t['n_products'], 'products'), ('i-user', 'العملاء', '', 'customers')]
    sysitems = [('i-tag', 'الكوبونات'), ('i-receipt', 'التقارير'), ('i-gear', 'الإعدادات')]
    main = "".join(
        '<a class="on"><svg class="i"><use href="#%s"/></svg>%s%s</a>' % (ic, lb, ('<span class="cnt">%s</span>' % cnt) if cnt else '')
        if key == active else
        '<a><svg class="i"><use href="#%s"/></svg>%s%s</a>' % (ic, lb, ('<span class="cnt">%s</span>' % cnt) if cnt else '')
        for ic, lb, cnt, key in items)
    sysm = "".join('<a><svg class="i"><use href="#%s"/></svg>%s</a>' % (ic, lb) for ic, lb in sysitems)
    return ('<div class="a-side"><div class="lg"><div class="mk"><b>%s</b></div><div><h1>%s</h1><span>لوحة التحكم</span></div></div>'
            '<div class="grp">الرئيسية</div>%s<div class="grp">النظام</div>%s'
            '<div class="usr"><div class="av">م</div><div><b>محمد ع.</b><span>مدير المتجر</span></div></div></div>'
            % (t['mark'], t['name'], main, sysm))


def _top(t, title, crumb, search):
    return ('<div class="a-top"><div><h2>%s</h2><div class="crumb">%s</div></div><div class="sp"></div>'
            '<div class="srch"><svg class="i"><use href="#i-search"/></svg><b>%s</b></div>'
            '<div class="ic"><svg class="i"><use href="#i-bell"/></svg><span class="dot"></span></div>'
            '<div class="ic"><svg class="i"><use href="#i-gear"/></svg></div></div>' % (title, crumb, search))


def screen_product(t):
    pf = t['pf']
    sizes = "".join('<span class="%s">%s</span>' % ('on' if i == pf['on'] else '', x) for i, x in enumerate(pf['sizes']))
    thumbs = "".join('<div class="u"><img src="img/%s.jpg"><div class="rm"><svg class="i"><use href="#i-x"/></svg></div></div>' % p
                     for p in pf['imgs'])
    cats = "".join('<span class="%s">%s</span>' % ('on' if i == 0 else '', c) for i, c in enumerate(pf['cats']))
    return ('<div class="dash">' + _side(t, 'products') +
            '<div class="a-main">' + _top(t, pf['title'], 'المنتجات · ' + pf['crumb'], 'ابحث في المنتجات…') +
            '<div class="a-body"><div class="frm">'
            '<div class="fcol" style="flex:1.55">'
            '<div class="fld"><label>صور المنتج <i>*</i></label><div class="upl">' + thumbs +
            '<div class="u add"><svg class="i"><use href="#i-plus"/></svg><span>ارفع صورة</span></div></div>'
            '<div style="font-size:9.5px;font-weight:700;color:var(--a-mut);margin-top:8px">JPG أو PNG · أول صورة هي الرئيسية · أقصى حجم 5 ميجا</div></div>'
            '<div class="fld"><label>اسم المنتج <i>*</i></label><div class="inp">' + pf['name'] + '</div>'
            '<label style="margin-top:12px">الوصف</label><div class="inp ph" style="height:62px;align-items:flex-start;padding-top:11px">' + pf['desc'] + '</div></div>'
            '<div class="fld"><label>القسم <i>*</i></label><div class="szchips">' + cats + '</div></div>'
            '<div class="fld"><label>معاينة كارت المنتج في المتجر</label>'
            '<div style="display:flex;gap:12px;align-items:center;background:#F7F9FC;border:1px dashed var(--a-line);border-radius:12px;padding:11px">'
            '<img src="img/' + pf['imgs'][0] + '.jpg" style="width:62px;height:62px;border-radius:9px;object-fit:cover">'
            '<div style="flex:1"><div style="font-size:11.5px;font-weight:800;color:var(--a-ink)">' + pf['name'] + '</div>'
            '<div style="font-size:9.5px;color:var(--a-mut);font-weight:700;margin-top:4px">' + pf['sizes'][pf['on']] + ' · ' + pf['cats'][0] + ' · متوفر</div>'
            '<div style="margin-top:7px;display:flex;align-items:center;gap:7px"><span style="font-size:14px;font-weight:900;color:var(--a-ink)">' + pf['price'] + ' ج.م</span>'
            '<span style="background:#FFE7DA;color:#C2410C;font-size:9px;font-weight:800;padding:0 7px;height:18px;display:inline-flex;align-items:center;border-radius:20px">خصم ' + pf['disc'] + '%</span></div></div></div></div>'
            '</div>'
            '<div class="fcol" style="flex:1">'
            '<div class="fld"><label>السعر <i>*</i></label><div class="two">'
            '<div class="inp">' + pf['price'] + ' <span class="u">ج.م</span></div><div class="inp ph">قبل الخصم <span class="u">اختياري</span></div></div></div>'
            '<div class="fld"><label>المقاسات / الأحجام</label><div class="szchips">' + sizes + '<span class="add">+ أضف مقاس</span></div></div>'
            '<div class="fld"><label>المخزون</label><div class="two">'
            '<div class="inp">' + pf['stock'] + ' <span class="u">قطعة</span></div><div class="inp ph">SKU <span class="u">' + pf['sku'] + '</span></div></div></div>'
            '<div class="fld"><label>جدولة خصم / موسم</label><div class="sched">'
            '<div class="t"><svg class="i"><use href="#i-tag"/></svg>خصم مجدول يتفعّل وبيقف لوحده</div>'
            '<div class="two" style="margin-bottom:9px"><div class="inp">' + pf['date_from'] + '</div><div class="inp">' + pf['date_to'] + '</div></div>'
            '<div class="two"><div class="inp">' + pf['disc'] + ' <span class="u">%</span></div><div class="inp ph">اسم الموسم <span class="u">اختياري</span></div></div>'
            '</div></div>'
            '<div class="btnrow"><div class="b1"><svg class="i"><use href="#i-check"/></svg>حفظ المنتج</div><div class="b2">معاينة</div></div>'
            '</div></div></div></div></div>')


def screen_trash(t):
    rows = "".join(
        '<tr><td><div class="thumb"><img src="img/%s.jpg"><div><b>%s</b><span>%s \u00b7 %s</span></div></div></td>'
        '<td style="color:#7A8698">%s</td><td>%s</td>'
        '<td><div class="act"><span class="r"><svg class="i"><use href="#i-check"/></svg>\u0627\u0633\u062a\u0631\u062c\u0627\u0639</span>'
        '<span class="d"><svg class="i"><use href="#i-x"/></svg>\u062d\u0630\u0641 \u0646\u0647\u0627\u0626\u064a</span></div></td></tr>'
        % (p[1], p[0], p[2], p[3], p[4], p[5]) for p in t['trash'])
    kp = [('i-box', '#EEF2F8', '#4A5A70', len(t['trash']), '\u0645\u0646\u062a\u062c\u0627\u062a \u0641\u064a \u0627\u0644\u0633\u0644\u0629'),
          ('i-check', '#E9F7EF', '#128C4A', 3, '\u0627\u0633\u062a\u0631\u062c\u0627\u0639 \u00b7 7 \u0623\u064a\u0627\u0645'),
          ('i-x', '#FDECEC', '#C0392B', 1, '\u062d\u0630\u0641 \u0646\u0647\u0627\u0626\u064a \u00b7 7 \u0623\u064a\u0627\u0645')]
    kps = "".join(
        '<div style="background:var(--a-panel);border:1px solid var(--a-line);border-radius:12px;padding:10px 13px;display:flex;align-items:center;gap:9px">'
        '<div style="width:30px;height:30px;border-radius:9px;background:%s;display:grid;place-items:center">'
        '<svg class="i" style="width:14px;height:14px;color:%s"><use href="#%s"/></svg></div>'
        '<div style="flex:1;min-width:0"><b style="font-size:14px;color:var(--a-ink);display:block;line-height:1.25">%s</b>'
        '<span style="font-size:9px;color:var(--a-mut);font-weight:700;display:block;white-space:nowrap">%s</span></div></div>'
        % (bg, cl, ic, val, lb) for ic, bg, cl, val, lb in kp)
    return ('<div class="dash">' + _side(t, 'products') +
            '<div class="a-main">' + _top(t, '\u0633\u0644\u0629 \u0627\u0644\u0645\u062d\u0630\u0648\u0641\u0627\u062a', '\u0627\u0644\u0645\u0646\u062a\u062c\u0627\u062a \u00b7 \u0627\u0644\u0645\u062d\u0630\u0648\u0641\u0627\u062a \u00b7 %d \u0645\u0646\u062a\u062c\u0627\u062a' % len(t['trash']), '\u0627\u0628\u062d\u062b \u0641\u064a \u0627\u0644\u0645\u062d\u0630\u0648\u0641\u0627\u062a\u2026') +
            '<div class="a-body">'
            '<div class="note"><svg class="i"><use href="#i-shield"/></svg><div>\u0627\u0644\u0645\u0646\u062a\u062c\u0627\u062a \u0627\u0644\u0645\u062d\u0630\u0648\u0641\u0629 \u0628\u062a\u0641\u0636\u0644 \u0647\u0646\u0627 %d \u064a\u0648\u0645 \u0642\u0628\u0644 \u0627\u0644\u062d\u0630\u0641 \u0627\u0644\u0646\u0647\u0627\u0626\u064a. '
            '\u0627\u0644\u0627\u0633\u062a\u0631\u062c\u0627\u0639 \u0628\u064a\u0631\u062c\u0651\u0639 \u0627\u0644\u0645\u0646\u062a\u062c \u0628\u0646\u0641\u0633 \u0627\u0644\u0633\u0639\u0631 \u0648\u0627\u0644\u0635\u0648\u0631 \u0648\u0627\u0644\u0645\u0642\u0627\u0633\u0627\u062a\u060c \u0648\u0627\u0644\u062d\u0630\u0641 \u0627\u0644\u0646\u0647\u0627\u0626\u064a \u0645\u0634 \u0628\u064a\u062a\u0631\u062c\u0639.</div></div>' % t['trash_days'] +
            '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:11px;margin-bottom:12px">' + kps + '</div>'
            '<div class="a-row" style="flex:1"><div class="pnl" style="flex:1">'
            '<div class="hd"><div><h3>\u0645\u0646\u062a\u062c\u0627\u062a \u0645\u062d\u0630\u0648\u0641\u0629</h3><div class="sub">\u0627\u0636\u063a\u0637 \u0627\u0633\u062a\u0631\u062c\u0627\u0639 \u0644\u0631\u062c\u0648\u0639 \u0627\u0644\u0645\u0646\u062a\u062c \u0644\u0644\u0645\u062a\u062c\u0631 \u0641\u0648\u0631\u064b\u0627</div></div>'
            '<div class="seg"><span class="on">\u0627\u0644\u0643\u0644</span><span>\u062d\u0630\u0641\u0647\u0627 \u0627\u0644\u0623\u062f\u0645\u0646</span><span>\u062d\u0630\u0641 \u062a\u0644\u0642\u0627\u0626\u064a</span></div></div>'
            '<table class="tb2"><thead><tr><th>\u0627\u0644\u0645\u0646\u062a\u062c</th><th>\u0627\u0644\u0642\u0633\u0645</th><th>\u0627\u062a\u062d\u0630\u0641 \u0641\u064a</th><th>\u0625\u062c\u0631\u0627\u0621\u0627\u062a</th></tr></thead>'
            '<tbody>' + rows + '</tbody></table></div></div></div></div></div>')


def screen_mob_overview(t):
    kp = "".join('<div class="m-kpi"><span>%s</span><b>%s<small>%s</small></b><div class="f%s">%s %s</div></div>'
                 % (x[0], x[1], x[2], ' dn' if x[4][0] == 'dn' else '', x[4][1], x[5]) for x in t['kpis'][:4])
    bars = "".join('<div class="col"><div class="bar" style="height:%d%%"></div><div class="lb">%s</div></div>' % (b[1], b[3][:4]) for b in t['chart'])
    ords = "".join('<div class="m-ord"><div class="av">%s</div><div class="in"><b>%s</b><span>%s · %s</span></div>'
                   '<div style="text-align:left"><div class="p">%s ج.م</div><span class="st %s" style="margin-top:3px">%s</span></div></div>'
                   % (r[1][0], r[1], r[0], r[2], r[3], r[4], r[5]) for r in t['orders'][:3])
    return ('<div class="mob ' + t['navcls'] + '"><div class="sb"><span>9:41</span><span class="ic"><span class="bar"><i></i><i></i><i></i><i></i></span>'
            '<span style="font-size:10.5px;font-weight:800">5G</span><span class="batt"></span></span></div>'
            '<div class="m-top"><div class="av">' + t['mark'] + '</div><div class="tx"><h2>' + t['name'] + '</h2>'
            '<div class="sub">لوحة التحكم · ' + t['date'] + '</div></div>'
            '<div class="ic"><svg class="i"><use href="#i-bell"/></svg><span class="dot"></span></div>'
            '<div class="ic"><svg class="i"><use href="#i-gear"/></svg></div></div>'
            '<div class="m-body"><div class="m-kpis">' + kp + '</div>'
            '<div class="m-pnl"><div class="hd"><h3>المبيعات · آخر 7 أيام</h3><a>التفاصيل</a></div><div class="m-chart">' + bars + '</div></div>'
            '<div class="m-pnl"><div class="hd"><h3>آخر الأوردرات</h3><a>الكل</a></div>' + ords + '</div></div>'
            '<div class="m-bar"><div class="t on"><svg class="i"><use href="#i-grid"/></svg>نظرة</div>'
            '<div class="t"><svg class="i"><use href="#i-cart"/></svg>أوردرات</div>'
            '<div class="t"><svg class="i"><use href="#i-box"/></svg>منتجات</div>'
            '<div class="t"><svg class="i"><use href="#i-user"/></svg>عملاء</div>'
            '<div class="t"><svg class="i"><use href="#i-gear"/></svg>إعدادات</div></div></div>')


def screen_mob_orders(t):
    cards = "".join(
        '<div class="m-card"><div class="r1"><b>%s</b><span class="st %s">%s</span></div>'
        '<div class="r2"><span>%s</span><span>·</span><span dir="ltr">%s</span></div>'
        '<div class="r2" style="margin-top:5px"><span style="color:var(--a-ink);font-weight:800">%s</span></div>'
        '<div class="r2" style="margin-top:3px"><span>%s</span></div>'
        '<div class="r3"><div><div class="money">%s ج.م</div>'
        '<span class="src%s" style="margin-top:4px;display:inline-flex">%s</span></div>'
        '<div class="go">التفاصيل ‹</div></div></div>'
        % (r[0], r[4], r[5], r[1], t['phones'][i], t['prods'][i], r[2], r[3],
           '' if i in t.get('wa_idx', []) else ' web',
           'واتساب' if i in t.get('wa_idx', []) else 'الموقع')
        for i, r in enumerate(t['orders2'][:3]))
    return ('<div class="mob ' + t['navcls'] + '"><div class="sb"><span>9:41</span><span class="ic"><span class="bar"><i></i><i></i><i></i><i></i></span>'
            '<span style="font-size:10.5px;font-weight:800">5G</span><span class="batt"></span></span></div>'
            '<div class="m-top"><div class="av">' + t['mark'] + '</div><div class="tx"><h2>الأوردرات</h2>'
            '<div class="sub">' + t['n_orders'] + ' أوردر · ' + t['f_wait'] + ' قيد التجهيز</div></div>'
            '<div class="ic"><svg class="i"><use href="#i-search"/></svg></div></div>'
            '<div class="m-body"><div class="m-flt"><span class="c on">الكل ' + t['n_orders'] + '</span>'
            '<span class="c">قيد التجهيز</span><span class="c">تم الشحن</span><span class="c">تم التسليم</span></div>'
            + cards + '</div>'
            '<div class="m-bar"><div class="t"><svg class="i"><use href="#i-grid"/></svg>نظرة</div>'
            '<div class="t on"><svg class="i"><use href="#i-cart"/></svg>أوردرات</div>'
            '<div class="t"><svg class="i"><use href="#i-box"/></svg>منتجات</div>'
            '<div class="t"><svg class="i"><use href="#i-user"/></svg>عملاء</div>'
            '<div class="t"><svg class="i"><use href="#i-gear"/></svg>إعدادات</div></div></div>')


def build_mobile(t):
    theme = (':root{--a-ink:%s;--a-side:%s;--a-brand:%s;--a-onbrand:%s;--a-brand2:%s;--a-soft:%s;'
             '--a-bg:%s;--a-panel:#fff;--a-line:%s;--a-mut:%s}' % (t['ink'], t['side'], t['brand'], t['onbrand'],
                                                                   t['brand2'], t['soft'], t['bg'], t['line'], t['mut']))
    html = ('<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<link rel="stylesheet" href="admin-mobile.css"><style>' + theme + '</style></head><body>' + ICONS +
            screen_mob_overview(t) + screen_mob_orders(t) + '</body></html>')
    out = t['file'].replace('.html', '-m.html')
    open(out, 'w').write(html)
    print('wrote', out, len(html))
