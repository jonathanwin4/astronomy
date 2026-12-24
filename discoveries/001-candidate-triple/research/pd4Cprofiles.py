import csv,glob,numpy as np
from pathlib import Path
def arr(r,k):return np.array([float(v or 'nan') for v in r[k][1:-1].split(',')])
freq=np.arange(1,6)*2*np.pi/18
def extract(fn):
 visits=[]
 for r in csv.DictReader(open(fn)):
  if r['source_id'] not in [Path(fn).name[4:],'3078230931087078016']:raise ValueError(fn)
  if list(arr(r,'n_samp_al')[1:])!=[12]+[18]*8:continue
  a=arr(r,'af19_samples')[12:].reshape(8,18)-arr(r,'background')[2:,None]
  j=np.isfinite(a).all(1)&(a.max(1)>1000)&(np.abs(a.argmax(1)-8.5)<3)
  if j.sum()<5:continue
  ang=arr(r,'scan_pos_angle')[2:];h=np.median(ang[np.isfinite(ang)]) if np.isfinite(ang).any() else np.nan
  if not np.isfinite(h):continue
  a=a[j];a/=a.sum(1)[:,None]
  ft=a@np.exp(-1j*np.outer(np.arange(18),freq))
  vis=np.log(abs(ft))
  phase=np.angle(ft[:,1:]*(ft[:,0,None].conj()**np.arange(2,6)))
  visits.append([h,*np.median(vis,0),*np.median(phase,0),float(r['transit_id'])])
 return np.array(visits)
def harmon(h,Y,k):
 X=np.array([np.cos(k*h),np.sin(k*h),np.ones(len(h))]).T
 return np.linalg.lstsq(X,Y,rcond=None)[0]
files=['cache/pd4C2EPOCH_IMAGE']+sorted(glob.glob('cache/Cref*'))
sets=[]
for fn in files:
 a=extract(fn)
 if len(a)<12:raise ValueError(fn)
 sets.append(a)
 h=np.deg2rad(a[:,0])
 b=harmon(h,a[:,1:6],2)
 d=harmon(h,a[:,6:10],3)
 print(fn,len(h),'mean',b[2,2].round(4),'amp',np.hypot(*b[:2,2]).round(4),'axis',round(np.rad2deg(np.arctan2(-b[1,2],-b[0,2]))/2%180,1),'skew',np.round(d[:2,1],4))
 if len(sets)==1:print(b,d)
