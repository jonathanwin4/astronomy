from pd4windows import *
from scipy.sparse import dia_matrix
import pathlib
def loadframe(arm,num):
 p='cache/nov-rv4'+arm+'8-'+str(num).zfill(8)
 with fits.open(p) as hd:
  return dict(x=hd['WAVELENGTH'].data.copy(),y=hd[0].data.copy(),e=hd['IVAR'].data.copy(),m=hd['MASK'].data.copy(),res=hd['RESOLUTION'].data.copy(),ids=hd['FIBERMAP'].data['TARGETID'].copy())
def match(ds):
 out=[]
 for i in range(4):
  r=ds[(i+2)%4]['res'].astype(float);n=r.shape[1];h=len(r)//2
  op=dia_matrix((r,np.arange(h,-h-1,-1)),shape=(n,n)).tocsr()
  d=ds[i];w=d['e'];mask=(d['m']!=0)|(w<=0)
  out.append(dict(x=d['x'],y=op@np.nan_to_num(d['y']),e=1/np.maximum(op.power(2)@(1/np.maximum(w,.0001)),1e-9),m=(op@mask.astype(float)>.02)))
 return [None]*4+out
ex=[82477,82484,82602,82603]
frames=[[loadframe(k,i) for i in ex] for k in 'rz']
with open('PD004-calibration.csv','w',newline='') as f:
 out=csv.writer(f);out.writerow('id fiber teff median_err pipeline direct smoothed'.split())
 for t in set(a['TARGETID']):
  q=(a['TARGETID']==t)&(a['RVS_WARN']==0)&(a['VRAD_ERR']>0)&(a['VRAD_ERR']<3)&(b['PETAL_LOC']==8)&np.isin(b['EXPID'],ex)
  if q.sum()!=4:continue
  ix=np.where(q)[0];ix=ix[np.argsort(b['EXPID'][ix])]
  val=a['VRAD'][ix];er=a['VRAD_ERR'][ix]
  dd=[]
  for arm in frames:
   z=[]
   for d in arm:
    l=np.where(d['ids']==t)[0][0]
    z.append({k:(v if k=='x' else v[l]) for k,v in d.items()})
   dd.append(z)
  out.writerow([t,b['FIBER'][ix[0]],np.median(a['TEFF'][ix]),np.median(er),avg(val[:2],er[:2])[0]-avg(val[2:],er[2:])[0],estimates(*[[None]*4+v for v in dd])[0],estimates(*[match(v) for v in dd])[0]])

