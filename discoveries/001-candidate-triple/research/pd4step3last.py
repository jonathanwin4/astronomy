from pd4step3 import *
U={}
for k,cat in [('el','J/MNRAS/506/2269'),('vsx','B/vsx/vsx'),('wds','B/wds/wds')]:
 for host in ['tapvizier.cds.unistra.fr','tapvizier.u-strasbg.fr']:
  U[k+host]=tap('https://'+host+'/TAPVizieR/tap/sync',f'''select top 50 * from "{cat}" where 1=contains(point('ICRS',RAJ2000,DEJ2000),circle('ICRS',129.361335,0.303153,0.02))''')
 U['cfaretry'+k]='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source='+cat+'&-c=129.361335%20%2B0.303153&-c.rs=65&-out.max=100&-out.all'
for k,c in [('target','129.361335 0.303153'),('positive','101.287 -16.716')]:
 U['simfinal'+k]='https://simbad.u-strasbg.fr/simbad/sim-coo?Coord='+u.quote(c)+'&Radius=1&Radius.unit=arcmin&output.format=ASCII'
U['vsxapi']='https://www.aavso.org/vsx/index.php?view=api.list&ra=129.361335&dec=0.303153&radius=0.02&format=json'
U['exoCone']='https://exofop.ipac.caltech.edu/tess/target.php?id=129.361335%20%2B0.303153&json'
U['skyall']='https://api.github.com/repos/macrogrants/skydex/commits?per_page=1'
U['simcal']=tap('https://simbad.cds.unistra.fr/simbad/sim-tap/sync',"SELECT TOP 20 main_id,ra,dec FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',129.361335,0.303153,0.02))=1")
run(U)
