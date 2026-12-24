exec(open('pd4physics.py').read().split('for frac in')[0])
for size in [13,19,23]:
 for band in ['Hg','Hr']:
  data=[r for r in csv.DictReader(open('pd4widefits.csv' if size==19 else f'pd4check{size}.csv')) if r['target']=='0' and r['band']==band]
  print(size,band,len(data),np.percentile([float(r['sep']) for r in data],[0,50,100]),min(float(r['fraction_SSE_removed']) for r in data))
def orbit(w,m,z,rv):
 r=np.array([w@x*ds,w@y*ds,z]);u=np.r_[w@mu*4.74047/pc,rv];gm=887*m
 inv=2/np.linalg.norm(r)-u@u/gm
 if inv<=0:return None
 a=1/inv;e=np.sqrt(1-np.linalg.norm(np.cross(r,u))**2/gm/a)
 return a,e
M=.795;C=.66
for zin,vin,zout,vout in [(0,0,0,0),(0,0,0,.3),(0,0,0,.5),(0,0,8000,0),(235,1,0,0),(0,2.3,0,0),(0,0,0,.6)]:
 i=orbit(np.array([-1,1,0]),M,zin,vin);o=orbit(np.array([-.2/M,-.595/M,1]),M+C,zout,vout)
 if i and o:
  e=o[1];crit=2.8*((1+C/M)*(1+e))**.4/(1-e)**1.2
  print(zin,vin,zout,vout,np.round([*i,*o,o[0]/i[0],crit],3))
 else:print(zin,vin,zout,vout,'unbound')
