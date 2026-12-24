"""Make blind files for the final-outcome check. Usage: L5_final_make.py DATA_DIR OUT_DIR"""
import pandas as pd,sys,re
D,O=sys.argv[1:3]; rd=lambda f:pd.read_csv(f'{D}/{f}',dtype=str,keep_default_na=False)
a=rd('L4_rows.csv'); a=a[(a.outcome_role=='at_risk')&(a.second_safeguard=='')]; a=pd.DataFrame(dict(id='S'+a.row_id,src='L4',study=a.study_key,fix=a.safeguard,sector=a.sector,outcome=a.at_risk_outcome,citation=a.citation,url=a.url))
b=pd.concat([rd(f'L5_rows{i}.csv') for i in (1,2)]); x=[l.strip() for l in open(f'{D}/L5_duplicates.txt')]; b=b[~b.row_id.isin(x)&(b.removal_type!='disclosure_only')]; role=b.outcome_role; b=pd.DataFrame(dict(id='S'+b.row_id,src='L5',study=b.study_key,fix=b.removal_type,sector=b.sector,outcome=b.outcome,citation=b.citation,url=b.url,role=role))
al=pd.concat([a,b]).sample(frac=1,random_state=91); open(f'{O}/label_in.txt','w').write('\n'.join(f'{r.id} | sector: {r.sector} | fix: {r.fix} | outcome: {r.outcome}' for r in al.itertuples())); al.to_csv(f'{D}/L5_final_index.csv',index=False)
W=re.compile(r'mortality|death|surviv|health|readmission|infection|sore|restraint|injur|fatal|score|learning|achievement|pollut|emission|return|default|crime|accident|satisf|anaemia|malnutrition|birth|illness',re.I)
c=pd.concat([b[b.role=='final_outcome'],a[a.outcome.str.contains(W)]]).sample(frac=1,random_state=92); c[['id','citation','url','fix','outcome']].to_csv(f'{O}/audit_in.csv',index=False); print(len(al),'to label',len(c),'to audit')
