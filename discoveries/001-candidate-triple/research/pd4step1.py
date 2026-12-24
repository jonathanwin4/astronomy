"""Run from project root with NumPy. Only generates Step 1 products."""
import numpy as np,csv
from pathlib import Path
ids='3078230858072354432 3078230862366830848 3078230931087078016'.split()
def rows(f):return list(csv.DictReader(open('cache/'+f)))
cat={r['source_id']:r for r in rows('pd44.csv')}
names=['parallax','pmra','pmdec']
q=np.array([[float(cat[i][k]) for k in names] for i in ids])
cov=[]
for i in ids:
 r=cat[i];e=np.array([float(r[k+'_error']) for k in names]);C=np.eye(3)
 for j,k in [(0,1),(0,2),(1,2)]:C[j,k]=C[k,j]=float(r[names[j]+'_'+names[k]+'_corr'])
 cov.append(C*np.outer(e,e))
cov=np.array(cov)
P=1/cov[:,0,0];pi=np.average(q[:,0],weights=P)
print('parallax, se, chi2',pi,P.sum()**-.5,sum(P*(q[:,0]-pi)**2))
xy=np.array([[float(cat[i][k]) for k in ['ra','dec']] for i in ids])
xy=(xy-xy[0])*[3600*np.cos(np.deg2rad(xy[0,1])),3600]
def cond(Q):
 p=Q[...,0]@P/P.sum()
 return np.concatenate([p[...,None],(Q[...,1:]+(p[...,None]-Q[...,0])[...,None]*cov[:,1:,0]/cov[:,0,0,None]).reshape(p.shape+(6,))],axis=-1)
raw=np.r_[pi,q[:,1:].flatten()]
rng=np.random.default_rng(1704);N=150000
draws=np.stack([rng.multivariate_normal(a,b,N) for a,b in zip(q,cov)],axis=1)
rawD=np.c_[draws[:,:,0]@P/P.sum(),draws[:,:,1:].reshape(N,6)]
print('raw and common fit',raw,cond(q))
# Fit 3 sets of visit means independently, resampling common time groups together.
vis=[]
for i,f in enumerate(['dec17AASTROMETRY3','dec17BASTROMETRY3','pd4C2EPOCH_ASTROMETRY']):
 for r in rows(f):
  assert r['source_id']==ids[i]
  j=np.array([x.strip()=='true' for x in r['used_by_agis_al'][1:-1].split(',')])
  if not j.any():continue
  def m(k):return np.mean(np.array([float(x) if x.strip() else np.nan for x in r[k][1:-1].split(',')])[j])
  vis.append([(m('obs_time_tcb')+float(r['obs_time_bary_corr']))/86400e9/365.25-7.5,i,np.deg2rad(m('scan_pos_angle')),float(r['parallax_factor_al']),m('centroid_pos_al')])
t,i,h,p,y=np.array(sorted(vis)).T
g=np.cumsum(np.r_[True,np.diff(t)*365.25>4]);groups=np.unique(g)
print('visits and groups',np.bincount(i.astype(int)),len(groups))
def epochs(mask):
 def fit(skip):
  out=[]
  for a in range(3):
   j=(i==a)&(g!=skip);s,c=np.sin(h),np.cos(h)
   X=np.c_[s,c,t*s,t*c,p]
   if a in mask:X=np.c_[X,np.sin(3*h),np.cos(3*h)]
   b=np.linalg.lstsq(X[j],y[j],rcond=None)[0];out.extend(b[2:4])
  return np.array(out)
 b=fit(0);loo=np.array([fit(k) for k in groups])
 S=np.cov(loo.T,ddof=0)*(len(groups)-1)
 print('epoch',mask,b,'SE',np.sqrt(np.diag(S)))
 return np.r_[pi,b],np.c_[np.full(N,pi),rng.multivariate_normal(b,S,N)],loo
def speed(Z,M):
 a,b,c=M;f=b/(a+b);d=1000/Z[...,0]
 u=Z[...,3:5]-Z[...,1:3];v=Z[...,5:7]-Z[...,1:3]-f*u
 sep=np.array([np.linalg.norm(xy[1]),np.linalg.norm(xy[2]-f*xy[1])])*d[...,None]
 vt=np.stack([np.linalg.norm(u,axis=-1),np.linalg.norm(v,axis=-1)],axis=-1)*d[...,None]*.00474047
 esc=np.sqrt(1774.25*np.array([a+b,a+b+c])/sep)
 return sep,vt,esc
