import io,zlib,numpy as np
from pathlib import Path
from astropy.io import fits
co=fits.open('cache/nov-rv4coadd')
ex=co['EXP_FIBERMAP'].data;tid=39627792937126884
arms=[]
for id in [75108,80941]:
 fn=Path('cache/nov-rv4b8-%08d'%id)
 raw=zlib.decompressobj(31).decompress((fn if fn.exists() else fn.with_suffix('.tmp')).read_bytes())
 h=fits.open(io.BytesIO(raw))
 assert h[0].header['EXPID']==id and h[0].header['CAMERA']=='b8'
 for k in ['FLUX','IVAR','MASK','WAVELENGTH']:
  print(id,k,h[k].verify_checksum(),h[k].verify_datasum())
  assert h[k].verify_checksum()==h[k].verify_datasum()==1
 r=fits.open('cache/nov-rv4r8-%08d'%id)['FIBERMAP'].data
 j,=np.where(r['TARGETID']==tid)[0]
 fiber,=ex['FIBER'][(ex['TARGETID']==tid)&(ex['EXPID']==id)]
 assert r['FIBER'][j]==fiber and fiber%500==j
 print('fiber',fiber,'index',j)
 if 'FIBERMAP' in h:assert h['FIBERMAP'].data['TARGETID'][j]==tid
 x=h['WAVELENGTH'].data;y=h['FLUX'].data[j];w=h['IVAR'].data[j]*(h['MASK'].data[j]==0)
 print('median pixel SNR',np.median(y*np.sqrt(w)))
 arms.append((id,x,y,w))
