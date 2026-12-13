# Test 63 · Binding energies on a four-bit Hadamard cube

**Completed.** [Task](TASK.md) · [Verification script](verify_binding.py) · [516 sequences](windows.csv) · [Benchmark](metrics.csv) · [Mass sources](../data/SOURCES.md)

## Hypothesis

Does the inversion of a three-bit corner pattern when the fourth bit changes predict the next alpha separation energy? The [15-site exchange study](../../../hadamard-null-cone-vortex-flywheel/closure-audit/core-exchange/) gives inversion on a matched mode space. Identifying the state of the fourth slot with a half period of that process is a new hypothesis. MeV is the unit of measured binding. No mode frequency or norm has been assigned a MeV value.

## Method

Use the [Test 34](../test-34-four-gains/) sequences. Each step adds two protons and two neutrons. Call the five binding values $B_0,\ldots,B_4$ in the [AME2020 atomic convention](../data/SOURCES.md). Write a four-bit record $F(s)=B_k$, where $s_i=\pm1$ and $k$ counts occupied slots, i.e. positive signs. This is a symmetric lift of five masses, not sixteen measured configurations. The mass differences impose no real assembly history. The same order-averaged coefficients result if $B_k$ is the uniform subset mean at each $k$.

Use the Walsh transform $H_2^{\otimes4}=H_4\otimes H_4$. With normalization $1/16$, the coefficient for subset $S$ is $\widehat F_S=\sum_s F(s)\prod_{i\in S}s_i/16$. Write $w_j$ for the mean coefficient at order $j$. Direct transformation gives

$$
16w_2=B_0-2B_2+B_4,\qquad
16w_3=-B_0+2B_1-2B_3+B_4,\qquad
16w_4=B_0-4B_1+6B_2-4B_3+B_4.
$$

On the symmetric lift, the three-bit parity sums with the fourth slot absent and present are

$$
P_0=-B_0+3B_1-3B_2+B_3=8(w_3-w_4),\qquad
P_1=-B_1+3B_2-3B_3+B_4=8(w_3+w_4).
$$

With heterogeneous subsets, these identities hold after averaging over which slot is fixed. The latter sum is the [Test 27 contrast](../test-27-quartet-curvature/). The [Test 35](../test-35-native-midpoint/) parity coefficient on the four gains is $2w_4$. The new comparison separates the component that stays the same between the two cubes from the one that reverses. Parseval's sum of squares is in MeV squared. It is not a second binding estimate.

**Forecast.** Inverting all three signs reverses their product. Any background quadratic or lower in the slot count contributes zero to each third difference. Thus an inverted profile plus that background requires $w_3=0$ and predicts

$$
\widehat B_4=B_0-2B_1+2B_3,\qquad B_4-\widehat B_4=P_0+P_1.
$$

This uses the first, second and fourth masses. The middle mass cancels exactly. In [Test 34](../test-34-four-gains/) notation the error equals $v-u$. No optimal coefficient was estimated. All comparisons are retrospective and windows overlap.

## Observations

| Endpoint | Midpoint | $P_0$ (MeV) | $P_1$ (MeV) | Observed minus forecast (MeV) |
|---|---|---:|---:|---:|
| O-16 | Be-8 | +7.550268 | −7.663098 | −0.112830 |
| Ne-20 | C-12 | −7.663098 | −2.227402 | −9.890500 |
| Ge-64 | Ni-56 | −5.373505 | +5.182945 | −0.190560 |
| Zn-64 | Fe-56 | +0.417326 | −1.013730 | −0.596404 |

For empty, He-4, Be-8, C-12, O-16 use $B_0=0$ and $Q_j=B_j-jB_\alpha$. The prediction becomes $Q_4=2Q_3=14.54949522$ MeV versus $14.43666565$ MeV observed, an overestimate of 0.78155% of the four-alpha gain. The result **uses measured carbon and helium**. It reproduces the [Test 44](../test-44-oxygen-screening/) residual of 112.82957 keV with a new interpretation as $-16w_3$. This is the same data identity, not independent confirmation. Be-8 drops out, so the forecast cannot explain its instability.

For oxygen, the conservative marginal standard-deviation upper bound on the residual is 0.0000006 MeV. We sum absolute mass weights times individual mass standard deviations after cancelling proton and neutron reference terms. This handles unknown correlations conservatively but omits model uncertainty. In 435 of 516 windows the absolute residual exceeds three times that upper bound.

| Forecast rule | All 516 MAE | 87 magic midpoints | 429 other midpoints |
|---|---:|---:|---:|
| Inverted three-bit profile | 1.462 | 1.619 | 1.430 |
| Repeat last gain | 0.934 | 0.965 | 0.928 |
| Quadratic through last three | 1.270 | 3.256 | 0.867 |
| Cubic through first four | 2.448 | 6.254 | 1.676 |
| Inversion on Test 02 residuals | 1.616 | 1.918 | 1.557 |

Errors are in MeV for the final total binding or equivalently the final alpha separation energy. The fixed [Test 02](../test-02-shared-gates/) smooth-contact model is a distinct absolute-mass comparator. The corrected version adds the forecast of its residual from the earlier points. The [full metrics](metrics.csv) also include the 494 windows covered by both reference models and the 502 windows remaining after excluding any containing oxygen-16, germanium-64 or zinc-64. Last-gain continuation beats inversion in both.

## Findings and summary

Opposite signs occur in 74/87 windows with a conventional magic proton or neutron count at the midpoint, versus 233/429 elsewhere. A localized midpoint shift alone adds $+3\delta$ and $-3\delta$ to the two parity sums. It can produce this sign pattern without a temporal resonance, and it leaves the forecast error unchanged. The reversal identifies a feature of the binding curve. It fails as a universal mass predictor.

## Reproduction

From the lab root run **python -B test-63-walsh-binding/verify_binding.py** after Tests 02 and 34. The script checks the full transform, inverse and Parseval identity for every window using decimal arithmetic and regenerates both CSV files. The endpoint controls use the same five-point coverage and evaluate no fitted model on a blind holdout.
