# Generative AI features section (November). exec'd inside write_nov_report.py when gsc_genai_nov.json exists.
GA=json.load(open(W+'gsc_genai_nov.json'))
_gm=dict(GA['monthly'])
_gm['2026-09']={'ai':379213,'all':1448906}   # full September, from the October report export (this export starts 7 Sep)
ga_o,ga_n=_gm['2026-10']['ai'],_gm['2026-11']['ai']; gt_o,gt_n=_gm['2026-10']['all'],_gm['2026-11']['all']
ga_p=(ga_n-ga_o)/ga_o*100; gsh_o,gsh_n=ga_o/gt_o*100,ga_n/gt_n*100
gc_o,gc_n=GA['monthly']['2026-10']['ai_clicks'],GA['monthly']['2026-11']['ai_clicks']
_ms=('2026-09','2026-10','2026-11')
_rows=[]
for label,fn in [('Impressions in generative AI features',lambda k:_gm[k]['ai']),('Impressions outside AI features',lambda k:_gm[k]['all']-_gm[k]['ai']),('All web impressions',lambda k:_gm[k]['all'])]:
    v=[fn(k) for k in _ms]; d=(v[2]-v[1])/v[1]*100
    _rows.append(f'<tr><td>{label}</td><td class="num">{f(v[0])}</td><td class="num">{f(v[1])}</td><td class="num">{f(v[2])}</td><td class="num {dcls(d)}">{d:+.1f}%</td></tr>')
_sh=[_gm[k]['ai']/_gm[k]['all']*100 for k in _ms]
_rows.append(f'<tr class="subtotal"><td>AI features share of impressions</td><td class="num">{_sh[0]:.1f}%</td><td class="num">{_sh[1]:.1f}%</td><td class="num">{_sh[2]:.1f}%</td><td class="num">{round(_sh[2],1)-round(_sh[1],1):+.1f} pts</td></tr>')
_rows.append(f'<tr><td>Clicks from searches showing AI features</td><td class="num"></td><td class="num">{f(gc_o)}</td><td class="num">{f(gc_n)}</td><td class="num {dcls(gc_n-gc_o)}">{(gc_n-gc_o)/gc_o*100:+.1f}%</td></tr>')
ga_rows='\n'.join(_rows)
_CP=GA['compare_pages']
def _short(u):
    p=u.replace('https://gofreight.com','') or '/'
    return 'gofreight.com/ (homepage)' if p=='/' else (p if len(p)<=60 else p[:58]+'…')
