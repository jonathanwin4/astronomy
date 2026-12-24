import csv,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,spline_filter
from scipy.optimize import least_squares
refs=[r for r in csv.DictReader(open('cache/pd4ref.csv')) if r['ruwe'] and float(r['phot_g_mean_mag'])<19.1 and float(r['phot_g_mean_mag'])>17 and float(r['ruwe'])<1.2 and abs(float(r['dec'])-.303153)<.027 and abs(float(r['ra'])-129.361335)<.027 and abs(float(r['dec'])-.303153)<.027]
refs.sort(key=lambda r:abs(float(r['ra'])-129.361335))
Y,X=np.mgrid[-9:10,-9:10]
def fit(a,b,s):
 t=a[8:-8,8:-8];p=spline_filter(b)
 def ps(x,y):return map_coordinates(p,[Y+17-y,X+17-x],order=3,prefilter=False)
 def res(z):
  x,y,f,c=z[:4];r=t-f*ps(x,y)-c
  if len(z)>4:r-=f*z[6]*ps(x+z[4],y+z[5])
  return r.ravel()
 one=least_squares(res,[0,0,1,0],bounds=([-6,-6,0,-1],[6,6,4,1]))
 best=min((least_squares(res,[*one.x,4*np.cos(k),4*np.sin(k),.2],bounds=([-7,-7,0,-1,-6,-6,0],[7,7,4,1,6,6,1]),max_nfev=70) for k in np.arange(0,6.28,1.0472)),key=lambda a:a.cost)
 x,y,q=best.x[4:]
 return np.round([-x*s,y*s,np.hypot(x,y)*s,q,1-best.cost/one.cost,np.sqrt(2*one.cost/361),np.sqrt(2*best.cost/361)],4)
for rel in [2,3]:
 data,h=fits.getdata('cache/pd4repeat'+str(rel),header=True)
 sky=WCS(h).celestial
 print(rel,h.get('DATE-OBS'),h.get('MJD-OBS'))
 for im,band in zip(data,h['BANDS'][:2]):
  stamps=[]
  for r in refs:
   x,y=np.rint(sky.all_world2pix([[float(r['ra']),float(r['dec'])]],0)[0]).astype(int)
   b=im[y-17:y+18,x-17:x+18].astype(float)
   if b.shape!=(35,35):continue
   b-=np.nanmedian(b);b/=np.nanmax(b[12:23,12:23]);stamps.append(b)
  for i,b in enumerate(stamps[1:]):
   if np.isfinite(b).all():print(rel,band,i,fit(stamps[0],b,.168))
