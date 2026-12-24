import csv,subprocess,concurrent.futures as cf
def run(r):
 i=r['expid'].zfill(8)
 url=f"https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/exposures/{r['night']}/{i}/cframe-b8-{i}.fits.gz"
 subprocess.run(['curl.exe','-fsSL','--retry','2','--max-time','180','-r','0-16777215',url,'-o','cache/bluepart'+i,'-D','cache/bluehdr'+i])
with cf.ThreadPoolExecutor(3) as pool:list(pool.map(run,list(csv.DictReader(open('PD004-epochs.csv')))[4:]))
