"""Q1 step 4: growth pass-through analysis. Produces Q1_*.csv tables. Run after Q1_01..03."""
import pandas as pd, numpy as np, warnings; warnings.filterwarnings('ignore')
from linearmodels.panel import PanelOLS
import statsmodels.formula.api as smf
D='/home/user/Scratch/research/data'
df=pd.read_csv(D+'/Q1_panel_country_year.csv',keep_default_na=False,na_values=['']).sort_values(['country','year'])
EXCOM=['PL','CZ','SK','HU','SI','EE','LV','LT','HR']; SMALL=['CY','MT','HK','SG','TW','CL','IL']
df['core']=((df.hi==1)&~df.country.isin(EXCOM+SMALL)).astype(int)   # 24 long-standing OECD market economies
END=2023
def ag(a,b,n): return np.log(b/a)/n*100   # annualised log growth, % per year
# ------------------------------------------------------------ (a) country table
rows=[]
for c,g in df.groupby('country'):
    g=g.set_index('year')
    for y0,y1 in [(1980,2000),(2000,END),(1980,END),(1980,2019)]:
        if y0 not in g.index or y1 not in g.index: continue
        a,b=g.loc[y0],g.loc[y1]; n=y1-y0; r=dict(country=c,hi=a.hi,core=a.core,period=f'{y0}-{y1}')
        r['g_mean']=ag(a.a_pre_p0p100,b.a_pre_p0p100,n)
        for k in ['p0p50','p50p90','p90p100','p99p100']:
            r[f'g_pre_{k}']=ag(a[f'a_pre_{k}'],b[f'a_pre_{k}'],n); r[f'g_post_{k}']=ag(a[f'a_post_{k}'],b[f'a_post_{k}'],n)
            for t in ['pre','post']:   # share of total growth captured = change in (share*mean) / change in mean
                r[f'capt_{t}_{k}']=(b[f's_{t}_{k}']*b.a_pre_p0p100-a[f's_{t}_{k}']*a.a_pre_p0p100)/(b.a_pre_p0p100-a.a_pre_p0p100)
        r['g_med_pre']=ag(a.med_pre,b.med_pre,n)
        r['pt_pre']=r['g_pre_p0p50']/r['g_mean']; r['pt_post']=r['g_post_p0p50']/r['g_mean']; r['pt_med']=r['g_med_pre']/r['g_mean']
        r['s_pre_b50_start']=a.s_pre_p0p50; r['s_pre_b50_end']=b.s_pre_p0p50; r['s_post_b50_start']=a.s_post_p0p50; r['s_post_b50_end']=b.s_post_p0p50
        r['dq_start']=a.dq_pre; r['dq_end']=b.dq_pre
        fr=g[g.pre_frozen==0].index.max(); r['last_nonfrozen_pre']=fr
        rows.append(r)
T=pd.DataFrame(rows); T.to_csv(D+'/Q1_country_passthrough.csv',index=False)
def summ(x,lab):
    out=[]
    for p,g in x.groupby('period'):
        g=g[g.g_mean>0.3]   # ratio undefined/unstable when mean growth ~0
        out.append(dict(sample=lab,period=p,n=len(g),med_g_mean=g.g_mean.median(),med_g_b50_pre=g.g_pre_p0p50.median(),med_g_b50_post=g.g_post_p0p50.median(),med_g_median=g.g_med_pre.median(),med_g_top10=g.g_pre_p90p100.median(),med_g_top1=g.g_pre_p99p100.median(),
            med_pt_pre=g.pt_pre.median(),med_pt_post=g.pt_post.median(),med_pt_median=g.pt_med.median(),n_pt_pre_lt1=(g.pt_pre<1).sum(),n_pt_post_lt1=(g.pt_post<1).sum(),n_pt_pre_lt05=(g.pt_pre<0.5).sum(),
            med_capt_pre_b50=g.capt_pre_p0p50.median(),med_capt_post_b50=g.capt_post_p0p50.median(),med_capt_pre_top10=g.capt_pre_p90p100.median(),med_capt_pre_top1=g.capt_pre_p99p100.median()))
    return out
