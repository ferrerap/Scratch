"""Line 4 checks after the audit. Usage: L4_robust.py DATA_DIR"""
import pandas as pd,numpy as np,sys,warnings; warnings.filterwarnings('ignore')
import statsmodels.api as sm
D=sys.argv[1]; rng=np.random.default_rng(4); d=pd.read_csv(f'{D}/L4_rows.csv',dtype=str,keep_default_na=False).set_index('row_id'); a=pd.read_csv(f'{D}/L4_audit.csv',dtype=str,keep_default_na=False).set_index('row_id')
INFO=['disclosure','private_feedback']; CONS=['audit_with_consequence','pay_for_the_outcome','liability','who_pays']
def prep(d):
    m=d[(d.second_safeguard=='')&(d.outcome_role=='at_risk')].copy(); m['imp']=(m.effect=='improved')*1.; m['g']=np.where(m.safeguard.isin(INFO),0,np.where(m.safeguard.isin(CONS),1,-1)); return m[m.g>=0]
def gap(m,l,N=5000):
    s=m.groupby(['study_key','g']).imp.mean().reset_index(); x,y=s[s.g==1].imp.values,s[s.g==0].imp.values; z=np.r_[x,y]; o=x.mean()-y.mean(); p=np.mean([abs((lambda q:q[:len(x)].mean()-q[len(x):].mean())(rng.permutation(z)))>=abs(o)-1e-12 for _ in range(N)]); print(f'{l}: {x.mean():.3f} (n={len(x)}) vs {y.mean():.3f} (n={len(y)}) gap {o:.3f} p={p:.3f}')
m=prep(d); gap(m,'as recorded'); e=d.copy(); u=a[a.effect!='unknown'].index; e.loc[u,'effect']=a.effect[u]; e.loc[a.index,'safeguard']=a.safeguard_class; gap(prep(e),'audited codes swapped in')
m['health']=m.sector.str.contains('health|hospital|nursing|care|clinic|medic|emergency|prescri|physician',case=False)*1.; m['strong']=(m.design_strength=='strong')*1.; m['bundled']=(~m.combined_with.isin(['','none']))*1.; m['w']=1/m.groupby('study_key').study_key.transform('size')
r=sm.WLS(m.imp,sm.add_constant(m[['g','health','strong','bundled']].astype(float)),weights=m.w).fit(cov_type='cluster',cov_kwds={'groups':pd.factorize(m.study_key)[0]}); print('controls for health, design, bundling:',{c:(round(r.params[c],2),round(r.pvalues[c],3)) for c in ('g','health','strong','bundled')})
for h,l in ((1,'health'),(0,'outside health')): gap(m[m.health==h],l)
aud=m[m.safeguard=='audit_with_consequence']; gap(pd.concat([aud,m[m.g==0]]),'audits only against information'); gap(pd.concat([m[m.safeguard=='pay_for_the_outcome'],m[m.g==0]]),'pay for the outcome against information')
x=m[m.safeguard=='disclosure']; s=x.groupby(['study_key','users_can_choose_and_read_it']).imp.mean().reset_index(); y,n=[s[s.users_can_choose_and_read_it==v].imp.values for v in ('yes','no')]; z=np.r_[y,n]; o=y.mean()-n.mean(); print(f'S2 disclosure: usable {y.mean():.2f} (n={len(y)}) not {n.mean():.2f} (n={len(n)}) gap {o:.2f} p={np.mean([abs((lambda q:q[:len(y)].mean()-q[len(y):].mean())(rng.permutation(z)))>=abs(o)-1e-12 for _ in range(5000)]):.3f}')
print('--- unplanned: audits'); gap(pd.concat([aud,m[m.g==0]]).query('health==0'),'audits against information, outside health'); t=pd.concat([aud,m[m.g==0]]).query('health==0'); gap(t[t.strong==1],'same, strong designs')
k=aud.drop_duplicates('study_key'); print(k.sector.value_counts().to_dict()); print(aud[['study_key','at_risk_outcome','effect','design_strength']].to_string(max_colwidth=80))
