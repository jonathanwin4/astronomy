from rv4dl import *
base='https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/sv1/other/218/21872/'
with cf.ThreadPoolExecutor(3) as p:list(p.map(dl,[(k,base+k+'-sv1-other-21872.fits') for k in ('coadd','redrock')]+[('view','https://www.legacysurvey.org/viewer/desi-spectrum/dr1/targetid39627792937126884')]))
