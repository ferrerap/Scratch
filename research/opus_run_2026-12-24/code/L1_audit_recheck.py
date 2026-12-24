"""Coordinator recheck of the audit's main Line 1 points. Usage: L1_audit_recheck.py WID_EXTRACT US_SHARES_CSV"""
import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1]); C='US CA GB IE AU NZ FR DE IT ES PT GR NL BE LU AT CH SE NO DK FI IS JP KR'.split(); rng=np.random.default_rng(5)
P=lambda v,p:d[(d.variable==v)&(d.percentile==p)].pivot_table(index='year',columns='country',values='value')
L=lambda t,a,b:(100*(np.log(t.loc[b])-np.log(t.loc[a]))/(b-a)).reindex(C)
m=L(P('anninc992i','p0p100'),1980,2019)
for v,l in (('sptinc992j','pre-tax'),('sdiinc992j','after tax incl. public services'),('scainc992j','disposable')):
    t=P(v,'p0p50'); s=L(t,1980,2019)
    print(f"{l:32} median {s.median():.3f} falls {(s<0).sum()}/24 US {s.US:.2f} rank {int(s.rank().US)} | from 1985 rank {int(L(t,1985,2019).rank().US)} | 2000-19 rank {int(L(t,2000,2019).rank().US)} | sd mean {m.std():.2f} sd share {s.std():.2f}",end=' ')
    f=lambda a,b:np.cov(a,a+b)[0,1]/np.var(a+b,ddof=1); sh=[f(m.values,rng.permutation(s.values)) for _ in range(5000)]; print('observed',round(f(m.values,s.values),2),'shuffled mean',round(np.mean(sh),2),'min',round(min(sh),2))
    k=[c for c in C if c not in('KR','IE','LU')]; print('    without KR IE LU: sd mean',round(m[k].std(),2),'sd share',round(s[k].std(),2),'corr all',round(np.corrcoef(m,s)[0,1],2),'without KR,IE',round(np.corrcoef(m.drop(['KR','IE']),s.drop(['KR','IE']))[0,1],2))
u=pd.read_csv(sys.argv[2]).set_index('year')
for c in ('AS_aftertax','PSZ_posttax'):
    for a in (1980,1985,1990,2000): g=100*np.log(u.mean_ni_per_adult[2019]/u.mean_ni_per_adult[a])/(2019-a); s=100*np.log(u[c][2019]/u[c][a])/(2019-a); print(c,a,'shortfall pp',round(s,2),'pass-through',round(1+s/g,2))
