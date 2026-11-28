# EM07 · Radial recruitment, propagating field and localized inventory

**Question.** How can the same fixed field architecture support a static radial response, circulating core states, and travelling light?

**Inherited:** diamond-tetrad-lattice, distributed-vortex-recruitment/latest, H36 Bloch spectra, Maxwell on cube, atom-vortex-horizon, photonic research.

## Initial derivation

The diamond scalar acoustic symbol is λ(k)=4−|Σ_i exp(i a k·s_i)|. Its leading term is 2a²|k|², so a static inverse has a continuum 1/(4πD r) pole if D>0 and the source overlaps the gapless mode. Its gradient is radial 1/r². This is the geometric route from local excitations to a long-range field, but not a proof that that scalar pole is electric charge. The previous research also records directional quartic corrections; examine those relative to the radial envelope rather than draw polygonal shells.

The free Maxwell Fourier operator has two transverse polarizations. In homogeneous space with k·E=k·B=0, ωE=−k×B and ωB=k×E (plane waves exp(i(k·x−ωt))). Hence ω²=|k|², B=k×E/ω and E²−B²=E·B=0 for real in-phase amplitudes. For variable SST impedance Z, speed remains c locally but amplitudes depend on transport and reflections (EM02). A scalar gapless band does not by itself give Maxwell's transverse modes.

For an observable O and microscopic H(k), the projected resolvent

$$G_O(k,\omega)=O(\omega I-H(k)+i\eta I)^{-1}O^\dagger$$

reveals which eigenmodes the observable sees; residues $OP_eO^\dagger$ distinguish bright and dark modes. For a stationary Hessian rather than first-order evolution, use its static inverse on the nonzero subspace. Neither resolvent should be confused with a physical retarded Maxwell propagator before field variables are identified.

## Research work

1. Use full and filtered native Bloch models and track eigenprojectors across k, not sorted eigenvalues alone. Compute group velocities, local density of states, inverse participation ratios and spectral residues of scalar, polar and axial reads.
2. Form a central-source Green response in large finite tetrahedral neighbour meshes. Observe radial falloff, anisotropic multipoles and phase structure over increasing domain size. Separate boundary reflections from bulk propagation.
3. Search for two transverse dispersive modes, and compare their projectors with Clifford transverse subspaces. Record other modes and degeneracies rather than eliminating them to obtain a desired count.
4. In the nonlinear model, prepare inward/outward perturbations on circulating backgrounds, examine how a nonzero background changes the susceptibility, and compare charge-even and charge-odd responses. An intensity envelope can change without a net material flux.

**Output:** spectral atlas, projected Green functions, finite-size convergence and candidate static versus travelling observables.
