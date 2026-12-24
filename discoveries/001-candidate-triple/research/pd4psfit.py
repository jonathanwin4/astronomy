import csv,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,spline_filter
from scipy.optimize import least_squares
refs=[r for r in csv.DictReader(open('cache/pd4ref.csv')) if r['ruwe'] and float(r['phot_g_mean_mag'])<19.1 and float(r['phot_g_mean_mag'])>17 and float(r['ruwe'])<1.2 and abs(float(r['dec'])-.303153)<.027 and abs(float(r['ra'])-129.361335)<.027 and abs(float(r['dec'])-.303153)<.027]
refs.sort(key=lambda r:abs(float(r['ra'])-129.361335))
import glob,warnings
from scipy.ndimage import shift
warnings.filterwarnings('ignore',category=UserWarning)
Y,X=np.mgrid[-8:9,-8:9]
def fit(t,b,q):
 p=spline_filter(b)
 def ps(x,y):return map_coordinates(p,[Y+17-y,X+17-x],order=3,prefilter=False)
 def res(z):
  x,y,f,c=z[:4];r=t[9:-9,9:-9]-f*ps(x,y)-c
  if len(z)>4:r-=f*q*ps(x+z[4],y+z[5])
  return r.ravel()
 one=least_squares(res,[0,0,1,0],max_nfev=35)
 best=least_squares(res,[one.x[0]-q/(1+q),one.x[1]+3*q/(1+q),one.x[2]/(1+q),one.x[3],1,-3],max_nfev=45)
 return [-250*best.x[4],250*best.x[5],1-best.cost/one.cost]
with open('pd4psfits.csv','w',newline='') as file:
 w=csv.writer(file);w.writerow('band mjd ref snr east north improvement injectedE injectedN injGain singleE singleN singleGain'.split())
 for fn in sorted(glob.glob('cache/rings*.wrp.[gr].*.fits')):
  band=fn.split('.wrp.')[1][0];q=1.98 if band=='g' else .59
  im,h=fits.getdata(fn,header=True);sky=WCS(h);st=[]
  for r in refs:
   x,y=np.rint(sky.all_world2pix([[float(r['ra']),float(r['dec'])]],0)[0]).astype(int)
   b=im[y-17:y+18,x-17:x+18].astype(float);b-=np.nanmedian(b)
   peak=np.nanmax(b[12:23,12:23]);sn=peak/(1.4826*np.nanmedian(abs(b)))
   if np.isfinite(b).all() and sn>10:st.append((b/peak,sn))
   else:st.append(None)
  if not st[0]:continue
  ix=sorted([i for i in range(1,len(st)) if st[i]],key=lambda i:-st[i][1])
  for i in ix[:3]:
   if len(ix)<2:continue
   b=st[i][0];a=st[ix[0] if i!=ix[0] else ix[1]][0]
   pair=a+q*shift(a,[-2.98,.994])
   w.writerow([band,h['MJD-OBS'],i,st[0][1],*fit(st[0][0],b,q),*fit(pair,b,q),*fit(a,b,q)])
  file.flush()
