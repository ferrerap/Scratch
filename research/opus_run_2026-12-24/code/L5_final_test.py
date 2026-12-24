"""Final-outcome check per 10_FINAL_OUTCOME_CHECK_PLAN.md, written before labels and audit exist. Usage: L5_final_test.py DATA_DIR"""
import pandas as pd,numpy as np,sys
D=sys.argv[1]; rng=np.random.default_rng(66); rd=lambda f:pd.read_csv(f'{D}/{f}',dtype=str,keep_default_na=False)
i=rd('L5_final_index.csv').set_index('id'); r=pd.concat([rd('L4_rows.csv')[['row_id','effect']],rd('L5_rows1.csv')[['row_id','effect']],rd('L5_rows2.csv')[['row_id','effect']]]); r.index='S'+r.row_id; i['effect']=r.effect.reindex(i.index)
A,B=[rd(f'final_kind_{k}.csv').set_index('id').kind.reindex(i.index) for k in 'AB']; print('reader agreement %.2f'%(A==B).mean()); i['kind']=np.where(A==B,A,'split'); print(pd.crosstab(i.src,i.kind))
a=pd.concat([rd('final_audit1.csv'),rd('final_audit2.csv')]).set_index('id'); j=a.join(i[['effect','study','outcome','kind']],rsuffix='_rec'); k=j[j.effect!='unknown']; print('audit agrees',(k.effect==k.effect_rec).sum(),'of',len(k)); print(pd.crosstab(k.effect_rec,k.effect)); print(k[k.effect!=k.effect_rec][['study','outcome','effect_rec','effect','comment']].to_string(max_colwidth=90)); print('nulls precise?',j[j.effect=='no_clear_change'].precise_null.value_counts().to_dict(),'credible',j.credible.value_counts().to_dict())
i['aud']=i.effect; u=k.index; i.loc[u,'aud']=k.effect
def f1(d,e,l):
    d=d[d.kind.isin(['welfare','target_behaviour'])].copy(); d['imp']=(d[e]=='improved')*1.; d['bad']=(d[e]=='worse')*1.; s=d.groupby(['src','study','kind'])[['imp','bad']].mean().reset_index(); w,t=s[s.kind=='welfare'],s[s.kind=='target_behaviour']
    if len(w)<3 or len(t)<3: print(l,'too few'); return
    g=w.imp.mean()-t.imp.mean(); z=np.r_[w.imp.values,t.imp.values]; n=len(w); p=np.mean([abs((lambda q:q[:n].mean()-q[n:].mean())(rng.permutation(z)))>=abs(g)-1e-12 for _ in range(5000)]); b=[rng.choice(w.imp.values,n).mean()-rng.choice(t.imp.values,len(t)).mean() for _ in range(3000)]
    print(f'{l}: target {t.imp.mean():.2f} (n={len(t)}, worse {t.bad.mean():.2f}) welfare {w.imp.mean():.2f} (n={n}, worse {w.bad.mean():.2f}) gap {g:.2f} [{np.percentile(b,2.5):.2f},{np.percentile(b,97.5):.2f}] p={p:.4f}')
    q=s.pivot_table(index=['src','study'],columns='kind',values='imp').dropna(); 
    if len(q): print(f'   F2 same studies n={len(q)}: target {q.target_behaviour.mean():.2f} welfare {q.welfare.mean():.2f}; welfare lower in {(q.welfare<q.target_behaviour).sum()}, higher in {(q.welfare>q.target_behaviour).sum()}')
for e,l in (('effect','recorded'),('aud','with audited effects')): f1(i,e,'F1 MAIN both lines, '+l); f1(i[i.src=='L4'],e,'  Line 4, '+l); f1(i[i.src=='L5'],e,'  Line 5, '+l)
H=i.sector.str.contains('health|hospital|medic|pharm|dent|physician|prescri|clinic|drug|nursing|care|emergency|surg|cardi|practice|elder|opioid|orthop',case=False)
for h,l in ((H,'health'),(~H,'other sectors')): f1(i[h],'aud','F3 all, '+l); f1(i[h&(i.src=='L5')],'aud','F3 Line 5, '+l)
w=i[(i.src=='L5')&(i.kind=='welfare')]; print(w[['study','fix','sector','outcome','effect','aud']].to_string(max_colwidth=70)); s=i[i.kind=='spending_price']; print('spending/price',pd.crosstab(s.src,s.aud))
i.to_csv(f'{D}/L5_final_scored.csv')
