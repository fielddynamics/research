# From four paired faces to six oriented electromagnetic edge coordinates

[Atlas index](README.md) · [Plate 07](chapters/07-twelve-direction-junction.md) · [Verification](VERIFICATION.md)

The recurring structures are not one geometry in disguise. Some are exact projections, others are different graph constructions, and some are merely candidate envelopes. The useful intersection is an explicit change of algebraic coordinates that can be tested independently of any visual analogy.

## 1. Four ports, six unoriented links, twelve directed paths

Use the canonical sign matrix in `research/gfd_algebra.py`, transposed into the four rows of $S$. The closure identities are $S^T S=4I$ and $S S^T=4I-J$. On the six oriented edges of the complete four-vertex graph, use the incidence matrix $B$ with columns $e_i-e_j$, $i<j$.

$$BB^T=4I-J,\qquad D=B^TS,\qquad A_{ij}=s_i\times s_j.$$

The columns of $D$ give differences, while those of $A$ give signed cycle amplitudes. At vertex $i$, the sum of the axial edge vectors, with incidence signs, is $s_i\times\sum_{j\ne i}s_j=0$. Thus $BA=0$, and $D^TA=S^TBA=0$. The tetrahedral frame implies $D^TD=16I$. Directly summing the six cross products gives $A^TA=16I$. This gives the exact, orientation-sensitive orthogonal map

$$U=\tfrac14[D\;A],\quad U^TU=I_6.$$

![Polar and axial tetrahedral edge basis](figures/10-edge-algebra.svg)

For an edge record $f\in\mathbb R^6$, its polar and axial coordinates are

$$e=\tfrac14 D^Tf,\qquad b=\tfrac14 A^Tf,\qquad f=\tfrac14(De+Ab).$$

The projectors are $P_E=B^TB/4$ and $P_B=I-P_E$. All 24 tetrahedral symmetries were checked with their **signed** edge permutation: $U^TE_RU=R\oplus\det(R)R$. This is an explicit representation isomorphism with a polar and an axial triplet, rather than an argument from equal dimension. The two sectors are inequivalent under improper transformations. No electromagnetic units or microscopic coupling have been assigned.

## 2. Signed duality and a Maxwell comparator

The edge-space operation

$$\mathcal J=U\begin{pmatrix}0&-I_3\\ I_3&0\end{pmatrix}U^T=\frac{AD^T-DA^T}{16}$$

is orthogonal, skew-symmetric, and squares to $-I_6$. It maps the gradient space onto the cycle space, and vice versa with a sign. It commutes with proper tetrahedral rotations, and anticommutes with improper ones. This is a discrete duality operation; compare multiplication by the pseudoscalar in the inherited Clifford cube. It is not the unsigned antipodal permutation, which squares to $+I$.

An explicit kinematic Maxwell comparator follows. Let $K(k)v=k\times v$ and define

$$\mathcal M(k)=U\begin{pmatrix}0&-K(k)\\K(k)&0\end{pmatrix}U^T.$$

With $c=1$ and the spatial Fourier convention $\partial_i\mapsto ik_i$, the source-free Maxwell first-order equations give $i\partial_t f=\mathcal M(k)f$. Its symbol satisfies

$$\mathcal M(k)^2=|k|^2 U\begin{pmatrix}P_T&0\\0&P_T\end{pmatrix}U^T,\qquad P_T=I-\hat k\hat k^T.$$

The eigenvalues are $-|k|,-|k|,0,0,+|k|,+|k|$. The two zero directions correspond to longitudinal electric and magnetic constraints; on the transverse sector, the usual wave equation follows. The symbol commutes with $\mathcal J$ in vacuum.

**What is new here:** an exact edge-coordinate realization of the known Maxwell symbol, using only the GFD sign frame and oriented incidence. It supplies a concrete algebraic comparison to the native port response. **What remains open:** deriving this symbol and its coupling from native H36 or the nonlinear Stage VII vortex, without inserting Maxwell's dynamics by hand. In particular the previous filtered H36 triplet has one dispersive longitudinal direction and two flat transverse directions near the chosen root; that is not this Maxwell symbol. The full interface, background-dependent coupling, auxiliary modes and derivative scale are genuine research questions. A spatial geometric analogy alone cannot choose them.

## 3. Recursive geometry versus recursive response

Plate 04 gives a second, independent exact construction. The trisection of a cube edge leads to the Schur spectral map $z^3-4z$, and the loss of an axial coordinate gives a rank-one correction $vv^T/z$. These are ideal witnesses for the distinction in GFD between a fixed geometry and the boundary response registered by a closure. Subdivision of triangular faces in plate 06 gives the count $4^d$, but it is not the same graph or decimation rule. Proof 26's invariant grades $1,4,16$ are retained in their own space; no automatic identification with edge-space dimensions is made.

![Spectral decimation](figures/11-spectral-decimation.svg)

## 4. Localized inventory and recruitment

The previous native filtered cycle lift has a precise metric: $T_\omega^\dagger T_\omega=-2r'(\omega)I$ **on the cycle space**. We reran all 224 constructed layer eigenvectors at fourteen frequencies, including empty exterior cells. The metric makes cycle overlap and phase calculations independent of arbitrary normalization. Phase-conjugate states have the same scalar intensities but opposite currents. This clarifies why geometric envelopes cannot determine signed electric charge, axial circulation, or energy transfer. The twelve-direction calculation also shows that the apparent planar dodecagon has unequal native radii; sixth-order spatial anisotropy survives despite isotropic second and fourth moments in that plane.

## 5. Proposed next mathematical investigations

1. Project the full Flower interface into $U$ on a consistent six-edge record; compute the momentum-dependent coupling between polar and axial triplets. The native address-to-edge read must be derived or explicitly chosen and compared with alternatives.
2. Investigate the dynamic Schur kernel on nested cycle patches, retaining the axial hidden-coordinate residue. Compare to recursive settlement and boundary registration without assuming a determinant response.
3. Explore phase-sensitive overlap matrices for threefold and sixfold motifs. Calculate the contribution of a genuine triple intersection independently of pair sums. Compare against the native geometry-weighted overlap, rather than fitting circular templates to the field.
4. Continue nonlinear mode evolution with the inherited nonlinear vortex law. Record whether the localized cycle subspace survives, leaks or reorganizes; do not impose localization.

All proposed next investigations are tasks, not claims of completed physical derivations.


## Consolidated continuation

The full flywheel and radial algebra is now integrated into [Chapter 10](chapters/10-eightfold-collective-flywheel.md) and [Chapter 11](chapters/11-radial-vortex-recruitment.md). The [twelve-direction settlement study](studies/twelve-direction-settlement/README.md) establishes a geometric intersection with Proof 27: a shared tetrahedral gradient norm yields a conservative nonlinear FCC operator. It does not derive the constitutive law from the native Hamiltonian. The [model dictionary](MODEL_DICTIONARY.md) distinguishes physical and model variables.
