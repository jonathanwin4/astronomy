# PD-004 | Follow-up priority, 14 December 2026

High priority for a short spectroscopic check within this project. Moderate priority for a major observing campaign until the variable component is identified. No companion detection or discovery claim.

## Bisectors

Code (`pd4bis.py`) and results (`pd4bis.log`). I cross-correlated the four March 27–28 exposures with high-pass filtered M5 and M6 templates. The span is the average midpoint at 30–40% of peak height minus that at 60–70%. I estimated conditional noise with 201 Gaussian pixel perturbations per exposure. Near-infrared March 27 minus March 28 spans were −0.51 ± 0.84 and −1.09 ± 0.75 km/s. These correlated tests show no compelling asymmetry change. Red-arm uncertainty failed because some simulated profiles lacked clean crossings. Instrumental resolution, blending and activity can conceal line distortions. No independent exclusion of activity follows.

## Orbit and geometry

[Scan](pd4physical.py) and results (`pd4physical.log`). Circular fits to eight velocities, control-median corrected, 1.5 km/s extra scatter and a soft 30.125 ± 5.4 km/s prior on the velocity center. This explicitly favors compatibility with C and cannot independently test binding. The five examples are separated by at least roughly 10% in period. Columns give days, penalized chi-square, center and semiamplitude in km/s, minimum Jupiter masses, separation and both Roche lobe radii in solar radii. Assume 0.2 solar masses for A and edge-on geometry. All permit a 0.25 solar-radius primary and a 0.10 solar-radius companion. The shortest example allows only 0.116 solar radii for the companion. Larger bodies could overflow. Inclination, jitter, unknown true primary mass and severe sampling aliases prevent classification.

## Light curves

[TESSCut](https://mast.stsci.edu/tesscut/) sectors 34, 61, 88. [Extraction](pd4phot.py), periodograms (`pd4phot.log`), box tests (`pd4box.py`), box results (`pd4box.log`). The A/B and C apertures overlap at about 1.3 pixels separation. TARS refers to C. Short-period scans used a 0.95 day median filter and 0.2–1 day periods. Fixed-period box searches used all five examples including 4.165 days, longer filtering where appropriate and 0.48–1.56 hour durations. Reused 103 clean ZTF r measurements. No convincing repeating signal attributable to A. Sector 61 has a nominal 5.2 signal-to-noise dip at 0.759 days in the inner aperture, also seen toward C at the same phase. Other sectors do not reproduce that phase at the tested period. Scores are uncorrected for searching multiple phases, durations and correlated noise. Long gaps amplify small period errors. No eclipse exclusion or mass limit follows.

## Observing decision

Prioritize spectra resolving A/B at 0.78 arcsec with repeated visits within and across nights, simultaneous calibration and activity diagnostics. Obtain C velocities as a control and for binding. First establish repeated motion in one star before treating this as a companion search. The wide pair is already catalogued and triple priority remains open.
