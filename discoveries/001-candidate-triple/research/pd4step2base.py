import numpy as np,csv,json,hashlib
from pathlib import Path
from scipy.spatial import cKDTree
def rows(f):return list(csv.DictReader(open(f+'.csv')))
def dist(a,b):
 return 2*np.arcsin(np.linalg.norm(a-b,axis=-1)/2)*K
K=180*3600/np.pi
ids=set()
target=[3078230858072354432,3078230862366830848,3078230931087078016]
def load(f):
 global X,P,E,U,R,G,I,T
 path=Path('cache/'+f+'.csv')
 meta=json.load(open(f+'.json'));assert hashlib.sha256(path.read_bytes()).hexdigest()==meta['sha256']
 data=np.loadtxt(path,delimiter=',',skiprows=1,dtype=[('id','i8'),('vals','f8',8)],converters={k:lambda v:float(v or 'nan') for k in range(1,9)})
 I=data['id'];assert ids.isdisjoint(I);ids.update(I)
 ra,de,P,E,u,v,R,G=data['vals'].T;U=np.c_[u,v]
 ra,de=np.deg2rad(ra),np.deg2rad(de);X=np.c_[np.cos(ra)*np.cos(de),np.sin(ra)*np.cos(de),np.sin(de)]
 T=cKDTree(X)
def edge(i,j,d,z=3):
 p=(P[i]+P[j])/2;au=d*1000/p
 return (d>=.5)&(d<=150)&(au<=30000)&(abs(P[i]-P[j])<z*np.hypot(E[i],E[j]))&(4.74047*np.linalg.norm(U[i]-U[j],axis=-1)/p<=1+42.12*np.sqrt(3/au))
def pairs():
 i,j=T.query_pairs(150/K,output_type='ndarray').T;d=dist(X[i],X[j])
 b=edge(i,j,d,4)
 m=b&(R[i]<1.4)&(R[j]<1.4)&edge(i,j,d)
 return i[m],j[m],d[m],b.sum()
if __name__=='__main__':
 for r in rows('expanded-fields'):
  load(r['field']);i,j,d,n=pairs()
  print(r['field'],len(I),n,len(i),sum(d<2),flush=True)
