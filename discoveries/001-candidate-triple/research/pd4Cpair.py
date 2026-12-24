from pd4Cprofiles import sets,files,freq,np,csv
from scipy.optimize import least_squares
def signal(h,z):
 sep,q,pa=z
 d=sep*np.cos(h-np.deg2rad(pa))/58.93
 F=1+q*np.exp(-1j*d[:,None]*freq)
 return np.c_[np.log(abs(F[:,1:]/F[:,0,None])),np.angle(F[:,1:]*(F[:,0,None].conj()**np.arange(2,6)))]
def features(a):return np.c_[a[:,2:6]-a[:,1,None],a[:,6:10]]
def centered(a):return a-a.mean(0)
S=np.median([features(a).std(0) for a in sets[1:]],0)
def best(h,Y):
 def fun(z):return (centered(Y-signal(h,z))/S).ravel()
 return min([least_squares(fun,[sep,.035,pa],bounds=([5,.00001,-720],[240,.95,720]),max_nfev=55) for sep in [65,160] for pa in range(0,360,60)],key=lambda r:r.cost).x
def evaluate(a,add=None):
 h=np.deg2rad(a[:,0]);Y=features(a)
 if add is not None:Y+=signal(h,add)
 z=best(h,Y);z[2]%=360
 idx=np.argsort(a[:,-1]);fold=np.zeros(len(h),int);fold[idx]=np.arange(len(h))*4//len(h)
 e0=e1=0;Z=[]
 for i in range(4):
  tr=fold!=i;k=~tr
  v=best(h[tr],Y[tr]);v[2]%=360;Z.append(v)
  R=Y-signal(h,v)
  e0+=np.sum(((Y[k]-Y[tr].mean(0))/S)**2)
  e1+=np.sum(((R[k]-R[tr].mean(0))/S)**2)
 return z,1-e1/e0,np.array(Z)
if __name__=='__main__':
 for i,a in enumerate(sets):
  z,gain,F=evaluate(a)
  print('star',i,len(a),z.round(4),round(gain,4),flush=True)
  if i==0: print('folds',F.round(4))
 for z in [[100,.03,146],[150,.05,146],[60,.1,146]]:
  for i,a in enumerate(sets[1:],1):
   p,gain,F=evaluate(a,z)
   print('inject',z,i,p.round(4),round(gain,4),flush=True)
