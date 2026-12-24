"""Line 2 test, following 02_L2_ANALYSIS_PLAN.md. Usage: L2_contractibility_test.py DATA_DIR"""
import pandas as pd, numpy as np, sys, json
D=sys.argv[1]; rng=np.random.default_rng(7); B=4000
rd=lambda f:pd.read_csv(f'{D}/{f}.csv',dtype=str,keep_default_na=False)
H,O=rd('L2_studies_health').assign(lane='H'),rd('L2_studies_other').assign(lane='O')
H['sign_raw']=H.effect_sign; O['sign_raw']=O.effect_sign
m=H.study_key.str.startswith('Minchin'); H.loc[m,'effect_sign']=H.loc[m,'effect_sign'].map({'harm':'benefit','benefit':'harm','null':'null'})
O['effect_sign']=O.notes.str.extract(r'SIGN_IF_INCENTIVE_STRENGTHENED=(\w+)')[0].values
H['cost']=H.notes.str.startswith('COST/VOLUME')
O['cost']=O.row_id.isin(['L2-010','L2-022','L2-025','L2-038','L2-041','L2-042','L2-053','L2-054','L2-058','L2-094','L2-047'])
H['strong']=H.design.str.contains(r'RCT|random|regression discontinuity',case=False)&~H.design.str.contains('meta',case=False)
O['strong']=O.notes.str.contains('ID=strong')
O=O[~O.study_key.str.startswith('Knutsson-Tyrefors')]
df=pd.concat([H,O],ignore_index=True); df['rid']=df.lane+'_'+df.row_id
def coarse(r):
    s=r.sector.lower(); f=lambda *k:any(x in s for x in k)
    if r.lane=='H':
        if f('nursing','home health','home care','hospice','elderly'): return 'long-term care'
        if f('primary','district health','school health','village','dental','maternity'): return 'primary care'
        if f('ambulance'): return 'ambulances'
        return 'hospitals and specialists'
    if f('employment','job training'): return 'job placement'
    if f('prison','correction','polic','bail'): return 'justice'
    if f('higher education'): return 'higher education'
    if f('teacher','school vouchers','charter','primary schools'): return 'schools'
    if f('lending','fund','insurance sales','rating','appraisal'): return 'finance'
    if f('audit','inspection','testing'): return 'certification'
    if f('water','refuse','waste','cleaning','bus','transport','road','meals','food distribution','outsourced','tax'): return 'public services'
    return 'private firms'
df['csector']=df.apply(coarse,axis=1)
df=df[df.effect_sign.isin(['benefit','harm','null'])].reset_index(drop=True)
key=pd.read_csv(f'{D}/L2_blind_key.csv').set_index('bid').rid
def codes(k):
    c=pd.concat([pd.read_csv(f'{D}/L2_codes_{k}_{i}.csv',dtype=str,keep_default_na=False) for i in (1,2,3)]); c['rid']=c.bid.map(key); assert c.rid.is_unique and len(c)==len(key); return c.set_index('rid')
C={k:codes(k) for k in ('A','B')}
def rules(c):
    pay=c.payer!='user'; ne=c.enforced=='no'; uj=c.user_judge!='yes'; g=c.gain_from_neglect=='yes'
    a=pay&ne&uj; return pd.DataFrame({'A':a,'Bn':a&g,'C':ne,'F':c.forecast=='harm'}).astype(float)
RA={k:rules(v) for k,v in C.items()}
R=(RA['A'].reindex(df.rid)+RA['B'].reindex(df.rid))/2; R.index=df.index
df[['rA','rB','rC','fc']]=R.values
df['recog']=[(C['A'].recognised.get(r)=='yes') or (C['B'].recognised.get(r)=='yes') for r in df.rid]
assert df.rA.notna().all(); df['harm']=(df.effect_sign=='harm').astype(float); df['study']=df.lane+'_'+df.study_key
# agreement
ag={}
i=C['A'].index.intersection(C['B'].index)
for q in ('payer','enforced','measured','user_judge','gain_from_neglect','forecast'):
    x,y=C['A'].loc[i,q],C['B'].loc[i,q]; po=(x==y).mean(); pe=sum((x==v).mean()*(y==v).mean() for v in set(x)|set(y)); ag[q]=(round(po,3),round((po-pe)/(1-pe),3) if pe<1 else None)
print('coder agreement (raw, kappa):',ag)
def ba(h,p,w):
    s=(w*h*p).sum()/(w*h).sum(); t=(w*(1-h)*(1-p)).sum()/(w*(1-h)).sum(); return (s+t)/2,s,t
def wt(d): return 1/d.groupby('study').study.transform('size')
def maj(d,key,w):
    """leave-own-study-out harm-majority by key"""
    out=[]
    for st,k in zip(d.study,d[key]):
        m=(d.study!=st)&(d[key]==k); m0=(d.study!=st)
        q=np.average(d.harm[m],weights=w[m]) if m.any() else np.average(d.harm[m0],weights=w[m0]); out.append(float(q>.5))
    return np.array(out)
