# PD-004 follow-up | 14 December 2026

**Working classification — candidate triple with unexplained velocity variation.** The earlier record establishes A–C as a catalogued wide pair. A and B are distinct sources in Subaru images. Neither gravity nor priority is established for the three together. A fourth star is a hypothesis.

## Fourth component

DESI measured the blended A/B light eight times over four nights. The March 27–28 shift of 8.07 ± 0.88 km/s persists in separate spectral regions. At 235 AU even a one-solar-mass perturber can accelerate a star by at most 0.0000093 km/s in a day. The resolved orbit cannot explain it. Instrumental effects, changing fiber illumination, activity and an additional close companion remain viable. See the [velocity investigation](PD004-spectroscopy.md).

Trial circular fits (`x4joint.py`) subtract the exposure control median and scan 25,000 periods from 0.2 to 20 days. At each frequency the fit allows a constant, sine and cosine term. The 0.43, 0.293 and 0.822 day examples give chi-squares of 0.87, 1.03 and 1.84 and quite different velocity centers of 25.7, 29.1 and 15.3 km/s. Adding a 1.5 km/s error floor preserves the ambiguity. These are examples of underdetermination, not detected periods. No phase-independent systemic velocity follows from the combined DESI measurement.

ZTF analysis (`x4ztf.log`) used unflagged observations with magnitude error below 0.2, per-object median subtraction, a 0.015 mag floor and a 0.1–100 day Lomb–Scargle scan. The inner blend has 103 usable r observations, 0.063 mag scatter and no convincing periodic signal (nominal false-alarm probability 0.93). C has 491 g and 62 each in r and i. Its 0.99755 day g signal is close to the observing cadence, fails the split-half test and lacks confirmation in r or i. Gaia labels C SOLARLIKE, not an orbital solution. No eclipse exclusion follows from sparse cadence.

## Ultraviolet and evolution

[GALEX merged catalog](https://galex.stsci.edu/data/GR6/pipe/01-vsn/18133-MISWZN09_24358_0202/d/01-main/0001-img/07-try/MISWZN09_24358_0202-xd-mcat.fits.gz) object 2943843564826665949 is within 1 arcsec of both propagated positions. Near-UV magnitude 21.92 ± 0.10, no reported far-UV magnitude. No comparable match within 3 arcsec of C. The 8,000 K hydrogen model predicts 22.09 before extinction at 299.52 pc. The near-UV measurement combines both stars.

Model sensitivity (`x4joint.log`) uses approximate g,r,G,NUV weights corresponding to 0.15,0.18,0.15,0.30 mag. I bracketed no reddening and the full IRSA line-of-sight estimate (`cache/nov-x4dust`) E(B−V) = 0.0343 with illustrative extinction coefficients 3.3,2.3,2.6,8. Assuming all NUV light is B's, hydrogen and helium [cooling grids](https://www.astro.umontreal.ca/~bergeron/CoolingModels/) both select 8,000–8,500 K, roughly 0.58–0.60 solar masses. If B contributes half, a 7,000 K lower-gravity grid point wins. These are conditional examples, not confidence limits. A's emission means activity could supply UV light. The two blended spectra support a blue component. Hydrogen composition remains uncertain.

Gaia GBMS (`cache/x4gbms.csv`) marks both objects outside its clean subset. B has scan_angle_spurious true, high excess flux and dens_wd zero. The [flag](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_performance_verification/ssec_dm_gbms.html) warrants caution with B's astrometry and combined colors. Independent imaging still resolves B. Gaia XP fits give nominal ages around 6 Gyr for A and C, but C's fitted monochromatic extinction of 0.87 mag exceeds the roughly 0.11 mag visual extinction suggested by the dust column. A is blended. The WD cooling time near 1 Gyr excludes its progenitor lifetime. These data neither establish nor rule out coevality.

## Binding and prior records

No C velocity recovered in the LAMOST DR9 low- or medium-resolution 0.012-degree cones centered on A or Gaia DR3 RAVE DR5/6 matches. Gaia C remains 30.12 ± 5.15 km/s. The example outer radial allowance is about 0.44 km/s, even at minimum separation. Uncertainty in depth, C's velocity and the AB velocity center prevents confirmation. The earlier [binding calculations](PD004-investigation.md) remain conditional.

Previous catalog audit (`five-novelty.md`) and [spectral cross-checks](PD004-spectroscopy.md) document the two published A–C matches and existing component records. Additional Gaia DR4 queries found no entries for the target IDs in the main two-body, multiple-orbit, acceleration, non-linear spectroscopic, resolved orbit, eclipsing-binary or compact-companion searches. No explicit earlier ABC or ABCD report was identified, including targeted identifier and position-string web searches. The current MSC portal timed out. Individual Gaia epoch records could not be retrieved. ESA subsequently returned a service outage and AIP reported maintenance. Additional supplemental queries during the outage are unscored.

**Decision.** Retain for follow-up. No confirmed triple, quadruple or first-discovery claim. The most useful discriminants are spatially resolved repeated velocities over consecutive nights, a resolved spectrum of B, more precise C velocities and the missing Gaia epoch series. No submission made.
