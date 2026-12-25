# 001 · 2MASS J08372671+0018119

**Candidate co-moving third star** · Jonathan Win · 20 December 2026

[Portfolio](../../README.md) · [SkyDex record](https://skydex.org/gaia-083726-001811-candidate-triple) · [Merged submission](https://github.com/macrogrants/skydex/pull/2669) · [Videos](media/) · [Reproduction](#reproduction)

## Abstract

Could a known wide binary have a third member? Subaru resolves two sources at the position of 2MASS J08372671+0018119. One is A, already associated with C. The second, B, lies **0.784 arcseconds** from A. Across 51 paired Gaia scans, a shared-motion model predicted B’s relative position with a root-mean-square error of **2.75 milliarcseconds**, compared with **37.95** for a stationary background source. These measurements support a candidate association. Gravitational binding and discovery priority remain open.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media/orbits-dark.webp">
    <img src="media/orbits-light.webp" width="100%" alt="Hypothetical close pair A and B with a much wider companion C.">
  </picture>
</p>

*Figure 1. A possible hierarchy. The animation enlarges the inner pair and uses illustrative orbits. Projected separations assume a distance near 300 parsecs.*

## Component identification

Gaia DR4 reports three distinct sources. The 2MASS identifier in the title blends A and B. C is 2MASS J08372496+0018059. Coordinates are ICRS at epoch J2017.5.

| Star | Gaia DR4 source ID | RA (°) | Dec (°) |
|---|---|---:|---:|
| A | 3078230858072354432 | 129.3613350721 | +0.3031529033 |
| B | 3078230862366830848 | 129.3612660299 | +0.3029463415 |
| C | 3078230931087078016 | 129.3540448954 | +0.3014824286 |

| Star | Parallax (mas) | East (mas/yr) | North (mas/yr) |
|---|---:|---:|---:|
| A | 3.614 ± 0.151 | +4.464 ± 0.081 | −29.672 ± 0.061 |
| B | 3.463 ± 0.474 | +4.780 ± 0.266 | −29.607 ± 0.187 |
| C | 3.322 ± 0.036 | +4.592 ± 0.020 | −29.442 ± 0.015 |

The table gives catalogue values with formal one-standard-error uncertainties. One mas is one thousandth of an arcsecond. Preserve the source IDs as strings when importing the [catalogue table](analysis/stars.csv).

## What the images show

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media/observations-dark.png">
    <img src="media/observations-light.png" width="100%" alt="A and B appear together in the Legacy Survey field. The Subaru close-up resolves B below A.">
  </picture>
</p>

*Figure 2. Legacy Survey DR10 via SkyDex at left and Subaru HSC-SSP PDR3 g and r data at right. North is up and east is left.*

Using five nearby stars as alternative image profiles gave A–B separations of **0.7775–0.7856 arcseconds** in g and r. These fits reuse the same exposures. The z result was inconsistent. [Image fits](analysis/fits.csv) · [Original Subaru FITS](research/PD004-Subaru-original.fits)

## Do the stars move together?

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media/proper-motion-dark.png">
    <img src="media/proper-motion-light.png" width="100%" alt="All three catalogue motions point southeast. The enlarged view shows individual error bars, largest for B.">
  </picture>
</p>

*Figure 3. The arrows start at different horizontal positions for clarity. The right panel shows the same motions in a common coordinate system with marginal one-standard-error bars. East is positive to the right on this plot.*

All three stars move roughly 30 mas per year, mainly southward. The catalogue resolves small differences, particularly between A and C. A separate fit to matched Gaia scans tests how well B tracks A over five years.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media/gaia-motion-dark.png">
    <img src="media/gaia-motion-light.png" width="100%" alt="Absolute errors across 51 held-out scans under shared motion and stationary background models.">
  </picture>
</p>

*Figure 4. Each point represents a scan withheld from the fit with its time group. Both models allow annual parallax and scan-angle effects.*

The fitted motion of B relative to A was **+0.38 ± 0.54 mas/yr east** and **+0.06 ± 0.37 mas/yr north**. Errors come from refitting after omitting each time group. Extending the matching window from five to ten seconds recovered a 52nd scan and gave +0.35 ± 0.55 east and +0.11 ± 0.39 north. A moving field star remains possible. [Paired scans](analysis/paired.csv) · [Methods](analysis/notes.txt)

## Are the distances compatible?

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media/parallax-dark.png">
    <img src="media/parallax-light.png" width="100%" alt="Catalogue parallaxes with one-standard-error bars and an inverse-variance weighted mean of 3.339 mas.">
  </picture>
</p>

*Figure 5. C has the smallest formal uncertainty and contributes most of the weight.*

The common-parallax estimate is **3.339 ± 0.035 mas** under independent catalogue errors, corresponding to about 299 parsecs. The fit gives χ² = 3.63 for two degrees of freedom. Parallax zero-point errors and blending can affect this estimate. The measurements allow a common distance but leave the depth of the system unresolved.

## Can gravity hold all three together?

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media/binding-dark.png">
    <img src="media/binding-light.png" width="100%" alt="The inner speed interval is below the maximum escape speed. The outer interval crosses its limit of 0.567 km/s.">
  </picture>
</p>

*Figure 6. Dots show fitted relative speeds in the sky plane. Purple lines span the 16th to 84th percentiles of simulated speeds. Orange marks give maximum escape speeds at the projected separations.*

| Comparison | Projected separation | Fitted speed | 16th–84th percentiles | Maximum escape speed |
|---|---:|---:|---:|---:|
| A to B | 236 AU | 0.463 km/s | 0.304–1.034 | 2.442 km/s |
| AB center of mass to C | 8,030 AU | 0.270 km/s | 0.205–0.678 | 0.567 km/s |

This calculation assumes masses of 0.20, 0.595 and 0.66 solar masses for A, B and C. A joint fit to individual Gaia detector measurements gives a shared parallax of 3.316 ± 0.037 mas and allows a third scan-angle harmonic for C. The percentile ranges propagate measurement scatter at fixed masses. Greater depth lowers the escape speed.

**The outer orbit is the limiting case.** Even at zero depth, the fitted outer sky speed leaves room for less than about 0.50 km/s of relative radial motion under these assumptions. C’s catalogue radial velocity alone has an uncertainty of 5.15 km/s. [Model table](research/PD004-step1.csv) · [Sensitivity analysis](research/PD004-step1-review.md)

## Search and chance alignment

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media/search-dark.png">
    <img src="media/search-light.png" width="100%" alt="The search covered 1,027,381 Gaia sources in 24 fields and yielded six shortlisted configurations.">
  </picture>
</p>

*Figure 7. The first count represents stars. Subsequent counts represent possible three-star configurations.*

The field controls estimated 0.00089–0.00115 chance configurations across the search for an unrelated inner star under two choices of comparison region and a retrospective compactness cut. The cut was chosen after inspecting the target. These counts depend on selection and blending assumptions and cannot be interpreted as odds of binding. [Control study](research/PD004-step2-review.md) · [Field counts](research/expanded-fields.csv)

## Spectroscopy

For the combined light of A and B, weighted DESI velocities differed by +8.07 ± 0.88 km/s between March 27 and 28, 2021. The size of the shift depends on the extraction method. The blended spectra leave the varying component, B’s stellar type and the center-of-mass velocity uncertain. [Velocity tests](research/PD004-velocity-tests.md) · [Spectral analysis](research/PD004-spectroscopy.md)

## Could C have another companion?

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media/scan-angle-dark.png">
    <img src="media/scan-angle-light.png" width="100%" alt="Offsets from 65 Gaia visits to C show three oscillations per full rotation of the scan angle.">
  </picture>
</p>

*Figure 8. Each point is a visit mean for C after subtracting fitted position, proper motion and parallax. The curve shows the third harmonic from the same fit.*

An equal-weight fit to [65 visit averages](analysis/vis.csv) gives a harmonic amplitude of **0.476 mas**. The fit includes sine and cosine terms at three times the scan angle alongside the five astrometric parameters. This visit-level calculation uses different weighting from the detector-level binding test.

A close companion could cause asymmetric light, but sampling and detector effects can also affect the profiles. A fourth star remains hypothetical. [Profile reconstruction](research/PD004-C-pair-review.md) · [Follow-up tests](research/PD004-D-followup.md)

## Prior work and next observations

All three sources were already catalogued. El-Badry et al. and Shariat et al. identified A and C as a pair. The proposed addition is B. Searches through December 20, 2026 found no earlier explicit A–B association in the records reviewed. [Catalogue audit](research/PD004-step3-review.md) · [Final search](research/PD004-dec20-review.md) · [Queries](research/PD004-dec20-sources.csv)

Repeated high-resolution imaging could track A and B independently and test C for a second light source. Resolved spectroscopy of A and B, together with more precise velocities for C, could constrain the outer relative speed.

## Reproduction

[Submission snapshot](skydex.md) · [Input queries and checksums](analysis/inputs.json) · [Reference output](results.txt)

<details>
<summary>Install dependencies and repeat the measurements</summary>

From the repository root in a Python 3.10 virtual environment, run the following with assertions enabled.

~~~sh
python -m pip install -r requirements.txt
cd discoveries/001-candidate-triple/research
python verify_epochs.py
python ../analysis/analyze.py PD004-Subaru-original.fits
python check_fields.py
~~~

The first script rebuilds 1,612 accepted Gaia measurements, compares 51 and 52 scans and checks the outer speed under one mass model. The second writes projection.csv and repeats the Subaru fit. Astropy may report a WCS cdfix warning. The last script expands 24 compressed tables, checks SHA-256 digests and checks the selection counts. Allow about 170 MB of extra working space.

For extended tests run the following in a disposable checkout. These scripts regenerate tables in place.

~~~sh
python pd4step1.py
python check_fields.py --full
python pd4step2verify.py
python pd4variation.py
~~~

The [research archive](research/) includes historical working notes. Some exploratory analyses require additional survey downloads, original working paths or optional packages.

</details>

## Citation and credits

Cite Jonathan Win, “Candidate co-moving third star near 2MASS J08372671+0018119,” December 2026. Include the SkyDex record and the GitHub commit you used. [SkyDex record](https://skydex.org/gaia-083726-001811-candidate-triple) · [Repository citation guide](../../CREDITS.md)

Jonathan Win carried out this investigation with OpenAI Codex assistance (GPT-6.3 Astra) for analysis, code, visualizations and writing. The observations come from the survey teams.

* **Gaia**. This work uses data from the [European Space Agency Gaia mission](https://www.cosmos.esa.int/web/gaia) processed by the [Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium). National institutions supporting the Gaia Multilateral Agreement funded DPAC.
* **Subaru**. The close-ups use [Hyper Suprime-Cam Subaru Strategic Program PDR3](https://hsc-release.mtk.nao.ac.jp/doc/index.php/sample-page/pdr3/) observations obtained with the Subaru Telescope, operated by the National Astronomical Observatory of Japan. The FITS cutout was delivered by the [Legacy Surveys viewer](https://www.legacysurvey.org/viewer?ra=129.361335&dec=0.303153&layer=hsc-dr3&zoom=18).
* **Wide field**. The dark video uses the [Legacy Surveys DR10 cutout via SkyDex](https://skydex.org/api/cutout?ra=129.3613350721&dec=0.3031529033&fov=70&survey=legacy&v=2). See [Legacy Surveys acknowledgments](https://www.legacysurvey.org/acknowledgment/).
* **Follow-up**. The exploratory work also draws on [DESI](https://data.desi.lbl.gov/), [SDSS/eBOSS](https://www.sdss.org/), [Pan-STARRS](https://panstarrs.stsci.edu/), 2MASS, WISE, SIMBAD and VizieR. Survey rights, acknowledgments and data-use terms apply to the respective products.
* **Prior work**. A and C appear in [El-Badry et al. (2021)](https://academic.oup.com/mnras/article/506/2/2269/6131876) and [Shariat et al.](https://zenodo.org/records/17957444). The candidate association concerns B.
