# Test 36 · Where the midpoint sign comes from

[Task](TASK.md) · [Python](verify_turn.py) · [Predictions](predictions.csv) · [Metrics](metrics.csv) · [Bounds](results.json) · [Figure](../test-37-odd-occupancy/midpoint.pdf)

## Question

Use the unchanged [Test 02](../test-02-shared-gates/) baseline and [Test 03](../test-03-shell-occupancy/) open-shell terms. There is no new fit. The baseline uses the zinc anchor, charge valley and equal-even bonus. Its binding for the empty reference is zero. The gate locations, penalty sign and scale are inherited hypotheses. [Test 35](../test-35-native-midpoint/) concerns the native dynamics and supplies no conversion from amplitudes to binding energy.

For five consecutive bindings spaced by two protons and two neutrons define $J=(B_0+B_4)/2-B_2$. This is the change of the mean gain between the two halves of [Test 34](../test-34-four-gains/). In a shell of $L$ positions containing $k$ pairs let $U=k(L-k)/L$. The separate rule subtracts $C(U_p+U_n)$ from binding. The shared rule restores $CU_pU_n/(U_p+U_n)$ when the denominator is nonzero, with $C=17m_ec^2/4=2.171746$ MeV. At equal inventories the shared penalty is three quarters of the separate penalty. The equality to the polar squared-norm fraction is algebraic. The rules differ off the equal-inventory line.

## Exact sign and scale test

For equal pair counts $q$, write the correction as $-2K U(q)$. This includes separate and shared costs with $K=C$ and $3C/4$. It also covers a fixed linear response to a fixed spatial template times $\sqrt{U}$ evaluated by any fixed homogeneous quadratic energy. In that case the matrices collapse into one coefficient. Changing the drive template, interference with a background or a shell-dependent energy conversion could escape this assumption.

| Midpoint | Pair count at start, middle, end | Values of U | Change in J |
|---|---|---|---:|
| Be-8 | 0, 2, 4 | 0, 2/3, 0 | $+4K/3$ |
| Ni-56 | 12, 14, 16 | 1, 0, 18/11 | $-29K/11$ |

For positive $K$ the Be-8 penalty lowers the middle binding. At Ni-56 the middle is closed and the two flanks are penalized. **The shell rule supplies the correct directions for these corrections.** Test 02 already has both overall signs.

| Endpoint | Measured J | Test 02 | Separate | Shared |
|---|---:|---:|---:|---:|
| O-16 | +7.3102 | +5.5108 | +8.4064 | +7.6825 |
| Ge-64 | −5.3392 | −0.3241 | −6.0496 | −4.6182 |
| Zn-64 | −3.3587 | −0.5147 | −1.8967 | −1.6852 |
| Ni-64 | +0.3768 | −0.9890 | +1.9725 | +0.6245 |

All energy differences are in MeV. Matching O-16 needs $K=1.349563$, while Ge-64 needs $K=1.902307$. For residuals $r$ measured relative to Test 02, the combination $87r_O+44r_{Ge}$ is unchanged by every common $K$ because $87(4/3)=44(29/11)$. Dividing its absolute value by 131 gives a **0.489453 MeV lower bound** on the larger midpoint error at the tabulated central values. Its marginal mass standard deviation is bounded by 0.002011 MeV holding the baseline fixed. No model uncertainty is included.

## Oxygen identifies another missing contribution

For the sequence empty, He-4, Be-8, C-12, O-16 the occupancies give $U=(0,0,2/3,2/3,0)$. The shared rule predicts a plausible J but misses how the gains change within each pair. Define

$$u+v=B_0-2B_1+2B_2-2B_3+B_4.$$

Any penalty that vanishes at closure and gives identical corrections to Be-8 and C-12 cancels here. Test 02 gives +7.191209 MeV. The measured result is −0.296510 MeV. At least one within-pair difference must miss by **3.743859 MeV** or more. The SD bound on the sum from mass marginals is 0.000071 MeV.

Subtract from the measured-minus-baseline binding residual the line connecting the empty and O-16 endpoints. The required changes relative to that line are +2.348042 MeV at He-4, −1.799417 at Be-8 and −0.403600 at C-12. This is an inversion of the observed differences, not a prediction. It points to both the isolated helium term and the difference between one filled and one empty position in a three-pair shell. [Test 37](../test-37-odd-occupancy/) examines the latter.

## Benchmark

The 494 common sequences have five masses available in each [reference table](../data/SOURCES.md). Errors are mean absolute errors in MeV. The within-pair column averages the errors in $u$ and $v$ equally.

| Model | J | Within pairs | Correct signs of J |
|---|---:|---:|---:|
| Test 02 | 1.213 | 0.909 | 421 |
| Separate shells | 1.168 | 0.875 | 305 |
| Shared shells | 1.010 | 0.810 | 414 |
| Three-quarter weight on separate | 1.028 | 0.742 | 354 |
| One-quarter weight on separate | 1.068 | 0.783 | 416 |
| Liquid drop plus equal-count and separate shell terms | 0.873 | 0.684 | 423 |
| FRDM2012 | 0.437 | 0.540 | 447 |
| HFB14 | 0.426 | 0.531 | 458 |

For all 516 sequences the shared rule lowers J error from 1.285 to 1.101 MeV. Omitting all sequences containing O-16, Ge-64 or Zn-64 leaves 502 and changes these numbers to 1.264 and 1.094 MeV. This exclusion does not remove the historical zinc normalization. These are overlapping, retrospective comparisons. The archived mass models have their own prior calibrations.

For the conditional single-profile comparison, 388 sequences have parity magnitude above three times the marginal SD upper bound. This is a descriptive count. The diagnostic uses $d=(-B_0+4B_1-6B_2+4B_3-B_4)/8$ with repeated masses combined first. Run **python verify_turn.py** after Tests 03 and 34–35.
