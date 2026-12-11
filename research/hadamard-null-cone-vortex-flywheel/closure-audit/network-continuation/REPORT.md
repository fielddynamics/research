# From a circulating Flower lattice to a static closure law

The axial interaction that repaired the zone-centre Flower pair leaves a long-wavelength winding-phase instability. An added local cost for changing the winding magnitude makes the same stationary state an exact lattice energy minimum for the filtered Flower kernel. Independently, an exact inverse of the drained constitutive law identifies the distribution of saturation thresholds that would reproduce AQUAL in a specified directional model. It gives a target for a collective closure calculation, with a precise near-zero spectral requirement.

## Brainstorm and selection

| Route | What makes it plausible | What to check |
|---|---|---|
| Continue the repaired same-frequency pair across the lattice | The measured instability of the original pair had an exact repair in its odd sector. | Include finite Bloch wavevectors. A zone-centre check cannot establish the stability of a periodic background. |
| Average circulating orientations | The tetrahedral directions exactly reproduce the isotropic quadratic moment. | Compute the absolute third moment, which controls the drained cubic term in a directional model. |
| Seek a collective threshold continuum | Each saturated channel can return a convex piecewise-quadratic energy. Arbitrarily small thresholds can give a noninteger or odd power in the aggregate. | Invert the required AQUAL flux to find the unique threshold measure in this model. Compare its small-threshold power with native bulk and boundary spectra. |
| Seek one isolated soft mode | The Flower branch algebra identifies explicit values at which a local Hessian loses rank. | Determine its normal form. For example a quartic soft potential driven linearly gives a minimized energy correction proportional to \(-|x|^{4/3}\); the required cubic energy needs a different reduction. |

I ran the Bloch calculation and the threshold inversion. Those calculations also give a test of orientation averaging. For a future microscopic threshold model, a boundary-localized spectrum is worth checking because a two-dimensional band can supply the right power with fewer assumptions than the known three-dimensional quadratic band. The repository's filtered dark-vortex and scalar-field superposition remains a useful circulation benchmark alongside that programme. In that state the central polar reference and outer ring currents can coexist over time with separate frequencies.

