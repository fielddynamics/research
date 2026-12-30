# Recovering the BBP base from the cancelled poles

The [cyclotomic study](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/bbp%20and%20pi%20field%20closure%20stepping/bbp_cyclotomic_structure.md) identifies the cancelled 90° and 135° pole pairs at base 16. Here we reverse that calculation with **unknown base and unknown weights**. The resulting theorem uses the four-tap clock class suggested by the [tetrahedral axis read](CORE_READ.md). It makes no assumption about the integral's value.

## What is assumed

Let the four durations be any permutation of (3,3,1,1), including schedules that start on a short step. Their partial sums, starting at zero and omitting the terminal 8, are the arrival offsets (0,j,k,l). Write

    p(x) = m − a xʲ − b xᵏ − c xˡ,     a,b,c > 0,     m = a+b+c.
    S = ∫₀¹ p(x)/(1−x⁸/L) dx,          L > 1.

The balance condition is p(1)=0. Put R = L^(1/8), r = R² > 1. A cancelled pole at angle θ means p(R exp(iθ)) = 0. For real weights this cancels its conjugate as well. Cancellation is an additional constraint on a rational read. A tetrahedron, the binary encoding, and unitary evolution alone supply no general reason for it.

## One cancelled pair and integer weights

Require only the quarter-turn cancellation p(iR)=0. The first and last sink offsets j,l are odd. Four of the six clocks have j and l congruent modulo four, making their imaginary contributions nonzero with the same sign. The two surviving clocks have k=4. Their equations are

| Durations | Offsets | Real condition | Imaginary condition |
|---|---|---|---|
| 3,1,1,3 | 0,3,4,5 | b=m/r² | a=cr |
| 1,3,3,1 | 0,1,4,7 | b=m/r² | a=cr³ |

For source m=4 the first row gives c=4(r−1)/r² ≤ 1 because (r−2)² ≥ 0. The second row divides this expression by r²−r+1 > 1. Positive integer sinks force equality in the first row. Thus r=2, L=16, and (a,b,c)=(2,1,1). In the nine schedules with a long departure this same choice uniquely minimizes arrival cost, as proved in [the core analysis](CORE_READ.md).

**What fixes four?** If integer source size is free, both rows have infinitely many solutions. Since r²=m/b and either r or r³ equals a/c, r=t/u is rational with coprime integers t>u>0. Write D=t²−tu+u². The primitive solutions are

| Offsets | m | a | b | c |
|---|---:|---:|---:|---:|
| 0,3,4,5 | t² | t(t−u) | u² | u(t−u) |
| 0,1,4,7 | t²D | t³(t−u) | u²D | u³(t−u) |

These are in lowest terms since the displayed c and m are coprime in each row. The unique minimum source size is four at t=2,u=1 in the first row. A larger example, t=3,u=1, has base 81 and weights (9,−6,−1,−2). Its first orbit alone exceeds four. A quarter-turn cancellation therefore permits values far from π without a normalization or second condition.

## Both cancelled pairs and real weights

Combining the quarter-turn condition with the far-neighbor test suggested by the core analysis removes the integrality hypothesis. Require p(R exp(3πi/4))=0 at the **same unknown radius**. In the first surviving row the odd powers form a conjugate pair at ±45° with equal weighted magnitude. In the second they lie at ±135°. Substitution yields

    p(R exp(3πi/4))/m = 2 − √(2r) (r−1)       for 0,3,4,5
                       = 2 + √(2r) r³ c/m      for 0,1,4,7.

The second expression is strictly positive. In the first, squaring the equality gives 2(r−2)(r²+1)=0, and r=2 satisfies the original condition. Thus L=16 and (a,b,c)/m = (1/2,1/4,1/4) follow uniquely. The ratio leaves an overall scale. For m=4 the integral is π, and for general m it is mπ/4.

## Direct evaluation and engine control

At m=4 the resulting p factors as (1−x)(x²+2)(x²+2x+2). Expanding the geometric denominator converges uniformly on [0,1]. The orbit at depth h is

    16⁻ʰ [4/(8h+1) − 2/(8h+4) − 1/(8h+5) − 1/(8h+6)].

An antiderivative of the summed integrand is

    2 log[(2−x²)/(x²−2x+2)] + 4 atan(x−1).

The logarithm vanishes at both endpoints, and the angle changes by π/4 before multiplication by four. This recovers the archived integral independently of any comparison of rounded digits.

In the [folded cell](FOLDED.md), every balanced four-vector has the same energy 5. A linear tap read at i√2 therefore keeps either a zero or a nonzero magnitude for all times. In particular the vector (4,−2,−1,−1) gives zero while (4,−1,−2,−1) does not. Equal energy and equal norm do not select the null. Applying the complex detector requires a chosen clock and weights. Cancellation of a filter pole is different from damping in the Hamiltonian.

Run `python -B bbp_filter.py` for exact polynomial elimination across all 18 clocks and weight assignments with integer m=4, symbolic identities for real weights, primitive-family checks through t=20, and the antiderivative and counterexample.
