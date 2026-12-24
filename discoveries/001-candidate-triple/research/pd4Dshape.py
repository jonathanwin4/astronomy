exec(open('pd4Cshape.py').read().split('for rel in')[0])
from scipy.ndimage import shift,laplace
import csv
def proj(a,b,r,pa):
 def ps(x,y):return shift(b,(y,x),order=3)[4:-4,4:-4]
 def loss(z):return (a[4:-4,4:-4]-z[2]*ps(*z[:2])-z[3]).ravel()
 z=least_squares(loss,[0,0,1,0],bounds=([-2,-2,0,-.3],[2,2,3,.3]))
 x,y,f,_=z.x
 p=ps(x,y)
 dx=ps(x+.25,y)+ps(x-.25,y)-2*p
 dy=ps(x,y+.25)+ps(x,y-.25)-2*p
 xy=ps(x+.25,y+.25)-ps(x-.25,y+.25)-ps(x+.25,y-.25)+ps(x-.25,y-.25)
 q=np.linalg.qr(np.c_[z.jac,dx.ravel(),dy.ravel(),xy.ravel()])[0]
 def clean(d):return d-q@(q.T@d)
 theta=np.deg2rad(pa);d=clean((f*ps(x-r*np.sin(theta),y+r*np.cos(theta))).ravel())
 return (z.fun@d)/(d@d)
o=open('pd4Dshape.csv','w',newline='');w=csv.writer(o);w.writerow('release band target template sepPA signed_ratio injected_ratio'.split())
for rel,band in [(2,'g'),(3,'g'),(3,'r')]:
 data,h=fits.getdata('cache/pd4repeat'+str(rel),header=True)
 sky=WCS(h).celestial;im=data[h['BANDS'].index(band)]
 stamps=[]
 for r in refs:
  x,y=np.rint(sky.all_world2pix([[float(r['ra']),float(r['dec'])]],0)[0]).astype(int)
  a=im[y-9:y+10,x-9:x+10].astype(float)
  if a.shape!=(19,19) or not np.isfinite(a).all():continue
  a-=np.median(a);stamps.append(a/a.max())
 for sep,pa,ratio in [(196,p,.0158) for p in [140,320,50,230]]:
  r=sep/168;theta=np.deg2rad(pa)
  out=[]
  for i,a in enumerate(stamps):
   ai=a+ratio*shift(a,(r*np.cos(theta),-r*np.sin(theta)))
   v=[]
   for j,b in enumerate(stamps[1:],1):
    if j==i:continue
    z=[proj(u,b,r,pa) for u in (a,ai)]
    w.writerow([rel,band,i,j,str(sep)+'_'+str(pa),*z]);v.append(z)
   out.append(np.median(v,0))
  a=np.array(out)
  print(rel,band,sep,'C',a[0,0].round(4),'controls',a[1:,0].round(4),'injected',a[1:,1].round(4))
o.close()
