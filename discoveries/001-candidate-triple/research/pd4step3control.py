from pd4step3 import *
U={'sima':'https://simbad.idia.ac.za/simbad/sim-coo?Coord=129.361335%20%2B0.303153&Radius=1&Radius.unit=arcmin&output.format=ASCII','simpos':'https://simbad.idia.ac.za/simbad/sim-coo?Coord=101.287%20-16.716&Radius=1&Radius.unit=arcmin&output.format=ASCII','openok':'https://api.openalex.org/works?search=Gaia%20Data%20Release%203&per_page=1','zenok':'https://zenodo.org/api/records?q=gaia&size=1','arxok':'https://export.arxiv.org/api/query?search_query=all:Gaia&max_results=1'}
for k,cat in [('wd','J/MNRAS/508/3877/maincat'),('vsx','B/vsx/vsx'),('wdsok','B/wds/wds')]:
 U['extra'+k]='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source='+cat+'&-c=129.361335%20%2B0.303153&-c.rs=600&-out.max=200&-out.add=_r'
U['gaiacontrol']=tap('https://gea.esac.esa.int/tap-server/tap/sync','select top 2 source_id,source_id_secondary from gaiadr4.nss_resolved_pair')
run(U)
