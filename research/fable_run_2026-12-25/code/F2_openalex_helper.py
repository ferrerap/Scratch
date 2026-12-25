"""OpenAlex helper. Usage: python3 -I oa.py "search words" [n=25] [page=1]   or   python3 -I oa.py --doi 10.xxxx/yyy
Prints one block per work: index, year, type, title, doi, open-access url, abstract. Results are cached."""
import sys,json,hashlib,os,time,urllib.request,urllib.parse
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cache'); os.makedirs(C,exist_ok=True)
def get(url):
    f=os.path.join(C,hashlib.sha1(url.encode()).hexdigest()+'.json')
    if os.path.exists(f): return json.load(open(f))
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research-script'}),timeout=40) as r: d=json.load(r)
            json.dump(d,open(f,'w')); return d
        except Exception as e:
            err=str(e); time.sleep(4*(i+1))
    print('REQUEST FAILED',err); sys.exit(1)
def show(w,i):
    inv=w.get('abstract_inverted_index') or {}; pos=sorted((p,t) for t,ps in inv.items() for p in ps); ab=' '.join(t for _,t in pos)
    oa=(w.get('open_access') or {}).get('oa_url') or ''
    print(f"[{i}] {w.get('publication_year')} | {w.get('type')} | {w.get('title')}\n    doi: {w.get('doi')} | open copy: {oa}\n    abstract: {ab if ab else '(none in OpenAlex)'}\n")
sel='select=id,doi,title,publication_year,type,abstract_inverted_index,open_access'
if sys.argv[1]=='--doi':
    d=get('https://api.openalex.org/works/https://doi.org/'+urllib.parse.quote(sys.argv[2].replace('https://doi.org/',''),safe='/')+'?'+sel); show(d,1)
else:
    n=int(sys.argv[2]) if len(sys.argv)>2 else 25; pg=int(sys.argv[3]) if len(sys.argv)>3 else 1
    d=get('https://api.openalex.org/works?search='+urllib.parse.quote(sys.argv[1])+f'&per-page={n}&page={pg}&'+sel)
    for i,w in enumerate(d.get('results',[]),1): show(w,i)
