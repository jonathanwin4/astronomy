import numpy as np,zipfile,io
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import BoxLeastSquares
from scipy.ndimage import median_filter
from scipy.optimize import brentq
P=np.loadtxt('pd4periods.txt')[2]
rng=np.random.default_rng(42)
for n in [61,34,88]:
 z=zipfile.ZipFile('cache/nov-x4cut'+str(n));a=fits.open(io.BytesIO(z.read(z.namelist()[0])))
 d=a[1].data;Y,X=np.indices((5,5));bg=np.nanmedian(d['FLUX'][:,:,:2],axis=(1,2))
 pos=WCS(a[2].header).all_world2pix([[129.361335,.303153],[129.354045,.301482]],0)
 for k,(x0,y0) in enumerate(pos):
  u=np.exp(-((X-x0)**2+(Y-y0)**2)/.65)
  t=d['TIME'];y=np.sum((d['FLUX']-bg[:,None,None])*u,axis=(1,2));j=(d['QUALITY']==0)&np.isfinite(t+y)
  t=t[j].astype(float);y=y[j].astype(float)
  y-=median_filter(y,size=int(1.4*P/np.median(np.diff(t)))|1)
  sig=1.4826*np.median(abs(y-np.median(y)));j=abs(y-np.median(y))<8*sig;t=t[j];y=y[j]
  if n==61 and k==0:
   def test(f):return BoxLeastSquares(t,f,dy=sig).power([P],[.02,.04,.065],objective='snr')
   b=test(y);tc=b.transit_time[0];dur=b.duration[0]
   print('center duration',tc,dur,b.depth_snr)
   blocks=np.array_split(y,round((t[-1]-t[0])/.12))
   null=[test(np.concatenate([blocks[i] for i in rng.permutation(len(blocks))])).depth_snr[0] for _ in range(500)]
   print('null >= observed',sum(null>=b.depth_snr[0]),np.percentile(null,[50,95,99]))
  j=np.abs((t-tc+P/2)%P-P/2)<dur/2
  cycles=np.rint((t[j]-tc)/P)
  vals=[np.mean(y[j][cycles==i]) for i in np.unique(cycles)]
  print(n,k,'depth, white err',np.round([-y[j].mean(),sig/np.sqrt(sum(j))],3),'negative',sum(np.array(vals)<0),len(vals),'median',round(np.median(vals),3))
r=np.genfromtxt('PD004-epochs.csv',delimiter=',',names=True)
phase=2*np.pi*(r['mjd']-56999.5-tc)/P
e=np.hypot(r['err'],1.5);y=r['velocity']-r['control_median']
for cols in [[np.ones(8),np.sin(phase),np.cos(phase)],[np.ones(8),np.sin(phase)]]:
 D=np.array(cols).T;v=np.linalg.lstsq(D/e[:,None],y/e,rcond=None)[0]
 print('fit',v,'chi2',sum(((D@v-y)/e)**2))
for ma in [.15,.2,.33]:
 for inc in [90,45,15,5]:
  mass=brentq(lambda x:(x*np.sin(np.radians(inc)))**3/(x+ma)**2-1.03615e-7*P*6.22265**3,0,2)
  print(ma,inc,round(mass*1047.35,1))