base=(.2,.595,.66)
with open('PD004-step1.csv','w',newline='') as o:
 w=csv.writer(o);w.writerow('model MA MB MC link projected_AU sky_kms sky16 sky50 sky84 escape_max_kms radial_ceiling_kms sky_exceeds_pct'.split())
 def run(tag,z,D,M=base):
  sep,v,e=speed(z,M);_,V,E=speed(D,M)
  for k,l in enumerate(['AB','AB-C']):
   vals=[sep[k],v[k],*np.percentile(V[:,k],[16,50,84]),e[k],np.sqrt(e[k]**2-v[k]**2) if v[k]<e[k] else np.nan,100*np.mean(V[:,k]>E[:,k])]
   w.writerow([tag,*M,l,*np.round(vals,5)])
   if k or tag=='common':print(tag,M,l,np.round(vals,4))
 run('raw',raw,rawD)
 z=cond(q);D=cond(draws)
 for M in [base,(.2,.15,.66),(.2,.35,.66),(.2,.85,.66),(.15,.45,.55),(.3,.8,.8)]:run('common',z,D,M)
 for mask in [[],[2],[0,1,2]]:
  b,U,L=epochs(mask);run('epoch'+str(mask),b,U)
  print('omit-group outer extrema',np.percentile(speed(np.c_[np.full(len(L),pi),L],base)[1][:,1],[0,100]))
  if mask==[2]:
   run('epochC_lowB',b,U,(.2,.15,.66))
   diff=b[-2:]-epochs0[-2:];print('C shift',diff)
   shift=np.r_[np.zeros(5),diff];run('Cshift',z+shift,D+shift)
  if not mask:epochs0=b
 stress=D.copy();stress[:,1:]+=rng.normal(0,.1,(N,6));run('stress0.1',z,stress)
 s,v,e=speed(z,base)
 for depth in [0,1,2,3]:
  print('depth ratio,escape,rv limit',depth,e/(1+depth**2)**.25,np.sqrt(np.maximum(0,e**2/np.hypot(1,depth)-v**2)))
 print('max depth AU at zero RV',s*np.sqrt((e/v)**4-1))
# CCD-level alternative. Group by time to avoid counting CCDs as independent visits.
ccd=[]
for a,f in enumerate(['dec17AASTROMETRY3','dec17BASTROMETRY3','pd4C2EPOCH_ASTROMETRY']):
 for r in rows(f):
  def col(k):return np.array([float(v) if v.strip() else np.nan for v in r[k][1:-1].split(',')])
  for j,v in enumerate(r['used_by_agis_al'][1:-1].split(',')):
   if v.strip()!='true':continue
   ccd.append([(col('obs_time_tcb')[j]+float(r['obs_time_bary_corr']))/86400e9/365.25-7.5,a,np.deg2rad(col('scan_pos_angle')[j]),float(r['parallax_factor_al']),col('centroid_pos_al')[j],col('centroid_pos_error_al')[j],float(r['agis_source_excess_noise'])])
t,i,h,p,y,err,extra=np.array(sorted(ccd)).T
g=np.cumsum(np.r_[True,np.diff(t)*365.25>4]);groups=np.unique(g)
assert np.bincount(i.astype(int)).tolist()==[592,453,567]
def weighted(mask,common,floor):
 x=np.zeros((len(t),12+2*len(mask)+(1 if common else 3)))
 for a in range(3):
  j=i==a;s,c=np.sin(h[j]),np.cos(h[j])
  x[j,4*a:4*a+4]=np.c_[s,c,s*t[j],c*t[j]]
  if a in mask:
   k=12+2*mask.index(a);x[j,k:k+2]=np.c_[np.sin(3*h[j]),np.cos(3*h[j])]
  x[j,-1 if common else a-3]=p[j]
 wt=1/np.sqrt(err**2+extra**2+floor**2)
 def f(skip):
  keep=g!=skip
  b=np.linalg.lstsq(x[keep]*wt[keep,None],(y*wt)[keep],rcond=None)[0]
  return np.r_[b[-1] if common else pi,b[[2,3,6,7,10,11]]]
 b=f(0);loo=np.array([f(k) for k in groups]);S=np.cov(loo.T,ddof=0)*(len(groups)-1)
 print('weighted',mask,common,floor,b.round(4),'SE',np.sqrt(np.diag(S)).round(4),'outer extrema',np.percentile(speed(loo,base)[1][:,1],[0,100]))
 return b,rng.multivariate_normal(b,S,N)
with open('PD004-step1.csv','a',newline='') as o:
 w=csv.writer(o)
 for mask,common,floor in [([],False,0),([2],False,0),([2],True,0),([2],True,.3),([0,1,2],True,0)]:
  b,U=weighted(mask,common,floor);tag='CCD'+str(mask)+'_shared'+str(common)+'_floor'+str(floor)
  run(tag,b,U)
  if mask==[2] and common and not floor:
   for mb in [.15,.35,.85]:run(tag,b,U,(.2,mb,.66))
# Independently check the arithmetic of the projected energy and the weighting sensitivity.
from pathlib import Path
table=list(csv.DictReader(open('PD004-step1.csv')))
for r in table:
 m=float(r['MA'])+float(r['MB'])+(float(r['MC']) if r['link']=='AB-C' else 0)
 assert abs(float(r['escape_max_kms'])**2-2*1.3271244e11*m/(149597870.7*float(r['projected_AU'])))<.0003
assert len(table)==42
print('verified',len(table))
