from pathlib import Path
import csv,numpy as np
s=Path('pd4step2.py').read_text().replace('arange(64)','arange(128)').replace('np.pi/64','np.pi/128').replace('ar/64','ar/128').replace('PD004-step2-fields.csv','PD004-step2-check128.csv')
exec(s)
def read(path):return list(csv.DictReader(open(path)))
for s in ['inner','outer']:
 for lo in ['180','900']:
  def total(path):
   return np.sum([[float(r[k]) for k in ['compact_0785','compact_1','compact_2','full']] for r in read(path) if r['scenario']==s and r['inner_radius']==lo],axis=0)
  a=total('PD004-step2-fields.csv');b128=total('PD004-step2-check128.csv')
  print(s,lo,'max fractional change',max(abs(a-b128)/a))
