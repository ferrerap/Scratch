"""Q1 step 5: charts (static PNG). Palette: dataviz reference categorical slots 1-3."""
import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D='/home/user/Scratch/research/data'
B,O,A='#257de0','#f47230','#00b894'; TX,T2,GR='#191919','#666666','#e4e4e4'
plt.rcParams.update({'font.size':10,'axes.edgecolor':GR,'axes.labelcolor':T2,'xtick.color':T2,'ytick.color':T2,'text.color':TX,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':GR,'grid.linewidth':.6,'axes.axisbelow':True,'figure.dpi':150})
T=pd.read_csv(D+'/Q1_country_passthrough.csv',keep_default_na=False,na_values=[''])
t=T[(T.core==1)&(T.period=='1980-2023')]
# 1 scatter small multiples
fig,ax=plt.subplots(1,2,figsize=(12,5.6),sharex=True,sharey=True)
for a,(col,c,lab) in zip(ax,[('g_pre_p0p50',B,'Pre-tax (market + pensions/UI)'),('g_post_p0p50',O,'Post-tax (incl. in-kind transfers)')]):
    a.plot([0,4],[0,4],color=T2,lw=1,ls='--'); a.text(3.35,3.5,'equal growth',color=T2,fontsize=8,rotation=38)
    a.scatter(t.g_mean,t[col],s=42,color=c,edgecolor='white',linewidth=1.2,zorder=3)
    for _,r in t.iterrows(): a.annotate(r.country,(r.g_mean,r[col]),xytext=(4,3),textcoords='offset points',fontsize=7.5,color=T2)
    a.set_title(lab,loc='left',fontsize=11); a.set_xlabel('Average national income per adult, real growth, % per year')
ax[0].set_ylabel('Bottom-50% average income, real growth, % per year')
fig.suptitle('Bottom-half income growth vs average growth, 24 high-income countries, 1980-2023',x=0.01,ha='left',fontsize=13)
fig.text(0.01,0.005,'Source: World Inequality Database bulk files (accessed 2026-12-21); own calculations. Points below the dashed line: bottom 50% grew slower than the mean.',fontsize=7.5,color=T2)
fig.tight_layout(rect=(0,0.02,1,0.96)); fig.savefig(D+'/Q1_fig1_b50_vs_mean_growth.png'); plt.close()
# 2 growth capture stacked bars
u=t[t.g_mean>=0.5].sort_values('capt_pre_p0p50'); fig,ax=plt.subplots(figsize=(9,7)); left=np.zeros(len(u))
for k,c,lab in [('capt_pre_p0p50',B,'Bottom 50%'),('capt_pre_p50p90',A,'Middle 40%'),('capt_pre_p90p100',O,'Top 10%')]:
    ax.barh(u.country,u[k]*100,left=left,color=c,edgecolor='white',linewidth=1.5,label=lab,height=.7); left+=u[k].values*100
for i,(_,r) in enumerate(u.iterrows()): ax.text(1,i,f'{r.capt_pre_p0p50*100:.0f}%',va='center',color='white',fontsize=8)
ax.axvline(50,color=T2,lw=.8,ls=':'); ax.set_xlim(0,100); ax.set_xlabel('Share of total real growth in pre-tax national income, 1980-2023 (%)'); ax.grid(axis='y',visible=False)
ax.legend(loc='lower center',bbox_to_anchor=(0.5,1.0),ncol=3,frameon=False); ax.set_title('Who captured the growth? Pre-tax, 1980-2023',loc='left',fontsize=13,pad=28)
fig.text(0.01,0.005,'Source: WID (accessed 2026-12-21); own calculations. IT, GR, CH omitted (mean growth < 0.5%/yr).\nDotted line = 50%: the bottom-half share if growth were spread equally per person.',fontsize=7,color=T2)
fig.tight_layout(rect=(0,0.02,1,1)); fig.savefig(D+'/Q1_fig2_growth_capture.png'); plt.close()
# 3 coefficient plot: FE vs pooled
R=pd.read_csv(D+'/Q1_panel_regressions.csv'); names={'cbc':'Collective bargaining coverage','tud':'Union density','epl':'Employment protection (regular)','tax':'Tax revenue / GDP','socx':'Social spending / GDP','emp':'Employment rate'}
fig,ax=plt.subplots(1,2,figsize=(12,4.8),sharey=True)
for a,dep,ttl in zip(ax,['gb_pre','gb_post'],['Pre-tax bottom-50% growth minus mean growth','Post-tax bottom-50% growth minus mean growth']):
    for j,(sp,c,lab) in enumerate([(f'B2_level_on_relgrowth[{dep}]:hi_5y',B,'Country + period FE (within-country)'),(f'B4_pooled_periodFE_only[{dep}]:hi_5y',O,'Period FE only (pooled)')]):
        x=R[(R.spec==sp)&(R.term=='z')].set_index('inst').loc[list(names)]
        y=np.arange(len(names))+(0.16 if j==0 else -0.16)
        a.errorbar(x.coef,y,xerr=1.96*x.se,fmt='o',color=c,ms=7,lw=2,label=lab,markeredgecolor='white')
    a.axvline(0,color=T2,lw=1); a.set_yticks(range(len(names))); a.set_yticklabels(list(names.values())); a.set_title(ttl,loc='left',fontsize=10.5); a.set_xlabel('pp/yr per 1 SD of institution at window start (95% CI)'); a.grid(axis='y',visible=False)
ax[0].legend(loc='lower left',bbox_to_anchor=(0,1.07),ncol=2,frameon=False)
fig.suptitle('Lagged institutions and bottom-50% relative growth: sign depends on specification',x=0.01,ha='left',fontsize=13,y=1.12)
fig.text(0.01,-0.03,'40 high-income countries, 5-year windows 1980-2020, SEs clustered by country. Descriptive correlations, not causal estimates. Source: WID, OECD, UNU-WIDER GRD, World Bank via OWID; own calculations.',fontsize=7.5,color=T2)
fig.savefig(D+'/Q1_fig3_institution_coefs.png',bbox_inches='tight'); plt.close()
# 4 equality-dynamism
W=pd.read_csv(D+'/Q1_windows_10y.csv'); w=W[W.core==1].dropna(subset=['gprod'])
fig,ax=plt.subplots(1,2,figsize=(12,5),sharex=True)
for a,y,lab in zip(ax,['gprod','ggdp'],['Labour productivity per hour (PWT), growth over next 10 years, %/yr','Real GDP per capita (WID), growth over next 10 years, %/yr']):
    a.scatter(w.top10,w[y],s=38,color=B,edgecolor='white',linewidth=1.2,zorder=3); b=np.polyfit(w.top10,w[y],1); xs=np.array([w.top10.min(),w.top10.max()]); a.plot(xs,b[0]+0*xs if False else np.polyval(b,xs),color=T2,lw=1.2)
    for _,r in w[(w[y]>4)|(w.top10>42)|(w[y]<-0.5)].iterrows(): a.annotate(f'{r.country} {int(r.y0)}',(r.top10,r[y]),xytext=(4,3),textcoords='offset points',fontsize=7,color=T2)
    a.set_title(lab,loc='left',fontsize=10); a.set_xlabel('Top-10% pre-tax income share at start of decade (%)'); a.text(0.98,0.03,f'raw OLS slope {b[0]:+.3f} pp per share-point, r = {np.corrcoef(w.top10,w[y])[0,1]:+.2f}, N = {len(w)}',transform=a.transAxes,ha='right',fontsize=8,color=T2)
fig.suptitle('No sign that higher top-income concentration buys faster subsequent growth (24 high-income countries, decades from 1980, 1990, 2000, 2010)',x=0.01,ha='left',fontsize=11.5)
fig.text(0.01,0.005,'Source: WID, Penn World Table via OWID (accessed 2026-12-21); own calculations. Raw pooled scatter; regression versions with controls in Q1_equality_dynamism.csv.',fontsize=7.5,color=T2)
fig.tight_layout(rect=(0,0.02,1,0.95)); fig.savefig(D+'/Q1_fig4_top10_vs_growth.png'); plt.close()
# 5 dumbbell: pass-through by period
p=T[(T.core==1)&T.period.isin(['1980-2000','2000-2023'])].pivot(index='country',columns='period',values=['pt_pre','g_mean'])
p=p[(p['g_mean']>0.5).all(axis=1)]['pt_pre'].sort_values('2000-2023'); fig,ax=plt.subplots(figsize=(8,6.5))
for i,(c,r) in enumerate(p.iterrows()): ax.plot([r['1980-2000'],r['2000-2023']],[i,i],color=GR,lw=2.5,zorder=1)
ax.scatter(p['1980-2000'],range(len(p)),color=O,s=55,label='1980-2000',edgecolor='white',zorder=3); ax.scatter(p['2000-2023'],range(len(p)),color=B,s=55,label='2000-2023',edgecolor='white',zorder=3)
ax.axvline(1,color=T2,lw=1,ls='--'); ax.set_yticks(range(len(p))); ax.set_yticklabels(p.index); ax.grid(axis='y',visible=False); ax.set_xlabel('Pass-through ratio = bottom-50% pre-tax income growth / mean income growth')
ax.legend(loc='lower center',bbox_to_anchor=(0.5,1.0),ncol=2,frameon=False); ax.set_title('Pre-tax pass-through to the bottom half, by period',loc='left',fontsize=13,pad=28)
fig.text(0.01,0.005,'Source: WID (accessed 2026-12-21); own calculations. Countries with mean growth < 0.5%/yr in either period omitted (ratio unstable).',fontsize=7.5,color=T2)
fig.tight_layout(rect=(0,0.02,1,1)); fig.savefig(D+'/Q1_fig5_passthrough_by_period.png'); plt.close()
print(p.to_string())
