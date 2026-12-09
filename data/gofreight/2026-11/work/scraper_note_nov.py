# Search Console anomaly note (late Nov 2026). Data: gf_scraper_check_daily.json, gf_scraper_check_countries.json (gf_scraper_check_nov.py).
_SD=json.load(open(W+'gf_scraper_check_daily.json')); _SC=json.load(open(W+'gf_scraper_check_countries.json'))
def _sv(k,a,b):
    ks=[x for x in _SD if a<=x<=b]; c=sum(_SD[x].get(k,{}).get('c',0) for x in ks); i=sum(_SD[x].get(k,{}).get('i',0) for x in ks); ps=sum(_SD[x].get(k,{}).get('ps',0) for x in ks)
    return c/len(ks),i/len(ks),ps/i
_nb,_na=_sv('nonus_mobile','2026-11-16','2026-11-25'),_sv('nonus_mobile','2026-11-28','2026-12-06')
_ub,_ua=_sv('us_mobile','2026-11-16','2026-11-25'),_sv('us_mobile','2026-11-28','2026-12-06')
_C1,_C2=_SC['mobile_21_27nov'],_SC['mobile_28nov_4dec']
_NAME={'bra':'Brazil','arg':'Argentina','pak':'Pakistan','vnm':'Vietnam','mar':'Morocco','col':'Colombia'}
def _crow(k):
    a,b=_C1.get(k,{'c':0,'i':0,'p':0}),_C2[k]
    return f'<tr><td>{_NAME[k]}</td><td class="num">{f(a["i"])}</td><td class="num">{f(b["i"])}</td><td class="num up">{(b["i"]-a["i"])/a["i"]*100:+.0f}%</td><td class="num">{b["p"]:.1f}</td><td class="num">{f(b["c"])}</td></tr>'
note_rows='\n'.join(_crow(k) for k in ['bra','arg','pak','vnm','mar','col'])
note_html=f'''
  <section>
    <h2>Search Console Note: Unusual Impressions From Late November (Raised Across the SEO Community)</h2>
    <div class="two-col" style="align-items:start;">
      <div class="takeaway-box watch" style="margin-top:0;"><b>What the community reported.</b> From 28 November many sites saw their Search Console average position fall with no change in clicks (<a href="https://www.mariehaynes.com/google-search-console-average-position-drops-november-2026/" target="_blank">Marie Haynes, 1 Dec 2026</a>, after a discussion among SEOs on Bluesky; Google's John Mueller did not see it on the sites he reviewed). The extra impressions come from <b>mobile searches in about 40 countries outside the US, UK and Europe</b>, at positions 25 to 50 and beyond, with almost no clicks. The leading explanation is <b>automated scraping tools</b> (rank trackers or AI data collectors running searches through overseas connections) that Google's bot filters do not fully remove. Google has not confirmed a cause.
        <br><br><b>GoFreight shows the same pattern.</b> Mobile impressions outside the US went from <b>{f(_nb[1])} a day (average position {_nb[2]:.1f})</b> on 16 to 25 Nov to <b>{f(_na[1])} a day (position {_na[2]:.1f})</b> on 28 Nov to 6 Dec, while clicks stayed at about {_nb[0]:.0f} and {_na[0]:.0f} a day. US mobile positions held ({_ub[2]:.1f} → {_ua[2]:.1f}).</div>
      <div>
        <table class="t"><thead>
          <tr><th>Mobile, by country</th><th class="num">Impr · 21 to 27 Nov</th><th class="num">Impr · 28 Nov to 4 Dec</th><th class="num">Δ</th><th class="num">Avg position</th><th class="num">Clicks</th></tr>
        </thead><tbody>
          {note_rows}
        </tbody></table>
        <div class="takeaway-box" style="margin-top:8px;"><b>What it means for this report:</b> the anomaly touches only the last days of November, so November's lower average position comes mainly from the core update, which also moved the US (US average position {usp_n:.1f} to {usp_j:.1f}). From late November, impressions and average position outside the US include these extra impressions, so we read rankings and the title test on US data from here on.</div>
      </div>
    </div>
  </section>
'''
