from archive import tap
from pd4data import *
with cf.ThreadPoolExecutor(5) as p:
 a=p.submit(tap,'pd4local','select source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag from gaiadr4.gaia_source where 1=contains(point(\'ICRS\',ra,dec),circle(\'ICRS\',129.361335,0.303153,1)) and pmra is not null')
 list(p.map(get,[('map','https://raw.githubusercontent.com/legacysurvey/imagine/main/map/views.py'),('wd','https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/MNRAS/508/3877&-c=129.361335%20%2B00.303153&-c.rd=0.010&-out.add=_r'),('simb','https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/349/ps1&-c=129.361335%20%2B00.303153&-c.rd=0.009&-out.add=_r')]))
 a.result()
