"""Line 1, T1.2 and T1.3: growth lever versus share lever for the bottom half.
Source: Q1 WID extract. b50 growth g = m (mean growth) + s (dln share). Shapley/covariance split: cov(m,g)/var(g), cov(s,g)/var(g)."""
import pandas as pd, numpy as np, sys
EX,OUT=sys.argv[1:3]; rng=np.random.default_rng(1)
core="US CA GB IE AU NZ FR DE IT ES PT GR NL BE LU AT CH SE NO DK FI IS JP KR".split()
w=pd.read_csv(EX); w=w[w.percentile.isin(['p0p50','p0p100'])]
P=w.pivot_table(index=['country','year'],columns=['variable','percentile'],values='value')
def S(v,p): return P[(v,p)].unstack(0)
mean=S('anninc992i','p0p100'); pre=S('sptinc992j','p0p50'); post=S('sdiinc992j','p0p50')
ppp=S('xlcusp999i','p0p100') if ('xlcusp999i','p0p100') in P.columns else None
hi=sorted(set(w[w.hi==1].country)); allc=sorted(set(w.country)); non=[c for c in allc if c not in hi]
def dec(m,s):
    g=m+s; v=np.cov(np.vstack([m,s,g])); return v[0,2]/v[2,2], v[1,2]/v[2,2]
rows=[]
def run(name,cs,a,b,share,lab):
    cs=[c for c in cs if c in mean and c in share and np.isfinite([mean[c].get(a,np.nan),mean[c].get(b,np.nan),share[c].get(a,np.nan),share[c].get(b,np.nan)]).all()]
    m=np.array([np.log(mean[c][b]/mean[c][a])/(b-a)*100 for c in cs]); s=np.array([np.log(share[c][b]/share[c][a])/(b-a)*100 for c in cs])
    k=dec(m,s); bs=np.array([dec(m[i],s[i])[0] for i in rng.integers(0,len(cs),(4000,len(cs)))]); lo,hi_=np.nanpercentile(bs,[2.5,97.5])
    loo=[dec(np.delete(m,i),np.delete(s,i))[0] for i in range(len(cs))]
    rows.append(dict(kind='growth',sample=name,period=f'{a}-{b}',concept=lab,n=len(cs),sd_mean=m.std(ddof=1),sd_share=s.std(ddof=1),corr=np.corrcoef(m,s)[0,1],mean_part=k[0],share_part=k[1],lo=lo,hi=hi_,loo_min=min(loo),loo_max=max(loo)))
    return cs,m,s
for nm,cs in [('core24',core),('hi40',hi),('nonHI40',non),('all80',allc),('core24_exUS',[c for c in core if c!='US']),('core24_exKR_IE_LU',[c for c in core if c not in('KR','IE','LU')])]:
    for a,b in [(1980,2019),(1980,2023),(1980,2000),(2000,2019)]:
        for sh,l in [(pre,'pretax'),(post,'posttax')]: run(nm,cs,a,b,sh,l)
# levels in 2019 PPP
if ppp is not None:
    for nm,cs in [('core24',core),('hi40',hi),('all80',allc)]:
        for sh,l in [(pre,'pretax'),(post,'posttax')]:
            c2=[c for c in cs if np.isfinite([mean[c].get(2019,np.nan),ppp[c].dropna().iloc[-1] if ppp[c].notna().any() else np.nan,sh[c].get(2019,np.nan)]).all()]
            m=np.log([mean[c][2019]/ppp[c].dropna().iloc[-1] for c in c2]); s=np.log([sh[c][2019] for c in c2]); k=dec(np.array(m),np.array(s))
            rows.append(dict(kind='level2019_ppp',sample=nm,period='2019',concept=l,n=len(c2),sd_mean=np.std(m,ddof=1),sd_share=np.std(s,ddof=1),corr=np.corrcoef(m,s)[0,1],mean_part=k[0],share_part=k[1]))
r=pd.DataFrame(rows); r.to_csv(OUT+'/L1_growth_vs_share_decomposition.csv',index=False,float_format='%.4f'); print(r.round(2).to_string())
# counterfactuals for US, 1980-2019
nord=['SE','NO','DK','FI']; a,b=1980,2019; n=b-a
g=lambda c:np.log(mean[c][b]/mean[c][a])/n; ds=lambda sh,c:np.log(sh[c][b]/sh[c][a])/n
out=[]
for sh,l in [(pre,'pretax'),(post,'posttax')]:
    base=mean['US'][b]*sh['US'][b]/.5; cf_s=np.mean([ds(sh,c) for c in nord]); med_s=np.median([ds(sh,c) for c in core if c in sh]); 
    def lev(gm,s): return mean['US'][a]*np.exp(gm*n)*sh['US'][a]*np.exp(s*n)/.5
    for nm,v in [('actual',base),('US growth, Nordic-4 share path',lev(g('US'),cf_s)),('US growth, core24 median share path',lev(g('US'),med_s)),('US growth, constant share',lev(g('US'),0)),('US share path, Nordic-4 mean growth',lev(np.mean([g(c) for c in nord]),ds(sh,'US'))),('US share path, US growth +0.5pp/yr',lev(g('US')+.005,ds(sh,'US'))),('US share path, US growth +1.0pp/yr',lev(g('US')+.01,ds(sh,'US')))]:
        out.append(dict(concept=l,scenario=nm,b50_avg_2019=v,vs_actual=v/base-1))
    need=-ds(sh,'US')*100; out.append(dict(concept=l,scenario='extra mean growth (pp/yr for 39 years) equal to holding share constant',b50_avg_2019=need,vs_actual=np.nan))
o=pd.DataFrame(out); o.to_csv(OUT+'/L1_us_counterfactuals.csv',index=False,float_format='%.4f'); print(o.round(3).to_string())
print('US mean growth',g('US')*100,'nordic',[round(g(c)*100,2) for c in nord], 'core median',np.median([g(c)*100 for c in core if np.isfinite(g(c))]))
