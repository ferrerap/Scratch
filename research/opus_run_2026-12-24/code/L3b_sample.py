"""Stratified sample of dollar amounts, one per section. Usage: L3b_sample.py USC_JSON_DIR OUT_DIR DATA_DIR"""
import json,glob,random,re,sys,csv
I,O,D=sys.argv[1:4]; R=random.Random(20261224)
APP=re.compile(r'appropriated|appropriation|authorized to be|there (?:is|are) (?:hereby )?authorized|not to exceed .{0,60}fiscal year|for (?:each of )?(?:the )?fiscal years? ',re.I)
IDX=re.compile(r'consumer price index|cost[- ]of[- ]living|inflation|price index|price deflator|wage index',re.I)
P={'tax':[], 'other':[]}; tot=0
for f in sorted(glob.glob(I+'/t*.json')):
    for s in json.load(open(f)):
        tot+=1; ok=[]
        if re.search('appropriation|authorization of fund|funding$',s['heading'],re.I): continue
        for a,p in s['amounts']:
            b=s['body']; l=max(b.rfind('. ',0,p),b.rfind('; ',0,p),p-1200); r=b.find('. ',p+len(a)); r=min(r if r>0 else len(b),p+500)
            if not APP.search(b[l:r]): ok.append((a,p))
        if ok: P['tax' if s['title']=='26' else 'other'].append((s,ok))
print('sections with amounts',tot,'after dropping appropriations',{k:len(v) for k,v in P.items()})
S=[(k,x) for k,n in (('tax',120),('other',240)) for x in R.sample(P[k],n)]; R.shuffle(S)
rows=[]; pk=[]
for i,(k,(s,ok)) in enumerate(S):
    a,p=R.choice(ok); b=s['body']; am=s['amend']; num=re.sub(r'\s','',a)
    idx=[b[max(0,m.start()-250):m.end()+250] for m in IDX.finditer(b) if abs(m.start()-p)>700][:3]
    hits=[am[max(0,m.start()-220):m.end()+160] for m in re.finditer(re.escape(a),am)][:5]
    ident=f'd{i+1:03d}'
    pk.append(f"### {ident} | {s['sec']} | {s['heading']}\nAMOUNT: {a}\nSECTION ENACTED: {s['first']}  LAST AMENDED: {s['last']}\nTEXT: ...{b[max(0,p-750):p]}[[{b[p:p+len(a)]}]]{b[p+len(a):p+450]}...\nINFLATION WORDING ELSEWHERE IN SECTION: {' || '.join(idx) or 'none found'}\nAMENDMENT NOTES THAT MENTION THE AMOUNT: {' || '.join(hits) or 'none'}\nOTHER AMENDMENT NOTES (start): {am[:600]}\n")
    rows.append(dict(id=ident,stratum=k,sec=s['sec'],heading=s['heading'],amount=a,first=s['first'],last=s['last'],sec_index_word=s['has_index']))
w=csv.DictWriter(open(f'{D}/L3b_sample.csv','w'),rows[0].keys()); w.writeheader(); w.writerows(rows)
json.dump({k:len(v) for k,v in P.items()},open(f'{D}/L3b_population.json','w'))
for j in range(3): open(f'{O}/drift_batch{j+1}.txt','w').write('\n'.join(pk[j*120:(j+1)*120])); print(j+1,len('\n'.join(pk[j*120:(j+1)*120])))
ov=sorted(R.sample(range(360),120)); open(f'{O}/drift_batch4_overlap.txt','w').write('\n'.join(pk[i] for i in ov))
