"""Which parts of the rule do the work, and does recognition explain it? Usage: L2_decompose.py DATA_DIR"""
import pandas as pd,numpy as np,sys,warnings; warnings.filterwarnings('ignore')
import statsmodels.api as sm
D=sys.argv[1]; m=pd.read_csv(f'{D}/L2_merged_scored.csv',keep_default_na=False); key=pd.read_csv(f'{D}/L2_blind_key.csv').set_index('bid').rid
C={k:pd.concat([pd.read_csv(f'{D}/L2_codes_{k}_{i}.csv',dtype=str,keep_default_na=False) for i in (1,2,3)]) for k in 'AB'}
for k in C: C[k].index=C[k].bid.map(key)
d=m[(m.cost.astype(str)=='False')].copy(); d['w']=1/d.groupby('study').rid.transform('size'); d['h']=(d.effect_sign=='harm').astype(float)
f=lambda q,v:np.mean([(C[k].loc[d.rid,q]==v).astype(float).values for k in 'AB'],axis=0)
d['unpaid']=f('enforced','no'); d['third']=1-f('payer','user'); d['nojudge']=1-f('user_judge','yes'); d['neglect']=f('gain_from_neglect','yes'); d['unmeas']=f('measured','no'); d['recog']=np.maximum(*[(C[k].loc[d.rid,'recognised']=='yes').values for k in 'AB'])
print('assembler v coder A: paid agreement',(d.outcome_paid_or_enforced.str[:2].eq('no').values==(C['A'].loc[d.rid,'enforced']=='no').values).mean())
def hr(g): return f"harm {np.average(g.h,weights=g.w):.2f} benefit {np.average(g.effect_sign=='benefit',weights=g.w):.2f} rows {len(g)} studies {g.study.nunique()}"
print('--- cells: paid/unpaid x measured'); 
for (u,x),g in d[(d.unpaid!=.5)&(d.unmeas!=.5)].groupby(['unpaid','unmeas']): print('unpaid',u,'unmeasured',x,hr(g))
print('--- unpaid x neglect');
for (u,x),g in d[(d.unpaid!=.5)&(d.neglect!=.5)].groupby(['unpaid','neglect']): print('unpaid',u,'gain from neglect',x,hr(g))
print('--- unpaid x user can judge')
for (u,x),g in d[(d.unpaid!=.5)&(d.nojudge!=.5)].groupby(['unpaid','nojudge']): print('unpaid',u,'user cannot judge',x,hr(g))
print('--- unpaid by payer');
for (u,x),g in d[(d.unpaid!=.5)&(d.third!=.5)].groupby(['unpaid','third']): print('unpaid',u,'third-party payer',x,hr(g))
print('--- by recognition')
for (u,x),g in d[(d.unpaid!=.5)].groupby(['recog','unpaid']): print('recognised',u,'unpaid',x,hr(g))
for (u,x),g in d[(d.neglect!=.5)].groupby(['recog','neglect']): print('recognised',u,'neglect',x,hr(g))
print('--- by treatment')
for (u,x),g in d[(d.unpaid!=.5)].groupby(['treatment_type','unpaid']): print(f'{u:24} unpaid {x}',hr(g))
def reg(x,cols,dums=None):
    X=x[cols].astype(float)
    if dums: X=pd.concat([X,pd.get_dummies(x[dums],drop_first=True).astype(float)],axis=1)
    r=sm.WLS(x.h,sm.add_constant(X),weights=x.w).fit(cov_type='cluster',cov_kwds={'groups':pd.factorize(x.study)[0]}); return {c:(round(r.params[c],3),round(r.bse[c],3),round(r.pvalues[c],4)) for c in cols}
cols=['unpaid','third','nojudge','neglect','unmeas']
print('LPM alone each',{c:reg(d,[c])[c] for c in cols}); print('LPM all',reg(d,cols)); print('LPM all + treatment type',reg(d,cols,'treatment_type')); print('LPM + coarse sector',reg(d,cols,'csector'))
s=d[d.strong.astype(str)=='True']; print('strong designs',reg(s,cols)); print('unrecognised',reg(d[~d.recog],cols))
x=d.copy(); 
for c in cols+['h']: x[c]=x[c]-x.groupby('study')[c].transform('mean')
r=sm.OLS(x.h,x[cols]).fit(cov_type='cluster',cov_kwds={'groups':pd.factorize(x.study)[0]}); print('within-study FE',{c:(round(r.params[c],3),round(r.bse[c],3),round(r.pvalues[c],4)) for c in cols})