S=pd.DataFrame(summ(T[T.core==1],'core24')+summ(T[T.hi==1],'hi40')+summ(T[T.hi==0],'nonHI40')+summ(T,'all80')); S.to_csv(D+'/Q1_passthrough_summary.csv',index=False)
pd.set_option('display.width',250,'display.max_columns',40,'display.float_format',lambda v:f'{v:.3f}')
print(S.T.to_string())
print(T[(T.core==1)&(T.period=='1980-2023')][['country','g_mean','g_pre_p0p50','g_post_p0p50','g_med_pre','g_pre_p99p100','pt_pre','pt_post','capt_pre_p0p50','capt_post_p0p50','capt_pre_p90p100','capt_pre_p99p100','dq_start','dq_end','last_nonfrozen_pre']].sort_values('pt_pre').to_string())
# PIP median (survey, disposable income/consumption per capita, 2021 PPP) vs WID mean over identical years
rows=[]
for c,g in df[df.hi==1].groupby('country'):
    g=g.dropna(subset=['pip_median']); g=g[g.year>=1990]
    if len(g)<2: continue
    a,b=g.iloc[0],g.iloc[-1]; n=b.year-a.year
    if n<10: continue
    rows.append(dict(country=c,core=a.core,y0=a.year,y1=b.year,g_pip_median=ag(a.pip_median,b.pip_median,n),g_wid_nninc_adult=ag(a.nninc_adult,b.nninc_adult,n),g_wid_gdp_pc=ag(a.gdp_pc,b.gdp_pc,n),g_wid_b50_pre=ag(a.a_pre_p0p50,b.a_pre_p0p50,n),g_wid_b50_post=ag(a.a_post_p0p50,b.a_post_p0p50,n),g_wid_med_pre=ag(a.med_pre,b.med_pre,n)))
M=pd.DataFrame(rows); M['pt_pip']=M.g_pip_median/M.g_wid_gdp_pc; M.to_csv(D+'/Q1_pip_median_vs_mean.csv',index=False)
print('PIP median check', len(M)); print(M.describe().loc[['50%','mean']].to_string()); print(M[['g_pip_median','g_wid_gdp_pc','g_wid_b50_pre','g_wid_b50_post','g_wid_med_pre']].corr().to_string())
# ------------------------------------------------------------ (b) window panel
def windows(starts,L):
    rows=[]
    for c,g in df.groupby('country'):
        g=g.set_index('year')
        for y0 in starts:
            y1=y0+L
            if y0 not in g.index or y1 not in g.index: continue
            a,b=g.loc[y0],g.loc[y1]; r=dict(country=c,y0=y0,hi=a.hi,core=a.core)
            r['g']=ag(a.a_pre_p0p100,b.a_pre_p0p100,L)
            r['gb_pre']=ag(a.a_pre_p0p50,b.a_pre_p0p50,L); r['gb_post']=ag(a.a_post_p0p50,b.a_post_p0p50,L); r['gb_disp']=ag(a.a_disp_p0p50,b.a_disp_p0p50,L) if a.a_disp_p0p50>0 and b.a_disp_p0p50>0 else np.nan
            r['gmed']=ag(a.med_pre,b.med_pre,L) if a.med_pre>0 and b.med_pre>0 else np.nan
            r['gm40_pre']=ag(a.a_pre_p50p90,b.a_pre_p50p90,L)
            r['ggdp']=ag(a.gdp_pc,b.gdp_pc,L); r['gprod']=ag(a.pwt_prod,b.pwt_prod,L) if pd.notna(a.pwt_prod) and pd.notna(b.pwt_prod) else np.nan
            r['top10']=a.s_pre_p90p100*100; r['top10_post']=a.s_post_p90p100*100; r['top1']=a.s_pre_p99p100*100; r['b50s']=a.s_pre_p0p50*100
            prev=g.loc[y0-L] if (y0-L) in g.index else None
            r['dtop10_prev']=(a.s_pre_p90p100-prev.s_pre_p90p100)*100 if prev is not None else np.nan
            r['lny']=np.log(a.nninc_ppp); r['lnprod']=np.log(a.pwt_prod) if pd.notna(a.pwt_prod) else np.nan
            r['dq']=min(a.dq_pre,b.dq_pre); r['frozen']=int(g.loc[y0+1:y1,'pre_frozen'].mean()>0.5)
            for z in ['cbc','tud','epl','tax','socx','emp']: r[z]=a[z]; r['d_'+z]=b[z]-a[z]
            rows.append(r)
    return pd.DataFrame(rows)
