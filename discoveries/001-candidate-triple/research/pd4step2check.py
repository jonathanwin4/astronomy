from pd4step2base import *
from collections import Counter
import pd4step2base as b
f=rows('expanded-fields')
print({k:sum(int(r[k]) for r in f) for k in list(f[0])[1:]})
for name in ['expanded-isolated','expanded-to-check','six-leads']:
 a=[r for r in rows(name) if r['clean']=='True'];print(name,len(a),[sum(float(r['inner_arcsec'])<=cut and float(r['ratio'])*float(r['inner_arcsec'])<=27 for r in a) for cut in [.785,1,2]])
for s in ['inner','outer']:
 for l in [180,900]:
  a=[r for r in rows('PD004-step2-fields') if r['scenario']==s and int(r['inner_radius'])==l]
  assert len(a)==24
  print(s,l,sum(int(r['edges']) for r in a),np.sum([[float(r[k]) for k in list(r)[-5:]] for r in a],0))
  print('no sky60_30',sum(float(r['compact_0785']) for r in a if r['field']!='sky60_30'))
b.load('sky132_0')
ix=[np.where(b.I==k)[0][0] for k in target]
A,B,C=ix;d=dist(b.X,b.X[A])
for lo,hi in [(0,900),(0,1800),(0,3600)]:
 j=np.flatnonzero((d<=hi)&~np.isin(b.I,target)&(b.R<1.4))
 p=j[(abs(b.P[j]-b.P[A])<3*np.hypot(b.E[j],b.E[A]))&(abs(b.P[j]-b.P[C])<3*np.hypot(b.E[j],b.E[C]))]
 m=p[b.edge(A,p,.5,3)&b.edge(C,p,26.1,3)]
 print('radius clean,parallax,kinematic',hi,len(j),len(p),len(m),'expected',np.array([len(j),len(p),len(m)])*(.785**2-.5**2)/hi**2)
 print('min distance',min(d[j]))
local=rows('cache/pd4local')
for cut in [1,2,5]:
 a=[r for r in local if int(r['source_id']) not in target and abs(float(r['parallax'])-3.339)<cut and np.hypot(float(r['pmra'])-b.U[A,0],float(r['pmdec'])-b.U[A,1])<cut]
 print('local',cut,len(a),[r['source_id'] for r in a[:2]],sum(int(r['source_id']) in b.ids for r in a))
print('SNR',b.P[ix]/b.E[ix])
# Keep observed positions and parallaxes. Replace B motion only as a susceptibility test.
for name,mask in [
 ('field',(b.R<1.4)),
 ('faint',(b.R<1.4)&(abs(b.G-b.G[B])<.75)&(abs(b.P-b.P[B])<1.5)),
 ('threshold',(b.R<1.4)&(abs(b.G-b.G[B])<.75)&(abs(b.P-b.P[B])<1.5)&(b.P/b.E<12))]:
 ix=np.where(mask&~np.isin(b.I,target))[0]
 for frac in [0,.5,.9,.95,1]:
  U=b.U[ix]*(1-frac)+b.U[A]*frac
  ok=np.ones(len(ix),bool)
  for k in [A,C]:
   p=(b.P[k]+b.P[B])/2
   v=4.74047*np.linalg.norm(U-b.U[k],axis=1)/p
   ok &= v<=1+42.12*np.sqrt(3*p/(1000*dist(b.X[k],b.X[B])))
  print(name,frac,len(ix),ok.sum(),round(ok.mean(),5))
# Per-field audit of original stored candidate flags
for t in f:
 m=json.load(open('cache/'+t['field']+'-scan.json'))
 assert m['real']==[int(t[k]) for k in ['raw','isolated','clean']]
 assert m['null']==[[int(t['null'+str(h)+'_'+k]) for k in ['raw','isolated','clean']] for h in range(3)]
assert len(rows('expanded-review'))==61
print('scan checks passed')
