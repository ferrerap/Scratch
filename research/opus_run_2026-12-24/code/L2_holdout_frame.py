"""Build the holdout candidate frame from OpenAlex. Usage: L2_holdout_frame.py OUT_CSV FIRST_SET_CSV..."""
import urllib.request,urllib.parse,json,csv,sys,re,time
from concurrent.futures import ThreadPoolExecutor
Q=["pay-for-performance difference-in-differences quality unintended","performance-based financing health facilities impact evaluation","private equity acquisition quality outcomes difference-in-differences","hospital acquisition private equity patients outcomes","nursing home ownership change staffing quality difference-in-differences","privatization effect on service quality causal evidence","outsourcing public services quality difference-in-differences","contracting out prisons private causal","value-based purchasing penalty hospital outcomes difference-in-differences","bundled payment reform effects spillover quality","teacher performance pay randomized student learning","school voucher lottery achievement private schools","for-profit college outcomes causal","fee-for-service capitation physician payment reform randomized","Medicare Advantage plan incentives patient outcomes quasi-experimental","incentive pay workers quality multitasking field experiment","sales commission misselling financial advice causal","inspection auditor conflict of interest who pays experiment","competition hospital quality fixed price reform causal","price regulation reimbursement cut quality of care causal","private equity portfolio company workers safety customers","results-based contracts employment services impact","diagnosis-related group payment reform upcoding causal","private equity veterinary dental fertility practice prices quality","water electricity privatization causal effects households","public private partnership schools impact evaluation randomized","franchise or chain ownership quality acquisition causal evidence","gig platform incentive pay safety outcomes causal","crop insurance or loan officer incentive field experiment quality","police or traffic enforcement revenue incentive causal"]
def get(a):
    q,p=a; u='https://api.openalex.org/works?'+urllib.parse.urlencode({'search':q,'filter':'from_publication_date:2024-07-01,cited_by_count:<25,has_abstract:true,language:en,type:article|preprint','per-page':50,'page':p,'select':'id,doi,title,publication_date,cited_by_count,abstract_inverted_index,primary_location'})
    for t in range(4):
        try: return q,json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script'}),timeout=20))['results']
        except Exception as e: err=e; time.sleep(2*(t+1))
    print('FAILED',q,p,err); return q,[]
D=re.compile(r'difference-in-difference|differences-in-differences|diff-in-diff|random(?:ly|i[sz]ed)|lotter|instrumental|discontinuity|event[- ]study|quasi-experiment|natural experiment|synthetic control|staggered|causal|matched|exploit',re.I)
seen={}; 
with ThreadPoolExecutor(5) as ex: R=list(ex.map(get,[(q,1) for q in Q]))
for q,rs in R:
    for i,r in enumerate(rs):
        inv=r['abstract_inverted_index'] or {}; w=sorted((p,k) for k,v in inv.items() for p in v); ab=' '.join(k for _,k in w)
        if r['id'] not in seen: seen[r['id']]=dict(id=r['id'],doi=r['doi'],title=r['title'],date=r['publication_date'],cites=r['cited_by_count'],queries=[q],rank=i+1,abstract=ab,venue=((r.get('primary_location') or {}).get('source') or {}).get('display_name'),design_word=bool(D.search((r['title'] or '')+' '+ab)))
        else: seen[r['id']]['queries'].append(q)
L=list(seen.values()); ti=set(); K=[]
for x in L:
    t=re.sub(r'\W+','',(x['title'] or '').lower())
    if t in ti or len(x['abstract'])<300: continue
    ti.add(t); x['queries']=' | '.join(x['queries']); K.append(x)
print('unique',len(L),'after title dedupe',len(K),'with a design word',sum(x['design_word'] for x in K))
w=csv.DictWriter(open(sys.argv[1],'w'),K[0].keys()); w.writeheader(); w.writerows(K)
