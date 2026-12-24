"""Stress tests of the holdout result. Usage: L2_holdout_stress.py DATA_DIR"""
import pandas as pd,numpy as np,sys,warnings; warnings.filterwarnings('ignore')
import statsmodels.api as sm
from math import comb
D=sys.argv[1]; rng=np.random.default_rng(2); h=pd.read_csv(f'{D}/L2_holdout_scored.csv',keep_default_na=False); h=h[(h.is_cost!='yes')&(h.recog.astype(str)=='False')].reset_index(drop=True); h['w']=1/h.groupby('study').rid.transform('size')
ba=lambda d,p:((d.w*d.harm*p).sum()/(d.w*d.harm).sum()+(d.w*(1-d.harm)*(1-p)).sum()/(d.w*(1-d.harm)).sum())/2
key=pd.read_csv(f'{D}/L2_holdout_key.csv').set_index('bid').row_id
for k in 'AB':
    c=pd.read_csv(f'{D}/L2_holdout_codes_{k}.csv',keep_default_na=False); c.index=c.bid.map(key); c=c.loc[h.rid]; print('coder',k,'alone: neglect',round(ba(h,(c.gain_from_neglect=='yes').astype(float).values),3),'conflict',round(ba(h,((c.gain_from_neglect=='yes')&(c.enforced=='no')).astype(float).values),3),'rule B',round(ba(h,((c.payer!='user')&(c.enforced=='no')&(c.user_judge!='yes')&(c.gain_from_neglect=='yes')).astype(float).values),3))
base=np.average(h.harm,weights=h.w); p=[]
for s,t in zip(h.study,h.treatment_type): m=(h.study!=s)&(h.treatment_type==t); p.append(float(np.average(h.harm[m],weights=h.w[m])>base) if m.any() else 0.)
print('rival, treatment type above-average harm',round(ba(h,np.array(p)),3))
for t in h.treatment_type.unique(): x=h[h.treatment_type!=t]; print('without',t,'neglect',round(ba(x,x.neglect.values),3),'rule B',round(ba(x,x['Rule B'].values),3))
x=h[~h.country.str.contains('China|Kazakh')]; print('without China/Kazakhstan',x.study.nunique(),'neglect',round(ba(x,x.neglect.values),3),'rule B',round(ba(x,x['Rule B'].values),3))
def reg(d,cols):
    r=sm.WLS(d.harm,sm.add_constant(d[cols].astype(float)),weights=d.w).fit(cov_type='cluster',cov_kwds={'groups':pd.factorize(d.study)[0]}); return {c:(round(r.params[c],2),round(r.pvalues[c],4)) for c in cols}
h['unjudge']=((h['Rule A']>0)).astype(float)
print(reg(h,['neglect','unpaid','unmeas'])); print('with forecast',reg(h,['neglect','Forecast'])); 
sg=h.effect_sign.map({'harm':-1,'null':0,'benefit':1}); 
for c in ('neglect','Rule A'):
    W=L=T=0
    for s,g in h.assign(v=sg).groupby('study'):
        a,b=g[g[c]>.5],g[g[c]<.5]
        if len(a) and len(b): q,r=a.v.mean(),b.v.mean(); W+=q<r; L+=q>r; T+=q==r
    n=W+L; print('within study',c,'right',W,'wrong',L,'ties',T,'one-sided p',round(sum(comb(n,j) for j in range(W,n+1))/2**n,4))
for v,g in h[h.neglect!=.5].groupby('neglect'): print('neglect',v,{s:round(np.average(g.effect_sign==s,weights=g.w),2) for s in('benefit','null','harm')},len(g),g.study.nunique())
def ci(d):
    u=d.study.unique(); G={s:d[d.study==s] for s in u}; o=[]
    for _ in range(600): b=pd.concat([G[s] for s in rng.choice(u,len(u))]); a=b[b.neglect==1]; c=b[b.neglect==0]; o.append(np.average(a.harm,weights=a.w)-np.average(c.harm,weights=c.w))
    return np.percentile(o,[2.5,97.5]).round(2)
print('harm-rate gap by neglect, 95% interval',ci(h))
