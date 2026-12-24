# PD-004 | Independent imaging and binding audit

13 December 2026 · Working label · No public submission

**Verdict.** Independent images strongly support two distinct stellar sources A and B. C is a plausible wide companion to the pair. Bound status and priority remain open. The potential discovery is the three-star association. Both the source B and the wide A-C link existed in public data.

## Independent images

Inspect Subaru data (`PD004-imaging.html`) · [HSC PDR3](https://hsc-release.mtk.nao.ac.jp/doc/index.php/survey__pdr3/) · [FITS cutout](https://www.legacysurvey.org/viewer/fits-cutout?ra=129.361335&dec=0.303153&layer=hsc-dr3&pixscale=0.168&size=1280&bands=grz) · Fit data (`pd4widefits.csv`)

At RA 129.361335°, Dec +0.303153°, I fitted a shifted nearby star plus constant background and compared it with two shifted copies with free separation, orientation and fluxes. Six starting directions, 19 by 19 pixels per fit, 0.168 arcsec per pixel. Gaia targeted the field and identified comparison stars. No Gaia separation or angle was fixed in the image fit. Target 0 is the A-B blend. Templates 1–5 are listed in the run log (`pd4wide.log`). In the CSV offsets are from brighter to fainter, so g must be reversed to report A to B. Angles are east of north.

| Measurement | Separation | Position angle | Template range |
|---|---:|---:|---:|
| Gaia DR4 at 2017.5 | 0.7841″ | 198.48° | — |
| Subaru g | 0.7786″ | 198.55° | 0.7775–0.7792″ |
| Subaru r | 0.7833″ | 198.93° | 0.7794–0.7856″ |

The g and r fits reduce squared residuals by at least 98.9% across five templates per band. None of eight comparison fits in either band reproduces the same geometry. These are correlated fits on coadds. The range describes template sensitivity only. Seeing, color and detector systematics remain. Four of five z fits gave shorter separations, so z is inconclusive. [Legacy DR10](https://www.legacysurvey.org/dr10/description/) r gives 0.815–0.820″ and Pan-STARRS r gives 0.746–0.750″ in the additional fits (`pd4fits.csv`). Other passbands vary. These are supporting observations, unsuitable for claiming orbital motion.

B is southwest, about twice A's flux in g and about 0.59 times A's in r. It may be a bluer compact object such as a white dwarf. This is a hypothesis only. Both Gaia BP and RP measurements look vulnerable to blending. A resolved spectrum would test the classification. Gaia DR2, DR3 and DR4 share data. B had only a weak DR3 parallax, 2.09 ± 1.06 mas.

## DR4 measurements and assumptions

| Source | Gaia identifier | Parallax (mas) | East, north motion (mas/yr) | G |
|---|---|---:|---:|---:|
| A | 3078230858072354432 | 3.614 ± 0.151 | +4.464, −29.672 | 18.79 |
| B | 3078230862366830848 | 3.463 ± 0.474 | +4.780, −29.607 | 20.29 |
| C | 3078230931087078016 | 3.322 ± 0.036 | +4.592, −29.442 | 15.87 |

[Gaia rows](cache/pd44.csv) · Query and checksum (`pd44.json`) · Calculated results (`pd4physics.log`)

A common parallax fit gives 3.339 ± 0.035 mas or about 300 pc. Chi-square 3.63 for 2 degrees of freedom, p = 0.163. A and C differ by 1.89 combined standard errors. This formal test assumes independent random errors and no zero-point correction. It cannot resolve physical depth. The difference between the individual inverse-parallax distances of A and C is about 24 pc, far larger than the binding scale if real.

The tests below use the common distance, sky-plane motion and projected separation. Escape speed is sqrt(1774 M/r) km/s for solar masses and AU. True separation can only increase the required mass. Masses are illustrative. For the outer test B carries half of the inner mass. Varying that fraction from 0.25 to 0.75 gives central estimates of 0.28–0.31 km/s. The calculation neglects small perspective terms, correlated source errors and remaining photocenter biases.

| Link | Projected AU | Sky speed km/s | Assumed mass | Maximum escape speed km/s | Maximum absolute radial difference km/s |
|---|---:|---:|---:|---:|---:|
| A-B | 235 | 0.459 | 0.8 | 2.46 | 2.42 |
| AB center to C | 8,004 | 0.283 | 1.3 | 0.537 | 0.456 |

These limits use central motions at minimum separation. Outer velocity component errors are approximately 0.20 and 0.14 km/s. Even at zero radial difference, the example outer orbit needs a true separation below 0.14 pc at the central sky speed. The inner and outer projected separations differ by a factor of 34. Long-term stability cannot be inferred from that ratio alone.

Only C has a DR4 radial velocity, +30.12 ± 5.15 km/s. The [SDSS eBOSS spectrum](https://data.sdss.org/sas/dr17/eboss/spectro/redux/v5_13_2/spectra/lite/12525/spec-12525-58932-0600.fits) yields a pipeline redshift equivalent to +12.49 ± 9.10 km/s. The [BOSS fiber](https://www.sdss.org/instruments/boss-spectrographs/) can blend A and B. The nominal difference is 17.6 ± 10.5 km/s, about 1.7 sigma if taken literally. It warrants follow-up. This is not an AB center-of-mass velocity. No reliable individual A or B velocity was recovered.

## Chance alignment and priority

Local query (`pd4local.json`) returned 28,480 other Gaia sources with proper motions within one degree. One falls within 1 mas/yr of A's motion and 1 mas of the fitted parallax. Two pass 2 and 2, respectively. Uniform area scaling of the wider cuts gives about 0.00011 expected matches per 27″ circle around a fixed target. This does not account for selection across the search, clustering, completeness near bright neighbors or unresolved binaries. It is neither a false-alarm probability nor a binding probability.

Earlier novelty audit (`five-novelty.md`) recovered A-C in [El-Badry](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/506/2269) and [Shariat et al.](https://zenodo.org/records/17957444). The [triple and quadruple files](https://github.com/cheyanneshariat/gaia_triples/tree/main/Data) yielded no matching group. Follow-up searches on Gaia, SDSS and 2MASS names and spectrum number found no clear earlier triple report. The [2026 MSC portal](https://astro.ulb.ac.be/msc) remains unverified. Supplementary white-dwarf catalog cones were inconclusive, since comparison queries also produced empty responses and the alternate TAP endpoint timed out. No exhaustive absence claim is possible.

**Next observation.** Obtain resolved, repeated spectra of A and B and precise velocities for C. Aim for better than 0.1–0.2 km/s on the relative systemic velocity, accounting for inner orbital motion, instrument offsets and gravitational redshift if B is a white dwarf. A single matching epoch would still leave depth uncertain. Continued resolved astrometry can constrain relative motion and depth.

Subaru fit (`pd4subaru.py`) · [Other fits](pd4fit.py) · [Dynamics](pd4physics.py) · Plot (`pd4plot.py`). Python 3.10 with NumPy, SciPy and Astropy. Cached survey cutouts retain URL and checksum receipts.
