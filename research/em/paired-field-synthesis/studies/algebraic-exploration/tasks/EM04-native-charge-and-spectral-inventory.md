# EM04 · Native H36 charge, time averaging and retained inventory

**Question.** What does the existing chamber-odd optical occupation measure, and which other observables might remain signed and stationary?

**Inherited:** MATTER_VORTEX_CHARGE, H36 native graph, energy registration, prior exploratory spectra, Proof 26.

## New exact isolated-cell result

Let Q=diag(0,−I16,+I16,0,0,0) in the pinned native coordinate ordering. Let P exchange corresponding A/B tile coordinates, leave the central scalar fixed and reverse the three directional Origin coordinates. The inherited integer H36 obeys P²=I, [H,P]=0 and PQP=−Q. H has parity blocks of dimensions 17 and 19. For λ the spectral variable their exact characteristic polynomials are

$$p_+=\lambda^2(\lambda-2)^3(\lambda^3-7\lambda+2)^3(\lambda^3+6\lambda^2-11\lambda-24),$$
$$p_-=\lambda^3(\lambda-3)(\lambda-2)^2(\lambda+1)(\lambda^4+2\lambda^3-19\lambda^2-4\lambda+32)^3.$$

Their gcd is λ²(λ−2)². A parity-odd Q has zero matrix elements between states of the same parity. Opposite-parity degenerate energies can only occur at 0 and 2. Exact rational nullspace bases B_0 and B_2 have dimension five each and satisfy B_e^T Q B_e=0. Hence every eigenspace compression P_e Q P_e vanishes, including the shared eigenvalues.

Therefore the infinite Cesàro time average for any initial state in this isolated linear model is

$$\overline Q=\lim_{T\to\infty}\frac1T\int_0^T e^{iHt}Qe^{-iHt}dt=\sum_e P_e Q P_e=0.$$

This is stronger than simply observing [H,Q]≠0: the bare chamber occupation difference has no persistent signed component in this isolated H36. It may oscillate strongly. The exact commutator rank is 32. The result does not apply automatically to the nonlinear Stage VII graph, excess vortex registers, loaded or coupled cells. Nor does it say an electron has no charge. The existing matter note distinguishes optical from retained inventory; the finding makes that distinction more informative.

## Five exact optical-exchange doublets

The strongest off-diagonal charge-transition block is between energies 0 and 2, with Frobenius strength √5. A second exact calculation establishes $(H-2I)QB_0=0$ and $Q^2B_0=B_0$. Thus Q maps the complete five-dimensional zero-energy eigenspace isometrically onto the complete five-dimensional energy-2 eigenspace. Both are the inherited dark eigenspaces. Choose any normalized real or complex $u$ in the former; $v=Qu$ is orthogonal to u and has energy 2. In this pair H=diag(0,2), Q acts as the Pauli σ_x. The initial state $(u+v)/\sqrt2$ has fixed energy 1 and unit norm, but evolves with

$$q(t)=\langle Q\rangle_t=\cos(2t).$$

There are five independent pairs, all at the same dimensionless angular frequency 2. A pure chamber occupation can therefore alternate completely between the two chambers, while retaining the same energy, without appearing in the isolated cell's filtered port histories. The filtered-dark property is inherited from the energy-registration work; the exact exchange-doublet calculation is newly reproduced here. This gives a concrete optical oscillator to explore, not a physical identification of electron charge or clock frequency. See [the transition plot](../figures/charge-transition-spectrum.svg).

## Research work

1. Compute frequency-resolved blocks P_e Q P_f and transition strengths, then compare with the current, energy and axial observables on the same states. Find which coherent combinations maximize long-lived finite-window imbalance.
2. Enumerate Hermitian observables commuting with H and odd under P. Since H has opposite-parity degeneracies only at 0 and 2, the general unrestricted odd conserved Hermitian family has real dimension 2(2·3+3·2)=24. Investigate locality, port visibility, symmetry and nonlinear stability of this family, rather than assume one of them is charge. Derive a basis and visualize its spatial supports.
3. Repeat the dephased calculation for full and filtered two-cell and five-cell models, and under explicitly labelled symmetry-breaking perturbations. Map the effect of degeneracy splitting and time windows.
4. Compare with the separate excess-register U(1)×U(1) Hamiltonian: q=n_B−n_A there is conserved because of independent phase symmetry. Investigate how that sector could be realized within or coupled to the native graph without replacing optical occupation by definition.

**Output:** exact parity proof, spectral transition matrix, candidate conserved-observable dictionary, and model-dependent charge dynamics. The exact new result, including characteristic polynomials and both degenerate blocks, is reproduced by `../verify_algebra.py`.
