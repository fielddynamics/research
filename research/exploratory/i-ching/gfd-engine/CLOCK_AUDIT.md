# A one-tile clock and the precision cost of reading it

**One local excitation suffices to reveal the exchange clock if it overlaps the signed Pascal pattern.** This result concerns the measured projection. The original two-mode signed preparation is unnecessary for that particular observation in an isolated linear cell. The sign mask remains part of the detector.

## The 64-address test

Let P contain the two unnormalized 132-vectors (χ,0,0) and (0,χ,0). The entries of χ are the [alternating Yang Hui records](UNIFICATION.md), nonzero on 24 positions out of 64. At zero contact and rotation the real symmetric chamber operator obeys

    Pᵀ P = 24 I,     Pᵀ H = [[3,−2],[−2,3]] Pᵀ.

Consequently y=Pᵀz/√24 evolves as a closed pair even when z has power elsewhere. A unit-amplitude tile j in chamber B gives y(0)=(0,χⱼ/√24). For each of the 24 signed positions the observed power is exactly 1/24 of the total. Its imbalance, divided by this initial projected power, is −cos(4t). The sign reverses for a launch in A. The first opposite extremum is at π/4. This explains why the same single tile can have its first **total** imbalance extremum near 0.443143 and its first **signed** extremum near 0.785398.

On each of the remaining 40 addresses at least two of the four labels are absent from the paired word. Swapping those two labels fixes the tile but reverses both columns of P. The swap commutes with H and permutes the contact pairs. Uniqueness of the initial-value solution forces the signed projection to remain zero, even under the symmetric contact law. Breaking this symmetry can invalidate the argument.

At contact g=1 the initial signed fraction on a signed tile is still 1/24, but the linear projection ceases to be autonomous. With the engine's single-tile amplitude 0.75, the projected power at t=0.7 is 0.97053339 of its initial value. This control differs from the [pure signed launch](NATIVE_CLOCK.md), which remains in the two-mode space at nonzero contact.

## From the first extremum to an octal prefix

For the linear isolated exchange define scaled time x=Ωt, Ω=4 from the verified eigenvalue gap. The normalized B-launch imbalance satisfies D″=−D, D(0)=−1 and D′(0)=0, in x units. Its velocity starts as x−x³/6+x⁵/120−…. It is positive on (0,2] by the first two terms, and negative at 4 by the series enclosure. Zeros are simple by uniqueness. Starting from any zero gives the same solution up to scale and translation, so successive zeros are more than two scaled units apart. The crossing in (2,4) is unique.

The engine's integer recurrence in [native_flow.js](native_flow.js) brackets this crossing. With scale S and grid point x=X/S the positive series magnitudes satisfy

    t₀ = X,     tⱼ = tⱼ₋₁ x²/[(2j)(2j+1)].

Flooring to integers at each step loses less than one unit in the first step. From j=2 onward the multiplier is at most 16/20. Thus cumulative error per term stays below 5 units. Once a floored magnitude vanishes, the alternating tail starting there is bounded by its first true magnitude, also below 5. The safety radius 5(j+1) covers all accumulated errors. The solver bisects only on certified signs and reports digits when both endpoints have identical prefixes.

As an independent check the audit brackets 16 atan(1/5) − 4 atan(1/239) by exact rational alternating sums. The tangent addition formula and the angle range identify this quantity as π. Its bracket lies inside the event solver's intervals at 1, 16, 332 and 384 octal places. All 384 octal places also agree with the separate BBP digit extractor. The first 332 vertex transitions, including full coverage at step 332, agree exactly.

## Numerical precision is part of the readout

For a scaled event angle X and n octal places, let k=floor(8ⁿX). A symmetric absolute error strictly below

    min(X − k/8ⁿ, (k+1)/8ⁿ − X)

guarantees an unchanged prefix. The rational bounds certify the following margins for X=π. The last column gives the smallest integer m such that an error bound of 2⁻ᵐ suffices.

| Octal places | Symmetric angle margin | m |
|---:|---:|---:|
| 4 | 8.91 × 10⁻⁶ | 17 |
| 8 | 2.78 × 10⁻⁸ | 26 |
| 16 | 1.22 × 10⁻¹⁶ | 53 |
| 156 | 4.68 × 10⁻¹⁴² | 470 |
| 192 | 7.39 × 10⁻¹⁷⁵ | 579 |
| 209 | 5.79 × 10⁻¹⁹⁰ | 629 |
| 332 | 1.25 × 10⁻³⁰¹ | 1000 |

With Ω exactly 4, the last margin corresponds to a timing error below approximately 3.13 × 10⁻³⁰². This is the precision required for this direct full-prefix timing protocol. Other algorithms can compute digits without measuring one event to that tolerance. High precision here comes from solving a verified two-mode equation in integer arithmetic. The ordinary numerical trajectory does not measure hundreds of digits. Converting the resulting scalar to octal, accumulating vertices and storing the path are additional operations. A state sampled at successive extrema of the isolated signed exchange just alternates between chambers.

Run `OPENBLAS_NUM_THREADS=1 python -B clock_audit.py` for integer operator checks, six permutation tests, 256 live tile launches, independent angle enclosures and the digit and traversal comparison.
