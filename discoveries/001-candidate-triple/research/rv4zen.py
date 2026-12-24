from rv4dl import *
import gzip,hashlib
j=json.load(open('cache/nov-rv4zen'))
def query(i):
 x=j['files'][i];b=fetch('rv4zen'+str(i),x['links']['self']+'/content' if not x['links']['self'].endswith('content') else x['links']['self'],60)
 if not b:return
 assert hashlib.md5(b).hexdigest()==x['checksum'].split(':')[1]
 lines=gzip.decompress(b).decode().splitlines()
 hits=[a for a in lines if any(k in a for k in ['39627792937126884','3078230858072354432','3078230862366830848','3078230931087078016','083726.7'])]
 print(i,len(lines),lines[0][:160],len(hits),[a[:180] for a in hits[:3]])
with cf.ThreadPoolExecutor(3) as p:list(p.map(query,[5,6,7]))
