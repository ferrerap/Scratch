"""F1b: build the human-check kit. Usage: F1b_kit_make.py F1_ROWS.csv BLIND_HOLDOUT.txt BLIND_CONFIRM.txt OUT_DIR
Sample fixed by seed 20261225, per 11_F1_CROSS_MODEL_RECODE_PLAN.md. Written before the second model's codes existed."""
import pandas as pd,numpy as np,sys,re,csv
ROWS,BH,BC,OUT=sys.argv[1:5]; rng=np.random.default_rng(20261225)
txt={}
for f in (BH,BC):
    setting=None; rev=False
    for line in open(f):
        line=line.rstrip('\n')
        if line.startswith('SETTING:'): setting=line[8:].strip(); rev=False
        elif 'CODE FOR THE REVERSE CHANGE' in line: rev=True
        else:
            m=re.match(r'\s*([xy]\d{3}) \| outcome: (.*) \| good direction: (\w+)',line)
            if m: txt[m.group(1)]=(setting,rev,m.group(2),m.group(3))
d=pd.read_csv(ROWS,keep_default_na=False); d=d[d.is_cost!='yes'].copy()
d['study_rec_opus']=d.groupby(['sample','study']).recog_opus.transform('max'); f=d[~d.study_rec_opus.astype(bool)].copy()
has_new='neg_new_A' in f.columns
f['opus']=f.neg_opus_A+f.neg_opus_B; f['new']=(f.neg_new_A+f.neg_new_B) if has_new else np.nan; f['stratum']=f.opus.map({2.:'both yes',0.:'both no',1.:'split'})
def draw(g,n):
    g=g.sample(frac=1,random_state=int(rng.integers(1e9))); out=[]; per={}
    for r in g.itertuples():
        k=(r.sample,r.study)
        if per.get(k,0)<2: out.append(r.bid); per[k]=per.get(k,0)+1
        if len(out)==n: break
    return out
main=[]
for s,n in (('both yes',25),('both no',25),('split',10)): main+=draw(f[f.stratum==s],n)
dis=f[(((f.opus==2)&(f.new==0))|((f.opus==0)&(f.new==2)))&(~f.bid.isin(main))]; extra=list(dis.sample(n=min(20,len(dis)),random_state=7).bid) if len(dis) else []
items=[(b,'main') for b in main]+[(b,'extra') for b in extra]; order=rng.permutation(len(items)); items=[items[i] for i in order]
f=f.set_index('bid'); key=[]; sheet=[]
for i,(b,blk) in enumerate(items,1):
    st,rev,oc,gd=txt[b]; r=f.loc[b]
    note='Answer as if the change went the other way round, so that the incentive became stronger.' if rev else ''
    sheet.append([i,st,note,oc,gd,'',''])
    key.append([i,b,r['sample'],r['study'],blk,r['stratum'],int(r.neg_opus_A),int(r.neg_opus_B),(int(r.neg_new_A) if has_new else ('' if 'second_A' not in f.columns or str(r.second_A).strip() in ('','nan') else int(float(r.second_A)))),(int(r.neg_new_B) if has_new else ''),int(r.harm)])
for k in (1,2):
    w=csv.writer(open(f'{OUT}/human_check_sheet_rater{k}.csv','w',newline='')); w.writerow(['item','setting','note','outcome','better_direction','your_answer_yes_no_unsure','comment_optional']); w.writerows(sheet)
w=csv.writer(open(f'{OUT}/human_check_KEY_do_not_open_until_done.csv','w',newline='')); w.writerow(['item','bid','sample','study','block','stratum','opus_A_yes','opus_B_yes','second_model_A_yes','second_model_B_yes','study_found_harm']); w.writerows(key)
print('main',len(main),{s:sum(1 for b in main if f.loc[b,'stratum']==s) for s in ('both yes','both no','split')},'extra',len(extra),'clear cross-model disagreements available',len(dis)+0,'studies',f.loc[[b for b,_ in items]].groupby(['sample','study']).ngroups)
