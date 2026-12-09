# November narrative blocks. Non-WorkDuo blocks first; WorkDuo blocks below read wd_nov.json.
_G=json.load(open(W+'gofreight-nov-data.json'))
_wkm={w['week']:w for w in _G['weekly']}
_w=lambda d:_wkm[d]['total']
_ytd_max=max(w['total'] for w in _G['weekly'] if w['week']<='2026-11-23')
chart1_read=(f"Weekly clicks reached <b>{f(_w('2026-11-02'))} in the week of Nov 2</b>"
  f"{', the best week of 2026' if _w('2026-11-02')==_ytd_max else ''}, then fell for three weeks as the core update rolled out: "
  f"{f(_w('2026-11-09'))} (week of Nov 9), {f(_w('2026-11-16'))} (Nov 16) and <b>{f(_w('2026-11-23'))} in the week of Nov 23</b>, which was also the US Thanksgiving week. "
  f"Non brand clicks were <b>{f(NB_J)} ({d_nb_p:+.1f}% MoM)</b>, {nbsh_j:.1f}% of all clicks. Impressions fell {imp_p:+.1f}% and the average position moved from {POS_N:.1f} to {POS_J:.1f}.")
_S={s['name']:s for s in _G['subfolders']}
_pi=lambda k:(_S[k]['julImpr']-_S[k]['junImpr'])/_S[k]['junImpr']*100
sub_read=(f"<b>Blog fell {blog_p:+.1f}%</b> ({f(blog_n)} to {f(blog_j)}) and <b>Glossary {glo_p:+.1f}%</b> ({f(glo_n)} to {f(glo_j)}): the Incoterm, customs and terminal tracking pages carry most of the loss "
  f"(<a href=\"https://gofreight.com/glossary/what-is-incoterms\" target=\"_blank\">what is Incoterms</a> 612 to 384, <a href=\"https://gofreight.com/blog/education/buyer-pays-freight-costs-unraveling-fca-incoterms\" target=\"_blank\">FCA Incoterms</a> 383 to 277, <a href=\"https://gofreight.com/blog/industry-insights/mastering-fob-in-shipping-a-complete-guide.html\" target=\"_blank\">FOB in shipping</a> 229 to 125). "
  f"The homepage eased {home_p:+.1f}% ({f(home_n)} to {f(home_j)}) with lower brand clicks. "
  f"The product and solution pages gained impressions (Product {_pi('Product'):+.0f}%, Solutions {_pi('Solutions'):+.0f}%) while the education pages lost them. "
  f"Pages that grew: <a href=\"https://gofreight.com/glossary/standard-carrier-alpha-code\" target=\"_blank\">SCAC code</a> (17 to 68, refreshed 12 Nov), <a href=\"https://gofreight.com/glossary/ocean-carrier-alliances\" target=\"_blank\">ocean carrier alliances</a> (48 to 96) and <a href=\"https://gofreight.com/blog/maritime-disruption\" target=\"_blank\">maritime disruption</a> (59 to 95).")
lp_read=(f'<div class="takeaway-box" style="margin-top:10px;"><b>Where ChatGPT visits landed: closer to buying.</b> '
  f'The <a href="https://gofreight.com/pricing" target="_blank">pricing page</a> went from {f(pr_n)} to <b>{f(pr_j)}</b> ChatGPT sessions and the <a href="https://gofreight.com/product/rate-management-quoting" target="_blank">rate management and quoting</a> product page from {f(rm_n)} to {f(rm_j)}; '
  f'the homepage stayed the main ChatGPT landing page ({f(hpc_n)} to {f(hpc_j)}). Help center articles (customer prepayments, quotations) also gained, a sign that GoFreight users ask ChatGPT how to answers. '
  f'The pages that lost sessions are scattered older blog posts with a handful of visits each.</div>')
# ---- WorkDuo blocks ----
_WD=json.load(open(W+'wd_nov.json'))
_RC=_WD['monthly_response_counts']; rc_n,rc_j=_RC['2026-10'],_RC['2026-11']
_SOV=_WD['monthly_sov_nonbrand']; sov_n,sov_j=_SOV['2026-10'],_SOV['2026-11']
_ro=_WD['subfolder_rollup']; prc_n,prc_j=_ro['Product']['jun_cit'],_ro['Product']['jul_cit']
_wv=_WD['weekly_visibility']
_P={p['url'].rstrip('/'):p for p in _WD['pages']}
def _c(path):
    p=_P.get('https://gofreight.com'+path); return (p['jun'],p['jul']) if p else (0,0)
