import json, re, shutil
from urllib.parse import urlparse
ALL=json.load(open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/gf_core17_allpages.json'))
# main domain basis only (stray www host rows dropped, as in the GSC page filter)
ALL={k:{m:[r for r in v[m] if r['url'].startswith('https://gofreight.com/')] for m in v} for k,v in ALL.items()}
CANON=['freight forwarding software','freight management software','freight management system','freight management system software','best freight forwarding software','best freight management software','air freight forwarding software','global freight management system','ocean freight management software','sea freight management software','container freight management system']
EMERG=['freight forwarding crm','logistics crm software','best tms software','freight forwarder software','freight software','freight tracking software']
SITELINK={'/company','/pricing','/why-gofreight'}
LIST='https://gofreight.com/blog/best-freight-management-software'; HOME='https://gofreight.com/'
MINIMP=10
def path(u):
    p=urlparse(u).path.rstrip('/'); return p or '/'
def label(u):
    p=path(u)
    if p=='/': return 'gofreight.com/ (homepage)'
    return p if len(p)<=46 else p[:44]+'…'
def link(u): return f'<a href="{u}" target="_blank">{label(u)}</a>'
def best(kw,m):
    rows=[r for r in ALL[kw][m] if r['impr']>=MINIMP and path(r['url']) not in SITELINK]
    return min(rows,key=lambda r:r['pos']) if rows else None
def pos_of(kw,m,u):
    r=next((r for r in ALL[kw][m] if path(r['url'])==path(u)),None); return r
def ptype(u):
    p=path(u)
    if p=='/': return 'homepage'
    if p.startswith('/solutions'): return 'solution page'
    if p.startswith('/product'): return 'product page'
    if p.startswith('/glossary'): return 'glossary page'
    if 'best-' in p or 'software-guide' in p or 'comparison' in p: return 'listicle / guide'
    return 'blog'
def band(cp): return 'top 2' if cp<=2 else ('top 3' if cp<=3 else ('top 5' if cp<=5 else ('page 1' if cp<=10 else ('page 2' if cp<=20 else 'page 3+'))))
def main(kw,m):
    rows=[r for r in ALL[kw][m] if path(r['url']) not in SITELINK]
    return max(rows,key=lambda r:r['impr']) if rows else None
NICE={'homepage':'homepage','solution page':'solution page','product page':'product page','glossary page':'glossary page','listicle / guide':'listicle','blog':'blog post'}
def row(kw):
    a,s=main(kw,'oct'),main(kw,'nov'); ba,bs=best(kw,'oct'),best(kw,'nov')
    pa=f"{a['pos']:.1f}" if a else 'n/a'; ps=f"{s['pos']:.1f}" if s else 'n/a'
    dd=round(a['pos']-s['pos'],1) if (a and s) else None
    if dd is None: cls,dc,win='','n/a',False
    elif dd>0: cls,dc,win='up',f'+{dd:.1f} ▲',True
    elif dd==0: cls,dc,win='','±0.0 ●',True
    else: cls,dc,win='down',f'{dd:.1f} ▼',False
    swap = a and s and path(a['url'])!=path(s['url'])
    ta,ts=(NICE[ptype(a['url'])] if a else ''),(NICE[ptype(s['url'])] if s else '')
    if not s: summ='No US impressions in November'
    elif swap and ta!=ts: summ=f"{pa} → {ps}, shifted from the {ta} to a GoFreight {ts}"
    elif swap: summ=f"{pa} → {ps}, shifted to another GoFreight {ts}"
    else: summ=f"{pa} → {ps} on the {ts}"
    bcell=(f"{ba['pos']:.1f} → {bs['pos']:.1f}" if (ba and bs) else 'n/a')
    btip=(f' title="October: {label(ba["url"])} · November: {label(bs["url"])}"' if (ba and bs) else '')
    return (f'<tr class="{"win-row" if win else ""}"><td><b>{kw}</b></td><td>{link(a["url"]) if a else "n/a"}</td><td class="num">{pa}</td>'
            f'<td>{link(s["url"]) if s else "n/a"}</td><td class="num">{ps}</td><td class="num {cls}">{dc}</td><td class="num"{btip}>{bcell}</td><td>{summ}</td></tr>'), (dd,kw,a,s,summ)
def hdr(first): return (f'<tr><th>{first}</th><th>Main page · October</th><th class="num">Oct avg pos (month)</th><th>Main page · November</th><th class="num">Nov avg pos (month)</th><th class="num">Δ Position</th><th class="num">Best position Oct → Nov</th><th>Summary</th></tr>')
def table(keys):
    rs=[row(k) for k in keys]; return '\n'.join(r[0] for r in rs),[r[1] for r in rs]
def lh(kw,m,u):
    r=pos_of(kw,m,u); return (f"{r['pos']:.1f}",f"{r['impr']:,}") if r else ('n/a','0')
CLUSTER=['freight management software','freight management system software','ocean freight management software','sea freight management software','freight management system']
def cluster_rows():
    out=[]
    for kw in CLUSTER:
        la,ia=lh(kw,'oct',LIST); ls,is_=lh(kw,'nov',LIST); ha,ja=lh(kw,'oct',HOME); hs,js=lh(kw,'nov',HOME)
        out.append(f'<tr><td><b>{kw}</b></td><td class="num">{la}</td><td class="num">{ls}</td><td class="num">{ha}</td><td class="num">{hs}</td><td class="num">{ia} / {is_}</td><td class="num">{ja} / {js}</td></tr>')
    return '\n'.join(out)
exec(open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/core_read_nov.py').read())
def build():
    ct,cm=table(CANON); et,em=table(EMERG)
    mv=cm+em
    ups=sorted([m for m in mv if m[0] is not None and m[0]>0.3],reverse=True)
    downs=sorted([m for m in mv if m[0] is not None and m[0]<-0.3])
    li=lambda t:''.join(f'<li><b>“{kw}”</b> {summ}</li>' for dd,kw,a,s,summ in t[:5])
    return f'''<section>
    <h2>Core Keyword Tracking: Commercial Cluster (US market, monthly average position, November vs October)</h2>
    <p class="note" style="margin-bottom:8px;"><b>Canonical panel</b>: the 11 commercial cluster terms, kept fixed month over month. For each keyword and month we take the <b>main GoFreight page</b> (the page with the most US impressions for that keyword) and its <b>monthly average position</b>, so when Google switches from one GoFreight page to another the shift is visible. <b>Best position</b> is the best monthly average across any GoFreight page with at least {MINIMP} US impressions (hover for the page). Sitelinks shown under the homepage (company, pricing, why GoFreight) are left out. All positions are monthly averages, lower = better.</p>
    <table class="t"><thead>{hdr('Core Keyword')}</thead><tbody>
      {ct}
    </tbody></table>
    <div class="two-col" style="margin-top:10px;">
      <div class="takeaway-box win"><b>✓ Improved (US, main page)</b><ul>{li(ups)}</ul></div>
      <div class="takeaway-box watch"><b>⚠ Watch (US, main page)</b><ul>{li(downs) or '<li>No material declines this month.</li>'}</ul></div>
    </div>
    {core_read}
    <h3 style="margin-top:16px;">Emerging Keywords (candidate terms: CRM / TMS / tracking)</h3>
    <table class="t"><thead>{hdr('Emerging Keyword')}</thead><tbody>
      {et}
    </tbody></table>
    <p class="note">Tracked alongside the canonical panel with the same main page and monthly average method.</p>
  </section>'''
def replace_section(fn, html):
    h=open(fn,encoding='utf-8').read()
    m=re.search(r'<section>\s*<h2>[^<]*Core Keyword Tracking.*?</section>', h, re.S)
    if not m: raise SystemExit('core section not found')
    open(fn,'w',encoding='utf-8').write(h[:m.start()]+html+h[m.end():]); print('updated',fn)
F='/Users/ekiriandra/seo-projects/aeo-report/gofreight_november_2026_report.html'
replace_section(F,build())
shutil.copy(F,'/Users/ekiriandra/seo-projects/novastacks/clients/gofreight/output/reports/gofreight_november_2026_report.html')
print('done')
