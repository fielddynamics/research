# Dual Tetrahedron and Field Origin

> **Visual research edition** · DOC-06 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/04-dual-tetrahedron-field-origin.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![Dual Tetrahedron and Field Origin — explanatory diagram](../diagrams/01-foundations/04-dual-tetrahedron-field-origin.svg)

## Construct the geometry directly

Take the eight cube addresses $\mathbf s\in\{-1,+1\}^3$. Partition by the sign of $s_xs_ys_z$. In the DFP binary convention, TetA contains $\{1,2,4,7\}$ and TetB contains $\{0,3,5,6\}$. Every pair of distinct vertices in either set has dot product $-1$ and separation $2\sqrt2$. The two tetrahedra are regular and related by spatial inversion.

The address complement is $v\mapsto7-v$ or $\mathbf s\mapsto-\mathbf s$. Both centroids lie at $O=(0,0,0)$, and the four body diagonals meet there. The two convex tetrahedra intersect in the octahedron $|x|+|y|+|z|\le1$. The shared **point** $O$ and shared **volume** are distinct objects.

| Inventory | Count |
|---|---:|
| Chamber vertices | 8 |
| Original chamber edges | 12 |
| Original chamber faces | 8 |
| Paired face labels | 4 |
| Face channels per chamber | 16 |

The symmetry of this compound is exact. Interpreting TetB as a nonspatial interior sector and the Field Origin as a nonlinear resonance interface is a GFD model hypothesis. Bimetric and spinor formalisms provide useful language but do not require this particular Euclidean compound. The H36 candidate assigns four origin coordinates and 32 tile amplitudes; it is a concrete setting for testing the proposed interaction.

## Formal proof foundations — November 2026

Two independent routes are established: the half-space proof finds precisely two bounded selections and the scheme proof finds two determinant-root components exchanged by spatial parity. The Gram proof connects the roots through an explicit orientation change and identifies root-blind self data. Proof 25 supplies compatible isometries rather than equating objects merely because they have the same count.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [half space two bounded regions](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/half-space-two-bounded-regions/) | 29 + Lean | Exactly two of sixteen half-space choices are bounded; their intersection is the regular octahedron and each face has a central and three corner channels. |
| [tetrad scheme two bounded regions](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-scheme-two-bounded-regions/) | 39 + Lean | The tetrad equation has two determinant-root components over C; parity exchanges the roots in three spatial dimensions. |
| [gram matrix tetrad equation](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/gram-matrix-tetrad-equation/) | 76 + Lean | Self Gram is root-blind; cross Gram changes sign. G=4I-J; parity flips orientation; torsion distinguishes root-sensitive connection information. |
| [tetrad flywheel convergence](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-flywheel-convergence/) | 297 + Lean | Proof 25: five common frame realizations, unique path-independent partial isometries, intrinsic dual-solid reconstruction and sharp rigidity bounds. |

## Research continuity

Related engine synthesis: **Field geometry; complementary addressing; H36**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/04-dual-tetrahedron-field-origin.md) · Git blob `9ea589f2bc70c8d8dd9f735c6dfa620a31494f79`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/04-dual-tetrahedron-field-origin.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

The previous page established that field closure in three dimensions requires four faces, and that four faces form a tetrahedron, the simplest solid enclosing volume. This is a single field chamber: the minimal local unit of the gravitational field.
A single field chamber is not enough.

Think of a single tetrahedron sitting in space. It has four faces, four vertices, and it encloses a volume. But it also has an orientation: its apex points in a definite direction. Flip it upside down, and you get a different tetrahedron pointing the other way. A gravitational field that only knew about one orientation would be incomplete. It would distinguish between "up" and "down" at the most fundamental level, and gravity does not do this. The gravitational field couples to mass regardless of orientation. It must be symmetric under spatial inversion.

This is not a new requirement. In tetrad gravity, the local frame must support both chiralities of matter (left handed and right handed fermions). In bimetric gravity, Hassan and Rosen showed that a consistent theory requires two interacting tetrads. In loop quantum gravity, Ashtekar's variables decompose the gravitational field into self dual and anti self dual sectors. (Ashtekar, 1986) Each formalism arrives at the same conclusion through different reasoning: the gravitational field requires two field chambers, not one.

