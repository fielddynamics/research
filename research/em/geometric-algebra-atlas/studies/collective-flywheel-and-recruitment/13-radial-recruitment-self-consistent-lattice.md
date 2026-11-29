# 13 — Radial recruitment: self-consistent nonlinear lattice and boundary elimination

*Task II · Continuation of [Chapter 11](11-radial-vortex-recruitment.md) and [Task I](12-eightfold-flywheel-stability-and-branch-selection.md) · November 2026*

**Question.** Can a localized flywheel and its neighbours solve one stationary equation, rather than treating a prescribed flywheel as a source? Can we derive the propagation operator of the unloaded surrounding field? The original GFD repository has not yet selected a nonlinear intercell action. This chapter explicitly introduces and tests one conservative candidate; it does not claim that the physical field must select it.

![Radial recruitment geometry](figures/13-radial-vortex-recruitment.svg)

## 1. Define one consistent candidate, do not merge incompatible models

Use the original Stage VII 33-coordinate H0,V in **every cell**, with its original gain law. The native Stage IX Flower matrices specify the candidate intercell interaction, but not its onsite Hamiltonian. Map the apex-indexed port i to the three ring coordinates $X^\pm_{ij}$ (j distinct from i) and base $y_i^\pm$. The map is an isometry of the 32 tile coordinates and scalar Origin. Replacing the Stage VII bond weights by -1 reproduces every entry of the 33-coordinate part of Stage IX, independently verified by triangle-incidence reconstruction. This catches a subtle indexing trap: the apex ring is not the original-face group with opposite-chamber base.

With $E$ the inherited reciprocal intercell hopping, choose the real energy

$$\mathcal H(\Psi)=\sum_v E_{VII}(\psi_v)+\eta\Psi^\dagger E\Psi,$$

where $\eta$ controls the interface coupling, from zero to one. The nonlinear action and its use across the entire lattice are **new model premises**, no new local gain or fitted coefficient is introduced. Its equation is

$$i\dot\psi_v=(H_0+g(\chi_v)V)\psi_v+\eta\sum_w E_{vw}\psi_w,\quad\chi_v=\psi_v^\dagger V\psi_v/2.$$

Norm and total energy are conserved; local energy need not be constant. The tests independently differentiate the energy and check the instantaneous norm and energy derivatives. There is no imposed external drive, absorber, or imposed neighbour amplitude. In the present continuation the root gain is fixed, not the total norm. The comparison of interfaces is therefore at equal root χ, not equal total mass or energy.

## 2. Stationary self-consistency and boundary operator

A stationary field is $\Psi(t)=e^{-i\omega t}p$ with

$$[H_0^{\oplus}+\operatorname{diag}_v(g_v V)+\eta E]p=\omega p,\qquad g_v=g(p_v^\dagger Vp_v/2).$$

We fix root gain at the previous isolated anisotropy crossing $g_*=1.346462889394$. For a candidate gain vector, solve the Hermitian eigenproblem in the C3 character of the body-diagonal circular seed, tracking the eigenvector by overlap. Scale its total amplitude so the root χ equals $\chi_*g_* /(2-g_*)$. Update **every** other gain from its own cell state. Under-relax the update until the fixed-point residual is small. The symmetry reduction is a computational branch selection, not a requirement imposed on nature. Verify the final eigen-equation in the full unprojected state and the gain equations separately.

For independent verification partition the converged frozen operator into root A, exterior D and coupling C. The exact block equations (at frequencies outside the spectrum of D) are

$$p_{ext}=(\omega I-D)^{-1}Cp_0,$$
$$\boxed{[A+C^T(\omega I-D)^{-1}C]p_0=\omega p_0.}$$

This is an exact Schur elimination of the **self-consistent solution's** operator; it is not by itself a linear solution of the nonlinear problem. The exterior D depends on the same stationary p. This directly intersects the boundary accounting language of [Proof 26](https://github.com/fielddynamics/research/tree/main/proofs/recursive-field-closure-response). The self-energy's derivative at fixed D is $-C^T(\omega I-D)^{-2}C$, whose negative quadratic form is the exterior norm for given root state. Differentiating along the nonlinear branch also differentiates D. The boundary response therefore accounts for external occupation without assuming the same relationship for changing gains or physical mass.

## 3. Exact unloaded background band edge

For $g=0$ the isolated Stage VII cell consists of eight uncoupled lateral triangles with bases, and a shared scalar Origin. Separate each lateral triple into its two zero-sum differences and normalized common coordinate. The difference coordinates have eigenvalue 1, and do not couple to the scalar Origin. Each remaining ring has the exact two-coordinate block

$$L_r=\begin{pmatrix}-2&-2\sqrt3\\-2\sqrt3&-99/10\end{pmatrix},\qquad c=(0,-1)^T.$$

The full Flower interaction on the difference sector is $-2/9$ and on the common/base sector is

$$W_s=\frac19\begin{pmatrix}4&\sqrt3\\\sqrt3&6\end{pmatrix}>0.$$

