import csv,io,zipfile,numpy as np
r={i['transit_id']:i for i in csv.DictReader(open('cache/pd4C2EPOCH_PARAMETERS_RVS_SINGLE'))}
z=zipfile.ZipFile('cache/pd4C2EPOCH_SPECTRUM_RVS')
assert z.testzip()==None
a=[]
for fn in z.namelist():
 rows=list(csv.DictReader(io.StringIO(z.read(fn).decode())))
 v=r[rows[0]['transit_id']]
 x,f,e=np.array([[float(i[k] or 'nan') for k in ['wavelength','flux','flux_error']] for i in rows]).T
 a.append((float(v['obs_time_rv']),float(v['rad_vel_bary_corr']),f,e))
t,b,F,E=map(np.array,zip(*sorted(a)))
print(F.shape,np.percentile(b,[0,50,100]))
V=np.arange(-160,161,2)
# Ca II triplet vacuum wavelengths. Compare two trial wavelength frames.
for corr in [0,1]:
 scores=[]
 for y,w,bc in zip(F,E,b):
  score=0
  for l,q in zip([850.035,854.444,866.452],[.6,1,.85]):
   j=(abs(x-l)<1.1)&np.isfinite(y)&(w>0)
   g=np.exp(-.5*((x[j]-l*(1+(V[:,None]-bc*corr)/299792.458))/.068)**2)
   score=score+q*((g-g.mean(1)[:,None])@(-y[j]))
  scores.append(score)
 scores=np.array(scores)
 rng=np.random.default_rng(2026)
 for ix in [np.arange(31),np.arange(15),np.arange(15,31)]:
  avg=scores[ix].mean(0)
  trials=scores[rng.choice(ix,(2000,len(ix)))].mean(1)
  print(corr,len(ix),V[avg.argmax()],np.percentile(V[trials.argmax(1)],[16,50,84]),round(avg.max(),3))
