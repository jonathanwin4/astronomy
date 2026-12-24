import pd4step2base as b
from pd4step2base import np,csv,rows,dist,K,cKDTree
def limit(a,k):
 p=(P[a]+P[k])/2
 dv=4.74047*np.linalg.norm(U[a]-U[k],axis=-1)/p
 cap=np.minimum(np.minimum(150,30*p),3*42.12**2*p/1000/np.maximum(dv-1,1.e-6)**2)
 return np.where((abs(P[a]-P[k])<3*np.hypot(E[a],E[k]))&(R[k]<1.4),cap,0.)
def integral(i,j,d,outer,lo,hi):
 # local donors with intact measured kinematics. Uniformly re-place over trial disks.
 X0=(X[i]+X[j])/2 if outer else X[i]
 X0=X0/np.linalg.norm(X0,axis=1)[:,None]
 pairs=cKDTree(X0).sparse_distance_matrix(b.T,hi/K,output_type='coo_matrix')
 keep=(pairs.data>lo/K)&(pairs.col!=i[pairs.row])&(pairs.col!=j[pairs.row])
 idx=pairs.row[keep];k=pairs.col[keep];a=i[idx];c=j[idx];d=d[idx]
 l=limit(a,k);m=limit(c,k)
 ok=(l>=.5)&(m>=.5)&(l+m>=d)
 l,m,d,a,c,k=[x[ok] for x in (l,m,d,a,c,k)]
 # Approximate annulus coverage from planar circle intersection at field boundary
 import re
 ra,de=map(float,re.findall(r"CIRCLE\('ICRS',([0-9.]+),(-?[0-9.]+),",__import__('json').load(open(name+'.json'))['query'],re.I)[0])
 ra,de=np.deg2rad([ra,de]);cen=np.array([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)])
 radius=dist(X0[idx[ok]],cen);F=36000.
 def cov(r):
  x=np.maximum(radius,F-r+1.e-6)
  return np.where(radius<=F-r,r*r,(r*r*np.arccos(np.clip((x*x+r*r-F*F)/(2*x*r),-1,1))+F*F*np.arccos(np.clip((x*x+F*F-r*r)/(2*x*F),-1,1))-.5*np.sqrt(np.maximum(0,(-x+r+F)*(x+r-F)*(x-r+F)*(x+r+F))))/np.pi)
 area=cov(hi)-cov(lo)
 assert np.all(area>0)
 # Angle integration in tangent plane, units of arcsec. Area/pi
 vals=np.zeros((len(d),4))
 for u in np.cos((np.arange(64)+.5)*np.pi/64):
  if outer:
   # k orbits midpoint. distances to both endpoints have to fit l,m.
   z=d*u/2;sq=(d/2)**2*(1-u*u)
   maxr=np.minimum(z+np.sqrt(np.maximum(l*l-sq,0)),-z+np.sqrt(np.maximum(m*m-sq,0)))
   ar=np.maximum(0,np.minimum(maxr[:,None],np.array([27,27,27,150]))**2-(4*d[:,None])**2)
   ar*=d[:,None]<=np.array([.785,1.,2.,37.5])
  else:
   # k close to endpoint a. |c-k|<=m, |c-k/2|>=4|k|, with a at origin
   z=d*u;sq=d*d*(1-u*u)
   dr=np.sqrt(np.maximum(m*m-sq,0))
   maxr=np.minimum(np.minimum(l,z+dr),(-z+np.sqrt(z*z+63*d*d))/31.5)
   minr=np.maximum(.5,z-dr)
   ar=np.maximum(0,np.minimum(np.maximum(maxr[:,None],0),np.array([.785,1.,2.,150]))**2-minr[:,None]**2)
   # midpoint-to-outer <=27 arcsec for all compact tests
   mid=2*np.sqrt(np.maximum(0,27**2-sq))
   low=np.maximum(minr,2*z-mid)
   high=np.minimum(maxr,2*z+mid)
   ar[:,:3]=np.maximum(0,np.minimum(np.maximum(high[:,None],0),[.785,1.,2.])**2-low[:,None]**2)
  vals+=ar/64


 return (vals/area[:,None]).sum(0),np.count_nonzero(vals[:,0])
fields=rows('expanded-fields')
with open('PD004-step2-fields.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('field inner_radius outer_radius stars edges scenario compact_0785 compact_1 compact_2 full donor_hits'.split())
 for r in fields:
  name=r['field'];b.load(name);X,P,E,U,R=b.X,b.P,b.E,b.U,b.R
  i,j,d,n=b.pairs()
  if name=='sky132_0':
   assert all(np.isin(b.target,b.I))
   ix=[np.where(b.I==k)[0][0] for k in b.target]
   for a,c in [(0,1),(0,2),(1,2)]:
    x,y=ix[a],ix[c];print('real',a,c,dist(X[x],X[y]),limit(x,y))
  for lo,hi in [(180,900),(900,1800)]:
   for o in [False,True]:
    if o:
     h=d<=37.5;val,hits=integral(i[h],j[h],d[h],True,lo,hi)
    else:
     val,hits=integral(np.r_[i,j],np.r_[j,i],np.r_[d,d],False,lo,hi)
    w.writerow([name,lo,hi,len(X),len(i),'outer' if o else 'inner',*val,hits])
  f.flush()
assert len(b.ids)==1027381
