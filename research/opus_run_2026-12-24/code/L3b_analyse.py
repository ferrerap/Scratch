"""Drift test. Usage: L3b_analyse.py DATA_DIR CPI_CSV"""
import pandas as pd,numpy as np,sys,json
D,CPI=sys.argv[1:3]; rng=np.random.default_rng(3)
s=pd.read_csv(f'{D}/L3b_sample.csv',dtype=str,keep_default_na=False).set_index('id'); pop=json.load(open(f'{D}/L3b_population.json'))
rd=lambda f:pd.read_csv(f'{D}/{f}',dtype=str,keep_default_na=False).set_index('id')
c=pd.concat([rd(f'L3b_codes_{k}.csv') for k in (1,2,3)]); ov=rd('L3b_codes_overlap.csv'); assert c.index.is_unique and set(c.index)==set(s.index)
for q in ('in_scope','type','erosion_helps','indexed','year_set'):
    a,b=c.loc[ov.index,q],ov[q]
    if q!='in_scope': k=(c.loc[ov.index,'in_scope']=='yes')&(ov.in_scope=='yes'); a,b=a[k],b[k]
    po=(a==b).mean(); pe=sum((a==v).mean()*(b==v).mean() for v in set(a)|set(b)); print('agreement',q,len(a),round(po,3),'kappa',round((po-pe)/(1-pe),3))
cp=pd.read_csv(CPI); cp.columns=['d','v']; cp['v']=pd.to_numeric(cp.v,errors='coerce'); cp['y']=cp.d.str[:4].astype(int); ann=cp.groupby('y').v.mean(); now=cp.v.dropna().iloc[-1]
d=s.join(c); d=d[d.in_scope=='yes'].copy(); d['w']=d.stratum.map({k:pop[k]/(s.stratum==k).sum() for k in pop})
d['prot']=d.indexed.isin(['yes_section','yes_other_law']).astype(float); d['yr']=pd.to_numeric(d.year_set,errors='coerce'); d['real']=[ann.get(max(y,1913),np.nan)/now-1 if y==y else np.nan for y in d.yr]
print('in scope',len(d),'of',len(s)); print('P1 protected share, weighted',round(np.average(d.prot,weights=d.w),3),'unweighted',round(d.prot.mean(),3)); print(d.indexed.value_counts().to_dict())
def wmed(x,w): o=np.argsort(x); x,w=np.array(x)[o],np.array(w)[o]; return x[np.searchsorted(np.cumsum(w),w.sum()/2)]
def line(g,l):
    n=g[(g.prot==0)&g.real.notna()]; print(f'{l:28} n={len(g):3} protected {np.average(g.prot,weights=g.w):.2f}  un-indexed: median year {int(wmed(n.yr,n.w)) if len(n) else 0} median real change {wmed(n.real,n.w) if len(n) else np.nan:.2f}')
line(d,'ALL')
for q in ('erosion_helps','type','stratum'):
    for v,g in d.groupby(q): line(g,v)
a,b=d[d.erosion_helps=='payer'],d[d.erosion_helps=='public']; f=lambda x:np.average(x.prot,weights=x.w); gap=f(b)-f(a)
bs=[f(b.iloc[rng.integers(0,len(b),len(b))])-f(a.iloc[rng.integers(0,len(a),len(a))]) for _ in range(4000)]
p=pd.concat([a,b]); lab=(p.erosion_helps=='public').values; pm=[]
for _ in range(4000): l=rng.permutation(lab); pm.append(f(p[l])-f(p[~l]))
print('P2 gap (public-gains minus payer-gains protected share)',round(gap,3),'95% CI',np.percentile(bs,[2.5,97.5]).round(3),'perm p two-sided',round((np.sum(np.abs(pm)>=abs(gap))+1)/4001,4))
for st in ('tax','other'):
    x,y=a[a.stratum==st],b[b.stratum==st]; print(' within',st,'payer-gains',len(x),round(x.prot.mean(),2),'public-gains',len(y),round(y.prot.mean(),2))
d.to_csv(f'{D}/L3b_coded.csv')
