exec(open('pd4repeat.py').read().split('for rel')[0])
from scipy.optimize import least_squares
import warnings
warnings.filterwarnings('ignore')
refs[0]=next(r for r in csv.DictReader(open('cache/pd4ref.csv')) if r['source_id']=='3078230931087078016')
for rel in [2,3]:
 data,h=fits.getdata('cache/pd4repeat'+str(rel),header=True)
 sky=WCS(h).celestial
 for band,im in zip(h['BANDS'],data):
  shapes=[]
  for r in refs:
   x,y=np.rint(sky.all_world2pix([[float(r['ra']),float(r['dec'])]],0)[0]).astype(int)
   a=im[y-9:y+10,x-9:x+10].astype(float)
   if a.shape!=(19,19) or not np.isfinite(a).all():continue
   peak=a.max();a/=peak
   def res(z):
    u,v,f,b,k,l,m,p=z
    return (b+f*(1+(k*(X-u)**2+2*l*(X-u)*(Y-v)+m*(Y-v)**2)/p)**(-p)-a).ravel()
   z=least_squares(res,[0,0,1,0,.2,0,.2,3],bounds=([-3,-3,0,-1,.01,-.009,.01,1],[3,3,2,1,2,.009,2,15]))
   u,v,f,b,k,l,m,p=z.x
   w,Q=np.linalg.eigh([[k,l],[l,m]])
   shapes.append([peak,1-np.sqrt(w[0]/w[1]),np.degrees(np.arctan2(-Q[0,0],Q[1,0]))%180,np.std(z.fun)])
  print(rel,band,np.round(shapes[0],4),'ref ellipticity range',np.round(np.percentile(np.array(shapes)[1:,1],[0,50,100]),4))