def rate(d,p,key,w):
    """threshold at overall harm rate rather than .5: gives rivals their best chance"""
    base=np.average(d.harm,weights=w); out=[]
    for st,k in zip(d.study,d[key]):
        m=(d.study!=st)&(d[key]==k); q=np.average(d.harm[m],weights=w[m]) if m.any() else base; out.append(float(q>base))
    return np.array(out)
def perm(d,p,w,obs):
    """shuffle prediction blocks across studies of any size: rotate the concatenated study blocks"""
    st=d.study.values; u=pd.unique(st); idx={s:np.where(st==s)[0] for s in u}; c=0; n=2000
    for _ in range(n):
        o=rng.permutation(u); q=np.concatenate([p[idx[s]] for s in o]); tgt=np.concatenate([idx[s] for s in u]); pp=np.empty(len(p)); pp[tgt]=q
        c+=ba(d.harm.values,pp,w)[0]>=obs-1e-12
    return (c+1)/(n+1)
def score(d,tag):
    d=d.reset_index(drop=True); w=wt(d).values; u=d.study.unique(); res=[]
    P={'Rule A (primary)':d.rA.values,'Rule B':d.rB.values,'Rule C':d.rC.values,'Coder forecast':d.fc.values,'Sector (majority)':maj(d,'sector',w),'Sector (above-average harm)':rate(d,None,'sector',w),'Coarse sector (majority)':maj(d,'csector',w),'Coarse sector (above-average harm)':rate(d,None,'csector',w),'Treatment type (majority)':maj(d,'treatment_type',w),'Treatment type (above-average harm)':rate(d,None,'treatment_type',w)}
    for k,p in P.items():
        b,s,t=ba(d.harm.values,p,w); bs=[]
        G=[np.where(d.study.values==s_)[0] for s_ in u]
        for _ in range(B//4):
            ii=np.concatenate([G[j] for j in rng.integers(0,len(u),len(u))]); 
            try: bs.append(ba(d.harm.values[ii],p[ii],w[ii])[0])
            except ZeroDivisionError: pass
        lo,hi=np.nanpercentile(bs,[2.5,97.5]); hp=np.average(d.harm,weights=w*p) if (w*p).sum()>0 else np.nan; hn=np.average(d.harm,weights=w*(1-p)) if (w*(1-p)).sum()>0 else np.nan
        res.append(dict(sample=tag,predictor=k,studies=len(u),rows=len(d),bal_acc=b,lo=lo,hi=hi,sens=s,spec=t,harm_rate_pred_harm=hp,harm_rate_pred_not=hn,perm_p=perm(d,p,w,b) if k.startswith(('Rule','Coder')) else np.nan))
    return res
def within(d,col='rA'):
    v={'harm':-1,'null':0,'benefit':1}; d=d.assign(val=d.effect_sign.map(v)); W=L=T=0; ks=[]
    for s,g in d.groupby('study'):
        hi,lo=g[g[col]>.5],g[g[col]<.5]
        if len(hi) and len(lo):
            a,b=hi.val.mean(),lo.val.mean(); W+=a<b; L+=a>b; T+=a==b; ks.append((s,round(a,2),round(b,2)))
    from math import comb
    n=W+L; p=sum(comb(n,j) for j in range(W,n+1))/2**n if n else np.nan
    return dict(pairs=W+L+T,rule_right=W,rule_wrong=L,ties=T,sign_test_p_one_sided=p),ks
if __name__=='__main__':
    full=df; df=full[~full.cost].reset_index(drop=True); ALL=[(full,'all rows incl. cost'),(df,'MAIN')]
    subs={'full text or secondary':df[df.access!='abstract'],'no meta-analyses':df[~df.design.str.contains('meta',case=False)],'strong designs':df[df.strong],'not recognised by either coder':df[~df.recog],'health':df[df.lane=='H'],'other sectors':df[df.lane=='O'],'coders agree on rule A':df[df.rA!=.5]}
    subs.update({f'treatment={t}':g for t,g in df.groupby('treatment_type') if g.harm.nunique()==2 and g.study.nunique()>=10})
    out=[]
    for d,t in ALL+[(v,k) for k,v in subs.items()]: out+=score(d,t)
    r=pd.DataFrame(out); r.to_csv(f'{D}/L2_test_results.csv',index=False,float_format='%.4f')
    pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
    print(r[r['sample'].isin(['MAIN','all rows incl. cost'])].round(3).to_string())
    print(r[~r['sample'].isin(['MAIN','all rows incl. cost'])&r.predictor.isin(['Rule A (primary)','Rule B','Rule C','Coder forecast'])].round(3).to_string())
    lo=[]
    for s in df.csector.unique():
        d=df[df.csector!=s].reset_index(drop=True); lo.append((s,round(ba(d.harm.values,d.rA.values,wt(d).values)[0],3)))
    print('leave-one-coarse-sector-out Rule A:',sorted(lo,key=lambda x:x[1]))
    for t,d in [('MAIN',df),('strong',df[df.strong]),('all',full)]:
        for c in ('rA','rB','rC','fc'): print('within-study',t,c,within(d,c)[0])
    full.to_csv(f'{D}/L2_merged_scored.csv',index=False)
