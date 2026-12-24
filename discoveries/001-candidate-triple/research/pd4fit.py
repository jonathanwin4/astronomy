import csv,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,spline_filter
from scipy.optimize import least_squares
refs=[r for r in csv.DictReader(open('cache/pd4ref.csv')) if r['ruwe'] and float(r['phot_g_mean_mag'])<19.1 and abs(float(r['ra'])-129.361335)<.016 and abs(float(r['dec'])-.303153)<.016]
refs.sort(key=lambda r:abs(float(r['ra'])-129.361335))
Y,X=np.mgrid[-6:7,-6:7]
def fit(a,b,s):
 t=a[6:-6,6:-6];p=spline_filter(b)
 def ps(x,y):return map_coordinates(p,[Y+12-y,X+12-x],order=3,prefilter=False)
 def res(z):
  x,y,f,c=z[:4];r=t-f*ps(x,y)-c
  if len(z)>4:r-=f*z[6]*ps(x+z[4],y+z[5])
  return r.ravel()
 one=least_squares(res,[0,0,1,0],bounds=([-3,-3,0,-1],[3,3,4,1]))
 best=min((least_squares(res,[*one.x,3*np.cos(k),3*np.sin(k),.2],bounds=([-4,-4,0,-1,-6,-6,0],[4,4,4,1,6,6,1]),max_nfev=70) for k in np.arange(0,6.28,1.0472)),key=lambda a:a.cost)
 x,y,q=best.x[4:]
 return np.round([-x*s,y*s,np.hypot(x,y)*s,q,1-best.cost/one.cost,np.sqrt(2*one.cost/169),np.sqrt(2*best.cost/169)],4)
out=open('pd4fits.csv','w',newline='');w=csv.writer(out);w.writerow('band target template east north sep ratio fraction_SSE_removed rms1 rms2'.split())
for band in ['Lz','Lr','Lg','Pi','Pz','Py','Pr','Pg']:
 ls=band[0]=='L';s=.262 if ls else .25
 im,h=fits.getdata('cache/nov-pd4'+('ls-dr10' if ls else 'ps'+band[1]+'im'),header=True)
 if ls:im=im['grz'.index(band[1])]
 sky=WCS(h).celestial
 stamps=[]
 for r in refs:
  x,y=np.rint(sky.all_world2pix([[float(r['ra']),float(r['dec'])]],0)[0]).astype(int)
  b=im[y-12:y+13,x-12:x+13].astype(float)
  b-=np.nanmedian(b);b/=np.nanmax(b[9:16,9:16]);stamps.append(b)
 for i,a in enumerate(stamps):
  for j,b in enumerate(stamps):
   if j==0 or j==i or not np.isfinite(a+b).all():continue
   z=fit(a,b,s);w.writerow([band,i,j,*z])
   if i==0:print(band,i,j,z)
 out.flush()
print([r['source_id'] for r in refs])
