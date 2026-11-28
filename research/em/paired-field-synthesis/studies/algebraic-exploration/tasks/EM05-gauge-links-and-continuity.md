# EM05 · Gauge transport, discrete continuity and Maxwell cochains

**Question.** How do the existing phase-sensitive port currents extend to locally gauge-covariant transport, and what field variables live on the physical interfaces?

**Inherited:** four-port Flower overlap, energy registration, Walsh records, Maxwell cube, native H36.

## Initial derivation

For oriented edges i→j, write ψ_i→e^{iχ_i}ψ_i, link U_ij→e^{iχ_i}U_ij e^{−iχ_j}, U_ji=U_ij*. With Hermitian hopping H_ij=−t_ij U_ij, the term ψ_i*H_ijψ_j and the edge norm current $I_{i\to j}=-2\operatorname{Im}(\bar\psi_i H_{ij}\psi_j)$ are invariant. The Schrödinger equation gives $\dot n_i=-\sum_j I_{i\to j}$. Here n is norm, not automatically electric charge. Around an oriented loop C, $\prod_C U_{ij}=e^{i\Phi_C}$ is gauge invariant; contrast EM01's fixed algebraic face sign with a variable link phase.

If link phase θ_ij enters H through e^{iθ_ij}, differentiation of the pair energy gives $\partial E_{ij}/\partial\theta_{ij}=-2\operatorname{Im}(\bar\psi_iH_{ij}\psi_j)=I_{i\to j}$. Thus the same phase derivative of bond work which occurs in the Flower research is naturally gauge invariant.

Use oriented incidence matrices B0 (edge×vertex), B1 (face×edge), B2 (volume×face) on a physical cube. B1 B0=0 and B2 B1=0, discrete analogues of d²=0. For a finite isolated cube ranks are 7,5,1 respectively. The 12 edge values modulo vertex gauge have dimension five, not two; the two photon modes are a continuum transverse statement. A single algebraic grade corner is also not the same object as a physical lattice face.

A candidate semidiscrete Maxwell action with time-dependent links a, scalar potential φ and positive Hodge weights M1,M2 is

$$L=\tfrac12(\dot a+B_0\phi)^T M_1(\dot a+B_0\phi)-\tfrac12(B_1a)^TM_2 B_1a+j^Ta-\rho^T\phi.$$

The gauge operation a→a+B0χ, φ→φ−χdot leaves the fields unchanged. Source variation is $j^T B_0\chi+\rho^T\dot\chi$, implying $\dot\rho=B_0^Tj$ with these incidence/source signs. Variation of φ gives the corresponding Gauss constraint. This provides an explicit candidate to compare against the native lattice, not a replacement graph imposed on it.

## Research work

1. Build actual H36 link-cycle basis and measure gauge-invariant phase holonomies for stationary and perturbed vortices. Separate norm current, energy current and any proposed charge current.
2. Construct Hodge weights from geometric port areas and dual volumes, comparing full overlap, filtered overlap and independently chosen positive weights.
3. Solve generalized eigenmodes of the discrete Maxwell action on multi-cell complexes. Track divergence constraints, boundary charges and wave dispersion.
4. Couple the conserved excess-vortex phase to links by a gauge-covariant action, exploring which interaction terms survive symmetries. Compare with the optical model without asserting that its occupation already is electric charge.

**Output:** incidence matrices, exact complex ranks, continuity derivation, gauge-invariant current/holonomy experiments.
