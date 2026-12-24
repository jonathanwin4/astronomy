from pathlib import Path
s=Path('rv4decomp.py').read_text().replace("lines=[","w,f,iv=np.loadtxt('cache/pd4desispec.txt').T\nlines=[").replace("&(s['and_mask']==0)&(s['sky']<150)","").replace("rv4grid.csv","rv4desigrid.csv").replace("39/c","33/c")
exec(s)
from scipy.optimize import curve_fit
for l in lines:
 j=abs(w-l)<12;x=w[j]-l
 for b in [0,2]:
  p,co=curve_fit(lambda x,a,d,u,h,k:a+d*x+h*np.exp(-.5*((x-u)/k)**2),x,(f-b*da[8000])[j],sigma=iv[j]**-.5,p0=[3,0,.6,5,1],absolute_sigma=True,bounds=([-20,-2,-2,0,.25],[50,2,2,80,4]))
  print(l,b,round(float(p[2]*c/l),2),round(float(np.sqrt(co[2,2])*c/l),2),round(float(p[3]/np.sqrt(co[3,3])),2))
