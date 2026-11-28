# The 28 Geometric Elements

> **Visual research edition** · DOC-11 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/09-twenty-eight-geometric-elements.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![The 28 Geometric Elements — explanatory diagram](../diagrams/01-foundations/09-twenty-eight-geometric-elements.svg)

## Define what is being counted

The two original tetrahedral scaffolds have 8 vertices, 12 edges and 8 faces. Their inventory sum is $8+12+8=28$. This is a count of the two unrefined chamber complexes, not the boundary f-vector of the geometric union after intersections are resolved. The cube adds a coordinate scaffold; the sphere adds an envelope; neither should be silently counted as another chamber.

The structural arithmetic can be written as $K(K+D)=4(4+3)=28$ for $K=4,D=3$. The historical page also compares the count to seven bimetric degrees of freedom (two massless plus five massive modes, when the specified ghost-free theory applies). Equal integers do not prove a dynamical correspondence: a mapping must account for gauge redundancy, canonical variables and constraints.

## Use the inventory as an audit tool

Track the 8 outer vertices, 12 chamber edges, 8 original faces, 32 first-level face tiles and 4 origin coordinates separately. The H36 amplitude model uses 32+4, not 28 physical amplitudes. The 64-address Walsh construction uses another explicitly defined address space. These counts are compatible because they count different things.

The proposed $1/28$ contribution to the inverse fine-structure constant is a numerical correspondence until an independent spectral or dynamical rule selects this inventory and reciprocal weight. See [Fine Structure Constant](../03-fundamental-constants/01-fine-structure-constant-alpha.md).

## Formal proof foundations — November 2026

The 28-count is a geometric inventory of the two tetrahedral boundaries before subdividing their intersections. The connection results go further: 24 torsion components form a regular S4 representation and the 64-component connection splits into 40 symmetric and 24 antisymmetric slots. Proof 23 constructs a graded A4 map from the 64 paired addresses to those slots and proves the S4 obstruction. These are representation-theoretic statements, not a numerical identification of 28 with independent physical degrees of freedom.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [torsion regular representation](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/torsion-regular-representation/) | 36 | The 24 torsion slots carry the regular S4 representation; sign occurs once, absent in Christoffel sector. |
| [gram matrix tetrad equation](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/gram-matrix-tetrad-equation/) | 76 + Lean | Self Gram is root-blind; cross Gram changes sign. G=4I-J; parity flips orientation; torsion distinguishes root-sensitive connection information. |
| [recursive triforce closure](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-triforce-closure/) | 214 + Lean | Proof 23: canonical midpoint lattice admits full depth two, 64 paired addresses, 40/24 pointing parity and explicit A4-equivariant graded connection map, S4 obstruction. |

## Research continuity

Related engine synthesis: **Field geometry; coupling hierarchy; alpha**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/09-twenty-eight-geometric-elements.md) · Git blob `da55075d1a77a8fd95296d65e52d863f3c9e7e74`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/09-twenty-eight-geometric-elements.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

### What We Have Counted So Far

The pages leading here have built the stellated octahedron piece by piece. Before asking what comes next, it is worth seeing what we have already counted, because every number so far came from the geometry of the gravitational field envelope.

| What we counted | Value | Where it came from |
|---|---|---|
| Spatial dimensions | D = 3 | Uniqueness: 2(D+1) = 2^D has one solution |
| Faces per field chamber | K = 4 | Simplex theorem: D+1 faces enclose volume in D dimensions |
| Binary vertex states | 2^D = 8 | Cube vertices that host the two tetrahedra |
| Faces: spatial + temporal | 3 + 1 | Face structure of each tetrahedral field chamber |
| Sub channels per face | 4 | Medial triangle subdivision when TetB penetrates TetA |
| Coupling channels | K^2 = 16 | 4 faces x 4 sub channels per field chamber |
| Intrinsic spin | hbar/2 | Temporal fraction (2/8) x total angular momentum (2hbar) |

