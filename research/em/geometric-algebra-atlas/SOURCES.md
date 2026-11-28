# Source register

## Supplied visual references

The following identifiers preserve the relationship between the supplied images and the corresponding idealized vector studies. Source raster pixels are not redistributed; this is an original vector reconstruction, not a tracing or an attribution claim. No image dates, creators or physical provenance were inferred. These reference IDs preserve traceability without implying a physical origin.

| Plate | Reference filename | Reconstruction decision |
|---|---|---|
| 01 | 1795890853751.jpg | Five large star modules and illustrative satellites |
| 02 | 1795890940917.jpg | Dual triangles, cube-like centre, six lobes and paired rings |
| 03 | 1795890971206.jpg | Regularized outer hexagon and stepped interior; exact internal graph uncertain |
| 04 | 1795890980609.jpg | Trisected projected cube candidate |
| 05 | 1795891003226.jpg | Sixfold circular arrangement |
| 06 | 1795891293598.jpg | Three repeated triangular row clusters, curved separator |
| 07 | 1795891307366.jpg | Twelve radial arms, central annulus, three-sector motifs |
| 08 | 1795891350330.jpg | Same visible design as plate 05 |
| 09 | 1795891361091.jpg | Three-face cube and surrounding trefoils; unseen perimeter idealized |
| 10 | 1795893111322.jpg | Eight curved blades, inner annulus, spokes, outer boundary |
| 11 | 1795893122784.jpg | Twelve approximate radial arms; idealized interleaved chains |

## GFD sources

- [`research/gfd_algebra.py`](https://github.com/fielddynamics/research/blob/main/research/gfd_algebra.py): forced Gram matrix, canonical sign frame, parity completion, coupling polynomial and Walsh characters. Previously inspected blob `a9925f19e24fb53340750834b0675fc6deffc644`.
- [Coupling algebra](https://github.com/fielddynamics/research/tree/main/research/coupling-algebra): distance matrices, cube characters, Clifford signs and antipodal relation.
- [Maxwell on the cube](https://github.com/fielddynamics/research/tree/main/research/em/maxwell-on-the-cube): field grades and pseudoscalar duality.
- [Maxwell from the SST action](https://github.com/fielddynamics/research/tree/main/research/em/maxwell-from-the-sst-action): inherited constitutive medium; not rederived here.
- [Stage IX — Coupled Field Origins](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/COUPLED_FIELD_ORIGINS.md): H36 construction. Original verifier blob `4127010d4edc088d815fe71507015a4af6b4be61` previously inspected.
- [Diamond tetrad lattice](https://github.com/fielddynamics/research/tree/main/research/diamond-tetrad-lattice): four active neighbours and twelve second-neighbour displacements.
- [Proof 23](https://github.com/fielddynamics/research/tree/main/proofs/recursive-triforce-closure): four-child recursive Triforce geometry.
- [Proof 26](https://github.com/fielddynamics/research/tree/main/proofs/recursive-field-closure-response): exact Schur susceptibility, threefold address invariants, registration and conditional determinant response.
- Previous local package `gfd_geometric_intersections.zip`: copied `native_h36.py`, `spatial_algebra.py`, `geometry.py` without changes. The current suite retests its cycle metric and lift.

The current atlas extends these algebraic constructions. Neither the original repository's complete suite nor its Lean proofs were rerun in this package.

## Chapters 10–11: additional sources

- [Stage VII sustained flywheel](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md): collective ansatz, weights, current convention.
- [Eight-vortex core flywheel](https://github.com/fielddynamics/research/tree/main/research/vortex-induced-triforce-refinement/core-flywheel): core current and cubic sign read.
- [Collective engine](https://github.com/fielddynamics/research/tree/main/research/vortex-induced-triforce-refinement/collective-engine): row-mean coordinates, core difference map.
- [Distributed vortex recruitment](https://github.com/fielddynamics/research/tree/main/research/distributed-vortex-recruitment): native overlap and diamond-lattice continuation.
- [Matter, vortex and charge](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md): bare occupation difference is not conserved.

The new derivations use the source identities explicitly recorded in the two chapters and the unchanged local native H36 fixture. The Stage VII matrix and current formulas are tested in their stated reduced model, not by rerunning the full upstream nonlinear proof.
