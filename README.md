<h1 align="center">Jonathan Win · Astronomy</h1>

<p align="center">
  <a href="LICENSE"><img alt="Code: MIT" src="https://img.shields.io/badge/code-MIT-blue"></a>
  <img alt="Python 3.10" src="https://img.shields.io/badge/python-3.10-blue">
  <img alt="Gaia DR4" src="https://img.shields.io/badge/Gaia-DR4-blue">
</p>

<p align="center">
  I search public sky surveys for overlooked candidates and connections.
</p>

<p align="center">
  <a href="discoveries/">Investigations</a> ·
  <a href="CREDITS.md">Credits and citations</a> ·
  <a href="https://x.com/jonathanwin_">@jonathanwin_</a>
</p>

## 001 · 2MASS J08372671+0018119

**Could a known binary have a third star?** Nearly 1,000 light-years away, A and C form a known wide pair. The 2MASS identifier refers to the combined light of A and a close source, B. Gaia records them separately. I investigated whether B moves with A.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)"
      srcset="discoveries/001-candidate-triple/media/orbits-dark.webp">
    <img src="discoveries/001-candidate-triple/media/orbits-light.webp"
      width="100%"
      alt="A and B shown as a possible inner pair, with C farther away.">
  </picture>
</p>

*Figure 1. One possible arrangement. The orbits are hypothetical and the inner pair is enlarged. The projected separations assume a distance of about 300 parsecs.*

[Read the investigation](discoveries/001-candidate-triple/) · [SkyDex entry](https://skydex.org/gaia-083726-001811-candidate-triple) · [Merged submission](https://github.com/macrogrants/skydex/pull/2669)

### What do the telescopes see?

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)"
      srcset="discoveries/001-candidate-triple/media/observations-dark.png">
    <img src="discoveries/001-candidate-triple/media/observations-light.png"
      width="100%"
      alt="The Legacy Survey field shows A and B together at center and C at lower right. Subaru resolves A above B.">
  </picture>
</p>

*Figure 2. The square in the Legacy Survey DR10 image marks the location of A and B. The Subaru HSC-SSP PDR3 close-up combines g and r observations. North is up and east is left.*

The two sources are just **0.784 arcseconds apart** in Gaia. Fitting the Subaru images with five nearby stars as reference profiles gave separations of 0.7775–0.7856 arcseconds across the two filters.

### Does B move with A?

I compared two predictions for B’s position over five years. One model assumes B moves with A. The other treats B as a background source with zero proper motion. Both account for annual parallax.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)"
      srcset="discoveries/001-candidate-triple/media/gaia-motion-dark.png">
    <img src="discoveries/001-candidate-triple/media/gaia-motion-light.png"
      width="100%"
      alt="Shared motion gives 2.75 mas RMS error across 51 scans, compared with 37.95 mas for a stationary background source.">
  </picture>
</p>

*Figure 3. Each point shows the absolute prediction error for a Gaia scan held out of the fit. The unit is a milliarcsecond (mas).*

Across 51 scans, the root-mean-square prediction error was **2.75 mas for shared motion** and **37.95 mas for the stationary background model**. B is a candidate co-moving companion. Whether gravity binds all three stars remains open.

### How the candidate surfaced

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)"
      srcset="discoveries/001-candidate-triple/media/search-dark.png">
    <img src="discoveries/001-candidate-triple/media/search-light.png"
      width="100%"
      alt="1,027,381 Gaia sources across 24 fields yielded 6,794 configurations, 1,215 isolated, 346 passing quality cuts, 61 reviewed and six shortlisted.">
  </picture>
</p>

*Figure 4. The search began with individual Gaia sources. Each later count refers to a possible three-star configuration.*

<details>
<summary><strong>Reproduce the measurements for entry 001</strong></summary>

From the repository root, use Python 3.10 in a virtual environment. The analysis runs offline after package installation.

~~~sh
python -m pip install -r requirements.txt
cd discoveries/001-candidate-triple/research
python verify_epochs.py
python ../analysis/analyze.py PD004-Subaru-original.fits
python check_fields.py
~~~

[Detailed instructions](discoveries/001-candidate-triple/#reproduction) · [Analysis code and data](discoveries/001-candidate-triple/analysis/) · [Survey acknowledgments](discoveries/001-candidate-triple/#citation-and-credits)

</details>

## License

Original source code in this repository is licensed under the [MIT License](LICENSE).

This license does not cover research reports, scientific write-ups, figures, animations, videos, datasets, or third-party material. Original non-code content remains under the author's copyright, except where otherwise indicated.

Survey data, catalogue entries, and astronomical imagery remain subject to their respective providers' terms and attribution requirements.

See [CREDITS.md](CREDITS.md) for data sources and acknowledgments and [CITATION.cff](CITATION.cff) for citation information.
