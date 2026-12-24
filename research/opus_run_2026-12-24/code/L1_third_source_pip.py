"""Line 1 third source: World Bank PIP (household surveys, disposable income per person, decile shares). Independent of WID, PSZ and AS.
Share drift = annualised dln(bottom-50 share) over the longest span with start<=1990 and end>=2015, income surveys, 24 rich countries."""
import pandas as pd, numpy as np, sys
F,OUT=sys.argv[1:3]
iso=dict(US='USA',CA='CAN',GB='GBR',IE='IRL',AU='AUS',NZ='NZL',FR='FRA',DE='DEU',IT='ITA',ES='ESP',PT='PRT',GR='GRC',NL='NLD',BE='BEL',LU='LUX',AT='AUT',CH='CHE',SE='SWE',NO='NOR',DK='DNK',FI='FIN',IS='ISL',JP='JPN',KR='KOR')
d=pd.read_csv(F,low_memory=False); d=d[(d.welfare_type=='income')&(d.reporting_level=='national')]
d['b50']=d[[f'decile{i}' for i in range(1,6)]].sum(axis=1); d['t10']=d.decile10
rows=[]
for c,k in iso.items():
    x=d[(d.country_code==k)&(d.b50>0)].drop_duplicates('reporting_year').set_index('reporting_year').sort_index()
    if not len(x): rows.append(dict(country=c)); continue
    def pick(t): return min(x.index,key=lambda y:abs(y-t))
    a,b=pick(1980),pick(2019); 
    if a>1990 or b<2015: rows.append(dict(country=c,start=a,end=b)); continue
    n=b-a; rows.append(dict(country=c,start=a,end=b,b50_start=x.b50[a],b50_end=x.b50[b],share_drift=np.log(x.b50[b]/x.b50[a])/n*100,mean_growth=np.log(x['mean'][b]/x['mean'][a])/n*100,comparable=x.survey_comparability.loc[[a,b]].nunique()==1))
r=pd.DataFrame(rows).sort_values('share_drift'); r['b50_growth']=r.mean_growth+r.share_drift; r['pass_through']=r.b50_growth/r.mean_growth
r.to_csv(OUT+'/L1_pip_share_drift.csv',index=False,float_format='%.4f'); print(r.round(3).to_string())
u=d[d.country_code=='USA'].set_index('reporting_year').b50
m=d[d.country_code=='USA'].set_index('reporting_year')['mean']
for a,b in [(1979,2019),(1980,2019),(1979,2000),(1980,2000),(2000,2019),(2000,2023),(1968,2019)]:
    if a in u and b in u: n=b-a; s=np.log(u[b]/u[a])/n*100; g=np.log(m[b]/m[a])/n*100; print(a,b,'share',round(u[a],4),round(u[b],4),'drift',round(s,3),'mean g',round(g,2),'pass-through',round((g+s)/g,2))