The filtered interaction annihilates the difference sector and is $W_f=hh^T/54$ with $h=(\sqrt3,6)^T$ on the common/base sector. The connected active difference coordinates are isolated dimers with eigenvalues $1\pm2\eta/9$ (full) or 1 (filtered). There are also inactive difference coordinates at 1. These are mathematical modes of the unloaded model, not particles.

For each edge the inequality $2|x^\dagger Wy|\le x^\dagger|W|x+y^\dagger|W|y$ bounds the hopping quadratic form. The four active ports are disjoint. The unloaded upper spectral edge is therefore bounded by

$$\Lambda(\eta)=\lambda_{max}\left(H_0+\eta\sum_{i=1}^4P_i|W|P_i^T\right).$$

This bound is **attained at zero Bloch momentum**: H0 preserves both the difference and common/base/Origin sectors; W has uniform sign in each sector. Exchange the two chambers to identify the two sublattices, choose the relative sign that makes the edge form positive, and put the local maximizing eigenvector in both sublattices. The maximizing sector is one of the two invariant sectors, so the inequality is saturated. The full H66 Bloch spectra confirm the bound and equality, including random momenta. At η=1 the exact upper edges (numerically evaluated from the small Hermitian matrix) are 1.135251520047 (filtered) and 11/9 (full). The latter equals the difference-dimer edge. This is a genuine background spectral criterion, not a fit to the solution frequency.

## 4. Exact scalar spatial equation in the unloaded exterior

This is a further connection to the earlier four-port structure factor. Eliminate the ring/base coordinates **before** approximating the continuum. Set $Z=\omega I_2-L_r$ and

$$\delta=c^TZ^{-1}c,\qquad p_\pm=c^T(Z\pm\eta W_s)^{-1}c,$$
$$a=(p_++p_-)/2,\quad b=(p_+-p_-)/2,\quad d=\omega-4\delta-4a.$$

For the filtered case substitute Wf for Ws. Four inactive rings contribute $4\delta$ to the Origin self-response; each active dimer contributes a to the same Origin and b to the adjacent Origin. Therefore the exact unloaded spatial equation, off internal poles, is

$$\boxed{d(\omega)O_v=b(\omega)\sum_{w\sim v}O_w.}$$

On the two-sublattice Bloch cell, the reduced determinant is

$$d^2-16b^2\tau(k),\qquad \tau(k)=\left|\tfrac14\sum_i e^{ik\cdot s_i}\right|^2.$$

The tests independently eliminate 64 internal coordinates from the complete H66 Bloch operator and compare the resulting two-by-two matrix, at multiple frequencies, momenta and both interfaces. The earlier structure factor reappears, now through a different onsite model. This is not Maxwell's equation.

### An exact filtered transmission zero

The filtered matrix is rank one. The scalar-to-filtered-port overlap has a cancellation:

$$h^TZ^{-1}c=-\frac{6(\omega+1)}{\det Z}.$$

Define $D_\pm=\det(Z\pm\eta W)$ with W in the appropriate two-coordinate representation. Direct symbolic calculation yields

$$\boxed{b_f=-\frac{2\eta(\omega+1)^2}{3D_+D_-}}$$

and

$$\boxed{b_s=-\frac{2\eta[81(\omega+1)^2+567-14\eta^2]}{243D_+D_-}.}$$

For $0<\eta\le1$ the filtered transfer has a double zero at -1 (the denominators are nonzero there); the full transfer has no real numerator zero. This is a distinct calculation from the earlier H36 cross-face zero, but the same frequency appears. The filtered zero arises from destructive cancellation in the ring/base port projection; its recurrence across two different inherited models warrants further investigation. It is not a physical frequency until a clock and calibration are derived.

For frequencies with $|4b/d|<1$, the unloaded scalar inverse has an absolutely convergent walk expansion $d^{-1}\sum_{n\ge0}(b/d)^n A_{diamond}^n$. Its amplitude from a compact source to a cell at distance l is bounded by $|d|^{-1}|4b/d|^l/(1-|4b/d|)$ times the source's norm (operator-norm bound on the tail beyond distance l). This describes the exactly unloaded linear problem; it is not a uniform exponential bound on the nonlinear continuation. At the two final stationary frequencies the ratios are about 0.11372 (filtered) and 0.19422 (full), consistent with different tail recruitment strengths. Nonzero neighbour gains are explicitly retained in the stationary calculations below.

## 5. Weak-coupling algebra: independently predict the first exterior response

Let u be the isolated normalized root eigenvector (selected character), with ω0 its frequency. Define $R_0=(\omega_0 I-H_0)^{-1}$ and $a_i=-P_{i+4}WP_i^Tu$. For a smooth localized branch at fixed root gain, first-order perturbation gives $p_{ext,i}/\sqrt{N_0}=\eta R_0a_i+O(\eta^2)$. Exterior gain is quadratic in the small field. The bipartite sign transformation maps η to -η and preserves gain and norm. On a smooth simple branch the frequency and exterior fraction are even in η, so

