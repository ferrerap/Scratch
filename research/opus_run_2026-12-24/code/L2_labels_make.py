"""Make the outcome-type labelling file. Usage: L2_labels_make.py DATA_DIR OUT_TXT"""
import pandas as pd,sys
D,O=sys.argv[1:3]; h=pd.read_csv(f'{D}/L2_holdout_studies.csv',dtype=str,keep_default_na=False); h['id']=h.row_id.map(pd.read_csv(f'{D}/L2_holdout_key.csv').set_index('row_id').bid); c=pd.read_csv(f'{D}/L2_confirm_studies.csv',dtype=str,keep_default_na=False); c['id']=c.row_id.map(pd.read_csv(f'{D}/L2_confirm_key.csv').set_index('row_id').bid)
a=pd.concat([h[(h.is_cost!='yes')&(h.cand!='h171')],c[c.is_cost!='yes']]); u=a.study_key.drop_duplicates().sample(frac=1,random_state=77); out=[]
for s in u:
    g=a[a.study_key==s]; out.append('SETTING: '+g.setting_neutral.iloc[0]); out+=[f'  {r.id} | outcome: {r.outcome_neutral} | good direction: {r.good_direction}' for r in g.itertuples()]; out.append('')
open(O,'w').write('\n'.join(out)); print(len(a),'rows',len(u),'studies')
