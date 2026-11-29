# 14 — Eightfold flywheel: energy landscape, orientation invariants and fold scaling

*Task A · continuation of [Chapter 12](12-eightfold-flywheel-stability-and-branch-selection.md).* All quantities are dimensionless. The inherited Stage VII energy, metric, bond dictionary and gain are unchanged. Results concern a specified finite Hamiltonian, not physical matter selection.

## 1. Exact collective equation without a rank-one restriction

Use the whitened amplitude matrices $\widehat A=R(M-C)R^{-1}$ and $\widehat C=RCR^{-1}$ from Chapter 12. Stack the three collective embeddings for Cartesian orientation vectors into the real isometry $B\in\mathbb R^{33\times9}$. For a general matrix $X\in\mathbb C^{3\times3}$, use $p=B\operatorname{vec}_F(X)$ (column-major order). The two inherited intertwining equations give

$$i\dot X=(\widehat A+g(\chi)\widehat C)X,\qquad \chi=\tfrac12\operatorname{tr}(X^\dagger\widehat C X).$$

The coefficient is Hermitian at every instant. Thus $\dot X^\dagger X+X^\dagger\dot X=0$, independently of the functional form of the real gain. The full orientation Gram matrix $X^\dagger X$ is conserved, as are rank, singular values, and norm. The isolated rank-one preparation $X=az^T$ retains its orientation ray; an initially rank-three preparation cannot become rank one under this law. This is an exact invariant of the collective subspace, not of arbitrary states of the entire network. The common left unitary evolution can reorganize amplitude loading, but cannot select an orientation from an arbitrary initial collective ray. The actual native embedding, a generic complex rank-three trajectory, Gram and energy conservation were tested independently.

### GFD intersection

The geometry of the three contrasts and four coupled faces is sufficient to organize the collective orientation algebra; it does not yet fix physical orientation or time. The conserved orientation record could be carried separately from a changing internal winding/core record. An intercell coupling may break this enlarged U(3) symmetry. It is not a physical spatial rotation group. No extra internal reservoir is required by this calculation.

## 2. A one-dimensional energy landscape derived from the native action

Let $y(g)$ be the normalized simple top eigenvector of $\widehat A+g\widehat C$, with $\omega'=2h$, $h=y^\dagger\widehat C y/2>0$. At any fixed norm N insert $\sqrt N y(g)$ into the inherited energy, whether or not this trial point is self-consistent. Write $G(x)=2x/(\chi_*+|x|)$ to distinguish the gain function from the gain parameter g. Then

$$E_N(g)=N(\omega-2gh)+4[Nh-\chi_*\log(1+Nh/\chi_*)],$$
$$E_N'=2Nh'[G(Nh)-g].$$

This follows by cancellation of $N\omega'$ with $2Nh$ and differentiation of the nonlinear term. For the simple upper eigenbranch with $h'>0$, stationarity along this curve is equivalent to gain self-consistency. At a root,

$$E_N''=2Nh'(NG'(Nh)h'-1).$$

At N=1 the lower and upper configurations have energy 0.949454878428 and 0.952004108402, respectively. Their difference 0.002549229974 is an energy separation along the eigenvector family; it is not a proven global activation barrier in the 33-coordinate space. Because the evolution is Hamiltonian, it is not a dissipative attraction mechanism.

![Energy landscape and scaling](figures/flywheel-energy-landscape.svg)

## 3. Constrained stability: a positive result and a counterexample

On the rank-one collective branch, choose an orthonormal basis perpendicular to y. The two tangent stiffnesses are $L_\perp<0$ and $K=L_\perp+NG'(\chi)bb^T$. For $\mathcal R<1$ the rank-one criterion proves K negative definite. Hence the stationary ray is a strict local maximum of energy on its fixed-norm amplitude sphere modulo global phase. Conservation of norm and energy proves orbital stability within that rank-one collective sector. On the general nine-complex-coordinate collective space, the orientation-transverse amplitudes have negative stiffness except along the top eigenspace. Those neutral directions are tangent to the fixed-norm U(3) orbit; the same constrained Hessian argument gives a strict local maximum transverse to that orbit. This establishes local orbital stability modulo that orbit in the invariant collective sector, not asymptotic attraction.

The full native state has other eigenvectors above the chosen collective frequency. At g=1 there are complementary eigenvalues 1.5 > 1.1. Mixing a normalized complementary eigenvector into the original state at fixed norm raises the energy, whereas a collective tangent lowers it. The full state is a saddle of the constrained energy. This explicit counterexample is checked against the original nonlinear energy, so the local maximum argument cannot prove full-cell orbital stability. Chapter 12's absence of detected exponential growth on the upper branch is not contradicted by this saddle.

## 4. Fold asymptotics: three independent exponents

Write $g_f$ for the observed simple fold, $N_f=N(g_f)$, $\delta=N-N_f>0$, $a=\sqrt{2/N''(g_f)}$. Taylor expansion gives

$$g_\pm=g_f\pm a\sqrt\delta+O(\delta).$$

With $F=2N_f h'_f G'(N_fh_f)h_f$, the energy derivative expands locally as

$$E_N'(g)=F[\delta-\tfrac12N_f''(g-g_f)^2]+O(\delta|g-g_f|+|g-g_f|^3+\delta^2).$$

Integrate between the two stationary roots to obtain

$$E_N(g_+)-E_N(g_-)=\tfrac43 Fa\delta^{3/2}+o(\delta^{3/2}).$$

The nonzero squared growth rates are eigenvalues of the symmetric matrix $D K D$, $D=(-L_\perp)^{1/2}$. If the soft eigenvalue crosses simply with derivative $-s<0$ at the fold, the unstable lower branch has

$$\sigma_-\sim\sqrt{sa}\,\delta^{1/4}.$$

This quarter-power follows because the gain splits as a square root and the eigenvalue is itself a squared growth rate. The upper branch has a correspondingly vanishing small oscillation frequency in the same active block. No physical clock calibration is implied.

| Quantity | Calculated value |
|---|---:|
| g_f | 0.826827387522 |
| N_f | 0.958434794300 |
| N''(g_f) | 3.16082329335 |
| a | 0.795453668817 |
| energy difference coefficient | 0.298796346395 |
| s | 158.433947452 |
| rate coefficient | 11.2261687483 |

The second derivative and soft slope are numerical central differences of the inherited small matrix, not closed-form constants. The three predictions are checked against direct branch roots, native energy and symmetric growth eigenvalues under refinement. At δ=1e-6 the relative errors in the limiting coefficients are below 0.6%. The 17 recorded points in [fold-scaling.csv](results/fold-scaling.csv) include larger deviations from the asymptotic regime. The fold is verified in the prior bracket; global uniqueness is not established.

## 5. What this adds to GFD

There is now a mathematical distinction between orientation conservation, inventory conservation, self-consistent gain and branch stability. Near the fold, tiny changes in inventory can cause comparatively large changes in the gain and the slow internal perturbation frequency. The result motivates studying how exterior coupling changes the fold and breaks orientation symmetry, rather than identifying the fold with a particle threshold. The next spatial task examines the distinction between fixed gain and fixed inventory explicitly.

## Reproduction

`next_algebra.py` implements the new identities; `test_next_algebra.py` checks the native embedding, derivatives, constrained saddle counterexample and fold asymptotics. `generate_next.py` generates the plot and data. See [verification](NEXT_VERIFICATION.md).
