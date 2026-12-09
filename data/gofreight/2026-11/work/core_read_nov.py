# Core keyword "Read" box for November (numbers from gf_core17_allpages.json and gf_homepage_kw_daily_us.json)
_HD=json.load(open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/gf_homepage_kw_daily_us.json'))
def _avg(kw,a,b):
    x=[v for k,v in _HD[kw].items() if a<=k<=b]; i=sum(v[0] for v in x); return sum(v[0]*v[1] for v in x)/i
def _m(kw,m):
    r=main(kw,m); return f"{r['pos']:.1f}"
_ffs=[_avg('freight forwarding software',a,b) for a,b in [('2026-10-15','2026-10-28'),('2026-10-29','2026-11-09'),('2026-11-10','2026-11-23'),('2026-11-24','2026-12-06')]]
core_read=(f'''<div class="takeaway-box" style="margin-top:8px;"><b>Read: the homepage terms slipped after the late October redesign and fell further in the core update.</b> '''
  f'''The homepage forwarding terms left the top 2: “freight forwarding software” <b>{_m('freight forwarding software','oct')} → {_m('freight forwarding software','nov')}</b>, “freight forwarder software” <b>{_m('freight forwarder software','oct')} → {_m('freight forwarder software','nov')}</b> and “air freight forwarding software” <b>{_m('air freight forwarding software','oct')} → {_m('air freight forwarding software','nov')}</b>. '''
  f'''By period, “freight forwarding software” averaged <b>{_ffs[0]:.1f}</b> from 15 to 28 Oct, <b>{_ffs[1]:.1f}</b> from 29 Oct (the homepage redesign) to 9 Nov, <b>{_ffs[2]:.1f}</b> during the core update (10 to 23 Nov) and <b>{_ffs[3]:.1f}</b> from 24 Nov to 6 Dec. '''
  f'''The live homepage, checked on 9 Dec, again shows a visible FAQ and keeps “Freight Forwarding Software” in its title. '''
  f'''One gain: the <a href="https://gofreight.com/solutions/ocean-freight" target="_blank">ocean freight solution page</a>, updated on 3 Nov, is now the main page for “ocean freight management software” at <b>{_m('ocean freight management software','nov')}</b> (the homepage was at {_m('ocean freight management software','oct')} in October).</div>''')
