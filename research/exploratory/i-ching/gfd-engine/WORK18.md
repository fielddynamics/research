# Do three snapshots set a clock?

**The contact nonlinearity opens a third independent direction in each three-dimensional read block. At fixed initial energy, contact load and Pascal weight, that same block rank occurs at different exchange times.** This is a timing test in one resolved cell, without a prescribed information-to-time conversion.

## What counts as a snapshot?

The [I Ching density-register theorem](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/DENSITY_REGISTER_AND_THREE_SNAPSHOT_THEOREM.md) uses eight amplitudes at the center of the eight faces in the older 36-coordinate model. Here each is the normalized sum over the four children of its central parent in the 132-coordinate model. In each chamber choose $f=c$ and sum over subchannel $u$ with factor $1/2$. Index these eight values in sign order from $---$ through $+++$ using the origin coupling signs $-T_f$ for A and $+T_f$ for B. This choice defines a read $C$ with $CC^T=I_8$. It does not add a force. The older observability result for the 36-coordinate dynamics is not assumed for this finer cell.

Collect the three free-evolution samples $Cz(t)$ at times 0.15, 0.30 and 0.45 as columns of $Z$. Define $U=(I+i(X+Y+Z_P))/2$ using the three Pauli matrices $X,Y,Z_P$. Averaging the conjugation of $ZZ^\dagger$ by the powers 0, 1 and 2 of $U^{\otimes3}$ removes off-diagonal blocks between its distinct eigenphases. The block sizes are 2, 3 and 3. If the projected snapshot matrices have ranks $r_m$, their normalized density belongs to a stratum of real dimension

$$
d=\sum_m r_m(2m-r_m)-1
$$

with repeated block sizes counted separately. The formula counts the possible density matrices of those ranks at fixed trace. It does not count independent controls on a single trajectory. Empty readouts are flagged with zero in the data because their density cannot be normalized.

## Hold multiplicity and energy fixed

Start with [the alternating 24 words](UNIFICATION.md) in chamber B only, each with amplitude $\chi/2$. For every active word the Yang Hui multiplicity is $7!/(4!2!1!)=105$. The six I Ching lines determine the paired word and the face via XOR. Give both members of each of four ordered contacts $(0,1),(1,2),(2,3),(3,1)$ the same extra phase $\theta$. This mask keeps all opposite records opposite. It also preserves every initial power, all 12 radii at 0.5, total power 6, linear energy 18 and, at fixed contact strength, total energy. The Hamiltonian within the twelve antisymmetric contact columns has compressed value $3I$ in an orthonormal basis.

Use unit contact strength, zero depth penalty and no neighboring cells. Measure the first local maximum of total A power from a positive-to-negative derivative crossing. The resulting time is a candidate event. The fraction arriving at that event matters separately.

| Phase | First A peak | Arriving fraction | Mean central read power / total | Linear dimension | Nonlinear dimension |
|---|---:|---:|---:|---:|---:|
| 0 | 0.787906 | 1.000000 | 0 | empty | empty |
| $\pi/12$ | 0.787784 | 0.989678 | 0.000783 | 19 | 21 |
| $\pi/2$ | 0.764067 | 0.679849 | 0.023540 | 19 | 21 |
| $\pi$ | 0.548356 | 0.377310 | 0.048163 | 19 | 21 |

At zero phase, the signed exchange remains entirely on two copies of $\chi$. The central read vanishes at every time, despite complete exchange. At all twelve nonzero marks $\theta=j\pi/12$ the sampled nonlinear block ranks are $(2,3,3)$. At $\pi/2$, taking the samples one by one gives dimensions 12, 19 and 21. Reusing the first sample and its two transformed copies gives only 12. Fixed multiplicity and full block ranks therefore leave the exchange timing and completeness undetermined. A faster incomplete peak does not establish faster closure.

## Why the linear test is limited to two directions

Let $W$ be the twelve unnormalized opposite-pair columns in B and $J$ reverse the eight sign addresses. Put $P=(2C)(2H)W$. The exact integer calculation checks

$$
(2C)(2H)^j W\ \in\ \operatorname{span}\{P,JP\},
\qquad 0\le j<132 .
$$

The factors of two clear the denominators. The two templates have disjoint supports and each has rank three. Cayley–Hamilton extends this identity to every power. Therefore at any fixed launch $Wa$, all linear snapshots lie in the span of **two vectors** $Pa$ and $JPa$. No number of samples on this trajectory can fill a three-dimensional block. This bound applies to every opposite-pair input in B for the isolated linear cell. In contrast, nonlinear contact shifts let this read attain full block rank in the tested examples.

Run **OPENBLAS_NUM_THREADS=1 python -B work18.py**. The script checks the integer span identity and initial invariants, integrates the full field with event detection, compares the unmarked tick against energy quadrature and cross-checks the read ranks against JavaScript at four marks with and without contact interaction. The smallest singular value among the three blocks, divided by the total snapshot norm, exceeds $5\times10^{-6}$ in every nonzero nonlinear case scanned. The fixed observation times and phase masks are experimental choices. These three passive samples of one state history do not demonstrate arbitrary independent snapshot preparation, a settlement cost, or a physical lapse.
