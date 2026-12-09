# November extras: daily clicks, country split, brand daily (Oct vs Nov). Run from audit/seo-audit-testing.
import sys, json; sys.path.insert(0,'scripts')
from gsc_client import GSC
SITE='sc-domain:gofreight.com'; g=GSC('novastacks')
PRIMARY=[{'filters':[{'dimension':'page','operator':'contains','expression':'https://gofreight.com/'}]}]
REGEX='(?i)go\\s*-?\\s*freight|gofright'
out={}
out['daily']={r['keys'][0]:{'c':r['clicks'],'i':r['impressions'],'p':r['position']} for r in g.query(SITE,'2026-10-01','2026-11-30',dimensions=['date'],row_limit=25000,dimension_filter_groups=PRIMARY)}
out['brand_daily']={r['keys'][0]:r['clicks'] for r in g.query(SITE,'2026-10-01','2026-11-30',dimensions=['date'],row_limit=25000,dimension_filter_groups=[{'filters':[{'dimension':'query','operator':'includingRegex','expression':REGEX}]}])}
for lab,s,e in [('oct','2026-10-01','2026-10-31'),('nov','2026-11-01','2026-11-30')]:
    out['country_'+lab]={r['keys'][0]:{'c':r['clicks'],'i':r['impressions'],'p':r['position']} for r in g.query(SITE,s,e,dimensions=['country'],row_limit=500)}
    out['brandq_us_'+lab]={r['keys'][0]:{'c':r['clicks'],'i':r['impressions'],'p':r['position']} for r in g.query(SITE,s,e,dimensions=['query'],row_limit=200,dimension_filter_groups=[{'filters':[{'dimension':'query','operator':'includingRegex','expression':REGEX},{'dimension':'country','operator':'equals','expression':'usa'}]}])}
json.dump(out,open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/gf_nov_extra.json','w'),indent=0)
d=out['daily']
def s(a,b): return sum(v['c'] for k,v in d.items() if a<=k<=b)
print('Nov1-9',s('2026-11-01','2026-11-09'),'/9 =',round(s('2026-11-01','2026-11-09')/9,1),' Nov10-23',round(s('2026-11-10','2026-11-23')/14,1),' Nov24-30',round(s('2026-11-24','2026-11-30')/7,1),' Oct',round(s('2026-10-01','2026-10-31')/31,1))
for lab in ['oct','nov']:
    c=out['country_'+lab]; us=c.get('usa',{'c':0,'i':0}); tot=sum(v['c'] for v in c.values())
    print(lab,'US clicks',us['c'],'pos',round(us['p'],1),'rest',tot-us['c'],'total(country dim)',tot)
for lab in ['oct','nov']:
    b=out['brandq_us_'+lab]; print(lab,'US brand clicks',sum(v['c'] for v in b.values()),'gofreight:',b.get('gofreight'))
print('brand all oct',sum(v for k,v in out['brand_daily'].items() if k<'2026-11'),'nov',sum(v for k,v in out['brand_daily'].items() if k>='2026-11'))
