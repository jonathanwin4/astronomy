import numpy as np,csv,zipfile,hashlib
from pathlib import Path
from astropy.coordinates import SkyCoord
from scipy.linalg import lstsq
d=Path('../analysis')
cat={r['source_id']:r for r in csv.DictReader(open('cache/pd44.csv'))}
for r in csv.DictReader(open(d/'stars.csv')):
 for k,v in r.items():
  if v: assert v==cat[r['source_id']][k] or float(v)==float(cat[r['source_id']][k])
ids='3078230858072354432 3078230862366830848 3078230931087078016'.split()
a,b,c=[SkyCoord(float(cat[i]['ra']),float(cat[i]['dec']),unit='deg') for i in ids]
print('AB PA AC',a.separation(b).arcsec,a.position_angle(b).deg,a.separation(c).arcsec)
starts={}
vis=[[],[],[]];cc=[]
for k,name in enumerate(['dec17AASTROMETRY3','dec17BASTROMETRY3','pd4C2EPOCH_ASTROMETRY']):
 for r in csv.DictReader(open('cache/'+name)):
  assert r['source_id']==ids[k]
  def fields(key):return r[key].strip('()').split(',')
  group=[]
  for j,flag in enumerate(fields('used_by_agis_al')):
   if flag.strip()!='true':continue
   def val(key):return float(fields(key)[j])
   row=[(val('obs_time_tcb')+float(r['obs_time_bary_corr']))/31557600e9-7.5,k,np.radians(val('scan_pos_angle')),float(r['parallax_factor_al']),val('centroid_pos_al')]
   cc.append(row+[val('centroid_pos_error_al'),float(r['agis_source_excess_noise'])])
   group.append(row)
  if group:
   row=np.mean(group,axis=0)
   starts[id(row)]=int(fields("obs_time_tcb")[0])
   vis[k].append(row)
np.testing.assert_allclose(sorted(cc),np.loadtxt(d/'ccd.csv',delimiter=','),atol=1e-10)
pairs=[(u,v) for u in vis[0] for v in vis[1] if abs(u[0]-v[0])*31557600<5]
assert len(pairs)==len(set(u[0] for u,v in pairs))==51
allpairs=[(u,v) for u in vis[0] for v in vis[1] if abs(starts[id(u)]-starts[id(v)])<5e9]
assert len(allpairs)==52
for u,v in allpairs:
 if abs(u[0]-v[0])*31557600>=5:print("Additional scan",2017.5+v[0],"start ms",abs(starts[id(u)]-starts[id(v)])/1e6,"mean s",abs(u[0]-v[0])*31557600)
for pairs in [pairs,allpairs]:
 print("Scans",len(pairs))
 t,h,p,y=np.array(sorted((v[0],v[2],v[3],v[4]-u[4]) for u,v in pairs)).T
 if len(pairs)==51:np.testing.assert_allclose(np.array([t,h,p,y]).T,np.loadtxt(d/'paired.csv',delimiter=',')[:,:4],atol=1e-9)
 S=np.stack((np.sin(h),np.cos(h)),1);M=S*t[:,None]
 X=np.column_stack((M,S,p))
 blocks=np.split(np.arange(len(t)),np.where(np.diff(t)>4/365.25)[0]+1)
 def fit(x,y):return lstsq(x,y,lapack_driver='gelsy')[0]
 loo=[fit(np.delete(X,j,0),np.delete(y,j))[:2] for j in blocks]
 print('PM',fit(X,y)[:2],np.std(loo,axis=0)*np.sqrt(len(blocks)-1))
 for extra in [False,True]:
  H=np.column_stack((S,p,np.sin(3*h),np.cos(3*h))) if extra else np.column_stack((S,p))
  for mu in [[0,0],[-4.464,29.672]]:
   q=y-M@mu
   residual=np.concatenate([q[j]-H[j]@fit(np.delete(H,j,0),np.delete(q,j)) for j in blocks])
   print('harmonics',extra,mu,'RMS',np.linalg.norm(residual)/np.sqrt(len(t)))
 print('CCD count',len(cc))
 
T,K,H,P,Y,E,F=np.asarray(sorted(cc)).T
W=1/np.hypot(E,F)
design=np.stack([v*(K==k) for k in range(3) for v in (np.sin(H),np.cos(H),T*np.sin(H),T*np.cos(H))]+[(K==2)*np.sin(3*H),(K==2)*np.cos(3*H),P],axis=1)
beta=fit(design*W[:,None],Y*W)
ma,mb,mc=beta[:12].reshape(3,4)[:,2:]
distance=1000/beta[-1]
frac=.595/.795
def offset(star):return np.array([x.arcsec for x in a.spherical_offsets_to(star)])
radius=distance*np.linalg.norm(offset(c)-frac*offset(b))
vt=np.linalg.norm(mc-(1-frac)*ma-frac*mb)*distance*.00474047
from astropy.constants import GM_sun,au
ve=np.sqrt(2*GM_sun.value*1.455/(radius*au.value))/1000
print('parallax radius vt escape',beta[-1],radius,vt,ve)
assert abs(vt-.27043)<.0001 and abs(ve-.56701)<.0001
assert '+0.06 ± 0.37' in (d.parent/'skydex.md').read_text(encoding='utf8')
