# The Stellated Octahedron

> **Visual research edition** · DOC-12 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/10-stellated-octahedron.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![The Stellated Octahedron — explanatory diagram](../diagrams/01-foundations/10-stellated-octahedron.svg)

## An explicit half-space model

Use four sign vectors $\mathbf s_i$ with product +1. In cube units one chamber is $T_A=\{\mathbf p:\mathbf s_i\cdot\mathbf p\ge-1\ \forall i\}$ and the complementary chamber is $T_B=-T_A$. Their intersection satisfies $|\mathbf s_i\cdot\mathbf p|\le1$ for all four directions, equivalent to $|p_x|+|p_y|+|p_z|\le1$. Its six vertices are $\pm\mathbf e_x,\pm\mathbf e_y,\pm\mathbf e_z$.

The circumradius is $\sqrt3$ in these units, while each original tetrahedral face is $1/\sqrt3$ from the origin. The face centroid is one-third of the radial distance to its opposite complementary vertex, not the vertex itself. The octahedral core, the point origin and the original chamber faces have distinct geometric roles.

## Why this geometry is useful

The tetrahedral frame resolves one common and three contrast coordinates. The octahedral core supplies eight triangular faces for candidate circulation modes, and the medial triangles supply a concrete channel basis. This connects the visual compound to the H36 model rather than requiring a new geometry for every physical effect.

The sphere is a candidate radial envelope, not a proof that all coupling occurs on its surface. A matched face interface can be studied with exact area-overlap kernels. The original article's point-sampling visualization is useful; the half-space inequalities give a reproducible analytic definition against which to check it.

## Formal proof foundations — November 2026

The regular octahedron is exactly the intersection of the two bounded chambers. The vortex theorem establishes stationary circulating branches on specified symmetric graphs and gives their core current. Proofs 24 and 25 reconstruct the common tetrahedral frame and core incidence from different realizations, with rigidity bounds. Thus the geometry and circulation mathematics are established, while the physical mechanism choosing that geometry remains open.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [half space two bounded regions](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/half-space-two-bounded-regions/) | 29 + Lean | Exactly two of sixteen half-space choices are bounded; their intersection is the regular octahedron and each face has a central and three corner channels. |
| [hadamard cube frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/hadamard-cube-frame/) | 25 + Lean | The bordered sign simplex is Hadamard; closure and isotropy follow. A simplex and its parity partner exhaust the cube only in D=3; W8 factors into parity and frame. |
| [vortices of the stellated octahedron](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/vortices-of-the-stellated-octahedron/) | 81 | For specified symmetric graphs, exact winding eigenstates, core circulation and interlacing; Triforce winding branches. |
| [flywheel tetrad geometry](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/flywheel-tetrad-geometry/) | 65 + Lean | Proof 24: common cycle and row-closed tetrahedral Gram, orientation-aware isometry, core 3+2 and current reconstruction. |
| [tetrad flywheel convergence](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-flywheel-convergence/) | 297 + Lean | Proof 25: five common frame realizations, unique path-independent partial isometries, intrinsic dual-solid reconstruction and sharp rigidity bounds. |

## Research continuity

Related engine synthesis: **Field geometry; H36; recursive Triforce**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/10-stellated-octahedron.md) · Git blob `a081a0e73e755274e27519acc3ae36671865f62a`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/10-stellated-octahedron.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

The previous nine pages constructed the gravitational field envelope piece by piece: field closure selected the simplex, the simplex fixed K = 4 and D = 3, the dual chamber requirement doubled the structure, and the 28 geometric elements catalogued every component. This page presents the complete object.
![Figure 1, Stellated octahedron](assets/stellated_octahedron.png)

Figure 1. The dual tetrahedral field chamber. Four million points are sampled uniformly in local frame coordinates and tested against the half space inequalities $L_i(p)$ defined in the text. Points that satisfy the TetA bounds are shown in cyan, those satisfying TetB in red, and those inside both, the shared octahedral Field Origin, in gold. No mesh or curve fitting is used. Each face of TetA is subdivided into three exposed corners and one inverted core where the opposing vertex penetrates, giving $4 \times 4 = 16$ geometric channels.

Two tetrahedra, interlocked, sharing a single centre. One points up, one points down. Every vertex of one sits at the centre of a face of the other. The blue field chamber and the gold field chamber interpenetrate completely, coupled at the Field Origin where both meet. This is the stellated octahedron, and it is the topology of the gravitational field at every point in spacetime.

### What You Are Looking At

A tetrad is a set of four vector fields. In the local orthonormal frame, the spatial components of a regular tetrad point along four directions: the four face normals of a tetrahedron. These directions can be written as four linear projections of the local coordinates:

$$
v_1 = x + y + z, \quad v_2 = x - y - z, \quad v_3 = -x + y - z, \quad v_4 = -x - y + z
$$

The primary field chamber (TetA) is the region where all four projections are bounded:

$$
\text{TetA}: \quad \max(v_1, v_2, v_3, v_4) \leq 1
$$

