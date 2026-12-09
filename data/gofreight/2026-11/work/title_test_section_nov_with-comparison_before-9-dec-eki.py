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
tt_groups='\n'.join([_grow('Test pages (20), all countries','all_test'),_grow('Comparison pages (7), all countries','all_control'),_grow('Whole site, all countries','all_site'),
                     _grow('Test pages (20), US','us_test'),_grow('Comparison pages (7), US','us_control'),_grow('Whole site, US','us_site')])
def _sp(u):
    p=u.replace('https://gofreight.com',''); p=p.rsplit('/',1)[-1].replace('.html','')
    return p if len(p)<=44 else p[:42]+'…'
_pr=[]
for r in _TT['pages']:
    b,a=r['all_before14'],r['all_after']; d=a['c']-b['c']
    _pr.append((d,f'<tr><td><a href="{r["url"]}" target="_blank">{_sp(r["url"])}</a></td><td>{r["new_title"].replace(" | GoFreight","")}</td><td class="num">{b["c"]:.1f}</td><td class="num">{a["c"]:.1f}</td><td class="num {dcls(d)}">{d:+.1f}</td><td class="num">{b["ctr"]:.2f}% → {a["ctr"]:.2f}%</td><td class="num">{(b["p"] or 0):.1f} → {(a["p"] or 0):.1f}</td></tr>'))
tt_pages='\n'.join(x[1] for x in sorted(_pr,key=lambda x:-x[0]))
_n_up=sum(1 for d,_ in _pr if d>0.05); _n_dn=sum(1 for d,_ in _pr if d<-0.05)
_q11=_TX['queries']['https://gofreight.com/glossary/what-is-incoterms']['usa']
_qb,_qa=_q11['before'].get('incoterms 2026'),_q11['after'].get('incoterms 2026')
_at,_ac,_as=_g['all_test'],_g['all_control'],_g['all_site']
_ut,_us=_g['us_test'],_g['us_site']
_IP=json.load(open('/Users/ekiriandra/seo-projects/novastacks/clients/gofreight/output/reports/2026-12-09_title-test-early-read/data/title-test-9-dec-impressions-position.json'))
def _iprow(label,k):
    r=_IP[k]; di=_pc(r['same_impr_day_before'],r['same_impr_day_after']); dp=r['same_pos_after']-r['same_pos_before']
    return (f'<tr><td>{label}</td><td class="num">{f(r["same_queries"])}</td><td class="num">{f(r["same_impr_day_before"])}</td><td class="num">{f(r["same_impr_day_after"])}</td><td class="num {dcls(di)}">{di:+.0f}%</td>'
            f'<td class="num">{r["same_pos_before"]:.1f} → {r["same_pos_after"]:.1f}</td><td class="num {dcls(-dp)}">{dp:+.1f}</td><td class="num">{f(r["new_queries"])} ({f(r["new_impr_day"])} a day, pos {r["new_pos"]:.1f})</td></tr>')
tt_ip='\n'.join([_iprow('Test pages (20), all countries','test_all'),_iprow('Comparison pages (7), all countries','control_all'),_iprow('Test pages (20), US','test_usa'),_iprow('Comparison pages (7), US','control_usa')])
_tw=_IP['title_words_pages']; _twt=_IP['title_words_total']
def _twp(path):
    v=_tw['https://gofreight.com'+path]; return v
