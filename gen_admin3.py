# -*- coding: utf-8 -*-
ST = {'live': ('نشطة الآن', 'lv'), 'next': ('قادمة', 'nx'), 'past': ('منتهية', 'ps')}


def _side(t, active):
    items = [('i-grid', 'نظرة عامة', '', 'overview'), ('i-cart', 'الأوردرات', t['n_orders'], 'orders'),
             ('i-box', 'المنتجات', t['n_products'], 'products'), ('i-user', 'العملاء', '', 'customers')]
    sysitems = [('i-tag', 'المواسم والخصومات', '6', 'seasons'), ('i-receipt', 'التقارير', '', 'rep'),
                ('i-gear', 'الإعدادات', '', 'set')]
    def link(ic, lb, cnt, key):
        on = ' class="on"' if key == active else ''
        c = '<span class="cnt">%s</span>' % cnt if cnt else ''
        return '<a%s><svg class="i"><use href="#%s"/></svg>%s%s</a>' % (on, ic, lb, c)
    main = "".join(link(*x) for x in items)
    sysm = "".join(link(*x) for x in sysitems)
    return ('<div class="a-side"><div class="lg"><div class="mk"><b>%s</b></div><div><h1>%s</h1><span>لوحة التحكم</span></div></div>'
            '<div class="grp">الرئيسية</div>%s<div class="grp">النظام</div>%s'
            '<div class="usr"><div class="av">م</div><div><b>محمد ع.</b><span>مدير المتجر</span></div></div></div>'
            % (t['mark'], t['name'], main, sysm))


def _top(t, title, crumb, search):
    return ('<div class="a-top"><div><h2>%s</h2><div class="crumb">%s</div></div><div class="sp"></div>'
            '<div class="srch"><svg class="i"><use href="#i-search"/></svg><b>%s</b></div>'
            '<div class="ic"><svg class="i"><use href="#i-bell"/></svg><span class="dot"></span></div>'
            '<div class="ic"><svg class="i"><use href="#i-gear"/></svg></div></div>' % (title, crumb, search))


def screen_seasons(t):
    ss = t['seasons']
    cards = ""
    for name, pct, frm, to, status, prog, daytxt, cnt, thumbs in ss:
        lb, cls = ST[status]
        th = "".join('<img src="img/%s.jpg">' % x for x in thumbs)
        cards += ('<div class="sea"><div class="t"><div><b>%s</b><span>%s → %s</span></div>'
                  '<span class="pc">%s%%<i>خصم</i></span></div>'
                  '<div class="bar2"><i style="width:%d%%"></i></div>'
                  '<div class="bl"><span>%s</span><span class="stt %s">%s</span></div>'
                  '<div class="ft"><div class="ths">%s</div><span class="cn">%s منتج</span></div></div>'
                  % (name, frm, to, pct, prog, daytxt, cls, lb, th, cnt))
    kp = [('i-tag', 'نشطة الآن', '2', '#E7F7EE', '#128C4A'),
          ('i-trend', 'حملات قادمة', '2', '#FFF4DA', '#A9761B'),
          ('i-check', 'منتهية', '2', '#EEF1F6', '#7A8698')]
    kps = "".join('<div class="skp"><span class="ic" style="background:%s;color:%s"><svg class="i"><use href="#%s"/></svg></span>'
                  '<div><b>%s</b><span>%s</span></div></div>' % (bg, cl, ic, val, lb) for ic, lb, val, bg, cl in kp)
    ex = "".join('<span class="ex">%s<svg class="i"><use href="#i-x"/></svg></span>' % x for x in t['excluded'])
    return ('<div class="dash">' + _side(t, 'seasons') +
            '<div class="a-main">' + _top(t, 'المواسم والخصومات', 'المنتجات · المواسم · 6 حملات', 'ابحث في الحملات…') +
            '<div class="a-body">'
            '<div class="skps">' + kps + '</div>'
            '<div class="a-row" style="align-items:flex-start;gap:12px">'
            '<div style="flex:1.72"><div class="sea-grid">' + cards + '</div></div>'
            '<div class="frm2"><div class="fld"><div class="fh"><svg class="i"><use href="#i-tag"/></svg>'
            '<b>جدولة خصم جديد</b></div></div>'
            '<div class="fld"><label>اسم الحملة</label><div class="inp">عروض الشتاء على المدفأات</div></div>'
            '<div class="fld"><label>نسبة الخصم <i>*</i></label><div class="inp">15 <span class="u">%</span></div></div>'
            '<div class="fld"><label>فترة الحملة <i>*</i></label><div class="two">'
            '<div class="inp"><span class="u">من</span> 20 ديسمبر 2026</div><div class="inp"><span class="u">إلى</span> 20 يناير 2027</div></div></div>'
            '<div class="fld sw"><div><b>يظهر تلقائي في المواعيد</b><span>الحملة بتتفعّل وتقف لوحدها في التواريخ اللي فوق</span></div>'
            '<span class="tgl on"><i></i></span></div>'
            '<div class="fld"><label>منتجات مستثناة</label><div class="exs">' + ex + '<span class="ex add">+ أضف منتج</span></div>'
            '<div style="font-size:9px;color:var(--a-mut);font-weight:700;margin-top:7px">المنتجات دي مش هتتأثر بالخصم</div></div>'
                        '<div class="btnrow"><div class="b1"><svg class="i"><use href="#i-check"/></svg>جدولة الحملة</div>'
            '<div class="b2">حفظ كمسودة</div></div>'
            '</div></div></div></div></div>')
