from pd4step3 import *
U={}
for k in ['five4el','five4wds','five4msc','five4tic','five4wise','vsx']:
 U['cds'+k]=json.load(open(out/(k+'.json')))['url'].replace('vizier.cfa.harvard.edu','vizier.cds.unistra.fr').replace('0.09','0.05')
U['msclist']=json.load(open('cache/nov-pd4msc26.receipt.json'))['url']
for k,point in [('sim2','129.361335,0.303153,0.02'),('simok','101.287,-16.716,0.02')]:
 U[k]=tap('https://simbad.cfa.harvard.edu/simbad/sim-tap/sync',f"select main_id,otype,ra,dec,nbref from basic where 1=contains(point('ICRS',ra,dec),circle('ICRS',{point}))")
for k,tic in enumerate(aliases[5:8]):U['exo'+str(k)]='https://exofop.ipac.caltech.edu/tess/target.php?id='+tic+'&json'
U['nedC']='https://ned.ipac.caltech.edu/srs/ObjectLookup?name=2MASS%20J08372496%2B0018059'
U['skyissues']='https://api.github.com/search/issues?q='+u.quote('repo:macrogrants/skydex '+ids[1])
U['gaia']=tap('https://gea.esac.esa.int/tap-server/tap/sync','select source_id,ra,dec from gaiadr4.gaia_source where source_id in ('+','.join(ids)+')')
for k,words in [('ids',aliases[:5]),('alias',aliases[5:]+['083726.71+001811.6']),('coords',['129.361335','129.36134','129.354045','08 37 26.71','08 37 24.96'])]:
 q=' OR '.join('"'+s+'"' for s in words)
 U['open'+k]='https://api.openalex.org/works?per_page=10&search='+u.quote(q)
 U['zen'+k]='https://zenodo.org/api/records?size=10&q='+u.quote(q)
 U['arx'+k]='https://export.arxiv.org/api/query?search_query='+u.quote(' OR '.join('all:"'+s+'"' for s in words))
U['tns']='https://www.wis-tns.org/search?ra=129.361335&decl=0.303153&radius=60&coords_unit=arcsec'
U['exopos']='https://exofop.ipac.caltech.edu/tess/nearbytarget.php?ra=129.361335&dec=0.303153&rad=1'
run(U)
