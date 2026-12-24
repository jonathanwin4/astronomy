import numpy as np
from scipy.optimize import least_squares
exec(open('pd4Cmotion.py').read().split('for x in [X,')[0])
X=np.c_[X,np.ones(len(t))]
def bias(z,sig):
 sep,q,pa=z;d=sep*np.cos(h-np.deg2rad(pa))
 u=d*0
 for _ in range(10):
  f=q*np.exp((2*u*d-d*d)/(4*sig**2));u=d*f/(1+f)
 return u
def res(b,k):
 z=y-b;return z-X@np.linalg.lstsq(X[k],z[k],rcond=None)[0]
def rms(y):return np.mean(y*y)**.5
def cv(b):return rms(np.concatenate([res(b,g!=i)[g==i] for i in G]))
K=g>0
print('single',cv(0))
print('3rd',fit(np.c_[X,H],K)[-2:])
z=[196.456,.0158,140.417]
for sig in [35,45,55,65]:
 b=bias(z,sig)
 print('sigma',sig,'fixed,reverse',cv(b),cv(-b),'3rd',np.linalg.lstsq(np.c_[X,H],b,rcond=None)[0][-2:])
 best=least_squares(lambda x:res(bias(x,sig),K),z,bounds=([10,.001,100],[400,.3,180]))
 print('free',best.x,rms(best.fun))
for sig in [45]:
 for bg in [0,1]:
  def predict(z):
   sep,q,pa=z;pa=np.deg2rad(pa)
   e=sep*np.sin(pa)-4.5924*t*bg;n=sep*np.cos(pa)+29.4422*t*bg
   return bias([np.hypot(e,n),q,np.rad2deg(np.arctan2(e,n))],sig)
  def solve(k):
   return min([least_squares(lambda z:res(predict(z),k)[k],[r,.02,pa],bounds=([10,.0001,-720],[350,.3,720]),max_nfev=80) for pa in [25,145,265] for r in [100,200]],key=lambda r:r.cost).x
  print('background',bg,'fit',solve(K),'CV',rms(np.concatenate([res(predict(solve(g!=i)),g!=i)[g==i] for i in G])))
