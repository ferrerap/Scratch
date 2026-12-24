"""Line 1 robustness: how much cross-country variance in mean growth is catch-up? Then redo the growth/share split on growth net of catch-up,
and swap Auten-Splinter for the US. Sample core24, 1980-2019."""
import pandas as pd, numpy as np, sys
EX,OUT=sys.argv[1:3]; rng=np.random.default_rng(2)
core="US CA GB IE AU NZ FR DE IT ES PT GR NL BE LU AT CH SE NO DK FI IS JP KR".split()
w=pd.read_csv(EX); P=w[w.percentile.isin(['p0p50','p0p100'])].pivot_table(index='year',columns=['variable','percentile','country'],values='value')
M=P['anninc992i']['p0p100'];X=P['xlcusp999i']['p0p100'].ffill().iloc[-1]
AS=pd.read_csv(OUT+'/L1_us_b50_shares_by_series.csv',index_col=0)
def fit(m,s,l0,tag,rows):
    A=np.c_[np.ones(len(m)),l0]; b=np.linalg.lstsq(A,m,rcond=None)[0]; e=m-A@b; r2=1-e.var()/m.var()
    f=lambda a,s:(np.cov(a,a+s)[0,1]/np.var(a+s,ddof=1))
    bs=[]
    for _ in range(3000):
        i=rng.integers(0,len(m),len(m)); AA=A[i]; 
        if np.linalg.matrix_rank(AA)<2: continue
        bb=np.linalg.lstsq(AA,m[i],rcond=None)[0]; bs.append(f(m[i]-AA@bb,s[i]))
    lo,hi=np.percentile(bs,[2.5,97.5]); rows.append(dict(case=tag,n=len(m),catchup_R2=r2,slope=b[1],sd_growth_raw=m.std(ddof=1),sd_growth_net=e.std(ddof=1),sd_share=s.std(ddof=1),corr_net=np.corrcoef(e,s)[0,1],mean_part_raw=f(m,s),mean_part_net=f(e,s),lo=lo,hi=hi))
rows=[]
for v,l in (('sptinc992j','pretax'),('sdiinc992j','posttax')):
    S=P[v]['p0p50']; a,b=1980,2019
    m=np.array([np.log(M[c][b]/M[c][a])/39*100 for c in core]); s=np.array([np.log(S[c][b]/S[c][a])/39*100 for c in core]); l0=np.log(np.array([M[c][a]/X[c] for c in core]))
    fit(m,s,l0,l+' core24',rows)
    s2=s.copy(); k='AS_pretax' if l=='pretax' else 'AS_aftertax'; s2[0]=np.log(AS.loc[2019,k]/AS.loc[1980,k])/39*100; fit(m,s2,l0,l+' core24, US from Auten-Splinter',rows)
    j=np.array([c!='LU' for c in core]); fit(m[j],s[j],l0[j],l+' core24 ex LU',rows)
    rk=pd.Series(s,index=core).rank(); print(l,'US share-drift',round(s[0],3),'rank from worst',int(rk['US']),'| with AS',round(s2[0],3),'rank',int(pd.Series(s2,index=core).rank()['US']),'| median',round(np.median(s),3)); print(pd.Series(s,index=core).round(2).sort_values().to_dict())
r=pd.DataFrame(rows); r.to_csv(OUT+'/L1_convergence_adjusted.csv',index=False,float_format='%.4f'); print(r.round(2).to_string())
