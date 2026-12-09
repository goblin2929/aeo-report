# Core keyword "Read" box for November (numbers from gf_core17_allpages.json and gf_homepage_kw_daily_us.json)
_HD=json.load(open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/gf_homepage_kw_daily_us.json'))
def _avg(kw,a,b):
    x=[v for k,v in _HD[kw].items() if a<=k<=b]; i=sum(v[0] for v in x); return sum(v[0]*v[1] for v in x)/i
def _m(kw,m):
    r=main(kw,m); return f"{r['pos']:.1f}"
_ffs=[_avg('freight forwarding software',a,b) for a,b in [('2026-10-15','2026-10-28'),('2026-10-29','2026-11-09'),('2026-11-10','2026-11-23'),('2026-11-24','2026-12-06')]]
core_read=(f'''<div class="takeaway-box" style="margin-top:8px;"><b>Read: in Search Console, the homepage terms slipped after the late October redesign and fell further in the core update; the live check below shows the real positions held up much better.</b> '''
  f'''The homepage forwarding terms left the top 2: “freight forwarding software” <b>{_m('freight forwarding software','oct')} → {_m('freight forwarding software','nov')}</b>, “freight forwarder software” <b>{_m('freight forwarder software','oct')} → {_m('freight forwarder software','nov')}</b> and “air freight forwarding software” <b>{_m('air freight forwarding software','oct')} → {_m('air freight forwarding software','nov')}</b>. '''
  f'''By period, “freight forwarding software” averaged <b>{_ffs[0]:.1f}</b> from 15 to 28 Oct, <b>{_ffs[1]:.1f}</b> from 29 Oct (the homepage redesign) to 9 Nov, <b>{_ffs[2]:.1f}</b> during the core update (10 to 23 Nov) and <b>{_ffs[3]:.1f}</b> from 24 Nov to 6 Dec. '''
  f'''The live homepage, checked on 9 Dec, again shows a visible FAQ and keeps “Freight Forwarding Software” in its title. '''
  f'''One gain: the <a href="https://gofreight.com/solutions/ocean-freight" target="_blank">ocean freight solution page</a>, updated on 3 Nov, is now the main page for “ocean freight management software” at <b>{_m('ocean freight management software','nov')}</b> (the homepage was at {_m('ocean freight management software','oct')} in October).</div>''')
# Live US check (Nightwatch, 9 Dec, Eki) vs GSC US desktop averages
f=lambda n:f"{round(n):,}"
_KD=json.load(open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/gf_core_kw_us_daily_device.json'))
def _dk(kw,a,b,dev='DESKTOP'):
    x=[r for r in _KD[kw] if r['dev']==dev and a<=r['d']<=b]; i=sum(r['i'] for r in x); return sum(r['p']*r['i'] for r in x)/i, i, sum(r['c'] for r in x)
_f1=_dk('freight forwarding software','2026-11-24','2026-12-06'); _m1=_dk('freight management software','2026-11-24','2026-12-06')
_f0=_dk('freight forwarding software','2026-10-15','2026-10-28')
core_read+=(f'''<div class="takeaway-box watch" style="margin-top:8px;"><b>Live check: the homepage ranks far better than the Search Console averages suggest.</b> '''
  f'''A US search in Nightwatch on 9 Dec shows GoFreight as the <b>first organic result for “freight forwarding software”</b>, right after the ads and the AI Overview, and the AI Overview names GoFreight first. For “freight management software” the homepage is <b>about 7th</b>. '''
  f'''Search Console's US desktop average for the same searches, 24 Nov to 6 Dec, is {_f1[0]:.0f} and {_m1[0]:.0f}. These searches bring almost no clicks at any position ({int(_f1[2])} desktop clicks from {f(_f1[1])} impressions on “freight forwarding software” in those 13 days, and {int(_f0[2])} from {f(_f0[1])} in mid October, when the homepage was in the top 2), which suggests most of their impressions come from automated rank checks rather than buyers. '''
  f'''This matches the Search Console anomaly in the note above, so for the commercial terms we confirm positions with live checks.</div>
    <div class="serp-figs" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin-top:12px;align-items:start;">
      <figure style="margin:0;"><a href="assets/gofreight-2026-11/nightwatch-us-freight-forwarding-software.jpg" target="_blank"><img src="assets/gofreight-2026-11/nightwatch-us-freight-forwarding-software.jpg" alt="US Google results for freight forwarding software: ads, then an AI Overview naming GoFreight first, then GoFreight as the first organic result" style="width:100%;height:auto;border:1px solid #d0d7de;border-radius:6px;" loading="lazy"></a>
        <figcaption class="note" style="margin-top:6px;"><b>“freight forwarding software”</b> (US): two ads, the AI Overview that lists GoFreight first for small to mid size forwarders, then gofreight.com as the first organic result.</figcaption></figure>
      <figure style="margin:0;"><a href="assets/gofreight-2026-11/nightwatch-us-freight-management-software.jpg" target="_blank"><img src="assets/gofreight-2026-11/nightwatch-us-freight-management-software.jpg" alt="US Google results for freight management software: GoFreight homepage about seventh among organic results" style="width:100%;height:auto;border:1px solid #d0d7de;border-radius:6px;" loading="lazy"></a>
        <figcaption class="note" style="margin-top:6px;"><b>“freight management software”</b> (US): mostly trucking and broker TMS vendors and lists; gofreight.com is about the 7th organic result.</figcaption></figure>
    </div>
    <p class="note" style="margin-top:6px;">US search results from Nightwatch, 9 Dec 2026. Click an image to see it full size.</p>''')
