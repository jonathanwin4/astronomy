import numpy as np,csv
from astropy.io import fits
from scipy.optimize import curve_fit
from scipy.stats import chi2,spearmanr
from scipy.ndimage import gaussian_filter1d
z=fits.open('cache/nov-rv4tab1');a=z[1].data;b=z[2].data
tid=39627792937126884
m=a['TARGETID']==tid
v=a['VRAD'][m];err=a['VRAD_ERR'][m]
def avg(x,e):return np.average(x,weights=e**-2),1/np.sqrt(sum(e**-2))
def diff(x,e):
 u,r=avg(x[4:6],e[4:6]);l,t=avg(x[6:],e[6:]);return np.round([u-l,np.hypot(r,t)],3)
def frame(k,i):return np.load('cache/nov-rv4'+k+'8-'+str(i).zfill(8)+'.npz')
def hal(d):
 x=d['x']-6564.614;j=(abs(x)<12)&(d['m']==0)&(d['e']>0)
 p,C=curve_fit(lambda x,a,b,u,h,s:a+b*x+h*np.exp(-.5*((x-u)/s)**2),x[j],d['y'][j],sigma=d['e'][j]**-.5,p0=[5,0,.6,8,1],absolute_sigma=True)
 ew=2.50663*p[3]*p[4]/p[0];g=ew*np.array([-1/p[0],0,0,1/p[3],1/p[4]])
 return ew,np.sqrt(g@C@g),p[4],np.sqrt(C[4,4]),p[0]
rs=[frame('r',i) for i in b['EXPID'][m]];zs=[frame('z',i) for i in b['EXPID'][m]]
ew,ee,sig,se,flux=np.array([hal(d) for d in rs]).T
def med(d,l,h):return np.median(d['y'][(d['x']>l)&(d['x']<h)&(d['m']==0)])
color=np.array([med(d,6100,6300)/med(o,8400,8700) for d,o in zip(rs,zs)])
ra=(b['FIBER_RA'][m]-129.361335)*3600;dec=(b['FIBER_DEC'][m]-.303153)*3600
along=-.317*ra-.948*dec
for name,x,e in [('ew',ew,ee),('sigma',sig,se)]:
 print(name,x.round(2),e.round(2),diff(x,e),chi2.sf(sum(((x-avg(x,e)[0])/e)**2),7))
for name,x in zip(['ew','sigma','flux','color','east','north','towardB'],[ew,sig,flux,color,ra,dec,along]):print(name,round(float(spearmanr(x,v).statistic),3))
with open('PD004-diagnostics.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('expid velocity err EW_emission EW_err sigma_A sigma_err continuum color east north towardB'.split());w.writerows(zip(b['EXPID'][m],v,err,ew,ee,sig,se,flux,color,ra,dec,along))
ref=[]
for t in set(a['TARGETID']):
 q=(a['TARGETID']==t)&(a['RVS_WARN']==0)&(a['VRAD_ERR']>0)&(a['VRAD_ERR']<3)&(b['PETAL_LOC']==8)&np.isin(b['EXPID'],b['EXPID'][m][4:])
 if t==tid or q.sum()!=4:continue
 ix=np.where(q)[0];ix=ix[np.argsort(b['EXPID'][ix])]
 val=a['VRAD'][ix];er=a['VRAD_ERR'][ix]
 ref.append([np.median(a['TEFF'][ix]),np.median(er),avg(val[:2],er[:2])[0]-avg(val[2:],er[2:])[0]])
T,E,V=np.array(ref).T
for q in [T>0,T<4000,(T<4500)&(E>.5)&(E<2)]:
 if q.sum():print('controls',q.sum(),np.percentile(V[q],[5,50,95]),sum(abs(V[q])>8))
