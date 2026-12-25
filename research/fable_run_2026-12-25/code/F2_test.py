"""F2 tests, per 12_F2_REVERSED_CONFLICT_PLAN.md. Written before collection finished and before any coding.
Usage: F2_test.py DIR   (DIR holds F2_rows.csv, F2_key.csv, F2_codes_A.csv, F2_codes_B.csv)"""
import pandas as pd,numpy as np,sys
D=sys.argv[1]; rng=np.random.default_rng(1226)
d=pd.read_csv(f'{D}/F2_rows.csv',dtype=str,keep_default_na=False).merge(pd.read_csv(f'{D}/F2_key.csv',dtype=str),on='row_id',how='left')
C={x:pd.read_csv(f'{D}/F2_codes_{x}.csv',dtype=str,keep_default_na=False).set_index('bid') for x in 'AB'}
cd=d[d.bid.notna()].copy()
for x in 'AB':
    c=C[x].loc[cd.bid]
    for v in ('neglect_change','type','hard','forecast','recognised','hint'): cd[f'{v}_{x}']=c[v].values
def kap(a,b):
    a,b=np.asarray(a),np.asarray(b); o=np.mean(a==b); e=sum(np.mean(a==v)*np.mean(b==v) for v in set(a)|set(b)); return o,((o-e)/(1-e) if e<1 else 1.0)
print('CODER AGREEMENT',{v:'%.2f/%.2f'%kap(cd[v+'_A'],cd[v+'_B']) for v in ('neglect_change','type','hard','forecast','recognised','hint')})
cd['study']=cd.study_key; cd['harm']=(cd.effect_sign=='harm')*1.; cd['ben']=(cd.effect_sign=='benefit')*1.
cd['p_harm']=((cd.neglect_change_A=='more')*1.+(cd.neglect_change_B=='more'))/2; cd['p_ben']=((cd.neglect_change_A=='less')*1.+(cd.neglect_change_B=='less'))/2
cd['f_harm']=((cd.forecast_A=='harm')*1.+(cd.forecast_B=='harm'))/2; cd['f_ben']=((cd.forecast_A=='benefit')*1.+(cd.forecast_B=='benefit'))/2
cd['rec']=(cd.recognised_A=='yes')|(cd.recognised_B=='yes'); cd['study_rec']=cd.groupby('study').rec.transform('max'); cd['hintf']=(cd.hint_A=='yes')|(cd.hint_B=='yes')
cd['hardf']=(cd.hard_A=='yes')&(cd.hard_B=='yes'); cd['typ']=np.where(cd.type_A==cd.type_B,cd.type_A,'split')
ORD={'per_item_or_cost':0,'rate_of_return':0,'per_case':1,'price_cap':1,'per_person':2,'salary_or_budget':3}
def order(b,parts):
    if b in ORD: return ORD[b]
    p=[ORD[x.strip()] for x in parts.split('+') if x.strip() in ORD]; return np.mean(p) if p else np.nan
for dfm in (cd,d):
    o=np.array([order(a,'') if a!='blend' else order(a,bp) for a,bp in zip(dfm.basis_old,dfm.blend_parts)]); n=np.array([order(a,'') if a!='blend' else order(a,bp) for a,bp in zip(dfm.basis_new,dfm.blend_parts)])
    dfm['move']=np.where(np.isnan(o)|np.isnan(n)|(o==n),'unclear',np.where(n>o,'coarser','finer'))
def ba(d,p,t):
    w,H=d.w.values,d[t].values; return ((w*H*p).sum()/(w*H).sum()+(w*(1-H)*(1-p)).sum()/(w*(1-H)).sum())/2
def wt(d):
    d=d.reset_index(drop=True); d['w']=1/d.groupby('study').study.transform('size'); return d
def test(d,label,specs,n=2000):
    res={}
    if d.study.nunique()<5: print(f'== {label}: too few ({d.study.nunique()} studies)'); return res
    d=wt(d); u=d.study.unique(); G=[np.where(d.study.values==x)[0] for x in u]; b=np.concatenate(G)
    print(f"== {label}: {len(u)} studies, {len(d)} rows | weighted: harm {np.average(d.harm,weights=d.w):.2f} benefit {np.average(d.ben,weights=d.w):.2f} null {1-np.average(d.harm+d.ben,weights=d.w):.2f}")
    for name,pc,t in specs:
        if d[t].sum()==0 or d[t].sum()==len(d): print(f'  {name}: no variation'); continue
        p=d[pc].values.astype(float); o=ba(d,p,t); c=0
        for _ in range(n):
            q=np.empty(len(d)); q[b]=p[np.concatenate([G[j] for j in rng.permutation(len(u))])]; c+=ba(d,q,t)>=o-1e-12
        B=[]
        for _ in range(500):
            i=np.concatenate([G[j] for j in rng.integers(0,len(u),len(u))]); x=d.iloc[i]
            if 0<x[t].sum()<len(x): B.append(ba(x,x[pc].values.astype(float),t))
        a,z=(p*d.w).sum(),((1-p)*d.w).sum(); pv=(c+1)/(n+1); res[name]=(o,pv,len(u))
        print(f"  {name:22} {o:.3f} [{np.percentile(B,2.5):.2f},{np.percentile(B,97.5):.2f}] p={pv:.4f}  {t} rate if predicted {(d[t]*p*d.w).sum()/a if a else np.nan:.2f}, if not {(d[t]*(1-p)*d.w).sum()/z if z else np.nan:.2f}")
    return res
