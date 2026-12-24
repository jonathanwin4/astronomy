# Jonathan Win · Astronomy

I search public sky surveys for overlooked connections between catalogued stars. This repository collects the measurements, code and follow-up tests behind each candidate.

## 001  ·  Could a known binary have a third star?

[![Legacy Survey field, Subaru close-up and Gaia motion test](discoveries/001-candidate-triple/media/SkyDex-dark-reveal.gif)](discoveries/001-candidate-triple/)

[Read the investigation](discoveries/001-candidate-triple/) · [Full-resolution MP4](https://raw.githubusercontent.com/jonathanwin4/astronomy/main/discoveries/001-candidate-triple/media/SkyDex-dark-reveal.mp4) · [SkyDex entry](https://skydex.org/gaia-083726-001811-candidate-triple) · [Merged submission](https://github.com/macrogrants/skydex/pull/2669)

A and C were already known as a wide pair. Subaru resolves a second source just **0.784 arcseconds** from A. Across 51 Gaia scans, B’s position is much easier to predict if it moves with A. Whether gravity holds all three together remains an open question.

| Search stage | Count |
| --- | ---: |
| Gaia DR4 sources in 24 fields | 1,027,381 |
| Initial three-star configurations | 6,794 |
| Isolated configurations | 1,215 |
| Isolated configurations passing quality cuts | 346 |
| Reviewed | 61 |
| Shortlisted for investigation | 6 |

These counts describe the search that produced entry 001. A shortlist is a starting point for follow-up.

## Reproduce the measurements

From the repository root, use Python 3.10 in a virtual environment. The analysis works offline after package installation.

~~~sh
python -m pip install -r requirements.txt
cd discoveries/001-candidate-triple/research
python verify_epochs.py
python ../analysis/analyze.py PD004-Subaru-original.fits
python check_fields.py
~~~

[Detailed instructions](discoveries/001-candidate-triple/#reproduction) · [Data sources and credits](CREDITS.md) · [X @jonathanwin_](https://x.com/jonathanwin_)
