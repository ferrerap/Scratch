"""Compare holdout signs with the audit and rerun with audited signs. Usage: L2_holdout_audit.py DATA_DIR"""
import pandas as pd,numpy as np,sys
D=sys.argv[1]; a=pd.read_csv(f'{D}/L2_holdout_sign_audit.csv',dtype=str,keep_default_na=False).set_index('row_id'); r=pd.read_csv(f'{D}/L2_holdout_studies.csv',dtype=str,keep_default_na=False).set_index('row_id').loc[a.index]; s=pd.read_csv(f'{D}/L2_holdout_scored.csv',dtype=str,keep_default_na=False).set_index('rid')
print('sign agreement',(a.sign_as_run==r.effect_sign).mean()); print(pd.crosstab(r.effect_sign,a.sign_as_run)); print(pd.crosstab(r.treatment_direction,a.treatment_strengthens))
for i in a.index:
    if a.sign_as_run[i]!=r.effect_sign[i] or (r.treatment_direction[i]=='strengthens')!=(a.treatment_strengthens[i]!='no'): print(i,r.study_key[i],'|',r.outcome_neutral[i],'| recorded',r.effect_sign[i],r.treatment_direction[i],'| audit',a.sign_as_run[i],a.treatment_strengthens[i],'|',a.comment[i][:160])
fl={'harm':'benefit','benefit':'harm','null':'null'}
def f(d): 
    d=d.assign(w=1/d.groupby('study').study.transform('size'),H=(d.sg=='harm')*1.,p=d.neglect.astype(float)); return round(((d.w*d.H*d.p).sum()/(d.w*d.H).sum()+(d.w*(1-d.H)*(1-d.p)).sum()/(d.w*(1-d.H)).sum())/2,3)
s=s[(s.is_cost!='yes')&(s.recog=='False')].copy(); s['sg']=s.effect_sign; print('before',f(s))
for i in a.index.intersection(s.index):
    if a.sign_as_run[i] in fl: s.loc[i,'sg']=fl[a.sign_as_run[i]] if a.treatment_strengthens[i]=='no' else a.sign_as_run[i]
print('with audited signs swapped in',f(s)); u=[i for i in a.index if a.treatment_strengthens[i]=='unclear']; print('without rows of unclear direction',f(s.drop(index=[i for i in u if i in s.index])),len(u))
