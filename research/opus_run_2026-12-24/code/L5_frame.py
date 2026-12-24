"""Candidate frame for Line 5. Usage: L5_frame.py OUT_CSV BATCH_DIR"""
import os,urllib.request,urllib.parse,json,csv,sys,re,time,random
from concurrent.futures import ThreadPoolExecutor
Q=['separation of prescribing and dispensing drugs effect', 'physician dispensing ban drug expenditure prescribing', 'zero mark-up drug policy hospitals prescribing difference-in-differences', 'physician self-referral imaging ownership effect', 'physician-owned hospitals ban or ownership effect utilization', 'pharmaceutical gift ban physicians prescribing effect', 'pharmaceutical detailing restrictions academic medical centers prescribing', 'rebate or kickback prohibition medicines prescribing causal', 'financial advice commission ban effect investors', 'retail distribution review commission ban mutual fund flows', 'conflicted remuneration ban financial advisers causal', 'mortgage broker compensation rule steering effect', 'home appraisal independence code of conduct appraisal inflation', 'investor-paid versus issuer-paid credit ratings quality causal', 'credit rating agency assignment random or rotation conflict', 'analyst research investment banking separation global settlement optimism', 'auditor assignment independent third-party environmental audit experiment', 'government-assigned or randomly assigned auditors audit quality', 'non-audit services ban auditor independence effect', 'vehicle emissions inspection station incentives leniency reform', 'building or food safety inspector independent assignment effect', 'civil asset forfeiture proceeds reform police behavior', 'traffic fines revenue municipal budget share reform effect', 'judges or prosecutors fee-based compensation abolition historical effect', 'private prison per diem payment effect sentence length', 'doctor salary versus fee-for-service switch treatment intensity', 'hospital physician salary reform removal of drug revenue bonus', 'dentists fee-for-service to capitation or salary treatment effect', 'real estate agent commission dual agency sale price effect', 'insurance broker contingent commission ban effect', 'pension fund or 401(k) menu provider own funds conflict reform', 'college recruiter incentive compensation ban student outcomes', 'school teachers grading own students external marking reform', 'forensic or medical expert witness court-appointed bias effect', 'clinical trial sponsor independence outcome reporting causal', 'executive or loan officer bonus cap risk taking difference-in-differences', 'sales quota or commission removal retail bank misconduct effect', 'mandatory auditor rotation audit quality difference-in-differences', 'revolving door cooling-off regulation effect regulators', 'procurement officials conflict of interest rotation or random assignment effect']
D=re.compile(r'difference-in-difference|differences-in-differences|diff-in-diff|random(?:ly|i[sz]ed)|lotter|instrumental|discontinuity|event[- ]study|quasi-experiment|natural experiment|synthetic control|staggered|field experiment',re.I)
n=lambda s:re.sub(r'\W+','',(s or '').lower())
used=set()
for f in sys.argv[3:]:
    for r in csv.DictReader(open(f)): used.add(n(r.get('title') or '')); used.add(n(r.get('citation') or ''))
used.discard(''); blob=' '.join(used)
def get(q):
    c=f"{sys.argv[2]}/cache/{n(q)}.json"
    if os.path.exists(c): return q,json.load(open(c))
    u='https://api.openalex.org/works?'+urllib.parse.urlencode({'search':q,'filter':'from_publication_date:2000-01-01,has_abstract:true,language:en,type:article|preprint','per-page':50,'select':'id,doi,title,publication_date,cited_by_count,abstract_inverted_index,primary_location'})
    try: r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script'}),timeout=20))['results']; json.dump(r,open(c,'w')); time.sleep(.5); return q,r
    except Exception as e: print('FAILED',q,e); time.sleep(3); return q,None
R=[get(q) for q in Q]; miss=[q for q,r in R if r is None]
if miss: sys.exit(f'{len(miss)} queries missing, run again')
seen={}; per={}
for q,rs in R:
    k=0
    for r in rs:
        inv=r['abstract_inverted_index'] or {}; ab=' '.join(w for _,w in sorted((p,w) for w,v in inv.items() for p in v)); t=n(r['title'])
        if len(ab)<250 or not D.search((r['title'] or '')+' '+ab) or False: continue
        if t in seen: seen[t]['queries']+=' | '+q; continue
        k+=1
        if k>14: break
        seen[t]=dict(id=r['id'],doi=r['doi'],title=r['title'],date=r['publication_date'],cites=r['cited_by_count'],venue=((r.get('primary_location') or {}).get('source') or {}).get('display_name'),queries=q,abstract=ab)
    per[q[:40]]=min(k,14)
L=list(seen.values()); random.Random(19).shuffle(L); print(per); print('candidates',len(L))
for i,x in enumerate(L): x['cand']=f'r{i+1:03d}'
w=csv.DictWriter(open(sys.argv[1],'w'),['cand','id','doi','title','date','cites','venue','queries'],extrasaction='ignore'); w.writeheader(); w.writerows(L)
for k in range(2):
    t='\n'.join(f"### {x['cand']} | {x['title']} | {x['venue']} | {x['date']} | {x['doi'] or x['id']}\n{x['abstract'][:2200]}\n" for x in L[k::2]); open(f'{sys.argv[2]}/lane{k+1}.txt','w').write(t); print(k+1,len(L[k::2]),len(t))
