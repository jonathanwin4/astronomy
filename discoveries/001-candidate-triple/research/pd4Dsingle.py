import csv,subprocess,concurrent.futures as cf,pathlib
r=[i for i in csv.DictReader(open('cache/pd4Ccontrols.csv')) if i['bp_rp'] and i['ruwe'] and float(i['ruwe'])<1.1 and i['ipd_frac_multi_peak']=='0']
r.sort(key=lambda i:abs(float(i['phot_g_mean_mag'])-15.87)+abs(float(i['bp_rp'])-2.23))
def get(i):
 id=i['source_id'];p=pathlib.Path('cache/Dref'+id)
 if p.exists() and p.read_bytes().startswith(b'solution_id'):return
 subprocess.run(['curl.exe','-fsSL','--max-time','110','https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_IMAGE&ID=Gaia+DR4+'+id+'&FORMAT=csv','-o',str(p)])
with cf.ThreadPoolExecutor(4) as pool:list(pool.map(get,r[64:80]))
