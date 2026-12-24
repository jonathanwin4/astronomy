import numpy as np
from astropy.io import fits
h=fits.open('cache/nov-pd4boss17')
s=h[1].data
w=10**s['loglam'].astype(float);f=s['flux'].astype(float);iv=s['ivar'].astype(float)
if __name__=='__main__':
 print(w[[0,-1]],np.sum(iv>0))
 for x in [4102.9,4341.7,4862.68,6564.61,8185,8500,8544,8664]:
  print(x,[(round(w[i],1),round(float(f[i]),1)) for i in np.where(abs(w-x)<11)[0]])
 for x in range(3800,9900,300):
  m=(abs(w-x)<140)&(iv>0);print(x,round(float(np.median(f[m])),2),round(float(np.median(1/np.sqrt(iv[m]))),2))
 print([(k,h[2].data[k][0]) for k in h[2].columns.names if k in ['SPECOBJID','OBJID','EBOSS_TARGET0','EBOSS_TARGET1','SPECTROFLUX','RCHI2','Z','Z_ERR','CLASS','SUBCLASS']])
