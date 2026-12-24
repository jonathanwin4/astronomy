from pd4step3 import *
U={'quad':'https://zenodo.org/api/records/25134536','five':'https://zenodo.org/api/records/17957444','exoCpos':'https://exofop.ipac.caltech.edu/tess/nearbytarget.php?id=432010197','simbad3':'https://simbad.cds.unistra.fr/simbad/sim-coo?Coord=129.361335%20%2B0.303153&Radius=65&Radius.unit=arcsec&output.format=ASCII'}
for k,cat in [('el','J/MNRAS/506/2269'),('wds','B/wds/wds'),('vsx','B/vsx/vsx'),('msc','J/ApJS/235/6/catalog'),('wd','J/MNRAS/508/3877')]:
 U['v'+k]='https://vizier.cds.unistra.fr/viz-bin/asu-tsv?-source='+cat+'&-c=129.361335%20%2B0.303153&-c.rs=80&-out.max=500&-out.all'
 U['j'+k]=U['v'+k].replace('vizier.cds.unistra.fr','vizier.nao.ac.jp')
for k in ['nss_two_body_orbit','nss_acceleration_astro','nss_multiple_orbits','nss_multiplicity','nss_non_linear_spectro']:
 U[k]=tap('https://gea.esac.esa.int/tap-server/tap/sync','select source_id from gaiadr4.'+k+' where source_id in ('+','.join(ids)+')')
for k in ['3078230862366830848','08372671+0018119','08372496+0018059','1237648721745412664']:
 U['git'+k]='https://api.github.com/search/issues?q='+u.quote('"'+k+'"')
run(U)
