import sys, json
sys.path.insert(0,'scripts')
from gsc_client import GSC
from urllib.parse import urlparse
SITE='sc-domain:gofreight.com'
PRIMARY=[{'filters':[{'dimension':'page','operator':'contains','expression':'https://gofreight.com/'}]}]
g=GSC('novastacks')
def norm(u):
    u=u.strip().split('#')[0].split('?')[0]
    if u.endswith('/') and len(u)>len('https://gofreight.com/'): u=u.rstrip('/')
    return u.lower()
def pull(s,e):
    return g.query(SITE,s,e,dimensions=['page'],row_limit=25000,dimension_filter_groups=PRIMARY)
m={}
for r in pull('2026-11-01','2026-11-30'): m.setdefault(norm(r['keys'][0]),{'SEP':0,'AUG':0})['SEP']+=r['clicks']
for r in pull('2026-10-01','2026-10-31'): m.setdefault(norm(r['keys'][0]),{'SEP':0,'AUG':0})['AUG']+=r['clicks']
m={k:{'jul':v['SEP'],'jun':v['AUG']} for k,v in m.items()}
json.dump(m,open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/gf-page-clicks-nov.json','w'))
print('pages:',len(m))
