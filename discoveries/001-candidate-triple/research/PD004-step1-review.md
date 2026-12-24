# PD-004 | Step 1 gravitational compatibility review
17 December 2026 · 2MASS J08372671+0018119

**Decision.** Pass for physical plausibility of a candidate link. Binding and long-term stability remain undetermined. A-B is the stronger dynamical case. AB-C remains sensitive to depth, velocity uncertainties, mass weighting and the astrometric estimator. No fourth body assumed. No subsequent review steps performed.

## Results
The baseline masses in solar units are 0.20, 0.595 and 0.66 for A, B and C. These are assumptions. The reference fit below weights accepted CCD positions by inverse variance and allows a third scan-angle harmonic for C. The shared parallax of 3.316 ± 0.037 mas is a working hypothesis, corresponding to about 302 pc. A common distance is consistent with the catalogue parallaxes (3.339 ± 0.035 mas, chi-square 3.63 for two degrees of freedom). Neither test resolves the true line-of-sight separation.

| Link | Projected AU | Speed of fitted sky vector | Median sky speed [16th, 84th] | Maximum escape speed |
|---|---:|---:|---:|---:|
| A-B | 236 | 0.463 | 0.620 [0.304, 1.034] | 2.442 |
| AB center of mass to C | 8,030 | 0.270 | 0.411 [0.205, 0.678] | 0.567 |

Speeds are km/s. Taking the magnitude of a noisy two-component velocity shifts the median upward. The interval describes propagated measurement scatter, excluding uncertain masses and unmodeled systematics. Using the two-body approximation for each level, v_escape² = 1774.25 M/r with solar masses and AU. The projected distance gives the largest possible escape speed. At the fitted vectors and zero depth, absolute relative radial speeds must be below 2.398 and 0.498 km/s respectively. For AB-C a depth equal to the projected separation tightens the latter to about 0.39 km/s. A 0.60 km/s radial mismatch alone would exceed the baseline outer limit. Both links can pass for small nonzero depth and modest radial speeds, for example depth equal to projected distance and radial differences of 1.0 and 0.2 km/s respectively. These are examples, not measurements.

Only C has a catalogue velocity, +30.12 ± 5.15 km/s. The blended A/B spectra cannot provide a reliable center-of-mass velocity. A velocity of C affected by an inner companion would further complicate this comparison.

## What changed
| Estimator | Outer central speed | Fraction of draws above maximum escape speed |
|---|---:|---:|
| Catalogue motions as tabulated | 0.300 | 21.3% |
| Catalogue conditioned on a common parallax | 0.270 | 17.8% |
| Equal-weight visits, separate parallaxes, C harmonic | 0.627 | 69.0% |
| Weighted CCDs, separate parallaxes, C harmonic | 0.296 | 36.9% |
| Weighted CCDs, common parallax, C harmonic | 0.270 | 27.3% |
| Same with 0.3 mas extra CCD noise in quadrature | 0.269 | 27.3% |
| Weighted CCDs, common parallax, harmonics on all three | 0.277 | 30.4% |

Fractions are sensitivity diagnostics, not binding probabilities. The equal-weight solution is a meaningful warning. It treats poor and precise visits equally and has particularly large uncertainty for B. At separate parallaxes, weighting changes B's fitted east motion from 5.029 to 4.771 mas/yr. The latter agrees with the catalogue 4.780. In the weighted shared-distance fit leaving out each observing group gives outer central speeds 0.162–0.436 km/s. The equal-weight C-harmonic range is 0.220–0.800. Test choices were exploratory. No estimate independently replicates Gaia.

## Mass sensitivity
Keeping the other masses fixed and using the weighted shared-distance fit, changing B's mass to 0.15, 0.35, 0.595 or 0.85 solar masses gives outer fitted speeds of 0.172, 0.230, 0.270 and 0.294 km/s versus maximum escape speeds of 0.471, 0.517, 0.567 and 0.615. B's mass changes both the center of mass and its velocity. The low-mass trial is a stress test, not a classification. The table file also includes alternatives varying all three masses.

## Reproduction and limits
Run [pd4step1.py](pd4step1.py) from the project directory with the existing NumPy environment. [All 42 result rows](PD004-step1.csv) · [Run log](PD004-step1.log). The script checks counts and independently verifies escape-speed arithmetic. Missing radial ceilings indicate that the fitted sky speed already exceeds the maximum.

Inputs are cache/pd44.csv, cache/dec17AASTROMETRY3, cache/dec17BASTROMETRY3 and cache/pd4C2EPOCH_ASTROMETRY. Catalogue simulation uses the full within-source parallax and proper-motion 3 by 3 covariance, independent between sources, with 150,000 draws per scenario. Shared-parallax fits adjust both motion components by their covariance with parallax. Epoch models use 592, 453 and 567 accepted CCD positions in 67, 52 and 65 visits. The uncertainty calculation leaves out each of 33 time groups separated by gaps over four days across all stars together, then propagates the joint jackknife covariance as Gaussian. CCD weights include reported centroid variance and the source excess-noise term. Separate-parallax epoch tests adopt the catalogue distance scale only. Angular geometry uses catalogue positions. No multiplication of overlapping evidence or use of the 51 matched visits as additional data. Harmonics follow the [Gaia scan-angle model](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/sec_cu4nss_astrobin/ssec_cu4nss_astrobin_models.html) in simplified form without its constant offset.

Formal errors cannot fully describe close-pair blending, shared attitude calibration, parallax zero points or photocenter motion of an unresolved C. The calculation neglects small perspective terms and is an instantaneous hierarchical two-body screen, not an orbital integration. The next independent constraint for binding would be resolved repeated spectroscopy of A and B plus precise C velocities with gravitational-redshift corrections if appropriate.
