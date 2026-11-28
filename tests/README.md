# Tests

Repository-level tests and test traceability for Gravity Field Dynamics.

The curated mathematical proofs carry their own checks and Lean audits in [`proofs/`](../proofs/README.md), and individual research packages keep their scripts beside the work in [`research/`](../research/). This folder holds tests that span the repository: traceability to the historical DFP engine suite, checks of the documentation built on it, and exploration suites.

## Running

From the repository root:

```bash
pip install numpy scipy pytest
python -m pytest tests/
```

## Exploration suites

Each exploration asks a question of a model built from GFD's own structures (the native H36 cell, the three-sweep Walsh read, the Field Origin, shared settlement, recursive closure) and records what the model shows. They are explorations: none of them sets what the field must do, and a result about a model is not a result about the field. Each test's docstring and its suite's README give the question, what the model shows, a vortex reading where one is genuine, what stays open, and the research or proof it explores. The native cell comes from the shared fixture in [`conftest.py`](conftest.py).

| Folder | Explores | Tests |
|---|---|---:|
| [`three-sweep-dynamics/`](three-sweep-dynamics/) | Three-sweep read | 3 |
| [`read-controller/`](read-controller/) | Sequential reads | 2 |
| [`native-observability/`](native-observability/) | Native observability | 5 |
| [`collective-vortex/`](collective-vortex/) | Collective vortex | 2 |
| [`port-communication/`](port-communication/) | Port communication | 2 |
| [`inventory-registration/`](inventory-registration/) | Inventory registration | 2 |
| [`field-origin/`](field-origin/) | Field Origin response | 1 |
| [`gravitational-settlement/`](gravitational-settlement/) | Shared settlement | 1 |
| [`settlement-dynamics/`](settlement-dynamics/) | Settlement dynamics | 3 |
| [`recursive-closure/`](recursive-closure/) | Recursive closure | 3 |
| [`boundary-response/`](boundary-response/) | Boundary response | 5 |
| [`continuum-physics/`](continuum-physics/) | Continuum limit | 2 |
| | **Total** | **31** |

### What the explorations show so far

- **The read.** Three four-way sweeps over the 64 addresses are exactly the 64-point Walsh read, and the sequential sub-reads (faces, channels, subchannels) split a snapshot into orthogonal parts. In a live cell the order of sequential reads changes the record. Reads taken one address at a time still give one common-time snapshot when the cell's dynamics are carried along.
- **Neighbours.** A cell read as if it were alone, while its neighbour is active, gives a biased state. This agrees with Proof 26's starting point, that a closure depends on its neighbours and so reads them. A receiving cell's port history could tell a full link from a filtered one.
- **Circulation and dark modes.** Circulation follows phase, not intensity. Some of the cell's flow never shows at its ports; a full link can draw it into a neighbour, a filtered link cannot, and a small asymmetry can make it visible. Circulation around a closed loop belongs to the loop, not to any edge.
- **The Field Origin.** Its response to two ports at once is not the sum of each alone; the departure is quadratic in the drive.
- **Settlement.** Under Proof 27's optional rate, settlement relaxes faster along a drive than across it, trails a turning drive like a stirred vortex, and has a definite frequency response.
- **Closure and pointers.** Closing in stages gives the same record as closing at once, and ownership stays single-valued when matter snaps to a neighbouring cell. A pointer's mass, first and second moments do not fix its near field, and equal inventories can respond differently at the boundary. A nonlinear child can be registered by its boundary energy, linear children glue exactly, and a host field answers along and across itself differently, as the mountain-scale proof finds at the Sun.
- **The continuum.** The cube lattice becomes isotropic at long wavelengths, and the Walsh read of a cube's corners gives the field's gradient to second order.

## Historical `engine-synthesis/`

- [`TEST_COVERAGE_INDEX.md`](engine-synthesis/TEST_COVERAGE_INDEX.md): the 150 selected historical DFP engine test classes, each pinned to [DFP commit 301d5661ebd7](https://github.com/fielddynamics/dfp-gravity-field-model/tree/301d5661ebd71b5966176eed6052e41abfc8260e) and assigned to one synthesis chapter.
- [`test_coverage.csv`](engine-synthesis/test_coverage.csv): the same index in machine-readable form; `primary_synthesis` is a repository-relative path.
- [`verification/`](engine-synthesis/verification/): the synthesis check record ([`SYNTHESIS_CHECKS.md`](engine-synthesis/verification/SYNTHESIS_CHECKS.md)) and the earlier native H36 results, copied verbatim and not re-executed.
- [`test_engine_synthesis_checks.py`](engine-synthesis/test_engine_synthesis_checks.py): recomputes the synthesis's arithmetic claims so they are not taken on trust (what is checked and why):
  - **3+1 face completion.** Every first-visit order of a tetrahedron completes faces at steps [3, 4, 4, 4], and a designated TIME face ties last in exactly 75% of orders. This is the null model any claim of a privileged TIME face has to beat.
  - **Tetrahedral frame.** Four tetrahedral directions sum to zero with second moment (4/3) I, so they resolve one common mode and three spatial contrasts exactly.
  - **Four-port junction.** The equal-impedance scattering matrix S = J/2 − I is orthogonal and an involution, and −DSD is the normalized Hadamard matrix.
  - **Neighbour overlap.** W has rank 4, the central branch W_c has rank 1, and their central columns agree.
  - **Eight-address read.** The coupon-collector baseline is 8H₈ = 761/35 ≈ 21.743 draws.
  - **Traceability and links.** The index holds exactly 150 distinct classes, each assigned once, and every relative link and diagram in `docs/` resolves.

The 150 historical classes themselves are not installed or executed here; they live in the [DFP repository](https://github.com/fielddynamics/dfp-gravity-field-model).
