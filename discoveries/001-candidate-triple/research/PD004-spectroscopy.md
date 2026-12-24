# PD-004 | White dwarf and velocity follow-up

13 December 2026 · No discovery claim or submission

**Assessment.** B is a strong white dwarf candidate, plausibly hydrogen-rich. The old low velocity from the blended SDSS spectrum is unreliable as a system velocity. The combination of shared proper motion and compatible average velocities supports follow-up. Gravitational binding remains unverified. The March DESI measurements flag possible short-period variability.

Velocity chart (`PD004-velocities.html`) · Independent imaging (`PD004-imaging.html`) · [Earlier astrometry](PD004-investigation.md) · [DESI exposure measurements](PD004-epochs.csv) · [Independent line fits](PD004-lines.csv)

## Evidence for B

At a shared 299.52 pc, B has absolute Gaia G = 12.90. Using blended SDSS g,r ≈ 20.00,19.32 and Subaru B/A flux ratios 1.98,0.59 gives approximate absolute magnitudes g = 13.06 and r = 13.01. The alternative Legacy ratios give 13.10 and 13.17. Filter differences, extinction, variability and blending were not calibrated out. The estimate assumes the shared distance it cannot independently prove.

The closest tested [Montréal cooling grid](https://www.astro.umontreal.ca/~bergeron/CoolingModels/) point for both flux splits is 8,000 K and log g = 8. The hydrogen grid gives 0.595 solar masses and 1.11 Gyr of cooling, the helium grid 0.576 and 1.17 Gyr. These are examples conditional on the assumed distance, flux split and grid. Neither the mass nor age is a direct measurement. Cooling excludes the progenitor lifetime.

I fitted [M-dwarf templates](https://github.com/jbochanski/SDSS-templates) plus [Koester hydrogen atmospheres](https://svo2.cab.inta-csic.es/theory/newov2/index.php?models=koester2) at log g = 8, testing 6,000–11,000 K in 500 K steps, or a smooth blackbody. The templates had independent nonnegative amplitudes. The 3900–8900 Å fits mask line cores, multiple atmospheric regions and flagged pixels. Mean squared residuals weighted by inverse variance are descriptive, since templates and instrumental resolution are imperfect.

| Spectrum | M alone | M + blackbody | M + hydrogen WD | Preferred WD grid temperature |
|---|---:|---:|---:|---:|
| eBOSS | 5.54 | 0.898 | 0.877 | 7,500 K |
| DESI | 5.40 | 2.054 | 2.049 | 6,500 K |

Both favor a blue component and a late M spectrum. The small advantage over a smooth continuum does not establish atmospheric composition. At 8,000 K, local fits allowing quadratic continuum and an M6 template within 100 Å either side of each line favor broad H-beta absorption by about 3.3 and 3.2 formal errors, H-gamma by 3.4 and 2.0, respectively. Other lines are weaker. Narrow emission is superimposed. The broad feature velocity uncertainty in eBOSS alone is roughly 90 km/s at this temperature. Any precise WD velocity would also require a gravitational-redshift correction. Different fiber losses and flux calibrations limit temperature inference. No spatially isolated spectrum of B was recovered.

No matching target ID appeared in the [DESI DR1 white dwarf exposure table](https://zenodo.org/records/23453342), and none of the three Gaia IDs appeared in its main catalog. That does not rule out a blended WD or establish novelty.

## Remeasured velocities

The [SDSS spectrum](https://data.sdss.org/sas/dr17/eboss/spectro/redux/v5_13_2/spectra/full/12525/spec-12525-58932-0600.fits) includes four exposures in one visit. The original 12.49 ± 9.10 km/s is a single-template pipeline redshift converted to speed. I used [vacuum wavelengths](https://www.sdss4.org/dr17/spectro/spectro_basics/) without applying a second heliocentric correction. Gaussian emission plus local linear continuum gives H-alpha 38.6 ± 5.9 km/s and H-beta 7.1 ± 10.4. Removing a trial WD raises H-beta to 11–14 km/s. Fifteen M-star template fits over seven red windows give 36–43 km/s with typical formal errors of 3 km/s. Window variation exceeds those errors. The exact cause of the pipeline offset remains uncertain.

[DESI DR1](https://data.desi.lbl.gov/doc/releases/dr1/vac/mws/) target 39627792937126884, SV1 other, HEALPix 21872, fiber 4142, is centered near A. The [coadded RVSpecFit record](https://data.desi.lbl.gov/public/dr1/vac/dr1/mws/iron/v1.0/rv_output/240520/healpix/sv1/other/218/21872/rvtab_coadd-sv1-other-21872.fits) gives 32.78 ± 0.36 km/s. Redrock gives 32.59 ± 0.36 from the same data. DESI coadd emission gives H-alpha 37.5 ± 1.2 and H-beta 30.9 ± 4.9. The coadd differs from C's Gaia velocity, 30.12 ± 5.15, by 2.66 ± 5.17 km/s. This is compatible within measurement errors but too imprecise for binding. A dominates red light. The coadd is not a barycentric velocity of the inner orbit.

| 2021 date | Two-exposure weighted mean (km/s) |
|---|---:|
| Feb 8 | 28.43 ± 0.73 |
| Mar 18 | 36.33 ± 0.91 |
| Mar 27 | 36.97 ± 0.59 |
| Mar 28 | 28.90 ± 0.66 |

[Individual DESI RVs](https://data.desi.lbl.gov/public/dr1/vac/dr1/mws/iron/v1.0/rv_output/240521/healpix/sv1/other/218/21872/rvtab_spectra-sv1-other-21872.fits) have zero RVS_WARN. Errors are formal. Of 184 comparison stars on the same spectrograph with two usable measurements on each March 27 and 28, the median overnight difference was +0.47 km/s. Only one exceeded 8 km/s in absolute value. February showed larger common offsets. These are empirical checks, not a probability of a companion.

I also extracted the target from all 16 red and near-infrared calibrated exposure files. Relative shifts against the combined DESI spectrum independently of the RV pipeline show March 27 minus 28 differences of +6.22 ± 2.14 km/s (red) and +4.83 ± 0.86 (near infrared). H-alpha gives +6.38 ± 3.10. These use the same observations and share calibration errors and template noise. The pipeline difference is +8.07 ± 0.88. The direction persists, but the amplitude depends on method. A true overnight change of this scale cannot be due to the resolved 235 AU orbit. Unresolved multiplicity, activity and target-specific blending or instrumental effects remain open.

## Binding test

For illustrative masses A = 0.15, B = 0.595, C = 0.55 solar masses, the projected outer separation of approximately 8,000 AU gives escape speed at most 0.536 km/s. The sky-plane speed is about 0.308 km/s. At the central motions, the remaining line-of-sight allowance is at most 0.44 km/s for the AB center of mass relative to C. Two alternative mass combinations give 0.48 and 0.56. The inner A–B radial difference is limited to about 2.33 km/s in the first case. Neither B's systemic velocity nor the three-dimensional separations are established. If another companion exists, the masses and motion must be recomputed.

Priority observations are repeated spatially resolved spectra of A and B, precise multi-epoch velocities of C, and continued relative astrometry. Test A for a short orbit and measure B's gravity and gravitational redshift before inferring the outer systemic motion. Target relative velocity precision well below 0.4 km/s. Even matching velocities cannot alone determine depth.

## Reproduction

Use python. eBOSS fit (`rv4.py`), photometry (`rv4wd.py`), spectral grid (`rv4decomp.py`), velocity sensitivity (`rv4profile.py`), DESI exposure extraction (`rv4epochs.py`), DESI spectral decomposition (`rv4desimodel.py`), comparison stars (`rv4controls.py`), individual frame fits (`rv4lines.py`), plot (`rv4plot.py`). Run rv4epochs.py before the DESI decomposition and rv4plot.py last. Cached inputs have URL and checksum receipts.
