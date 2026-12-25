"""F2 checks that were NOT in the plan. Written after the planned output (data/F2_output.txt) had been seen.
Treat as description only. Usage: F2_unplanned.py DIR  (DIR holds F2_scored.csv written by F2_test.py)"""
import pandas as pd,numpy as np,sys
D=sys.argv[1]; rng=np.random.default_rng(1227)
cd=pd.read_csv(f'{D}/F2_scored.csv',keep_default_na=False,low_memory=False)
for c in ('harm','ben','p_harm','p_ben'): cd[c]=cd[c].astype(float)
for c in ('rec','study_rec','hardf','hintf'): cd[c]=cd[c].astype(str).eq('True')
q=cd[(~cd.outcome_kind.isin(['activity_volume','spending_or_price']))].copy()
def wt(d):
    d=d.reset_index(drop=True); d['w']=1/d.groupby('study').study.transform('size'); return d
def ba(d,p,t):
    w,H=d.w.values,d[t].values; return ((w*H*p).sum()/(w*H).sum()+(w*(1-H)*(1-p)).sum()/(w*(1-H)).sum())/2
def test(d,label,pc,t,n=2000):
    d=wt(d); u=d.study.unique(); G=[np.where(d.study.values==x)[0] for x in u]; b=np.concatenate(G); p=d[pc].values; o=ba(d,p,t); c=0
    for _ in range(n):
        z=np.empty(len(d)); z[b]=p[np.concatenate([G[j] for j in rng.permutation(len(u))])]; c+=ba(d,z,t)>=o-1e-12
    a,zz=(p*d.w).sum(),((1-p)*d.w).sum()
    print(f"  {label:58} {len(u):3} studies {len(d):3} rows  score {o:.3f} p={(c+1)/(n+1):.4f}  {t} if predicted {(d[t]*p*d.w).sum()/a:.2f}, if not {(d[t]*(1-p)*d.w).sum()/zz:.2f}")
print('A. Recognition: studies in the frame before the recognition filter',q.study.nunique())
ra=q.groupby('study').recognised_A.apply(lambda s:(s=='yes').any()); rb=q.groupby('study').recognised_B.apply(lambda s:(s=='yes').any())
print('   flagged by coder A only',int((ra&~rb).sum()),'| coder B only',int((rb&~ra).sum()),'| both',int((ra&rb).sum()),'| neither',int((~ra&~rb).sum()))
print('B. Primary test under other recognition rules')
fr=q[~q.study_rec]; test(fr,'planned frame (study dropped if either coder flags a row)','p_harm','harm')
both=q.groupby('study').apply(lambda g:((g.recognised_A=='yes')&(g.recognised_B=='yes')).any(),include_groups=False); test(q[~q.study.map(both)],'study dropped only if both coders flag the same row','p_harm','harm')
test(q[~q.rec],'row-level exclusion','p_harm','harm')
print('C. By sector')
for ln in ('health','other'):
    for lab,d in (('planned frame',fr[fr.lane==ln]),('recognised kept',q[q.lane==ln])):
        test(d,f'{ln}, {lab}: harm by "more"','p_harm','harm'); test(d,f'{ln}, {lab}: benefit by "less"','p_ben','ben')
print('D. Hard and other outcomes, recognised studies kept')
test(q[q.hardf],'hard outcomes: harm by "more"','p_harm','harm'); test(q[~q.hardf],'other outcomes: harm by "more"','p_harm','harm')
test(fr[~fr.hardf],'other outcomes, planned frame: harm by "more"','p_harm','harm')
print('E. Other rule changes stated or not, outcomes where a coder expects harm (planned frame, then recognised kept)')
for lab,d in (('planned frame',fr),('recognised kept',q)):
    w=wt(d[d.p_harm>0].copy()); w['safe']=~w.other_changes.astype(str).str.lower().str.strip().isin(['none stated','none',''])
    st=w.groupby('study').agg(h=('harm','mean'),s=('safe','max')); o=st[st.s].h.mean()-st[~st.s].h.mean(); x=st.h.values; s=st.s.values; c=0
    for _ in range(4000):
        z=rng.permutation(s); c+=abs(x[z].mean()-x[~z].mean())>=abs(o)-1e-12
    print(f"  {lab:16} studies with other changes {int(s.sum()):3} harm {st[st.s].h.mean():.2f} | without {int((~s).sum()):3} harm {st[~st.s].h.mean():.2f} | difference {o:+.2f} two-sided p={(c+1)/4001:.3f}")
    for ln in ('health','other'):
        g=w[w.lane==ln].groupby('study').agg(h=('harm','mean'),s=('safe','max')); print(f"     {ln:7} with {int(g.s.sum()):3} harm {g[g.s].h.mean():.2f} | without {int((~g.s).sum()):3} harm {g[~g.s].h.mean():.2f}")
