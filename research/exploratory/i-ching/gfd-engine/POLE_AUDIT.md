# How much of the BBP clock has to be specified?

**Result.** In a closed eight-slot read with both specified pole pairs cancelled, any four occupied slots with arbitrary real weights force base 16 and the BBP numerator up to scale and a delay of zero, one or two. Silencing slots 7 and 8 removes this delay. With those two slots silent, even one vacancy among the six children suffices. A six-child counterexample shows why the vacancy matters.

This extends [the clock calculation](BBP_FILTER.md). It removes the prescribed durations. Cancellation at the two angles remains an independent hypothesis. The calculation neither derives this hypothesis from GFD time evolution nor requires π as input.

## Five roots fix the six-child case

Slot j carries the coefficient of x^(j−1) in a nonzero real polynomial p, with denominator 1−x⁸/L. Write R=L^(1/8)>1 and s=R/√2. Impose closure p(1)=0 and cancellation at iR and (−1+i)s. Reality gives the conjugate roots. All five are distinct. Consequently

    p(x) = Pₛ(x) q(x),     deg q ≤ 2,     L = 16s⁸,
    Pₛ(x) = (1−x)(x²+2s²)(x²+2sx+2s²).

Silence in slots 7 and 8 forces q constant. In increasing powers of x the coefficients of Pₛ are

    (4s⁴, 4s³(1−s), 4s²(1−s), 2s(1−2s), 1−2s, −1).

On s>1/√2, the only possible zeros occur together at s=1 in slots 2 and 3. Thus a single vacancy fixes the unshifted polynomial B=4−2x³−x⁴−x⁵ up to scale. No sign or integrality condition was used. For all s>1 there is one positive source and five negative sinks. For example s=2 gives

    L=4096,     P₂ coefficients = (64,−32,−16,−12,−3,−1).

At source normalization 4 this read integrates to less than 3, since P₂ is nonnegative on [0,1] and (4096/4095) ∫₀¹ P₂(x)/16 dx < 3. Closure, TIME silence and both cancellations by themselves do not imply π.

## All eight slots with one source

Give the source at slot j₀ weight m>0. Write −a_d for the weight at relative delay d modulo 8, d=1,…,7, allowing a_d=0. The actual signed exponent difference u_d is d or d−8. Set y_d=a_d R^u_d/m. Dividing each pole equation by the source term gives

    Σ y_d V_d = V₀,     V_d=(cos(πd/2), sin(πd/2), cos(3πd/4), sin(3πd/4)).

Row reduction gives an exact description of the angular constraints for y_d≥0.

    y₄ = 1+y₂+y₆
    y₃ = √2+y₁+(y₂+y₆)/√2
    y₅ = √2+y₇+(y₂+y₆)/√2
    y₁+y₆/√2 = y₇+y₂/√2

Delays 3, 4 and 5 are compulsory. None can wrap past slot 8. Indeed closure demands 1=Σ y_d R^(−u_d), and a wrapped compulsory delay alone would contribute at least R^(8−d)>1. Hence j₀≤3. It follows that

    1 ≥ √2/R³ + 1/R⁴ + √2/R⁵.

The right side decreases strictly and equals one at R=√2. This proves **L≥16**. Equality holds exactly when there are no other sinks, in which case the sink fractions are (1/2,1/4,1/4). The last row requires any extra sinks to enter at least in pairs. Up to five occupied slots therefore give only x^(j₀−1) B up to scale. At source 4, a positive shift strictly lowers the integral because 0<x<1 and B(x)>0 in the interior.

## Dropping the sign assumption

For reproducibility, [pole_audit.py](pole_audit.py) exhausts the signed case through five occupied slots using exact polynomial arithmetic. Form the 8×3 matrix whose columns are the coefficients of Pₛ, xPₛ, x²Pₛ. At least three vacant slots require some 3×3 row minor to vanish. The script factors all 56 determinants and counts real roots of every other factor on [7/10,∞), a superset of the admissible interval. The two cases are as follows.

* At s=1 all singular triples have rank two. Their null lines give q proportional to 1, x, x², x−1, x−2, x(x−1) or x(x−2). Only the first three have four taps. The last four yield five taps with signs split two against three.
* The only other admissible root solves 4s³−4s²+2s−1=0 in (3/4,1). Only slots 2,5,7 vanish. The polynomial coefficients up to scale are (−s²,0,−1/2,s²−s+1/2,0,2s−1,0,1−s). This gives a five-tap example below base 16 with two sources after sign reversal.

Thus arbitrary signs are harmless with four taps. With five they change the answer.

## Path converse and independent controls

Encode the paired trigrams by the three digits 2aᵢ+bᵢ and append their XOR. The permutation sign χ is zero on repeats. The script independently reconstructs its support from the four reflected Pascal entries and its orientation from the three complementary axis classes {4,3}, {2,5}, {1,6}. Complementing a trigram leaves χ unchanged. Use the unsigned axis representatives e₁,e₂,e₃ in this order. Then χ(a,b) is minus the sum of components of their cross product, with zero for trigrams 0 or 7.

The two increasing four-child paths with constant nonzero χ and two trigrams of each Hamming weight 1 and 2 are 1236 (+) and 1456 (−). More strongly, take **any** increasing four-child path with arbitrary positive edge fluxes. Its outgoing-minus-incoming divergence is closed with at most four occupied slots, confined to 1 through 6. If it cancels both pairs it must be proportional to B. Therefore the path is 1456 and the fluxes, obtained by cumulative sums, are proportional to (4,2,1). These fluxes on that path also suffice. The opposite path fails the two-pair test. This argument does not require a choice of χ sign or a flux ratio in advance.

Run `python -B pole_audit.py` with SymPy. The script also solves the fixed far-neighbor barycentric equations on all six duration orderings and the variable-radius quarter-turn condition on all 18 integer placements from [the core read](CORE_READ.md). The pole tests distinguish two possible reads. A physical mechanism selecting the tests remains open.
