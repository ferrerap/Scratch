"""F1 PARTIAL: one second-model coder (A), holdout sample only. This is NOT the planned test: plan 11 needs two coders and both samples.
The run was stopped by its usage rule before coder A reached the third sample and before coder B wrote anything.
Usage: F1_partial_onecoder.py OPUS_DATA_DIR CODES_A.csv OUT.csv"""
import pandas as pd,numpy as np,sys
OD,FA,OUT=sys.argv[1:4]; rng=np.random.default_rng(1225)
def kap(a,b):
    a,b=np.asarray(a),np.asarray(b); o=np.mean(a==b); e=sum(np.mean(a==v)*np.mean(b==v) for v in set(a)|set(b)); return o,((o-e)/(1-e) if e<1 else 1.0)
def ba(d,p):
    w,H=d.w.values,d.harm.values; return ((w*H*p).sum()/(w*H).sum()+(w*(1-H)*(1-p)).sum()/(w*(1-H)).sum())/2
def wt(d):
    d=d.reset_index(drop=True); d['w']=1/d.groupby('study').study.transform('size'); return d
def test(d,label,rules,n=2000):
    d=wt(d); u=d.study.unique(); G=[np.where(d.study.values==x)[0] for x in u]; b=np.concatenate(G)
    print(f'== {label}: {len(u)} studies, {len(d)} rows, weighted harm rate {np.average(d.harm,weights=d.w):.2f}')
    for r in rules:
        p=d[r].values.astype(float); o=ba(d,p); c=0
        for _ in range(n):
            q=np.empty(len(d)); q[b]=p[np.concatenate([G[j] for j in rng.permutation(len(u))])]; c+=ba(d,q)>=o-1e-12
        B=[]
        for _ in range(500):
            i=np.concatenate([G[j] for j in rng.integers(0,len(u),len(u))]); x=d.iloc[i]
            if 0<x.harm.sum()<len(x): B.append(ba(x,x[r].values.astype(float)))
        a,z=(p*d.w).sum(),((1-p)*d.w).sum()
        print(f"  {r:17} {o:.3f} [{np.percentile(B,2.5):.2f},{np.percentile(B,97.5):.2f}] p={(c+1)/(n+1):.4f}  harm if yes {(d.harm*p*d.w).sum()/a if a else np.nan:.2f}, if no {(d.harm*(1-p)*d.w).sum()/z if z else np.nan:.2f}")
s=pd.read_csv(f'{OD}/L2_holdout_scored.csv',keep_default_na=False).merge(pd.read_csv(f'{OD}/L2_holdout_key.csv').rename(columns={'row_id':'rid'}),on='rid')
s['recog_opus']=s.recog.astype(str).str.lower().eq('true'); s['harm']=s.harm.astype(float)
co={x:pd.read_csv(f'{OD}/L2_holdout_codes_{x}.csv',dtype=str,keep_default_na=False).set_index('bid').loc[s.bid] for x in 'AB'}
a=pd.read_csv(FA,dtype=str,keep_default_na=False).set_index('bid').loc[s.bid]
print('rows',len(s),'| second-model coder A against each first-model coder, agreement/kappa (first-model A against B in brackets):')
for v in ('payer','enforced','measured','user_judge','gain_from_neglect','forecast','recognised'):
    x,y,z=kap(a[v].values,co['A'][v].values),kap(a[v].values,co['B'][v].values),kap(co['A'][v].values,co['B'][v].values); print(f'  {v:18} {x[0]:.2f}/{x[1]:.2f}  {y[0]:.2f}/{y[1]:.2f}   [{z[0]:.2f}/{z[1]:.2f}]')
s['Neglect (new A)']=(a.gain_from_neglect.values=='yes')*1.; s['Forecast (new A)']=(a.forecast.values=='harm')*1.
s['Neglect (opus)']=((co['A'].gain_from_neglect.values=='yes')*1.+(co['B'].gain_from_neglect.values=='yes'))/2; s['Forecast (opus)']=((co['A'].forecast.values=='harm')*1.+(co['B'].forecast.values=='harm'))/2
s['rec_new']=a.recognised.values=='yes'; s['rec_any']=s.rec_new|s.recog_opus; s['study_rec_any']=s.groupby('study').rec_any.transform('max')
print('share coded yes: second-model A %.2f, first model %.2f | rows recognised by second-model A %d (studies %d), by first model %d'%(s['Neglect (new A)'].mean(),s['Neglect (opus)'].mean(),s.rec_new.sum(),s[s.rec_new].study.nunique(),s.recog_opus.sum()))
R=('Neglect (new A)','Forecast (new A)','Neglect (opus)','Forecast (opus)'); nc=s[s.is_cost!='yes']
test(nc[~nc.study_rec_any],'holdout, non-cost rows, studies no coder recognised',R)
test(nc[~nc.recog_opus],'holdout, 24 December frame',R[:2],1000)
for acc in ('fulltext','abstract'): test(nc[(~nc.study_rec_any)&(nc.access==acc)],'holdout '+acc,R[:1]+R[2:3],1000)
f=wt(nc[~nc.study_rec_any]); f['o']=f['Neglect (opus)'].map({1.:'both yes',.5:'split',0.:'both no'}); f['n']=f['Neglect (new A)'].map({1.:'yes',0.:'no'})
print('where they differ (first-model coders x second-model A): rows, studies, weighted harm rate')
for (o,n),g in f.groupby(['o','n']): print(f'  first model {o:8} second model {n:3}: {len(g):3} rows {g.study.nunique():3} studies, harm {np.average(g.harm,weights=g.w):.2f}')
s.drop(columns=['setting_neutral','quote','notes'],errors='ignore').to_csv(OUT,index=False)
