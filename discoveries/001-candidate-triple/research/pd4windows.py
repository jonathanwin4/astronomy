from pd4variation import *
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
def night(ds):
 x=ds[0]['x'];W=np.array([d['e']*(d['m']==0) for d in ds]);wt=W.sum(0)
 y=(W*np.nan_to_num([d['y'] for d in ds])).sum(0)/np.maximum(wt,1e-15)
 return x,y,wt
def fit(ds,l,h,inject=0):
 pairs=[night(ds[4:6]),night(ds[6:8])]

 x,y,w=pairs[0];_,t,u=pairs[1];j=(x>l)&(x<h)&(w>0)&(u>0)&(np.roll(u,1)>0)&(np.roll(u,-1)>0)
 X=x[j];Y=y[j];z1=(X-l)/(h-l)
 e=(1/w[j]+(np.median(Y)/np.median(t[j]))**2/u[j])**-.5
 # Use a fixed symmetric derivative with variance weighting to avoid smoothing bias.
 scale=np.median(Y)/np.median(t[j]);mean=(t*scale+y)/2
 grad=np.gradient(gaussian_filter1d(mean,.8),x)[j]*X/299792.458
 if inject:
  y= y.copy();y[j]-=inject*grad
 D=np.array([mean[j],mean[j]*z1,1+0*z1,z1,grad]).T*e[:,None]
 v0,res,*_=np.linalg.lstsq(D,(scale*t[j]-Y)*e,rcond=None)
 return v0[-1],np.sqrt(np.linalg.inv(D.T@D)[-1,-1]*max(1,res[0]/(len(X)-5)))
def windows(rs,zs):
 out=[]
 for ds,regions in [(rs,[(6670,6850),(7000,7170),(7370,7570)]),(zs,[(7790,8050),(8130,8350),(8410,8750),(8800,9010)])]:
  for l,h in regions:out.append(fit(ds,l,h))
 return np.array(out).T
def estimates(rs,zs):
 x,e=windows(rs,zs)
 return [avg(x,e)[0],avg(x[3:],e[3:])[0]]
x,e=windows(rs,zs)
print('windows',x.round(2),e.round(2),'combined',avg(x,e))
print('leave one out',[round(float(avg(np.delete(x,i),np.delete(e,i))[0]),2) for i in range(7)])
print('within night pair null tests')
for i in [4,6]:
 def split(d):return d[:4]+[d[i],d[i],d[i+1],d[i+1]]
 xx,ee=windows(split(rs),split(zs));print(i,avg(xx,ee*np.sqrt(2)))
print('independent pairs')
for i in [4,5]:
 def pair(d):return d[:4]+[d[i],d[i],d[i+2],d[i+2]]
 xx,ee=windows(pair(rs),pair(zs));print(i,avg(xx,ee*np.sqrt(2)))