SP=[('T1a harm by "more"','p_harm','harm'),('T1b benefit by "less"','p_ben','ben'),('forecast harm','f_harm','harm'),('forecast benefit','f_ben','ben')]
fr=cd[(~cd.outcome_kind.isin(['activity_volume','spending_or_price']))&(cd.seen_before!='True')&(~cd.study_rec)]
print('FRAME: rows with a good direction',len(cd),'| after dropping volume/spending, used-before and recognised studies:',len(fr),'rows,',fr.study.nunique(),'studies | recognised studies dropped',cd[cd.study_rec].study.nunique(),'| used before',cd[cd.seen_before=='True'].study.nunique())
print('\n-- PRIMARY'); r=test(fr,'T1 all sectors',SP)
print('\n-- sensitivity'); test(fr[~fr.hintf],'without rows flagged as hinting',SP[:2],1000); test(cd[(~cd.outcome_kind.isin(['activity_volume','spending_or_price']))&(cd.seen_before!='True')],'recognised studies kept',SP[:2],1000); test(fr[fr.access=='fulltext'],'full text read',SP[:2],1000); test(fr[fr.access=='abstract'],'abstract only',SP[:2],1000)
print('\n-- T3 hard outcomes'); test(fr[fr.hardf],'hard outcomes',SP[:2],1000)
print('\n-- T4 sectors'); [test(g,'lane '+l,SP[:2],1000) for l,g in fr.groupby('lane')]
w=wt(fr)
print('\n-- by coders\' answer (study-weighted shares)')
for v,g in w.groupby(w.p_harm.map({1.:'both more',.5:'one more',0.:'neither more'})): print(f"  {v:13} rows {len(g):3} studies {g.study.nunique():3} harm {np.average(g.harm,weights=g.w):.2f} null {1-np.average(g.harm+g.ben,weights=g.w):.2f} benefit {np.average(g.ben,weights=g.w):.2f}")
for v,g in w.groupby(w.p_ben.map({1.:'both less',.5:'one less',0.:'neither less'})): print(f"  {v:13} rows {len(g):3} studies {g.study.nunique():3} harm {np.average(g.harm,weights=g.w):.2f} null {1-np.average(g.harm+g.ben,weights=g.w):.2f} benefit {np.average(g.ben,weights=g.w):.2f}")
print('\n-- T2 mechanical: move x outcome type (rows, studies, harm/null/benefit, study-weighted)')
m=w[(w.move!='unclear')&(w.typ.isin(['U','O']))].copy(); m['pred']=np.where((m.move=='coarser')==(m.typ=='U'),'harm','benefit')
for (mv,t),g in m.groupby(['move','typ']): print(f"  {mv:8} {t}: rows {len(g):3} studies {g.study.nunique():3} harm {np.average(g.harm,weights=g.w):.2f} null {1-np.average(g.harm+g.ben,weights=g.w):.2f} benefit {np.average(g.ben,weights=g.w):.2f}  (predicted {g.pred.iloc[0]})")
nn=m[m.effect_sign.isin(['harm','benefit'])]
if len(nn):
    hit=(nn.effect_sign==nn.pred)*1.; st=nn.assign(hit=hit).groupby('study').hit.mean(); B=[rng.choice(st.values,len(st)).mean() for _ in range(2000)]
    print(f"  match among non-null results: {st.mean():.2f} of {len(st)} studies ({len(nn)} rows) [{np.percentile(B,2.5):.2f},{np.percentile(B,97.5):.2f}]; rows matching {int(hit.sum())} of {len(nn)}")
    m['p_m']=(m.pred=='harm')*1.; test(m,'T2 as a predictor of harm',[('mechanical harm','p_m','harm')],1000)
print('\n-- T5 blends against pure bases (rows where coders expect harm, p_harm>0)')
for nm,g in (('new basis is a blend',w[(w.basis_new=='blend')]),('new basis is pure',w[(w.basis_new!='blend')])):
    for lab,h in (('expected harm',g[g.p_harm>0]),('expected benefit',g[g.p_ben>0]),('all',g)):
        if len(h): print(f"  {nm:22} {lab:16} rows {len(h):3} studies {h.study.nunique():3} harm {np.average(h.harm,weights=h.w):.2f} benefit {np.average(h.ben,weights=h.w):.2f}")
print('\n-- T6 safeguard stated or not (rows where coders expect harm)')
w['safe']=~w.other_changes.str.lower().str.strip().isin(['none stated','none','']) 
for sf,g in w[w.p_harm>0].groupby('safe'): print(f"  other rule changes stated={sf}: rows {len(g)} studies {g.study.nunique()} harm {np.average(g.harm,weights=g.w):.2f} benefit {np.average(g.ben,weights=g.w):.2f}")
print('\n-- CHECK activity volume by move (all studies, rows)')
v=d[d.outcome_kind=='activity_volume']; print(pd.crosstab(v.move,v.reported_direction).to_string())
a=r.get('T1a harm by "more"',(np.nan,1,0)); print('\nVERDICT T1a:', 'SUPPORTED' if a[0]>=0.60 and a[1]<0.05 and a[2]>=30 else 'NOT SUPPORTED' if (a[0]<0.55 or a[1]>=0.05) else 'SUGGESTIVE', a)
cd.to_csv(f'{D}/F2_scored.csv',index=False)
