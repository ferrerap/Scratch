"""Line 4 tests, per 06_L4_SAFEGUARDS_PLAN.md. Usage: L4_analyse.py DATA_DIR"""
import pandas as pd,numpy as np,sys
D=sys.argv[1]; rng=np.random.default_rng(4); d=pd.read_csv(f'{D}/L4_rows.csv',dtype=str,keep_default_na=False)
d['study']=d.study_key; INFO=['disclosure','private_feedback']; CONS=['audit_with_consequence','pay_for_the_outcome','liability','who_pays']
print('rows',len(d),'studies',d.study.nunique()); print(d.source.value_counts().to_dict(),d.access.value_counts().to_dict(),d.design_strength.value_counts().to_dict())
h2h=d[d.second_safeguard!='']; m=d[(d.second_safeguard=='')&(d.outcome_role=='at_risk')].copy()
m['imp']=(m.effect=='improved')*1.; m['worse']=(m.effect=='worse')*1.; m['grp']=np.where(m.safeguard.isin(INFO),'info',np.where(m.safeguard.isin(CONS),'consequence','other'))
def tab(x,by):
    for v,g in x.groupby(by): w=1/g.groupby('study').study.transform('size'); print(f"  {v:26} studies {g.study.nunique():3} rows {len(g):3} improved {np.average(g.imp,weights=w):.2f} worse {np.average(g.worse,weights=w):.2f}")
def s1(x,l):
    x=x[x.grp!='other']; s=x.groupby(['study','grp']).imp.mean().reset_index(); a,b=s[s.grp=='consequence'].imp.values,s[s.grp=='info'].imp.values; gap=a.mean()-b.mean(); z=np.concatenate([a,b]); p=np.mean([abs((lambda q:q[:len(a)].mean()-q[len(a):].mean())(rng.permutation(z)))>=abs(gap)-1e-12 for _ in range(5000)]); bs=[rng.choice(a,len(a)).mean()-rng.choice(b,len(b)).mean() for _ in range(3000)]; print(f'S1 {l}: consequence {a.mean():.2f} (n={len(a)}) information {b.mean():.2f} (n={len(b)}) gap {gap:.2f} {np.percentile(bs,[2.5,97.5]).round(2)} p={p:.3f}')
print('at-risk outcomes by safeguard'); tab(m,'safeguard'); print('by group'); tab(m,'grp')
s1(m,'all'); s1(m[m.source=='frame'],'frame only'); s1(m[m.design_strength=='strong'],'strong designs'); s1(m[m.combined_with.isin(['none',''])],'single safeguards'); s1(m[m.access=='fulltext'],'full text')
s1(m[m.alt_copy=='no'],'without alternative copies'); s1(m[m.doubtful=='no'],'without doubtful rows'); s1(m[~m.safeguard.eq('private_feedback')],'public disclosure only'); s1(m[~m.safeguard.eq('pay_for_the_outcome')],'penalties only, no bonus pay')
print('S2 disclosure by whether users can choose and read it'); tab(m[m.safeguard=='disclosure'],'users_can_choose_and_read_it')
print('side outcomes'); x=d[(d.outcome_role=='side')&(d.second_safeguard=='')].copy(); x['imp']=(x.effect=='improved')*1.; x['worse']=(x.effect=='worse')*1.; tab(x,'safeguard')
print('S3 head to head'); print(h2h[['study','safeguard','second_safeguard','at_risk_outcome','outcome_role','head_to_head_winner','design_strength','source']].to_string(max_colwidth=60))
