# 12 — Eightfold flywheel: full-state stability and branch selection

*Task I · Continuation of [Chapter 10](10-eightfold-collective-flywheel.md) · November 2026*

**Question.** The existing collective state has a nonlinear self-consistency law, a three-amplitude temporal read, and a core-dependent recruitment response. Does its stationary branch survive perturbations outside the three-amplitude ansatz? Can distinct flywheels have the same total norm? We investigate these questions without changing the inherited Stage VII energy.

![Eightfold geometry](figures/12-eightfold-collective-flywheel.svg)

## 1. Source reconstruction

The upstream [Stage VII core model](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/core_model.py), blob `41ab7304e6ae46f1e621d8867b001e096e0a6719`, was reopened. The inherited local `stage_vii.py` retains its 33 coordinates, 104 bonds, cross-chamber matrix V, static H0, and constitutive gain. Stage IX H36 is a different Hamiltonian; no stability result is transferred to it. See the original [sustained flywheel](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md) and [collective engine](https://github.com/fielddynamics/research/tree/main/research/vortex-induced-triforce-refinement/collective-engine).

For $\chi=\psi^\dagger V\psi/2$, $\chi_*=59/308$, the model is

$$i\dot\psi=(H_0+g(\chi)V)\psi,\qquad g(\chi)=\frac{2\chi}{\chi_*+|\chi|}.$$

Its energy $E=\psi^\dagger H_0\psi+4[|\chi|-\chi_*\log(1+|\chi|/\chi_*)]$ has complex gradient $(H_0+gV)\psi$. Total norm and this energy are conserved. These are dimensionless mathematical quantities, not rest mass or physical charge.

## 2. Full real linearization [exact]

At a stationary state $p$ with frequency $\omega$, use the rotating frame $\psi=e^{-i\omega t}(p+\delta p)$. Set $L=H_0+gV-\omega I$, $w=Vp$, $d=(\operatorname{Re}w,\operatorname{Im}w)^T$. Since $\delta\chi=\operatorname{Re}(w^\dagger\delta p)$, the **full** real perturbation equation is

$$\frac{d}{dt}\begin{pmatrix}\operatorname{Re}\delta p\\\operatorname{Im}\delta p\end{pmatrix}=J\left[\operatorname{diag}(L,L)+g'(\chi)dd^T\right]\begin{pmatrix}\operatorname{Re}\delta p\\\operatorname{Im}\delta p\end{pmatrix},\qquad J=\begin{pmatrix}0&I_{33}\\-I_{33}&0\end{pmatrix}.$$

The correction has rank one, including for a complex circular flywheel. The bracket is real symmetric. The 66-real-coordinate matrix is Hamiltonian ($A^TJ+JA=0$); finite differences of the **original nonlinear RHS** verify every directional derivative tested. Freezing the gain would discard precisely the perturbation responsible for the instability below.

## 3. Why the three-amplitude calculation can be complete here [exact, within model]

The inherited collective phase geometry embeds three amplitude coordinates for each of the three Cartesian orientation components. Whiten the metric $G$ by $R^TR=G$. The resulting real isometry $B$ has nine columns. Both operators separately obey

$$H_0B=B(I_3\otimes \widehat A),\quad VB=B(I_3\otimes\widehat C),\quad \widehat A=R(M-C)R^{-1},\quad\widehat C=RCR^{-1}.$$

The tests verify both intertwining equations. Hence the nine-dimensional complex space and its orthogonal complement are invariant even before fixing g. The collective operators are identity on the orientation factor. A unitary change of orientation basis maps any normalized complex z to a real coordinate direction without changing H0 or V. The linearization at the collective stationary state therefore splits into:

- one active six-real-coordinate block (three complex amplitudes);
- twelve real orientation-transverse collective coordinates;
- forty-eight real complementary coordinates.

The last sixty directions have skew-adjoint free evolution in the rotating frame, because the rank-one feedback vector lies entirely in the active block. They contribute imaginary or zero eigenvalues. Thus the active block controls exponential linear growth **for this specific isolated collective branch**, not for arbitrary states or local nonlinearities. Neither this U(3) degeneracy nor phase invariance establishes physical spatial isotropy or a preferred TIME face. The independent full-matrix spectra for real, elliptical and circular orientations agree.

## 4. Exact turning-point criterion

Let $y(g)$ be the normalized top eigenvector of $\widehat A+g\widehat C$ with simple top eigenvalue $\omega(g)$. Define $h(g)=y^T\widehat C y/2>0$. The physical branch norm in this model is

$$N(g)=\frac{\chi_*g}{(2-g)h(g)},\quad 0<g<2.$$

Differentiation of the normalized eigenvalue equation gives the Hellmann–Feynman and second-order identities

$$\omega'=2h,\qquad h'=\sum_{j\ne0}\frac{|y_j^T\widehat C y|^2}{\omega-\omega_j}.$$

Let $Q$ span the orthogonal complement of y in amplitude space, $L_\perp=Q^T(\widehat A+g\widehat C-\omega I)Q<0$ and $b=Q^T\widehat C y$. Then $h'=b^T(-L_\perp)^{-1}b$. The norm-preserving linearization has real stiffness $L_\perp+Ng'(\chi)bb^T$, imaginary stiffness $L_\perp$. Its nonzero squared growth rates are eigenvalues of $-L_\perp(L_\perp+Ng'bb^T)$, similar to a symmetric matrix. The rank-one update changes inertia when

$$\boxed{\mathcal R=Ng'(\chi)h'=1.}$$

Since $\chi(g)=\chi_*g/(2-g)$ and $g'=1/\chi'(g)$,

$$\boxed{N'=\frac{\chi'}{h}(1-\mathcal R).}$$

For this simple top branch with h positive, a negative slope is exactly equivalent to a positive squared growth rate; a positive slope means no exponential linear growth. At equality there is an additional zero mode; no conclusion about higher-order stability follows. Phase and orientation neutral modes remain, and the full Hessian need not be definite. This is a derived criterion, not an assumed stability rule.

## 5. Numerical continuation and direct nonlinear witness

![Norm fold and growth spectrum](figures/full-stage-vii-stability.svg)

The scan in [full-stage-vii-stability.csv](results/full-stage-vii-stability.csv) samples 136 gains from 0.6 to 1.95. A bracketed zero yields $g_f=0.826827387521$, $N_f=0.958434794300$, $\omega_f=1.042455582312$. The criterion agrees with the full 66-dimensional eigenvalue calculation at the sampled points. No claim is made about uniqueness of turning points outside this range.

At norm one there are at least two distinct stationary configurations:

| Gain | Frequency | Max exponential growth rate |
|---:|---:|---:|
| 0.681551822416 | 1.007624164085 | 6.057417871 |
| 1 (original witness) | 1.100000000000 | no detected positive rate (neutral numerical scale) |

Both satisfy the full original nonlinear stationary equation. At g=0.8 a perturbation along the growing full Jacobian eigenvector was integrated using the original nonlinear equation in its rotating frame. Refining the perturbation from 1e-5 to 1e-7 converges to the predicted exponential amplitude. An initial numerical assertion at 1e-6 missed its threshold (relative error 2.19e-5 versus 2e-5); the additional refinement, not a relaxed threshold, resolved it.

The previous recruitment-isotropy crossing at g=1.346462889394 has $N\approx1.340901454$ and $\mathcal R\approx0.444$. It lies on the no-exponential-growth side of this isolated branch. Thus core loading can change the launch anisotropy without crossing this isolated-cell spectral instability. That observation does not prove a stable coupled lattice or a physical charge state.

## 6. GFD intersection and next investigations

- The same four-face metric that determines the orientation read gives the invariant subspace and removes sixty perturbation coordinates from the exponential-growth problem.
- The turning point gives a concrete possible selection mechanism among mathematical stationary solutions with equal norm; it does not supply dissipation, capture, a physical clock, or a universal occupancy threshold.
- The branch susceptibility h' measures change in the existing cross-chamber interaction, rather than a new independent core oscillator. The next task uses this branch as the starting point for a conservative spatial continuation, not as a fixed source.
- A next stability task should investigate nonlinear orbital stability modulo phase/orientation, then stability of the entire spatial configuration (including symmetry-breaking perturbations), rather than infer it from imaginary linear eigenvalues.

## 7. Reproduction

See `continuation.py`, `test_continuation.py` (first eight tests plus the shared port dictionary), `generate_continuation.py`, [recorded summary](results/continuation-summary.json) and [continuation audit](CONTINUATION_VERIFICATION.md). The tests separately verify the operator embedding, exact Jacobian by finite differences, derivative formulas, growth criterion, orientation independence, equal-norm states, and nonlinear time-domain growth. All earlier 30 tests were rerun as part of the combined verification.
