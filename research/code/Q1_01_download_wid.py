"""Q1 step 1: download WID per-country bulk files (wid.world/bulk_download), extract needed series.
Raw files are 50-100 MB each so only the extract is kept. Accessed 2026-12-21."""
import subprocess, os, sys, pandas as pd
from concurrent.futures import ThreadPoolExecutor
OUT='/home/user/Scratch/research/data'; TMP=OUT+'/tmp_Q1/wid'; os.makedirs(TMP,exist_ok=True)
HI=['US','CA','GB','IE','AU','NZ','FR','DE','IT','ES','PT','GR','NL','BE','LU','AT','CH','SE','NO','DK','FI','IS','JP','KR','IL',
    'PL','CZ','SK','HU','SI','EE','LV','LT','CL','SG','TW','HK','CY','MT','HR']
WIDE=['CN','IN','BR','MX','RU','ZA','TR','ID','AR','CO','PE','TH','MY','VN','PH','EG','NG','PK','BD','RO','BG','UA','RS','UY','CR','MA','KE','ET','GH','SA','IR','KZ','TN','DZ','LK','EC','BO','PY','DO','TZ']
VARS=['sptinc992j','aptinc992j','tptinc992j','sdiinc992j','adiinc992j','scainc992j','acainc992j','anninc992i','agdpro992i','agdpro999i','npopul992i','npopul999i','xlcusp999i','inyixx999i','nnnfin999i']
PCT=['p0p50','p50p90','p90p100','p99p100','p0p100','p50p51']
def get(c):
    f=f'{TMP}/ext_{c}.csv'
    if os.path.exists(f): return
    raw=f'{TMP}/WID_data_{c}.csv'; met=f'{TMP}/WID_metadata_{c}.csv'
    for u,p in [(f'https://wid.world/bulk_download/WID_data_{c}.csv',raw),(f'https://wid.world/bulk_download/WID_metadata_{c}.csv',met)]:
        if not os.path.exists(p): subprocess.run(['curl','-s','-L','--retry','3','-o',p,u],check=True)
    d=pd.read_csv(raw,sep=';',keep_default_na=False,na_values=[''])
    d=d[d.variable.isin(VARS)&d.percentile.isin(PCT)&(d.year>=1970)]
    d.to_csv(f,index=False)
    m=pd.read_csv(met,sep=';',keep_default_na=False)
    m=m[m.variable.isin(VARS)][['country','variable','source','method']] if 'method' in m else m[m.variable.isin(VARS)]
    m.to_csv(f'{TMP}/meta_{c}.csv',index=False)
    os.remove(raw); os.remove(met)
with ThreadPoolExecutor(6) as ex: list(ex.map(get,HI+WIDE))
d=pd.concat([pd.read_csv(f'{TMP}/ext_{c}.csv',keep_default_na=False,na_values=['']) for c in HI+WIDE])
d['hi']=d.country.isin(HI).astype(int)
d.to_csv(OUT+'/Q1_wid_extract.csv',index=False)
pd.concat([pd.read_csv(f'{TMP}/meta_{c}.csv',keep_default_na=False) for c in HI+WIDE]).to_csv(OUT+'/Q1_wid_metadata.csv',index=False)
print(d.shape, d.country.nunique())
