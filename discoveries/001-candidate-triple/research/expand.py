import concurrent.futures as cf, csv,json
from archive import tap
from pathlib import Path
def fetch(pair):
 x,y=pair
 name=f'sky{x}_{y}'
 w=f" FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{x},{y},10)) AND parallax>3.3 AND parallax_over_error>7"
 try:
  n=int(tap(name+'count','SELECT count(*) AS n,min(parallax) AS p'+w)[0]['n'])
  if n>=100000:return 0
  r=tap(name,'SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,ruwe,phot_g_mean_mag'+w)
  assert n==len(r)==len(set(t['source_id'] for t in r))
  Path(name+'.ok').write_text(str(n))
  return n
 except Exception as e:
  print('retry later',name,str(e)[:100],flush=True)
  return 0
if __name__=='__main__':
 fields=[(x,y) for y in (0,30,-30) for x in range(12,360,24) if y!=30 or abs(x-202)>36]
 total=69233
 with cf.ThreadPoolExecutor(3) as pool:
  for j in range(0,len(fields),3):
   total+=sum(pool.map(fetch,fields[j:j+3]))
   print('TOTAL',total,flush=True)
   if total>=1000000:break