| Formalism | What requires two chambers | Source |
|---|---|---|
| Tetrad gravity | Fermion coupling requires both chiralities | Einstein (1928); Cartan (1922); Weyl (1929) |
| Bimetric gravity | Ghost-freedom requires two interacting tetrads | Hassan and Rosen (2012) |
| Loop Quantum Gravity | Ashtekar variables split into self dual and anti self dual | Ashtekar (1986) |
| Spinor theory | SL(2,C) double cover of the Lorentz group | Penrose and Rindler (1984) |
| Stability analysis | Single chamber field has a ghost mode (negative energy) | Boulware and Deser (1972) |

Five independent arguments. One conclusion. The gravitational field has two chambers.
### The Parity Partition

In this framework, the second field chamber is not postulated. It emerges from binary arithmetic.

The uniqueness equation gave us a cube with 8 vertices. Each vertex has a 3 bit binary address, 000 through 111, encoding its position along three spatial axes. Now count the number of active bits in each address. Vertices with an odd count (1, 2, 4, 7) fall into one group. Vertices with an even count (0, 3, 5, 6) fall into the other. This is the parity partition, and it is forced by the binary encoding itself.

Within each group, every pair of vertices differs in exactly two out of three bit positions. In Cartesian coordinates, this means the four vertices of each group are equally spaced from one another. Each group forms a perfectly regular tetrahedron. The two tetrahedra are vertex disjoint (they share no corners), edge disjoint (they share no edges), and face disjoint (they share no walls). They interlock inside the cube like two hands with interlaced fingers, each one's vertices penetrating the other's faces. The resulting structure is the stellated octahedron.

This geometry was not designed. It was inherited from binary arithmetic in three dimensions. The same equation that fixed d = 3 and k = 4 produces, automatically, a dual field chamber with the complete inversion symmetry that gravity requires.

### The Field Origin

Every vertex of the cube has a partner diagonally opposite: 000 pairs with 111, 001 with 110, 010 with 101, 011 with 100. These four body diagonals all pass through the exact centre of the cube, the single point equidistant from every vertex, where the position vectors of all eight corners cancel to zero.
This point is the Field Origin. It is the unique location of maximal symmetry in the structure, the place where the two field chambers meet face to face and couple. It is not a mathematical convenience. It is a geometric necessity: the only point where the dual field chambers can exchange information without breaking the inversion symmetry that defines them.
At the Field Origin, both field chambers are present simultaneously. Neither dominates. The field is balanced, symmetric, and fully coupled. Moving away from the Field Origin in any direction breaks this balance, one chamber begins to dominate over the other, and the gravitational field acquires a definite character. This is the mechanism by which the field transitions from one regime to another, and it is governed by the coupling structure of the faces where the two chambers interpenetrate.
### The Structural Inventory

Every structural constant of the stellated octahedron reduces to the two integers K = 4 and D = 3:

| Quantity | Expression | Value |
|---|---|---|
| Faces per tetrahedron | K | 4 |
| Vertices (total) | 2^D | 8 |
| Edges (total) | K x D | 12 |
| Structural elements (edges + origin) | K x D + 1 | 13 |
| Coupling channels (face x face) | K^2 | 16 |

Twelve edges, all of uniform length. One shared origin. Thirteen structural elements in total. The number 13 reappears throughout the framework as the coupling denominator, the geometric floor of the field's capacity. The number 16, four faces coupling through four sub channels each, determines the strength of the gravitational interaction between the two chambers.

The stellated octahedron is the complete topology of the gravitational field. The next pages examine what this topology produces: the face structure that gives rise to the (3+1) spacetime decomposition, the coupling channels that determine how the field propagates, and the constitutive law that governs how it responds to mass.

### References

Ashtekar, A. (1986). New Variables for Classical and Quantum Gravity. Phys. Rev. Lett. 57, 2244.
