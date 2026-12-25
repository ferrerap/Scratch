"""Reads f3b/raw workbooks, writes f3b/out/F3b_results.csv. Usage: python3 -I f3b.py RAW OUT"""
import sys,csv,openpyxl
from openpyxl.utils import column_index_from_string as ci
raw,out=sys.argv[1:3]; R=[]
def add(src,g,m,y,v,u,n=''): R.append(dict(task='1',source=src,group=g,measure=m,year=y,value=round(v,6) if isinstance(v,float) else v,unit=u,note=n))
B50='bottom 50% of persons'; ALL='all persons (average)'
def run(f,src,full):
    w=openpyxl.load_workbook(f'{raw}/{f}',data_only=True,read_only=True)
    def g(s,yc='A'):
        d={}
        for r in w[s].iter_rows(values_only=True):
            if r and r[0] in(1979,1980,2019) and r[0] not in d: d[r[0]]=r
        return d
    c1,c0,t2,c3,f4=(g(s) for s in('C1-Incomes','C0-Ref Stats','T-T2','C3-Avg Inc','F-4'))
    heads={}
    for r in w['C1-Incomes'].iter_rows(min_row=3,max_row=3): heads={c.coordinate[:-1]:c.value for c in r if c.value}
    for k,s in dict(V='Pre-tax Plus',AF='After-tax National',KQ='AT6',OW='Medicare',PQ='Non-cash').items(): assert s in heads[k],heads[k]
    A=lambda d,y,c:d[y][ci(c)-1]
    def pc(col,y,grp):
        x=A(c1,y,col) if grp==ALL else A(c1,y,openpyxl.utils.get_column_letter(ci(col)+1))
        pers=A(c0,y,'P')*(1 if grp==ALL else .5)
        px=A(c0,y,'X')/A(c0,2019,'X')           # constant 2019 dollars
        return x*1e3/pers*px
    for y in(1979,1980,2019):
        for col in('V','AF','KQ','OW','PQ'):   # group sums = totals
            i=ci(col)-1; r=c1[y]; assert abs(sum(r[i+1:i+4])/r[i]-1)<1e-4,(f,y,col,r[i:i+4])
        nc=A(t2,y,'X')+A(t2,y,'Y')+A(t2,y,'Z')+A(t2,y,'G')
        assert abs(nc/A(c1,y,'PQ')-1)<1e-3 and abs(A(t2,y,'W')/A(c1,y,'OW')-1)<1e-3,(f,y,nc,A(c1,y,'PQ'))
        k=A(c0,y,'X')/A(c0,2019,'X')
        base=A(c0,2019,'X'); assert abs(pc('AF',y,B50)*base/A(c3,y,'AZ')-1)<1e-6 and abs(A(f4,y,'K')/A(c3,y,'AZ')-1)<1e-9
    M={'V':'income before taxes, after transfers','KQ':'income after taxes and transfers, excluding government consumption and deficit','AF':'after-tax national income (also includes government consumption and deficit)'}
    N={'V':'C1-Incomes col V/W; ranked by same income as the health amounts','KQ':'C1-Incomes col KQ/KR','AF':'C1-Incomes col AF/AG; authors\' Figure 4 "After-tax income" series'}
    u='2019 PCE-price dollars per person'
    H={}
    for grp in(B50,ALL):
        for y in(1979,1980,2019):
            med=pc('OW',y,grp); nc=pc('PQ',y,grp); H[grp,y]=(med,nc)
            if y==1980 and not full: continue
            add(src,grp,'Medicare net of premiums',y,med,u,'C1-Incomes col OW/OX; ranked by pre-tax plus transfer income')
            add(src,grp,'other non-cash transfers (Medicaid and other medical care, military medical, SNAP, other transfers to persons)',y,nc,u,'C1-Incomes col PQ/PR; Medicaid not separated by income group')
        for y0 in((1979,1980) if full else (1979,)):
            n=2019-y0
            for col in('KQ','AF','V'):
                a,b=pc(col,y0,grp),pc(col,2019,grp); m=M[col]
                add(src,grp,m,y0,a,u,N[col]); 
                if y0==1979: add(src,grp,m,2019,b,u,N[col])
                (m0,n0),(m1,n1)=H[grp,y0],H[grp,2019]
                for lab,h0,h1 in(('',0,0),(' minus Medicare',m0,m1),(' minus Medicare and all other non-cash transfers',m0+n0,m1+n1)):
                    x,z=a-h0,b-h1
                    if lab: add(src,grp,m+lab,y0,x,u,'no re-ranking'); 
                    if lab and y0==1979: add(src,grp,m+lab,2019,z,u,'no re-ranking')
                    add(src,grp,'total real growth: '+m+lab,f'{y0}-2019',(z/x-1)*100,'percent')
                    add(src,grp,'real growth per year: '+m+lab,f'{y0}-2019',((z/x)**(1/n)-1)*100,'percent per year')
                    if lab: add(src,grp,'share of dollar increase in '+m+' that is'+lab.replace(' minus',''),f'{y0}-2019',(h1-h0)/(b-a)*100,'percent')
                # Medicare+Medicaid only: exact for all persons, bounds for the bottom half
                def mm(y,grp):
                    k=A(c0,y,'X')/A(c0,2019,'X')*1e3/(A(c0,y,'P')*(1 if grp==ALL else .5))
                    z,oth=A(t2,y,'Z')*k,(A(t2,y,'X')+A(t2,y,'Y')+A(t2,y,'G'))*k
                    md,nc=H[grp,y]
                    return (md+z,md+z) if grp==ALL else (md+max(0,nc-oth),md+min(z,nc))
                lo0,hi0=mm(y0,grp); lo1,hi1=mm(2019,grp)
                if col=='KQ' :
                    for y,l,h in((y0,lo0,hi0),)+(((2019,lo1,hi1),) if y0==1979 else ()):
                        if grp==ALL: add(src,grp,'Medicare plus Medicaid and other medical care',y,l,u,'T-T2 cols W+Z')
                        else:
                            add(src,grp,'Medicare plus Medicaid: lower bound',y,l,u,'non-cash less national total of all non-Medicaid items (T-T2 cols G,X,Y)')
                            add(src,grp,'Medicare plus Medicaid: upper bound',y,h,u,'all national Medicaid, capped at group non-cash total')
                for tag,h0,h1 in ((('',lo0,lo1),) if grp==ALL else ((': bound with most health growth',lo0,hi1),(': bound with least health growth',hi0,lo1))):
                    x,z=a-h0,b-h1
                    add(src,grp,'total real growth: '+m+' minus Medicare and Medicaid'+tag,f'{y0}-2019',(z/x-1)*100,'percent')
                    add(src,grp,'real growth per year: '+m+' minus Medicare and Medicaid'+tag,f'{y0}-2019',((z/x)**(1/n)-1)*100,'percent per year')
                    add(src,grp,'share of dollar increase in '+m+' that is Medicare and Medicaid'+tag,f'{y0}-2019',(h1-h0)/(b-a)*100,'percent')
run('AS2024.xlsx','Auten-Splinter AutenSplinter-IncomeIneq-2024.xlsx',True)
run('AS.xlsx','Auten-Splinter AutenSplinter-IncomeIneq.xlsx (Feb 2026 update)',False)
# gaps (percentage points): average growth minus bottom-half growth
for r in list(R):
    if r['group']==ALL and 'growth' in r['measure']:
        for s in R:
            if s['group']==B50 and (s['source'],s['measure'],s['year'])==(r['source'],r['measure'],r['year']): add(r['source'],'gap: all persons minus bottom 50%',r['measure'],r['year'],r['value']-s['value'],'percentage points'+(' per year' if 'per year' in r['measure'] else ''))
for g in('lowest two income quintiles','highest income quintile'):
    for m in('health share of PCE','education share of PCE','financial services and insurance share of PCE','sum of the three shares'):
        for y in(2019,2023): R.append(dict(task='2',source='BEA joint_dist_summary.xlsx',group=g,measure=m,year=y,value='not available',unit='percent',note='file has total PCE by income decile only; no spending categories'))
w=csv.DictWriter(open(f'{out}/F3b_results.csv','w',newline=''),list(R[0])); w.writeheader(); w.writerows(R)
