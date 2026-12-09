# Title test early read section (exec'd inside write_nov_report.py). Data: 2026-12-09_title-test-early-read/data/.
_TT=json.load(open('/Users/ekiriandra/seo-projects/novastacks/clients/gofreight/output/reports/2026-12-09_title-test-early-read/data/title-test-9-dec-early-read-results.json'))
_TX=json.load(open('/Users/ekiriandra/seo-projects/novastacks/clients/gofreight/output/reports/2026-12-09_title-test-early-read/data/gsc-9-dec-title-test-pages-daily.json'))
_g=_TT['groups']
def _pc(a,b): return (b-a)/a*100 if a else 0
def _grow(label,k):
    b14,b6,a=_g[k]['before14'],_g[k]['before6'],_g[k]['after']
    d6=_pc(b6['c'],a['c']); d14=_pc(b14['c'],a['c'])
    return (f'<tr><td>{label}</td><td class="num">{b6["c"]:.1f}</td><td class="num">{a["c"]:.1f}</td><td class="num {dcls(d6)}">{d6:+.0f}%</td>'
            f'<td class="num {dcls(d14)}">{d14:+.0f}%</td><td class="num">{b6["ctr"]:.2f}% → {a["ctr"]:.2f}%</td><td class="num">{b6["p"]:.1f} → {a["p"]:.1f}</td></tr>')
_at,_as,_ut,_us=_g['all_test'],_g['all_site'],_g['us_test'],_g['us_site']
def _sp(u):
    p=u.replace('https://gofreight.com',''); p=p.rsplit('/',1)[-1].replace('.html','')
    return p if len(p)<=44 else p[:42]+'…'
_pr=[]
for r in _TT['pages']:
    b,a=r['all_before14'],r['all_after']; di=_pc(b['i'],a['i']); d=a['c']-b['c']
    _pr.append((di,d,f'<tr><td><a href="{r["url"]}" target="_blank">{_sp(r["url"])}</a></td><td>{r["new_title"].replace(" | GoFreight","")}</td><td class="num">{f(b["i"])}</td><td class="num">{f(a["i"])}</td><td class="num {dcls(di)}">{di:+.0f}%</td></tr>'))
tt_pages='\n'.join(x[2] for x in sorted(_pr,key=lambda x:-x[0]))
_n_iup=sum(1 for di,_,_ in _pr if di>0); _n_up=sum(1 for _,d,_ in _pr if d>0.05); _n_dn=sum(1 for _,d,_ in _pr if d<-0.05)
_q11=_TX['queries']['https://gofreight.com/glossary/what-is-incoterms']['usa']
_qb,_qa=_q11['before'].get('incoterms 2026'),_q11['after'].get('incoterms 2026')
_IP=json.load(open('/Users/ekiriandra/seo-projects/novastacks/clients/gofreight/output/reports/2026-12-09_title-test-early-read/data/title-test-9-dec-impressions-position.json'))
_ta,_tu=_IP['test_all'],_IP['test_usa']
def _row(label,r):
    di=_pc(r['same_impr_day_before'],r['same_impr_day_after']); dp=r['same_pos_after']-r['same_pos_before']
    return (f'<tr><td>{label}</td><td class="num">{f(r["same_queries"])}</td><td class="num">{f(r["same_impr_day_before"])}</td><td class="num">{f(r["same_impr_day_after"])}</td><td class="num {dcls(di)}">{di:+.0f}%</td>'
            f'<td class="num">{r["same_pos_before"]:.1f} → {r["same_pos_after"]:.1f}</td><td class="num">{f(r["new_queries"])}</td><td class="num">{f(r["new_impr_day"])}</td><td class="num">{r["new_pos"]:.1f}</td></tr>')
tt_ip=_row('20 test pages, all countries',_ta)+'\n'+_row('20 test pages, US',_tu)
_tw=_IP['title_words_pages']; _twt=_IP['title_words_total']
def _twp(path): return _tw['https://gofreight.com'+path]
_fca=_twp('/blog/education/buyer-pays-freight-costs-unraveling-fca-incoterms'); _fsp=_twp('/glossary/fob-shipping-point-vs-fob-destination'); _cfr=_twp('/glossary/understanding-cost-and-freight-cfr.html'); _fob=_twp('/blog/industry-insights/mastering-fob-in-shipping-a-complete-guide.html'); _box=_twp('/blog/education/shipping-container-dimensions-everything-you-need-to-know.html')
import re as _re2
_PL={x['url']:x for x in json.load(open('/Users/ekiriandra/seo-projects/novastacks/clients/gofreight/output/reports/2026-11-30_core-update-post-rollout/data/title_test_plan.json'))}
_ST=set('a an and the of in to for vs with your how what is are does do it its explained guide meaning gofreight 2026 by on at from'.split())
_tk=lambda t:set(w for w in _re2.findall(r'[a-z0-9]+',t.lower()) if w not in _ST and len(w)>1)
def _twus(u):
    ad=_tk(_PL[u]['new_title'])-_tk(_PL[u]['current_title']); Q=_TX['queries'][u]['usa']
    h=lambda q:any(_re2.search(r'\b'+_re2.escape(w)+r'\b',q) for w in ad)
    b=[(v['p'],v['i']) for q,v in Q['before'].items() if h(q)]; a=[(v['p'],v['i']) for q,v in Q['after'].items() if h(q)]
    wp=lambda L:sum(p*i for p,i in L)/sum(i for _,i in L) if L else 0
    return sum(i for _,i in b)/14, sum(i for _,i in a)/6, wp(b), wp(a)