print('F. Outcomes hurt by doing too little (type U, both coders), pay moved to a coarser unit')
for lab,d in (('planned frame',fr),('recognised kept',q)):
    for ln in ('health','other','all'):
        g=wt(d[(d.typ=='U')&(d.move=='coarser')&((d.lane==ln)|(ln=='all'))].copy())
        if len(g): print(f"  {lab:16} {ln:7} {g.study.nunique():3} studies {len(g):3} rows  harm {np.average(g.harm,weights=g.w):.2f} null {1-np.average(g.harm+g.ben,weights=g.w):.2f} benefit {np.average(g.ben,weights=g.w):.2f}")
print('G. Leave one study out, planned frame: range of the primary score')
w=wt(fr.copy()); sc=[]
for s in w.study.unique():
    g=wt(fr[fr.study!=s].copy()); sc.append(ba(g,g.p_harm.values,'harm'))
print(f"  lowest {min(sc):.3f} highest {max(sc):.3f}; below 0.60 in {sum(x<0.60 for x in sc)} of {len(sc)} cases")
print('H. Primary test with a stricter permutation: whole studies swap predictions only with studies that have the same number of outcomes')
def strat(d,pc,t,n=5000):
    d=wt(d); o=ba(d,d[pc].values,t); sz=d.groupby('study').study.transform('size').values; st=d.study.values; p=d[pc].values.copy(); c=0
    groups={}
    for k in np.unique(sz):
        us=pd.unique(st[sz==k]); groups[k]=[np.where(st==u)[0] for u in us]
    for _ in range(n):
        z=p.copy()
        for k,G in groups.items():
            perm=rng.permutation(len(G))
            for a,b in zip(G,[G[j] for j in perm]): z[a]=p[b]
        c+=ba(d,z,t)>=o-1e-12
    return o,(c+1)/(n+1),{int(k):len(G) for k,G in groups.items()}
for lab,pc,t in (('harm by "more"','p_harm','harm'),('benefit by "less"','p_ben','ben')):
    o,pv,g=strat(fr,pc,t); print(f"  planned frame, {lab}: score {o:.3f} p={pv:.4f}  (studies by number of outcomes {g})")
o,pv,g=strat(fr[fr.lane=='other'],'p_harm','harm'); print(f"  other sectors, harm by \"more\": score {o:.3f} p={pv:.4f}")
o,pv,g=strat(fr[fr.lane=='health'],'p_harm','harm'); print(f"  health care, harm by \"more\": score {o:.3f} p={pv:.4f}")
print('I. Exploratory: by strength of study design (keyword rule on the recorded design; recognised studies kept to have enough cases)')
import re
def cls(t):
    t=str(t).lower()
    if re.search(r'no control|no outside comparison|no comparison|single-group|no separate comparison',t): return 'no comparison group'
    if re.search(r'random|difference-in-differences|control|comparison|match|propensity|instrument|discontinuity|natural experiment|pilot versus|quasi-experiment|lottery',t): return 'comparison group or randomised'
    if re.search(r'before-and-after|before-after|interrupted time series|time series',t): return 'no comparison group'
    return 'panel or regression'
