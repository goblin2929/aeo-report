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
    _pr.append((di,d,f'<tr><td><a href="{r["url"]}" target="_blank">{_sp(r["url"])}</a></td><td>{r["new_title"].replace(" | GoFreight","")}</td><td class="num">{f(b["i"])}</td><td class="num">{f(a["i"])}</td><td class="num {dcls(di)}">{di:+.0f}%</td><td class="num">{b["c"]:.1f} → {a["c"]:.1f}</td><td class="num">{(b["p"] or 0):.1f} → {(a["p"] or 0):.1f}</td></tr>'))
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
tt_html=f"""
  <section>
    <h2>Title Test (20 pages, live 30 November): Impressions Are Moving First</h2>
    <p class="note" style="margin-bottom:8px;">On 30 November we changed the titles, headings and openings of 20 pages hit by the core update (10 blog posts, 10 glossary pages) to the wording searchers use, and fixed facts and FAQ markup on the same pages. Search Console data is available up to 6 December, so this early read covers the first six full days after the change (1 to 6 December) against 16 to 29 November. The full read runs from 8 December to 4 January, while Google recrawls the pages and settles the new titles.</p>
    <table class="t"><thead>
      <tr><th>Test pages</th><th class="num">Queries in both periods</th><th class="num">Impr/day · 16 to 29 Nov</th><th class="num">Impr/day · 1 to 6 Dec</th><th class="num">Δ</th><th class="num">Avg position, same queries</th><th class="num">New queries in Dec</th><th class="num">New queries impr/day</th><th class="num">New queries avg position</th></tr>
    </thead><tbody>
      {tt_ip}
    </tbody></table>
    <p class="note">Queries Search Console lists for each page (anonymised queries are not included), per day so the 14 day and 6 day windows compare. Position is weighted by impressions; a higher number = lower on the page.</p>
    <div class="two-col" style="margin-top:10px;align-items:start;">
      <div class="takeaway-box win" style="margin-top:0;"><b>Traction: more impressions, and Google picks up the new title wording.</b>
        <ul>
          <li><b>Queries that use the new title wording grew from {f(_twt['impr_day_before'])} to {f(_twt['impr_day_after'])} impressions a day ({_pc(_twt['impr_day_before'],_twt['impr_day_after']):+.0f}%).</b> FCA queries with “2020” {_fca['impr_day_before']:.0f} to {_fca['impr_day_after']:.0f} a day, position {_fca['pos_before']:.1f} → {_fca['pos_after']:.1f}; “who pays” and “risk” queries on FOB shipping point vs destination {_fsp['impr_day_before']:.0f} to {_fsp['impr_day_after']:.0f} a day, position {_fsp['pos_before']:.1f} → {_fsp['pos_after']:.1f}; CFR “2020” queries position {_cfr['pos_before']:.1f} → {_cfr['pos_after']:.1f}; FOB guide “free on board” and “2020” queries {_fob['impr_day_before']:.0f} to {_fob['impr_day_after']:.0f} a day.</li>
          <li><b>New reach:</b> Google started showing the 20 pages for {f(_ta['new_queries'])} queries they did not appear for before, {f(_ta['new_impr_day'])} impressions a day.</li>
          <li><b>Existing queries held:</b> impressions on the queries the pages already had grew {_pc(_ta['same_impr_day_before'],_ta['same_impr_day_after']):+.0f}% ({_pc(_tu['same_impr_day_before'],_tu['same_impr_day_after']):+.0f}% in the US). {_n_iup} of the 20 pages gained impressions.</li>
        </ul>
      </div>
      <div class="takeaway-box" style="margin-top:0;"><b>Clicks and position: not moving yet.</b>
        <ul>
          <li>Clicks on the 20 pages were flat: {_at['before6']['c']:.1f} a day on the same weekdays before (17 to 22 Nov) and {_at['after']['c']:.1f} after, in line with the whole site.</li>
          <li>The average position is lower ({_ta['same_pos_before']:.1f} → {_ta['same_pos_after']:.1f} on the same queries) while results are still moving after the core update, and the new queries enter low (around position {_ta['new_pos']:.0f}), which pulls the page average down. New queries usually climb only once Google has tested the page for them.</li>
          <li>Early click gains on {_n_up} pages, led by <a href="https://gofreight.com/glossary/its-terminal-tracking" target="_blank">ITS terminal tracking</a> (4.1 to 7.0 a day), <a href="https://gofreight.com/blog/customs-clearance-timeline" target="_blank">customs clearance timeline</a> (1.0 to 2.3) and <a href="https://gofreight.com/blog/general/what-is-freight-forwarding-and-how-does-it-work.html" target="_blank">what is freight forwarding</a> (0.6 to 1.7); still lower on {_n_dn}, led by <a href="https://gofreight.com/blog/education/buyer-pays-freight-costs-unraveling-fca-incoterms" target="_blank">FCA Incoterms</a> (4.9 to 2.8) and <a href="https://gofreight.com/glossary/what-is-incoterms" target="_blank">what is Incoterms</a> (8.3 to 5.7).</li>
          <li><b>Safety check:</b> the what is Incoterms page keeps “incoterms 2026” inside the US top 5 ({_qb['p']:.1f} before, {_qa['p']:.1f} after), so its title stays.</li>
        </ul>
      </div>
    </div>
    <h3 style="margin-top:14px;font-size:12.5px;">The 20 test pages: impressions per day, 16 to 29 Nov vs 1 to 6 Dec (all countries)</h3>
    <table class="t"><thead>
      <tr><th>Page</th><th>New title</th><th class="num">Impr/day before</th><th class="num">Impr/day after</th><th class="num">Δ</th><th class="num">Clicks/day</th><th class="num">Avg position</th></tr>
    </thead><tbody>
      {tt_pages}
    </tbody></table>
    <p class="note">Sorted by change in impressions. Small pages move a lot on a few searches; the full read after 4 January uses 28 days.</p>
  </section>
"""