$$\omega=\omega_0+\eta^2\sum_i a_i^\dagger R_0a_i+O(\eta^4),$$
$$N_{ext}/N=\eta^2\sum_i\|R_0a_i\|^2+O(\eta^4).$$

Both coefficients were computed from the isolated-cell inverse, independently of the nonlinear lattice solver:

| Interface | Frequency-shift coefficient | Exterior-fraction coefficient |
|---|---:|---:|
| Filtered | 0.001408500804 | 0.003162215310 |
| Full | 0.089124359562 | 0.329917939783 |

Finite-coupling calculations at η=0.02 and 0.01 converge to both coefficients. The large full-interface effect is compatible with access to the lateral difference sector near ω=1. The filtered kernel removes that sector. This explains why the two recruitment mechanisms differ already at small coupling; no physical gain calibration is fitted.

## 6. Nonlinear continuation to full coupling [numerical]

![Stationary continuation](figures/stationary-network-branch.svg)

Run the branch at η=0.1,0.2,…,1 on a 41-cell open ball and enlarge the η=1 solution to 83 and 147 cells. Every cell has its local gain determined self-consistently. The chosen fixed root χ is identical between interfaces; total norm changes. Direct isolated-seed solves at full coupling initially failed for the full interface (lost branch overlap/positive root susceptibility). Tracking the solution in small coupling increments resolved the failure. The iterative eigensolver also encountered a nonconverged auxiliary Ritz vector; it was changed to request three nearby vectors with a larger Krylov subspace, and full residual checks were retained. Failure is not evidence of nonexistence.

| Quantity at η=1, 147 cells | Filtered | Full |
|---|---:|---:|
| Frequency | 1.269706181009 | 1.327041974708 |
| Total norm | 1.340313278077 | 1.516622827950 |
| Exterior norm fraction | 0.003164404041 | 0.119772592034 |
| Unloaded upper spectral edge | 1.135251520047 | 1.222222222222 |
| Full finite residual / norm | 4.6e-15 | 9.9e-13 |
| Exterior Schur residual / norm | 4.8e-15 | 1.1e-12 |
| Maximum absolute exterior gain | 0.000214472 | 0.000320989 |

The stationary frequency stays above the unloaded upper edge along the sampled branches. This supplies a spectral mechanism for localization in the candidate model. A difference in exterior norm fraction is not a difference in physical charge or a proof of radial Coulomb scaling. The outer state is strongly concentrated in the first shell.

## 7. Check the exterior rather than just the finite solver

![Tail convergence](figures/stationary-tail-convergence.svg)

Pad each converged finite state with a complete additional shell of zero amplitudes. Because every interaction is nearest-neighbour, the padded residual equals the residual of the zero-extended state on the infinite graph, with no untested nonzero terms beyond the padding. It is not a proof of a nearby exact infinite-lattice solution, but is stronger than testing only the equations inside the finite boundary.

| Solved radius / cells | Filtered exterior residual | Full exterior residual |
|---|---:|---:|
| 3 / 41 | 1.0131e-5 | 2.5188e-5 |
| 4 / 83 | 5.4755e-7 | 2.3419e-6 |
| 5 / 147 | 2.6899e-8 | 1.9772e-7 |

Full nonlinear Jacobian spectra on **five-cell** patches at η=0.1,0.5,1 show no detected positive real eigenvalue above 5e-8 (the neutral numerical scale). The entire 147-cell state's dynamical stability has not been established. The stored complex state arrays permit independent eigen-equation checks. No physical mass, electrical monopole, physical time or numerical physical constants were inferred.

## 8. What to investigate next

1. Full spatial stability beyond five cells, in every symmetry sector, using a sparse Hamiltonian eigensolver; locate possible long-wavelength instabilities.
2. Continue at fixed total norm as well as fixed root gain and examine multiple stationary states and turning points. The two interface branches currently have unequal total norm.
3. Derive a genuine conserved signed electric source and distinguish its spatial response from the coherent scalar Green response above. The present compact envelope is not a Coulomb field.
4. Investigate the -1 cancellation across other inherited weights and the native paired-face H36 transfer, then connect to a measured clock if one emerges.
5. A rigorous infinite-lattice continuation would require a quantitative inverse/Jacobian bound modulo neutral symmetries. The observed residual convergence alone does not supply it.

## 9. Reproduction

`continuation.py` implements the explicit candidate, `test_continuation.py` checks full-state derivatives, background spectrum, scalar decimation, symbolic transmission factors, weak-coupling predictions, gain self-consistency, Schur elimination and padding. `generate_continuation.py` writes [branch data](results/nonlinear-network-continuation.csv), [shell populations](results/nonlinear-shell-norms.csv), [small-patch stability](results/network-small-patch-stability.csv), saved state arrays and plots. The preceding chapter and earlier studies remain unchanged. See [audit](CONTINUATION_VERIFICATION.md).
