<h1 align="center">Jonathan Win · Astronomy</h1>

<p align="center">
  I search public sky surveys for overlooked objects.
</p>

<p align="center">
  <a href="discoveries/">Investigations</a> ·
  <a href="CREDITS.md">Credits and citations</a> ·
  <a href="https://x.com/jonathanwin_">@jonathanwin_</a>
</p>

## 001 · Could a known binary have a third star?

Nearly 1,000 light-years away, two stars known as A and C form a wide pair. Look closely at the central point of light in the image below. Subaru resolves **two sources just 0.784 arcseconds apart**. One is A. The other, B, may be a third member of the system.

<p align="center">
  <a href="discoveries/001-candidate-triple/">
    <img src="discoveries/001-candidate-triple/media/SkyDex-dark-reveal.gif"
         width="720" alt="Legacy Survey field with A and B at the center and C at lower right, followed by a Subaru close-up and Gaia motion test">
  </a>
</p>

<p align="center">
  <a href="discoveries/001-candidate-triple/">Read the investigation</a> ·
  <a href="https://raw.githubusercontent.com/jonathanwin4/astronomy/main/discoveries/001-candidate-triple/media/SkyDex-dark-reveal.mp4">Full-resolution MP4</a> ·
  <a href="https://skydex.org/gaia-083726-001811-candidate-triple">SkyDex entry</a> ·
  <a href="https://github.com/macrogrants/skydex/pull/2669">Merged submission</a>
</p>

### Does B move with A?

Gaia catalogued all three sources separately. To test whether B belongs with the known pair, I compared two predictions for B’s position over five years. One model assumes B moves with A. The other treats B as a background source with zero proper motion. Both account for annual parallax.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)"
      srcset="discoveries/001-candidate-triple/media/gaia-motion-dark.png">
    <img src="discoveries/001-candidate-triple/media/gaia-motion-light.png"
         width="100%"
         alt="Across 51 Gaia scans, prediction errors cluster near zero for shared motion and reach nearly 100 milliarcseconds for the stationary background model.">
  </picture>
</p>

*Figure 1. Each point shows the absolute error in a prediction for a Gaia scan held out of the fit. Errors are measured in milliarcseconds (mas).*

Across 51 scans, the root-mean-square prediction error was **2.75 mas for shared motion** and **37.95 mas for the stationary background model**. The evidence supports B as a candidate co-moving companion. Whether gravity binds all three stars remains open.

### How the candidate surfaced

This search covered 24 Gaia DR4 fields. The counts below describe the selection process for entry 001.

| Search stage | Count |
| --- | ---: |
| Unique Gaia DR4 sources | 1,027,381 |
| Initial three-star configurations | 6,794 |
| Isolated configurations | 1,215 |
| Isolated configurations passing quality cuts | 346 |
| Reviewed | 61 |
| Shortlisted for investigation | 6 |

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
