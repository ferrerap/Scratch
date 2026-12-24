"""Candidate frame for Line 4. Usage: L4_frame.py OUT_CSV BATCH_DIR"""
import urllib.request,urllib.parse,json,csv,sys,re,time,random
from concurrent.futures import ThreadPoolExecutor
Q=["public reporting quality provider randomized or quasi-experimental","disclosure of quality information report cards causal effect provider quality","restaurant hygiene grade cards disclosure effect","nursing home star rating public reporting effect on quality","school report cards disclosure test scores private schools experiment","audit and feedback physicians randomized trial quality","peer comparison feedback providers prescribing randomized","random audits corruption procurement effect","inspections with penalties compliance randomized field experiment firms","environmental inspection enforcement randomized plants pollution","third-party auditor independence who pays random assignment experiment","auditor rotation or independent assignment conflict of interest effect","minimum staffing regulation nursing homes effect quality difference-in-differences","tort liability reform effect quality of care difference-in-differences","malpractice liability physicians patient safety causal effect","payment tied to quality added to volume incentive experiment","multitasking incentive quality bonus monitoring workers field experiment","monitoring versus incentives teacher absence randomized","community monitoring health providers randomized experiment","fiduciary duty financial advisers effect of regulation causal","ban on commissions financial advice effect causal","disclosure of conflict of interest effect on advice experiment","occupational licensing effect on service quality causal","clawback executive compensation misreporting causal effect","nonprofit conversion or mission-driven providers quality causal","employee ownership or board representation effect workers causal","increase competition or user choice quality providers fixed prices causal","consumer complaints or ratings platform seller quality effect causal","removing sales targets or piece rates effect quality safety","blacklist or debarment contractors past performance procurement experiment","performance bonds warranties contractor quality causal","whistleblower rewards fraud deterrence causal effect"]
D=re.compile(r'difference-in-difference|differences-in-differences|diff-in-diff|random(?:ly|i[sz]ed)|lotter|instrumental variable|discontinuity|event[- ]study|quasi-experiment|natural experiment|synthetic control|staggered|field experiment',re.I)
def get(q):
    u='https://api.openalex.org/works?'+urllib.parse.urlencode({'search':q,'filter':'from_publication_date:1995-01-01,has_abstract:true,language:en,type:article|preprint','per-page':50,'select':'id,doi,title,publication_date,cited_by_count,abstract_inverted_index,primary_location'})
    for t in range(4):
        try: return q,json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script'}),timeout=20))['results']
        except Exception as e: err=e; time.sleep(2*(t+1))
    print('FAILED',q,err); return q,[]
with ThreadPoolExecutor(5) as ex: R=list(ex.map(get,Q))
seen={}; per={}
for q,rs in R:
    n=0
    for r in rs:
        inv=r['abstract_inverted_index'] or {}; ab=' '.join(k for _,k in sorted((p,k) for k,v in inv.items() for p in v)); t=re.sub(r'\W+','',(r['title'] or '').lower())
        if len(ab)<300 or not D.search((r['title'] or '')+' '+ab): continue
        n+=1
        if n>25: break
        if t in seen: seen[t]['queries']+=' | '+q; continue
        seen[t]=dict(id=r['id'],doi=r['doi'],title=r['title'],date=r['publication_date'],cites=r['cited_by_count'],venue=((r.get('primary_location') or {}).get('source') or {}).get('display_name'),queries=q,abstract=ab)
    per[q]=n
L=list(seen.values()); random.Random(6).shuffle(L); print(per); print('candidates',len(L))
for i,x in enumerate(L): x['cand']=f's{i+1:03d}'
w=csv.DictWriter(open(sys.argv[1],'w'),['cand','id','doi','title','date','cites','venue','queries'],extrasaction='ignore'); w.writeheader(); w.writerows(L)
for k in range(3):
    t='\n'.join(f"### {x['cand']} | {x['title']} | {x['venue']} | {x['date']} | {x['doi'] or x['id']}\n{x['abstract'][:2200]}\n" for x in L[k::3]); open(f'{sys.argv[2]}/lane{k+1}.txt','w').write(t); print(k+1,len(L[k::3]),len(t))
