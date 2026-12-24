exec(open('pd4Cproject.py').read().split('K=g>0')[0])
from pd4Cpair import sets,features,signal,S
import csv
images=sets[0];hi=np.deg2rad(images[:,0]);Y=features(images)
time={float(r['transit_id']):float(r['obs_time_tcb'][1:-1].split(',')[1])/86400e9/365.25-7.5 for r in read('ASTROMETRY')}
ti=np.array([time[x] for x in images[:,-1]])
def score(Z,B):
 E=[]
 for i in G:
  k=g!=i;r=y-B
  E.extend((r-Z@np.linalg.lstsq(Z[k],r[k],rcond=None)[0])[~k])
 return rms(np.array(E))
def imagegain(z):
 residual=Y-signal(hi,z);loss=np.zeros(2)
 for j in np.array_split(ti.argsort(),4):
  tr=~np.isin(np.arange(len(ti)),j)
  for i,r in enumerate([Y,residual]):loss[i]+=np.sum(((r[j]-r[tr].mean(0))/S)**2)
 return 1-loss[1]/loss[0]
print('null, angle, angle+drift',score(X,0),score(np.c_[X,H],0),score(np.c_[X,H,H*t[:,None]],0))
for sep,pa,q in [(196,140,.0158),(116,145,.0215)]:
 for mass in [.16,.59]:
  period=((sep*.29952)**3/(.674+mass))**.5
  print('sep,mass,period',sep,mass,period)
  for sign in [0,-1,1]:
   rate=360*sign/period
   z=[sep,q,pa+rate*t];d=sep*np.cos(h-np.deg2rad(z[2]))
   B=bias(z,45)-mass/(mass+.674)*d
   print(sign,'image gain',round(imagegain([sep,q,pa+rate*ti]),5),'astro alone,plus angle',round(score(X,B),5),round(score(np.c_[X,H],B),5))
print('M_G zero extinction and AG .6171, companion G')
for q in [.0158,.0215]:
 Gm=15.869948+2.5*np.log10((1+q)/q);mg=Gm-5*np.log10(299.52/10)
 print(q,mg,mg-.6171,Gm)
rows=[]
for r in read('ASTROMETRY'):
 def vector(k):return np.array([float(v) if v.strip() else np.nan for v in r[k][1:-1].split(',')])
 j=np.array([v.strip()=='true' for v in r['used_by_agis_al'][1:-1].split(',')])
 if j.any():
  phase=2*np.pi*vector('sub_pixel_coord')[j]
  rows.append([np.mean(vector('obs_time_tcb')[j])/86400e9/365.25-7.5,float(r['ac_rate']),float(r['zeta']),np.mean(np.sin(phase)),np.mean(np.cos(phase))])
rows=np.array(sorted(rows));assert np.max(abs(rows[:,0]-t))<.0001
Z=np.c_[X,rows[:,1:]]
print('detector covariates only, +angle, +angle and drift',score(Z,0),score(np.c_[Z,H],0),score(np.c_[Z,H,H*t[:,None]],0))
for sep,pa,q in [(196,140,.0158),(116,145,.0215)]:
 for sign in [0,-1,1]:
  period=((sep*.29952)**3/.834)**.5
  z=[sep,q,pa+360*sign*t/period]
  B=bias(z,45)-.16/.834*sep*np.cos(h-np.deg2rad(z[2]))
  print('detector+orbit',sep,sign,score(Z,B),score(np.c_[Z,H],B))
