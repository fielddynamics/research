# Test 24 · Beryllium and oxygen constrain the same scale

**Completed · The common-scale penalty cannot recover both measured thresholds.** [Task](TASK.md) · [Frozen analysis](../test-25-chamber-transfer/PROTOCOL.md) · [Verifier](verify_thresholds.py) · [Precomputed equations](forecast.csv) · [Thresholds](thresholds.csv) · [All pair bounds](bounds.csv) · [Results](results.json) · [PDF](scales.pdf)

## Hypothesis and accounting

Use positive binding, with $\Delta_m=B(2m,2m)-m B(2,2)$ relative to separated alpha particles. The Test 02 baseline is the Paper XIII bulk term minus the charge valley plus the fixed equal-inventory contact. Each piece is differenced separately. No zinc shift or valence coefficient is added. The frozen uniform assignment probe subtracts $\gamma(\overline R_m-m\overline R_1)$, with $\overline R_1=0$. The deletion control has zero junction contribution. The scale $\gamma$ would have units of MeV per dimensionless response and is not supplied by the graph action. Tests 11 and 22 do not derive that conversion. A contact bonus already exists in Test 02, so adding another term also requires a distinct physical origin.

Before computing the new comparisons we recorded the affine predictions through calcium-40 in commit `99fcc51` (forecast SHA-256 prefix `419a3de`), including neon $33.31528-160\gamma/57$ and magnesium $42.98545-64\gamma/23$ MeV. These are functions of an unknown parameter, not blind point predictions. The verifier checks the archived hash.

## Observations

| Relative to isolated alphas | AME2020 MeV | Baseline MeV | Chamber slope | Scale required for exact match, MeV |
|---|---:|---:|---:|---:|
| Be-8 | −0.091840 | 6.403661 | −16/21 | 8.52535 |
| C-12 | 7.274748 | 14.722474 | −16/11 | 5.12031 |
| O-16 | 14.436666 | 23.828835 | −32/15 | 4.40258 |

**A necessary inequality.** Getting the sign of Be-8 right requires $\gamma>8.404805$. Then $\Delta_4<5.898584$ MeV, more than **8.538 MeV below oxygen's measured threshold**. Even allowing either sign, for any two errors $e_i+d_i\gamma$ the largest absolute error is at least $|d_j e_i-d_i e_j|/(|d_i|+|d_j|)$. For Be-8 and O-16 this bound is 2.31454 MeV. The carbon-plus-alpha difference is 7.161918 MeV, with baseline 9.106361 and slope −0.678788. It reuses the same masses.

![Scales separately implied by the measured thresholds](scales.png)

The stated weak sign and improvement criteria would allow $8.404805<\gamma<8.768462$ for the interior matching. The upper limit comes from requiring a smaller mean absolute error than the baseline's 17.13177 MeV on neon through calcium. The control matching has no such interval. These are consistency constraints calculated from existing data. Selecting a number in the interval would be calibration. No value was adopted, so the prediction criterion remains unmet.

With a separate constant energy per occupied bond the excess counts are 1, 3, 6 on the full graph and 0, 1, 3 on the exterior. The contact term alone cannot reproduce the sign pattern. Adding it to Test 02 leaves at least 4.22583 MeV error on one development threshold for the full graph, or 6.49550 MeV for the exterior.

## Measurement limits and verdict

The mass-excess formula $m M_{\rm excess}(\mathrm{He})-M_{\rm excess}(X)$ independently reproduces the binding differences. After merging all coefficients of shared masses, the independent standard deviation is the Euclidean norm of the weighted uncertainties and the worst-correlation bound is their absolute sum. For Be-8 these are 0.0000350 and 0.0000353 MeV. Model uncertainty is excluded. The discrepancy is a limit on this ensemble, baseline and energy law. A quartet need not be a physical alpha cluster. Shell structure, competing configurations and antisymmetrization are unresolved. Run `python test-24-alpha-thresholds/verify_thresholds.py --plot` from the lab root.
