# PD-004 velocity tests | 14 December 2026

The inner blend shows a credible night-to-night shift. Its amplitude depends on the method. The current measurements do not establish an orbit, identify the varying component or fix the system velocity.

## March 27 minus March 28, 2021

| Measurement | Difference in km/s |
|---|---:|
| Published DESI velocities, weighted by inverse variance | +8.07 ± 0.88 |
| Direct comparison of seven absorption regions | +5.72 ± 1.48 |
| H-alpha emission, earlier Gaussian fits | +6.38 ± 3.10 |
| First exposure of each night, absorption regions | +2.91 ± 2.37 |
| Second exposure of each night, absorption regions | +4.09 ± 2.99 |

These tests reuse the same data. Errors are formal and exclude calibration, blending, changes in line spread and noise in the estimated spectral derivative. Do not combine the rows as independent evidence. The separate exposure comparisons are individually weak. The overnight comparison uses new spectra formed by weighting pixels from both exposures per night, so it need not equal their average shift.

I compared nights directly using the local slope of their smoothed mean spectrum, allowing continuum and scale adjustments. Six of seven windows gave positive differences. The region 6670–6850 Å gave −8.36 ± 10.80 km/s. Dropping any one region gives +5.21 to +6.42 km/s. Within-night tests gave +0.26 ± 2.68 and +1.82 ± 2.66 km/s. This argues against a single feature driving the result. Different algorithms and individual exposures leave the physical amplitude uncertain.

## Activity, fiber placement and comparison stars

Across all eight exposures H-alpha emission equivalent width ranges from 4.07 to 5.27 Å. Constant strength and constant fitted width have nominal chi-square p values 0.42 and 0.93. March 27 minus 28 changes are +0.57 ± 0.48 Å in equivalent width and −0.003 ± 0.069 Å in Gaussian width. There is no clear accompanying flare signature. Activity can shift absorption profiles without a measurable emission change.

Spearman correlations with pipeline velocity are +0.23 for the fiber position projected toward B, −0.38 for the red-to-near-IR continuum ratio and +0.19 for H-alpha strength. These are exploratory checks with only four nights. Recorded fiber coordinates and colors cannot fully describe seeing or differential light losses.

The new comparison requires all four March 27–28 exposures with zero RVS_WARN and individual formal errors below 3 km/s on DESI petal 8. Of 185 comparison targets, 58 had median fitted temperature below 4500 K and median velocity error between 0.5 and 2 km/s. Their median shift was +0.07 km/s and the central 90% ranged from −1.84 to +3.07. None exceeded 8 km/s in absolute value. This is a comparison sample, not a false-alarm probability. The earlier 184-star sample additionally required coverage outside these nights.

## Interpretation

The resolved wide orbit cannot explain a real shift this fast. A close companion remains possible alongside activity or target-specific measurement effects. Spatially separate A and B and obtain repeated high-resolution spectra over several nights with intra-night sampling, simultaneous wavelength calibration and activity diagnostics. Test for repeatable absorption shifts independent of line shape and fiber illumination before inferring a companion.

[Exposure diagnostics](PD004-diagnostics.csv) · Results (`pd4windows.log`) · [Activity and control code](pd4variation.py) · Window comparison code (`pd4windows.py`) · [DESI source](https://data.desi.lbl.gov/doc/releases/dr1/vac/mws/)
