# Test 25 · Where a one-sector law can be distinguished

**Completed under the scale-free branch.** [Task](TASK.md) · [Frozen protocol](PROTOCOL.md) · [Verifier](verify_domain.py) · [Site projections](projections.csv) · [Contrast shapes](contrast-shapes.csv) · [Bands](bands.csv) · [Consistency checks](identifiability.csv) · [Results](results.json) · [PDF](support.pdf)

## Hypothesis and scope

A useful chamber contribution must be distinguishable from both a different contact placement and an ordinary isobar curvature. Test 24 supplied no physical MeV conversion. No unique cross-sector rule was derived in Test 23. We therefore applied the stated fallback and tested support, rank and identifiability only. No model scale was selected, no additional mass or interpolation scores were assigned and no independent measurements were reserved. All comparisons are retrospective.

Exactly 472 of 2,548 AME2020 nuclei in the lab lie in $2\le A\le64$. For each parity use only complete local six-mass comparisons. Let $U$ contain indicators for each Z, N and A, and $D$ the integer contrast matrix. We check $DU=0$ and certify rank lower bounds by elimination modulo 1009. In each parity these sum to the site count, proving exact complementary ranks. The site projections use the orthogonal complement of $U$ within each parity separately. They are dimensionless model shapes. They do not use a common physical normalization.

## Coverage and support

| Z / N parity | Sites | Additive rank | Contrast rank | Interior active | Old ledger active | Different from rewired |
|---|---:|---:|---:|---:|---:|---:|
| Even / even | 124 | 64 | 60 | 48 | 17 | 42 |
| Even / odd | 113 | 63 | 50 | 50 | 30 | 48 |
| Odd / even | 118 | 64 | 54 | 54 | 30 | 51 |
| Odd / odd | 117 | 65 | 52 | 46 | 29 | 38 |

Of the 403 independent even-even comparisons only 60 remain. All three wider comparisons fall outside the sector. Of the 357 Test 17 primary rows, **35** remain. On those rows the interior response is active on 23, the ledger on 7, parabolic sharing on 22 and both valence controls on 17. The two graph columns have rank two on each complete parity sample. Removing all interior links leaves the Test 02 reference with zero increment. Support means absolute magnitude above $10^{-9}$.

![Coverage and nonzero responses](support.png)

Rows use the frozen pair controls, with odd inventories averaged after computing each response. The trained valence column is divided by the fixed coefficient $3C/4$ to express it in the same load units as the fixed valence column. This affects amplitude and preserves support. Band tables include removal of overlapping training elements, active counts after omitting each band and the endpoint shifts. No new training occurs. There are no eligible nuclei above Z = 40. The heavy-region and broad accuracy criteria cannot be met on this domain.

## A scale-independent counterexample

The [Test 23 identity](../test-23-species-packing/) forces the six-mass contrast of every exchangeable quadratic model on top of Test 02 to have the form $(Z-N)h_A$. This holds even with a freely chosen coefficient for each mass number. For any two centers at the same A the following quantity must vanish, where $y_i$ is the measured six-mass contrast minus Test 02 and $d_i=Z_i-N_i$.

$$d_2y_1-d_1y_2=0.$$

At **A = 62**, the centers (26,36) and (28,34) both have negative $Z-N$. Their residuals are **+0.670887 and −0.368757 MeV**, opposite in sign. Neither six-point comparison touches an equal-inventory site. The combination is −7.712891 MeV with independent standard deviation 0.072681 and an upper bound on standard deviation of 0.166006 from the marginal uncertainties. After multiplying the two residual errors by their coefficients and applying the triangle inequality, at least one absolute discrepancy must reach $7.712891/(6+10)=0.482056$ MeV at the central values. This compares six-mass differences, not the binding of two individual nuclei.

Of 111 same-A checks with both $d_i$ nonzero, 97 exceed one upper-bound standard deviation, including 60 of 70 avoiding equal inventories. Shared mass coefficients were merged before error propagation. These are overlapping diagnostics, not independent significance tests. The fixed baseline has its own modeling uncertainty.

## Recommendation and reproduction

Retain the contact geometry as a conditional model. Reject the uniformly averaged quadratic term as an exact explanation of the fixed-baseline residuals. A different assignment mechanism would have to predict the opposite signs at A = 62 without using those masses to choose a configuration. Run `python test-25-chamber-transfer/verify_domain.py --plot` from the lab root after Tests 01–24.
