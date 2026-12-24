"""Line 5 tests per 09_L5_REMOVE_CONFLICT_PLAN.md, written before any row was read. Usage: L5_analyse.py DATA_DIR"""
import pandas as pd,numpy as np,sys
D=sys.argv[1]; rng=np.random.default_rng(55); d=pd.concat([pd.read_csv(f'{D}/L5_rows{i}.csv',dtype=str,keep_default_na=False) for i in (1,2)]); 
if len(sys.argv)>2: x=[l.split(',')[0].strip() for l in open(sys.argv[2]) if l.strip()]; d=d[~d.row_id.isin(x)]
d['imp']=(d.effect=='improved')*1.; d['worse']=(d.effect=='worse')*1.; print(len(d),'rows',d.study_key.nunique(),'studies'); [print(c,d.drop_duplicates('study_key')[c].value_counts().to_dict()) for c in ('source','access','design_strength','removal_type','full_or_partial','sector')]
def sh(x,l):
    s=x.groupby('study_key')[['imp','worse']].mean(); n=len(s)
    if n<2: print(f'  {l}: {n} studies'); return None
    b=[s.imp.values[rng.integers(0,n,n)].mean() for _ in range(4000)]; print(f'  {l}: {n} studies {len(x)} rows improved {s.imp.mean():.2f} [{np.percentile(b,2.5):.2f},{np.percentile(b,97.5):.2f}] worse {s.worse.mean():.2f}'); return s.imp
R=d[d.removal_type!='disclosure_only']; B=R[R.outcome_role=='biased_decision']; F=R[R.outcome_role=='final_outcome']
print('R1 biased decision'); sh(B,'ALL'); [sh(B[B.source==v],v) for v in ('frame','reform_search')]; [sh(B[B.design_strength==v],v) for v in ('strong','moderate')]; [sh(B[B.full_or_partial==v],v) for v in ('full','partial')]; print(' by type'); [sh(g,t) for t,g in B.groupby('removal_type')]; print(' by sector'); h=B.sector.str.contains('health|hospital|medic|pharm|dent|physician|prescri|clinic|drug',case=False); sh(B[h],'health'); sh(B[~h],'other')
print('R2 final outcomes'); sh(F,'ALL'); both=set(B.study_key)&set(F.study_key); print('  studies with both:',len(both)); sh(B[B.study_key.isin(both)],'decision, same studies'); sh(F[F.study_key.isin(both)],'final, same studies')
a,b=B.groupby('study_key').imp.mean(),F.groupby('study_key').imp.mean()
if len(b)>2: o=a.mean()-b.mean(); u=[a.sample(frac=1,replace=True,random_state=i).mean()-b.sample(frac=1,replace=True,random_state=i+9999).mean() for i in range(2000)]; print(f'  gap {o:.2f} [{np.percentile(u,2.5):.2f},{np.percentile(u,97.5):.2f}]')
print('R3 side effects'); S=R[R.outcome_role.str.startswith('side')]; [print(' ',r,g.study_key.nunique(),'studies, any worse',int(g.groupby('study_key').worse.max().sum())) for r,g in S.groupby('outcome_role')]; z=S[S.outcome_role.isin(['side_shift','side_access'])]; print('  shift or access: worse in',int(z.groupby('study_key').worse.max().sum()),'of',z.study_key.nunique())
print('R4 full types against flatter pay'); sh(B[B.removal_type!='flatten_pay'],'types 1 to 4'); sh(B[B.removal_type=='flatten_pay'],'type 5')
print('comparison: disclosure of the conflict only'); X=d[d.removal_type=='disclosure_only']; sh(X[X.outcome_role=='biased_decision'],'biased decision')
