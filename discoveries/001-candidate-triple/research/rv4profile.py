from rv4decomp import *
from scipy.optimize import minimize_scalar
for T in [7500,8000,8500]:
 x,y=model(T)
 print('velocity trial',T)
 for n in (5,6):
  for width in (60,100,130):
   pieces=[]
   for l in lines:
    j=mask&(abs(w-l)<width)
    u=w[j]-l;sig=np.sqrt(iv[j])
    terms=np.array([u*0+1,u,u*u,M[n,'all'][j]]).T*sig[:,None]
    Q=np.linalg.qr(terms)[0]
    def resid(a,Q=Q):return a-Q@(Q.T@a)
    pieces.append((w[j],resid(f[j]*sig),sig,resid))
   def stat(v):
    b=np.hstack([resid(np.interp(a,x*(1+.00028+v/c),y)*sig) for a,obs,sig,resid in pieces])
    obs=np.hstack([obs for a,obs,sig,resid in pieces])
    return -max(0,obs@b)**2/(b@b)
   grid=np.arange(-500,501,5);chi=np.array([stat(t) for t in grid])
   print(n,width,grid[np.argmin(chi)],grid[chi<chi.min()+1][[0,-1]],round(float(chi.min()),2),round(float(stat(60)-chi.min()),2))
for n in (5,6):
 k='nactive';res=rv(n,k,bands)
 print('leave one out',n,k,res,[float(rv(n,k,bands[:i]+bands[i+1:])[0]) for i in range(7)])
for l in [4862.68,6564.614]:
 for bs in [0,2,3]:
  sub=s.copy();sub['flux']=f-bs*da[8000]
  print('line',l,bs,line(sub,l,12))
for ma,mb,mc in [(.15,.595,.55),(.25,.6,.6),(.3,.8,.7)]:
 p=3.338681;fr=mb/(ma+mb)
 mu=np.array([[4.463868,-29.672406],[4.78028,-29.60687],[4.592387,-29.44222]])
 vt=np.linalg.norm(mu[2]-(1-fr)*mu[0]-fr*mu[1])*4.74047/p
 cap=np.sqrt(1774*(ma+mb+mc)/8000-vt**2)
 inner=np.sqrt(1774*(ma+mb)/235-.459**2)
 print(ma,mb,mc,'outer',vt,cap,'inner',inner,'A-C max',cap+fr*inner)
