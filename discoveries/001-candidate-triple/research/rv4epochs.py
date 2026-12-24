from pd4s import *
import csv
from scipy.stats import chi2
tid=39627792937126884
z=fits.open('cache/nov-rv4tab1');a=z[1].data;b=z[2].data
assert np.all(a['TARGETID']==b['TARGETID'])
t=a['TARGETID']==tid
v=a['VRAD'];err=a['VRAD_ERR']
m=(a['RVS_WARN']==0)&(err<3)&(err>0)&(~t)&(b['PETAL_LOC']==8)
ref={}
for i in np.unique(a['TARGETID'][m]):
 q=m&(a['TARGETID']==i)
 if sum(q)>=6:ref[i]=np.median(v[q])
print('controls',len(ref))
out=csv.writer(open('PD004-epochs.csv','w',newline=''));out.writerow('night expid mjd velocity err control_n control_median control_mad'.split())
for i in np.where(t)[0]:
 vals=[v[j]-ref[a['TARGETID'][j]] for j in np.where(m&(b['EXPID']==b['EXPID'][i]))[0] if a['TARGETID'][j] in ref]
 med=np.median(vals)
 row=[b['NIGHT'][i],b['EXPID'][i],round(b['MJD'][i],6),round(v[i],3),round(err[i],3),len(vals),round(med,3),round(np.median(abs(vals-med)),3)]
 print(*row);out.writerow(row)
for d in np.unique(b['NIGHT'][t]):
 j=t&(b['NIGHT']==d);print(d,np.average(v[j],weights=err[j]**-2),1/np.sqrt(sum(err[j]**-2)))
ch=sum(((v[t]-np.average(v[t],weights=err[t]**-2))/err[t])**2);print(ch,chi2.sf(ch,7))
u=fits.open('cache/nov-rv4coadd');i=np.where(u[1].data['TARGETID']==tid)[0][0]
X=[]
for k,lo,hi in [('B',3800,5750),('R',5750,7550),('Z',7550,9700)]:
 x=u[k+'_WAVELENGTH'].data;y=u[k+'_FLUX'].data[i];e=u[k+'_IVAR'].data[i];m=u[k+'_MASK'].data[i]
 q=(x>=lo)&(x<hi)&(m==0)&(e>0)
 X.extend(zip(x[q],y[q],e[q]))
np.savetxt('cache/pd4desispec.txt',X)