W5=windows(range(1980,2020,5),5); W5b=windows(range(1983,2023,5),5); W10=windows([1980,1990,2000,2010],10); W10b=windows([1983,1993,2003,2013],10)
W5.to_csv(D+'/Q1_windows_5y.csv',index=False); W10.to_csv(D+'/Q1_windows_10y.csv',index=False)
def fe(d,y,xs,label,extra=None):
    d=d.dropna(subset=[y]+xs).copy()
    d=d[d.groupby('country').y0.transform('size')>=2].set_index(['country','y0'])
    m=PanelOLS(d[y],d[xs],entity_effects=True,time_effects=True,drop_absorbed=True).fit(cov_type='clustered',cluster_entity=True)
    out=[]
    for x in xs:
        out.append(dict(spec=label,dep=y,term=x,coef=m.params[x],se=m.std_errors[x],p=m.pvalues[x],N=int(m.nobs),countries=d.index.get_level_values(0).nunique(),r2_within=m.rsquared_within,**(extra or {})))
    return out
Z=['cbc','tud','epl','tax','socx','emp']
def prep(d,z):
    d=d.dropna(subset=[z,'g','gb_pre']).copy(); d['z']=(d[z]-d[z].mean())/d[z].std(); d['gc']=d.g-d.g.mean(); d['gxz']=d.gc*d.z; return d
R=[]
samples={'hi':W5[W5.hi==1],'core':W5[W5.core==1]}
# B0: plain pass-through elasticity
for nm,d in [('hi_5y',W5[W5.hi==1]),('core_5y',W5[W5.core==1]),('nonHI_5y',W5[W5.hi==0]),('all80_5y',W5),('hi_10y',W10[W10.hi==1]),('core_10y',W10[W10.core==1]),('hi_5y_offset',W5b[W5b.hi==1]),('core_5y_dq3_notfrozen',W5[(W5.core==1)&(W5.dq>=3)&(W5.frozen==0)]),('hi_5y_dq3_notfrozen',W5[(W5.hi==1)&(W5.dq>=3)&(W5.frozen==0)])]:
    for y in ['gb_pre','gb_post','gmed','gm40_pre']:
        R+=fe(d,y,['g'],'B0_elasticity:'+nm)
# B1: interactions one at a time; B2: level effect on (gb - g) i.e. change in log share
for nm,d0 in [('hi_5y',W5[W5.hi==1]),('core_5y',W5[W5.core==1]),('hi_10y',W10[W10.hi==1]),('hi_5y_offset',W5b[W5b.hi==1]),('hi_10y_offset',W10b[W10b.hi==1]),('hi_5y_dq3_notfrozen',W5[(W5.hi==1)&(W5.dq>=3)&(W5.frozen==0)])]:
    for z in Z:
        d=prep(d0,z)
        for y in ['gb_pre','gb_post','gmed']:
            R+=fe(d,y,['gc','gxz','z'],f'B1_interact:{nm}',dict(inst=z))
            d['rel']=d[y]-d.g
            R+=fe(d,'rel',['z'],f'B2_level_on_relgrowth[{y}]:{nm}',dict(inst=z))
# B3: joint (cbc, tud, tax, socx) level spec
d=W5[W5.hi==1].dropna(subset=['cbc','tud','tax','socx']).copy()
for z in ['cbc','tud','tax','socx']: d[z+'_z']=(d[z]-d[z].mean())/d[z].std()
for y in ['gb_pre','gb_post']:
    d['rel']=d[y]-d.g; R+=fe(d,'rel',[z+'_z' for z in ['cbc','tud','tax','socx']],f'B3_joint_level[{y}]:hi_5y')
# B4: no country FE (pooled, period FE only) - between+within variation
for z in Z:
    d=prep(W5[W5.hi==1],z)
    for y in ['gb_pre','gb_post']:
        d['rel']=d[y]-d.g
        m=smf.ols('rel ~ z + C(y0)',d).fit(cov_type='cluster',cov_kwds={'groups':d.country})
        R.append(dict(spec=f'B4_pooled_periodFE_only[{y}]:hi_5y',dep='rel',term='z',coef=m.params['z'],se=m.bse['z'],p=m.pvalues['z'],N=int(m.nobs),countries=d.country.nunique(),inst=z))
