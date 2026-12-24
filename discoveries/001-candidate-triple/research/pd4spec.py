from pd4data import *
with cf.ThreadPoolExecutor(5) as p:
 list(p.map(get,[(f'boss{k}',f'https://data.sdss.org/sas/dr{k}/eboss/spectro/redux/v5_13_2/spectra/lite/12525/spec-12525-58932-0600.fits') for k in (17,18)]+[('bossviz','https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=V/154&-c=129.361335%20%2B00.303153&-c.rd=0.009&-out.max=300&-out.add=_r')]))
tap('pd4ref','select source_id,ra,dec,phot_g_mean_mag,pmra,pmdec,ruwe from gaiadr4.gaia_source where 1=contains(point(\'ICRS\',ra,dec),circle(\'ICRS\',129.361335,0.303153,0.03))')
