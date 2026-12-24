# Step 2 | Could a field star mimic PD-004?
17 December 2026 · 2MASS J08372671+0018119

**Decision for review.** Ordinary field contamination is disfavored under the tested assumptions. Keep B as a candidate member of A-C. No calibrated false-alarm probability, physical binding, or independent confirmation follows. No Step 3 work, submission edits or publication.

## Search population
The [expansion protocol](expand-plan.txt) and [original geometry](triple-plan.txt) led to [24 searched fields](expanded-fields.csv), including two pilot fields. Checked SHA256 against local receipts and unique source IDs across all fields, and matched tallies to the 24 archived scans. The target occurs in sky132_0 (45,743 sources). Only the 1,027,381 unique sources in this recorded triple search enter the analysis. No extrapolation to all Gaia, unsuccessful downloads, unrelated discovery searches or future trials.

The original sample required parallax above 3.3 mas and parallax signal-to-noise above 7. For every pair the search required separation from 0.5 to 150 arcsec, projected distance at most 30,000 AU and sky speed at most 1 km/s plus the projected escape speed for 3 solar masses. The outer star had to lie at least four inner separations from the inner midpoint. Raw matches allowed four combined parallax errors. Clean matches used less than three and RUWE below 1.4 for all stars. Isolated meant each member occurred in only one selected triple before the quality filter.

The archived pipeline yielded 6,794 raw, 1,215 isolated, and 346 isolated clean triples. Later filters led to 61 records for review and six original inspection leads including PD-004. The review set used expansion fields only, earlier catalogue filters and a projected-speed screen. See [selection code](summarize.py) and [review records](expanded-review.csv). Of the 346, 18 meet the retrospective compact cut below, including 12 of the 61 and one of the six. Using six as the trial count would understate the search.

## Two different contamination checks
The three archived within-cell proper-motion permutations returned 3, 3 and 2 isolated clean triples across the search. They destroy most real pairs, so they cannot answer the main question of adding an unrelated source to an existing pair. They also leave some dense associations. Do not divide by 346 to claim a target probability.

The new test keeps each of 32,703 kinematically compatible, quality-filtered pair seeds intact. They are not all known binaries. Test both ends of each pair for a projected inner interloper, and test the midpoint for an outer interloper. For each potential third star in a nearby annulus, retain its parallax, errors, RUWE and motion. Compute the sky area where it passes both additional pair cuts and hierarchy geometry. Divide by available annulus area, correcting approximately for the circular field boundary. Sum across the whole search. This estimates expected passing configurations before isolation and later manual and catalogue filters. One physical event can contribute more than once. No independence or Poisson conversion assumed.

| Placement of unrelated star | Inner limit | Midpoint to outer limit | Expected count using 3 to 15 arcmin | Using 15 to 30 arcmin |
|---|---:|---:|---:|---:|
| Inner, such as B | 0.785 arcsec | 27 arcsec | 0.00115 | 0.00089 |
| Inner | 1 arcsec | 27 arcsec | 0.00217 | 0.00168 |
| Inner | 2 arcsec | 27 arcsec | 0.00800 | 0.00654 |
| Outer, such as C | 0.785 arcsec | 27 arcsec | 0.01798 | 0.02004 |
| Outer | 1 arcsec | 27 arcsec | 0.08054 | 0.07143 |
| Outer | 2 arcsec | 27 arcsec | 0.22391 | 0.19758 |
| Inner | Original full geometry | Original | 9.26 | 7.86 |
| Outer | Original full geometry | Original | 18.95 | 14.91 |

Compact bounds were chosen after observing this target (0.7841 and 26.72 arcsec). The broader comparisons show why the small numbers cannot be used as discovery significance. The two columns test spatial sensitivity, not confidence limits. The placement model assumes locally uniform sky density within the observed catalogue. It does not create a calibrated close-source Gaia selection function. Density variation, moving groups, correlations, field edges and source overlap all matter. Removing sky60_30 alone reduces compact outer expectations to 0.00682 and 0.00513. The field was retained. Numerical integration at 128 versus 64 angles changed aggregate results by less than 0.003 percent. Modelling uncertainty is much larger.

## Target checks and limitations
The earlier 1 degree control query included 28,480 others. Its one tight motion and parallax neighbor did not enter the actual search sample. In the search sample within a degree of A, excluding A, B and C, 337 others pass the RUWE threshold and 92 also satisfy the parallax comparisons against both A and C. None passed even permissive velocity checks for the compact geometry. Sparse local data do not establish zero risk.

B's parallax S/N is 7.30, near the threshold. Keep its measured position, uncertainties and parallax fixed and substitute only the motion of each of 2,035 other sky132_0 stars within 0.75 G magnitude, 1.5 mas parallax, S/N under 12 and RUWE under 1.4. Three pass both relevant velocity cuts. Replacing half of each donor motion with A's motion gives 14 passes, replacing 90% gives 201. These arbitrary mixing levels illustrate sensitivity, not an estimate of Gaia contamination. If blending also causes a field source to pass the parallax threshold, the simulation misses that population. The previous epoch and Subaru tests help with that concern but rely in part on the same observations. Do not multiply the tests or interpret any fraction as odds of binding.

## Reproduction
From project root run python with pd4step2.py, pd4step2check.py and pd4step2verify.py in turn. [Shared functions](pd4step2base.py) · [Area integration](pd4step2.py) · [Checks](pd4step2check.py) · [Convergence](pd4step2verify.py) · [Field results](PD004-step2-fields.csv) · [Checks log](PD004-step2.log) · [Convergence log](PD004-step2-verify.log). Uses NumPy and SciPy, local search tables and receipts. No online catalogue updates.
