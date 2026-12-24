"""Merge second coder and fate audit. Usage: L3_carbon_audit_merge.py DATA_DIR"""
import pandas as pd,sys
from scipy.stats import fisher_exact
D=sys.argv[1]; rd=lambda f:pd.read_csv(f'{D}/{f}',dtype=str,keep_default_na=False)
d=rd('L3_carbon_instruments.csv'); d=d[d.at_risk_set=='yes'].reset_index(drop=True); d['cid']=rd('L3_carbon_ids.csv').cid.values; d=d.set_index('cid'); v=rd('L3_visible_codes_second.csv').set_index('cid'); f=rd('L3_fate_audit.csv').set_index('cid')
d['ended']=~d.status.str.contains('in force|contested'); d['fate']=['in_force' if not e else 'replaced' if 'replaced' in m else 'paused' if s.startswith('paused') else 'ended' for e,m,s in zip(d.ended,d.end_mode,d.status)]; d['rev']=d.fate.isin(['ended','paused'])
for c in ('household_visible','covers_road_fuel'):
    a,b=d[c],v[c].reindex(d.index); po=(a==b).mean(); pe=sum((a==x).mean()*(b==x).mean() for x in ('yes','no')); print(c,'agree',round(po,3),'kappa',round((po-pe)/(1-pe),2)); print('  differ:',[(d.name[i],a[i],b[i],d.fate[i]) for i in d.index if a[i]!=b[i]])
j=d.loc[f.index]; print(pd.crosstab(j.fate,f.status)); print('  differ:',[(d.name[i],j.fate[i],f.status[i],f.comment[i][:140]) for i in f.index if j.fate[i]!=f.status[i]])
can=d.jurisdiction.str.contains('Canada|Alberta|British Columbia|Ontario|Quebec|Québec|Saskatch|Manitoba|Nova Scotia|New Brunswick|Newfoundland|Northwest|Prince Edward|Yukon|Nunavut')
def t(vis,rev,l):
    for lab,m in (('all',can|~can),('without Canada',~can)):
        a=(vis=='yes')&m; b=(vis=='no')&m; q=[[rev[a].sum(),(~rev[a]).sum()],[rev[b].sum(),(~rev[b]).sum()]]; print(f'{l:42}{lab:15}{q[0][0]}/{a.sum()} vs {q[1][0]}/{b.sum()} p={fisher_exact(q)[1]:.2f}')
vb=v.household_visible.reindex(d.index); rb=d.rev.copy()
for i in f.index: rb[i]=f.status[i] in('ended','paused')
t(d.household_visible,d.rev,'first coder'); t(vb,d.rev,'second coder visibility'); t(vb,rb,'second coder visibility + audited fates')
r=d[d.rev]; k=[i for i in r.index if i in f.index]; print(pd.DataFrame({'name':r.name[k],'party1':r.party_change_before_end[k],'party2':f.party_change[k],'how1':r.end_mode[k],'how2':f.how_ended[k],'start2':f.start_year[k],'end1':r.end_year[k],'end2':f.end_year[k]}).to_string())
