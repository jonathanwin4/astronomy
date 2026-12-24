import csv,numpy as np
from astropy.timeseries import LombScargle
def read(k):return list(csv.DictReader(open('cache/pd4C2EPOCH_'+k)))
data=[];n=0
for r in read('ASTROMETRY'):
 def v(k):return np.array([float(i) if i.strip() not in ['','null'] else np.nan for i in r[k][1:-1].split(',')])
 j=np.array([i.strip()=='true' for i in r['used_by_agis_al'][1:-1].split(',')])
 if not j.sum():continue
 n+=j.sum()
 def m(k):return np.mean(v(k)[j])
 data.append([(m('obs_time_tcb')+float(r['obs_time_bary_corr']))/86400e9/365.25-7.5,np.deg2rad(m('scan_pos_angle')),float(r['parallax_factor_al']),m('centroid_pos_al'),r['blended']=='true',r['multipeak']=='true'])
t,h,p,y,bl,mu=np.array(sorted(data)).T
print(len(t),n,t.min(),t.max(),bl.sum(),mu.sum())
s,c=np.sin(h),np.cos(h)
X=np.array([s,c,t*s,t*c,p]).T
A=np.array([t*t*s/2,t*t*c/2]).T
H=np.array([np.sin(3*h),np.cos(3*h)]).T
g=np.cumsum(np.r_[True,np.diff(t)*365.25>4]);G=np.unique(g)
print('groups',len(G))
def fit(x,k):
 return np.linalg.lstsq(x[k],y[k],rcond=None)[0]
for x in [X,np.c_[X,A],np.c_[X,H],np.c_[X,H,A]]:
 b=fit(x,g>0);u=y-x@b
 bs=np.array([fit(x,g!=i) for i in G])
 z=np.concatenate([(y-x@f)[g==i] for f,i in zip(bs,G)])
 print('model',np.round(b,4),'rms,held out',np.round([np.mean(u*u)**.5,np.mean(z*z)**.5],4),'jackknife se',np.round(bs.std(0)*np.sqrt(len(G)-1),4))
 print('last 2 range',bs[:,-2:].min(0),bs[:,-2:].max(0))
a=np.array([[float(r[k]) for k in ('g_obs_time','g_mag','g_flux_over_error')] for r in read('PHOTOMETRY') if r['g_mag'] and r['g_flux_over_error']])
d,m,e=a.T
print('G',len(d),np.percentile(m,[0,10,50,90,100]))
ls=LombScargle(d,m,1.086/e);f,P=ls.autopower(minimum_frequency=.01,maximum_frequency=5,samples_per_peak=8)
print('peak days, power, nominal fap',1/f[P.argmax()],max(P),ls.false_alarm_probability(max(P),maximum_frequency=5))
angles={r['transit_id']:float(r['scan_pos_angle'][1:-1].split(',')[1]) for r in read('ASTROMETRY')}
a=np.array([[float(r[k]) for k in ('g_obs_time','g_mag','g_flux_over_error')]+[angles[r['transit_id']]] for r in read('PHOTOMETRY') if r['g_mag'] and r['g_flux_over_error'] and r['transit_id'] in angles])
d,m,e,h=a[np.isfinite(a).all(1)].T;h=np.deg2rad(h)
x=np.c_[np.ones(len(h)),np.cos(2*h),np.sin(2*h)]
b=np.linalg.lstsq(x,m,rcond=None)[0];u=m-x@b
print('angle G',len(m),b,np.std(m),np.std(u))
for w in [m,u]:
 ls=LombScargle(d,w,1.086/e);P=ls.power(f);print(1/f[P.argmax()],max(P),ls.false_alarm_probability(max(P),maximum_frequency=5))
for mask in (t<np.median(t),t>=np.median(t)):
 b=fit(np.c_[X,H],mask);print('half',mask.sum(),b[-2:])
for x in [np.c_[X,H,H*t[:,None]],np.c_[X,H,H*t[:,None],A]]:
 b=fit(x,g>0);bs=np.array([fit(x,g!=i) for i in G]);z=np.concatenate([(y-x@f)[g==i] for f,i in zip(bs,G)])
 print('extended',b[5:],bs.std(0)[5:]*np.sqrt(len(G)-1),np.mean(z*z)**.5)
