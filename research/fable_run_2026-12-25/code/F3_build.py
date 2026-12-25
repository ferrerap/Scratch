import openpyxl,csv,warnings,re
warnings.filterwarnings('ignore')
B='/tmp/claude-0/s/389534144679/scratchpad/f3/'
rows=[]
def add(*a): rows.append(a)
wb=openpyxl.load_workbook(B+'raw/PSZ_II.xlsx',read_only=True,data_only=True)
def sheet(s): return {str(r[0]):r for r in wb[s].iter_rows(values_only=True)}
b,p,c=sheet('TC3b'),sheet('TC3'),sheet('TC3e')
wa=openpyxl.load_workbook(B+'raw/PSZ_I.xlsx',read_only=True,data_only=True)
def sa(s): return {str(r[0]):r for r in wa[s].iter_rows(values_only=True)}
t,a0=sa('TSA11'),sa('TA0')
U='2018 US$ per adult (national income deflator)'
S='PSZ 2022 Appendix Tables II (Distrib)'
grp={'All adults':(2,1,1),'Bottom 50%':(10,3,3),'Middle 40%':(14,4,4),'Top 10%':(18,5,5)}
for y0,y1 in(('1980','2019'),('1979','2019')):
  n=int(y1)-int(y0); per=f'{y0}-{y1}'
  for g,(j,k,m) in grp.items():
    T,H,C={}, {}, {}
    for y in(y0,y1):
        T[y],H[y],C[y]=b[y][j],b[y][j+3],c[y][m]
        assert abs(T[y]-p[y][k])<max(2,1e-4*T[y]),(g,y)
        assert abs(T[y]-b[y][j+1]-b[y][j+2])<1.5,(g,y,T[y]-b[y][j+1]-b[y][j+2])
        if y=='1980' and y0=='1979': continue
        if not(y=='2019' and y0=='1979'):
            add('A',S+' sheet TC3b',g,'Average post-tax national income',y,round(T[y],1),U,'Includes health and other in-kind transfers and allocated collective spending; equals sheet TC3')
            add('A',S+' sheet TC3b',g,'Medicare plus Medicaid',y,round(H[y],1),U,'Valued at cost; the two programmes are not separated by group')
            add('A',S+' sheet TC3b',g,'Average post-tax national income minus Medicare and Medicaid',y,round(T[y]-H[y],1),U,'Computed; no re-ranking of adults')
            add('A',S+' sheet TC3e',g,'Average post-tax disposable cash income',y,round(C[y],1),U,'Excludes in-kind transfers and collective spending')
    for nm,X in(('post-tax national income',T),('post-tax national income minus Medicare and Medicaid',{y:T[y]-H[y] for y in T}),('post-tax disposable cash income',C),('Medicare plus Medicaid',H)):
        q=X[y1]/X[y0]
        add('A','Computed from PSZ TC3b, TC3e',g,'Real growth, total: '+nm,per,round(100*(q-1),1),'percent','')
        add('A','Computed from PSZ TC3b, TC3e',g,'Real growth, annual: '+nm,per,round(100*(q**(1/n)-1),2),'percent per year','Compound')
    add('A','Computed from PSZ TC3b',g,'Dollar increase: post-tax national income',per,round(T[y1]-T[y0],1),U,'')
    add('A','Computed from PSZ TC3b',g,'Dollar increase: Medicare plus Medicaid',per,round(H[y1]-H[y0],1),U,'')
    add('A','Computed from PSZ TC3b',g,'Share of dollar increase that is Medicare plus Medicaid',per,round(100*(H[y1]-H[y0])/(T[y1]-T[y0]),1),'percent','')
for y in('1980','2019'):
    agg=(t[y][17]+t[y][18])*a0[y][25]/a0[y][19]*1e6
    print('check agg',y,agg,b[y][5]); assert abs(agg-b[y][5])<2
    for nm,i in(('Medicare',17),('Medicaid',18),('Other in-kind social transfers',20)):
        add('A','PSZ 2022 Appendix Tables I (Aggreg) sheet TSA11','US total',nm,y,round(t[y][i],3),'billion current US$','Aggregate only')
