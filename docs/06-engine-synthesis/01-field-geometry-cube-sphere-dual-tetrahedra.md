# Field geometry: cube, sphere and dual tetrahedra

*GFD engine synthesis · Research note 01 · Historical DFP + current GFD*

![Field geometry: cube, sphere and dual tetrahedra](../diagrams/engine-synthesis/01-field-geometry.svg)

## Geometric architecture

The original DFP definitions distinguish the cube address system from the geometric field object. The eight sign vectors $(\pm1,\pm1,\pm1)$ split into two regular tetrahedra by parity. With the original binary convention, TetA has vertices $\{1,2,4,7\}$ and TetB $\{0,3,5,6\}$. Bit complement $7-v$ reverses the sign vector. Both chamber centroids coincide at the Field Origin $O$. The four body diagonals intersect there. These are exact Euclidean identities [T]. The cube is not an extra physical wall.

For the unit directions $n_i=s_i/\sqrt3$ in one tetrahedral star, $\sum n_i=0$, $\sum n_in_i^T=4I/3$, and $n_i\cdot n_j=-1/3$ for distinct directions. Their common circumsphere has radius $R$; the face inradius is $R/3$. The two tetrahedra intersect in the central octahedron (in sign coordinates its six vertices are $\pm e_i$). Its eight triangular core faces support the later eight-ring vortex model. The centre itself is not an eighth or ninth external neighbour.

The complete stellated geometry has octahedral symmetry when chamber labels are ignored. Inversion exchanges chambers; the order-three permutation of coordinates fixes the 000–111 body diagonal. Choosing a TIME face reduces the relevant symmetry. A geometric label does not by itself establish a physically privileged clock direction. The symmetry tests are useful because any proposed physical coupling should state which subgroup it preserves.

## Synthesis and next experiment

Construct the exact 4×3 direction frame, enumerate all 48 signed permutation matrices, and separate chamber-preserving transformations from chamber exchanges. On the same coordinates compare sphere tangency, corner-origin overlap and face-bisector overlap. Require a unique directed-port assignment and test reciprocity. A geometric isometry, not a claim of physical rigidity or rotation, is the invariant to preserve.

**Boundary:** minimum simplex closure does not prove that physical spacetime has exactly four discrete neighbours. The sphere is an envelope hypothesis, not a measured electron boundary. See the [modern Flower lattice](../../research/hadamard-null-cone-vortex-flywheel/HADAMARD_FLOWER_LATTICE.md).

## Proof alignment — November 2026

The proof catalogue now settles part of what this note treats as open. Engine tests and proofs are different kinds of evidence: a historical `PASS` checks the engine against its own criteria, while a proof package establishes a statement under stated premises, often machine-checked in Lean.

| Established | Proof |
|---|---|
| The chambers are not only an address convention. A tetrad's legs drawn in three dimensions are **forced** to the regular tetrahedron, and $D=K-1=3$ is the only dimension with exactly one shape. | [forced tetrahedral frame](../../proofs/forced-tetrahedral-frame/) |
| Exactly two of the sixteen half-space selections are bounded, TetA and TetB. Their intersection is the octahedron $\lvert x\rvert +\lvert y\rvert +\lvert z\rvert \le1$, the core used for the eight-ring model. | [half space two bounded regions](../../proofs/half-space-two-bounded-regions/) |
| The two chambers are the parity classes $xyz=\pm1$, and $\mathrm{Sym}(S)=\mathrm{Sym}(\mathrm{TetA})\times\{\pm I\}$, which answers the chamber-preserving versus chamber-exchanging split proposed above. | [gram matrix tetrad equation](../../proofs/gram-matrix-tetrad-equation/) |
| A cube simplex bordered by ones is exactly a Hadamard matrix, and a simplex with its parity image fills the cube only at $D=3$. | [hadamard cube frame](../../proofs/hadamard-cube-frame/) |

## Historical test traceability

The following 8 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_stellated_octahedron_geometry.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/geometry/test_stellated_octahedron_geometry.py): `StellatedOctahedronGeometry`.
- [test_body_diagonal_convergence.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/geometry/test_body_diagonal_convergence.py): `BodyDiagonalConvergence`.
- [test_stellated_octahedron_symmetries.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/geometry/test_stellated_octahedron_symmetries.py): `InversionSelfInverse`, `InversionSwapsTetrahedra`, `Rotation3FoldOrder3`, `Rotation3FoldPreservesTetrahedra`, `SymmetryGroupSize`, `TimeFaceInversionSymmetry`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
