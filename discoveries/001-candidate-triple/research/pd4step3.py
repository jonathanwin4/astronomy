import json,hashlib,subprocess,concurrent.futures as cf,urllib.parse as u,datetime
from pathlib import Path
out=Path('cache/step3');out.mkdir(exist_ok=True)
ids=['3078230858072354432','3078230862366830848','3078230931087078016']
aliases=ids+['08372671+0018119','08372496+0018059','432010197','803756048','432009044','39627792937126884','452-044156','083726.71+001811','083724.96+001805']
def get(item):
 k,url=item;p=out/k
 if not p.exists():
  tmp=out/(k+'.part')
  c=subprocess.run(['curl.exe','-fsSL','--max-time','55','-o',str(tmp),url],capture_output=True)
  if c.returncode:print(k,c.stderr.decode(errors='replace')[:90],flush=True);return
  tmp.replace(p)
 b=p.read_bytes()
 (out/(k+'.json')).write_text(json.dumps(dict(url=url,sha256=hashlib.sha256(b).hexdigest(),utc=datetime.datetime.fromtimestamp(p.stat().st_mtime,datetime.timezone.utc).isoformat())))
 print(k,len(b),[a for a in aliases if a.encode() in b],b[:25],flush=True)
def run(U):
 with cf.ThreadPoolExecutor(6) as pool:list(pool.map(get,U.items()))
def tap(server,q):return server+'?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY='+u.quote(q)
if __name__=='__main__':
 U={k:'https://skydex.org/'+k+'.txt' for k in ['llms','submit','search']}
 U.update(msc='https://www.ctio.noirlab.edu/~atokovin/stars/',skyrepo='https://codeload.github.com/macrogrants/skydex/tar.gz/refs/heads/main')
 for i in range(1,5):U['prs'+str(i)]='https://api.github.com/repos/macrogrants/skydex/pulls?state=open&per_page=100&page='+str(i)
 for k in ['triples_catalog','triples_all_r_chance_score','resolved_quads_500pc','unresolved_higher_order_multiples','five4el','five4wds','five4msc','five4tic','five4wise']:
  U[k]=json.load(open('cache/nov-'+k+'.receipt.json'))['url']
 q=','.join(ids)
 for table,k,l in [('nss_resolved_pair','source_id','source_id_secondary'),('gbms_multiples','source_id1','source_id2'),('optical_pair','source_id','source_id_secondary')]:
  U[table]=tap('https://gea.esac.esa.int/tap-server/tap/sync',f'select {k},{l} from gaiadr4.{table} where {k} in ({q}) or {l} in ({q})')
 for k,point in [('sim','129.361335,0.303153,0.02'),('simcontrol','101.287,-16.716,0.02')]:
  U[k]=tap('https://simbad.cds.unistra.fr/simbad/sim-tap/sync',f"select main_id,otype,ra,dec,nbref from basic where 1=contains(point('ICRS',ra,dec),circle('ICRS',{point}))")
 U['ned']='https://ned.ipac.caltech.edu/srs/ObjectLookup?name=2MASS%20J08372671%2B0018119'
 U['vsx']='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=B/vsx/vsx&-c=129.361335%20%2B0.303153&-c.rs=65'
 run(U)
