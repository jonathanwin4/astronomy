# Component C investigation | 15 December 2026

Gaia DR4 3078230931087078016. No confirmed additional component. The strongest signal is angle-dependent astrometry. Both unresolved structure and measurement effects remain possible. Keep the candidate triple claim separate from this test.

## Gaia observations

Astrometry and photometry code (`pd4Cmotion.py`) and results (`pd4Cmotion.log`). Retrieved [positions](cache/pd4C2EPOCH_ASTROMETRY), light curve (`cache/pd4C2EPOCH_PHOTOMETRY`), images (`cache/pd4C2EPOCH_IMAGE`), RV parameters (`cache/pd4C2EPOCH_PARAMETERS_RVS_SINGLE`) and spectra (`cache/pd4C2EPOCH_SPECTRUM_RVS`) from ESA. Retrieval scripts pd4Cepoch.py, pd4Crvs.py and pd4Cvel.py include exploratory failed requests. Only the products linked here were used. See the [epoch astrometry definitions](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html).

65 of 70 transits contained 567 accepted along-scan CCD positions over 5.11 years. None of those 65 transit rows had blended or multipeak set. Fit equal-weight transit means, one parallax factor per transit, times relative to J2017.5 and a tangent-plane position and proper motion. Recovered east and north motions 4.593 and -29.445 mas/yr and parallax 3.320 mas, close to Gaia. Cross-validation left out each of 32 groups separated by more than four days.

| Model | RMS in fit (mas) | RMS held out (mas) |
|---|---:|---:|
| Standard five parameters | 0.267 | 0.315 |
| Add constant acceleration | 0.263 | 0.333 |
| Add sine and cosine of three times scan angle | 0.130 | 0.146 |
| Add both | 0.129 | 0.153 |

With the angle terms the acceleration estimate is -0.020 +/- 0.035 east and -0.014 +/- 0.035 north mas/yr (group jackknife). A time-varying harmonic gave 0.142 held-out RMS, only a small change. These are empirical models selected on this target, not an orbital solution or a calibrated companion probability. Time and angle sampling covary. The angle-only extension changes C's proper motion to (4.524,-29.514) mas/yr, a shift of about 0.14 km/s at 300 pc. Carry this as a sensitivity check, not a replacement catalogue solution.

Matched stars (`pd4Ctest.py`) and counts (`pd4Ctest.log`). Joined by ID within 0.5 arcsec between releases within two degrees. Of 140 others within 0.5 G mag and 0.25 BP-RP mag, 19 have at least as large a DR4 image harmonic, 12 have at least as high RUWE, three meet both the image and normalized motion-change thresholds. The latter uses quadrature catalogue errors per axis as a ranking only. With a 0.5 color tolerance 10/330 meet both. Unknown binary content and overlapping releases preclude a false-positive rate. No C entry in eight previously downloaded NSS tables.

Gaia widths (`pd4Cwidth.py`) and results (`pd4Cwidth.log`). A simple Gaussian fit to one-dimensional samples in 50 usable visits gave width modulation 0.0036 pixels versus residual scatter 0.0119. This uses no instrument line-spread calibration. Subaru shape check (`pd4Cshape.py`) found no clear extra elongation compared with references in g or DR3-layer r. Other fits have large residuals. Neither test excludes a tight companion.

67 G-band points. An exploratory period search peaked at 0.857 d, shifting to 4.801 d after removing second-harmonic angle dependence in 64 matched points. Neither is a secure orbital period. Gaia labels C SOLARLIKE. No eclipse classification inferred.

Velocity diagnostic (`pd4Cstack.py`) and results (`pd4Cstack.log`). All 31 RV rows are invalid with reason 2048 and absent individual velocities. The [Gaia documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu6spe/sec_cu6spe_intro/ssec_cu6spe_epochdataprod.html) describes the faint limit for individual velocities. A simple calcium-triplet filter applied to the 31 spectra gives broad unstable peaks under two trial frame conventions and early/late splits. The frame and calibration were not established for precision use. No velocity variation inferred. Cached DESI DR1 footprint shows no target at C. External VizieR request returned HTML, not a verified absence.

## Decision

A close structure could itself cause the scan-angle signal. A stable direction-dependent bias is sufficient to explain much of the residual pattern. No resolved second peak, repeatable spectroscopic orbit or convincing acceleration. The 2+2 interpretation additionally requires B's association with A and the wide system. Prioritize diffraction-limited imaging of C with measured contrast limits and repeated high-resolution velocities of C alone. No change to the submission.
