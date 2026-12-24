import csv,numpy as np
from scipy.optimize import least_squares
def vec(z):return np.fromstring(z.strip('()'),sep=',')
D=[]
for r in csv.DictReader(open('cache/pd4C2EPOCH_IMAGE')):
 a=vec(r['af19_samples']);sizes=vec(r['n_samp_al'])[1:].astype(int)
 if sum(sizes)!=len(a):continue
 widths=[]
 for b in np.split(a,np.cumsum(sizes)[:-1]):
  if len(b)<9 or not np.isfinite(b).all() or max(b)<=0:continue
  q=np.arange(len(b))-b.argmax();b=b/b.max()
  fit=least_squares(lambda z:z[0]*np.exp(-.5*((q-z[1])/z[2])**2)+z[3]-b,[1.,0.,1.,.02],bounds=([0,-1,.3,-.3],[2,1,3,.4]))
  widths.append(fit.x[2])
 if len(widths)>=5:D.append([np.deg2rad(np.nanmedian(vec(r['scan_pos_angle']))),np.median(widths),float(r['ccd_row'])])
D=[d for d in D if np.isfinite(d).all()];print(len(D))
h,y,k=np.array(D).T
for j in [np.ones(len(h),bool),np.arange(len(h))%2==0,np.arange(len(h))%2==1]:
 x=np.c_[np.cos(2*h),np.sin(2*h),np.ones(len(h))]
 b=np.linalg.lstsq(x[j],y[j],rcond=None)[0];print('mean width pixels, amplitude, PA, residual scatter',b[2],np.hypot(*b[:2]),np.degrees(np.arctan2(b[1],b[0]))/2%180,np.std((y-x@b)[j]))
