import glob,numpy as np
from scipy.stats import gamma,norm
s=np.genfromtxt(glob.glob('PD004-SkyDex/findings/code/*/stars.csv')[0],delimiter=',',names=True,dtype=None,encoding='utf8')[[2,0,1]]
f=np.genfromtxt('cache/pd4local.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
f=f[~np.isin(f['source_id'],s['source_id'])]
print('field',len(f))
for cut in [1,2,5]:
 k=sum((np.abs(f['parallax']-3.339)<cut)&(np.hypot(f['pmra']-s['pmra'][0],f['pmdec']-s['pmdec'][0])<cut))
 print('cut, count, 95% rate interval per A circle',cut,k,gamma.ppf([.025,.975],k+.5)*(.7841/3600)**2)
p=s['parallax'];e=s['parallax_error']
for width in [5,10]:
 print('parallax BF B shares C vs uniform',width,width*norm.pdf(p[1]-p[2],scale=np.hypot(e[1],e[2])))
rng=np.random.default_rng(42);n=400000
mu=np.stack([rng.normal(s[t],s[t+'_error'],(n,3)) for t in ['pmra','pmdec']],axis=2)
d=1000/rng.normal(3.339,.035,n)
m=rng.uniform([.15,.45,.55],[.3,.8,.8],(n,3))
ab=m[:,0]+m[:,1]
u=(mu[:,0]*m[:,0,None]+mu[:,1]*m[:,1,None])/ab[:,None]
v=np.stack([np.linalg.norm(mu[:,1]-mu[:,0],axis=1),np.linalg.norm(u-mu[:,2],axis=1)],1)*d[:,None]*.00474047
print('sky speed quantiles',np.percentile(v,[16,50,84],axis=0))
r=d[:,None]*[235/300,7974/300]
for depth in [0,1,5]:
 for sig in [.2,1,5]:
  R=r*np.hypot(1,rng.normal(size=r.shape)*depth)
  bound=v**2+rng.normal(size=r.shape)**2*sig**2<1774*np.stack([ab,m.sum(1)],1)/R
  print(depth,sig,*bound.mean(0),bound.all(1).mean())
