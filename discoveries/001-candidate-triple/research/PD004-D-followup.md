# Component D follow-up | 15 December 2026

**Decision.** C remains an unresolved-companion candidate. No independent detection of D, no secure C-D orbit, no confirmed quadruple. All results are exploratory. The SkyDex draft has not been modified.

## 1. Subaru test independent of Gaia pixels

[Empirical fits](pd4Dsubaru.py) | Results (`pd4Dsubaru.log`) | Width sensitivity (`pd4Dwidth.csv`) | Shape sensitivity (`pd4Dshape.csv`)

Use the Gaia hypotheses as fixed search positions. On HSC DR2-layer g and DR3-layer g and r cutouts, align five comparison profiles to C with free position, flux and sky. Project out the local fit derivatives and measure the signed amplitude of a shifted copy. Fit reference stars in turn with the others. Inject copies into comparison stamps before refitting. The two g products can share data. The earlier poor r and z fits were excluded. Model the same flux ratio in each band only as a sensitivity test.

At 196 mas and PA 140 degrees, nominal signed coefficients are 0.073, 0.085 and 0.880. Adding a width nuisance term gives 0.057, 0.060 and 0.179. For the g layers 180 degrees scores higher (0.090 and 0.094), and the r layer favors 270 degrees among eight trials. Allowing additional ellipticity derivatives gives 0.132, 0.135 and 0.251 at 140 degrees. These are unstable linear projections, not physical flux measurements. At 116 mas the baseline r projection even exceeds unity. Injecting a 1.58% copy at 196 mas changes the inferred coefficients by roughly the expected amount, but the comparison-star offsets can be much larger. C is brighter than its templates. Saturation, color, subpixel sampling and PSF mismatch are not calibrated. No secure second peak or exclusion limit.

## 2. Gaia comparison sample

Control scores (`pd4Dcontrols.csv`) | Scoring (`pd4Dcontrols.py`) | Batch retrieval (`pd4Dbatch.py`) | [Individual retrieval](pd4Dsingle.py) | [CRC verification](pd4Dunpack.py)

Of 35 additional source files recovered, 19 qualified. Including the original eight, 1 of 27 controls scored higher than C. C improved prediction by 5.79%, compared with 6.49% for Gaia DR4 3078724921045427840.

Retain the original feature scaling from eight matched stars. Rank the improvement in held-out squared error from a two-source profile versus an angle-independent baseline. Use the same 18-sample configuration and at least 25 usable visits. Nearest matches in magnitude and color were preselected with RUWE below 1.1 and no multi-peak flag. C has higher RUWE. Comparisons are neither certified singles nor a random field sample. Timeouts affected batch retrieval. Only complete entries passing their own CRC and source-ID checks were recovered from incomplete ZIPs. Acquisition failures and unsuitable windows reduce coverage. The control statistic cannot be interpreted as a false-alarm probability.

## 3. Conditional physical classification

[Calculations](pd4Dphysical.py) | Results (`pd4Dphysical.log`) | [Dwarf sequence](https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt) | [White dwarf cooling tracks](https://www.astro.umontreal.ca/~bergeron/CoolingModels/)

Assume D shares C's 299.52 pc distance and its G flux ratio is 0.0158 or 0.0215. Correct for C's catalogued flux including D. G is 20.06 to 20.39, absolute G 12.68 to 13.01 without extinction, 12.06 to 12.39 with Gaia's model AG of 0.617. The catalogued extinction and temperature assume a stellar model and are not independent constraints.

Nearest tabulated dwarf examples are M4.5 to M5.5, 0.12 to 0.18 solar masses. Hydrogen-atmosphere log g 8 models near 8000 to 10500 K also fit G. Both leave plausible primary colors. Using the catalogue absolute Ks estimate as a primary proxy suggests about 0.03 to 0.06 mag of additional Ks light for a dwarf and roughly 0.001 mag for these white dwarfs. These predictions do not measure D's color or demonstrate a coeval system.

## 4. Joint prediction tests

[Fixed scenarios](pd4Dorbit.py) | Output (`pd4Dorbit.log`) | [Joint grid](pd4Djoint.py) | Output (`pd4Djoint.log`)

Test simple face-on circular orbits at the projected radius, primary mass 0.674 solar masses and example companion masses 0.16 and 0.59. Include primary reflex motion and a Gaussian centroid response of sigma 45 mas. The examples span periods of 182 to 493 years. Test both senses of rotation. Fit a separate empirical model using the third scan harmonic. Adding across-scan rate, across-scan coordinate and subpixel phase terms to that harmonic changed leave-group-out error from 0.151 to 0.162 mas. This limited diagnostic does not exhaust instrumental effects.

The fixed 116 mas hypothesis favors the astrometry but gives virtually no improvement in the images. The 196 mas hypothesis does better in the images. To avoid choosing the geometry on the held-out observations, reselect parameters within each of four chronological training subsets. Joint grid uses 80 to 240 mas, 10-degree steps, five flux ratios 1 to 4%, and mass 0.16. Equal weight to normalized astrometric and image errors is an analysis choice. Results from 65 astrometric and 50 image visits share Gaia measurements.

| Model | Astrometric RMS (mas) | Image squared error reduction |
|---|---:|---:|
| Empirical scan harmonic with constant image features | 0.161 | baseline |
| Static pair | 0.170 | 3.86% |
| Circular pair | 0.170 | 3.93% |

The four folds selected PA 140 degrees but separations ranged from 140 to 200 mas. Rotation direction changed. The difference of 0.000003 mas between static and orbit models is negligible. Alternative inclinations, eccentric orbits and detailed instrument calibration remain untested. No binding probability is inferred.

## Next observation

Use diffraction-limited imaging of C, Gaia DR4 3078230931087078016, to search 0.09 to 0.24 arcsec across all angles. Prioritize the 140 to 145 degree axis and its opposite. Aim for contrast of at least five magnitudes in an optical band and a measured detection limit from injected companions. A second band distinguishes a red dwarf from a blue source. If resolved, repeat for relative motion. Establishing an actual quadruple additionally requires B's membership and gravitational binding of both subsystems and the outer pair.
