# Build gsc_genai_nov.json from Eki's GSC UI exports (generative AI features) + API web totals (date basis, whole property). Run from audit/seo-audit-testing.
import sys, csv, json, datetime as dt; sys.path.insert(0,'scripts')
from gsc_client import GSC
B='/Users/ekiriandra/seo-projects/novastacks/clients/gofreight/input/reference/2026-12-09_november-report/'
W='/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/'
num=lambda s:int(s.replace(',','')) if s else 0
daily={r['Date']:{'c':num(r['Clicks']),'i':num(r['Impressions'])} for r in csv.DictReader(open(B+'gsc-export-genai/Chart.csv'))}
g=GSC('novastacks')
web={r['keys'][0]:{'c':r['clicks'],'i':r['impressions']} for r in g.query('sc-domain:gofreight.com','2026-09-01','2026-12-06',dimensions=['date'],row_limit=1000)}
mon={}
for d,v in daily.items():
    m=d[:7]; x=mon.setdefault(m,{'ai':0,'ai_clicks':0,'all':0,'all_clicks':0,'days':0}); x['ai']+=v['i']; x['ai_clicks']+=v['c']; x['all']+=web[d]['i']; x['all_clicks']+=web[d]['c']; x['days']+=1
def wk(d): x=dt.date.fromisoformat(d); return (x-dt.timedelta(days=x.weekday())).isoformat()
weekly={}
for d,v in sorted(daily.items()):
    w=wk(d); x=weekly.setdefault(w,{'ai':0,'all':0,'days':0}); x['ai']+=v['i']; x['all']+=web[d]['i']; x['days']+=1
weekly={w:v for w,v in weekly.items() if v['days']==7 and w<='2026-11-23'}
def cmp(fn,key):
    out={}
    for r in csv.DictReader(open(B+'gsc-export-genai-compare/'+fn)):
        k=r[key]; cols=list(r)
        out[k]={'oct':num(r[cols[3]]),'nov':num(r[cols[4]]),'oct_c':num(r[cols[1]]),'nov_c':num(r[cols[2]])}
    return out
pages=cmp('Pages.csv','Top pages'); countries=cmp('Countries.csv','Country')
top3={r['Top pages']:{'ai':num(r['Impressions']),'clicks':num(r['Clicks'])} for r in csv.DictReader(open(B+'gsc-export-genai/Pages.csv'))}
json.dump({'monthly':mon,'weekly':weekly,'compare_pages':pages,'compare_countries':countries,'pages_3mo':top3,'note':'AI = GSC UI export (generative AI features, web); all = API date totals whole property'},open(W+'gsc_genai_nov.json','w'),indent=1)
for m,v in mon.items(): print(m,v, f"share {v['ai']/v['all']*100:.1f}%")
po=sum(v['oct'] for v in pages.values()); pn=sum(v['nov'] for v in pages.values()); print('pages sum',po,pn, 'rows',len(pages))
print('US',countries.get('United States'))
