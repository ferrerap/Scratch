"""Recompute the carbon-instrument comparisons from the CSV. Usage: L3_carbon_recheck.py DATA_DIR"""
import pandas as pd,sys,numpy as np
from scipy.stats import fisher_exact
import statsmodels.api as sm
d=pd.read_csv(f'{sys.argv[1]}/L3_carbon_instruments.csv',dtype=str,keep_default_na=False)
print(d.status.value_counts().to_dict(),d.at_risk_set.value_counts().to_dict(),d.end_mode.value_counts().to_dict())
r=d[d.at_risk_set=='yes'].copy(); r['ended']=~r.status.str.contains('in force|contested'); r['rev']=r.ended&~r.end_mode.str.contains('replaced')
r['s']=pd.to_numeric(r.start_year); r['e']=pd.to_numeric(r.end_year,errors='coerce').fillna(2026); r['yrs']=(r.e-r.s).clip(lower=.5)
r['can']=r.jurisdiction.str.contains('Canada|Alberta|British Columbia|Ontario|Quebec|Québec|Saskatch|Manitoba|Nova Scotia|New Brunswick|Newfoundland|Northwest|Prince Edward|Yukon|Nunavut')
print(len(r),r.rev.sum(),'canadian',r.can.sum())
def t(x,c,l):
    a,b=x[x[c]=='yes'],x[x[c]=='no']; print(f'{l:32}{c:18}{a.rev.sum()}/{len(a)} vs {b.rev.sum()}/{len(b)}  p={fisher_exact([[a.rev.sum(),(~a.rev).sum()],[b.rev.sum(),(~b.rev).sum()]])[1]:.3f}  per100y {100*a.rev.sum()/a.yrs.sum():.2f} vs {100*b.rev.sum()/b.yrs.sum():.2f}')
for c in ('household_visible','covers_road_fuel'):
    t(r,c,'all'); t(r[~r.can],c,'without Canada'); t(r[r.can],c,'Canada only')
print('ended share without price known:', (r.price_latest_usd=='').mean())
# first-years hazard
for lo,hi in ((0,3),(3,8),(8,40)):
    ex=((r.yrs.clip(upper=hi)-lo).clip(lower=0)).sum(); ev=(r.rev&(r.yrs>lo)&(r.yrs<=hi)).sum() if lo else (r.rev&(r.yrs<=hi)).sum(); print('age',lo,hi,ev,round(ex),round(100*ev/ex,2))
print(r[r.rev][['name','s','e','household_visible','can','end_mode','party_change_before_end']].to_string())
# discrete hazard: visible, Canada, age
print('no start year:',r[r.s.isna()].name.tolist()); r=r[r.s.notna()]; rows=[]
for i,x in r.iterrows():
    for y in range(int(x.s),int(max(x.e,x.s+1))): rows.append((x.rev and y==int(max(x.e,x.s+1))-1,x.household_visible=='yes',x.can,y-x.s<5,x.level!='national'))
z=pd.DataFrame(rows,columns=['ev','vis','can','young','sub']).astype(float)
for k in (['vis'],['vis','can'],['vis','can','young','sub']):
    m=sm.GLM(z.ev,sm.add_constant(z[k]),family=sm.families.Binomial()).fit(); print(k,{c:(round(np.exp(m.params[c]),2),round(m.pvalues[c],3)) for c in k})
