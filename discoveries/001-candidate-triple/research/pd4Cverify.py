from pd4Cpair import *
a=sets[0]
time={float(r['transit_id']):float(r['obs_time_tcb'][1:-1].split(',')[1])/86400e9/365.25-7.5 for r in csv.DictReader(open('cache/pd4C2EPOCH_ASTROMETRY'))}
t=np.array([time[x] for x in a[:,-1]])
print('times',t.min(),t.max())
h=np.deg2rad(a[:,0]);Y=features(a)
for j in [t<np.median(t),t>=np.median(t)]:
 z=best(h[j],Y[j]);z[2]%=360
 print('half',j.sum(),z)
for add in [[196,.016,140]]:
 for i,v in enumerate(sets[1:]):
  w=np.deg2rad(v[:,0]);z=best(w,features(v)+signal(w,add));z[2]%=360
  print('injection',i+1,z.round(4))
def model(z,bg):
 sep,q,pa=z;pa=np.deg2rad(pa)
 e=sep*np.sin(pa)-4.5924*t*bg;n=sep*np.cos(pa)+29.4422*t*bg
 return signal(h,[np.hypot(e,n),q,np.rad2deg(np.arctan2(e,n))])
for bg in [0,1]:
 for sel in [np.arange(8),np.arange(4),np.arange(4,8)]:
  def solve(j):
   def obj(z):return (centered((Y-model(z,bg))[j]/S)[:,sel]).ravel()
   return min([least_squares(obj,[r,.02,k],bounds=([5,.00001,-720],[300,.95,720])) for r in [90,200] for k in range(0,360,60)],key=lambda v:v.cost).x
  train=solve(t<100);train[2]%=360
  err=null=0
  for k in np.array_split(t.argsort(),4):
   j=~np.isin(np.arange(len(h)),k)
   z=solve(j)
   for m in [0,1]:
    R=(Y-m*model(z,bg))/S
    e=np.sum((R[k]-R[j].mean(0))[:,sel]**2)
    if m:err+=e
    else:null+=e
  print('background',bg,sel,train.round(4),'gain',1-err/null)
