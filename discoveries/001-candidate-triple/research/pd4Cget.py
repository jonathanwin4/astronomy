import subprocess,concurrent.futures as cf
from archive import tap
def run(x):
 if x=='control':
  return tap('pd4Ccontrols',"select source_id,ra,dec,phot_g_mean_mag,bp_rp,ruwe,ipd_gof_harmonic_amplitude,ipd_frac_multi_peak,astrometric_excess_noise,astrometric_gof_al,pmra,pmdec,pmra_error,pmdec_error from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',129.354045,0.301482,2)) and phot_g_mean_mag between 15.37 and 16.37")
 url='https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_'+x+'&ID=Gaia+DR4+3078230931087078016'
 if x=='spec':url='https://vizier.cds.unistra.fr/viz-bin/asu-tsv?-source=V/164/dr5,V/154/sdss16,III/286/catalog,III/284/allstars&-c=129.354045%20%2B0.301482&-c.rs=5&-out.add=_r'
 subprocess.run(['curl.exe','-sSL','--max-time','25',url,'-o','cache/pd4C'+x])
with cf.ThreadPoolExecutor(5) as p:list(p.map(run,['control','ASTROMETRY','PHOTOMETRY','RV','spec']))
