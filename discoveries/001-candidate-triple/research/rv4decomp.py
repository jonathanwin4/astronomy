from rv4wd import *
from scipy.ndimage import gaussian_filter1d
lines=[4102.89,4341.68,4862.68,6564.61]
mask=(w>3900)&(w<8900)&(s['and_mask']==0)&(s['sky']<150)
for lo,hi in [(6850,7000),(7160,7350),(7580,7760),(8110,8160),(5880,5905),(3960,3980),(3928,3945)]:mask&=(w<lo)|(w>hi)
for l in lines:mask &=abs(w-l)>6
da={}
for t in range(6000,11001,500):
 x,y=model(t)
 z=gaussian_filter1d(np.interp(w,x*(1+.00028+60/c),y),.9)
 da[t]=z/z[np.argmin(abs(w-5400))]
def md(n,k):
 x,y=template(n,k)
 return np.interp(w,x*(1+39/c),y)
M={(n,k):md(n,k) for n in range(3,8) for k in ['all','active.ha','nactive']}
out=[]
for t,z in da.items():
 bb=w**-5/np.expm1(1.438777e8/w/t);bb/=bb[np.argmin(abs(w-5400))]
 for typ,b in [('DA',z),('smooth',bb),('M',bb*0)]:
  for k,m in M.items():
   d=np.array([m,b]).T
   e=np.sqrt(iv[mask])
   coef,r=nnls(d[mask]*e[:,None],f[mask]*e)
   out.append((r*r/mask.sum(),typ,t,*k,*coef))
with open('rv4grid.csv','w',newline='') as g:
 wr=csv.writer(g);wr.writerow(['weighted_ms','model','temperature','subtype','activity','scale_M','scale_blue']);wr.writerows(sorted(out))
for typ in ['DA','smooth','M']:
 a=min(x for x in out if x[1]==typ);print(typ,a)
 print('8000',min(x for x in out if x[1]==typ and x[2]==8000))
print('N',mask.sum())
for T in (7000,8000,9000):
 for n in [4,5,6]:
  test=[]
  for l in lines:
   j=mask&(abs(w-l)<100);x=w[j]-l;sig=np.sqrt(iv[j]);m=M[n,'all'][j]
   d=np.array([x*0+1,x,x*x,m,da[T][j]]).T*sig[:,None]
   a,_,_,_=np.linalg.lstsq(d,f[j]*sig,rcond=None)
   err=np.sqrt(np.linalg.inv(d.T@d)[-1,-1]*max(1,np.sum((d@a-f[j]*sig)**2)/(j.sum()-5)))
   test.append([round(float(a[-1]),2),round(float(err),2)])
  print(T,n,test)
