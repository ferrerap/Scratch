"""Score the human check. Usage: F1b_kit_score.py rater1.csv rater2.csv KEY.csv
Pass mark fixed on 2026-12-25: each rater agrees with the AI label on at least 80% of the 50 unsplit main rows."""
import pandas as pd,numpy as np,sys
r1,r2,k=[pd.read_csv(f,keep_default_na=False) for f in sys.argv[1:4]]
a=k.merge(r1[['item','your_answer_yes_no_unsure']].rename(columns={'your_answer_yes_no_unsure':'r1'}),on='item').merge(r2[['item','your_answer_yes_no_unsure']].rename(columns={'your_answer_yes_no_unsure':'r2'}),on='item')
for c in ('r1','r2'): a[c]=a[c].str.strip().str.lower()
m=a[(a.block=='main')&(a.stratum!='split')].copy(); m['ai']=np.where(m.stratum=='both yes','yes','no')
def kap(x,y):
    o=np.mean(x==y); e=sum(np.mean(x==v)*np.mean(y==v) for v in set(x)|set(y)); return o,((o-e)/(1-e) if e<1 else 1.0)
for c in ('r1','r2'):
    ok=m[m[c].isin(['yes','no'])]; ag=np.mean(ok[c]==ok.ai); print(f'{c}: answered yes or no on {len(ok)} of {len(m)}; agrees with the AI label on {ag:.0%}; counting unsure as disagreement {np.mean(m[c]==m.ai):.0%}; PASS' if np.mean(m[c]==m.ai)>=0.8 else f'{c}: agreement {np.mean(m[c]==m.ai):.0%}; BELOW PASS MARK')
print('raters agree with each other: %.0f%%, kappa %.2f'%tuple(np.array(kap(a.r1.values,a.r2.values))*[100,1]))
b=m[(m.r1==m.r2)&m.r1.isin(['yes','no'])]; print(f'where both raters agree ({len(b)} rows): AI label matches {np.mean(b.r1==b.ai):.0%}')
h=a[a.r1.isin(['yes','no'])&(a.r1==a.r2)]; print('harm found where raters say yes: %.0f%% of %d; where they say no: %.0f%% of %d'%(100*h[h.r1=='yes'].study_found_harm.mean(),(h.r1=='yes').sum(),100*h[h.r1=='no'].study_found_harm.mean(),(h.r1=='no').sum()))
e=a[a.block=='extra']; print('extra block (models disagreed), raters side with the first model on',int(((e.r1==np.where(e.opus_A_yes==1,'yes','no'))).sum()),'of',len(e),'(rater 1)')