[Prior Flower-pair calculation](../flower-pair/REPORT.md) · [Filtered vortex and scalar propagation in the repository](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/DYNAMIC_TETRAD_SETTLEMENT.md#6-circulation-coexists-with-scalar-propagation-td)

## 1. Finite-wavelength check of the Flower repair

I continued the previous stationary state at an occupation of \(1.1\) times the coexistence threshold. The 36-coordinate on-site Flower cell, the two published overlap choices, and the repository's axial gain and frequency retain their previous dimensionless values. The added per-bond cost is \(j_b|\mathbf C_i-\mathbf C_j|^2/2\). I set \(4j_b=1.05j_*\) so that the four bonds at zero wavevector reproduce the previous pair repair. This interaction is a diagnostic assumption.

In inversion-folded local coordinates the two sublattices have the same stationary state. Let \(A\) be the 78-real-coordinate on-site dynamical derivative (including its on-site share of each axial interaction), and \(B_m\) the real derivative from the neighbour in direction \(m\). The Bloch generator is

\[
\mathcal L(q)=\begin{pmatrix}
A & \sum_m e^{iq_m}B_m \\
\sum_m e^{-iq_m}B_m & A
\end{pmatrix},\qquad (q_m)=(0,q_1,q_2,q_3).
\]

The phases multiply the already real-coordinate wave-and-receiver derivatives. The full nonlinear equations on a 54-site periodic lattice provide an independent finite-difference check at nonzero wavevector. The maximum discrepancy was below \(2.5\times10^{-10}\).

| Kernel | Unrepaired growth at \(q=0\) | Largest sampled repaired growth | Repaired growth at \(q=(10^{-3},0,0)\) |
|---|---:|---:|---:|
| Full | 1.209905 | 0.641904 | 0.00095972 |
| Filtered | 1.182803 | 0.621335 | 0.00075275 |

I sampled 943 points per kernel, plus rays approaching zero. At the repaired zone centre the maximum real part was about \(6\times10^{-7}\) near neutral modes. The long-wave unstable eigenvectors at the listed nonzero probe have squared overlap above \(0.999999\) with the common winding-phase perturbation. With total axial cost increased to \(8j_*\), growth at the same small probe persists for both kernels. The strongest growth values in the table are maxima of the sampled grid. The small-wavevector result is a direct instability witness, independent of locating a global maximum.

There is a related single-branch diagnostic. A pure circular state at frequency \(\lambda\) has occupation \(N_v=R_2/(\gamma^2R_1^3)\), with \(R_j=\langle e_z,(H_+-\lambda)^{-j}e_z\rangle\) on the circular sector. Hence

\[
\frac{dN_v}{d\lambda}=\frac{2R_1R_3-3R_2^2}{\gamma^2R_1^4}.
\]

At the coexistence frequency this gives \(d\lambda/dN_v=-4.08997\) (full) and \(-2.69848\) (filtered). Together with the winding-phase eigenvector, this points to the occupation–phase response as the part to change. The negative derivative is a diagnostic, separate from the Bloch proof by direct unstable eigenvalue. Increasing the existing mismatch cost alone to the tested value does not resolve it.

### A filtered lattice energy minimum with one added local cost

Add \(\zeta(|\mathbf C_i|-C_0)^2/2\) at each Origin, where \(C_0\) is the winding magnitude in the constructed pair. Its first variation vanishes on that solution. This is a new model term, with a background magnitude chosen from the stationary state. The earlier bond mismatch interaction can be set to zero for the following filtered-kernel proof.

In the folded coordinates, the rotating-frame linear energy splits into an on-site part with \(H_+-\lambda_s\) and a sum over bonds of \((\psi_i-\psi_j)^\dagger K_b(\psi_i-\psi_j)\). The filtered \(K_b=F_b W_f F_b^\mathsf T\) is positive semidefinite. At each site let \(\mathbf b\) denote the polar Origin and \(R_1\) denote the scalar value of the polar resolvent. The Schur bound is

\[
\langle\psi,(H_+-\lambda_s)\psi\rangle\;\ge\;\frac{\|\mathbf b\|^2}{R_1}\;\ge\;\frac{|\mathbf C|}{R_1}.
\]

The first inequality follows by minimizing the quadratic form at fixed Origin, using its inverse on the complement of the scalar ground state. Tetrahedral symmetry gives the same \(R_1\) in every polar direction. The second follows from \(|-i\bar{\mathbf b}\times\mathbf b|\le\|\mathbf b\|^2\). Complete the square in the axial receiver momentum, giving a positive square and the reduced axial term \(-\gamma^2|\mathbf C|^2/2\). With \(R_1^{-1}=\gamma^2 C_0\), the resulting local lower bound is exactly

\[
\frac{|\mathbf C|}{R_1}-\frac{\gamma^2}{2}|\mathbf C|^2
+\frac\zeta2(|\mathbf C|-C_0)^2
=\frac{\gamma^2C_0^2}{2}+\frac{\zeta-\gamma^2}{2}(|\mathbf C|-C_0)^2.
\]

For \(\zeta\ge\gamma^2\), the continued circular state attains all the bounds. Its uniform configuration is therefore an energy minimum of the modified filtered lattice in the rotating frame, including at fixed occupation. The positive semidefinite energy Hessian excludes exponential linear growth at all Bloch wavevectors. Neutral modes still need separate control for a nonlinear orbital-stability claim. This argument uses positivity of the filtered bond kernel. The full kernel has a negative difference sector, so I checked the full-overlap model numerically with both costs present. The threshold \(\gamma^2\) is sufficient for the filtered proof and does not assert necessity. The added cost stabilizes this constructed phase but has not been derived from the Flower coupling or shown to produce a change in behavior at a drain.

At the critical value \(\zeta=\gamma^2\) with zero bond mismatch cost, the two transverse static susceptibilities become equal. Let \(a\) and \(\beta\) be the scalar and circular Origin amplitudes, \(r\) the odd polar resolvent, \(s\) the odd scalar resolvent, and \(k=r/R_1\). The static odd response on the chosen branch is

\[
\chi_\perp=\frac{4a^2r}{1-k^2}+2s\beta^2,
\qquad \chi_\parallel=\frac{4a^2r}{1-k}.
\]

Choosing \(a^2=s\beta^2(1-k^2)/(2rk)\) makes all three directions equal. This is an explicit choice of scalar occupation, rather than a dynamically selected population balance. The resulting susceptibility is \(13.0624345 I\) for the modified filtered cell at total occupation \(30.2551192\) per site. The full overlap gives \(11.8196856 I\) at occupation \(30.4939975\) in its static calculation. The Python solution independently computes the odd response in the wave and receiver coordinates. At criticality the local energy bound is flat in winding magnitude, so the calculation establishes the linear response of the specified branch. If occupation can redistribute freely, a probe parallel to circulation already favors higher scalar occupation at order \(|\mathbf x|^2\), since \(\chi_\parallel\) increases with \(a^2\) along the degenerate family. Thus the fixed-branch isotropy condition alone cannot select the response of the unconstrained energy minimum.

## 2. Work backward from the required drained law

Measure the drive in units of \(a_0\), with vector \(\mathbf x\) and magnitude \(R\). A single proposed directional channel has unit direction \(\mathbf n\), threshold \(t\ge0\), and corrected scalar \(p\). Its stationary energy is

\[
\min_{|p|\le t}\frac12(\mathbf n\cdot\mathbf x-p)^2
=\frac12\left(|\mathbf n\cdot\mathbf x|-t\right)_+^2.
\]

The minimizer is the clipped directional drive. This defines an effective model, with thresholds assumed independent of orientation. Use an isotropic orientation distribution, a nonnegative threshold law, and a factor of three to normalize the unmodified quadratic energy. If \(m(y)=\mathbb E[\min(y,t)]\), the radial magnitude of the correction from all channels is

\[
Q(R)=3\int_0^1 u\,m(Ru)\,du=\frac3{R^2}\int_0^R y\,m(y)\,dy.
\]

The AQUAL flux is \(R-Q(R)=R^2/(1+R)\). Differentiation uniquely inverts the directional average under the model's assumptions:

\[
m(R)=\frac{2Q(R)+RQ'(R)}3=\frac{R(3+2R)}{3(1+R)^2},\quad
\Pr(t>R)=m'(R)=\frac{R+3}{3(1+R)^3},\quad
\boxed{\rho(t)=\frac{2(t+4)}{3(1+t)^4}}.
\]

This density is positive, integrates to one, and has mean threshold \(2/3\). Substitution recovers the exact energy \(R^2/2-R+\ln(1+R)\). The script checks both flux and energy with independent nested quadrature at 13 drive magnitudes. Taking all thresholds to be zero in this same effective formulation leaves the unmodified quadratic energy. The rule that switches the threshold law at a physical drain must come from a separate dynamical or boundary calculation.

### The infrared requirement

The full rational law requires the boxed distribution. Its deep-field cubic term only requires a finite nonzero density of small thresholds. When \(\rho(t)\to\rho_0\) at zero,

\[
E(R)=\rho_0 R^3/8+o(R^3),\qquad J(R)=3\rho_0 R^2/8+o(R^2).
\]

Thus the GFD coefficient requires \(\rho_0=8/3\) in these units. More generally \(\rho(t)\sim c t^p\) with \(p>-1\) gives energy of order \(R^{p+3}\). A candidate identification with a mode stiffness \(t\sim |k|^z\) in \(d\) dimensions with regular nonzero read weight gives \(\rho(t)\sim t^{d/z-1}\). The known three-dimensional quadratic Flower band would then give \(R^{7/2}\). A two-dimensional quadratic surface band gives the needed leading power if it exists and the read has nonzero weight at its band edge. A three-dimensional bulk Dirichlet-to-Neumann map on a flat two-dimensional boundary instead has leading \(|k|\) stiffness, so ordinary boundary elimination by itself does not give the required spectrum. The target is an extra boundary-localized branch or a different threshold-to-stiffness map.

The high-drive end also constrains any exact realization. If thresholds have a bounded upper endpoint, then beyond that endpoint \(Q(R)=3\mathbb E[t]/2-\mathbb E[t^3]/(2R^2)\). This differs from the large-\(R\) expansion of \(R/(1+R)\), whose first correction is \(-1/R\). The exact inverse has a \(t^{-3}\) tail.

### The orientation requirement

For four equally weighted tetrahedral axes, the normalized quadratic tensor is the identity. With nonzero \(\rho_0\), the leading cubic energy instead depends on the average of \(|\mathbf n\cdot\mathbf x|^3\) over those axes. At unit drive, the mean is \(1/(3\sqrt3)\) along a cube coordinate axis and \(5/18\) along a tetrahedral axis. Their ratio is \(5\sqrt3/6\simeq1.4434\). Adding opposite signs leaves the absolute third moment unchanged. More generally a finite positively weighted set has a jump in a third derivative across the plane of an isolated direction; an isotropic \(|\mathbf x|^3\) has no such jump at nonzero \(\mathbf x\). Exact isotropy in this specific saturation construction needs a continuous orientation average or extra collective coupling between directions.

[Proof 27, collective settlement](https://github.com/fielddynamics/research/blob/main/proofs/collective-tetrad-settlement/PROOF.md) · [Native Flower quadratic band](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SPECTRAL_GRAVITY_READ.md)

## Reproduce

Run `python invert_thresholds.py` and `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check_flower_lattice.py` in this directory with NumPy, SciPy, SymPy and Matplotlib. The threshold and stability results are in the adjacent JSON files. The Flower-pair implementation is in the [sibling study](../flower-pair/REPORT.md) and reads the existing [coupled-Origin geometry](../../verify_coupled_origins.py).
