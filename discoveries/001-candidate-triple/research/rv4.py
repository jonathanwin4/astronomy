from pd4s import *
from scipy.optimize import least_squares,minimize_scalar
c=299792.458
full=fits.open('cache/nov-rv4full')
def line(spec,l,window=12,degree=1):
 x=10**spec['loglam'].astype(float)-l
 m=(abs(x)<window)&(spec['ivar']>0)
 x,y,e=x[m],spec['flux'][m].astype(float),np.sqrt(spec['ivar'][m].astype(float))
 def res(p):
  u,amp,sig=p[:3]
  return (np.polyval(p[3:],x)+amp*np.exp(-.5*((x-u)/sig)**2)-y)*e
 a=least_squares(res,[.5,max(y)-np.median(y),l*.00022]+[0]*degree+[np.median(y)],bounds=([-2,0,l*.00013]+[-np.inf]*(degree+1),[2,30,l*.0005]+[np.inf]*(degree+1)))
 err=np.sqrt(np.diag(np.linalg.pinv(a.jac.T@a.jac)))*max(1,np.sqrt(2*a.cost/(len(x)-len(a.x))))
 return np.round([a.x[0]*c/l,err[0]*c/l,a.x[1],err[1],a.x[2],2*a.cost/(len(x)-len(a.x))],2)
def template(n,k='active.ha'):
 a=fits.getdata('cache/nov-rv4m%d.%s.na.k'%(n,k))[0]
 return 3825+np.arange(len(a))*.1,a
def rv(n,k,limits):
 tw,tf=template(n,k)
 masks=[]
 for lo,hi in limits:
  m=(w>lo)&(w<hi)&(iv>0)&(s['and_mask']==0)&(s['sky']<150)
  x=w[m];z=(x-x.mean())/100
  masks.append((x,z,f[m],np.sqrt(iv[m])))
 def chi(v):
  total=0
  for x,z,y,e in masks:
   t=np.interp(x/(1+v/c),tw,tf)
   D=np.array([t,t*z,1+0*z,z]).T*e[:,None]
   total+=np.linalg.lstsq(D,y*e,rcond=None)[1][0]
  return total
 a=minimize_scalar(chi,bounds=(-130,150),method='bounded')
 red=a.fun/(sum(len(b[0]) for b in masks)-4*len(masks)-1)
 return np.round([a.x,np.sqrt(2*max(1,red)/(chi(a.x+1)+chi(a.x-1)-2*a.fun)),red],2)
bands=[(6650,6860),(6980,7200),(7370,7580),(7750,8070),(8100,8350),(8410,8800),(8800,9020)]
if __name__=='__main__':
 for l in (6564.61,4862.68,4341.68):
  print(l,[line(s,l,j).tolist() for j in (9,12,17,23)])
  if l>4800:print('exposures',[line(a.data,l).tolist() for a in (full[8:] if l>6000 else full[4:8])])
 for n in range(3,8):
  for k in ['active.ha','all','nactive']:
   print(n,k,rv(n,k,bands))
 for l in bands:print(l,rv(5,'active.ha',[l]))