R=pd.DataFrame(R); R.to_csv(D+'/Q1_panel_regressions.csv',index=False)
print(R[R.spec.str.startswith('B0')][['spec','dep','coef','se','N','countries']].to_string())
x=R[R.spec.str.contains('B1_interact:hi_5y$|B1_interact:core_5y$')&(R.term!='gc')]; print(x.pivot_table(index=['spec','inst','term'],columns='dep',values=['coef','se','N']).to_string())
x=R[R.spec.str.contains('B2|B4')&R.spec.str.contains('gb_pre|gb_post')]; x['t']=x.coef/x.se; print(x.pivot_table(index='spec',columns='inst',values='coef').to_string()); print(x.pivot_table(index='spec',columns='inst',values='t').to_string()); print(x.pivot_table(index='spec',columns='inst',values='N').to_string())
print(R[R.spec.str.startswith('B3')].to_string())
# leave-one-country-out for B2 (level -> relative growth of bottom 50) and B1 interaction, hi 5y
L=[]
for z in Z:
    d0=prep(W5[W5.hi==1],z)
    for y in ['gb_pre','gb_post']:
        for c in d0.country.unique():
            d=d0[d0.country!=c].copy(); d['rel']=d[y]-d.g
            a=fe(d,'rel',['z'],'loo')[0]; b=[r for r in fe(d,y,['gc','gxz','z'],'loo') if r['term']=='gxz'][0]
            L.append(dict(inst=z,dep=y,dropped=c,level_coef=a['coef'],level_t=a['coef']/a['se'],inter_coef=b['coef'],inter_t=b['coef']/b['se']))
L=pd.DataFrame(L); L.to_csv(D+'/Q1_leave_one_out.csv',index=False)
print(L.groupby(['inst','dep']).agg(lv_min=('level_coef','min'),lv_max=('level_coef','max'),lv_tmin=('level_t',lambda s:s.abs().min()),lv_tmax=('level_t',lambda s:s.abs().max()),in_min=('inter_coef','min'),in_max=('inter_coef','max'),in_tabsmax=('inter_t',lambda s:s.abs().max())).to_string())

# B5: add contemporaneous within-window change in the institution; B6: add initial bottom-50 share (mean reversion; Nickell-biased with FE)
E5=[]
for nm,d0 in [('hi_5y',W5[W5.hi==1]),('core_5y',W5[W5.core==1]),('hi_10y',W10[W10.hi==1])]:
    for z in Z:
        d=prep(d0,z).dropna(subset=['d_'+z]); d['dz']=d['d_'+z]/d0[z].std()
        for y in ['gb_pre','gb_post']:
            d['rel']=d[y]-d.g
            E5+=fe(d,'rel',['z','dz'],f'B5_level+change[{y}]:{nm}',dict(inst=z))
            E5+=fe(d,'rel',['z','b50s'],f'B6_level+initshare[{y}]:{nm}',dict(inst=z))
            m=smf.ols('rel ~ z + dz + C(y0)',d).fit(cov_type='cluster',cov_kwds={'groups':d.country})
            for t in ['z','dz']: E5.append(dict(spec=f'B5_pooled_periodFE_only[{y}]:{nm}',dep='rel',term=t,coef=m.params[t],se=m.bse[t],p=m.pvalues[t],N=int(m.nobs),countries=d.country.nunique(),inst=z))
E5=pd.DataFrame(E5); E5['t']=E5.coef/E5.se; R=pd.concat([R,E5]); R.to_csv(D+'/Q1_panel_regressions.csv',index=False)
print(E5.pivot_table(index=['spec','term'],columns='inst',values='coef').to_string()); print(E5.pivot_table(index=['spec','term'],columns='inst',values='t').to_string())
# B7: between-country long-run cross-section: 1980-2023 pass-through vs period-average institutions
avg=df[(df.year>=1980)&(df.year<=2019)].groupby('country')[Z].mean()
X7=T[T.period=='1980-2023'].merge(avg,left_on='country',right_index=True); X7['relg_pre']=X7.g_pre_p0p50-X7.g_mean; X7['relg_post']=X7.g_post_p0p50-X7.g_mean; X7['redis']=X7.g_post_p0p50-X7.g_pre_p0p50
X7.to_csv(D+'/Q1_longrun_passthrough_vs_institutions.csv',index=False)
B7=[]
for nm,d in [('core24',X7[X7.core==1]),('core_exGR_IT',X7[(X7.core==1)&~X7.country.isin(['GR','IT'])]),('hi40',X7[X7.hi==1])]:
    for z in Z:
        for y in ['relg_pre','relg_post','g_mean']:
            dd=d.dropna(subset=[z,y]); dd=dd.assign(zz=(dd[z]-dd[z].mean())/dd[z].std()); m=smf.ols(f'{y} ~ zz',dd).fit(cov_type='HC3')
            B7.append(dict(sample=nm,inst=z,dep=y,coef_per_sd=m.params['zz'],se=m.bse['zz'],t=m.params['zz']/m.bse['zz'],r=np.corrcoef(dd[z],dd[y])[0,1],spearman=dd[[z,y]].corr(method='spearman').iloc[0,1],N=len(dd)))
