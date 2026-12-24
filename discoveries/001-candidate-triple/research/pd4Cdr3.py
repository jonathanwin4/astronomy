from archive import tap
tap('pd4Cdr3',"select source_id,ra,dec,phot_g_mean_mag,bp_rp,ruwe,ipd_gof_harmonic_amplitude,ipd_frac_multi_peak,astrometric_excess_noise,astrometric_gof_al,pmra,pmdec,pmra_error,pmdec_error from gaiadr3.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',129.354045,0.301482,2)) and phot_g_mean_mag between 15.3 and 16.45")
