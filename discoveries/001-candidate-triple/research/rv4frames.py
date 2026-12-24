from rv4dl import *
import csv
urls={}
for r in csv.DictReader(open('PD004-epochs.csv')):
 for arm in 'rz':
  suffix=arm+'8-'+r['expid'].zfill(8)
  urls[suffix]='https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/exposures/'+r['night']+'/'+r['expid'].zfill(8)+'/cframe-'+suffix+'.fits.gz'
with cf.ThreadPoolExecutor(4) as p:list(p.map(dl,urls.items()))
