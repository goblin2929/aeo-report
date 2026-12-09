# NovaStacks "Recent Work" flags from the Content Delivery Tracker (initiative type + dates). Run from audit/seo-audit-testing/scripts.
import sys; sys.path.insert(0,".")
from sheets_client import Sheets
import re, json
from collections import defaultdict
sh=Sheets('aeo-novastacks')
cur=sh.get('1D7MDm4_4HpuIfjUe2CBTYat2AoTWRFLK2XgGBI8gpUc',"'Novastacks Content delivery Tracker'!A1:M2000")
URL=re.compile(r'^https?://'); DATE=re.compile(r'^\d{4}-\d{2}-\d{2}')
REF=re.compile(r'refresh|update|redesign|migrated|archived|lost\(404\)',re.I)
def norm(u): return (u or '').strip().rstrip('/').lower() if URL.match((u or '').strip()) else ''
def dt(v): v=(v or '').strip(); return v[:10] if DATE.match(v) else ''
rows=defaultdict(list)
for r in cur[1:]:
    r=r+['']*13; m=norm(r[12])
    if m: rows[m].append({'ref':bool(REF.search(r[2])),'k':dt(r[10]),'l':dt(r[11])})
flags={}
for m,rs in rows.items():
    dated=[(max(d for d in (x['k'],x['l']) if d),x) for x in rs if x['k'] or x['l']]
    if not dated: continue
    latest=max(d for d,_ in dated)
    newk=[x['k'] for _,x in dated if not x['ref'] and x['k']]
    created=min(newk) if newk else ''
    flags[m]={'kind':'Created','when':created} if (created and created==latest) else {'kind':'Updated','when':latest}
json.dump(flags,open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/gf_tracker_flags.json','w'),indent=0)
json.dump(cur,open('/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/tracker_rows_2026-12-09.json','w'))
print(len(flags), 'flags; nov dated:', sum(1 for v in flags.values() if v['when'].startswith('2026-11')))
