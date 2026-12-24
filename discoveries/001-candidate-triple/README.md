# 001 · A possible third star near 2MASS J08372671+0018119

**Candidate co-moving companion** · Jonathan Win · Recorded 20 December 2026 · [SkyDex](https://skydex.org/gaia-083726-001811-candidate-triple) · [PR #2669](https://github.com/macrogrants/skydex/pull/2669)

The bright point at the center of the [Legacy Survey image](media/skydex-dr10.jpg) contains two Gaia sources. Subaru separates them. Could the fainter blue source, B, belong to the wide pair A and C?

![Subaru filter sweep and prediction errors for 51 Gaia scans](media/SkyDex-dark-reveal.gif)

[Full-resolution MP4](https://raw.githubusercontent.com/jonathanwin4/astronomy/main/discoveries/001-candidate-triple/media/SkyDex-dark-reveal.mp4) · [Search infographic](media/SkyDex-X-research-graphic.png) · [Submission snapshot](skydex.md)

## What the measurements show

A and C are listed together in [El-Badry et al. (2021)](https://academic.oup.com/mnras/article/506/2/2269/6131876). All three sources have catalogue entries. The proposed finding is the **association of B with A**. The catalogues and literature checked through December 20 did not establish an earlier explicit A–B link. Priority remains unresolved.

| Component | Gaia DR4 source ID | RA (°) | Dec (°) |
| --- | --- | ---: | ---: |
| A | 3078230858072354432 | 129.3613350721 | +0.3031529033 |
| B | 3078230862366830848 | 129.3612660299 | +0.3029463415 |
| C | 3078230931087078016 | 129.3540448954 | +0.3014824286 |

ICRS positions at J2017.5. Treat the IDs as strings. 2MASS blends A and B. C is 2MASS J08372496+0018059.

Five nearby stars supplied alternative image profiles for fitting the Subaru data. In g and r the fitted separations range from 0.7775 to 0.7856 arcseconds, consistent with Gaia. The z fit was inconsistent. The five profiles reuse the same exposures.

![Error for each held-out Gaia scan](media/SkyDex-dark-motion.png)

Each dot shows the absolute error in a prediction for a scan withheld from the fit. Both models allow annual parallax. Across 51 paired scans the root-mean-square error was **2.75 milliarcseconds for shared motion** and **37.95 for a stationary background source**. The difference is a comparison of predictive accuracy. It does not measure the probability of binding.

B’s motion relative to A was +0.38 ± 0.54 east and +0.06 ± 0.37 north in milliarcseconds per year, with jackknife uncertainties. A wider timing window recovers one additional scan and gives essentially the same result.

## What remains open

At an assumed common distance of about 300 parsecs, the projected separations are roughly 236 AU and 8,000 AU. The line-of-sight distances and velocities are less certain. Blending can bias the measurements. Repeated resolved spectroscopy and independent imaging could test whether the stars are bound. C’s scan-angle signal alone cannot establish a fourth star. B’s stellar type remains uncertain.

| Investigation | Evidence and files |
| --- | --- |
| Published analysis | [Methods](analysis/notes.txt) · [Input queries and hashes](analysis/inputs.json) · [Data and code](analysis/) · [Reference output](results.txt) |
| Gravitational compatibility | [Mass, distance and velocity sensitivity](research/PD004-step1-review.md) · [42 model rows](research/PD004-step1.csv) |
| Chance alignment | [Field controls](research/PD004-step2-review.md) · [Search counts](research/expanded-fields.csv) · [Control results](research/PD004-step2-fields.csv) |
| Prior associations | [Catalogue audit](research/PD004-step3-review.md) · [December 20 update](research/PD004-dec20-review.md) · [Query receipts](research/PD004-dec20-sources.csv) |
| Spectroscopy | [Stellar type](research/PD004-spectroscopy.md) · [Velocity tests](research/PD004-velocity-tests.md) · [Line diagnostics](research/PD004-diagnostics.csv) |
| Component C | [Profile analysis](research/PD004-C-pair-review.md) · [Map](media/PD004-C-map.png) · [Follow-up tests](research/PD004-D-followup.md) |
| Visualization | [Media gallery](media/) · [Illustrative 3D animation](media/#illustrative-3d-model) — hypothetical orbits only |

## Reproduction

Use the [root setup instructions](../../README.md#reproduce-the-measurements). Run these commands inside this entry’s **research** directory with Python 3.10. Leave assertions enabled.

~~~sh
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

The [research archive](research/) preserves dated working notes under the internal target label PD-004. Earlier interpretations and pre-submission status lines are historical. The SkyDex record and the results above take precedence. Review lists retain the geometry and quality flags used for count checks. Private notes on unrelated targets are omitted.

The main analysis includes the original FITS cutout and Gaia epochs. The spectroscopy archive includes extracted DESI frames and retrieval receipts for large parent files. Some exploratory scripts require additional survey downloads, original working paths, optional packages or Windows fonts. They are research records, outside the tested core workflow. References to unbundled cache files appear as plain filenames.

## Citation and credits

Cite Jonathan Win, “Candidate co-moving third star near 2MASS J08372671+0018119,” December 2026. Include the SkyDex record and the GitHub commit you used. [SkyDex record](https://skydex.org/gaia-083726-001811-candidate-triple) · [Repository citation guide](../../CREDITS.md)

Jonathan Win carried out this investigation with OpenAI Codex assistance (GPT-6.3 Astra) for analysis, code, visualizations and writing. The observations come from the survey teams.

* **Gaia**. This work uses data from the [European Space Agency Gaia mission](https://www.cosmos.esa.int/web/gaia) processed by the [Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium). National institutions supporting the Gaia Multilateral Agreement funded DPAC.
* **Subaru**. The close-ups use [Hyper Suprime-Cam Subaru Strategic Program PDR3](https://hsc-release.mtk.nao.ac.jp/doc/index.php/sample-page/pdr3/) observations obtained with the Subaru Telescope, operated by the National Astronomical Observatory of Japan. The FITS cutout was delivered by the [Legacy Surveys viewer](https://www.legacysurvey.org/viewer?ra=129.361335&dec=0.303153&layer=hsc-dr3&zoom=18).
* **Wide field**. The dark video uses the [Legacy Surveys DR10 cutout via SkyDex](https://skydex.org/api/cutout?ra=129.3613350721&dec=0.3031529033&fov=70&survey=legacy&v=2). See [Legacy Surveys acknowledgments](https://www.legacysurvey.org/acknowledgment/).
* **Follow-up**. The exploratory work also draws on [DESI](https://data.desi.lbl.gov/), [SDSS/eBOSS](https://www.sdss.org/), [Pan-STARRS](https://panstarrs.stsci.edu/), 2MASS, WISE, SIMBAD and VizieR. Survey rights, acknowledgments and data-use terms apply to the respective products.
* **Prior work**. A and C appear in [El-Badry et al. (2021)](https://academic.oup.com/mnras/article/506/2/2269/6131876) and [Shariat et al.](https://zenodo.org/records/17957444). The candidate association concerns B.
