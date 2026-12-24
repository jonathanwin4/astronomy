exec(open('pd4Dorbit.py').read().split("print('null,")[0])
from itertools import product
# fixed 0.16 Msun circular companion. All selection inside each training fold
def grid(sign):
 configs=np.array(list(product(np.arange(80,241,20),np.arange(0,360,10),[.01,.016,.022,.03,.04],sign)))
 sep,pa,q,sense=configs.T
 rate=360*sense/np.sqrt((sep*.29952)**3/.834)
 d=sep[:,None]*np.cos(h-np.deg2rad(pa[:,None]+rate[:,None]*t))
 u=0
 for _ in range(6):
  f=q[:,None]*np.exp((2*u*d-d*d)/(4*45**2));u=d*f/(1+f)
 R=y-u+.16/.834*d
 V=np.array([signal(hi,[a,b,c+r*ti]) for a,b,c,r in zip(sep,q,pa,rate)])
 W=(Y-V)/S
 out=[]
 for jj in np.array_split(ti.argsort(),4):
  test=(t>=ti[jj].min()-.001)&(t<=ti[jj].max()+.001)
  # assign all transits via contiguous time cut points
  cuts=[(ti[i[-1]]+ti[j[0]])/2 for i,j in zip(np.array_split(ti.argsort(),4)[:-1],np.array_split(ti.argsort(),4)[1:])]
  test=np.digitize(t,cuts)==len(out)
  train=~test;im=~np.isin(np.arange(len(ti)),jj)
  E=R-(R[:,train]@np.linalg.pinv(X[train]).T)@X.T
  D=W-W[:,im].mean(1)[:,None,:]
  base=(Y-Y[im].mean(0))/S
  def resid(L):return y-L@np.linalg.lstsq(L[train],y[train],rcond=None)[0]
  score1=np.mean(E[:,train]**2,axis=1)/np.mean(resid(X)[train]**2)
  score2=np.mean(D[:,im]**2,axis=(1,2))/np.mean(base[im]**2)
  k=np.argmin(score1+score2)
  out.append([sum(E[k,test]**2),sum(resid(np.c_[X,H])[test]**2),np.sum(D[k,jj]**2),np.sum(base[jj]**2)])
  print('selected',configs[k])
 a,b,c,d=np.sum(out,axis=0)
 print(sign,'astro,empirical,improvement images',np.sqrt(a/len(t)),np.sqrt(b/len(t)),1-c/d)
grid([0]);grid([-1,1])