di=[r for r in wa['DataIncome'].iter_rows(max_row=119,values_only=True)]
assert 'child health' in str([r[416] for r in di[:13]]) and str(di[118][0]) in('2019','2019.0')
add('A','PSZ 2022 Appendix Tables I (Aggreg) sheet DataIncome','US total','Other medical assistance (general assistance and state child health programs)',2019,di[118][416],'billion current US$','Kept outside the Medicaid line; CHIP is therefore probably not in the Medicare plus Medicaid amounts')
for src,gs in(('CBO Distribution of Household Income workbook',('Lowest quintile','Second quintile','Middle quintile','Highest quintile','All households')),):
  for g in gs:
    for me in('Income after transfers and taxes','Medicare','Medicaid plus CHIP'):
      for y in(1979,2019): add('A',src,g,me,y,'not available','constant US$ per household','cbo.gov returned HTTP 403 with captcha; source stopped')
    for me in('Real growth with health amounts','Real growth without health amounts','Share of dollar increase that is government-paid health care'):
        add('A',src,g,me,'1979-2019','not available','percent','cbo.gov returned HTTP 403 with captcha; source stopped')
for g in('Average of lowest two quintiles','Highest quintile'):
    for me in('Total expenditures','Health care','Health insurance','Education','Life and other personal insurance'):
        add('B','BLS Consumer Expenditure Survey',g,me,2019,'not available','US$ per consumer unit','bls.gov returned HTTP 403 Access Denied; source stopped')
    for me in('Health care','Education','Insurance and financial services','Sum of the three'):
        add('B','BLS Consumer Expenditure Survey',g,'Budget share: '+me,2019,'not available','percent','BLS input not available')
        if me!='Education' and me!='Insurance and financial services': add('B','BLS and CBO',g,'Budget share including care paid on the household\'s behalf: '+me,2019,'not available','percent','BLS and CBO inputs not available')
    add('B','BLS Consumer Expenditure Survey',g,'Child care, legal fees, bank charges, funeral expenses',2019,'not available','US$ per consumer unit','Table not seen, so whether it lists them is unknown')
D={}
for f in('NipaDataA',):
    for r in csv.reader(open(B+f'raw/{f}.txt')):
        if len(r)>2 and r[1]=='2019': D[r[0]]=float(r[2].replace(',',''))
tot=D['DPCERC']
assert abs(D['DPHCRC']+D['DNPIRC']-tot)<2 and abs(D['DFNLRC']+D['DINSRC']-D['DIFSRC'])<2
assert abs(sum(D[k] for k in('DLIFRC','DFINRC','DHINRC','DTINRC'))-D['DINSRC'])<3
it=[('Total personal consumption expenditures','DPCERC',1),('Health','DHLTRC',37),('Education','DEDURC',95),('Financial services and insurance','DIFSRC',105),('of which financial services','DFNLRC',106),('of which insurance (net)','DINSRC',109),('of which net health insurance','DHINRC',112),('Legal services','DGALRC',122),('Funeral and burial services','DFUNRC',126),('Child care','DCHCRC',None)]
for nm,k,l in it:
    s=f'BEA NIPA Table 2.5.5 line {l}' if l else 'BEA NIPA underlying detail Table 2.4.5U line 316'
    nt='Understood to include care paid by third parties such as Medicare and Medicaid (BEA convention; not verified in this download)' if k=='DHLTRC' else ''
    add('B',s,'US total',nm,2019,D[k]/1000,'billion current US$',f'Series {k}. '+nt)
    if k!='DPCERC': add('B',s,'US total','Share of consumer spending: '+nm,2019,round(100*D[k]/tot,1),'percent','Computed')
x=D['DHLTRC']+D['DEDURC']+D['DIFSRC']
add('B','BEA NIPA Table 2.5.5 lines 37, 95, 105','US total','Share of consumer spending: health, education, financial services and insurance',2019,round(100*x/tot,1),'percent','Computed')
add('B','BEA NIPA Table 2.5.5 lines 37, 95, 105, 112','US total','Share of consumer spending: health plus net health insurance',2019,round(100*(D['DHLTRC']+D['DHINRC'])/tot,1),'percent','Computed; net health insurance is also inside financial services and insurance')
with open(B+'out/F3_results.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow('part source group measure year value unit note'.split()); w.writerows(rows)
print(len(rows))
