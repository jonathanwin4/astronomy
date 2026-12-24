import gzip
from pathlib import Path
from pdnov import fetch
import json
for p in Path('cache').glob('nov-rv4?8-????????'):
 try:
  with gzip.open(p) as f:
   while f.read(1024*1024):pass
 except Exception:
  print('bad',p,flush=True)
  url=json.loads(Path(str(p)+'.receipt.json').read_text())['url']
  raw=fetch(p.name[4:]+'fixed',url,100)
  assert raw and gzip.decompress(raw)
  p.write_bytes(raw);fetch(p.name[4:],url)
  print('fixed',p)