q['dcls']=q.design.map(cls)
print('   studies by class and sector:',q.drop_duplicates('study').groupby(['lane','dcls']).size().to_dict())
for ln in ('health','other'):
    for k in ('comparison group or randomised','no comparison group','panel or regression'):
        d=q[(q.lane==ln)&(q.dcls==k)]
        if d.study.nunique()>=8 and 0<d.harm.sum()<len(d): test(d,f'{ln}, {k}: harm by "more"','p_harm','harm',1000)
        else: print(f'  {ln}, {k}: too few ({d.study.nunique()} studies)')
print('J. Checks suggested by the hostile review (after the fact)')
kk=pd.read_csv(f'{D}/F2_key.csv',dtype=str); 
eff=['z012','z103','z104','z140']
test(fr[~fr.bid.isin(eff)],'main test without 4 company-efficiency outcomes','p_harm','harm')
test(fr[(fr.lane=='other')&(~fr.bid.isin(eff))],'other sectors without them: harm by "more"','p_harm','harm')
test(fr[(fr.lane=='other')&(~fr.bid.isin(eff))],'other sectors without them: benefit by "less"','p_ben','ben')
test(fr[(fr.lane=='health')&(~fr.hintf)],'health care without hinting rows: benefit by "less"','p_ben','ben')
for x in 'AB':
    f2=fr.copy(); f2['pa']=(f2[f'neglect_change_{x}']=='more')*1.; test(f2,f'main test with coder {x} alone','pa','harm')
w=wt(fr[fr.lane=='other'].copy()); g=w[w.p_harm==1]
print(f"  other sectors, both coders 'more': {len(g)} outcomes, {g.study.nunique()} studies, worse {np.average(g.harm,weights=g.w):.2f} better {np.average(g.ben,weights=g.w):.2f}")
print('   the 4 outcomes:'); 
for r in fr[fr.bid.isin(eff)].itertuples(): print('    ',r.bid,r.lane,r.outcome_kind,'|',str(r.outcome_neutral)[:70],'|',r.effect_sign,'| coders',r.neglect_change_A,r.neglect_change_B)
print('   other outcomes in the frame about the provider\'s own cost, efficiency, productivity or profit (keyword search):')
m=fr[fr.outcome_neutral.astype(str).str.lower().str.contains('efficien|productiv|profit|cost')&~fr.bid.isin(eff)]
for r in m.itertuples(): print('    ',r.bid,r.lane,r.outcome_kind,'|',str(r.outcome_neutral)[:70],'|',r.effect_sign,'| coders',r.neglect_change_A,r.neglect_change_B)
print('K. Outcome type as a rival explanation: within outcomes hurt by doing too little (type U, both coders), planned frame')
u=fr[fr.typ=='U']; print('   type U outcomes',len(u),'| coders both "more"',int((u.p_harm==1).sum()),'| neither',int((u.p_harm==0).sum()))
print('   answers by outcome type (rows): '+str(pd.crosstab(fr.typ,fr.p_harm.map({1.:'both more',.5:'one more',0.:'neither'})).to_dict()))
print('L. The coders\' answer and the mechanical rule on the same outcomes (those where the mechanical rule applies)')
m=fr[(fr.move!='unclear')&(fr.typ.isin(['U','O']))].copy(); m['p_m']=((m.move=='coarser')==(m.typ=='U'))*1.
test(m,'mechanical rule: harm','p_m','harm'); test(m,'coders\' answer "more": harm','p_harm','harm')
print('M. Other sectors only: the same variations as for the main test (harm by "more")')
ot=fr[fr.lane=='other']
test(ot[~ot.hintf],'without hinting rows','p_harm','harm')
test(q[(q.lane=='other')&(~q.rec)],'row-level recognition exclusion','p_harm','harm')
for x in 'AB':
    f2=ot.copy(); f2['pa']=(f2[f'neglect_change_{x}']=='more')*1.; test(f2,f'coder {x} alone','pa','harm')
sc=[]
for s in ot.study.unique():
    g=wt(ot[ot.study!=s].copy()); sc.append(ba(g,g.p_harm.values,'harm'))
print(f"  leave one study out: lowest {min(sc):.3f} highest {max(sc):.3f}")
print('   hinting rows in the planned frame by sector:',fr[fr.hintf].lane.value_counts().to_dict())
