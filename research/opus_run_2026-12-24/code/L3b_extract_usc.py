"""Extract dollar amounts from US Code XML. Usage: L3b_extract_usc.py ALL_ZIP OUT_DIR TITLES..."""
import zipfile,re,sys,json,os
from lxml import etree
Z,O=sys.argv[1:3]; z=zipfile.ZipFile(Z); ns='{http://xml.house.gov/schemas/uslm/1.0}'
AM=re.compile(r'\$\s?\d[\d,]*(?:\.\d+)?(?:\s?(?:million|billion))?')
IDX=re.compile(r'consumer price index|cost[- ]of[- ]living|inflation|price index|implicit price deflator|GDP deflator|wage index|chained CPI',re.I)
APP=re.compile(r'authorized to be appropriated|there (?:is|are) (?:hereby )?appropriated|authorization of appropriations|there (?:is|are) authorized',re.I)
txt=lambda e:re.sub(r'\s+',' ',''.join(e.itertext())).strip()
for T in sys.argv[3:]:
    p=etree.XMLParser(huge_tree=True,resolve_entities=False,no_network=True)
    root=etree.fromstring(z.read(f'usc{T}.xml'),p); out=[]; ns_n=0
    for s in root.iter(ns+'section'):
        idn=s.get('identifier') or ''
        if '/s' not in idn or s.get('status') in ('repealed','omitted','transferred','renumbered'): continue
        ns_n+=1
        notes=[c for c in s if c.tag==ns+'notes']; src=[c for c in s if c.tag==ns+'sourceCredit']
        body=' '.join(txt(c) for c in s if c.tag not in (ns+'notes',ns+'sourceCredit',ns+'num',ns+'heading') )
        am=[(m.group(0),m.start()) for m in AM.finditer(body)]
        if not am: continue
        head=next((txt(c) for c in s if c.tag==ns+'heading'),'')
        yrs=[int(y) for c in src for y in re.findall(r'(?:Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)[a-z]*\.? \d{1,2}, (1[789]\d\d|20\d\d)',txt(c))]
        amend=''
        for n in notes:
            for q in n.iter(ns+'note'):
                if q.get('topic')=='amendments': amend+=' '+txt(q)
        out.append(dict(sec=idn,title=T,heading=head,n_amounts=len(am),amounts=am,body=body,amend=amend,first=min(yrs) if yrs else None,last=max(yrs) if yrs else None,has_index=bool(IDX.search(body)),is_app=bool(APP.search(body))))
    json.dump(out,open(f'{O}/t{T}.json','w')); print(T,ns_n,len(out),sum(x['n_amounts'] for x in out),sum(x['has_index'] for x in out),flush=True)
