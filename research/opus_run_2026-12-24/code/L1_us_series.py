"""Line 1, T1.1: does US bottom-50 pass-through depend on the disputed series?
Inputs (not in repo): Auten-Splinter JPE 2024 spreadsheet (Dataverse NZ8YIT) and PSZ 2022 Distrib tables (gabriel-zucman.eu/usdina).
pass-through = growth of bottom-50 average income / growth of mean income, same concept.
Because each concept sums to national income, b50 growth = mean growth + dln(b50 share)."""
import openpyxl, numpy as np, pandas as pd, sys, warnings
warnings.filterwarnings('ignore')
RAW=sys.argv[1]; OUT=sys.argv[2]; EX=sys.argv[3]
def col(path,sheet,c,scale=1):
    wb=openpyxl.load_workbook(path,read_only=True,data_only=True); d={}
    for r in wb[sheet].iter_rows(max_col=max(c)+1,values_only=True):
        try: y=int(str(r[0]))
        except: continue
        if 1900<y<2030: d.setdefault(y,[r[k] if isinstance(r[k],(int,float)) else np.nan for k in c])
    return pd.DataFrame.from_dict(d,orient='index')
as_=col(RAW+'/as/as.xlsx','C2-Shares',[1,11,21,31]); as_.columns=['AS_fiscal','AS_pretax','AS_pretax_plus_transfers','AS_aftertax']
P=RAW+'/psz/PSZ2022AppendixTablesII(Distrib).xlsx'
psz=pd.concat([col(P,'TB1',[2]),col(P,'TC1',[2]),col(P,'TC1b',[2])],axis=1); psz.columns=['PSZ_pretax','PSZ_posttax','PSZ_posttax_cash']
mean=col(P,'TB3',[1]); mean.columns=['mean_ni_per_adult']
w=pd.read_csv(EX); w=w[(w.country=='US')]
def wid(v,p): return w[(w.variable==v)&(w.percentile==p)].set_index('year').value
wid_=pd.DataFrame({'WID_pretax':wid('sptinc992j','p0p50'),'WID_posttax':wid('sdiinc992j','p0p50'),'WID_cash_disposable':wid('scainc992j','p0p50'),'WID_mean':wid('anninc992i','p0p100')})
d=as_.join(psz,how='outer').join(mean,how='outer').join(wid_,how='outer'); d.index.name='year'; d.loc[1960:].to_csv(OUT+'/L1_us_b50_shares_by_series.csv',float_format='%.5f')
S=['PSZ_pretax','WID_pretax','AS_pretax','AS_pretax_plus_transfers','PSZ_posttax','WID_posttax','AS_aftertax','PSZ_posttax_cash','WID_cash_disposable']
def end(s,y,k): return d[s].reindex(range(y-k,y+k+1)).mean()
rows=[]
for a,b in [(1980,2019),(1979,2019),(1968,2019),(1980,2000),(2000,2019),(1989,2019),(2007,2019)]:
  for k in (0,1):
    mb='mean_ni_per_adult'
    e=b if b+k<=2019 else b-k   # keep the smoothing window inside the data
    gm=np.log(end(mb,e,k)/end(mb,a,k))/(e-a)*100
    for s in S:
        x0,x1=end(s,a,k),end(s,e,k)
        if not(x0>0 and x1>0): continue
        gs=np.log(x1/x0)/(e-a)*100
        rows.append(dict(start=a,end=b,smooth=k,series=s,share0=x0,share1=x1,mean_growth=gm,b50_growth=gm+gs,pass_through=(gm+gs)/gm))
r=pd.DataFrame(rows); r.to_csv(OUT+'/L1_us_passthrough_by_series.csv',index=False,float_format='%.4f')
print(r[r.smooth==0].pivot_table(index='series',columns=['start','end'],values='pass_through').reindex(S).round(2).to_string())
print(r[r.smooth==1].pivot_table(index='series',columns=['start','end'],values='pass_through').reindex(S).round(2).to_string())
x=r[(r.start==1980)&(r.end==2019)&(r.smooth==0)]; print(x[['series','share0','share1','mean_growth','b50_growth','pass_through']].round(3).to_string())
