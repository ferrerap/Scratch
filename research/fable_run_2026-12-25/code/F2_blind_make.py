"""F2: merge the two collectors' files, flag studies this project already used, and write the blind file for coders.
Usage: F2_blind_make.py LANE_H.csv LANE_N.csv ALREADY_USED.txt OUT_DIR   Written before collection finished."""
import pandas as pd,numpy as np,sys,re
H,N,U,OUT=sys.argv[1:5]; rng=np.random.default_rng(20261225)
d=pd.concat([pd.read_csv(f,dtype=str,keep_default_na=False).assign(lane=l) for f,l in ((H,'health'),(N,'other'))],ignore_index=True)
norm=lambda t:re.sub(r'[^a-z0-9]+',' ',t.lower()).strip()
used=open(U,errors='ignore').read().lower(); usedn=norm(used)
def seen(r):
    doi=r.doi_or_url.lower().replace('https://doi.org/','').strip()
    if doi and len(doi)>8 and doi in used: return True
    m=re.search(r'\(\d{4}[a-z]?\)\.?\s*(.+)',r.citation); t=norm(m.group(1) if m else r.citation)[:60]
    return len(t)>25 and t in usedn
d['seen_before']=[seen(r) for r in d.itertuples()]
# one study may be found by both collectors: keep the first
d['doi_key']=d.doi_or_url.str.lower().str.replace('https://doi.org/','',regex=False).str.strip(); first=d.groupby('doi_key').lane.transform('first'); d['dup_other_lane']=(d.doi_key!='')&(d.lane!=first)
d=d[~d.dup_other_lane].reset_index(drop=True)
studies=list(d.study_key.unique()); rng.shuffle(studies); lines=[]; key=[]; i=0
for s in studies:
    g=d[(d.study_key==s)&(d.good_direction.isin(['up','down']))]
    if not len(g): continue
    lines.append('SETTING: '+g.setting_neutral.iloc[0].replace('\n',' '))
    for r in g.itertuples():
        i+=1; b=f'z{i:03d}'; key.append((b,r.row_id)); lines.append(f'  {b} | outcome: {r.outcome_neutral} | good direction: {r.good_direction}')
    lines.append('')
open(f'{OUT}/F2_blind.txt','w').write('\n'.join(lines)); pd.DataFrame(key,columns=['bid','row_id']).to_csv(f'{OUT}/F2_key.csv',index=False); d.to_csv(f'{OUT}/F2_rows.csv',index=False)
print('studies',d.study_key.nunique(),'rows',len(d),'coded rows',i,'seen before (studies)',d[d.seen_before].study_key.nunique(),'by lane',d.groupby('lane').study_key.nunique().to_dict())