B7=pd.DataFrame(B7); B7.to_csv(D+'/Q1_between_country_institutions.csv',index=False); print(B7.to_string())
# ------------------------------------------------------------ (c) equality-dynamism
CC=[]
for nm,d0 in [('hi_5y',W5[W5.hi==1]),('core_5y',W5[W5.core==1]),('hi_10y',W10[W10.hi==1]),('core_10y',W10[W10.core==1]),('core_5y_offset',W5b[W5b.core==1])]:
    for y,ctrl in [('ggdp','lny'),('gprod','lnprod')]:
        for x in ['top10','top1','top10_post','dtop10_prev']:
            d=d0.dropna(subset=[y,ctrl,x])
            CC+=[r for r in fe(d,y,[x,ctrl],f'C_FE:{nm}') if r['term']==x]
            m=smf.ols(f'{y} ~ {x} + {ctrl} + C(y0)',d).fit(cov_type='cluster',cov_kwds={'groups':d.country})
            CC.append(dict(spec=f'C_pooled_periodFE:{nm}',dep=y,term=x,coef=m.params[x],se=m.bse[x],p=m.pvalues[x],N=int(m.nobs),countries=d.country.nunique()))
# long cross-sections
g=df.set_index(['country','year'])
def val(c,y,v):
    try: return g.loc[(c,y),v]
    except KeyError: return np.nan
X=[]
for c in df.country.unique():
    X.append(dict(country=c,hi=val(c,1980,'hi'),core=val(c,1980,'core'),top10_1980=val(c,1980,'s_pre_p90p100')*100,top10_2000=val(c,2000,'s_pre_p90p100')*100,top10_2019=val(c,2019,'s_pre_p90p100')*100,top10post_1980=val(c,1980,'s_post_p90p100')*100,
        lny1980=np.log(val(c,1980,'nninc_ppp')),lny2000=np.log(val(c,2000,'nninc_ppp')),g8019=ag(val(c,1980,'gdp_pc'),val(c,2019,'gdp_pc'),39),g0019=ag(val(c,2000,'gdp_pc'),val(c,2019,'gdp_pc'),19),
        gprod8019=ag(val(c,1980,'pwt_prod'),val(c,2019,'pwt_prod'),39),gprod0019=ag(val(c,2000,'pwt_prod'),val(c,2019,'pwt_prod'),19),lnprod1980=np.log(val(c,1980,'pwt_prod')),lnprod2000=np.log(val(c,2000,'pwt_prod')),pmr2018=val(c,2018,'pmr2018')))
X=pd.DataFrame(X); X['d8000']=X.top10_2000-X.top10_1980; X['d8019']=X.top10_2019-X.top10_1980; X.to_csv(D+'/Q1_longrun_cross_section.csv',index=False)
for nm,d in [('core',X[X.core==1]),('core_exIE',X[(X.core==1)&(X.country!='IE')]),('hi',X[X.hi==1])]:
    for f in ['g8019 ~ top10_1980 + lny1980','g8019 ~ d8019 + lny1980','g0019 ~ d8000 + lny2000','g0019 ~ top10_2000 + lny2000','gprod8019 ~ top10_1980 + lnprod1980','gprod8019 ~ d8019 + lnprod1980','gprod0019 ~ d8000 + lnprod2000','gprod0019 ~ top10_2000 + lnprod2000']:
        dd=d.dropna(subset=[v.strip() for v in f.replace('~','+').split('+')]); m=smf.ols(f,dd).fit(cov_type='HC3'); x=f.split('~')[1].split('+')[0].strip()
        CC.append(dict(spec=f'C_crosssection_HC3:{nm}',dep=f.split('~')[0].strip(),term=x,coef=m.params[x],se=m.bse[x],p=m.pvalues[x],N=int(m.nobs),countries=len(dd),r2_within=m.rsquared))
CC=pd.DataFrame(CC); CC['t']=CC.coef/CC.se; CC.to_csv(D+'/Q1_equality_dynamism.csv',index=False)
print(CC[['spec','dep','term','coef','se','t','N','countries']].to_string())
