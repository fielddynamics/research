# Can the contact shift have an inverse-distance tail?

**Any finite-power, finite-energy solution with fixed positive contact coupling rules out an asymptotic isotropic $1/r$ tail in the local differential phase rate.** This conclusion survives averaging over time and phase. A field obtained by spatial integration or inversion of a collective operator would require its own test.

## A size-independent bound

Consider any open diamond subgraph or the infinite lattice in the regime of conserved finite power $Q$ and energy $E$. Each cell has the native 132 amplitudes and at most four fixed port couplings. Thus $H$ has a common operator norm bound $M$ from the maximum absolute row sum. Write $r_p=\|z_p\|/\sqrt2$ on a contact pair $p$, with each coordinate belonging to at most one such pair. For $g>0$ the [engine energy](MODEL.md) gives

$$
W_{\mathrm{ex}}(r_p)\le \frac{E+MQ}{4g},\qquad
W_{\mathrm{ex}}(r)=-\log(1-r)-r-r^2/2.
$$

The barrier increases to infinity, so $r_p\le b<1$ uniformly in position and time. For the contact force $N_p=g f(r_p) z_p$ with $f(r)=r/(1-r)$ its real derivative on one pair has maximum eigenvalue

$$
g(f+r f')=g\frac{r(2-r)}{(1-r)^2}\le K r,\qquad K=\frac{g(2-b)}{(1-b)^2}.
$$

At zero radius the derivative vanishes. For any unit probe $v_x$ supported within one cell, the [local read](POTENTIAL.md) $U_x=\operatorname{Re}(v_x^\dagger DN(z)v_x)$ therefore satisfies

$$
0\le U_x\le K\sqrt{Q_x/2},\qquad
\sum_x U_x^2\le K^2 Q/2.
$$

Here $Q_x$ is the cell power. The same inequality holds for averages by convexity and for their pointwise limits by Fatou's lemma. It holds uniformly on growing graphs for a common initially localized launch. At $g=0$ the read is identically zero.

The diamond lattice has order $R^3$ sites in an annulus $R\le |x|<2R$. A tail bounded below by $c/|x|$ on a positive fraction of those sites would contribute at least order $R$ to this sum of squares. Even an annular average proportional to $1/R$ would violate the bound by Cauchy–Schwarz. This excludes a nonzero asymptotic monopole of that form for the local read. It allows finite radial intervals, sparse rays, extended backgrounds with divergent total power, and distinct nonlocal observables.

## Nested graph experiment

The script **lattice_scale.py** builds breadth-first balls using alternating tetrahedral steps. It connects every pair of physical neighbors, including loop-closing edges. Graph depth counts bonds from the central launch. Euclidean distance uses the original tetrahedral coordinates, with one bond of length $\sqrt3$. The depth-two site ordering, matrix and contact indices agree exactly with the existing 17-cell verifier. Larger graphs embed those cells unchanged and add the omitted neighbors.

The initial field is $\chi/2$ in central B at $g=1$, with power 6 and zero depth penalty. Each cell uses the normalized restriction of the lowest periodic mode on its own sublattice. The observable is the phase-averaged instantaneous rate, evaluated on the actual evolved source. No force or external potential is added.

| Graph depth | Cells | Fraction of power in outermost layer at time 2 | Rate at squared radius 8, time 2 |
|---:|---:|---:|---:|
| 2 | 17 | 0.00310 | 0.00165489 |
| 3 | 41 | 0.0000127 | 0.00164526 |
| 4 | 83 | 2.10 × 10⁻⁸ | 0.00164526 |
| 5 | 147 | 8.47 × 10⁻¹² | 0.00164526 |
| 6 | 239 | 6.93 × 10⁻¹⁶ | 0.00164526 |
| 7 | 363 | 1.81 × 10⁻²⁰ | 0.00164526 |

The 17-cell rate on its outer shell is about 0.59% above the largest graph at time 2. Moving from 239 to 363 cells changed the rate by less than one part per million at every site with squared radius up to 24 at both sample times. A separate tolerance refinement on 147 cells passed the same threshold. Outer-layer power fractions are indicators of propagation, with convergence assessed on the inner sites directly.

| Squared radius | Sites | Mean rate at time 1 | Mean rate at time 2 |
|---:|---:|---:|---:|
| 0 | 1 | 0.218051 | 0.192905 |
| 3 | 4 | 0.0220133 | 0.0276660 |
| 8 | 12 | 0.000279552 | 0.00164526 |
| 11 | 12 | 4.24036 × 10⁻⁶ | 0.000116187 |
| 16 | 6 | 2.14598 × 10⁻⁸ | 7.94713 × 10⁻⁶ |
| 19 | 12 | 5.03861 × 10⁻⁸ | 1.06877 × 10⁻⁵ |
| 24 | 24 | 6.18300 × 10⁻¹⁰ | 2.04307 × 10⁻⁷ |

At time 2 the first three noncentral values of distance times rate are 0.04792, 0.004654 and 0.0003853. Allowing an arbitrary constant offset in a proposed inverse-distance law would still require equal slopes against reciprocal radius. The measured successive slopes are 0.11627 and 0.02938. At squared radius 24 the largest and smallest rates differ by a factor of 1.36 at time 2 and 6.60 at time 1. The launch has tetrahedral symmetry, which allows these angular differences.

These samples capture transients. The exclusion of an asymptotic inverse-distance law relies on the power bound above. Reproduce the checks with **OPENBLAS_NUM_THREADS=1 python -B lattice_scale.py**.
