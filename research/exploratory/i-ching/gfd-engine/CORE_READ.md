# A geometric choice among the six clocks

**A single cancellation at a far octahedral neighbour selects the BBP schedule, even if the three negative readings have arbitrary real magnitudes.** This is conditional on the geometry, the clock alphabet, the sign convention, the period-eight series type and endpoint closure. The cancellation requires a premise of its own. No field equation is assumed to produce the clock.

## Two distinct sets of midpoints

Use the [GFD tetrahedron](MODEL.md) with vertices +++, +−−, −+− and −−+ at coordinates ±1, indexed by 0,1,2,3. Under the [I Ching reading](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/scripts/closure_walk_proof_iching.py) these normals correspond to trigrams 7,4,2,1. The two tetrahedra intersect in the octahedron |x|+|y|+|z| ≤ 1, since their eight combined face inequalities are precisely all signed sums bounded by 1.

* Each tetrahedron edge 0j has midpoint the positive unit axis eⱼ. The complementary edge has midpoint −eⱼ. These six points are core vertices. Dotting each oriented axis with the four tetrahedral normals and adding 2 gives the [3 and 1 reading rule](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/scripts/why_pi_verification.py). The three positive directions give (3,3,1,1), (3,1,3,1), (3,1,1,3). Axis reversal gives the remaining three permutations.
* Each **cube** edge has midpoint a permutation of (±1,±1,0). In the [octahedral tiling construction, Part III](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/proofs/bbp-coupling-polynomial-ladder), these are the twelve adjacent octahedron centres. One coordinate plane contains four points ±1 ± i. Their polynomial is x⁴+4. From the core centre toward +1 the two far neighbours are −1 ± i.

The period-eight denominator 1−x⁸/L vanishes at these four neighbours only for L=16, since (±1 ± i)⁸=16. It also vanishes at ±√2 and ±i√2, which are off the lattice. This explains where the base enters **if** one uses this doubled denominator. The geometric four-pole denominator alone would give a different series.

## Barycentric test

Order the faces with the positive source first. Let d be one of the six durations above. Read positions at 1 and at 1 plus each of the first three partial sums of d. Denote those partial sums by u,v,w. Take a source of 4 and sinks a,b,c > 0. The series numerator is

    p(x) = 4 − a xᵘ − b xᵛ − c xʷ.

Endpoint closure p(1)=0 means a+b+c=4. Cancellation of the far pair is equivalent to p(z)=0 for z=−1+i because the coefficients are real. Thus

    1 = (a/4) zᵘ + (b/4) zᵛ + (c/4) zʷ.

Geometrically the point 1 must be strictly inside the triangle formed by these three powers. In every case the three points are affinely independent. Solving the real and imaginary equations together with closure gives the complete table.

| Durations | Delays | Required sinks (a,b,c) |
|---|---|---|
| 1133 | 1,2,5 | 4, −2, 2 |
| 1313 | 1,4,5 | 4, −1, 1 |
| 1331 | 1,4,7 | 8, −5, 1 |
| **3113** | **3,4,5** | **2, 1, 1** |
| 3131 | 3,4,7 | 4, −1, 1 |
| 3311 | 3,6,7 | 4, −1/2, 1/2 |

For the surviving row the three points are 2+2i, −4 and 4−4i. Their weighted mean is 1. The other rows would require a second source. This test fixes the relative weights without prescribing the asymmetric 4,2,1,1 agreement rule. The absolute scale remains an input. Replacing 4 by a positive constant rescales the result.

The surviving numerator factors as (1−x)(x²+2)(x²+2x+2). The additional quarter-turn cancellation follows automatically here. With base 16 a primitive of p(x)/(1−x⁸/16) on [0,1] is

    S(x) = π + 4 atan(x−1) + 2 ln[(2−x²)/(x²−2x+2)].

Differentiation and the endpoint values 0, π verify the integral. Expanding the uniformly convergent denominator gives the Bailey–Borwein–Plouffe series term by term. The [ladder](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/proofs/bbp-coupling-polynomial-ladder) motivates far cancellation by asking for a π formula in its own class. Using that premise to choose the pole would already introduce the target. The test above states the cancellation explicitly so its status can be assessed independently.

## A second criterion using delay

Restrict now to a positive clock axis and positive **integer** sinks summing to 4. One sink has weight 2 and the others 1. Equivalently the four-vector b of signed weights is (4I−J)δ₀ + (δ₀−δₕ) with J the all-ones matrix and h the doubled label. Under the paired-bit convention, doubling h=1 singles out the upper trigram flip at the marked label.

Count each sink delay with multiplicity. The sorted list is componentwise at least (3,3,4,5), with equality only for the BBP row and a doubled first sink. The three clocks have delays (3,4,5), (3,4,7) or (3,6,7). Since xᵈ decreases with d for 0<x<1, the BBP integrand is strictly smallest throughout this interval at any fixed base L>1. Every orbit integral against x⁸ᵏ is also smallest. Consequently π is a sharp **lower bound** across these nine base-16 reads.

At the endpoint the total delay is −p′(1) ≥ 15. At base 16 this gives −S″(1) ≥ 16 with a unique minimum. In the variable θ=2 atan(x−1) the minimum is 4 at θ=0 by the chain rule. These link the [core settlement](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/g_from_topology/updated-research/gravity-time-recursion-bbp/10-g-bbp-core-settlement/BBP_CORE_SETTLEMENT.md) and [native rotation](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/g_from_topology/updated-research/gravity-time-recursion-bbp/11-g-bbp-native-rotation/BBP_NATIVE_ROTATION.md) curvatures to a finite choice of schedules. Curvature is a property of the read. No mechanical stiffness or spontaneous minimization has been inferred. Reversing the axis invalidates this minimum. Clock 1313 with sinks 1,1,2 even has the same endpoint curvature as BBP.

The [TIME-corner test](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/figures/plot_bbp_octahedron.py) assigns slots to trigrams by **position modulo 8**. These positions differ from the face-normal labels 7,4,2,1. Among the nine positive-axis schedules, avoiding both corners 7 and 0 fixes clock 3113, leaving three choices of doubled sink. The figure's uniqueness claim uses a different family, already constrained to evaluate to π.

Run `python -B core_read.py` for exact checks of all six barycentric equations, the 18 integer schedules, the integral and the reversed-axis control.
