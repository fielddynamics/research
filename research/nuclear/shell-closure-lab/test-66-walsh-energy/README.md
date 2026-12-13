# Test 66 · What can the 64 Walsh gains change in the oxygen comparison?

[Task](TASK.md) · [Python](verify_energy.py) · [All bounds](bounds.csv) · [Exact multiplicities](distribution.csv) · [Sign operators](../test-65-walsh-keys/)

## Hypothesis

Could a single diagonal operation in the 64-mode Walsh basis supply the [112.829570 keV oxygen shortfall](../test-44-oxygen-screening/)? Address phases were tested in [Test 51](../test-51-address-memory/). Here the sign changes occur **between** a Walsh transform and its inverse. This test allows symmetry breaking and a separate optimal chord for each load. It covers the full sign family, including masks selected with knowledge of the target.

## Method

Keep the carbon calibration, projector and denominator of [Test 49](../test-49-reset-symmetry/). Each parent has four adjacent quartets. The indicator $y$ omits one quartet for carbon or none for oxygen. The input $x$ is either $y$ or its stored contrast $Ky$. For gain vector $g$ compute

$$
D(g)=\frac{Q_3}{64}\frac{\|MW\operatorname{diag}(g)Wx\|^2}{\|Ky\|^2},\qquad Q_3=7.27474761\ {\rm MeV}.
$$

The factor $1/64$ enters once as a conversion assumption. It is not inferred from the data in this test. The carbon value comes from measured masses. Neither this quantity nor the completed oxygen control is a prediction of total binding.

Use the two integer vectors $u,w$ of [Test 48](../test-48-mode-routing/), with $M=uu^T/12+ww^T/36$. Precompute the two integers per key

$$
(a_i,b_i)=24(Wx)_i\big((Wu)_i,(Ww)_i\big).
$$

The code verifies integrality for every input. The measured power is the following degree-two polynomial in the gains,

$$
\|MU_g x\|^2=
\frac{3(\sum_i a_i g_i)^2+(\sum_i b_i g_i)^2}{36\cdot24^2}.
$$

Start with one copy of $(0,0)$. For every key add its vector to each running sum and subtract it in a second branch. Combine identical sums by adding their counts, including a doubling for each zero key. This computes the coefficients of the Laurent polynomial

$$
\prod_i \left(X^{a_i}Y^{b_i}+X^{-a_i}Y^{-b_i}\right).
$$

The verifier checks that each histogram counts exactly $2^{64}$ chords and verifies its first moment independently by sign orthogonality. It also checks the all-positive chord against direct projection and all 280 flat rotation-invariant representatives against the unrestricted distribution.

## Results

Maximum conditional contribution in keV, taking the largest value over the indicated placements.

| Walsh family | Carbon raw | Carbon stored | Completed oxygen, either |
|---|---:|---:|---:|
| All sign chords | 27.207750 | 12.092333 | 0 |
| 280 flat, rotation invariant | 12.092333 | 9.069250 | 0 |
| Four exchange-invariant, Walsh-negative flat masks | 12.092333 | 7.053861 | 0 |
| Three independent digit factors | 12.092333 | 3.023083 | 0 |
| Product of the four masks | 12.092333 | 3.023083 | 0 |
| Oxygen shortfall used as comparison | 112.829570 | 112.829570 | — |

The four-mask product here acts once with the inherited readout. The prior three-pass normalization remains in $Q_3/64$. There is no second factor of $1/64$. The raw unrestricted maximum exceeds the bound in Test 49 because the independent gains need not respect rotation and exchange.

**Why there are only four raw carbon levels.** In every raw carbon placement exactly six keys have nonzero overlap with the input and the readout together. Their vectors are $(\pm12,0)$. The signed sum is therefore 12 times a sum of six signs. Its absolute value in units of 12 is 0, 2, 4 or 6, giving mixed powers $0,1/12,1/3,3/4$. The multiplicities are $(20,30,12,2)2^{58}$. The minimum denominator $47/15$ gives a maximum normalized contribution $45/188$. Ten stored carbon loads also use six keys. The other six use 27 keys and give 116 distinct levels each.

**Why the oxygen controls vanish.** A complete parent has a Walsh transform supported on the four frequencies that are zero on the last two digits. Both mixed probes vanish on this support. The stored case also has disjoint support, verified by all 64 vector pairs being zero. No diagonal gain can transfer weight to a missing frequency. This is a selection rule of this readout and preparation. Oxygen itself has nonzero binding.

## Scope and next test

The objective is convex in each real gain separately. Replacing each gain by one of its endpoints can only increase or preserve a maximum, so every real setting in $[-1,1]^{64}$ obeys the same sharp upper bounds. A sequence of such diagonal responses in the same basis collapses to a single product mask. The zero for the oxygen controls even holds for complex diagonal gains. The carbon maximum here is for real gains.

An intermediate operation that actually couples frequencies changes the problem. A useful follow-up is to specify an address operation independently of the masses, verify that it moves the four-frequency parent support into the probe support, and only then compare the power with the existing budget. An unrestricted matrix can always move one unit vector to another, so the physical restriction on the operator matters.

Run **python -B test-66-walsh-energy/verify_energy.py** from the lab root after Test 65. Exact fractions and full integer multiplicities are archived. Values in keV are rounded for display.
