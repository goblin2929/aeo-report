# -*- coding: utf-8 -*-
"""Assemble the November 2026 GoFreight report HTML from frag_nov.pkl (jun = October prior, jul = November current)."""
import json, pickle, os
W='/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/'
fr = pickle.load(open(W+'frag_nov.pkl','rb'))
def f(n): return f"{round(n):,}"

CL_N,CL_J = fr['CL_JUN'],fr['CL_JUL']
NB_J,NB_N = fr['NB_J'],fr['NB_N']; nbsh_j=fr['nbsh_j']
d_tot=CL_J-CL_N; d_tot_p=d_tot/CL_N*100
d_nb=NB_J-NB_N; d_nb_p=d_nb/NB_N*100
TOT=fr['TOT']
ac_n,ac_j=TOT['jun_total_cit'],TOT['jul_total_cit']; ac_g=(ac_j-ac_n)/ac_n*100
AIS_N,AIS_J=fr['AIS_JUN'],fr['AIS_JUL']; ais_p=(AIS_J-AIS_N)/AIS_N*100
VIS_N,VIS_J=fr['VIS_JUN'],fr['VIS_JUL']
POS_N,POS_J=fr['POS_JUN'],fr['POS_JUL']; CTR_N,CTR_J=fr['CTR_JUN'],fr['CTR_JUL']
nbsh_n=fr['nbsh_n']; imp_p=(fr['IM_JUL']-fr['IM_JUN'])/fr['IM_JUN']*100
cit_p=ac_g
brand_n,brand_j=CL_N-NB_N,CL_J-NB_J; br_p=(brand_j-brand_n)/brand_n*100
def dcls(v): return 'up' if v>0 else ('down' if v<0 else '')
def sgn(v): return f"{'+' if v>0 else ''}{round(v):,}"
SUB=fr['SUBS']
glo_n,glo_j=SUB['Glossary']; blog_n,blog_j=SUB['Blog']
glo_p=(glo_j-glo_n)/glo_n*100; blog_p=(blog_j-blog_n)/blog_n*100
home_n,home_j=SUB['Homepage']; home_p=(home_j-home_n)/home_n*100
com_n=sum(SUB.get(k,(0,0))[0] for k in ('Product','Solutions','Pricing')); com_j=sum(SUB.get(k,(0,0))[1] for k in ('Product','Solutions','Pricing'))

# ---- November daily rates, country split, brand (gf_nov_extra.json) ----
EX=json.load(open(W+'gf_nov_extra.json'))
_d=EX['daily']
def rate(a,b):
    ks=[k for k in _d if a<=k<=b]; return sum(_d[k]['c'] for k in ks)/len(ks)
r_oct=rate('2026-10-01','2026-10-31'); r_pre=rate('2026-11-01','2026-11-09'); r_mid=rate('2026-11-10','2026-11-23'); r_end=rate('2026-11-24','2026-11-30')
_co,_cn=EX['country_oct'],EX['country_nov']
us_n,us_j=_co['usa']['c'],_cn['usa']['c']; us_p=(us_j-us_n)/us_n*100
usp_n,usp_j=_co['usa']['p'],_cn['usa']['p']
row_n=sum(v['c'] for v in _co.values())-us_n; row_j=sum(v['c'] for v in _cn.values())-us_j;row_p=(row_j-row_n)/row_n*100
_bo,_bn=EX['brandq_us_oct'].get('gofreight'),EX['brandq_us_nov'].get('gofreight')
gb_n,gb_j=_bo['c'],_bn['c']; gbp_n,gbp_j=_bo['p'],_bn['p']
ubr_n,ubr_j=sum(v['c'] for v in EX['brandq_us_oct'].values()),sum(v['c'] for v in EX['brandq_us_nov'].values())

# ---- GA4 by source ----
GS=json.load(open(W+'ga4_source_monthly.json'))
cg_m=GS['ChatGPT']; cg_oct,cg_nov=cg_m['202610'],cg_m['202611']
cg_best=all(cg_nov>=v for v in cg_m.values())
_GM=json.load(open(W+'ga4_ai_traffic.json'))['monthly']; ais_best=all(AIS_J>=v for v in _GM.values()); ais_sep=_GM['2026-09']
gem_n,gem_j=GS['Gemini']['202610'],GS['Gemini']['202611']
CGLP={x['page']:x for x in json.load(open(W+'ga4-chatgpt-lp.json'))}
pr_n,pr_j=CGLP['/pricing']['jun'],CGLP['/pricing']['jul']
rm=CGLP.get('/product/rate-management-quoting',{'jun':0,'jul':0}); rm_n,rm_j=rm['jun'],rm['jul']
hpc_n,hpc_j=CGLP['/']['jun'],CGLP['/']['jul']

