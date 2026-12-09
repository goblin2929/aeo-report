# Check for the late Nov 2026 GSC average position anomaly (Marie Haynes, 1 Dec 2026): non US mobile impressions at deep positions from 28 Nov.
import sys, json; sys.path.insert(0,'scripts')
from gsc_client import GSC
g=GSC('novastacks'); S='sc-domain:gofreight.com'
rows=g.query(S,'2026-11-14','2026-12-06',dimensions=['date','country','device'],row_limit=25000)
out={}
for r in rows:
    d,c,dev=r['keys']; k=('us' if c=='usa' else 'nonus')+'_'+dev.lower()
    x=out.setdefault(d,{}).setdefault(k,{'c':0,'i':0,'ps':0}); x['c']+=r['clicks']; x['i']+=r['impressions']; x['ps']+=r['position']*r['impressions']
json.dump(out,open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/gf_scraper_check_daily.json','w'),indent=0)
def show(keys):
    print('date       '+'  '.join(f'{k:>24s}' for k in keys))
    for d in sorted(out):
        cells=[]
        for k in keys:
            x=out[d].get(k,{'c':0,'i':0,'ps':0}); cells.append(f"{int(x['c']):4d}c {int(x['i']):6d}i p{(x['ps']/x['i'] if x['i'] else 0):5.1f}")
        print(d,'  '.join(f'{c:>24s}' for c in cells))
show(['us_desktop','us_mobile','nonus_desktop','nonus_mobile'])
# top countries by mobile impressions growth, Nov 21-27 vs Nov 28-Dec 4
cr=g.query(S,'2026-11-21','2026-11-27',dimensions=['country'],row_limit=300,dimension_filter_groups=[{'filters':[{'dimension':'device','operator':'equals','expression':'MOBILE'}]}])
cr2=g.query(S,'2026-11-28','2026-12-04',dimensions=['country'],row_limit=300,dimension_filter_groups=[{'filters':[{'dimension':'device','operator':'equals','expression':'MOBILE'}]}])
a={r['keys'][0]:r for r in cr}; b={r['keys'][0]:r for r in cr2}
gr=sorted(((b[k]['impressions']-a.get(k,{'impressions':0})['impressions'],k) for k in b),reverse=True)[:10]
json.dump({'mobile_21_27nov':{k:{'c':v['clicks'],'i':v['impressions'],'p':v['position']} for k,v in a.items()},'mobile_28nov_4dec':{k:{'c':v['clicks'],'i':v['impressions'],'p':v['position']} for k,v in b.items()}},open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/gf_scraper_check_countries.json','w'),indent=0)
for dlt,k in gr: print(k, int(a.get(k,{'impressions':0})['impressions']),'->',int(b[k]['impressions']),'pos',round(b[k]['position'],1),'clicks',int(b[k]['clicks']))
