# 07 — Neighbours, propagation and recursive settlement

[Contents](../README.md) · Next: [Constants and backreaction](08-constants-and-backreaction.md)

## Two-cell transfer [D]

The full Flower overlap is $W=\frac19\left(\begin{smallmatrix}0&2&2&1\\2&0&2&1\\2&2&0&1\\1&1&1&6\end{smallmatrix}\right)$; the filtered alternative is $W_c=ww^T/54$, $w=(1,1,1,6)$. Both have central entry 2/3. For a facing interface with outward signs $s_i,-s_i$, the inherited hopping block is $-F_i W F_{i+4}^T$. The four-column Origin-to-Origin transfer first occurs in the cubic matrix power, not the first or second. With receiver rows and source columns,

$$ (H_{\rm pair}^3)_{O_2,O_1}=-\tfrac23(1,-s_i)^T(1,s_i). $$

The leading term is rank one. The two kernels agree there, but differ on lateral contrasts and at later times. This gives an explanation for why a single face samples one normal projection while the complete four-face set spans the scalar and polar coordinates. It does not prove which kernel nature selects. Synthesis test 09 checks all four faces and both kernels directly.

![Neighbour transfer](../figures/neighbour-transfer.svg)

At the normalized input level, the four-port Hadamard read has common power $m/4$ for $m$ equally excited in-phase ports, and contrast power $1-m/4$. Prior five-cell trajectories show a corresponding scalar/directional split for the tested preparation, but amplitudes at the Origin also depend on frequency, input channels and dynamics. Quadrature excites axial response without necessarily producing the polar bilinear. Phase and polarization should be explored as separate variables.

## Radiation and recursive field organization [T/D/E]

The diamond scalar acoustic symbol $4-|\sum_i e^{ik\cdot s_i}|$ has leading term $2|k|^2$. Isotropic scalar stiffness does not establish two transverse photon polarizations. The source-free Maxwell transverse symbol has two modes of each sign $\pm|k|$ and two longitudinal zeros; the comparison is a mathematical guide for scanning native Bloch eigenvectors and field reads, not a target to impose.

A parent closure can retain an electric boundary functional at a fixed medium coefficient $Z>0$,

$$\mathcal B[v]=\inf_{V|_{\partial\Omega}=v}\int_\Omega(\tfrac12 Z|\nabla V|^2-\rho V)d^3x.$$

The outward trace derivative is $Z\partial_n V=-D\cdot n$ with $E=-\nabla V$. Eliminating shared traces by minimization composes the boundary functionals exactly when domains, interface conditions, sources and minimizers are compatible. This is the variational counterpart to the linear Schur complement from earlier boundary-response experiments. A dynamic radiating boundary may also need memory, phase or frequency dependence; no universal finite pointer has been proved.

The proposed recursive read follows $4\to16\to64$ paired addresses. A complete read of the 64 interaction-energy records is not necessarily the same as the geometric Triforce ledger: both have 64 entries but the indices have different meanings. The three-sweep theory and the 13→17→21 character are not imposed on H36 evolution. Explore coherent time histories, Walsh spectra and geometry-derived coarse-graining before claiming a physical read mechanism.

![Observed neighbour phase selection](../studies/exploratory-field-dynamics/figures/02-neighbour-phase-selection.svg)

The [exploratory findings](../studies/exploratory-field-dynamics/FINDINGS.md) record the phase-selective peaks, finite-window nonlinear loading crossover, ledger PCA and sampled band structure. The complete original 50 experiments and observations are included as a standalone study.

**Reproduce:** EM06–08, synthesis test 09, and [the exploratory laboratory](../studies/exploratory-field-dynamics/README.md).
