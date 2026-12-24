"""Blind the holdout. Usage: L2_holdout_blind.py RAW_DIR DATA_DIR"""
import pandas as pd,numpy as np,sys,re
R,D=sys.argv[1:3]; rng=np.random.default_rng(424242)
d=pd.concat([pd.read_csv(f'{R}/holdout{k}.csv',dtype=str,keep_default_na=False) for k in (1,2,3)],ignore_index=True)
assert d.row_id.is_unique
d['t']=d.citation.str.lower().str.replace(r'\W+','',regex=True)
print('rows',len(d),'studies',d.study_key.nunique(),d.effect_sign.value_counts().to_dict(),d.is_cost.value_counts().to_dict(),d.treatment_direction.value_counts().to_dict()); print(d.drop_duplicates('study_key').treatment_type.value_counts().to_dict())
d.drop(columns='t').to_csv(f'{D}/L2_holdout_studies.csv',index=False)
u=rng.permutation(d.study_key.unique()); d['o']=d.study_key.map({s:i for i,s in enumerate(u)}); d['r']=rng.random(len(d)); d=d.sort_values(['o','r']).reset_index(drop=True); d['bid']=[f'x{i+1:03d}' for i in range(len(d))]; d[['bid','row_id']].to_csv(f'{D}/L2_holdout_key.csv',index=False)
out=[]
for o,g in d.groupby('o'):
    for s,h in g.groupby('setting_neutral',sort=False):
        out.append('SETTING: '+s); out+=['  (CODE FOR THE REVERSE CHANGE: the incentive made stronger)'] if h.treatment_direction.iloc[0]=='weakens' else []; out+=[f'  {r.bid} | outcome: {r.outcome_neutral} | good direction: {r.good_direction}' for r in h.itertuples()]; out.append('')
open(f'{R}/blind_holdout.txt','w').write('\n'.join(out)); print(len(d),'rows blinded')
