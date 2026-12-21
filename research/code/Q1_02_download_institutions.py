"""Q1 step 2: download institutional + macro covariates (accessed 2026-12-21). Raw files kept in data/tmp_Q1/inst."""
import subprocess, os, time
D='/home/user/Scratch/research/data/tmp_Q1/inst'; os.makedirs(D,exist_ok=True)
OW=['tax-revenues-as-a-share-of-gdp-unu-wider','social-spending-oecd-longrun','employment-to-population-ratio','daily-median-income','gdp-per-capita-worldbank','labor-productivity-per-hour-pennworldtable']
for s in OW:
    p=f'{D}/{s}.csv'
    if not os.path.exists(p): subprocess.run(['curl','-s','-L','-o',p,f'https://ourworldindata.org/grapher/{s}.csv?v=1&csvType=full&useColumnShortNames=true'],check=True)
OE={'oecd_cbc':'OECD.ELS.SAE,DSD_TUD_CBC@DF_CBC','oecd_tud':'OECD.ELS.SAE,DSD_TUD_CBC@DF_TUD','oecd_epl':'OECD.ELS.JAI,DSD_EPL@DF_EPL','oecd_pmr':'OECD.ECO.GCRD,DSD_PMR@DF_PMR'}
for k,f in OE.items():
    p=f'{D}/{k}.csv'
    if not os.path.exists(p):
        subprocess.run(['curl','-s','-L','-H','Accept: application/vnd.sdmx.data+csv; charset=utf-8; labels=both','-o',p,f'https://sdmx.oecd.org/public/rest/data/{f}/all?startPeriod=1975&dimensionAtObservation=AllDimensions'],check=True); time.sleep(3)
print(os.listdir(D))