The inverted dual (TetB) satisfies the opposite inequality:

$$
\text{TetB}: \quad \max(-v_1, -v_2, -v_3, -v_4) \leq 1
$$

Their intersection is the central octahedral region, the Field Origin. Their union is the stellated octahedron.

These three elements, a tetrad, its dual, and the coupling point where they meet, are not new theoretical postulates. They are implicit in every tetrad-based formulation of bimetric gravity. What has not previously been extracted is the consequence of their combinatorial geometry.

Figure 1 shows the result of evaluating these half-space inequalities at four million randomly sampled points in local frame coordinates. No mesh is constructed; the geometry emerges from the boundaries alone. On each face of TetA, the penetration by TetB's opposing vertex subdivides the surface into four sub-regions: three spatial corners and one central inverted core. This $3 + 1$ subdivision, repeated across all four faces, produces exactly $4 \times 4 = 16$ independent boundary channels. The channel count is visible in the figure before it is proven in the derivation.

Eight vertices, four per tetrahedron, split by binary parity into two groups of four. Twelve edges, six per tetrahedron, all the same length, forming the structural skeleton. Eight triangular faces, four per chamber, defining the chamber geometry. Four coupled faces between TetA and TetB carrying the active interaction. And at the centre, the Field Origin, where both chambers meet and all four body diagonals cross. These are the 28 geometric elements catalogued on the previous page, now assembled into one object.
### Why Two Chambers, Not One

A single tetrahedron would satisfy the simplex theorem, four faces enclosing a volume. But a single chamber is not self consistent. Four independent lines of argument, two from textbook physics and two from the modern gravity literature, all require a second tetrahedron with opposite orientation:

**Stability.** A lone tetrahedron has a preferred direction, an apex pointing somewhere. This asymmetry produces a ghost: a field mode with negative kinetic energy that would destabilise the vacuum. A second chamber with opposite orientation cancels the asymmetry.
**Spinor structure.** Fermions require the SL(2,C) double cover of the Lorentz group. Rotate a fermion by 360 degrees and it does not return to its original state; a full 720 degree rotation is needed. Each tetrahedron realises one sheet of the double cover. The stellated octahedron is what makes 720 degree periodicity geometric.
**Chirality.** Ashtekar's formulation decomposes gravity into self dual and anti self dual halves, left handed and right handed components that cannot be superimposed. Full field closure requires both. Each half corresponds to one chamber. (Ashtekar, 1986)
**Bimetric gravity.** Hassan and Rosen ghost free theory requires two dynamical metrics, each decomposed into its own tetrad field: $g = E^{T}\eta E$ and $f = L^{T}\eta L$. The spatial triad of each tetrad can be interpreted as a tetrahedral frame. Two tetrads, two tetrahedra, coupled through a single interaction potential with five coefficients $\beta_0$ through $\beta_4$. The stellated octahedron is the geometric picture this structure suggests when drawn.
No other arrangement satisfies all four requirements simultaneously. Tetrahedra placed side by side break the central symmetry. Tetrahedra sharing an apex fail to provide the full spinor doubling. Only two tetrahedra of opposite orientation sharing a common centre, the stellated octahedron, has both the dual structure needed for stability and the shared coupling point needed for bimetric interaction. The structure is not chosen. It is required.
### The Complete Inventory

| Element | Count | Physical identity |
|---|---|---|
| Vertices | 8 = 2^D | Binary state space {0,1}^3 |
| Edges | 12 = 2 x C(K,2) | Lorentz generators / spin connection |
| Faces | 8 = 2K | Geometric chamber faces, 4 per chamber |
| Coupled faces | 4 = K | Active TetA TetB face couplings |
| Temporal | 2 | Point inward toward Field Origin |
| Spatial | 6 | Point outward into space |
| Sub channels | 16 = K^2 | 4 per coupled face |
| Body diagonals | 4 = K | Coupling axes through Field Origin |
| Field Origin | 1 | Centre where both chambers meet |
| **Total elements** | **28 = V+E+F** | **K(K+D) = 4 x 7** |

Everything in this table is determined by two integers: K = 4 and D = 3. Those two integers are themselves determined by a single equation: 2(D+1) = 2^D. One equation, one geometry, zero free parameters.
### What Comes Next

The Foundations section is complete. You now hold the full geometry of the gravitational field envelope, its vertices, edges, faces, sub channels, coupling axes, spin, and the characteristic scale where the two chambers balance. Nothing has been fitted to data. Everything follows from field closure in three spatial dimensions.

The Gravitation section reads this geometry. The coupling polynomial f(K, s) = 1 + Ks + K^2 will encode how deeply the field couples at each structural level. The constitutive law mu(x) = x/(x+1) will emerge as normalised capacity. The scalar tensor action will provide the covariant field equations. And the predictions, the gravitational constant, the fine structure constant, galactic rotation curves, will follow from the same 28 elements you have just counted, with nothing added and nothing adjusted.

### References

Ashtekar, A. (1986). New Variables for Classical and Quantum Gravity. Phys. Rev. Lett. 57, 2244.
