"""Q1 step 3: build country-year panel from WID extract + institutions."""
import pandas as pd, numpy as np
D='/home/user/Scratch/research/data'; I=D+'/tmp_Q1/inst'
w=pd.read_csv(D+'/Q1_wid_extract.csv',keep_default_na=False,na_values=[''])
ISO2to3={'US':'USA','CA':'CAN','GB':'GBR','IE':'IRL','AU':'AUS','NZ':'NZL','FR':'FRA','DE':'DEU','IT':'ITA','ES':'ESP','PT':'PRT','GR':'GRC','NL':'NLD','BE':'BEL','LU':'LUX','AT':'AUT','CH':'CHE','SE':'SWE','NO':'NOR','DK':'DNK','FI':'FIN','IS':'ISL','JP':'JPN','KR':'KOR','IL':'ISR','PL':'POL','CZ':'CZE','SK':'SVK','HU':'HUN','SI':'SVN','EE':'EST','LV':'LVA','LT':'LTU','CL':'CHL','SG':'SGP','TW':'TWN','HK':'HKG','CY':'CYP','MT':'MLT','HR':'HRV',
'CN':'CHN','IN':'IND','BR':'BRA','MX':'MEX','RU':'RUS','ZA':'ZAF','TR':'TUR','ID':'IDN','AR':'ARG','CO':'COL','PE':'PER','TH':'THA','MY':'MYS','VN':'VNM','PH':'PHL','EG':'EGY','NG':'NGA','PK':'PAK','BD':'BGD','RO':'ROU','BG':'BGR','UA':'UKR','RS':'SRB','UY':'URY','CR':'CRI','MA':'MAR','KE':'KEN','ET':'ETH','GH':'GHA','SA':'SAU','IR':'IRN','KZ':'KAZ','TN':'TUN','DZ':'DZA','LK':'LKA','EC':'ECU','BO':'BOL','PY':'PRY','DO':'DOM','TZ':'TZA'}
def piv(var,pcts,pre):
    x=w[(w.variable==var)&w.percentile.isin(pcts)].pivot_table(index=['country','year'],columns='percentile',values='value')
    x.columns=[f'{pre}_{c}' for c in x.columns]; return x
P=['p0p50','p50p90','p90p100','p99p100','p0p100']
df=pd.concat([piv('sptinc992j',P[:4],'s_pre'),piv('aptinc992j',P,'a_pre'),piv('sdiinc992j',P[:4],'s_post'),piv('adiinc992j',P,'a_post'),
              piv('scainc992j',P[:4],'s_disp'),piv('acainc992j',P,'a_disp'),piv('tptinc992j',['p50p51'],'med_pre')],axis=1)
for v,n in [('anninc992i','nninc_adult'),('agdpro999i','gdp_pc'),('agdpro992i','gdp_adult'),('npopul992i','adults'),('npopul999i','pop'),('xlcusp999i','ppp'),('inyixx999i','defl')]:
    df[n]=w[w.variable==v].set_index(['country','year']).value
q=w[(w.variable=='sptinc992j')&(w.percentile=='p0p50')].set_index(['country','year']).data_quality; df['dq_pre']=q
q=w[(w.variable=='sdiinc992j')&(w.percentile=='p0p50')].set_index(['country','year']).data_quality; df['dq_post']=q
df=df.reset_index(); df['hi']=df.country.map(w.groupby('country').hi.first()); df['iso3']=df.country.map(ISO2to3)
df=df.rename(columns={'med_pre_p50p51':'med_pre'})
# flag years where the pre-tax distribution is carried forward (bottom-50 share identical to previous year)
df=df.sort_values(['country','year']); df['pre_frozen']=(df.groupby('country').s_pre_p0p50.diff().abs()<1e-6).astype(int)
# PPP level of national income per adult (latest PPP factor, constant prices) for convergence controls
ppp_last=df[df.year==2023].set_index('country').ppp; df['nninc_ppp']=df.nninc_adult/df.country.map(ppp_last)
# ---- institutions
def oecd(f,meas=None,ver=None):
    d=pd.read_csv(f'{I}/{f}.csv'); d.columns=[c.split(':')[0] for c in d.columns]
    for c in ['REF_AREA','MEASURE','VERSION']:
        if c in d: d[c]=d[c].str.split(':').str[0]
    if meas: d=d[d.MEASURE==meas]
    if ver: d=d[d.VERSION==ver]
    return d[['REF_AREA','TIME_PERIOD','OBS_VALUE']].dropna().rename(columns={'REF_AREA':'iso3','TIME_PERIOD':'year'})
inst={'cbc':oecd('oecd_cbc'),'tud':oecd('oecd_tud'),'epl':oecd('oecd_epl','EPL_R','VERSION1')}
def owid(f,name):
    d=pd.read_csv(f'{I}/{f}.csv'); d=d.rename(columns={'code':'iso3',d.columns[3]:'OBS_VALUE'})[['iso3','year','OBS_VALUE']].dropna(); return d[d.year>=1970]
inst['tax']=owid('tax-revenues-as-a-share-of-gdp-unu-wider','tax'); inst['socx']=owid('social-spending-oecd-longrun','socx')
inst['emp']=owid('employment-to-population-ratio','emp'); inst['pwt_prod']=owid('labor-productivity-per-hour-pennworldtable','p'); inst['pip_median']=owid('daily-median-income','m')
inst['wb_gdppc']=owid('gdp-per-capita-worldbank','g')
for k,d in inst.items():
    d=d.groupby(['iso3','year']).OBS_VALUE.mean().rename(k+'_raw').reset_index()
    df=df.merge(d,on=['iso3','year'],how='left')
    if k in ['cbc','tud','epl','tax','socx','emp']:  # linear interpolation inside observed range only (no extrapolation), max gap 6y
        df[k]=df.groupby('country')[k+'_raw'].transform(lambda s: s.interpolate(limit=6,limit_area='inside'))
    else: df[k]=df[k+'_raw']
pmr=oecd('oecd_pmr','PMR'); pmr=pmr[pmr.year==2018].set_index('iso3').OBS_VALUE; df['pmr2018']=df.iso3.map(pmr)
df.to_csv(D+'/Q1_panel_country_year.csv',index=False)
print(df.shape); print(df[df.hi==1].groupby('year')[['cbc','tud','epl','tax','socx','emp','pwt_prod','pip_median']].count().loc[[1980,1985,1990,2000,2010,2015,2019,2020,2023]])
u=df[(df.country=='US')&df.year.isin([1980,2023])][['year','a_pre_p0p100','nninc_adult','a_pre_p0p50','s_pre_p0p50','a_post_p0p100','a_post_p0p50','med_pre','gdp_pc']]; print(u.to_string())