def _tr(u,v,cls): return f'<tr><td><a href="{u}" target="_blank">{_short(u)}</a></td><td class="num">{f(v["oct"])}</td><td class="num">{f(v["nov"])}</td><td class="num {cls}">{sgn(v["nov"]-v["oct"])}</td><td class="num">{f(v["oct_c"])} → {f(v["nov_c"])}</td></tr>'
_srt=sorted(_CP.items(),key=lambda x:x[1]['nov']-x[1]['oct'])
ga_fall='\n'.join(_tr(u,v,'down') for u,v in _srt[:8])
ga_rise='\n'.join(_tr(u,v,'up') for u,v in _srt[::-1][:10])
INC=['https://gofreight.com/blog/education/buyer-pays-freight-costs-unraveling-fca-incoterms','https://gofreight.com/blog/industry-insights/mastering-fob-in-shipping-a-complete-guide.html','https://gofreight.com/glossary/fob-shipping-point-vs-fob-destination','https://gofreight.com/blog/education/understanding-exw-meaning-in-international-trade','https://gofreight.com/glossary/understanding-cpt-meaning-in-incoterms.html','https://gofreight.com/glossary/understanding-cost-and-freight-cfr.html']
inc_o=sum(_CP[u]['oct'] for u in INC); inc_n=sum(_CP[u]['nov'] for u in INC)
inc_share=(inc_o-inc_n)/(ga_o-ga_n)*100
_US=GA['compare_countries']['United States']; gus_o,gus_n=_US['oct'],_US['nov']; gus_p=(gus_n-gus_o)/gus_o*100
_gw=GA['weekly']
_MN={'09':'Sep','10':'Oct','11':'Nov'}
ga_wl='['+','.join(f'"{_MN[w[5:7]]} {int(w[8:])}"' for w in _gw)+']'
ga_wai='['+','.join(str(v['ai']) for v in _gw.values())+']'; ga_wother='['+','.join(str(v['all']-v['ai']) for v in _gw.values())+']'
_pk=max(_gw.items(),key=lambda x:x[1]['ai']); _lw=list(_gw.items())[-1]
genai_hook=f"Impressions inside Google's generative AI features fell {ga_p:+.1f}% ({f(ga_o)} to {f(ga_n)}), mostly on the same Incoterm and customs pages. "
genai_src='· GSC Performance exports, generative AI features (downloaded 2026-12-09) '
genai_html=f'''
  <section>
    <h2>Google Generative AI Features: Impressions Fell With the Core Update</h2>
    <div class="two-col" style="align-items:start;">
      <div>
        <table class="t"><thead>
          <tr><th>Google Search Console (web)</th><th class="num">September</th><th class="num">October</th><th class="num">November</th><th class="num">Δ % Oct → Nov</th></tr>
        </thead><tbody>
          {ga_rows}
        </tbody></table>
        <p class="note">Google Search Console export, Performance filtered to generative AI features, gofreight.com property, date basis; all web impressions from the same property on the same basis. These totals are date based, so they sit slightly below the page based impression totals in the other tables. Clicks for AI features are only available from this export onward.</p>
        <div class="takeaway-box"><b>Read:</b> GoFreight pages were shown inside Google's generative AI features <b>{f(ga_n)} times in November</b>, {ga_p:+.1f}% vs October, and the AI features share of all impressions fell from {gsh_o:.1f}% to {gsh_n:.1f}%. Weekly, AI feature impressions peaked at <b>{f(_pk[1]['ai'])} in the week of {_MN[_pk[0][5:7]]} {int(_pk[0][8:])}</b> and fell to <b>{f(_lw[1]['ai'])} in the week of {_MN[_lw[0][5:7]]} {int(_lw[0][8:])}</b> as the core update rolled out: the same update that moved the organic results also changed which pages Google quotes in its AI answers.</div>
      </div>
      <div>
        <div class="chart-card" style="padding:10px 12px;">
          <h3>Weekly impressions: inside vs outside AI features</h3>
          <div class="sub">GSC export, weeks Sep 7 to Nov 23</div>
          <div class="chart-canvas-wrap" style="height:180px;"><canvas id="chart4"></canvas></div>
        </div>
      </div>
    </div>
    <div class="two-col" style="align-items:start;margin-top:14px;">
      <div>
        <h3 style="font-size:12.5px;margin:0 0 6px;">Falling pages: biggest losses in AI feature impressions</h3>
        <table class="t"><thead>
          <tr><th>Page</th><th class="num">AI impr · Oct</th><th class="num">AI impr · Nov</th><th class="num">Δ</th><th class="num">AI clicks Oct → Nov</th></tr>
        </thead><tbody>
          {ga_fall}
        </tbody></table>
      </div>
      <div>
        <h3 style="font-size:12.5px;margin:0 0 6px;">Rising pages: biggest gains in AI feature impressions</h3>
        <table class="t"><thead>
          <tr><th>Page</th><th class="num">AI impr · Oct</th><th class="num">AI impr · Nov</th><th class="num">Δ</th><th class="num">AI clicks Oct → Nov</th></tr>
        </thead><tbody>
          {ga_rise}
        </tbody></table>
      </div>
    </div>
    <p class="note">Page level figures from the Search Console comparison export (Nov 1 to 30 vs Oct 1 to 31, generative AI features); clicks in the last column are clicks from searches where the AI feature was shown.</p>
    <div class="takeaway-box win"><b>What the rising and falling pages tell us:</b>
      <ul>
        <li><b>The Incoterm pages lost their place in AI answers.</b> Six Incoterm pages (FOB guide, FOB shipping point, FCA, EXW meaning, CPT, CFR) went from {f(inc_o)} to {f(inc_n)} AI feature impressions, about <b>{inc_share:.0f}% of the total decline</b>. These were October's biggest risers; after the update Google quotes the rule owner (ICC) and the carriers for these definitions.</li>
        <li><b>Shipping terms and forwarder topics rose.</b> The <a href="https://gofreight.com/glossary/standard-carrier-alpha-code" target="_blank">SCAC code</a> page (refreshed 12 Nov), <a href="https://gofreight.com/glossary/bill-of-lading" target="_blank">bill of lading</a>, <a href="https://gofreight.com/glossary/ocean-carrier-alliances" target="_blank">ocean carrier alliances</a>, <a href="https://gofreight.com/glossary/isf-importer-security-filing" target="_blank">ISF</a> and <a href="https://gofreight.com/blog/shipping-from-india-to-usa" target="_blank">shipping from India to the USA</a> gained, and their AI clicks rose too (SCAC 10 to 30, bill of lading 2 to 13).</li>
        <li><b>The homepage</b> appeared more often in AI features ({f(_CP['https://gofreight.com/']['oct'])} to {f(_CP['https://gofreight.com/']['nov'])}), and software topics entered (<a href="https://gofreight.com/blog/freight-payment-software-guide" target="_blank">freight payment software guide</a>, <a href="https://gofreight.com/blog/tms-vs-wms" target="_blank">TMS vs WMS</a>).</li>
        <li><b>The US fell {gus_p:+.1f}%</b> in AI feature impressions ({f(gus_o)} to {f(gus_n)}), more than the other markets, the same pattern as the organic clicks.</li>
      </ul>
    </div>
  </section>
'''
genai_js=f"""new Chart(document.getElementById('chart4'), {{ type:'bar', data:{{ labels:{ga_wl}, datasets:[
  {{label:'Inside AI features', data:{ga_wai}, backgroundColor:'#017d8e', stack:'s'}},
  {{label:'Outside AI features', data:{ga_wother}, backgroundColor:'#cbd5e1', stack:'s'}}
]}}, options:{{responsive:true, maintainAspectRatio:false, plugins:{{legend:{{position:'bottom',labels:{{font:{{size:10}},boxWidth:10,padding:6}}}}, tooltip:{{callbacks:{{label:(c)=>`${{c.dataset.label}}: ${{c.parsed.y.toLocaleString()}}`}}}}}}, scales:{{y:{{stacked:true,beginAtZero:true,ticks:{{font:{{size:10}},callback:(v)=>(v/1000)+'k'}},grid:{{color:'#f1f5f9'}}}}, x:{{stacked:true,ticks:{{font:{{size:10}},maxRotation:0,autoSkip:true,maxTicksLimit:7}},grid:{{display:false}}}}}}}}}});"""
