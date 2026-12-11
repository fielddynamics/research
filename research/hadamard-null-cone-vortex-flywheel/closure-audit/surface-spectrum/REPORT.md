# Does a Flower surface supply the quadratic boundary band?

**Result.** A simple cut or compensated boundary of the native Flower lattice gives no localized state at the bottom of the scalar band. The critical circulating model does give compact boundary modes with a nonzero polar read, but they are exactly flat in static stiffness. I solved the positive spectrum near zero by eliminating the in-plane bonds. It has no localized low-energy branch for the chosen termination. Adding a specific boundary gradient cost lifts a polar-bright flat mode to a positive quadratic surface branch. That term is an effective model choice and is not part of the native Flower interaction.

## 1. Termination and native scalar spectrum

I use the actual Stage IX 36-coordinate cell and both published Flower kernels. Take a primitive plane, periodic along the first two primitive translations and cut along the third. The normal bond is the one with third-translation offset. The unmodified cut deletes that bond and keeps the on-site operator. The compensated cut additionally subtracts the deleted bond's on-site contribution. The latter preserves the original scalar reference at zero in-plane wavevector. This is a model boundary, with no assumption equating it to a galactic drain.

An exact lower bound is available for both kernels. Fold the two sublattices by inversion and write a bond block as \(-K_b\) with \(K_b=F_b W F_b^\mathsf T\). Use the positive operator \(|K_b|\) at each end of the bond. Its contribution, together with the off-diagonal hopping, is the square of \(|K_b|^{1/2}(\psi_i-\operatorname{sgn}(K_b)\psi_j)\). The remaining on-site matrix is \(H-\sum_b|K_b|\). For the full kernel \(|W|\) corrects only the two outer difference modes. The scalar subspace is unchanged. Rational inertia and a scalar-block sign-change test certify that this on-site matrix has the same unique bottom \(E_0\) as the bulk scalar band. Its next on-site eigenvalue has a gap of about 1.84 (full) or 1.85 (filtered) in model units.

For the bare cut there is an additional nonnegative term \(|K_b|\) from the missing bond. For the compensated cut the additional term is \(|K_b|-K_b\), also nonnegative. At \(q=0\), equality in the bound forces every site to be the scalar ground vector, with equal amplitude across each connected bond. The uncompensated exposed bond then forces that amplitude to be zero. In the compensated half-space the uniform scalar wave saturates the bound and is extended. Thus there is no square-integrable threshold state at \(E_0\) for these boundaries. A branch meeting \(E_0\) at \(q=0\) with nonvanishing normalized weight in a fixed number of layers would produce a nonzero square-integrable threshold state by taking a weak limit. This excludes a regular gapless surface branch with fixed surface weight at that edge.

The 16- to 128-layer slabs confirm the distinction. At \(q=0\), the unmodified cut's lowest energy offset scales as \(L^{-2}\) and the exposed scalar weight fitted across those depths as approximately \(L^{-2.96}\). The compensated state has exactly \(L^{-1}\) exposed scalar weight. Half-space decimation gives a finite scalar Green function for the unmodified cut and approximately \(1/|q|\) for the compensated cut. Along the first primitive reciprocal coordinate the small-\(q\) coefficient of the compensated scalar Green function is about 1.76 for full overlap and 2.17 for filtered overlap. The polar trace stays finite. The square-root continuum response in the compensated case is consistent with a bulk field loaded at its boundary.

As a passive-loss check, I added \(-i\Gamma|a_\partial\rangle\langle a_\partial|\) on the exposed scalar coordinate only. The scalar response changes exactly from \(G\) to \(G/(1-i\Gamma G)\). With \(\Gamma=0.1\), the compensated divergence is cut off at magnitude 10. A normalizable real-frequency eigenstate under that loss must have zero scalar amplitude at the lossy site, from the imaginary part of its energy expectation. A passive boundary sink therefore does not supply a real pole in that scalar channel. Maintaining a nonzero steady through-flow would require a source and a boundary coupling law.

