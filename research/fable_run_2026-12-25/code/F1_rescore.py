"""F1: rescore the 24 December prediction with a second model's blind codes. Written before those codes existed.
Usage: F1_rescore.py OPUS_DATA_DIR CODES_DIR_A CODES_DIR_B OUT_CSV   (CODES_DIR_x holds holdout_codes_x.csv and confirm_codes_x.csv)"""
import pandas as pd,numpy as np,sys
OD,DA,DB,OUT=sys.argv[1:5]; rng=np.random.default_rng(1225)
def kap(a,b):
    a,b=np.asarray(a),np.asarray(b); o=np.mean(a==b); e=sum(np.mean(a==v)*np.mean(b==v) for v in set(a)|set(b)); return o,((o-e)/(1-e) if e<1 else 1.0)
def ba(d,p):
    w,H=d.w.values,d.harm.values; return ((w*H*p).sum()/(w*H).sum()+(w*(1-H)*(1-p)).sum()/(w*(1-H)).sum())/2
def wt(d):
    d=d.reset_index(drop=True); d['w']=1/d.groupby('study').study.transform('size'); return d
def test(d,label,rules,n=2000):
    if len(d)==0 or d.harm.sum()==0 or d.harm.sum()==len(d) or d.study.nunique()<5: print(f'== {label}: too few'); return {}
    d=wt(d); u=d.study.unique(); G=[np.where(d.study.values==x)[0] for x in u]; b=np.concatenate(G); out={}
    print(f'== {label}: {len(u)} studies, {len(d)} rows, weighted harm rate {np.average(d.harm,weights=d.w):.2f}')
    for r in rules:
        p=d[r].values.astype(float); o=ba(d,p); c=0
        for _ in range(n):
            q=np.empty(len(d)); q[b]=p[np.concatenate([G[j] for j in rng.permutation(len(u))])]; c+=ba(d,q)>=o-1e-12
        B=[]
        for _ in range(500):
            i=np.concatenate([G[j] for j in rng.integers(0,len(u),len(u))]); x=d.iloc[i]
            if 0<x.harm.sum()<len(x): B.append(ba(x,x[r].values.astype(float)))
        a,z=(p*d.w).sum(),((1-p)*d.w).sum(); pv=(c+1)/(n+1); out[r]=(o,pv)
        print(f"  {r:16} {o:.3f} [{np.percentile(B,2.5):.2f},{np.percentile(B,97.5):.2f}] p={pv:.4f}  harm if yes {(d.harm*p*d.w).sum()/a if a else np.nan:.2f}, if no {(d.harm*(1-p)*d.w).sum()/z if z else np.nan:.2f}")
    return out
rows=[]
for smp in ('holdout','confirm'):
    s=pd.read_csv(f'{OD}/L2_{smp}_scored.csv',keep_default_na=False)
    if smp=='holdout': s=s.merge(pd.read_csv(f'{OD}/L2_holdout_key.csv').rename(columns={'row_id':'rid'}),on='rid')
    s['sample']=smp; s['recog_opus']=s.recog.astype(str).str.lower().eq('true'); s['harm']=s.harm.astype(float)
    cod={('opus',x):pd.read_csv(f'{OD}/L2_{smp}_codes_{x}.csv',dtype=str,keep_default_na=False).set_index('bid') for x in 'AB'}
    cod[('new','A')]=pd.read_csv(f'{DA}/{smp}_codes_A.csv',dtype=str,keep_default_na=False).set_index('bid'); cod[('new','B')]=pd.read_csv(f'{DB}/{smp}_codes_B.csv',dtype=str,keep_default_na=False).set_index('bid')
    for (m,x),c in cod.items():
        c=c.loc[s.bid]; s[f'neg_{m}_{x}']=(c.gain_from_neglect.values=='yes')*1.; s[f'fc_{m}_{x}']=(c.forecast.values=='harm')*1.; s[f'rec_{m}_{x}']=(c.recognised.values=='yes')
    rows.append(s[['sample','bid','study','harm','is_cost','access','recog_opus']+[c for c in s.columns if c[:4] in('neg_','fc_n','fc_o','rec_')]])
d=pd.concat(rows,ignore_index=True)
d['Neglect (new)']=(d.neg_new_A+d.neg_new_B)/2; d['Forecast (new)']=(d.fc_new_A+d.fc_new_B)/2; d['Neglect (opus)']=(d.neg_opus_A+d.neg_opus_B)/2; d['Forecast (opus)']=(d.fc_opus_A+d.fc_opus_B)/2
d['rec_new']=d.rec_new_A|d.rec_new_B; d['rec_any']=d.rec_new|d.recog_opus
d['study_rec_any']=d.groupby(['sample','study']).rec_any.transform('max'); d.to_csv(OUT,index=False)
print('ROWS',d.groupby('sample').size().to_dict(),'| non-cost',(d.is_cost!='yes').groupby(d['sample']).sum().to_dict())
print('\n-- 1. Agreement on gain_from_neglect (all rows)')
for smp,g in list(d.groupby('sample'))+[('both',d)]:
    cr=[kap(g[f'neg_opus_{x}'],g[f'neg_new_{y}']) for x in 'AB' for y in 'AB']
    print(f"  {smp:8} cross-model mean agree {np.mean([c[0] for c in cr]):.3f} kappa {np.mean([c[1] for c in cr]):.3f} | opus A-B %.3f/%.3f | new A-B %.3f/%.3f"%(kap(g.neg_opus_A,g.neg_opus_B)+kap(g.neg_new_A,g.neg_new_B)), '| share yes: opus %.2f new %.2f'%(g['Neglect (opus)'].mean(),g['Neglect (new)'].mean()))
print('\n-- recognition: rows flagged by new coders',d.groupby('sample').rec_new.sum().to_dict(),'by opus',d.groupby('sample').recog_opus.sum().to_dict(),'| studies with any flag',{k:int(g.groupby('study').rec_any.max().sum()) for k,g in d.groupby('sample')})
R=('Neglect (new)','Forecast (new)','Neglect (opus)','Forecast (opus)'); nc=d[d.is_cost!='yes']
print('\n-- 2. PRIMARY: non-cost rows, studies no coder recognised')
res={smp:test(nc[(nc['sample']==smp)&(~nc.study_rec_any)],smp,R) for smp in ('confirm','holdout')}
print('\n-- sensitivity: row-level exclusion (24 December method plus new flags)')
for smp in ('confirm','holdout'): test(nc[(nc['sample']==smp)&(~nc.rec_any)],smp,R[:2],1000)
print('\n-- sensitivity: 24 December frame (opus flags only)')
for smp in ('confirm','holdout'): test(nc[(nc['sample']==smp)&(~nc.recog_opus)],smp,R,1000)
print('\n-- by source read')
for smp in ('confirm','holdout'):
    for a in ('fulltext','abstract'): test(nc[(nc['sample']==smp)&(~nc.study_rec_any)&(nc.access==a)],smp+' '+a,R[:1],1000)
c,h=res['confirm'].get(R[0],(np.nan,1)),res['holdout'].get(R[0],(np.nan,1))
ok_c=c[0]>=0.65 and c[1]<0.05; ok_h=h[0]>=0.60 and h[1]<0.05
print('\nVERDICT:', 'HOLDS' if ok_c and ok_h else 'WEAKENED' if (c[0]<0.60 or c[1]>=0.05) else 'PARTLY HOLDS', '| confirm pass',ok_c,'holdout pass',ok_h)