Every entry in this table is derived from K = 4 and D = 3. Nothing is fitted. But notice what the table does not yet include: a complete inventory of the geometry itself. We have counted faces and sub channels because those are what carry field coupling. We have not yet asked the more basic question: how many distinct geometric features does the gravitational field envelope contain in total?
### The Language of Counting

In combinatorial topology, any object built from vertices, edges, and faces is described by its f vector, the tuple (f0, f1, f2) that records how many simplices of each dimension the object contains. A vertex is a 0 simplex: a point, carrying no extension. An edge is a 1 simplex: a line segment joining two vertices. A triangular face is a 2 simplex: a surface bounded by three edges.

The f vector is a complete combinatorial inventory. It tells you what the object is made of without reference to coordinates, scale, or orientation. Two objects with the same f vector have the same combinatorial architecture, regardless of how they are situated in space. The components of the f vector are constrained by the Euler characteristic chi = f0 - f1 + f2, a topological invariant that Euler proved in 1758 equals 2 for any convex polyhedron and depends only on the global shape of the surface, not on how finely it is triangulated.

The total simplex count f0 + f1 + f2 is the total number of distinct geometric elements. For an arbitrary triangulation, this sum depends on how you choose to subdivide. But for the stellated octahedron, the triangulation is not chosen, it is fixed by the symmetry of the binary parity partition. The two tetrahedra are canonical. Their vertices, edges, and faces are determined by K and D alone. The total simplex count is therefore a structural constant of the gravitational field envelope, not an artefact of convention.

### The Count

The f vector of the stellated octahedron is (8, 12, 8).

**Vertices (f0 = 8).** The eight corners of the cube. Four belong to TetA, four to TetB, paired along body diagonals through the Field Origin. These are the binary state space {0,1}^3.

**Edges (f1 = 12).** Each tetrahedron is a complete graph on four vertices, giving C(4,2) = 6 edges per chamber. Two chambers give 12 edges, all of equal length. In tetrad gravity, the 6 edges per tetrahedron correspond to the 6 generators of the Lorentz group SO(3,1), the spin connection that describes how the gravitational frame rotates from point to point.

**Faces (f2 = 8).** Four per field chamber. Two temporal (pointing inward toward the Field Origin), six spatial (pointing outward). These are the active coupling channels through which all gravitational field information flows.

The total: f0 + f1 + f2 = 8 + 12 + 8 = **28**.

### Why 28 Appears Three Times

Twenty eight as a geometric count would be a curiosity. What makes it significant is that three independent countings converge on the same number.

**Counting 1, Geometric.** V + E + F = 8 + 12 + 8 = 28. This is the f vector sum: every vertex, every edge, every face of the stellated octahedron.

**Counting 2, Algebraic.** K x (K + D) = 4 x 7 = 28. This identity holds for the compound of two simplices in three dimensions. The face count per chamber multiplied by the total parameter count (faces plus dimensions) equals the geometric element count. The scaffold and the coupling structure are the same object counted from different perspectives.

**Counting 3, Dynamical.** Ghost free bimetric gravity has 7 propagating degrees of freedom: 2 from a massless graviton plus 5 from a massive graviton. Each of these 7 modes couples through all K = 4 tetrahedral faces: 7 x 4 = 28 mode face couplings. The dynamical content of the gravitational field and the structural elements of its topology are the same 28.

Three directions, geometric, algebraic, dynamical, one number. This triple convergence means the stellated octahedron is not a convenient picture of the gravitational field. Its element count is the coupling architecture of gravity itself. Every vertex, every edge, every face plays a structural role. Nothing is decorative. Nothing is redundant.

This number will return. When we reach the fine structure constant, the most precisely measured quantity in all of physics, the geometric element count of the stellated octahedron will appear in its decimal expansion: 1/alpha = 137 + 1/28. Twenty eight is not just the inventory of a shape. It is woven into the constants of nature.
