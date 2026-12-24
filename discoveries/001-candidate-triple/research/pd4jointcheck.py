exec(open('pd4physics.py').read().split('for frac in')[0])
rng=np.random.default_rng(4400)
N=100000
p0=rng.normal(pc,1/np.sqrt(sum(pe**-2)),N)
ms=[]
for j in range(3):
 h=np.array([a[j]*v('parallax_pmra_corr')[j],b[j]*v('parallax_pmdec_corr')[j]])
 ms.append(mu[j]+(p0-p[j])[:,None]*h/pe[j]+rng.multivariate_normal([0,0],cov[j]-np.outer(h,h),N))
for A,B,C in [(.15,.595,.55),(.2,.595,.66),(.33,.34,.66)]:
 for outer in [False,True]:
  w=np.array([-A/(A+B),-B/(A+B),1]) if outer else np.array([-1,1,0])
  R=np.hypot(w@x,w@y)*1000/p0
  vel=np.linalg.norm(sum(m*s for m,s in zip(ms,w)),axis=1)*4.74047/p0
  lim=1774*(A+B+C*outer)/R
  print(A,B,C,outer,'velocity',np.percentile(vel,[16,50,84]).round(3),'pass fractions', [round(float(np.mean(vel**2+rv**2<lim/depth)),3) for depth,rv in [(1,0),(1,.3),(2**.5,0),(1,.5)]])
for band in ['wd','he']:
 grid=np.array([list(map(float,l.split())) for l in open('cache/nov-rv4'+band) if len(l.split())==50 and l.split()[0][0].isdigit()])
 for share in [1,.5]:
  obs=np.array([20+2.5*np.log10(1+.5038),19.32+2.5*np.log10(1+1/.59),20.285835,21.9205-2.5*np.log10(share)])
  dm=obs-grid[:,[26,27,38,42]]
  s=np.array([.15,.18,.15,.3])
  mod=np.average(dm,axis=1,weights=s**-2)
  plx=100*10**(-mod/5)
  chi=np.sum(((dm-mod[:,None])/s)**2,axis=1)+((plx-p[1])/pe[1])**2
  i=chi.argmin()
  print(band,share,grid[i,:3],1000/plx[i],chi[i])
for temp in (6500,8000,9500):
 nu=299792458/6.23e-7
 intensity=2*6.62607e-34*nu**3/299792458**2/np.expm1(6.62607e-34*nu/1.380649e-23/temp)
 radius=(3631e-26*10**(-.4*obs[1])/(np.pi*intensity))**.5*3.08568e16/6.957e8
 print(temp,'radius at B distance',radius*1000/p[1],'pc for 1 Rsun',1/radius)
