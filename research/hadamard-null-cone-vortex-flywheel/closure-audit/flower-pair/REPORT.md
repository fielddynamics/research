# Circulating Flower pairs and their gravitational read

**Result.** Extending the repository's neutral axial receiver to the four-bond Flower unit cell gives an exact single-frequency solution. Both Origins have axial circulation and nonzero polar reads, and the polar reads cancel across the pair. The state has a rank-three quadratic response to a uniform drive in the parameter range checked. The response is anisotropic for this fixed circulation orientation. The same algebra proves a growing perturbation in the inversion-odd sector for either published port kernel. The single-frequency coexistence result therefore establishes a mechanism and locates its stability problem.

I used the existing Stage IX 36-coordinate operator and both Flower overlap matrices without changing weights. The axial receiver law and its illustrative parameters, gain \(\gamma=0.7\) and frequency \(\Omega=1.3\), come from the repository's reflection-matched two-cell model. Carrying that receiver over to the four-bond Flower cell is the model choice tested here. All units below are dimensionless. A uniform static probe enters as \(-\mathbf x\cdot(\mathbf P_A+\mathbf P_B)\).

[Flower ports and conservative network](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/UNIFIED_HADAMARD_FIELD_DYNAMICS.md#4-exact-overlap-geometry-becomes-a-full-cell-interface-td) · [Axial receiver](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/COUPLED_FIELD_ORIGINS.md#6-full-neutral-axial-back-reaction)

## 1. What the bare Flower bond does to the relative phase

Take identical circulating port profiles and equal real scalar references. The rotation axis is along the shared bond. The polar amplitude on the three outer sites is then zero-sum and the central tile's polar amplitude is zero. If \(v\) is the real outer difference coefficient for a circular triplet of unit norm, the squared norm of the incident outer polar profile is \(4v^2\) in the unnormalized sign-vector convention. The full kernel acts as \(-2I/9\) on this sector. The filtered kernel annihilates it. The opposing port reverses the odd polar profile. Thus the phase-dependent bond energy is exactly

\[
E_{\rm phase}^{\rm full}=-\frac{16}{9}v^2\cos(\theta_B-\theta_A),\qquad E_{\rm phase}^{\rm filtered}=0.
\]

The full port favors aligned polar phases in this configuration, and the filtered port leaves this phase free. The simple opposing-phase attraction assumed in the earlier thought experiment does not follow from this transverse bond calculation. A tilted circulation can put weight in the common and central coordinates, and then those contributions and the scalar–polar cross term participate.

## 2. Exact midpoint symmetry and the bare response

Let \(\Pi\) invert one cell internally and let \(F_i\) inject its four tile amplitudes at active port \(i\). The opposite port is \(\Pi F_i\). Fold the two sublattices about their common midpoint, so a wave perturbation on cell B is \(\pm\Pi\) times that on A. The corresponding single-cell matrices are

\[
K=\sum_iF_iWF_i^\mathsf T,\qquad H_+=H-K,\qquad H_-=H+K.
\]

For a single bond the ground state is midpoint-even and each Origin can have a nonzero polar read along the bond. Inversion makes their sum vanish. For the periodic cell at zero wavevector the four tetrahedral bonds give an invariant scalar ground state with zero polar read at either Origin. Let \(u\) be the normalized ground state of \(H_+\), at frequency \(\lambda_s\). If \(D_i\) couples the scalar Origin to polar component \(i\), the work perturbation is midpoint-odd. For the normalized two-cell state the energy susceptibility is

\[
\chi_{ij}=2\langle D_i u,(H_--\lambda_s)^{-1}D_j u\rangle.
\]

The odd matrix shifted by \(\lambda_s\) is positive definite in each case checked. The three source vectors are independent because the scalar Origin amplitude is nonzero. This gives a positive three-dimensional susceptibility. In the dimer it is uniaxial. The tetrahedral symmetry of the four-bond cell makes it isotropic.

| Kernel | Dimer longitudinal | Dimer transverse | Four-bond cell, each axis |
|---|---:|---:|---:|
| Full | 0.02970515 | 0.03014229 | 0.02603957 |
| Filtered | 0.03041884 | 0.03090593 | 0.02773093 |

These coefficients are derivatives with respect to the imposed polar work field. They do not set physical \(G\), and they are distinct from the Bloch dispersion coefficient of the long-wave scalar mode.

## 3. Same-frequency circulating pair from the axial receiver

At static receiver equilibrium the internal axial displacement is zero and its momentum is \(\gamma\mathbf C\). Eliminating the receiver gives the exact onsite contribution \(-\gamma^2|\mathbf C|^2/2\). Use a circular vector \(z=(1,i,0)/\sqrt2\) and an Origin injection \(e_z\) with unit polar amplitude along \(z\). Let \(u\) and \(\lambda_s\) be as above. On the polar sector define

\[
v_+=(H_+-\lambda_s)^{-1}_{\perp u}e_z,\qquad R=e_z^\dagger v_+>0.
\]

Take the midpoint-even pair \((\psi,\Pi\psi)\), with

\[
\psi=A u+\frac{\beta}{R}v_+,
\qquad \beta^2=\frac{1}{\gamma^2R},
\qquad |A|^2=N-N_*,\qquad N_*=\frac{\|v_+\|^2}{\gamma^2R^3}.
\]

The local polar Origin is \(\beta z\) and \(\mathbf C=\beta^2\hat z\). Since \(i[\hat z]_\times z=z\), the axial frequency shift is \(-\gamma^2\beta^2\) at that Origin. The shifted wave equation at \(\lambda_s\) therefore reads \((H_+-\lambda_s)\psi=(\beta/R)e_z\), exactly the resolvent construction. The scalar amplitude \(A\) is free up to total occupation. Whenever \(N>N_*\), the two reads on each Origin are nonzero. The second cell reverses the polar read and preserves the axial read. The original outer ring currents have nonzero mean circulation in both cells in all the verified examples.

For the full kernel \(N_*\simeq17.955865\) per cell. For the filtered kernel \(N_*\simeq17.700559\). These are thresholds in the model's occupation norm at the chosen axial gain. The full 72-amplitude stationary residual was below \(1.7\times10^{-13}\) over four occupation ratios for each kernel.

## 4. Exact directional response and instability

Write \(a\) for the real scalar Origin amplitude in the first cell and choose the first axis along its polar read. The third axis is along its circulation. Define the odd resolvent coefficients \(s=\langle e_a,(H_--\lambda_s)^{-1}e_a\rangle\), \(r=\langle e_z,(H_--\lambda_s)^{-1}e_z\rangle\), and \(k=r/R\). Tetrahedral symmetry enforces the same odd polar resolvent in all three directions. The uniform paired response of the stationary branch is

\[
\chi=4a^2r\operatorname{diag}\left(
\frac{1-k}{(1+k)(1-3k)},\frac1{1-k^2},\frac1{1-k}
\right)+2s\beta^2\operatorname{diag}(1,1,0).
\]

Python verifies this formula against the full real static tangent. At \(N=1.1N_*\) its three eigenvalues are \((1.692698,5.740514,6.612353)\) for full overlap and \((1.841661,6.350915,7.298421)\) for filtered overlap. At any occupation above threshold, the two fixed in-plane response coefficients differ because \(1/3<k<1\). The axial response vanishes at threshold where the scalar reference vanishes.

The exact six-real-coordinate odd Origin tangent, after eliminating the gapped linear coordinates, has eigenvalues \(1-3k\), two copies of \(1+k\), and three copies of \(1-k\). The scalar background has no effect on this tangent's inertia. The script certifies \(0.94<k<0.95\) for each kernel by rational bracketing of the scalar eigenfrequency, exact shifted-matrix inertia, and monotonic endpoint resolvents. Thus the odd stationary energy Hessian has exactly one negative direction. Restoring the receiver coordinates preserves that count by the Schur complement because the receiver block is positive. The odd Hamiltonian linearization has negative determinant. Its even-degree real characteristic polynomial is negative at zero and positive for sufficiently large positive argument, so it has a positive real eigenvalue.

The directly computed leading odd growth rates are approximately \(1.209905\) for the full kernel and \(1.182803\) for the filtered kernel in native time units. The code checks the real linearization against finite differences of the original wave and receiver equations. This is instability, rather than simply an indefinite energy test.

The odd stiffness can vanish at \(k=1/3\) or \(k=1\) for positive \(k\). Changing occupation on the coexistence branch preserves \(k\), so it cannot reach those points. The calculation identifies which linear response or nonlinear receiver term a continuation would need to change. Establishing a cubic AQUAL energy still requires deriving its scaling after the relevant modes and boundary conditions are selected. A zero Hessian eigenvalue alone sets no such scaling.

## 5. A diagnostic modification that removes the identified instability

Consider adding \(j|\mathbf C_A-\mathbf C_B|^2/2\) to the two-cell energy. This is a new intercell interaction, introduced here to test which coupling would repair the calculation. It and its first variation vanish on the stationary solution, where the two axial reads are equal. In the odd sector, its reduced quadratic contribution is \(jr(D\mathbf C)^\mathsf T D\mathbf C\). The negative Origin direction of the original tangent is an amplitude change of the circular triplet. Along this unit direction \(D\mathbf C\) has magnitude \(2\beta\), so the original eigenvalue \(1-3k\) becomes \(1-3k+4jr\beta^2\). The other reduced odd eigenvalues can only gain positive curvature. The exact threshold is

\[
j>j_* = \frac{3k-1}{4r\beta^2}=\frac{\gamma^2(3k-1)}{4k}.
\]

This is approximately \(0.23784\) for the full kernel and \(0.23810\) for the filtered kernel. Above threshold the odd constrained energy is positive and the odd linearized Hamiltonian spectrum is imaginary. The script checks this independently at \(1.05j_*\). The result shows which interaction to look for when deriving a coarse intercell axial response. It leaves the even-sector stability and the physical origin of the added interaction open.

## Reproduce

Run `python solve_flower_pair.py` with NumPy, SciPy, SymPy and Matplotlib installed. It uses the unchanged geometry prefix of the bundled repository script, writes `results.json`, and checks the exact overlap coefficient, eigenvalue formula, rational instability certificate, and full stationary and dynamical responses. The bundle contains `verification.log` from the run.
