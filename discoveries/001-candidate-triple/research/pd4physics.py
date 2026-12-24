import csv,math
from astropy.io import fits
from scipy.stats import chi2
import numpy as np
from five import ids,leads
d={r['source_id']:r for r in csv.DictReader(open('cache/pd44.csv'))}
t=ids(leads[2]);rows=[d[i] for i in t]
def v(k):return np.array([float(r[k]) for r in rows])
for r in rows:print(r['source_id'],r['ref_epoch'],r['radial_velocity_origin'],r['phot_g_n_obs'])
x=(v('ra')-v('ra')[0])*3600*np.cos(np.radians(v('dec')[0]));y=(v('dec')-v('dec')[0])*3600
p=v('parallax');pe=v('parallax_error');pc=np.average(p,weights=pe**-2);ds=1000/pc
print('offset',x,y,'PA',np.degrees(np.arctan2(x[1],y[1]))%360)
c2=sum(((p-pc)/pe)**2)
print('pc',pc,ds,1/np.sqrt(sum(pe**-2)),c2,chi2.sf(c2,2),1000/p,1000*pe/p**2,'MG',v('phot_g_mean_mag')-5*np.log10(ds/10))
mu=np.stack([v('pmra'),v('pmdec')],axis=1)
a,b=v('pmra_error'),v('pmdec_error');k=a*b*v('pmra_pmdec_corr')
cov=np.array([[a*a,k],[k,b*b]]).transpose(2,0,1)
for frac in [None,.25,.5,.75]:
 w=np.array([-1,1,0]) if frac==None else np.array([frac-1,-frac,1])
 dv=w@mu*4.74047/pc
 err=np.sqrt(np.diag((w*w)@cov.reshape(3,4)).reshape(4,4).diagonal()[[0,3]])*4.74047/pc
 s=np.hypot(w@x,w@y)*ds;vt=np.linalg.norm(dv)
 print(frac,'AU',s,'vt',vt,'xy',dv,err,'min mass',vt**2*s/1774)
 for mass in ([.4,.8,1.2] if frac==None else [.8,1.3,1.8]):
  ve=math.sqrt(1774*mass/s)
  print(mass,ve,math.sqrt(max(0,ve**2-vt**2)),1774*mass/vt**2/206265)
spec=fits.getdata('cache/nov-pd4boss17',2)[0]
print('SDSS',float(spec['Z'])*299792.458,float(spec['Z_ERR'])*299792.458)
r=[r for r in csv.DictReader(open('cache/pd4local.csv')) if r['source_id'] not in t]
print('controls',len(r))
for dm,dp in [(1,1),(2,2),(5,3)]:
 sel=[a for a in r if a['parallax'] and abs(float(a['parallax'])-pc)<dp and np.hypot(float(a['pmra'])-mu[0,0],float(a['pmdec'])-mu[0,1])<dm]
 print(dm,dp,len(sel),[(s/3600)**2*len(sel) for s in [.784,27]])
