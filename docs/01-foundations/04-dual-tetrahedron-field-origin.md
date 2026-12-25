# Dual Tetrahedron and Field Origin

> **Visual research edition** · DOC-06 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/04-dual-tetrahedron-field-origin.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![Dual Tetrahedron and Field Origin — explanatory diagram](../diagrams/01-foundations/04-dual-tetrahedron-field-origin.svg)

**In one paragraph.** One tetrahedron is not the whole frame. The second chamber is not postulated; two independent theorems derive it. The tetrad equation has exactly two roots, exchanged by spatial parity. Read as half-spaces, exactly two of sixteen regions close. Both routes give the same pair: **TetA** and **TetB**, interlocking as the stellated octahedron inside a cube. They meet in the **Field Origin**, the octahedral core they share, centred on the point where the cube's four body diagonals cross.

## Why there are two chambers

The original page gathers five formalisms that each, in their own language, point to a doubled structure. They are spinor chirality, Hassan–Rosen bimetric gravity, Ashtekar's self-dual and anti-self-dual split, the $SL(2,\mathbb C)$ double cover, and single-sector ghost analysis. The proofs now go further and derive the pair from the tetrad itself:

- **Route 1, half-spaces.** The four leg directions satisfy one relation, $\sum v_a=0$. Of the $2^4=16$ choices of half-space $\pm v_a\cdot\mathbf x\le1$, a region is bounded **exactly when all four signs agree**. So exactly two close, TetA and its parity image TetB. All fourteen mixed choices escape along an explicit ray.
- **Route 2, the equation's roots.** $g=e^T\eta e$ fixes only $(\det e)^2$, so the solution set has exactly two components, one for each root. Spatial parity carries one root to the other, because three is odd, and maps TetA onto TetB. The metric sees only $(\det e)^2$, so it cannot tell them apart.

Neither route assumes the other; the Lean formalisations join them and prove that parity maps Route 1's TetA onto its TetB.

## The geometry, built directly

Take the eight cube corners $\mathbf s\in\{-1,+1\}^3$ with 3-bit addresses $000$–$111$. Split them by the sign of $s_xs_ys_z$, equivalently by the parity of the number of 1-bits:

| Chamber | Addresses | Corners |
|---|---|---|
| TetA, upright | 1, 2, 4, 7 (odd popcount) | $s_xs_ys_z=+1$, apex $(1,1,1)$ |
| TetB, inverted | 0, 3, 5, 6 (even popcount) | $s_xs_ys_z=-1$, apex $(-1,-1,-1)$ |

Within each set every pair of corners differs in exactly two bits, so every pair has dot product $-1$ and separation $2\sqrt2$. Both tetrahedra are regular, they share no corner, edge or face, and inversion $\mathbf s\mapsto-\mathbf s$ (address $v\mapsto7-v$) exchanges them. The Gram proof sharpens this. The two roots differ by a unique orthogonal map, $-I$, so the symmetry of the compound is $\mathrm{Sym}(\mathrm{TetA})\times\{\pm I\}$. Self-coupling data are root-blind, while cross-coupling reverses every sign.

## The Field Origin

The four body diagonals ($000$–$111$, $001$–$110$, $010$–$101$, $011$–$100$) cross at the centre $O$. Both chambers' centroids sit there. Around $O$ the two convex tetrahedra overlap in the regular octahedron $|x|+|y|+|z|\le1$. GFD calls this shared core the **Field Origin**: the one region where both chambers are present at once and where they couple. Two objects should be kept apart: the point $O$, and the octahedral volume around it.

Later proofs show the Field Origin doing real work, not only marking a centre:

- In the [vortex proof](../../proofs/vortices-of-the-stellated-octahedron/), TetA and TetB couple only through the central octahedron. Circulation runs through the Field Origin, around its empty centre. Remove the octahedron and nothing circulates on that graph.
- In the [tug-of-war proof](../../proofs/constitutive-law-tug-of-war/), a single coupling knot at the centre is exactly what makes the field split into a clean share $\mu=x/(1+x)$.
- In the coupling polynomial, the Field Origin is the middle state $s=0$, $f=17$, between TetA (21) and TetB (13).

## Structural inventory

| Quantity | Expression | Value |
|---|---|---|
| Faces per tetrahedron | $K$ | 4 |
| Corners (both chambers) | $2^D$ | 8 |
| Edges (both chambers) | $K\times D$ | 12 |
| Edges plus the shared origin | $KD+1$ | 13 |
| Face-to-face coupling channels | $K^2$ | 16 |
| Face channels per chamber (core + three corners per face) | $4\times4$ | 16 |

The 13 recurs as the TetB value of the coupling polynomial, and the 16 as its $K^2$ term.

## What is established and what is interpretation

The compound, its symmetry, the two-root origin of TetB and the octahedral core are theorems. What GFD adds is a physical reading. TetA is the observable spacetime sector. TetB is the interior sector, reached through the Field Origin and never seen directly. The Field Origin is the coupling interface. TetB is not reversed time. The [H36 resonance model](../06-engine-synthesis/06-native-h36-resonance-and-hadamard-junction.md) assigns four origin coordinates and 32 tile amplitudes as a concrete setting in which to test that coupling.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [half space two bounded regions](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/half-space-two-bounded-regions/) | 29 + Lean | Exactly two of sixteen half-space selections are bounded, TetA and TetB. Their intersection is the regular octahedron, their union the stellated octahedron. Each face has a core and three corner channels. |
| [tetrad scheme two bounded regions](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-scheme-two-bounded-regions/) | 39 + Lean | The tetrad equation has exactly two root components, neither splitting over $\mathbb C$. Spatial parity exchanges them because three is odd, mapping TetA onto TetB. Keeping one root is a convention. |
| [gram matrix tetrad equation](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/gram-matrix-tetrad-equation/) | 76 + Lean | Self-coupling is root-blind and cross-coupling reverses sign. $M^TM=4I-J$. The roots differ by $-I$ and are the parity classes $xyz=\pm1$. The 24 torsion components are the only place a metric connection can tell the roots apart. |
| [tetrad flywheel convergence](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-flywheel-convergence/) | 297 + Lean | Proof 25: five closure-frame realizations share one Gram matrix, joined by unique path-independent isometries, with intrinsic reconstruction of the dual tetrahedra. |

## Research continuity

Related engine synthesis: **Field geometry; complementary addressing; H36**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/04-dual-tetrahedron-field-origin.md) · Git blob `9ea589f2bc70c8d8dd9f735c6dfa620a31494f79`.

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
