"""Neglect question and Rule A on unrecognised, non-cost rows of all three samples. Usage: L2_pool_all.py DATA_DIR"""
import pandas as pd,numpy as np,sys
D=sys.argv[1]; rng=np.random.default_rng(31); rd=lambda f:pd.read_csv(f'{D}/{f}',dtype=str,keep_default_na=False)
m=rd('L2_merged_scored.csv'); m=m[m.cost=='False'].reset_index(drop=True); k=pd.read_csv(f'{D}/L2_blind_key.csv').set_index('bid').rid; n=0; r=0; ra=0
for c in 'AB':
    x=pd.concat([rd(f'L2_codes_{c}_{i}.csv') for i in (1,2,3)]); x.index=x.bid.map(k); x=x.loc[m.rid]; n=n+(x.gain_from_neglect=='yes').values/2; r=r+(x.recognised=='yes').values; ra=ra+((x.payer!='user')&(x.enforced=='no')&(x.user_judge!='yes')).values/2
f=pd.DataFrame(dict(study='1_'+m.study,s='first',nq=n,ra=ra,harm=(m.effect_sign=='harm')*1.,sgn=m.effect_sign,rec=r>0)); f=f[~f.rec]
h=rd('L2_holdout_scored.csv'); h=h[(h.is_cost!='yes')&(h.recog=='False')]; c=rd('L2_confirm_scored.csv'); c=c[(c.is_cost!='yes')&(c.recog=='False')]
a=pd.concat([f,pd.DataFrame(dict(study='2_'+h.study,s='holdout',nq=h.neglect.astype(float),ra=h['Rule A'].astype(float),harm=h.harm.astype(float),sgn=h.effect_sign)),pd.DataFrame(dict(study='3_'+c.study,s='third',nq=c['Neglect only'].astype(float),ra=c['Rule A'].astype(float),harm=c.harm.astype(float),sgn=c.sg))]).reset_index(drop=True)
def ba(d,p): w=1/d.groupby('study').study.transform('size').values; H=d.harm.values; return ((w*H*p).sum()/(w*H).sum()+(w*(1-H)*(1-p)).sum()/(w*(1-H)).sum())/2
def t(d,l):
    st=d.study.values; u=pd.unique(st); G=[np.where(st==x)[0] for x in u]; b=np.concatenate(G); o=[]
    for q in ('nq','ra'):
        p=d[q].values; v=ba(d,p); e=0
        for _ in range(1500): z=np.empty(len(d)); z[b]=p[np.concatenate([G[i] for i in rng.permutation(len(u))])]; e+=ba(d,z)>=v-1e-12
        B=[]
        for _ in range(500):
            x=d.iloc[np.concatenate([G[i] for i in rng.integers(0,len(u),len(u))])]
            if 0<x.harm.sum()<len(x): B.append(ba(x,x[q].values))
        o.append(f'{q} {v:.3f} [{np.percentile(B,2.5):.2f},{np.percentile(B,97.5):.2f}] p={(e+1)/1501:.4f}')
    w=1/d.groupby('study').study.transform('size'); print(l,len(u),'studies',len(d),'rows',o,{int(v):{s:round(np.average(d.sgn[d.nq==v]==s,weights=w[d.nq==v]),2) for s in('benefit','null','harm')} for v in (0,1)})
for s in ('first','holdout','third'): t(a[a.s==s],s)
t(a[a.s!='first'],'holdout+third'); t(a,'all three')