_fca=_twp('/blog/education/buyer-pays-freight-costs-unraveling-fca-incoterms'); _fsp=_twp('/glossary/fob-shipping-point-vs-fob-destination'); _cfr=_twp('/glossary/understanding-cost-and-freight-cfr.html'); _fob=_twp('/blog/industry-insights/mastering-fob-in-shipping-a-complete-guide.html'); _box=_twp('/blog/education/shipping-container-dimensions-everything-you-need-to-know.html')
tt_html=f'''
  <section>
    <h2>Title Test (20 pages, live 30 November): Early Read After 6 Days</h2>
    <p class="note" style="margin-bottom:8px;">On 30 November we changed the titles, headings and openings of 20 pages hit by the core update (10 blog posts, 10 glossary pages) to the wording searchers use, and fixed facts and FAQ markup on the same pages. 7 pages with unchanged titles are the comparison group. Search Console data is available up to 6 December, so this read covers the first six full days after the change (1 to 6 December). The planned measurement runs from day 8 to day 35 (8 December to 4 January); Google is still recrawling the pages and testing the new titles.</p>
    <table class="t"><thead>
      <tr><th>Group</th><th class="num">Clicks/day · 17 to 22 Nov</th><th class="num">Clicks/day · 1 to 6 Dec</th><th class="num">Δ (same weekdays)</th><th class="num">Δ vs 16 to 29 Nov</th><th class="num">CTR</th><th class="num">Avg position</th></tr>
    </thead><tbody>
      {tt_groups}
    </tbody></table>
    <p class="note">17 to 22 Nov covers the same weekdays (Tuesday to Sunday) as 1 to 6 Dec, before Thanksgiving. 16 to 29 Nov is the planned baseline and includes the Thanksgiving week, which was low for every page. US figures for the 7 comparison pages are below 1 click a day and only indicative.</p>
    <div class="two-col" style="margin-top:10px;align-items:start;">
      <div class="takeaway-box" style="margin-top:0;"><b>Read: no clear lift in clicks yet.</b>
        <ul>
          <li>The 20 test pages <b>held their clicks</b> ({_pc(_at['before6']['c'],_at['after']['c']):+.0f}% on the same weekdays, {_pc(_at['before14']['c'],_at['after']['c']):+.0f}% vs the planned baseline) while the unchanged comparison pages <b>kept falling</b> ({_pc(_ac['before6']['c'],_ac['after']['c']):+.0f}% and {_pc(_ac['before14']['c'],_ac['after']['c']):+.0f}%). Test page impressions grew {_pc(_at['before6']['i'],_at['after']['i']):+.0f}% (same weekdays), against {_pc(_ac['before6']['i'],_ac['after']['i']):+.0f}% for the comparison pages.</li>
          <li>The test pages moved <b>in line with the whole site</b> ({_pc(_as['before6']['c'],_as['after']['c']):+.0f}% on the same weekdays), and in the US the whole site recovered faster ({_pc(_us['before6']['c'],_us['after']['c']):+.0f}%) than the test pages ({_pc(_ut['before6']['c'],_ut['after']['c']):+.0f}%). So far the titles stopped the slide on these pages but did not beat the market.</li>
          <li>Average positions are lower for all three groups, so Google is still moving results after the core update.</li>
        </ul>
      </div>
      <div class="takeaway-box win" style="margin-top:0;"><b>Early traction on {_n_up} of 20 pages:</b> <a href="https://gofreight.com/glossary/its-terminal-tracking" target="_blank">ITS terminal tracking</a> (CTR up, clicks 4.1 to 7.0 a day), <a href="https://gofreight.com/blog/customs-clearance-timeline" target="_blank">customs clearance timeline</a> (1.0 to 2.3), <a href="https://gofreight.com/blog/general/what-is-freight-forwarding-and-how-does-it-work.html" target="_blank">what is freight forwarding</a> (0.6 to 1.7, position 21.7 to 18.3), <a href="https://gofreight.com/glossary/fob-shipping-point-vs-fob-destination" target="_blank">FOB shipping point vs destination</a> (0.4 to 1.2) and the shipping delays guide (0.8 to 1.5).
        <br><b>Still falling on {_n_dn} pages</b>, led by <a href="https://gofreight.com/blog/education/buyer-pays-freight-costs-unraveling-fca-incoterms" target="_blank">FCA Incoterms</a> (4.9 to 2.8), <a href="https://gofreight.com/glossary/what-is-incoterms" target="_blank">what is Incoterms</a> (8.3 to 5.7) and the FOB guide (1.6 to 0.3).
        <br><b>Safety check:</b> the what is Incoterms page keeps “incoterms 2026” inside the US top 5 ({_qb['p']:.1f} before, {_qa['p']:.1f} after), so its title stays.</div>
    </div>
    <h3 style="margin-top:14px;font-size:12.5px;">Impressions and position: like for like queries, and the new title wording</h3>
    <table class="t"><thead>
      <tr><th>Group</th><th class="num">Queries in both periods</th><th class="num">Impr/day · 16 to 29 Nov</th><th class="num">Impr/day · 1 to 6 Dec</th><th class="num">Δ</th><th class="num">Avg position (same queries)</th><th class="num">Position change</th><th class="num">New queries in Dec</th></tr>
    </thead><tbody>
      {tt_ip}
    </tbody></table>
    <p class="note">Queries Search Console lists for each page (anonymised queries are not included), per day so the 14 day and 6 day windows compare. Position on the same queries is weighted by impressions; a positive change = lower on the page.</p>
    <div class="takeaway-box win"><b>Read: impressions and position show the first signal, clicks will follow later if it holds.</b>
      <ul>
        <li><b>On the same queries, the test pages kept their impressions ({_pc(_IP['test_all']['same_impr_day_before'],_IP['test_all']['same_impr_day_after']):+.0f}%) while the comparison pages lost {abs(_pc(_IP['control_all']['same_impr_day_before'],_IP['control_all']['same_impr_day_after'])):.0f}%.</b> Positions slipped on both after the core update, but less on the test pages ({_IP['test_all']['same_pos_after']-_IP['test_all']['same_pos_before']:+.1f} vs {_IP['control_all']['same_pos_after']-_IP['control_all']['same_pos_before']:+.1f}; in the US {_IP['test_usa']['same_pos_after']-_IP['test_usa']['same_pos_before']:+.1f} vs {_IP['control_usa']['same_pos_after']-_IP['control_usa']['same_pos_before']:+.1f}).</li>
        <li><b>The lower average position of the test pages is mostly new reach.</b> Google started showing them for {f(_IP['test_all']['new_queries'])} queries they did not appear for before ({f(_IP['test_all']['new_impr_day'])} impressions a day at an average position of {_IP['test_all']['new_pos']:.0f}). New results usually enter low, which pulls the page average down even when existing positions hold.</li>
        <li><b>Queries that use the new title wording grew from {f(_twt['impr_day_before'])} to {f(_twt['impr_day_after'])} impressions a day.</b> FCA queries with “2020” {_fca['impr_day_before']:.0f} to {_fca['impr_day_after']:.0f} a day, position {_fca['pos_before']:.1f} → {_fca['pos_after']:.1f}; “who pays” and “risk” queries on FOB shipping point vs destination {_fsp['impr_day_before']:.0f} to {_fsp['impr_day_after']:.0f} a day, position {_fsp['pos_before']:.1f} → {_fsp['pos_after']:.1f}; CFR “2020” queries position {_cfr['pos_before']:.1f} → {_cfr['pos_after']:.1f}; FOB guide “free on board” and “2020” queries {_fob['impr_day_before']:.0f} to {_fob['impr_day_after']:.0f} a day. Container “sizes” queries grew ({_box['impr_day_before']:.0f} to {_box['impr_day_after']:.0f} a day) but still rank deep (position {_box['pos_after']:.0f}).</li>
      </ul>
    </div>
    <h3 style="margin-top:14px;font-size:12.5px;">The 20 test pages: clicks per day, 16 to 29 Nov vs 1 to 6 Dec (all countries)</h3>
    <table class="t"><thead>
      <tr><th>Page</th><th>New title</th><th class="num">Before</th><th class="num">After</th><th class="num">Δ</th><th class="num">CTR</th><th class="num">Avg position</th></tr>
    </thead><tbody>
      {tt_pages}
    </tbody></table>
    <p class="note">Sorted by change in clicks per day. Small pages move a lot on a few clicks; the full read after 4 January uses 28 days.</p>
  </section>
'''
