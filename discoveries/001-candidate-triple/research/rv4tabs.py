from rv4vac import *
with cf.ThreadPoolExecutor(3) as p:list(p.map(dl,[(k,base+'v1.0/rv_output/24052'+j+'/healpix/sv1/other/218/21872/rvtab_'+k+'-sv1-other-21872.fits') for j,k in [('0','coadd'),('1','spectra')] if False]+[('tab'+j,base+'v1.0/rv_output/24052'+j+'/healpix/sv1/other/218/21872/rvtab_'+k+'-sv1-other-21872.fits') for j,k in [('0','coadd'),('1','spectra')]]))
