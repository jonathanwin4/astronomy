import numpy as np,zipfile,io
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import LombScargle
for n in [34,61,88]:
 z=zipfile.ZipFile('cache/nov-x4cut'+str(n));a=fits.open(io.BytesIO(z.read(z.namelist()[0])))
 w=WCS(a[2].header);print(n,w.all_world2pix([[129.361335,.303153],[129.354045,.301482]],0))
 d=a[1].data;print(np.nanmedian(d['FLUX'],axis=0).round(1))
 from scipy.ndimage import median_filter
 pos=w.all_world2pix([[129.361335,.303153],[129.354045,.301482]],0)
 Y,X=np.indices((5,5));bg=np.nanmedian(d['FLUX'][:,:,:2],axis=(1,2))
 for k in [0,1,2]:
  if k==2:
   r=fits.getdata('cache/nov-x4tess'+str(n));t,y=r['TIME'],r['FLUX'];j=np.isfinite(t+y)
  else:
   x0,y0=pos[k];u=np.exp(-((X-x0)**2+(Y-y0)**2)/.65)
   t=d['TIME'];y=np.sum((d['FLUX']-bg[:,None,None])*u,axis=(1,2));j=(d['QUALITY']==0)&np.isfinite(t+y)
  t=t[j].astype(float);y=y[j].astype(float)
  y-=median_filter(y,size=int(.95/np.median(np.diff(t)))|1)
  j=np.abs(y)<7*1.4826*np.median(abs(y));t=t[j];y=y[j]
  ls=LombScargle(t,y);f,p=ls.autopower(minimum_frequency=1,maximum_frequency=5,samples_per_peak=12)
  print('period',n,k,len(t),round(1/f[p.argmax()],5),round(p.max(),5),'trial powers',ls.power(1/np.loadtxt('pd4periods.txt')).round(5))
