"""Apply sign audit and leak ratings to the confirmation sample. Usage: L2_stress_apply.py DATA_DIR"""
import pandas as pd,numpy as np,sys
D=sys.argv[1]; rng=np.random.default_rng(8); rd=lambda f:pd.read_csv(f'{D}/{f}',dtype=str,keep_default_na=False)
s=rd('L2_confirm_scored.csv').set_index('row_id'); a=rd('stress/L2_confirm_sign_audit.csv').set_index('row_id'); j=a.join(s[['effect_sign','treatment_direction','study_key','outcome_neutral','Neglect only','recog','access']])
k=j[j.sign_as_run.isin(['harm','benefit','null'])]; print('sign agreement',(k.sign_as_run==k.effect_sign).sum(),len(k)); print(k[k.sign_as_run!=k.effect_sign][['study_key','outcome_neutral','effect_sign','sign_as_run','comment']].to_string(max_colwidth=90))
print(pd.crosstab(j.treatment_direction,j.treatment_strengthens)); g=j[j.provider_gain!='unclear']; print('auditor vs coders on neglect',((g.provider_gain=='yes')*1.==g['Neglect only'].astype(float)).sum(),len(g))
def ba(d,p): w=1/d.groupby('study_key').study_key.transform('size'); H=d.H; return ((w*H*p).sum()/(w*H).sum()+(w*(1-H)*(1-p)).sum()/(w*(1-H)).sum())/2
def perm(d,p):
    st=d.study_key.values; u=pd.unique(st); G=[np.where(st==x)[0] for x in u]; b=np.concatenate(G); o=ba(d,p); c=0
    for _ in range(1000): q=np.empty(len(d)); q[b]=p[np.concatenate([G[i] for i in rng.permutation(len(u))])]; c+=ba(d,q)>=o-1e-12
    return round(o,3),round((c+1)/1001,4),len(d),len(u)
N=s[(s.recog=='False')&(s.is_cost!='yes')].copy(); N['H']=(N.sg=='harm')*1.; n=N['Neglect only'].astype(float).values; print('recorded',perm(N,n))
fl={'harm':'benefit','benefit':'harm','null':'null'}; M=N.copy()
for i in k.index.intersection(M.index): M.loc[i,'H']=float((fl[k.sign_as_run[i]] if k.treatment_strengthens[i]=='no' else k.sign_as_run[i])=='harm')
print('audited signs swapped in',perm(M,n))
x=j[(j.provider_gain!='unclear')&j.sign_as_run.isin(['harm','benefit','null'])&(j.recog=='False')].copy(); x['H']=[(fl[q] if t=='no' else q)=='harm' for q,t in zip(x.sign_as_run,x.treatment_strengthens)]; x['H']=x.H*1.; print('auditor alone, own neglect judgement and own signs',perm(x,(x.provider_gain=='yes').values*1.))
l=rd('stress/L2_leak_ratings.csv').set_index('id'); N['hint']=N.bid.map(l.hint); 
for lab,q in (('no hint',N.hint=='none'),('no strong hint',N.hint!='strong')): print(lab,perm(N[q],N[q]['Neglect only'].astype(float).values))
for ac,q in N.groupby('access'): print(ac,'hints',q.hint.value_counts().to_dict())
