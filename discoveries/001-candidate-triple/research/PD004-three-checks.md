# PD-004 | Three evidence checks, 14 December 2026

**Candidate association.** B is likely a white dwarf. The data neither prove binding of C nor establish discovery priority. Do not claim a fourth star.

## 1. Binding sensitivity

[Calculation](pd4jointcheck.py) and results (`pd4jointcheck.log`). I drew 100,000 common parallaxes and conditional proper motions using the DR4 within-source correlation coefficients. This assumes common distance, independent stars' measurement errors, Gaussian noise and no extra systematics. I tested sky speed squared plus assumed radial difference squared against 1774 M/r in km/s units. These are conditional pass fractions, not probabilities of binding.

| Example masses A/B/C in solar units | Minimum separation and zero radial difference | Same separation, 0.3 km/s | Separation × √2, zero | Minimum separation, 0.5 km/s |
|---|---:|---:|---:|---:|
| 0.15/0.595/0.55 | 74.6% | 60.0% | 61.2% | 15.1% |
| 0.20/0.595/0.66 | 82.3% | 70.3% | 69.6% | 29.2% |
| 0.33/0.34/0.66 | 94.6% | 84.0% | 84.6% | 22.3% |

The inner pair passes essentially all simulations in these limited scenarios. This does not measure its depth or radial difference. C's 5.15 km/s RV error and the variable blended A/B velocity still prevent a binding test. B's scan-angle warning and possible unresolved motion could further bias the result.

## 2. B in isolation from the common-distance assumption

Using only B's Gaia parallax (3.463 ± 0.474 mas), r ≈ 20.40 from Subaru flux splitting and SDSS combined light, a monochromatic 623 nm Planck estimate gives 0.0116 solar radii at 8,000 K. The 6,500–9,500 K examples span 0.0091–0.0165 at the central inverse parallax. An ordinary solar-radius 8,000 K star with that flux would be about 25 kpc away absent dust. This is a size-scale check, not a fitted radius.

I fitted the distance modulus photometrically for each Montréal grid row and scored against B's own parallax. With all unresolved NUV assigned to B, hydrogen and helium examples select 8,000 K at 296 and 293 pc. Half the UV gives 7,500 and 7,000 K respectively. These are unreddened coarse grid examples with illustrative weights. Both atmosphere types remain possible. Spectra and UV are blended, and the Gaia flag matters. See [previous spectroscopy](PD004-spectroscopy.md).

## 3. Priority

[Author archive](https://www.ctio.noirlab.edu/~atokovin/stars/newmsc-20260619.tar.gz) checked across all four tables by identifiers and 13,151 component rows by position (6,937 distinct system codes). No match. Nearest component is about 1.76 degrees away. The June snapshot does not cover subsequent updates. Scan results (`pd4pr.log`) include a refreshed SkyDex index and 159 returned open PR records without target ID hits. Earlier published pair and higher-order checks (`five-novelty.md`) still establish A–C as a prior association. No explicit earlier ABC report identified. Unindexed data and later releases remain possible.

Most useful new data would be spatially separated blue spectroscopy of B, repeated velocities of A and precise velocities of C, as in the proposal (`PD004-proposal.md`). No submission made.
