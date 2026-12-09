# AI sessions by source bucket and month, Jan to Nov 2026 (GA4 373075091). Run from audit/seo-audit-testing.
exec(open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/ga4_nov.py').read().split('# weekly + monthly AI sessions')[0])
def b(s):
    s=s.lower()
    for k,n in [('chatgpt','ChatGPT'),('openai','ChatGPT'),('gemini','Gemini'),('perplexity','Perplexity'),('claude','Claude'),('copilot','Copilot')]:
        if k in s: return n
    return 'Other AI'
m={}
for r in run(['yearMonth','sessionSource'],'2026-01-01','2026-11-30'):
    ym=r['dimensionValues'][0]['value']; so=r['dimensionValues'][1]['value']; n=int(r['metricValues'][0]['value'])
    if AI.search(so): m.setdefault(b(so),{}).setdefault(ym,0); m[b(so)][ym]+=n
json.dump(m,open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/ga4_source_monthly.json','w'),indent=1)
for k,v in m.items(): print(k,dict(sorted(v.items())))
