from pd4step3 import *
import csv,xml.etree.ElementTree as ET
for k in ['extrawd','extravsx','extrawdsok']:
 l=[float(i.split('\t')[0]) for i in (out/k).read_text(errors='replace').splitlines() if i.strip() and i.strip()[0].isdigit()]
 print(k,len(l),min(l))
for f in out.glob('git*'):
 if f.suffix:continue
 a=json.loads(f.read_bytes());print(f.name,a['total_count'],[(r['number'],r['title'][:42]) for r in a['items'] if any(i in str(r) for i in ('08372671+0018119','08372496+0018059'))])
print(json.loads((out/'openok').read_bytes())['meta']['count'],json.loads((out/'zenok').read_bytes())['hits']['total'],ET.parse(out/'arxok').find('.//{*}totalResults').text)
for i in range(3):
 a=json.loads((out/('exo'+str(i))).read_bytes());print(a['basic_info']['tic_id'],a['stellar_companions'])
print('q7 checksum',hashlib.md5((out/'q7').read_bytes()).hexdigest(),json.loads((out/'quad').read_bytes())['files'][0]['checksum'])
with open('PD004-step3-sources.csv','w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['response','UTC','url','sha256','bytes'])
 for p in sorted(out.glob('*.json')):
  a=json.loads(p.read_bytes());d=p.with_suffix('').read_bytes();assert hashlib.sha256(d).hexdigest()==a['sha256']
  w.writerow([p.stem,a['utc'],a['url'],a['sha256'],len(d)])
