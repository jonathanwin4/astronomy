from pathlib import Path
import subprocess
exec(Path('rv4frames.py').read_text().split('with cf.ThreadPoolExecutor')[0])
def retry(t):
 k,url=t
 f=Path('cache/nov-rv4'+k)
 if not f.exists():
  temp=str(f)+'.tmp'
  cmd=['curl.exe','-fsSL','--max-time','120','-o',temp,url]
  if not subprocess.run(cmd[:1]+['-C','-']+cmd[1:]).returncode or not subprocess.run(cmd).returncode:Path(temp).replace(f)
 if not fetch('rv4'+k,url,90):print('missing',k)
with cf.ThreadPoolExecutor(3) as p:list(p.map(retry,sorted(urls.items(),key=lambda x:x[0][3:])))
