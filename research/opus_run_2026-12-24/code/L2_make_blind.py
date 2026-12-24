"""Build blinded coder input. Usage: L2_make_blind.py DATA_DIR OUT_DIR
Coders see only a random id, setting, outcome and good direction. Studies are shuffled; rows of a study stay together."""
import pandas as pd, numpy as np, sys, json
D,O=sys.argv[1:3]; rng=np.random.default_rng(20261224)
df=pd.concat([pd.read_csv(f'{D}/L2_studies_{f}.csv',dtype=str,keep_default_na=False).assign(lane=l) for f,l in (('health','H'),('other','O'))])
df['rid']=df.lane+'_'+df.row_id; df['study']=df.lane+'_'+df.study_key
assert df.rid.is_unique
u=rng.permutation(df.study.unique()); order={s:i for i,s in enumerate(u)}
df['o']=df.study.map(order); df['r']=rng.random(len(df)); df=df.sort_values(['o','r']).reset_index(drop=True)
df['bid']=[f'r{i+1:03d}' for i in range(len(df))]
df[['bid','rid']].to_csv(f'{D}/L2_blind_key.csv',index=False)
c=np.cumsum(df.groupby('o').size()); cut=[len(df)/3,2*len(df)/3]
b=df.o.map(lambda o:int(np.searchsorted(cut,c.loc[o]-1,side='right'))+1)
for k in (1,2,3):
    d=df[b==k]; out=[]
    for (o),g in d.groupby('o',sort=True):
        for s,h in g.groupby('setting_neutral',sort=False):
            out.append('SETTING: '+s); out+= [f'  {r.bid} | outcome: {r.outcome_neutral} | good direction: {r.good_direction}' for r in h.itertuples()]; out.append('')
    open(f'{O}/batch{k}.txt','w').write('\n'.join(out)); print(k,len(d),d.bid.iloc[0],d.bid.iloc[-1],len('\n'.join(out)))
