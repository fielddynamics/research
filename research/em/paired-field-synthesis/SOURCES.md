# Research provenance

Read from the `fielddynamics/research` default branch on 2026-11-28. Blob identifiers are those returned by GitHub for the files inspected; they are not a claim that every file was pinned at the same repository commit.

| Source | Role | Blob SHA (where recorded) |
|---|---|---|
| [gfd_algebra.py](https://github.com/fielddynamics/research/blob/main/research/gfd_algebra.py) | Gram, constitutive law, AQUAL, polynomial, spinor, constants, Walsh | `a9925f19e24fb53340750834b0675fc6deffc644` |
| [EM sector synthesis](https://github.com/fielddynamics/research/blob/main/research/em/gfd_em_sector_synthesis.md) | E1–E5 coupling, mixing, charge, anomalies | `e68ccce335f5ac4a32a4188e8be41a2126ee68b4` |
| [EM sector validation](https://github.com/fielddynamics/research/blob/main/research/em/gfd_em_sector_validation.py) | Existing 22 checks, including RG approximation | `19c734ce8fc69d6050e57bef18960aebc62a2d6e` |
| [Maxwell on the cube](https://github.com/fielddynamics/research/tree/main/research/em/maxwell-on-the-cube) | Clifford grades, signed multiplication, duality | verifier `bfd4bbc222c00434c6dde87e7fe17f0d41dd3b80` |
| [Maxwell from SST](https://github.com/fielddynamics/research/tree/main/research/em/maxwell-from-the-sst-action) | Gauge action, medium, potential dependence | verifier `52cbc810488eab9aed7430d6e4820c1c436ed60a` |
| [Coupling algebra](https://github.com/fielddynamics/research/tree/main/research/coupling-algebra) | Association scheme and Walsh diagonalization | README `2e5dc2c546b0c01a2324c71772e982e42c0ee731` |
| [Matter vortex and charge](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md) | Chamber-even/odd registers, optical obstruction, separate excess model | `a2371e1da1995715055500f0db5ccc03cc0de5e9` |
| [Native H36](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py) | Native graph; `native_h36.py` is a standalone copy of the earlier test fixture transcribing this geometry | `0d15dd19719ea440d5d77f6cfde36444fa65b177` |
| [Atomic inventory bridge](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/ATOMIC_INVENTORY_VORTEX_BRIDGE.md) | Even/odd response and mass/charge distinction | `e5ac094f6fbc8b4fa245247eb178efb0e9ab5947` |
| [Three-sweep theory](https://github.com/fielddynamics/research/tree/main/research/3%20sweep%20understanding) | Recursive address/phase distinction | — |
| [Proof 26](https://github.com/fielddynamics/research/tree/main/proofs/recursive-field-closure-response) | Conditional determinant normalization | — |
| [Collective settlement](https://github.com/fielddynamics/research/tree/main/proofs/collective-tetrad-settlement) | Shared capacity and static AQUAL | — |
| [Net-field rule](https://github.com/fielddynamics/research/tree/main/proofs/net-field-rule) | Scope of constitutive response | — |
| [Closure surface](https://github.com/fielddynamics/research/tree/main/proofs/closure-surface) | Boundary registration | — |
| [2022 CODATA, NIST](https://physics.nist.gov/cgi-bin/cuu/Value?alphinv%7Csearch_for=atomnuc) | Inverse fine-structure constant 137.035999177(21) | external benchmark |
| [PDG electroweak review 2024](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-standard-model.pdf) | Mixing convention and scale | external benchmark |

The preceding table was originally compiled for the earlier EM study; its benchmark values are retained. See the new verification register for reruns.

## Paired-field synthesis provenance

- [Stage IX construction](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/COUPLED_FIELD_ORIGINS.md), original verifier [verify_coupled_origins.py](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py), inspected construction blob `4127010d4edc088d815fe71507015a4af6b4be61`.
- [Proof 23](https://github.com/fielddynamics/research/tree/main/proofs/recursive-triforce-closure), [Proof 24](https://github.com/fielddynamics/research/tree/main/proofs/flywheel-tetrad-geometry), [Proof 25](https://github.com/fielddynamics/research/tree/main/proofs/tetrad-flywheel-convergence), [vortices on the stellated octahedron](https://github.com/fielddynamics/research/tree/main/proofs/vortices-of-the-stellated-octahedron).
- [Closure engine internals](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/CLOSURE_ENGINE_INTERNALS.md), including the earlier dark exchange cycle.
- The previous two research packages are copied under `studies/` and rerun without changing their models; their relative links are retained. New tests use the same source-derived fixture and an independently assembled paired matrix. The broader 273-case library was rerun and its log is included. Its 50 exploratory cases are copied here as a standalone study with the original parent fixture; the remaining 223 cases are not duplicated.

The scope of this synthesis is the EM and paired-face research, not the entire GFD repository. No upstream edits or Lean compilation.
