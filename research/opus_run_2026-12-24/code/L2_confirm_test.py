"""Confirmation test, per 07_L2_CONFIRMATION_PLAN.md. Written before the data were collected. Usage: L2_confirm_test.py DATA_DIR"""
import pandas as pd,numpy as np,sys
from math import comb
D=sys.argv[1]; rng=np.random.default_rng(12); s=pd.read_csv(f'{D}/L2_confirm_studies.csv',dtype=str,keep_default_na=False); k=pd.read_csv(f'{D}/L2_confirm_key.csv'); s=s.merge(k,on='row_id')
C={x:pd.read_csv(f'{D}/L2_confirm_codes_{x}.csv',dtype=str,keep_default_na=False).set_index('bid').loc[s.bid] for x in 'AB'}
def kap(a,b): 
    o=np.mean(a==b); e=sum(np.mean(a==v)*np.mean(b==v) for v in set(a)|set(b)); return o,(o-e)/(1-e) if e<1 else 1
for c in ('payer','enforced','measured','user_judge','gain_from_neglect','forecast','recognised'): print(c,'agree %.2f kappa %.2f'%kap(C['A'][c].values,C['B'][c].values))
m=lambda f:sum(f(C[x]).values.astype(float) for x in 'AB')/2
s['Neglect only']=m(lambda c:c.gain_from_neglect=='yes'); s['Rule A']=m(lambda c:(c.payer!='user')&(c.enforced=='no')&(c.user_judge!='yes')); s['Rule B']=m(lambda c:(c.payer!='user')&(c.enforced=='no')&(c.user_judge!='yes')&(c.gain_from_neglect=='yes')); s['Conflict rule']=m(lambda c:(c.gain_from_neglect=='yes')&(c.enforced=='no')); s['Forecast']=m(lambda c:c.forecast=='harm'); s['recog']=m(lambda c:c.recognised=='yes')>0
fl={'harm':'benefit','benefit':'harm','null':'null'}; s['sg']=[fl[e] if t=='weakens' else e for e,t in zip(s.effect_sign,s.treatment_direction)]; s['harm']=(s.sg=='harm')*1.; s['study']=s.study_key
def ba(d,p): w,H=d.w.values,d.harm.values; return ((w*H*p).sum()/(w*H).sum()+(w*(1-H)*(1-p)).sum()/(w*(1-H)).sum())/2
def wt(d): d=d.reset_index(drop=True); d['w']=1/d.groupby('study').study.transform('size'); return d
def test(d,l,rules=('Neglect only','Conflict rule','Rule B','Rule A','Forecast'),n=2000):
    if d.harm.sum()==0 or d.study.nunique()<5: print('\n==',l,'too few'); return
    d=wt(d); u=d.study.unique(); G=[np.where(d.study.values==x)[0] for x in u]; b=np.concatenate(G); print(f'\n== {l}: {len(u)} studies, {len(d)} rows, harm rate {np.average(d.harm,weights=d.w):.2f}')
    for r in rules:
        p=d[r].values; o=ba(d,p); c=0
        for _ in range(n): q=np.empty(len(d)); q[b]=p[np.concatenate([G[j] for j in rng.permutation(len(u))])]; c+=ba(d,q)>=o-1e-12
        B=[]
        for _ in range(500):
            i=np.concatenate([G[j] for j in rng.integers(0,len(u),len(u))]); x=d.iloc[i]
            if 0<x.harm.sum()<len(x): B.append(ba(x,x[r].values))
        a,z=(p*d.w).sum(),((1-p)*d.w).sum(); print(f"  {r:14} {o:.3f} [{np.percentile(B,2.5):.2f},{np.percentile(B,97.5):.2f}] p={(c+1)/(n+1):.4f} harm if yes {(d.harm*p*d.w).sum()/a if a else np.nan:.2f}, if no {(d.harm*(1-p)*d.w).sum()/z if z else np.nan:.2f}")
N=s[(~s.recog)&(s.is_cost!='yes')]
test(N,'C1 MAIN: unrecognised, non-cost'); test(N[N.outcome_kind=='quality_or_harm'],'C2 quality or harm outcomes'); test(N[N.outcome_kind=='volume_or_price'],'volume or price outcomes'); test(N[N.borderline!='yes'],'without borderline'); test(N[N.access=='fulltext'],'full text'); test(s[s.is_cost!='yes'],'all rows incl. recognised')
v=N.assign(v=N.sg.map({'harm':-1,'null':0,'benefit':1}))
for c in ('Neglect only','Rule A'):
    W=L=T=0
    for _,g in v.groupby('study'):
        a,b=g[g[c]>.5].v,g[g[c]<.5].v
        if len(a) and len(b): W+=a.mean()<b.mean(); L+=a.mean()>b.mean(); T+=a.mean()==b.mean()
    n=W+L; print('C3 within study',c,'right',W,'wrong',L,'ties',T,'p %.4f'%(sum(comb(n,j) for j in range(W,n+1))/2**n))
for t,g in N.groupby('treatment_type'): test(g,'type '+t,('Neglect only',),500)
w=wt(N); [print('neglect',x,{q:round(np.average(g.sg==q,weights=g.w),2) for q in ('benefit','null','harm')},len(g),g.study.nunique()) for x,g in w.groupby('Neglect only')]
s.to_csv(f'{D}/L2_confirm_scored.csv',index=False)
