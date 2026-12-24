"""Blind the confirmation sample. Usage: L2_confirm_blind.py RAW_DIR DATA_DIR"""
import pandas as pd,numpy as np,sys
R,D=sys.argv[1:3]; rng=np.random.default_rng(717171)
d=pd.concat([pd.read_csv(f'{R}/holdout{k}.csv',dtype=str,keep_default_na=False) for k in (1,2)],ignore_index=True); assert d.row_id.is_unique
print('rows',len(d),'studies',d.study_key.nunique()); [print(c,d[c].value_counts().to_dict()) for c in ('effect_sign','is_cost','outcome_kind','treatment_direction','borderline','access')]; print(d.drop_duplicates('study_key').treatment_type.value_counts().to_dict()); print(d.drop_duplicates('study_key').sector.value_counts().to_dict())
t=d.drop_duplicates('study_key').citation; print('same cand twice',d.groupby('cand').study_key.nunique().gt(1).sum())
d.to_csv(f'{D}/L2_confirm_studies.csv',index=False)
u=rng.permutation(d.study_key.unique()); d['o']=d.study_key.map({s:i for i,s in enumerate(u)}); d['r']=rng.random(len(d)); d=d.sort_values(['o','r']).reset_index(drop=True); d['bid']=[f'y{i+1:03d}' for i in range(len(d))]; d[['bid','row_id']].to_csv(f'{D}/L2_confirm_key.csv',index=False)
out=[]
for o,g in d.groupby('o'):
    for (s,td),h in g.groupby(['setting_neutral','treatment_direction'],sort=False):
        out.append('SETTING: '+s); out+=['  (CODE FOR THE REVERSE CHANGE: the incentive made stronger)'] if td=='weakens' else []; out+=[f'  {r.bid} | outcome: {r.outcome_neutral} | good direction: {r.good_direction}' for r in h.itertuples()]; out.append('')
open(f'{R}/blind_confirm.txt','w').write('\n'.join(out)); print(len(d),'rows blinded')
