"""Candidate frame, non-health confirmation sample. Usage: L2_confirm_frame.py OUT_CSV BATCH_DIR USED_CSV..."""
import os,urllib.request,urllib.parse,json,csv,sys,re,time,random
from concurrent.futures import ThreadPoolExecutor
Q=["teacher performance pay student outcomes causal","school voucher private school causal effect students","charter school management organization for-profit student outcomes","for-profit college acquisition students causal","school accountability incentives untested subjects","private equity acquisition firm workers safety causal","private equity rental housing tenants causal","private equity restaurants retail consumers causal","newspaper ownership acquisition local news quality causal","privatization state-owned enterprises workers service quality difference-in-differences","water utility privatization households causal","electricity distribution privatization reliability causal","prison privatization outcomes causal","outsourcing public services contract quality causal","procurement auction price competition contract performance causal","sales commission mis-selling consumers causal","financial adviser commission incentives client outcomes causal","mortgage broker lender incentives borrower outcomes causal","loan officer incentive pay default experiment","credit rating agency issuer pays competition rating quality causal","auditor fees competition audit quality causal","emissions testing or certification private inspectors leniency causal","piece rate pay quality workers field experiment","bonus incentives effort multitasking firm experiment","tax collector incentive pay experiment","police fines revenue incentive enforcement causal","bureaucrat performance pay public service experiment","employment services contracted pay for results job seekers causal","public transport tendering competition service quality causal","airline competition on-time performance safety causal","ride-hailing driver pay incentives safety causal","delivery couriers incentive accidents causal","online platform seller incentives fake reviews quality causal","food producers price premium quality adulteration experiment","agricultural contract farming price incentive quality experiment","fisheries quotas property rights outcomes causal","payment for ecosystem services deforestation experiment","carbon offset developers over-crediting causal","mining or oil firm ownership safety environment causal","insurance company claims handling incentives consumers causal","executive stock option pay product safety misconduct causal","hedge fund activism workers safety pollution causal","bank competition consumer outcomes misconduct causal","broadband competition quality prices causal","childcare for-profit providers quality causal","legal aid lawyers fixed fee payment defendants outcomes causal","journalists pay per click content quality experiment","crowdworkers incentive quality experiment"]
D=re.compile(r'difference-in-difference|differences-in-differences|diff-in-diff|random(?:ly|i[sz]ed)|lotter|instrumental|discontinuity|event[- ]study|quasi-experiment|natural experiment|synthetic control|staggered|field experiment',re.I)
H=re.compile(r'hospital|patient|physician|nursing home|medicare|medicaid|clinic|health care|healthcare|mortality|prescri|surg',re.I)
n=lambda s:re.sub(r'\W+','',(s or '').lower())
used=set()
for f in sys.argv[3:]:
    for r in csv.DictReader(open(f)): used.add(n(r.get('title') or '')); used.add(n(r.get('citation') or ''))
used.discard(''); blob=' '.join(used)
def get(q):
    c=f"{sys.argv[2]}/cache/{n(q)}.json"
    if os.path.exists(c): return q,json.load(open(c))
    u='https://api.openalex.org/works?'+urllib.parse.urlencode({'search':q,'filter':'from_publication_date:2022-01-01,cited_by_count:<40,has_abstract:true,language:en,type:article|preprint','per-page':50,'select':'id,doi,title,publication_date,cited_by_count,abstract_inverted_index,primary_location'})
    try: r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script'}),timeout=20))['results']; json.dump(r,open(c,'w')); time.sleep(.5); return q,r
    except Exception as e: print('FAILED',q,e); time.sleep(3); return q,None
R=[get(q) for q in Q]; miss=[q for q,r in R if r is None]
if miss: sys.exit(f'{len(miss)} queries missing, run again')
seen={}; per={}
for q,rs in R:
    k=0
    for r in rs:
        inv=r['abstract_inverted_index'] or {}; ab=' '.join(w for _,w in sorted((p,w) for w,v in inv.items() for p in v)); t=n(r['title'])
        if len(ab)<300 or not D.search((r['title'] or '')+' '+ab) or len(H.findall((r['title'] or '')+' '+ab))>=3 or (len(t)>25 and t in blob): continue
        if t in seen: seen[t]['queries']+=' | '+q; continue
        k+=1
        if k>12: break
        seen[t]=dict(id=r['id'],doi=r['doi'],title=r['title'],date=r['publication_date'],cites=r['cited_by_count'],venue=((r.get('primary_location') or {}).get('source') or {}).get('display_name'),queries=q,abstract=ab)
    per[q[:40]]=min(k,12)
L=list(seen.values()); random.Random(8).shuffle(L); print(per); print('candidates',len(L))
for i,x in enumerate(L): x['cand']=f'c{i+1:03d}'
w=csv.DictWriter(open(sys.argv[1],'w'),['cand','id','doi','title','date','cites','venue','queries'],extrasaction='ignore'); w.writeheader(); w.writerows(L)
for k in range(2):
    t='\n'.join(f"### {x['cand']} | {x['title']} | {x['venue']} | {x['date']} | {x['doi'] or x['id']}\n{x['abstract'][:2200]}\n" for x in L[k::2]); open(f'{sys.argv[2]}/lane{k+1}.txt','w').write(t); print(k+1,len(L[k::2]),len(t))
