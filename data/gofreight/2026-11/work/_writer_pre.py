# -*- coding: utf-8 -*-
"""Assemble the November 2026 GoFreight report HTML from frag_nov.pkl (jun = October prior, jul = November current)."""
import json, pickle, os
W='/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work/'
fr = pickle.load(open(W+'frag_nov.pkl','rb'))
def f(n): return f"{round(n):,}"

CL_N,CL_J = fr['CL_JUN'],fr['CL_JUL']
NB_J,NB_N = fr['NB_J'],fr['NB_N']; nbsh_j=fr['nbsh_j']
d_tot=CL_J-CL_N; d_tot_p=d_tot/CL_N*100
d_nb=NB_J-NB_N; d_nb_p=d_nb/NB_N*100
TOT=fr['TOT']
ac_n,ac_j=TOT['jun_total_cit'],TOT['jul_total_cit']; ac_g=(ac_j-ac_n)/ac_n*100
AIS_N,AIS_J=fr['AIS_JUN'],fr['AIS_JUL']; ais_p=(AIS_J-AIS_N)/AIS_N*100
VIS_N,VIS_J=fr['VIS_JUN'],fr['VIS_JUL']
POS_N,POS_J=fr['POS_JUN'],fr['POS_JUL']; CTR_N,CTR_J=fr['CTR_JUN'],fr['CTR_JUL']
nbsh_n=fr['nbsh_n']; imp_p=(fr['IM_JUL']-fr['IM_JUN'])/fr['IM_JUN']*100
cit_p=ac_g
brand_n,brand_j=CL_N-NB_N,CL_J-NB_J; br_p=(brand_j-brand_n)/brand_n*100
def dcls(v): return 'up' if v>0 else ('down' if v<0 else '')
def sgn(v): return f"{'+' if v>0 else ''}{round(v):,}"
SUB=fr['SUBS']
glo_n,glo_j=SUB['Glossary']; blog_n,blog_j=SUB['Blog']
glo_p=(glo_j-glo_n)/glo_n*100; blog_p=(blog_j-blog_n)/blog_n*100
home_n,home_j=SUB['Homepage']; home_p=(home_j-home_n)/home_n*100
com_n=sum(SUB.get(k,(0,0))[0] for k in ('Product','Solutions','Pricing')); com_j=sum(SUB.get(k,(0,0))[1] for k in ('Product','Solutions','Pricing'))

# ---- November daily rates, country split, brand (gf_nov_extra.json) ----
EX=json.load(open(W+'gf_nov_extra.json'))
_d=EX['daily']
def rate(a,b):
    ks=[k for k in _d if a<=k<=b]; return sum(_d[k]['c'] for k in ks)/len(ks)
r_oct=rate('2026-10-01','2026-10-31'); r_pre=rate('2026-11-01','2026-11-09'); r_mid=rate('2026-11-10','2026-11-23'); r_end=rate('2026-11-24','2026-11-30')
_co,_cn=EX['country_oct'],EX['country_nov']
us_n,us_j=_co['usa']['c'],_cn['usa']['c']; us_p=(us_j-us_n)/us_n*100
usp_n,usp_j=_co['usa']['p'],_cn['usa']['p']
row_n=sum(v['c'] for v in _co.values())-us_n; row_j=sum(v['c'] for v in _cn.values())-us_j;row_p=(row_j-row_n)/row_n*100
_bo,_bn=EX['brandq_us_oct'].get('gofreight'),EX['brandq_us_nov'].get('gofreight')
gb_n,gb_j=_bo['c'],_bn['c']; gbp_n,gbp_j=_bo['p'],_bn['p']
ubr_n,ubr_j=sum(v['c'] for v in EX['brandq_us_oct'].values()),sum(v['c'] for v in EX['brandq_us_nov'].values())

# ---- GA4 by source ----
GS=json.load(open(W+'ga4_source_monthly.json'))
cg_m=GS['ChatGPT']; cg_oct,cg_nov=cg_m['202610'],cg_m['202611']
cg_best=all(cg_nov>=v for v in cg_m.values())
_GM=json.load(open(W+'ga4_ai_traffic.json'))['monthly']; ais_best=all(AIS_J>=v for v in _GM.values()); ais_sep=_GM['2026-09']
gem_n,gem_j=GS['Gemini']['202610'],GS['Gemini']['202611']
CGLP={x['page']:x for x in json.load(open(W+'ga4-chatgpt-lp.json'))}
pr_n,pr_j=CGLP['/pricing']['jun'],CGLP['/pricing']['jul']
rm=CGLP.get('/product/rate-management-quoting',{'jun':0,'jul':0}); rm_n,rm_j=rm['jun'],rm['jul']
hpc_n,hpc_j=CGLP['/']['jun'],CGLP['/']['jul']

# ---- weekly series reads ----
_wk=list(zip(fr['week_labels'],fr['clicks_tot']))
w_nov=[(l,c) for l,c in _wk if l.startswith('Nov') or l=='Oct 26']
peak_lbl,peak_wk=max(w_nov,key=lambda x:x[1]); last_lbl,last_wk=_wk[-1]
_ais=[(l,a) for l,a in zip(fr['week_labels'],fr['ais']) if a!='null']
ais_last_lbl,ais_last=_ais[-1]
exec(open(W+'aeo_text_nov.py').read())
def jsarr(a): return '['+','.join('null' if x=='null' else f'{x}' for x in a)+']'
week_labels_js='['+','.join(f'"{x}"' for x in fr['week_labels'])+']'

# ---- optional: GSC generative AI features section (needs Eki's two GSC UI exports) ----
exec(open(W+'title_test_section_nov.py').read())
tt_us_same=_pc(_tu['same_impr_day_before'],_tu['same_impr_day_after'])
exec(open(W+'scraper_note_nov.py').read())
genai_html=''; genai_js=''; genai_hook=''; genai_src=''
if os.path.exists(W+'gsc_genai_nov.json'):
    exec(open(W+'genai_section_nov.py').read())