_usw=[_twus(u) for u in _TX['test'] if _tk(_PL[u]['new_title'])-_tk(_PL[u]['current_title'])]
_usw_b=sum(x[0] for x in _usw); _usw_a=sum(x[1] for x in _usw)
_fspu=_twus('https://gofreight.com/glossary/fob-shipping-point-vs-fob-destination')
tt_html=f"""
  <section>
    <h2>Title Test (20 pages, live 30 November): Early Read</h2>
    <p class="note" style="margin-bottom:8px;">On 30 November we changed the titles, headings and openings of 20 pages hit by the core update (10 blog posts, 10 glossary pages) to the wording searchers use, and fixed facts and FAQ markup on the same pages. Search Console data is available up to 6 December, so this early read covers the first six full days after the change (1 to 6 December) against 16 to 29 November. The full read runs from 8 December to 4 January, while Google recrawls the pages and settles the new titles.</p>
    <table class="t"><thead>
      <tr><th>Test pages</th><th class="num">Queries in both periods</th><th class="num">Impr/day · 16 to 29 Nov</th><th class="num">Impr/day · 1 to 6 Dec</th><th class="num">Δ</th><th class="num">Avg position, same queries</th><th class="num">New queries in Dec</th><th class="num">New queries impr/day</th><th class="num">New queries avg position</th></tr>
    </thead><tbody>
      {tt_ip}
    </tbody></table>
    <p class="note">Queries Search Console lists for each page (anonymised queries are not included), per day so the 14 day and 6 day windows compare. Position is weighted by impressions; a higher number = lower on the page.</p>
    <div style="margin-top:10px;">
      <div class="takeaway-box win" style="margin-top:0;"><b>Early signal: existing US impressions held and one page is climbing on its new wording.</b>
        <ul>
          <li><b>US impressions on the queries the pages already had grew {_pc(_tu['same_impr_day_before'],_tu['same_impr_day_after']):+.0f}%</b> ({_pc(_ta['same_impr_day_before'],_ta['same_impr_day_after']):+.0f}% all countries). The US is not affected by the late November Search Console anomaly described above, so this is the cleanest read.</li>
          <li><b>The clearest page so far:</b> on <a href="https://gofreight.com/glossary/fob-shipping-point-vs-fob-destination" target="_blank">FOB shipping point vs FOB destination</a>, US searches with the new title wording (“who pays”, “risk”) went from {_fspu[0]:.1f} to {_fspu[1]:.1f} impressions a day and from position {_fspu[2]:.1f} to {_fspu[3]:.1f}.</li>
          <li><b>Read with care:</b> across all countries, queries with the new title wording grew from {f(_twt['impr_day_before'])} to {f(_twt['impr_day_after'])} impressions a day and the pages appeared for {f(_ta['new_queries'])} new queries (around position {_ta['new_pos']:.0f}), but in the US the title wording queries moved only {_usw_b:.0f} to {_usw_a:.0f} a day. Much of the extra reach outside the US matches the anomaly pattern (deep positions, almost no clicks), so we do not count it as a result of the titles yet.</li>
        </ul>
      </div>
    </div>
    <h3 style="margin-top:14px;font-size:12.5px;">The 20 test pages: impressions per day, 16 to 29 Nov vs 1 to 6 Dec (all countries)</h3>
    <table class="t"><thead>
      <tr><th>Page</th><th>New title</th><th class="num">Impr/day before</th><th class="num">Impr/day after</th><th class="num">Δ</th></tr>
    </thead><tbody>
      {tt_pages}
    </tbody></table>
    <p class="note">Sorted by change in impressions. All countries, so the after period includes the late November anomaly outside the US. Small pages move a lot on a few searches; the full read after 4 January uses 28 days and US data.</p>
  </section>
"""
