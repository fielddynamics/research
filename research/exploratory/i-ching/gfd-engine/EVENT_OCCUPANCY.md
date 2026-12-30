# Does the field visit the requested tiles on its own clock?

**At the 332 evenly spaced exchange ticks, no initial state of the isolated linear cell can put even 3.122% of its total power on the requested tiles on average.** The digits supply the scoring rule only. They do not enter the Hamiltonian, the event spacing or either lab launch. The optimized control deliberately uses the entire record. A single normalized state evolves continuously, without resets.

This test fixes the interval to the signed Pascal exchange half-period T. The [arbitrary-time test](NATIVE_WALK.md) covers nonuniform and adaptive timing, with a weaker concentration bound. Here contact and depth terms are zero. The 24 single-tile launches with nonzero signed overlap also give this spacing on their signed projection. Arbitrary launches may lack that clock component, in which case these times are only an external sampling grid.

## Optimum over all launches

Write Pⱼ for the rank-two projection onto the same hexagram address in both chambers, with zero on the origin. Let jₙ be the nth requested tile, U = exp(−iHT), N = 332. Then the mean requested occupancy for a unit initial state z is

    z* S z,    S = (1/N) Σₙ₌₁ᴺ (Uⁿ)* P_{jₙ} Uⁿ .

The top eigenvalue is the exact optimum, even allowing the initial state to be chosen with foreknowledge of the entire schedule. A common time offset changes S by unitary conjugation. Reversing the sequence gives a matrix unitarily conjugate to its complex conjugate because H and the projections are real. Therefore the entire spectrum is unchanged. The optimization by itself cannot select a direction of time.

| Schedule | Numerically optimized mean power |
|---|---:|
| Archived octal walk | 3.11133635% |
| Reversed order | 3.11133635% |
| One permutation with the same tile counts, seed 79 | 3.20312105% |

The single shuffle is an order control. It provides no population-level inference.

| Launch | Mean requested power | Unique maxima | Maxima including ties |
|---|---:|---:|---:|
| Signed transfer | 1.45582329% | 0 | 116 |
| Lab single tile 123 | 1.51234049% | 7 | 7 |
| Leading eigenvector of S | 3.11133635% | 35 | 35 |

The live JavaScript experiment finds the first extremum of the signed transfer independently, then repeats that interval for each launch. The first two power traces agree with direct diagonalization at all 332 samples within 10⁻⁹ absolute error. A numerical tie uses a power tolerance of 10⁻¹⁰. Optimizing mean power differs from maximizing the number of winners. The universal bound concerns mean power, and leaves open weak winner encodings on other launches.

## Certificate for the upper bound

Run `OPENBLAS_NUM_THREADS=1 python -B event_occupancy.py`. Only the final comparison uses a floating-point eigensolver. The bound is established by the following integer checks.

1. Use M=2H, an integer symmetric matrix with absolute row sums at most 32. For T=π/4 the step is exp(−iMπ/8). Machin's identity and 40 terms of each alternating arctangent series certify an approximation to π/8 within 2⁻¹⁰⁰. This supplies an independent interval for the scoring calculation after the clock has been derived.
2. Evaluate the degree-100 Taylor polynomial by matrix Horner recurrence at scale L=2¹⁰⁰. The operator norm of the exponent is below 13. Along the imaginary axis the exponential has unit modulus, giving the remainder bound 13¹⁰¹/101! by the integral form of Taylor's theorem. Rounding down each real and imaginary part costs at most 187/L in Frobenius norm per stage. These errors amplify by a sum bounded by exp(13) < 3¹³. Including the angle uncertainty, total error is below 10⁻¹².
3. Round to nearest at scale Q=2²⁹. The operator norm cost is at most 94/Q. Hence the one-step error is below ε=2⁻²². Apply this matrix repeatedly, rounding products at the same scale. The nth power error is below 3nε by induction, using 1+3Nε < 2 as a norm bound for prior powers. The code checks row and column squared norms before integer products to preclude overflow via Cauchy–Schwarz.
4. Form the score matrix G for those approximate powers with each summand rounded to nearest, incurring at most another 94/Q in its mean. A numerical Cholesky factor suggests a factor of 0.031118 I − G. An integer check verifies that the rounded factor times its adjoint has residual with absolute row sums below 10⁻⁶. Thus the exact score for approximate powers has top eigenvalue below 0.031118 + 10⁻⁶ + 94/Q < 0.17641².
5. View the projected states stacked over time and divided by √N as a single observation operator. Replacing the approximate powers by the true ones increases its operator norm by at most 3Nε. Therefore the actual mean score is bounded by (0.17641 + 3Nε)² < 0.03122.