_ref=['/blog/best-logistics-crm-software','/blog/nvocc-software-top-solutions','/blog/best-customs-brokerage-software','/blog/transparent-freight-software-pricing','/blog/tms-software-guide','/glossary/what-is-tms','/blog/solution/blog-customer-portal.html']
ref_n=sum(_c(x)[0] for x in _ref); ref_j=sum(_c(x)[1] for x in _ref)
vis_hook=f"Non brand AI visibility rose again, from <strong>{VIS_N:.1f}% to {VIS_J:.1f}%</strong>, a new high."
vis_read=(f"Non brand visibility reached <b>{VIS_J:.1f}% for November</b> (from {VIS_N:.1f}% in October), the highest month in the series. "
  f"<b>ChatGPT rose in each of the last three weeks of November, to {_wv['2026-W48']['ChatGPT']:.1f}% in the week of Nov 23</b>; Perplexity held between {min(_wv[w]['Perplexity'] for w in ['2026-W45','2026-W46','2026-W47','2026-W48']):.1f}% and {max(_wv[w]['Perplexity'] for w in ['2026-W45','2026-W46','2026-W47','2026-W48']):.1f}%, and "
  f"Google AI Overview rose to {_wv['2026-W48']['Google AI']:.1f}% in the last week. The tracked questions are mostly about choosing freight software, a different set of searches from the education pages that lost Google traffic.")
aeo_box=f'''<div class="takeaway-box win"><b>AEO performance: AI answers name GoFreight more often, even in the core update month.</b>
      <ul>
        <li><b>Non brand AI visibility rose {VIS_J-VIS_N:+.1f} pts</b> ({VIS_N:.1f}% to {VIS_J:.1f}%). The tracked questions are mostly about choosing freight software; the losses in Google Search were on shipper education pages.</li>
        <li><b>AI citations grew {cit_p:+.1f}%</b> ({f(ac_n)} to {f(ac_j)}) on about the same number of answers ({f(rc_n)} to {f(rc_j)}). Fewer distinct pages were cited ({TOT['jun_pages']} to {TOT['jul_pages']}); the product pages gained ({f(prc_n)} to {f(prc_j)}).</li>
        <li><b>AI Platform Sessions {ais_p:+.1f}%</b> ({f(AIS_N)} to {f(AIS_J)}, GA4 direct), the best month of 2026, led by ChatGPT.</li>
      </ul>
    </div>
    <div class="takeaway-box watch"><b>Watch: the pages refreshed for AI citations (November #17 to #23) are mixed so far.</b> Together they went from {f(ref_n)} to {f(ref_j)} citations: the <a href="https://gofreight.com/blog/solution/blog-customer-portal.html" target="_blank">customer portal guide</a> ({_c('/blog/solution/blog-customer-portal.html')[0]} to {_c('/blog/solution/blog-customer-portal.html')[1]}), <a href="https://gofreight.com/blog/tms-software-guide" target="_blank">TMS software guide</a> ({_c('/blog/tms-software-guide')[0]} to {_c('/blog/tms-software-guide')[1]}) and <a href="https://gofreight.com/glossary/what-is-tms" target="_blank">what is TMS</a> ({_c('/glossary/what-is-tms')[0]} to {_c('/glossary/what-is-tms')[1]}) gained, while <a href="https://gofreight.com/blog/best-logistics-crm-software" target="_blank">logistics CRM</a> ({_c('/blog/best-logistics-crm-software')[0]} to {_c('/blog/best-logistics-crm-software')[1]}) and <a href="https://gofreight.com/blog/best-customs-brokerage-software" target="_blank">customs brokerage software</a> ({_c('/blog/best-customs-brokerage-software')[0]} to {_c('/blog/best-customs-brokerage-software')[1]}, live only from 27 Nov) are lower. November counts only two to three weeks after the refresh; we read them again in December.</div>'''
top15_read=(f'<div class="takeaway-box"><b>Read: product pages and product led posts gain AI citations.</b> '
  f'<a href="https://gofreight.com/blog/best-freight-management-software" target="_blank">Best freight management software</a> is again the most cited page ({_c("/blog/best-freight-management-software")[0]} to {_c("/blog/best-freight-management-software")[1]}). '
  f'The <a href="https://gofreight.com/product/freight-billing-accounting" target="_blank">freight billing and accounting</a> product page ({_c("/product/freight-billing-accounting")[0]} to {_c("/product/freight-billing-accounting")[1]}), <a href="https://gofreight.com/blog/freight-management-software-api-capabilities" target="_blank">freight management software API capabilities</a> ({_c("/blog/freight-management-software-api-capabilities")[0]} to {_c("/blog/freight-management-software-api-capabilities")[1]}) and <a href="https://gofreight.com/blog/freight-forwarder-tech-stack" target="_blank">freight forwarder tech stack</a> ({_c("/blog/freight-forwarder-tech-stack")[0]} to {_c("/blog/freight-forwarder-tech-stack")[1]}) also grew strongly. '
  f'The CargoWise comparison pages were cited less (<a href="https://gofreight.com/blog/cargowise-vs-gofreight" target="_blank">CargoWise vs GoFreight</a> {_c("/blog/cargowise-vs-gofreight")[0]} to {_c("/blog/cargowise-vs-gofreight")[1]}, <a href="https://gofreight.com/blog/cargowise-alternative" target="_blank">CargoWise alternative</a> {_c("/blog/cargowise-alternative")[0]} to {_c("/blog/cargowise-alternative")[1]}). '
  'Most of these pages get few Google clicks, which is why the click winners and the AI citation winners remain two different lists.</div>')
