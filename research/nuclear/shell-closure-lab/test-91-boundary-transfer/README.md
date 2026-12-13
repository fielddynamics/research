# Test 91 · How much binding information comes from neighboring nuclei?

**Hypothesis.** A global binding surface with a shell interaction can replace some measured neighbors. Train exclusively on earlier numerical values, then compare with later evaluations. The model design has already seen AME2020, so this is a retrospective transfer test.

## Data and method

The [2016 extract](ame2016.csv) contains the 2,498 unmarked mass excesses from [AME2016](https://www-nds.iaea.org/amdc/ame2016/mass16.txt), W. J. Huang et al. and M. Wang et al., Chinese Physics C 41, 030002–030003 (2017). Raw SHA-256 2167f57a2a98331e4649b2dd2b658a9006ed4fba1975729ebfe52a42b4b9218a. Skip the first 39 lines. Using zero-based Python slices, read N at 4:9, Z at 9:14 and excess in keV at 28:41. Exclude estimates marked with #. The [2020 reference](../data/SOURCES.md) contains 74 unmarked entries absent from that 2016 subset. Both evaluations use the 2016 free-atom and neutron reference in the binding conversion. Table revisions and selection changes can contribute to these differences.

- **Zero local inputs.** Fit a global liquid-drop surface by least squares on 2,433 earlier masses with A ≥ 16 and both counts at least 2. Terms are volume, surface, Coulomb, symmetry and parity pairing. Compare adding the harmonic sharing of the parabolic loads or the Test 19 distances. Further controls allow independent proton and neutron shell terms. These fits use training masses and empirical shell boundaries.
- **One input.** Add the older neighbor along the neutron axis to the difference of two global predictions. The anchor can be heavier or lighter.
- **Three inputs.** Fit the symmetry and Wigner coefficients by absolute loss on 1,915 older step-two mixed differences. Fit one further sharing coefficient on training residuals. Take the first available square, preferring lower Z and N, then lower Z and higher N, higher Z and lower N, finally both higher. Only availability enters this choice. The same signed mixed difference works for all orientations. The local estimator and the global baseline use different fitting objectives, so the full improvement cannot be attributed solely to input count.

## Observations

| Total binding MAE on identical 46 targets (MeV) | Zero | One | Three |
|---|---:|---:|---:|
| Global liquid drop or local symmetry + Wigner | 3.686 | 1.463 | 0.463 |
| With parabolic sharing | 4.004 | 1.426 | 0.434 |
| With distance sharing | 4.039 | 1.423 | 0.416 |

Only **three** new targets have Test 86's original lower-left step-two square. Their distance MAE is 0.225 MeV. The 46-target result includes reversed directions, so it measures interpolation as well as extrapolation. Oxygen-11 lies below the training mass cutoff and contributes a 6.905 MeV miss. Keeping the other 45 yields 0.272 MeV with distance sharing. Report both.

For all 74 new targets the global liquid-drop MAE is 2.723 MeV. Parabolic and distance sharing increase it to 3.406 and 3.632 MeV. Independent shell terms also fail to improve it. For 46 available two-neutron separations using **two global predictions**, parabolic sharing improves MAE from 0.983 to 0.840 MeV. Those 46 are selected independently of the square coverage.

**Finding.** A local difference can be easier to forecast than absolute binding. None of the tested surfaces replaces the measured boundary values at comparable accuracy. A mixed difference cancels every separate contribution $u(Z)+v(N)$, so absolute masses require more information.

Run **python3 -B verify.py** with NumPy and SciPy. [All scores](checks.txt) · [Row-level results](forecasts.csv). Suffix 0 in the local columns means either orientation with step two, 1 and 2 mean lower-left squares with those steps. Empty cells indicate unavailable neighbors.
