from pd4data import *
cats=['J/MNRAS/458/3808','J/A+A/658/A22','J/A+A/536/A43','J/MNRAS/508/3877','II/319/las9','II/349/ps1','II/343','II/367','V/154']
def query(v):
 k='cds'+v.split('/')[-1]
 url='https://vizier.cds.unistra.fr/viz-bin/asu-tsv?-source='+u.quote(v,safe='/')+'&-c=129.361335%20%2B00.303153&-c.rd=0.03&-out.max=5000&-out.add=_r&-sort=_r'
 b=fetch('pd4'+k,url,40)
 if b:
  ls=b.decode(errors='ignore').splitlines()
  a=[l for l in ls if l.strip() and l.strip()[0].isdigit() and l.split()[0].replace('.','').isdigit()]
  print(v,next((l[:85] for l in ls if l.startswith('#Title')),'?'),len(a),[l[:76] for l in a if float(l.split()[0])<.001][:3])
with cf.ThreadPoolExecutor(4) as p:list(p.map(query,cats))

