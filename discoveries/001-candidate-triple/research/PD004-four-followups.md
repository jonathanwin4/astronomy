# PD-004 | Four follow-ups, 14 December 2026

Use Gaia DR4 3078230858072354432 for A. 2MASS J08372671+0018119 is a useful identifier for the unresolved vicinity. B is Gaia DR4 3078230862366830848. C is Gaia DR4 3078230931087078016. PD-004 is internal.

## Transit test

The original fixed period is 0.758600553 d. In Sector 61 the fitted 0.04 d box (center BTJD 2963.09687) is below baseline on average in 25 of 32 sampled cycles in the inner aperture and 20 of 32 toward C. In 500 random permutations of roughly 0.12-day blocks, one matched or beat the inner score at this single period. The test omits prior period and sector selection and longer correlated systematics. It cannot establish a transit. Sectors 34 and 88 show no positive average depth in the inner aperture at those predicted times.

Forcing a circular velocity crossing at the dip center worsens the fixed-period velocity chi-square from 0.83 to 21.86. DESI times are approximate here, without a precise barycentric conversion. Across 2,001 trial periods within ±0.001 day, 1,389 meet a loose velocity chi-square cut below 6 allowing either crossing direction, but none also gives a depth over three white-noise standard errors in each sector at the same ephemeris. This local check fixes center and duration. A different period or duration and a diluted signal remain possible. Calculation (`pd4alias.py`) · output (`pd4alias.log`).

## Spectra and companion geometry

SDSS DR18 (`cache/nov-x4sdss`) returns only plate 12525, MJD 58932, fiber 600. DESI EDR (`cache/nov-x4edr`) recovers the same SV1 target and healpix. No new independent epoch established. ESO and CADC searches timed out twice.

For the illustrative 0.7586 d circular model with K = 6.22 km/s and a 0.2 solar mass primary, the full mass function gives 9.8, 14.1, 41.6 and 159.9 Jupiter masses at inclinations 90, 45, 15 and 5 degrees. The separation around 2.08 solar radii is tiny compared with 235 AU, so simple scale separation poses no immediate conflict. A 0.25 solar-radius primary and a 0.10 solar-radius secondary fit inside their respective Roche lobes. This does not establish long-term stability, tidal survival, or that a close body survived the possible white dwarf progenitor's evolution.

At that period and amplitude a 0.075 solar mass companion requires inclination near 8.6 degrees for the adopted primary. Near-face-on orientations are geometrically uncommon. This is not a posterior probability. Population rates, detection selection, unknown primary mass and multiple viable periods prevent ranking a planet versus a star securely. A transit would favor high inclination but is unverified. Mass calculation (`pd4fold.py`) · output (`pd4fold.log`).

Observing proposal (`PD004-proposal.md`) is a draft. No time requested and no discovery submitted.
