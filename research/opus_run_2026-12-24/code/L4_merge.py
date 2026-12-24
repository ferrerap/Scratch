"""Join the three Line 4 lanes. Rules set from the assemblers' notes before any totals were computed. Usage: L4_merge.py DATA_DIR"""
import pandas as pd,sys
D=sys.argv[1]; d=pd.concat([pd.read_csv(f'{D}/L4_partial/rows{i}.csv',dtype=str,keep_default_na=False) for i in (1,2,3)]).reset_index(drop=True); n=len(d)
drop={}
for i in d.index:
    r,k=d.row_id[i],d.study_key[i]
    if k=='olken2007' and r.startswith('L3'): drop[r]='same study in three lanes, lane 2 kept'
    if k=='Olken2007': drop[r]='same study in three lanes, lane 2 kept'
    if k=='AshrafBandieraJack2014': drop[r]='same study in two lanes, lane 3 kept (it reports the formal test)'
    if k=='wangx2014': drop[r]='same experiment as zhangx2014'
    if r=='L1-070': drop[r]='same estimate as L1-069'
    if r=='L2-011': drop[r]='direction of effect unknown'
d['dropped']=d.row_id.map(drop).fillna(''); d['study_key']=d.study_key.replace({'Doctor2023':'Meeker2016'})
alt=['Mbiti2019','Khan2025']; d['alt_copy']=(d.study_key.isin(alt)|d.cand.isin(['s147','s195'])).map({True:'yes',False:'no'})
BAD_ROWS=('L2-008','L2-069','L2-071','L2-018'); BAD_STUDIES=('s028','s283','s154','s055')  # flagged by the assemblers as weak or contradictory
d['doubtful']=[('yes' if r in BAD_ROWS or c in BAD_STUDIES else 'no') for r,c in zip(d.row_id,d.cand)]
d.to_csv(f'{D}/L4_rows_all.csv',index=False); k=d[d.dropped=='']; k.to_csv(f'{D}/L4_rows.csv',index=False); print(n,'rows,',len(drop),'dropped,',len(k),'kept,',k.study_key.nunique(),'studies; alternative-copy rows',(k.alt_copy=='yes').sum(),'doubtful',(k.doubtful=='yes').sum())