# ---- weekly series reads ----
_wk=list(zip(fr['week_labels'],fr['clicks_tot']))
w_nov=[(l,c) for l,c in _wk if l.startswith('Nov') or l=='Oct 26']
peak_lbl,peak_wk=max(w_nov,key=lambda x:x[1]); last_lbl,last_wk=_wk[-1]
_ais=[(l,a) for l,a in zip(fr['week_labels'],fr['ais']) if a!='null']
ais_last_lbl,ais_last=_ais[-1]
exec(open(W+'aeo_text_nov.py').read())
def jsarr(a): return '['+','.join('null' if x=='null' else f'{x}' for x in a)+']'
week_labels_js='['+','.join(f'"{x}"' for x in fr['week_labels'])+']'

# ---- optional: GSC generative AI features section (needs Eki's two GSC UI exports) ----
exec(open(W+'title_test_section_nov.py').read())
tt_us_same=_pc(_tu['same_impr_day_before'],_tu['same_impr_day_after'])
exec(open(W+'scraper_note_nov.py').read())
genai_html=''; genai_js=''; genai_hook=''; genai_src=''
if os.path.exists(W+'gsc_genai_nov.json'):
    exec(open(W+'genai_section_nov.py').read())

HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>GoFreight AEO November 2026</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
<style>
  :root {{ --teal:#017d8e; --teal-d:#0e7490; --slate-9:#0f172a; --slate-7:#334155; --slate-5:#64748b; --slate-3:#cbd5e1; --slate-1:#f1f5f9; --green:#16a34a; --amber:#d97706; --red:#dc2626; }}
  * {{ box-sizing:border-box; }}
  body {{ font-family:-apple-system,BlinkMacSystemFont,'Inter','Segoe UI',system-ui,sans-serif; background:#fff; color:var(--slate-9); margin:0; padding:28px 36px; font-size:13.5px; line-height:1.45; }}
  .page {{ width:1280px; margin:0 auto; }}
  html {{ min-width:1320px; }}
  header {{ border-bottom:2px solid var(--teal); padding-bottom:12px; margin-bottom:18px; display:flex; justify-content:space-between; align-items:flex-end; }}
  header h1 {{ font-size:22px; margin:0; color:var(--slate-9); letter-spacing:-0.01em; }}
  header .meta {{ font-size:12px; color:var(--slate-5); text-align:right; }}
  header .meta strong {{ color:var(--slate-7); }}
  .hook {{ background:linear-gradient(90deg,#ecfeff 0%,#f0fdfa 100%); border-left:4px solid var(--teal); padding:12px 16px; border-radius:4px; margin-bottom:18px; font-size:14px; }}
  .hook strong {{ color:var(--teal-d); }}
  .kpi-row {{ display:grid; grid-template-columns:repeat(4,1fr); gap:14px; margin-bottom:16px; }}
  .kpi {{ border:1px solid var(--slate-3); border-radius:6px; padding:10px 14px; background:#fff; }}
  .kpi .label {{ font-size:11px; color:var(--slate-5); text-transform:uppercase; letter-spacing:0.04em; }}
  .kpi .val {{ font-size:20px; font-weight:700; color:var(--slate-9); margin-top:2px; }}
  .kpi .delta {{ font-size:12px; margin-top:2px; }}
  .delta.up {{ color:var(--green); }} .delta.down {{ color:var(--red); }} .delta.flat {{ color:var(--amber); }}
  .chart-row {{ display:grid; grid-template-columns:repeat(3,1fr); gap:14px; margin-bottom:22px; }}
  .chart-card {{ border:1px solid var(--slate-3); border-radius:6px; padding:12px 14px 10px; background:#fff; }}
  .chart-card h3 {{ font-size:13px; margin:0 0 2px; color:var(--slate-9); }}
  .chart-card .sub {{ font-size:11px; color:var(--slate-5); margin-bottom:8px; }}
  .chart-canvas-wrap {{ height:200px; position:relative; }}
  .chart-card .takeaway {{ margin-top:8px; font-size:11.5px; color:var(--slate-7); background:var(--slate-1); padding:6px 8px; border-radius:4px; }}
  .chart-card .takeaway b {{ color:var(--slate-9); }}
  section {{ margin-bottom:22px; }}
  section h2 {{ font-size:13px; margin:0 0 8px; color:var(--teal-d); text-transform:uppercase; letter-spacing:0.06em; border-bottom:1px solid var(--slate-3); padding-bottom:4px; }}
  .two-col {{ display:grid; grid-template-columns:1fr 1fr; gap:22px; }}
  table.t {{ width:100%; border-collapse:collapse; font-size:12px; background:#fff; }}
  table.t th {{ text-align:left; font-size:10.5px; text-transform:uppercase; letter-spacing:0.04em; color:var(--slate-5); border-bottom:1.5px solid var(--slate-3); padding:5px 8px; font-weight:600; }}
  table.t th.num, table.t td.num {{ text-align:right; font-variant-numeric:tabular-nums; }}
  table.t th.aeo, table.t td.aeo {{ background:#ecfeff; }}
  table.t th.aeo {{ color:var(--teal-d); }}
  table.t td {{ padding:5px 8px; border-bottom:1px solid var(--slate-1); color:var(--slate-7); }}
  table.t td:first-child {{ color:var(--slate-9); }}
  table.t tr.subtotal td {{ background:var(--slate-1); font-weight:700; color:var(--slate-9); border-top:1.5px solid var(--slate-3); }}
  table.t a {{ color:var(--teal-d); text-decoration:none; }}
  table.t a:hover {{ text-decoration:underline; }}
  .up {{ color:var(--green); }} .down {{ color:var(--red); }}
  .win-row td {{ background:#f0fdf4; }}
  .note {{ font-size:11px; color:var(--slate-5); margin-top:6px; }}
  .takeaway-box {{ margin-top:8px; font-size:11.5px; color:var(--slate-7); background:var(--slate-1); padding:8px 10px; border-radius:4px; }}
  .takeaway-box b {{ color:var(--slate-9); }}
  .takeaway-box.win {{ background:#f0fdf4; border-left:3px solid var(--green); }}
  .takeaway-box.watch {{ background:#fffbeb; border-left:3px solid var(--amber); }}
  .takeaway-box ul {{ margin:4px 0 0; padding-left:18px; }} .takeaway-box li {{ margin-bottom:3px; }}
  .focus-status {{ font-weight:700; font-size:11px; }} .focus-status.done {{ color:var(--green); }} .focus-status.progress {{ color:var(--amber); }}
  .prio-list {{ margin:0; padding-left:20px; }} .prio-list li {{ margin-bottom:6px; font-size:12.5px; }} .prio-list li b {{ color:var(--teal-d); }}
  .tag {{ display:inline-block; font-size:9.5px; font-weight:700; text-transform:uppercase; letter-spacing:0.04em; padding:1px 6px; border-radius:8px; margin-left:6px; vertical-align:middle; }}
  .tag.aeo {{ background:#ecfeff; color:var(--teal-d); border:1px solid #a5f3fc; }}
  .tag.content {{ background:#f0fdf4; color:var(--green); border:1px solid #bbf7d0; }}
  .tag.technical {{ background:#fffbeb; color:var(--amber); border:1px solid #fde68a; }}
  .tag.product {{ background:#eef2ff; color:#4338ca; border:1px solid #c7d2fe; }}
  footer {{ margin-top:16px; font-size:10.5px; color:var(--slate-5); text-align:center; border-top:1px solid var(--slate-3); padding-top:6px; }}
  @media print {{ body {{ padding:16px 20px; font-size:11.5px; }} .chart-canvas-wrap {{ height:160px; }} header h1 {{ font-size:18px; }} }}
</style>
</head>
<body>
<div class="page">
  <header>
    <div>
      <h1>AEO Monthly Report: November 2026</h1>
      <div style="font-size:11px; color:var(--slate-5); margin-top:2px;">November vs October 2026 monthly review · GoFreight ↔ Novastacks</div>
    </div>
    <div class="meta">
      <div><strong>December 9, 2026</strong></div>
      <div>Monthly tables: Nov 1 to 30 vs Oct 1 to 31 · Weekly trends: Jan 5 to Nov 23 (last full week)</div>
      <div>GSC filtered to gofreight.com (support / api / archive subdomains excluded)</div>
    </div>
  </header>

  <div class="hook">
    <strong>Headline:</strong> November clicks fell <strong>{d_tot_p:+.1f}% to {f(CL_J)}</strong>, and the cause is <strong>Google's November 2026 core update</strong> (rolled out 10 to 24 November). Before the update November was running ahead of October: <strong>{r_pre:.0f} clicks a day from 1 to 9 November</strong> against {r_oct:.0f} a day in October. During the rollout clicks fell to <strong>{r_mid:.0f} a day</strong>, and to {r_end:.0f} a day in the last week of the month, which was also the US Thanksgiving week. The loss sits in <strong>shipper education pages</strong> (Incoterms, customs and shipping basics), where Google now favours carriers such as DHL and FedEx, reference sites, and the rule owners (ICC for Incoterms, CBP for customs) in its AI answers, and in the <strong>US market ({us_p:+.1f}%)</strong>. Pages written for forwarders and the product and solution pages held up best. AI traffic moved the other way: <strong>AI referred sessions rose {ais_p:+.1f}% to {f(AIS_J)}, the highest month of 2026</strong>, with ChatGPT at {f(cg_nov)} sessions, its best month, and the pricing page now a ChatGPT landing page ({f(pr_n)} to {f(pr_j)} sessions). {vis_hook} {genai_hook}All 30 November items are live, and a 20 page title test started on 30 November: in its first six days the 20 pages kept their US impressions on existing queries ({tt_us_same:+.0f}%). A Search Console anomaly raised across the SEO community adds extra impressions outside the US from late November; we flag it below and read rankings on US data.
  </div>

  <div class="kpi-row">
    <div class="kpi"><div class="label">Total Clicks · November</div><div class="val">{f(CL_J)}</div>
      <div class="delta {dcls(d_tot)}">{sgn(d_tot)} ({d_tot_p:+.1f}%) vs October</div>
      <div class="delta" style="color:var(--slate-7);">per day: {r_pre:.0f} (1 to 9 Nov) · {r_mid:.0f} (10 to 23 Nov) · {r_end:.0f} (24 to 30 Nov)</div></div>
    <div class="kpi"><div class="label">Non Brand Clicks · November</div><div class="val">{f(NB_J)}</div>
      <div class="delta {dcls(d_nb)}">{sgn(d_nb)} ({d_nb_p:+.1f}%) MoM · {nbsh_j:.1f}% of clicks</div></div>
    <div class="kpi"><div class="label">AI Sessions · November (GA4)</div><div class="val">{f(AIS_J)}</div>
      <div class="delta {dcls(AIS_J-AIS_N)}">{ais_p:+.1f}% vs October {f(AIS_N)} · ChatGPT {f(cg_oct)} to {f(cg_nov)}</div>
      <div class="delta up" style="font-weight:600;">highest month of 2026</div></div>
    <div class="kpi"><div class="label">AI Visibility · November (WorkDuo)</div><div class="val">{VIS_J:.1f}%</div>
      <div class="delta {dcls(VIS_J-VIS_N)}">{VIS_J-VIS_N:+.1f} pts vs October · citations {cit_p:+.1f}% ({f(ac_n)} to {f(ac_j)})</div></div>
  </div>

  <div class="chart-row">
    <div class="chart-card">
      <h3>① Total Clicks vs Non Brand Clicks (Weekly)</h3>
      <div class="sub">GSC gofreight.com, date dimension · non brand = total minus brand regex queries</div>
      <div class="chart-canvas-wrap"><canvas id="chart1"></canvas></div>
      <div class="takeaway"><b>Read:</b> {chart1_read}</div>
    </div>
    <div class="chart-card">
      <h3>② AEO Visibility · Non Brand by Engine (Weekly)</h3>
      <div class="sub">WorkDuo · 28 non brand questions across the buying journey; share of answers that name GoFreight, per engine</div>
      <div class="chart-canvas-wrap"><canvas id="chart2"></canvas></div>
      <div class="takeaway"><b>Read:</b> {vis_read}</div>
    </div>
    <div class="chart-card">
      <h3>③ AI Traffic Sessions (Weekly · GA4)</h3>
      <div class="sub">GA4 property 373075091, sessionSource matching AI platforms (chatgpt, perplexity, gemini, claude, copilot)</div>
      <div class="chart-canvas-wrap"><canvas id="chart3"></canvas></div>
      <div class="takeaway"><b>Read:</b> AI sessions were <b>{f(AIS_J)} in November ({ais_p:+.1f}%)</b>, the highest month of 2026 (September {f(ais_sep)}, October {f(AIS_N)}). ChatGPT recovered after October's tracking gap and reached <b>{f(cg_nov)} sessions</b>, its best month; Gemini eased {f(gem_n)} to {f(gem_j)}. The core update cut Google clicks, but visits from AI assistants kept growing (see the deep dive below).</div>
    </div>
  </div>

  <div class="two-col">
    <section>
      <h2>November: What Was Done</h2>
      <table class="t">
        <thead><tr><th>#</th><th>Initiative</th><th>Status</th></tr></thead>
        <tbody>
          <tr><td colspan="3" style="background:var(--slate-1);font-weight:700;color:var(--teal-d);">Related SEO and AEO topics</td></tr>
          <tr><td class="num">1</td><td><b>November content batch: 30 of 30 live.</b> 13 solution and product pages updated (2 to 26 Nov); 14 blog and glossary pages on 12 Nov (13 refreshes and the new <a href="https://gofreight.com/blog/freight-booking-software" target="_blank">freight booking software</a> guide); the <a href="https://gofreight.com/blog/best-customs-brokerage-software" target="_blank">customs brokerage software</a> list on 27 Nov; the <a href="https://gofreight.com/glossary/air-waybill.html" target="_blank">air waybill</a> and AMS filing glossary pages on 30 Nov.</td><td><span class="focus-status done">DONE</span></td></tr>
          <tr><td class="num">2</td><td><b>Refreshed the pages AI answers stopped citing</b> (November #17 to #23): logistics CRM, NVOCC software, customs brokerage software, transparent freight software pricing, TMS software guide, what is TMS and the customer portal guide. Each page now answers the AI Overview question it lost directly, with GoFreight named where it fits.</td><td><span class="focus-status done">DONE</span></td></tr>
          <tr><td class="num">3</td><td><b>Core update analysis</b> (17, 23 and 30 Nov): which page types, markets and queries lost, and who replaced GoFreight in the US results. Summary in the core update section below.</td><td><span class="focus-status done">DONE</span></td></tr>
          <tr><td class="num">4</td><td><b>20 page title test live (30 Nov).</b> Titles and headings on 20 of the pages hit hardest now use the wording searchers use (for example "Incoterms 2020", the edition ICC publishes, instead of "Incoterms 2026"), with accuracy fixes and FAQ markup on 12 pages. Early read in the title test section below; full read after 4 January.</td><td><span class="focus-status done">DONE</span></td></tr>
          <tr><td class="num">5</td><td><b>2027 technology report</b>: GoFreight's platform data received (Kyle, 11 to 17 Nov), first full draft written on 23 Nov, follow up data questions sent.</td><td><span class="focus-status progress">IN PROGRESS</span></td></tr>
          <tr><td class="num">6</td><td><b>Outreach to sources that name competitors but not GoFreight</b>: 10 priority domains selected, pages checked live, outreach emails written.</td><td><span class="focus-status progress">IN PROGRESS</span></td></tr>
        </tbody>
      </table>
      <div class="takeaway-box" style="margin-top:10px;"><b>Effect visible in the data:</b> the <a href="https://gofreight.com/glossary/standard-carrier-alpha-code" target="_blank">SCAC code</a> glossary page, refreshed on 12 Nov, grew from 17 to 68 clicks; product and solution pages gained impressions (+30% and +41%) while their clicks stay small ({f(com_n)} to {f(com_j)} including pricing); the pages refreshed for AI citations are read in the AEO section.</div>
    </section>

    <section>
      <h2>December 2026: Next Action Items &amp; Priorities</h2>
      <ol class="prio-list">
        <li><b>[Content] Publish the 2027 technology report</b>: finish the draft with GoFreight's remaining answers; target publication in mid December 2026.<span class="tag content">Content</span><span class="tag aeo">AEO</span></li>
        <li><b>[Content] December batch for forwarders and customs brokers</b>: 28 drafts delivered on 8 Dec (for example IEEPA tariff refunds, importer of record and CBP Form 5106, customs bonds, foreign trade zones, in bond shipments, CBP Form 7501, arrival notices, freight claims and rolled cargo), plus the Customs Management product page. These are problems a forwarder or broker handles for a customer, the kind of page the core update hurt least. All 30 December items, with their status and draft links, are in the <a href="https://docs.google.com/spreadsheets/d/1D7MDm4_4HpuIfjUe2CBTYat2AoTWRFLK2XgGBI8gpUc/edit#gid=1223294981&amp;range=A393:N422" target="_blank">Content Delivery Tracker (December rows)</a>.<span class="tag content">Content</span><span class="tag aeo">AEO</span></li>
        <li><b>[SEO] Read the title test</b>: impressions, clicks, position and CTR of the 20 test pages, 8 Dec to 4 Jan against 16 to 29 Nov (US and all countries), then roll out what worked to the other affected pages.<span class="tag content">Content</span></li>
        <li><b>[Technical] Brand results page for "gofreight"</b>: if <code>id-stage.core.gofreight.co</code> is a GoFreight staging login, add a noindex tag or a login wall so it leaves Google; keep the LinkedIn and YouTube profiles current, as the AI Overview quotes them.<span class="tag technical">Technical</span></li>
      </ol>
      <div class="takeaway-box watch" style="margin-top:8px;"><b>Watch: brand search "gofreight" in the US.</b> US clicks on the exact query "gofreight" fell from <b>{f(gb_n)} to {f(gb_j)}</b>, and its monthly average position moved from <b>{gbp_n:.1f} to {gbp_j:.1f}</b>. The change starts on 13 November, on desktop only: on many days the average sits between 7 and 34, which pulls the month down even though most searches still show GoFreight first. Ahrefs' US capture of the results page (checked 9 Dec) still shows the GoFreight homepage first with five sitelinks, so this is not a lost top spot. What is new since 25 October is a Google AI Overview about GoFreight below the People also ask box, which cites gofreight.com next to LinkedIn, YouTube, a company data profile and a Google Play app from a different company called GoFreight, and a login page titled "Login | GoFreight" on <code>id-stage.core.gofreight.co</code>, now 6th and without a noindex tag. More of the page answers the brand search before the homepage link, which fits fewer clicks at the same rank.</div>
    </section>
  </div>

  <section>
    <h2>Query Segment Breakdown (November vs October)</h2>
    <table class="t"><thead>
      <tr><th>Segment</th><th class="num">October Clicks</th><th class="num">November Clicks</th><th class="num">Click Δ</th><th class="num">Δ %</th><th class="num">October Impr</th><th class="num">November Impr</th><th class="num">Impr Δ</th></tr>
    </thead><tbody>
      {fr['seg']}
    </tbody></table>
    <div class="takeaway-box"><b>Read:</b> Non branded clicks fell <b>{d_nb_p:+.1f}% ({sgn(d_nb)})</b>, in line with the core update losses on education pages. Branded clicks fell {br_p:+.1f}% ({f(brand_n)} to {f(brand_j)}), mostly brand searches from the US ({f(ubr_n)} to {f(ubr_j)}; see the watch box above). Impressions fell {imp_p:+.1f}% and the average position moved from {POS_N:.1f} to {POS_J:.1f}. Non branded is still <b>{nbsh_j:.1f}% of all clicks</b>. Brand rows are measured on the full property (query dimension); non brand is derived as total minus brand.</div>
  </section>

  <section>
    <h2>November 2026 Core Update: What Lost and What Held</h2>
    <div class="two-col" style="align-items:start;">
      <div>
        <table class="t"><thead>
          <tr><th>Page type (blog and glossary)</th><th class="num">Pages</th><th class="num">Clicks before</th><th class="num">Clicks after</th><th class="num">Δ %</th></tr>
        </thead><tbody>
          <tr><td>Shipping basics (container sizes, transit times, delays, tracking)</td><td class="num">14</td><td class="num">324</td><td class="num">74</td><td class="num down">-77%</td></tr>
          <tr><td>Customs and trade compliance guides</td><td class="num">15</td><td class="num">490</td><td class="num">126</td><td class="num down">-74%</td></tr>
          <tr><td>Incoterms guides (FCA, FOB, EXW, DDU)</td><td class="num">5</td><td class="num">525</td><td class="num">170</td><td class="num down">-68%</td></tr>
          <tr><td>Incoterms glossary pages</td><td class="num">4</td><td class="num">332</td><td class="num">156</td><td class="num down">-53%</td></tr>
          <tr><td>Terminal tracking glossary pages</td><td class="num">6</td><td class="num">335</td><td class="num">168</td><td class="num down">-50%</td></tr>
          <tr><td>Software lists and comparisons</td><td class="num">18</td><td class="num">138</td><td class="num">76</td><td class="num down">-45%</td></tr>
          <tr><td>Market news, routes and rankings</td><td class="num">13</td><td class="num">337</td><td class="num">230</td><td class="num down">-32%</td></tr>
          <tr><td>Forwarder business and operations</td><td class="num">21</td><td class="num">300</td><td class="num">220</td><td class="num down">-27%</td></tr>
          <tr><td>Shipping terms glossary (SCAC, B/L, AWB, demurrage); without the refreshed SCAC page 118 to 110</td><td class="num">12</td><td class="num">126</td><td class="num">172</td><td class="num up">+37%</td></tr>
        </tbody></table>
        <p class="note">Before = 19 Oct to 1 Nov (14 days); after = 16 to 22 Nov (7 days, doubled to compare like for like), the last week of the rollout. Pages with at least 4 clicks before. The US Thanksgiving days (26 to 29 Nov) are left out.</p>
      </div>
      <div>
        <div class="takeaway-box" style="margin-top:0;"><b>What the update changed:</b>
          <ul>
            <li><b>Shipper and importer education lost most</b> (64 pages, 2,243 to 940 clicks, -58%), while pages for forwarders lost less (40 pages, 445 to 306, -31%). Product, solution and company pages grew 68 to 82 (+21%).</li>
            <li><b>The US was hit hardest</b>: US clicks fell {us_p:+.1f}% for the month ({f(us_n)} to {f(us_j)}) against {row_p:+.1f}% in the rest of the world ({f(row_n)} to {f(row_j)}).</li>
            <li><b>Who replaced GoFreight in the US results:</b> for "fca incoterms", "exw meaning" and "how long does customs clearance take" GoFreight dropped out of the US top 10 and out of the AI Overview. DHL and FedEx entered on "fca incoterms", Investopedia on "exw meaning" and short answer sites on the customs question, and the AI Overviews now cite the rule owners (ICC Academy for Incoterms, CBP for customs).</li>
            <li><b>Refreshed and untouched pages fell alike</b> (both -63% on the blog), so the update judged the topic and the site, not the recent edits. New pages we wrote for forwarders fell only 15%.</li>
          </ul>
        </div>
        <div class="takeaway-box win"><b>What we are doing about it:</b> the 20 page title test aligns titles with the wording searchers use, and the December batch moves new content to forwarder and customs broker problems, where GoFreight is the natural source.</div>
      </div>
    </div>
  </section>
{note_html}
{tt_html}
{genai_html}
  <section>
    <h2>Subfolder Performance (November vs October), with AI Citation Coverage</h2>
    <table class="t"><thead>
      <tr><th>Subfolder</th><th class="num">October Clicks</th><th class="num">November Clicks</th><th class="num">Click Δ</th><th class="num">Δ %</th><th class="num">October Impr</th><th class="num">November Impr</th><th class="num aeo">Pages Cited · October</th><th class="num aeo">Pages Cited · November</th></tr>
    </thead><tbody>
      {fr['sub']}
    </tbody></table>
    <p class="note">Totals reflect the primary gofreight.com property (support / api / archive subdomains excluded per the filter). <b>Pages Cited by AI</b> = distinct pages cited as a source by ChatGPT, Perplexity, or Google AI in WorkDuo-tracked responses that month, shown as <i>pages (total citations)</i>.</p>
    <div class="takeaway-box"><b>Read:</b> {sub_read}</div>
  </section>

  <section>
    <h2>Top 30 Pages by Clicks (November vs October), with AI Citations per Page</h2>
    <table class="t"><thead>
      <tr><th>#</th><th>Page</th><th>NovaStacks Work</th><th class="num">October Clicks</th><th class="num">November Clicks</th><th class="num">Δ Clicks</th><th class="num">November Impr</th><th class="num aeo">AI Citations · October</th><th class="num aeo">AI Citations · November</th></tr>
    </thead><tbody>
      {fr['top30']}
    </tbody></table>
    <p class="note"><b>NovaStacks Work</b> flags each blog / glossary page from the content delivery tracker: <span style="background:#eafaf0;color:#15803d;padding:1px 5px;border-radius:4px;font-size:11px;font-weight:600">🆕 NS · Created</span> = a new NovaStacks article (month it went live), <span style="background:#e6f4f1;color:#0f766e;padding:1px 5px;border-radius:4px;font-size:11px;font-weight:600">🔄 NS · Updated</span> = an existing page NovaStacks last refreshed (latest update month; hover for the exact date). Pages with no flag are legacy GoFreight content NovaStacks has not touched. <b>AI Citations</b> = WorkDuo-tracked AI responses citing this page as a source in the month.</p>
  </section>

  <section>
    <h2>Top 15 Most Cited Pages by AI: A Different List Than the Click Winners</h2>
    <table class="t"><thead>
      <tr><th>#</th><th>Page</th><th>NovaStacks Work</th><th class="num aeo">AI Citations · October</th><th class="num aeo">AI Citations · November</th><th class="num">Δ</th><th class="num">November Clicks</th><th class="num">In Click Top 30?</th></tr>
    </thead><tbody>
      {fr['top15']}
    </tbody></table>
    <p class="note">The 15 pages with the most AI citations in November, ordered by the change vs October (biggest gainers first).</p>
    {top15_read}
  </section>

  <section>
    <h2>Core Keyword Tracking (placeholder, replaced by apply_core17_nov.py)</h2>
  </section>

  <section>
    <h2>AI Traffic Deep Dive: ChatGPT Has Its Best Month, Pricing Becomes a Landing Page</h2>
    <p class="note" style="margin-bottom:8px;">AI referred sessions went from {f(AIS_N)} (October) to {f(AIS_J)} (November), <b>{ais_p:+.1f}%</b>. This section shows <b>which engines and which pages</b> moved. The source table sums sessions per AI source, so its total can differ by a few sessions from the monthly total.</p>
    <div class="two-col" style="align-items:start;">
      <div>
        <table class="t"><thead>
          <tr><th>AI Source</th><th class="num">October</th><th class="num">November</th><th class="num">Δ</th></tr>
        </thead><tbody>
          {fr['src']}
        </tbody></table>
        <div class="takeaway-box win" style="margin-top:8px;"><b>ChatGPT is back and above its September high.</b> ChatGPT sessions went from {f(cg_oct)} to <b>{f(cg_nov)}</b>, above September's {f(cg_m['202609'])}, after the October tracking gap (8 to 15 Oct, when ChatGPT links lost their source tag) was fixed. Gemini ({f(gem_n)} to {f(gem_j)}), Perplexity, Claude and Copilot were lower; ChatGPT now brings about {cg_nov/AIS_J*100:.0f}% of all AI sessions.</div>
      </div>
      <div>
        <table class="t"><thead>
          <tr><th>ChatGPT landing pages that gained sessions</th><th class="num">October</th><th class="num">November</th><th class="num">Δ</th></tr>
        </thead><tbody>
          {fr['lp_gain']}
        </tbody></table>
        <table class="t" style="margin-top:10px;"><thead>
          <tr><th>ChatGPT landing pages that lost sessions</th><th class="num">October</th><th class="num">November</th><th class="num">Δ</th></tr>
        </thead><tbody>
          {fr['lp_drop']}
        </tbody></table>
      </div>
    </div>
    {lp_read}
  </section>

  <section>
    <h2>AEO Metrics: Month over Month</h2>
    <table class="t"><thead>
      <tr><th>Metric</th><th class="num">October 2026</th><th class="num">November 2026</th><th class="num">Change</th><th>Source</th></tr>
    </thead><tbody>
      {fr['aeo']}
    </tbody></table>
    <p class="note">AI Platform Sessions from GA4 direct (property 373075091). AI Visibility (non brand) from the WorkDuo API. Pages Cited / Total Citations recounted from the WorkDuo API (occurrence count, 28 non brand + 11 branded prompt panel, project cmhk59aw9001mlo33c3t8n3rj).</p>
    {aeo_box}
  </section>

  <footer>
    Sources: GSC (sc-domain:gofreight.com, date-dim for totals; page-dim for page/subfolder; page filter = gofreight.com, subdomains excluded; US market core keywords filtered country=usa, main page per keyword) · WorkDuo project cmhk59aw9001mlo33c3t8n3rj (28 non-brand prompts for visibility; all prompt citations occurrence-recounted from /responses API) · GA4 property 373075091 (AI-referral sessions + source/landing-page analysis) · Core update windows and page types from the NovaStacks core update analysis of 30 Nov 2026 (GSC, Ahrefs US results pages) {genai_src}· Generated 2026-12-09
  </footer>
</div>

<script>
const fmt = (n) => n===null?'n/a':n.toLocaleString();
const weekLabels = {week_labels_js};
const clicks   = {jsarr(fr['clicks_tot'])};
const nbClicks = {jsarr(fr['clicks_nb'])};
const chatGpt    = {jsarr(fr['chat'])};
const perplexity = {jsarr(fr['perp'])};
const googleAi   = {jsarr(fr['goog'])};
const aiSessions = {jsarr(fr['ais'])};

new Chart(document.getElementById('chart1'), {{ type:'line', data:{{ labels:weekLabels, datasets:[
  {{label:'Total clicks', data:clicks, borderColor:'#94a3b8', backgroundColor:'rgba(148,163,184,0.08)', borderWidth:2, borderDash:[4,3], tension:0.25, fill:false, pointRadius:2, pointBackgroundColor:'#94a3b8'}},
  {{label:'Non brand clicks', data:nbClicks, borderColor:'#017d8e', backgroundColor:'rgba(1,125,142,0.12)', borderWidth:2.8, tension:0.25, fill:true, pointRadius:2.5, pointBackgroundColor:'#017d8e'}}
]}}, options:{{responsive:true, maintainAspectRatio:false, plugins:{{legend:{{position:'bottom',labels:{{font:{{size:10}},boxWidth:14,padding:6}}}}, tooltip:{{callbacks:{{label:(c)=>`${{c.dataset.label}}: ${{fmt(c.parsed.y)}}`}}}}}}, scales:{{y:{{beginAtZero:true,ticks:{{font:{{size:10}},callback:(v)=>v.toLocaleString()}},grid:{{color:'#f1f5f9'}}}}, x:{{ticks:{{font:{{size:10}},maxRotation:0,autoSkip:true,maxTicksLimit:8}},grid:{{display:false}}}}}}}}}});

new Chart(document.getElementById('chart2'), {{ type:'line', data:{{ labels:weekLabels, datasets:[
  {{label:'Google AI Overview', data:googleAi, borderColor:'#0891b2', backgroundColor:'rgba(8,145,178,0.08)', borderWidth:2.2, tension:0.3, pointRadius:1.8}},
  {{label:'Perplexity', data:perplexity, borderColor:'#16a34a', backgroundColor:'rgba(22,163,74,0.08)', borderWidth:2.2, tension:0.3, pointRadius:1.8}},
  {{label:'ChatGPT', data:chatGpt, borderColor:'#d97706', backgroundColor:'rgba(217,119,6,0.08)', borderWidth:2.2, tension:0.3, pointRadius:1.8}}
]}}, options:{{responsive:true, maintainAspectRatio:false, plugins:{{legend:{{position:'bottom',labels:{{font:{{size:10}},boxWidth:10,padding:6}}}}, tooltip:{{callbacks:{{label:(c)=>`${{c.dataset.label}}: ${{c.parsed.y.toFixed(1)}}%`}}}}}}, scales:{{y:{{beginAtZero:true,max:50,ticks:{{font:{{size:10}},callback:(v)=>v+'%'}},grid:{{color:'#f1f5f9'}}}}, x:{{ticks:{{font:{{size:10}},maxRotation:0,autoSkip:true,maxTicksLimit:8}},grid:{{display:false}}}}}}}}}});

new Chart(document.getElementById('chart3'), {{ type:'line', data:{{ labels:weekLabels, datasets:[
  {{label:'AI sessions', data:aiSessions, borderColor:'#7c3aed', backgroundColor:'rgba(124,58,237,0.15)', borderWidth:2.5, tension:0.3, fill:true, pointRadius:2.5, pointBackgroundColor:'#7c3aed', spanGaps:false}}
]}}, options:{{responsive:true, maintainAspectRatio:false, plugins:{{legend:{{display:false}}, tooltip:{{callbacks:{{label:(c)=>`${{c.parsed.y}} AI sessions`}}}}}}, scales:{{y:{{beginAtZero:true,suggestedMax:150,ticks:{{stepSize:25,font:{{size:10}}}},grid:{{color:'#f1f5f9'}}}}, x:{{ticks:{{font:{{size:10}},maxRotation:0,autoSkip:true,maxTicksLimit:8}},grid:{{display:false}}}}}}}}}});
{genai_js}
</script>
</body>
</html>'''
for outdir in ['/Users/ekiriandra/seo-projects/novastacks/clients/gofreight/output/reports','/Users/ekiriandra/seo-projects/aeo-report']:
    open(outdir+'/gofreight_november_2026_report.html','w',encoding='utf-8').write(HTML)
print('WROTE gofreight_november_2026_report.html len',len(HTML))
