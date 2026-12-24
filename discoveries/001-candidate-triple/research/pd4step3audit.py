from pd4step3 import *
import csv,tarfile,zipfile,gzip,struct,re,math,io,xml.etree.ElementTree as ET
aliases+=['35793955','1237648721745412664','08372671','08372496']
stars=list(csv.DictReader(open(out/'gaia')))
assert {x['source_id'] for x in stars}==set(ids)
def sep(x,y):return min(math.hypot(float(x)-float(i['ra']),float(y)-float(i['dec']))*3600 for i in stars)
def hit(b):return [x for x in aliases if x.encode() in b]
for f in ['nss_resolved_pair','gbms_multiples','optical_pair','nss_two_body_orbit','nss_acceleration_astro','nss_multiple_orbits','nss_multiplicity','nss_non_linear_spectro']:
 if (out/f).exists():print(f,(out/f).read_text()[:125].strip())
for k in ['ids','alias','coords']:
 print(k,'openalex',json.load(open(out/('open'+k)))['meta']['count'],'zenodo',json.load(open(out/('zen'+k)))['hits']['total'],'arxiv',ET.parse(out/('arx'+k)).find('.//{*}totalResults').text)
for k in ['triples_catalog','triples_all_r_chance_score','resolved_quads_500pc','unresolved_higher_order_multiples']:
 data=(out/k).read_bytes();r=csv.DictReader(io.StringIO(data.decode()));coords=[v[:-3] for v in r.fieldnames if v.endswith('_ra')];d=1e8
 for n,row in enumerate(r,1):
  for v in coords:d=min(d,sep(row[v+'_ra'],row[v+'_dec']))
 print(k,n,hit(data),'nearest arcsec',round(d,2) if coords else 'NA','PD001 control',b'6599912558264612480' in data)
z=zipfile.ZipFile(out/'q7');assert z.testzip()==None
for n in z.namelist():
 if not n.endswith('/') and n.startswith('data/') and 'summary' not in n: print(n,len(z.read(n).splitlines())-1,hit(z.read(n)))
with tarfile.open(out/'msclist') as t:
 for m in t:
  if not m.isfile():continue
  data=t.extractfile(m).read()
  if m.name=='comp.tsv':print('MSC nearest',min((sep(r[1],r[2]),r[0]) for r in csv.reader(io.StringIO(data.decode(errors='replace')),delimiter='|')))
  if hit(data):print(m.name,hit(data))
print('cached WDS nearest',min((sep(r[0],r[1]),r[2:4]) for r in csv.reader(open('cache/wds-full.tsv'),delimiter='\t') if len(r)>=4 and r[0][:1].isdigit()))
pos=re.compile(rb'(?:129\.3(?:5[34]|6[01])\d{2,}|08[: ]37[: ]2[46]\.\d|0837[24]6?\+0018)')
def match(b):return hit(b) or (pos.search(b) and re.search(rb'0\.30[013]|00[: ]18[: ]',b))
with tarfile.open(out/'skyrepo','r|gz') as t:
 count=0;nm=0;coords=[]
 for m in t:
  if not m.isfile() or '/findings/' not in m.name or not m.name.lower().endswith(('.md','.txt','.csv','.py','.json','.tsv','.psv','.html','.xml','.ipynb')):continue
  count+=1;nm+=m.name.endswith('.md');b=t.extractfile(m).read()
  if m.name.endswith('.md'):
   ra=re.search(rb'(?m)^\s*ra_deg:\s*([0-9.]+)',b);de=re.search(rb'(?m)^\s*dec_deg:\s*([-+0-9.]+)',b)
   if ra and de:coords.append((sep(ra[1],de[1]),m.name))
  if hit(b):print('ID',m.name,hit(b))
  if pos.search(b):
   for line in b.splitlines():
    x=pos.search(line)
    if x and re.search(rb'0\.30[013]|00[: ]18[: ]',line[max(0,x.start()-90):x.end()+90]):print('candidate',m.name,line[max(0,x.start()-40):x.end()+50]);break
 print('repo',count,nm,len(coords),min(coords))
prs={i['number']:i for j in range(1,5) for i in json.loads((out/('prs'+str(j))).read_bytes())}
print('PR',len(prs),[i for i,r in prs.items() if match(json.dumps(r).encode())])
p=Path('cache/five-full.fits.gz')
assert 'md5:'+hashlib.md5(p.read_bytes()).hexdigest()==next(r['checksum'] for r in json.load(open(out/'five'))['files'] if r['key']=='wide_binaries_5kpc.fits.gz')
t=set(map(int,ids))
with gzip.open(p) as f:
 for j in range(2):
  while True:
   b=f.read(2880);assert b
   if any(b[i:i+8].strip()==b'END' for i in range(0,2880,80)):break
 count=0
 while count<3286529:
  b=f.read(min(50000,3286529-count)*172);assert b
  for a,d in struct.iter_unpack('>qq156x',b):
   if a in t or d in t:print('5kpc',count,a,d)
   count+=1
 print('checked',count)
