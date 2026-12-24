"""Line 3, T3.2 (part): real change of selected US federal parameters since last set in law, to Nov 2026 (CPI-U). ILLUSTRATIVE list, not a population."""
import pandas as pd, sys
R,OUT=sys.argv[1:3]
c=pd.read_csv(R+'/cpi.csv'); c.columns=['d','v']; c=c.set_index('d').v; now=c.iloc[-1]
g=pd.read_csv(R+'/ahe.csv'); g.columns=['d','v']; g=g.set_index('d').v
L=[('Truck liability insurance minimum, ordinary freight','$750,000','1985-01-01','aligns private cost with harm','https://www.law.cornell.edu/cfr/text/49/387.9'),
('Federal gasoline tax (18.3c + 0.1c)','18.4 cents','1993-10-01','prices road use and pollution','https://www.law.cornell.edu/uscode/text/26/4081'),
('Federal minimum wage','$7.25','2009-07-01','wage floor','https://fred.stlouisfed.org/series/FEDMINNFRWG'),
('SSI asset limit, individual','$2,000','1989-01-01','eligibility','https://www.law.cornell.edu/uscode/text/42/1382'),
('Capital-loss deduction limit','$3,000','1978-01-01','loss offset','https://www.law.cornell.edu/uscode/text/26/1211'),
('Home-sale gain exclusion, single','$250,000','1997-05-01','tax preference','https://www.law.cornell.edu/uscode/text/26/121'),
('Social Security benefit tax threshold, single','$25,000','1984-01-01','tax threshold (drift raises tax)','https://www.law.cornell.edu/uscode/text/26/86')]
r=pd.DataFrame([dict(parameter=a,value=v,set_date=d,role=role,real_change_cpi=c[d]/now-1,change_vs_production_wage=g[d]/g.iloc[-1]-1,source=s) for a,v,d,role,s in L])
r.to_csv(OUT+'/L3_drift_parameters.csv',index=False,float_format='%.4f'); print(r.drop(columns='source').round(3).to_string())
