"""Line 3, T3.2 (part): drift in statutory minimum wages, US states, from FRED STTMINWG* (US Dept of Labor) and CPIAUCSL.
Effective floor = max(state, federal). Early-indexed group = states EPI/CRS list as having automatic CPI adjustment in force by 2010 (MO included; its indexing was repealed by HB 567 in 2025)."""
import pandas as pd, numpy as np, glob, os, sys
R,OUT=sys.argv[1:3]
def rd(f):
    d=pd.read_csv(f); d.columns=['d','v']; d['y']=d.d.str[:4].astype(int); d['v']=pd.to_numeric(d.v,errors='coerce'); return d
fed=rd(R+'/st/FG.csv').set_index('y').v
cpi=rd(R+'/cpi.csv'); cpi=cpi[cpi.d.str[5:7]=='01'].set_index('y').v  # January, matching FRED's Jan 1 rate
S={}
for f in glob.glob(R+'/st/??.csv'):
    s=os.path.basename(f)[:2]
    if s=='FG': continue
    try: S[s]=rd(f).set_index('y').v
    except Exception: S[s]=pd.Series(dtype=float)
st=pd.DataFrame(S).reindex(range(1968,2027)); eff=st.apply(lambda c:np.fmax(c,fed.reindex(st.index)))
real=eff.mul(cpi.loc[2026]/cpi.reindex(st.index),axis=0)
early=['WA','OR','FL','VT','AZ','CO','MO','MT','OH']
atfed=[c for c in eff if eff[c].loc[2026]<=7.25+1e-9]; 
real.round(2).to_csv(OUT+'/L3_real_state_min_wage.csv')
rows=[]
for a,b in [(2010,2014),(2010,2020),(2010,2026)]:
    ch=real.loc[b]/real.loc[a]-1
    abovefed2010=[c for c in eff if eff[c].loc[2010]>7.25 and c not in early]
    for nm,g in [('early-indexed',early),('above federal in 2010, not indexed',abovefed2010),('at federal floor in 2010, not early-indexed',[c for c in eff if c not in early and c not in abovefed2010]),('still at $7.25 in 2026',atfed)]:
        x=ch[g]; rows.append(dict(period=f'{a}-{b}',group=nm,n=len(g),mean_real_change=x.mean(),median=x.median(),min=x.min(),max=x.max(),states=' '.join(sorted(g))))
r=pd.DataFrame(rows); r.to_csv(OUT+'/L3_minwage_drift_groups.csv',index=False,float_format='%.4f'); print(r.drop(columns='states').round(3).to_string()); print('still at 7.25:',len(atfed),atfed)
# spells without nominal change in the federal floor
f=fed.loc[1968:]; ch=[y for y in f.index[1:] if f[y]!=f[y-1]]; print('federal change years',ch)
rf=(f*cpi.loc[2026]/cpi).dropna(); print('federal real, 2026$: peak',rf.idxmax(),round(rf.max(),2),' 2010',round(rf[2010],2),' 2026',round(rf[2026],2),' change since 2010',round(rf[2026]/rf[2010]-1,3))
c=pd.read_csv(R+'/cpi.csv'); c.columns=['d','v']; c=c.set_index('d').v; now=c.iloc[-1]; print('last CPI',c.index[-1],now)
for nm,d0 in [('federal min wage $7.25','2009-07-01'),('gas tax 18.4c','1993-10-01')]: print(nm,'real change since set',round(c[d0]/now-1,3))
