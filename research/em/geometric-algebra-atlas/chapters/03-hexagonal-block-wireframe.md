# Plate 03 — Hexagonal block wireframe

[Atlas index](../README.md) · [Editable SVG](../figures/03-hexagonal-block-wireframe.svg)

![Idealized vector construction](../figures/03-hexagonal-block-wireframe.svg)

## Geometric reading
A hexagonal frame encloses an angular, stepped, block-like structure with three-dimensional visual cues. The exact interior connectivity is ambiguous; the plate reconstructs the stepped silhouette with a central isometric cube candidate. It is not a claim that every interior segment is an edge of a cube.

## Algebraic intersection
In the $[111]$ projection, the positive-coordinate faces of $[-1,1]^3$ project into three rhombi. Each side is $2\sqrt{2/3}$, the two generating side vectors have mutual cosine $-1/2$, and each area is $4/\sqrt3$. Their sum $4\sqrt3$ equals the area of the outer regular hexagon, whose radius is $\sqrt{8/3}$. The three faces can therefore appear as a filled hexagonal block without three independent spatial chambers.

In the eight-corner GFD Walsh dictionary, let $X_i$ flip bit $i$ and $A_1=X_1+X_2+X_3$. Since the flips commute, the eigenvalues are $3-2|b|$ on Walsh character $\chi_b$, with multiplicities $1,3,3,1$. The antipodal pair maps to the same planar coordinate, but the two associated vectors in the eight-dimensional space remain independent. The omitted depth is an algebraic degree of freedom, not evidence that it is time or TetB's physical location.

A useful extension is to distinguish the visible surface graph (three rhombi and only three centre spokes) from the all-edge projection (six spokes) and from the actual cube graph. They have different adjacency matrices. Plate 04 develops the exact Schur complement needed to restore a hidden coordinate. Reconstructing the actual stepped pattern would require segment correspondences and rectification of the supplied view.

**Verification:** `test_03_cube_projection_area_and_hidden_coordinate`, `test_05_axial_quotient_schur`.

## Further algebra and relation to GFD

**Each cube face carries one edge of each tetrahedron [T].** Every face of the cube has two diagonals. One joins two TetA corners and is an edge of TetA; the other joins two TetB corners and is an edge of TetB. They cross at right angles at the centre of the face. In the Clifford labels, the link between the ends of each diagonal is the face's own bivector: $e_{23}$ for the two faces normal to $x$, $e_{13}$ for $y$, $e_{12}$ for $z$. So the six faces correspond one to one to the six edges of TetA, and to the six edges of TetB, and opposite faces correspond to opposite edges, which share one axis.

**Relation to GFD.** The three rhombi this plate shows are three planes of rotation, $e_{23}$, $e_{13}$ and $e_{12}$: the three components of $\mathbf B$ in the cube's algebra. Each holds one edge of each tetrahedron. This places [Plate 07](07-twelve-direction-junction.md)'s edge field on the cube: the six edges of a tetrahedron, which carry one field $F$, are the six faces of the cube that encloses it. The hidden three faces are the same three planes seen from the other side.

**Vortex reading.** A bivector is a plane of rotation, so each face is one plane of circulation, crossed by one edge of each tetrahedron.

**Test:** `test_03_faces_hold_one_edge_of_each_tetrahedron`.

See [source register](../SOURCES.md) for the inherited mathematical context.
