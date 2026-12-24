from rv4 import *
import csv,os
from scipy.interpolate import CubicSpline
from scipy.optimize import curve_fit
co=fits.open('cache/nov-rv4coadd')
def read(k):
 a='cache/nov-rv4'+k
 if not os.path.isfile(a+'.npz'):
  with fits.open(a) as d:
   i=np.where(d['FIBERMAP'].data['TARGETID']==39627792937126884)[0][0]
   np.savez(a+'.npz',x=d['WAVELENGTH'].data,y=d[0].data[i],e=d['IVAR'].data[i],m=d['MASK'].data[i],hc=d[0].header['HELIOCOR'])
 return np.load(a+'.npz')
def relative(arm,frame):
 x,y,e,m=[frame[q].astype(float) for q in ['x','y','e','m']]
 tw=co[arm+'_WAVELENGTH'].data
 tf=co[arm+'_FLUX'].data[220]
 sel=(m==0)&(e>0)
 use=[]
 for lo,hi in ([(6670,6850),(7000,7170),(7370,7570)] if arm=='R' else [(7790,8050),(8130,8350),(8410,8750),(8800,9010)]):
  j=sel&(x>lo)&(x<hi)
  u=(x[j]-lo)/(hi-lo)
  use.append((x[j],u,y[j],np.sqrt(e[j])))
 spline=CubicSpline(tw,tf)
 def score(v):
  r=0
  for a,u,b,g in use:
   t=spline(a/(1+v/c))
   r+=np.linalg.lstsq(np.array([t,t*u,np.ones(len(t)),u]).T*g[:,None],b*g,rcond=None)[1][0]
  return r
 a=minimize_scalar(score,bounds=(-35,35),method='bounded')
 return [a.x,np.sqrt(2/(score(a.x+1)+score(a.x-1)-2*a.fun))]
def ha(frame):
 x,y,e,m=[frame[q].astype(float) for q in ['x','y','e','m']]
 j=(abs(x-6564.614)<12)&(e>0)&(m==0)
 p,co=curve_fit(lambda x,a,d,u,h,k:a+d*x+h*np.exp(-.5*((x-u)/k)**2),x[j]-6564.614,y[j],sigma=e[j]**-.5,p0=[5,0,.6,8,1],absolute_sigma=True,bounds=([-20,-2,-2,0,.25],[50,2,2,80,4]))
 return [p[2]*c/6564.614,np.sqrt(co[2,2])*c/6564.614]
out=open('PD004-lines.csv','w',newline='')
writer=csv.writer(out);writer.writerow('expid Halpha errHa R_rel errR Z_rel errZ'.split())
for r in csv.DictReader(open('PD004-epochs.csv')):
 vals=[]
 for arm in 'rz':
  k=arm+'8-'+r['expid'].zfill(8)
  if not os.path.exists('cache/nov-rv4'+k):vals+=[np.nan]*(4 if arm=='r' else 2);continue
  frame=read(k)
  if arm=='r':vals.extend(ha(frame))
  vals.extend(relative(arm.upper(),frame))
 row=[r['expid']]+np.round(vals,2).tolist();print(row,flush=True);writer.writerow(row)
