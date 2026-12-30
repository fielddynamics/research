# Asymmetric chains and single-tile launches

**Breaking the one-port symmetry does not automatically give an adjacent-line read.** In the linear engine we tested all 64 single-tile launches and all 24 open four-cell chains with three different ports. For each case the power read fails both the adjacency test and BBP proportionality at every nonzero algebraic time. A separate enclosure establishes failure on the eight reference ticks nπ/4 for n=1,…,8. At other transcendental times an isolated coincidence remains possible. The results exclude either exact property persisting over any interval.

## The observation

Use the resolved reciprocal matrices at unit coupling, zero rotation, zero contact. For an isolated cell launch one tile in chamber B. For the chains use the [three-port geometry](CORE_TEAM.md) with a signed transfer in cell 0, other cells empty. Launch normalization cancels. Relabelling all four symbols as in [the port covariance proof](CHAIN_PHASE.md) carries the 012 chain to all 24 orders, with at most an overall sign on the launch. The same relabellings reduce the 64 single-tile inputs to five classes by equality of the three paired digits.

Observe each cell on its own. Sum both chamber powers at each address (a,b), then group by digit d=(b−a) mod 8 to form the eight-vector g. This measurement uses no origin power. The labels d inherit carries. They differ from the three paired digits of an individual tile.

* [Adjacent-line additivity](NATIVE_LINES.md) requires both mixed differences Dg to vanish.
* With C the [signed digit table](EXPOSURE.md) and b=(0,4,0,0,−2,−1,−1,0) in vertex order, every multiple of b satisfies (22 I−bbᵀ) Cg=0 because bᵀb=22.

For this test the two conditions are separate. Neither condition is reached at the times certified below. Other detectors, time-dependent interventions, nonlinear contacts and coherent mixing of different cells lie outside this calculation.

## Integer moments and algebraic times

The intended rational Hamiltonian has M=36H integral. [adjacency_audit.py](adjacency_audit.py) checks the exported matrices against this scaling and uses the integer matrices for all certificates. For real launch z define vⱼ=Mʲz. At even order n the vector of site-power derivatives at zero, multiplied by 36ⁿ, is

    Σⱼ (−1)^(n/2+j) binom(n,j) vⱼ ⊙ vₙ₋ⱼ .

The odd derivatives vanish. Applying the two linear tests to these vectors gives the first nonzero orders.

| Launch | Observation | Outer differences | BBP perpendicular residual |
|---|---|---:|---:|
| Single tile | 56 inputs with a≠b | 0 | 0 |
| Single tile | 8 inputs with a=b | 0 | 2 |
| Signed chain | Cell 0 | 0 | 0 |
| Signed chain | Cell 1 | 4 | 4 |
| Signed chain | Cell 2 | 10 | 10 |
| Signed chain | Cell 3 | 16 | 16 |

Each test therefore has a component that is a nonzero analytic function. In particular even in the far cell both effects occur already at order 16 in power. The earlier GFD propagation result gives order 8 in the signed base amplitude.

There is a stronger exact-time consequence. Each scalar component of the unnormalized tests is a finite sum of exp(−iλt) with algebraic coefficients and distinct algebraic energy differences λ. This follows by spectral decomposition of the rational symmetric matrix and grouping equal frequencies. By the Lindemann–Weierstrass theorem, exponentials of distinct algebraic numbers are linearly independent over algebraic coefficients. Thus at any nonzero real algebraic t, including every nonzero rational time, a nontrivial component of this form cannot vanish. This argument gives no quantitative separation from zero. It concerns exact mathematical evolution, independent of floating-point step errors.

## A separate certificate at the reference clock ticks

The preceding theorem does not apply to nπ/4. These are the [isolated signed exchange ticks](NATIVE_CLOCK.md). We also use them as a reference grid for chains and for single tiles without a signed clock. They need not be extrema of a general trajectory. The following numbers are minima across the indicated launches and eight samples, rounded for display. The first column measures ‖Dg‖₂, the second measures ‖(I−bbᵀ/22)Cg‖₂, both divided by the sum of g.

| Observation | Outer residual | BBP residual |
|---|---:|---:|
| Isolated tile | 0.008606 | 0.017379 |
| Chain cell 0 | 0.119095 | 0.104637 |
| Chain cell 1 | 0.050074 | 0.021617 |
| Chain cell 2 | 0.028810 | 0.045708 |
| Chain cell 3 | 0.059925 | 0.030786 |

The verification uses exact integers for the exclusion, with floating point only for this display table. The time grid is a control input for this audit. The generated-clock experiment runs separately.

1. Set S=10⁴⁶. The Machin formula π/4=4 atan(1/5)−atan(1/239), truncated after 48 terms in each alternating series and floored at scale S, gives a time error below 2/S.
2. The Hamiltonian row norm and spectral norm are at most 17. Over one reference tick the matrix argument has norm below 14. Use 128 Taylor terms after the constant. The scalar Taylor integral remainder on the imaginary axis bounds the operator error by 14¹²⁹/129! < 10⁻⁶⁹.
3. Each real and imaginary component of each term is floored once with absolute error below 1/S. Across at most 528 complex entries its Euclidean error is below 33/S per term. Propagating a single such error through the later recurrence multiplies the summed error by at most exp(14) < 1.3 × 10⁶. The total error per step from rounding is below 128 × 33 × 1.3 × 10⁶ / S.
4. The computed state norm is checked below 6 at each tick. Hence the time error contributes at most 6 × 17 × 2/S per tick. Unitary propagation simply adds the error bounds over eight ticks, giving state error below 10⁻³⁴. The total absolute power error is below 10⁻³⁰ by Cauchy–Schwarz. The code requires a component of each integer-scaled test larger than 10⁻²⁷ before normalization, well above this bound even after multiplying by the test matrices.

Run `OPENBLAS_NUM_THREADS=1 python -B adjacency_audit.py`. The script checks all 1,280 sampled cell and time combinations as well as the integer derivatives.
