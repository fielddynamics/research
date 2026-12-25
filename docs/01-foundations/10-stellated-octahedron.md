# The Stellated Octahedron

> **Visual research edition** · DOC-12 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/10-stellated-octahedron.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![The Stellated Octahedron — explanatory diagram](../diagrams/01-foundations/10-stellated-octahedron.svg)

**In one paragraph.** This is the complete object of the Foundations section. Two regular tetrahedra, TetA and TetB, interlock with a shared centre, and they overlap in a regular octahedron, the Field Origin. The figure is not drawn; it is defined by four inequalities, and the proofs derive it by three independent routes:

- the tetrad's legs are forced to a tetrahedron;
- the tetrad equation's two roots are that tetrahedron and its parity image;
- exactly two of sixteen half-space regions close.

Both roots are needed. The second root is not a stylistic addition.

## Defined by four inequalities

Write the four tetrahedral projections of the local frame coordinates:

$$v_1=x+y+z,\quad v_2=x-y-z,\quad v_3=-x+y-z,\quad v_4=-x-y+z,\qquad \textstyle\sum_a v_a=0.$$

$$\text{TetA}:\ \max_a(-v_a)\le1,\qquad \text{TetB}:\ \max_a v_a\le1 .$$

TetA is always the upright tetrahedron, with tips $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$ and its apex at $(1,1,1)$. TetB is its inversion, apex $(-1,-1,-1)$. (The preserved original below prints the two inequalities the other way round.)

Then:

- **Intersection**, the Field Origin: $|v_a|\le1$ for all $a$, which is exactly the regular octahedron $|x|+|y|+|z|\le1$, with vertices $\pm\mathbf e_x,\pm\mathbf e_y,\pm\mathbf e_z$.
- **Union:** the stellated octahedron.
- **Distances:** in these units the tetrahedra's vertices are the cube corners at distance $\sqrt3$, and each face lies at $1/\sqrt3$ from the centre. A TetB vertex pierces a TetA face through that face's centroid, which is one third of the way out to the vertex. The point origin, the octahedral core and the chamber faces are distinct objects with distinct roles.
- **Faces:** each TetA face splits into three exposed corners and one inverted core, giving $4\times4=16$ boundary channels per chamber.

The original page's figure samples four million points against these inequalities, with no mesh. The inequalities are the reproducible analytic definition behind it.

## Why two chambers, proved

The original page gathers four lines of argument for a second, oppositely oriented tetrahedron: stability, spinor double cover, Ashtekar chirality, and Hassan–Rosen bimetric structure. The proofs now establish the second chamber directly:

1. **Forced frame.** The tetrad's legs, drawn in three dimensions, must form a regular tetrahedron. Parity completion gives the stellated octahedron.
2. **Two roots.** The tetrad equation fixes $(\det e)^2$. Its two root components are exchanged by spatial parity, and parity maps TetA onto TetB.
3. **Two bounded regions.** Of the sixteen sign choices in the inequalities above, a region is bounded exactly when all four signs agree. Only TetA and TetB close.
4. **Hadamard.** On the cube $\{\pm1\}^3$ the two tetrahedra are the parity classes $xyz=\pm1$, and only in $D=3$ do a simplex and its parity image fill the cube.

The spinor argument is also now a result. Transporting the frame around the cube's null directions returns spinors with exactly $-1$ ([chiral holonomy](../../proofs/chiral-holonomy-closed-frame/)).

## The complete inventory

| Element | Count | Role |
|---|---:|---|
| Vertices | $8=2^D$ | binary state space $\{0,1\}^3$, two parity classes |
| Edges | $12=2\binom K2$ | six per chamber; matched to the Lorentz generators |
| Faces | $8=2K$ | four per chamber: 1 temporal + 3 spatial relative to a body diagonal |
| Coupled face pairs | $4=K$ | TetA–TetB face couplings through the origin |
| Sub-channels | $16=K^2$ | core + three corners per face |
| Body diagonals | $4=K$ | coupling axes through the Field Origin |
| Field Origin | 1 | the shared octahedral core |
| **$V+E+F$** | **28** | $K(K+D)=4\times7$ |

## What the geometry does

The geometry is the substrate for the dynamics that the next sections develop:

- **Circulation.** For every tetrahedrally symmetric Hamiltonian in which TetA and TetB couple only through the central octahedron, there are exactly three vortices and three antivortices about each axis. Their current runs through the Field Origin around an empty centre. Without the octahedron nothing circulates on that graph ([vortex proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/vortices-of-the-stellated-octahedron/)).
- **Frame reconstruction.** Proofs 24 and 25 show that five closure-frame constructions share one tetrahedral Gram matrix, joined by exact isometries, with intrinsic reconstruction of the dual tetrahedra and the core incidence.
- **Response.** The tetrahedral frame resolves one common and three contrast coordinates. The octahedral core supplies eight triangular faces for circulation modes. The medial triangles supply the channel basis used by the [H36 model](../06-engine-synthesis/06-native-h36-resonance-and-hadamard-junction.md).

The sphere around the figure is a candidate radial envelope. It does not require that all coupling happen on its surface. Exact area-overlap kernels on matched faces are the tool for studying the interface. The open question is the physical mechanism that selects this geometry dynamically, beyond the frame theorems that force it kinematically.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [half space two bounded regions](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/half-space-two-bounded-regions/) | 29 + Lean | Exactly two of sixteen half-space selections are bounded. Intersection: the regular octahedron. Union: the stellated octahedron. Sixteen face channels. |
| [hadamard cube frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/hadamard-cube-frame/) | 25 + Lean | The bordered cube simplex is a Hadamard matrix. Simplex plus parity image fill the cube only in $D=3$, as the two parity classes. The Walsh matrix is parity × frame. |
| [vortices of the stellated octahedron](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/vortices-of-the-stellated-octahedron/) | 81 | Exact vortex/antivortex triples about each axis, with current through the Field Origin, levels interlacing the corner energies, and six Triforce-face vortices per leg. |
| [flywheel tetrad geometry](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/flywheel-tetrad-geometry/) | 65 + Lean | Proof 24: cycle and row-closed frames share the tetrahedral Gram, with an orientation-aware isometry, the core 3+2 split and current reconstruction. |
| [tetrad flywheel convergence](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-flywheel-convergence/) | 297 + Lean | Proof 25: five realizations, unique path-independent partial isometries, intrinsic dual-solid reconstruction, core incidence metric and sharp rigidity bounds. |

## Research continuity

Related engine synthesis: **Field geometry; H36; recursive Triforce**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/10-stellated-octahedron.md) · Git blob `a081a0e73e755274e27519acc3ae36671865f62a`.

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