[Native Flower bulk model](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SPECTRAL_GRAVITY_READ.md#2-bloch-reduction-of-the-actual-microscopic-model-d)

## 2. Critical circulating boundary

Use the modified filtered model from the preceding calculation. Keep its local winding-magnitude cost at the critical value \(\zeta=\gamma^2\), its chosen scalar occupation for isotropic linear response on the reference branch, and zero bond mismatch cost. Compensate the cut bond so the circulating reference remains an exact stationary state right to the boundary. This calculation concerns the **static Hessian** after eliminating the axial receiver, so the eigenvalues below are stiffnesses in model units.

The on-site Hessian at this point is complex-linear and has exactly three complex zero directions. In Origin coordinates they are a scalar amplitude and polar variations satisfying \(\delta b_y=i\delta b_x\), with \(\delta b_z\) free, about the circular reference \((1,i,0)\). The next on-site stiffness is approximately 4.396. On this nullspace the four filtered port reads are proportional, up to nonzero column scales, to the rows \((1,s_x+i s_y,s_z)\). Every three rows are independent. The exact left-null relation has coefficients \((-1,i,-i,1)\), in the port order in the Python script.

A compact mode in the first layer must match all three in-plane bonds and have zero read on its outgoing normal bond. Its missing normal bond imposes no constraint. At the four tested nonzero in-plane momenta this gives two complex one-layer zero modes, whereas an interior compact layer gives one. At \(q=0\) both counts are two. The additional boundary direction at nonzero \(q\) has a nonzero linear polar read at the exposed Origin. For example at \(q=(0.005,0)\) the squared wave weight on the exposed cell is 0.501, and the map from the two real quadratures to the three polar components has singular values 1.050 and 0.608. Its eigenvalue is exactly zero for all these momenta. The mode supplies a zero-stiffness atom, rather than a continuum of small positive thresholds.

### Positive spectrum near zero

Write the static operator as \(H_0=A+D^\dagger D\), where \(A\) is the repeated on-site compensated Hessian and \(D\) takes differences of the one complex read across each filtered bond. Let \(P_0\) be the on-site null projector and \(Q=1-P_0\). Below the on-site gap a positive eigenvalue \(E\) satisfies the bond equation

\[
\left[D P_0D^\dagger-E\bigl(I+D Q(A-E)^{-1}Q D^\dagger\bigr)\right]y=0.
\]

Eliminating the three in-plane bonds of each layer leaves one scalar normal bond per layer. The in-plane block is nonsingular near \((q,E)=(0,0)\) because the three port rows are independent. The resulting positive-energy half-line equation is a uniform Jacobi chain, with no end defect for this compensated termination. Its hopping is nonzero at the origin because the bulk constraint has a left-null vector only when the four relative Bloch phases agree. It remains nonzero nearby. A uniform scalar half-line chain with nonzero hopping has no square-integrable eigenvector, giving an exclusion of a localized positive branch near zero for this critical compensated model. Numerically the first slab level is above the positive bulk edge by \(L^{-2}\). At \(q=(0.005,0)\), the bulk edge is \(6.0246\times10^{-7}\); the first positive 128-layer slab level is \(1.5971\times10^{-5}\).

[Critical filtered branch and occupation choice](../network-continuation/REPORT.md)

## 3. A boundary term that produces the missing branch

The flat polar-bright space suggests a controlled diagnostic. Add a positive gradient energy between exposed surface sites for a single complex polar port \(w^\dagger\delta\psi\), whose real quadrature is half the variation of one physical polar component. This means adding

\[
\tau(q)|w\rangle\langle w|,\qquad
\tau(q)=\eta[4\sin^2(q_1/2)+4\sin^2(q_2/2)]
\]

to the surface Hessian. The same cost is zero on the uniform stationary background. The calculation uses \(\eta=0.0005\) in model units. It is an added boundary interaction, distinct from the passive scalar sink tested above.

For small nonzero \(q\), the unmodified surface has a zero eigenspace and its first positive continuum edge \(E_c(q)\) is of order \(|q|^2\). The zero-space projection of \(w\) is nonzero. In fact the compact surface kernel is continuous at \(q=0\) and contains a mode on which this port is nonzero. Let \(Z=\|P_0^{\rm surface}w\|^2\). In the interval \((0,E_c)\), the added pole solves

\[
1+\tau\langle w,(H_0-E)^{-1}w\rangle=0,\qquad
\langle w,(H_0-E)^{-1}w\rangle=-Z/E+G_{\rm positive}(E).
\]

If \(\tau\|w\|^2<E_c\), this equation has exactly one root at or below \(\tau Z\), because the Green function increases from a negative pole and the positive spectral part is nonnegative. Also \(G_{\rm positive}(E)\le\|w\|^2/(E_c-E)\). Keeping a fixed margin below the positive edge gives a positive lower bound on \(E/\tau\) and on the normalized polar residue. The resulting state is a localized positive surface mode, with quadratic stiffness at small in-plane wavevector. The inequalities apply on top of the flat zero eigenspace, which the rank-one term does not exhaust.

I solved the half-space equation with the uniform normal-chain Green function and checked it against a direct 128-layer calculation. At \(q=(0.005,0)\), the lifted mode has

| Quantity | Value |
|---|---:|
| Surface stiffness | \(1.6915\times10^{-9}\) |
| Positive bulk edge | \(6.0246\times10^{-7}\) |
| Surface stiffness divided by \(|q|^2\) | \(6.7659\times10^{-5}\) |
| Exposed normalized polar-port weight | \(0.1353\) |

All 16 probes in four directions gave a pole below the positive bulk edge and an exposed port weight between 0.133 and 0.158. The Green function agreed with the finite slab to approximately \(2.2\times10^{-7}\) absolute at the independent check point. The low-momentum read-weighted stiffness density proxy \(Z_w/(4\pi[E/|q|^2])\) was about 159.15 per primitive surface cell on the four shortest rays. This is a dimensionless coefficient for the assumed boundary term and read normalization. It has no direct identification with the required \(8/3\) in the AQUAL threshold model. A threshold-to-stiffness map and a nonlinear saturation law are needed to compare them.

The new boundary term vanishes on uniform states, so it does not select the scalar occupation of the critical circulating family. The calculation identifies a surface coupling that would supply the missing spectral power. A physical drain would have to produce that coupling, select the occupation, and couple a conserved source to the nonlinear flux.

## Reproduce

Run `python native_surface.py` and `python critical_surface.py` with NumPy, SciPy, SymPy and Matplotlib, preferably with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`. The JSON files contain the slab and Green-function data. The Python bundle preserves the sibling directories needed for the prior Flower geometry and critical branch.
