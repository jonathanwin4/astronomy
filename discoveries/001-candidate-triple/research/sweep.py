from triplecore import *
from pathlib import Path
from collections import Counter
from random import Random
import json,hashlib,time
def fields():
 yield 'tf190'
 yield 'tf215'
 for flag in sorted(Path('.').glob('sky*.ok')):
  yield flag.stem
def load(name):
 f=Path('cache')/(name+'.csv')
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(Path(name+'.json').read_text())['sha256']
 return {r['source_id']:SimpleNamespace(**{k:float(v) if v else float('nan') for k,v in r.items() if k!='source_id'}) for r in csv.DictReader(f.open())}
def scan(name):
 s=load(name); cells=defaultdict(list); blocks=defaultdict(list);pairs=[]
 for i in sorted(s):
  a=s[i];x,y=int(a.ra*16),int(a.dec*16)
  blocks[int(a.ra*2),int(a.dec*2)].append(i)
  for dx,dy in itertools.product(range(-1,2),repeat=2):
   for j in cells.get((x+dx,y+dy),()):
    b=s[j]
    if abs(a.dec-b.dec)>150/3600:continue
    z=abs(a.parallax-b.parallax)/hypot(a.parallax_error,b.parallax_error)
    if z>4:continue
    d=sep(a.ra,a.dec,b.ra,b.dec)
    p=(a.parallax+b.parallax)/2
    if .5<=d<=150 and d*1000/p<=30000:pairs.append((i,j,d,z,p))
  cells[x,y].append(i)
 def run(seed):
  rng=Random(seed); donor={}
  for block in blocks.values():
   if seed:
    rng.shuffle(block)
    donor.update(zip(block,block[1:]+block[:1]))
   else:donor.update(zip(block,block))
  graph=defaultdict(dict)
  for i,j,d,z,p in pairs:
   u,v=s[donor[i]],s[donor[j]]
   dv=4.74047*hypot(u.pmra-v.pmra,u.pmdec-v.pmdec)/p
   if dv<=1+42.12*sqrt(3*p/(d*1000)):
    graph[i][j]=graph[j][i]=(d,z,dv)
  out=[]
  for i in graph:
   for j in graph[i]:
    if i>=j:continue
    for k in graph[i].keys()&graph[j].keys():
     if k<=j:continue
     a,b,c=min([(i,j,k),(i,k,j),(j,k,i)],key=lambda t:graph[t[0]][t[1]][0])
     u,v,w=s[a],s[b],s[c]
     d=graph[a][b][0]
     ratio=sep((u.ra+v.ra)/2,(u.dec+v.dec)/2,w.ra,w.dec)/d
     if ratio<4:continue
     z=max(graph[a][b][1],graph[b][c][1],graph[a][c][1])
     clean=all(t.ruwe<1.4 for t in (u,v,w)) and z<3
     out.append(dict(field=name,inner1=a,inner2=b,outer=c,ra=u.ra,dec=u.dec,inner_arcsec=d,ratio=ratio,max_z=z,clean=clean))
  n=Counter(i for r in out for i in [r['inner1'],r['inner2'],r['outer']])
  for r in out:r['isolated']=max(n[r[t]] for t in ['inner1','inner2','outer'])==1
  return out,[len(out),sum(r['isolated'] for r in out),sum(r['isolated'] and r['clean'] for r in out)]
 real,counts=run(0)
 result=dict(n=len(s),real=counts,null=[run(j)[1] for j in (41,73,99)],hits=real)
 print(name,len(s),counts,result['null'],flush=True)
 Path('cache',name+'-scan.json').write_text(json.dumps(result))
if __name__=='__main__':
 import sys
 while True:
  for name in fields():
   if not Path('cache',name+'-scan.json').exists():scan(name)
  if '--watch' not in sys.argv or Path('scan.done').exists():break
  time.sleep(5)
