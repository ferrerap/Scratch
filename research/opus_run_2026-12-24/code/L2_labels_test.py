"""Outcome-type test per 08_L2_OUTCOME_TYPE_PLAN.md, written before the labels. Usage: L2_labels_test.py DATA_DIR"""
import pandas as pd,numpy as np,sys
D=sys.argv[1]; rng=np.random.default_rng(21); rd=lambda f:pd.read_csv(f'{D}/{f}',dtype=str,keep_default_na=False)
h=rd('L2_holdout_scored.csv'); kh=pd.read_csv(f'{D}/L2_holdout_key.csv').set_index('row_id').bid; h['id']=h.rid.map(kh); h['nq']=h.neglect; h['s']='holdout'; h['sgn']=h.effect_sign
c=rd('L2_confirm_scored.csv'); c['id']=c.bid; c['nq']=c['Neglect only']; c['s']='third'; c['sgn']=c.sg
a=pd.concat([x[(x.is_cost!='yes')&(x.recog=='False')][['id','study','s','nq','Rule A','harm','sgn','access']] for x in (h,c)]); 
for q in ('nq','Rule A','harm'): a[q]=a[q].astype(float)
L={k:rd(f'stress/L2_labels_{k}.csv').set_index('id') for k in 'AB'}; k1=[(L['A'].loc[a.id,q].values==L['B'].loc[a.id,q].values) for q in ('kind','final_harm')]; print('reader agreement kind %.2f final_harm %.2f'%tuple(x.mean() for x in k1))
a['kind']=np.where(k1[0],L['A'].loc[a.id].kind,'split'); a['fh']=np.where(k1[1],L['A'].loc[a.id].final_harm,'split'); a['hint']=a.id.map(rd('stress/L2_leak_ratings.csv').set_index('id').hint)
def ba(d,p): w=1/d.groupby('study').study.transform('size').values; H=d.harm.values; return ((w*H*p).sum()/(w*H).sum()+(w*(1-H)*(1-p)).sum()/(w*(1-H)).sum())/2
def t(d,l):
    st=d.study.values; u=pd.unique(st); G=[np.where(st==x)[0] for x in u]; b=np.concatenate(G); r=[]
    for q in ('nq','Rule A'):
        p=d[q].values; o=ba(d,p); n=0
        for _ in range(1500): z=np.empty(len(d)); z[b]=p[np.concatenate([G[i] for i in rng.permutation(len(u))])]; n+=ba(d,z)>=o-1e-12
        B=[]
        for _ in range(500):
            x=d.iloc[np.concatenate([G[i] for i in rng.integers(0,len(u),len(u))])]
            if 0<x.harm.sum()<len(x): B.append(ba(x,x[q].values))
        r.append(f'{q} {o:.3f} [{np.percentile(B,2.5):.2f},{np.percentile(B,97.5):.2f}] p={(n+1)/1501:.4f}')
    w=1/d.groupby('study').study.transform('size'); e=' '.join(f"{'yes' if v else 'no'}: harm {np.average(d.harm[d.nq==v],weights=w[d.nq==v]):.2f} benefit {np.average(d.sgn[d.nq==v]=='benefit',weights=w[d.nq==v]):.2f}" for v in (1,0) if (d.nq==v).any()); print(f'{l}: {len(u)} studies {len(d)} rows | '+' | '.join(r)+' | '+e)
Q=a[a.kind=='quality_or_harm']; t(Q,'MAIN quality or harm, pooled'); [t(Q[Q.s==s],'  '+s) for s in ('holdout','third')]; t(a[a.kind=='activity_or_money'],'activity or money, pooled'); [t(a[(a.kind=='activity_or_money')&(a.s==s)],'  '+s) for s in ('holdout','third')]; F=a[a.fh=='yes']; t(F,'final harm, pooled'); [t(F[F.s==s],'  '+s) for s in ('holdout','third')]; t(Q[Q.hint=='none'],'quality, rated and no wording hint'); t(Q[Q.access=='fulltext'],'quality, full text'); t(a,'all outcomes, pooled')
a.to_csv(f'{D}/stress/L2_labels_scored.csv',index=False)
