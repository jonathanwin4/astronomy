from sweep import *
import sys
def catalog(file):
 return {tuple(sorted(r[k+'_id'] for k in ('inner_star1','inner_star2','tertiary_star'))) for r in csv.DictReader(open('cache/'+file+'.csv'))}
def keys(r):return tuple(sorted(r[k] for k in ['inner1','inner2','outer']))
def save(file,rows):
 if not rows:return
 with open(file+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
if __name__=='__main__':
 known=catalog('shariat');full=catalog('triples_all_r_chance_score')
 msc=defaultdict(list)
 for line in open('cache/msc.tsv',encoding='utf8'):
  if line.strip() and line.strip()[0].isdigit():
   a,b,c,*_=line.split('\t')
   msc[int(float(a))].append((float(a),float(b),c))
 import prior_groups
 idx=prior_groups.index_groups();mapping=prior_groups.remaps()
 results=[];summary=[];unique=set()
 for name in fields():
  f=Path('cache',name+'-scan.json')
  if not f.exists():continue
  data=json.loads(f.read_text())
  s=load(name)
  assert unique.isdisjoint(s)
  unique.update(s)
  hits=data['hits']
  eligible={k for k in known if all(i in s for i in k)}
  summary.append(dict(field=name,stars=len(s),raw=len(hits),isolated=data['real'][1],clean=data['real'][2],eligible=len(eligible),recovered=len(eligible&{keys(r) for r in hits}),**{f'null{j}_{metric}':v for j,trial in enumerate(data['null']) for metric,v in zip(['raw','isolated','clean'],trial)}))
  for r in hits:
   if not r['isolated']:continue
   k=keys(r)
   r['prior']='Shariat' if k in known else 'extended' if k in full else 'check'
   u,v,w=[s[r[t]] for t in ('inner1','inner2','outer')]
   r['max_ruwe']=max(t.ruwe for t in (u,v,w)) if all(math.isfinite(t.ruwe) for t in (u,v,w)) else ''
   r['outer_au']=r['ratio']*r['inner_arcsec']*1000/w.parallax
   def speed(f):return 4.74047/w.parallax*hypot(*[f*getattr(u,t)+(1-f)*getattr(v,t)-getattr(w,t) for t in ('pmra','pmdec')])
   r['sky_min']=min(speed(j/20) for j in range(2,19))
   r['sky_max']=max(speed(.1),speed(.9))
   r['escape2']=42.12*sqrt(2/r['outer_au'])
   found=set()
   for star in (u,v,w):
    x=star.ra-star.pmra*17.5/3600000/cos(radians(star.dec));y=star.dec-star.pmdec*17.5/3600000
    for j in (int(x)-1,int(x),int(x)+1):
     for a,b,c in msc[j]:
      if sep(x,y,a,b)<15:found.add(c)
   r['msc']='|'.join(sorted(found))
   r['prior_group']='|'.join(f'{group} line {n}' for group,n in prior_groups.check(r,idx,mapping))
   results.append(r)
 save('expanded-fields',summary);save('expanded-isolated',results)
 print('totals',dict(Counter({k:sum(r[k] for r in summary) for k in summary[0] if k!='field'})))
 print('catalog',Counter(r['prior'] for r in results))
 shortlist=sorted([r for r in results if r['prior']=='check' and r['clean'] and not r['msc'] and r['sky_min']<r['escape2'] and r['field'].startswith('sky')],key=lambda r:r['max_z'])
 print('review',len(shortlist))
 save('expanded-to-check',shortlist)
 save('expanded-after-group-check',[r for r in shortlist if not r['prior_group']])
