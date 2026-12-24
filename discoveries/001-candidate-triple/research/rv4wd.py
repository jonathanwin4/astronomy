from rv4 import *
import xml.etree.ElementTree as ET
from scipy.optimize import nnls
import csv
def model(t):
 x,y=np.array([[float(d.text) for d in tr] for tr in ET.parse('cache/nov-rv4da'+str(t)).findall('.//{*}TR')]).T
 return x,y
if __name__=='__main__':
 x,y=model(8000)
 for l in [4103,4341,4863,6565]:
  j=np.abs(x-l)<15;print(l,x[j][y[j].argmin()],min(y[j])/np.median(y[abs(x-l)<100]))
 for file in ['wd','he']:
  table=np.array([list(map(float,l.split())) for l in open('cache/nov-rv4'+file) if len(l.split())==50 and l.split()[0][0].isdigit()])
  for rg,rr in [(1/.5038,.59),(1/.5612,.4715)]:
   obs=np.array([20.0,19.32,20.285835])-5*np.log10(299.52/10)
   obs[:2]+=2.5*np.log10(1+1/np.array([rg,rr]))
   a=table[np.argmin(np.sum(((table[:,[26,27,38]]-obs)/[.15,.18,.10])**2,axis=1))]
   print(file,obs,a[[0,1,2,26,27,38,49]])
