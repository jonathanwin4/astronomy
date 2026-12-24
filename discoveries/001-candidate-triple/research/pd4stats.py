import csv,numpy as np
d=list(csv.DictReader(open('PD004-calibration.csv')))
assert len(d)==186
i=next(j for j,r in enumerate(d) if r['id']=='39627792937126884')
def col(k):return np.array([float(r[k]) for r in d])
for key in ['pipeline','direct','smoothed']:
 v=col(key);print(key,v[i])
 for j in [col('teff')>0,(col('teff')<4500)&(col('median_err')>.5)&(col('median_err')<2),abs(col('fiber')-4142)<20]:
  j[i]=False;a=v[j];print(len(a),np.percentile(a,[5,50,95]).round(3),sum(abs(a-np.median(a))>=abs(v[i]-np.median(a))))
