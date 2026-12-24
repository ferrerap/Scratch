"""Holdout test, per 05_L2_HOLDOUT_PLAN.md. Usage: L2_holdout_test.py DATA_DIR"""
import pandas as pd,numpy as np,sys,warnings; warnings.filterwarnings('ignore')
D=sys.argv[1]; rng=np.random.default_rng(9); rd=lambda f:pd.read_csv(f'{D}/{f}',dtype=str,keep_default_na=False)
h=rd('L2_holdout_studies.csv'); key=rd('L2_holdout_key.csv').set_index('bid').row_id
def prep(d,C):
    f=lambda q,v:np.mean([(C[k].loc[d.rid,q]==v).astype(float).values for k in 'AB'],axis=0)
    X=lambda k:C[k].loc[d.rid]
    ru={k:dict(pay=(X(k).payer!='user').values,ne=(X(k).enforced=='no').values,uj=(X(k).user_judge!='yes').values,g=(X(k).gain_from_neglect=='yes').values,fc=(X(k).forecast=='harm').values) for k in 'AB'}
    m=lambda fn:np.mean([fn(ru[k]).astype(float) for k in 'AB'],axis=0)
    d['Rule A']=m(lambda r:r['pay']&r['ne']&r['uj']); d['Rule B']=m(lambda r:r['pay']&r['ne']&r['uj']&r['g']); d['Rule C']=m(lambda r:r['ne']); d['Conflict rule']=m(lambda r:r['ne']&r['g']); d['Neglect only']=m(lambda r:r['g']); d['Forecast']=m(lambda r:r['fc'])
    d['unpaid']=f('enforced','no'); d['unmeas']=f('measured','no'); d['neglect']=f('gain_from_neglect','yes')
    d['recog']=(X('A').recognised=='yes').values|(X('B').recognised=='yes').values; d['harm']=(d.effect_sign=='harm').astype(float); return d
C={k:rd(f'L2_holdout_codes_{k}.csv').assign(rid=lambda x:x.bid.map(key)).set_index('rid') for k in 'AB'}
h=h[h.cand!='h171']  # suspected synthetic paper, dropped before coding
h=h.rename(columns={'row_id':'rid','study_key':'study'}); fl={'benefit':'harm','harm':'benefit','null':'null'}; w=h.treatment_direction=='weakens'; h.loc[w,'effect_sign']=h.loc[w,'effect_sign'].map(fl); h=prep(h[h.effect_sign.isin(fl)].reset_index(drop=True),C)
for q in ('payer','enforced','measured','user_judge','gain_from_neglect','forecast','recognised'):
    a,b=C['A'][q],C['B'][q].reindex(C['A'].index); po=(a==b).mean(); pe=sum((a==v).mean()*(b==v).mean() for v in set(a)|set(b)); print('agreement',q,round(po,2),'kappa',round((po-pe)/(1-pe),2) if pe<1 else None)
P=['Rule A','Rule B','Rule C','Conflict rule','Neglect only','Forecast']
def ba(h,p,w): 
    a,b=(w*h).sum(),(w*(1-h)).sum(); return np.nan if a==0 or b==0 else ((w*h*p).sum()/a+(w*(1-h)*(1-p)).sum()/b)/2
def test(d,lab):
    d=d.reset_index(drop=True); w=(1/d.groupby('study').rid.transform('size')).values; H=d.harm.values; u,ix=np.unique(d.study.values,return_inverse=True); G=[np.where(ix==i)[0] for i in range(len(u))]
    print(f'\n== {lab}: {len(u)} studies, {len(d)} rows, weighted harm rate {np.average(H,weights=w):.2f}')
    for k in P:
        p=d[k].values; o=ba(H,p,w); bs=[ba(H[i],p[i],w[i]) for i in (np.concatenate([G[j] for j in rng.integers(0,len(u),len(u))]) for _ in range(1000))]; lo,hi=np.nanpercentile(bs,[2.5,97.5])
        base=np.concatenate(G); c=0
        for _ in range(2000): q=np.empty(len(p)); q[base]=p[np.concatenate([G[j] for j in rng.permutation(len(u))])]; c+=ba(H,q,w)>=o-1e-12
        hp=np.average(H,weights=w*p) if (w*p).sum() else np.nan; hn=np.average(H,weights=w*(1-p)) if (w*(1-p)).sum() else np.nan
        print(f'  {k:14} balanced accuracy {o:.3f} [{lo:.2f},{hi:.2f}] p={(c+1)/2001:.4f}  harm where predicted {hp:.2f}, not predicted {hn:.2f}')
def cell(d,a,b):
    for (x,y),g in d[(d[a]!=.5)&(d[b]!=.5)].groupby([a,b]): w=1/g.groupby('study').rid.transform('size'); print(f'   {a}={x:.0f} {b}={y:.0f}: harm {np.average(g.harm,weights=w):.2f} benefit {np.average(g.effect_sign=="benefit",weights=w):.2f} rows {len(g)} studies {g.study.nunique()}')
n=h[h.is_cost!='yes']; test(n[~n.recog],'MAIN: holdout, unrecognised, no cost rows'); test(n[(~n.recog)&(n.borderline!='True')],'holdout, unrecognised, without borderline studies'); test(n,'holdout, all, no cost rows'); test(n[(~n.recog)&(n.access=='fulltext')],'holdout, unrecognised, full text')
u=n[~n.recog]; print('H3'); cell(u,'unpaid','unmeas'); cell(u,'unpaid','neglect')
for t,g in u.groupby('treatment_type'):
    if g.study.nunique()>=6 and g.harm.nunique()==2: test(g,'type '+t)
# pooled with first set
k0=rd('L2_blind_key.csv').set_index('bid').rid; C0={k:pd.concat([rd(f'L2_codes_{k}_{i}.csv') for i in (1,2,3)]).assign(rid=lambda x:x.bid.map(k0)).set_index('rid') for k in 'AB'}
f=rd('L2_merged_scored.csv'); f=f[f.cost=='False'][['rid','study','effect_sign','treatment_type','access']].reset_index(drop=True); f=prep(f,C0); test(pd.concat([f[~f.recog],u],ignore_index=True),'POOLED unrecognised, first set + holdout')
q=pd.concat([f[~f.recog],u],ignore_index=True); cell(q,'unpaid','unmeas'); cell(q,'unpaid','neglect'); h.to_csv(f'{D}/L2_holdout_scored.csv',index=False)
