import numpy as np
from scipy.optimize import brentq
a=np.genfromtxt('PD004-epochs.csv',delimiter=',',names=True);t=a['mjd']-a['mjd'][0]
y=a['velocity']-a['control_median'];e=np.hypot(1.5,a['err'])
fits=[]
for p in np.geomspace(.2,20,25000):
 X=np.column_stack([np.ones(len(t)),np.sin(2*np.pi*t/p),np.cos(2*np.pi*t/p)])
 b=np.linalg.lstsq(X/e[:,None],y/e,rcond=None)[0];K=np.linalg.norm(b[1:])
 fits.append((sum(((X@b-y)/e)**2)+((b[0]-30.125)/5.4)**2,p,b[0],K))
P=[]
def roche(q):return .49*q**(2/3)/(.6*q**(2/3)+np.log1p(q**(1/3)))
for cost,p,g,k in sorted(fits):
 if any(abs(p/r-1)<.1 for r in P):continue
 P.append(p)
 fm=1.03615e-7*p*k**3
 M=.2;d=brentq(lambda u:u**3/(M+u)**2-fm,0,1);sep=4.2083*(M+d)**(1/3)*p**(2/3)
 print('fit',np.round([p,cost,g,k,d*1047.35,sep,sep*roche(M/d),sep*roche(d/M)],5))
 if len(P)==5:break
np.savetxt('pd4periods.txt',P)

