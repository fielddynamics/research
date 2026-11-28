# Tests

Repository-level tests and test traceability for Gravity Field Dynamics.

The curated mathematical proofs carry their own checks and Lean audits in [`proofs/`](../proofs/README.md), and individual research packages keep their scripts beside the work in [`research/`](../research/). This folder holds tests that span the repository: traceability to the historical DFP engine suite, checks of the documentation built on it, and new cross-research discovery experiments.

## Running

From the repository root:

```bash
pip install numpy scipy pytest
python -m pytest tests/
```

## Contents

| Folder | What it holds | Cases |
|---|---|---:|
| [`engine-synthesis/`](engine-synthesis/) | Tests and traceability for the [GFD engine synthesis](../docs/06-engine-synthesis/README.md) | Existing |
| [`port-communication/`](port-communication/) | Four-port communication | 32 |
| [`collective-vortex/`](collective-vortex/) | Collective vortex dynamics | 20 |
| [`three-sweep-dynamics/`](three-sweep-dynamics/) | Three-sweep dynamics | 11 |
| [`field-origin/`](field-origin/) | Field Origin response | 12 |
| [`inventory-registration/`](inventory-registration/) | Inventory registration | 21 |
| [`gravitational-settlement/`](gravitational-settlement/) | Gravitational settlement | 31 |
| [`recursive-closure/`](recursive-closure/) | Recursive closure | 22 |
| [`continuum-physics/`](continuum-physics/) | Continuum physics | 24 |
| [`native-observability/`](native-observability/) | Finite native read and energy transport | 10 |
| [`read-controller/`](read-controller/) | Snapshot, state constraints and read operations | 10 |
| [`settlement-dynamics/`](settlement-dynamics/) | Time-dependent collective settlement | 10 |
| [`boundary-response/`](boundary-response/) | Flux matching and operator gluing | 10 |
| [`energy-clock/`](energy-clock/) | Energy ownership, clock and normalization | 10 |
| | **Discovery cases (both editions)** | **223** |

## Critical extension — 50 distinct experiments

The five new suites add 50 unparameterized test functions, bringing the combined discovery library to 108 functions and 223 cases. They concentrate on unresolved transitions between native transport, the three-sweep read, collective settlement, boundary registration and energy-to-clock response. Every experiment has an individual specification and source link. The previous eight suites remain unchanged.

[Research findings and dependency order](CRITICAL_RESEARCH_FINDINGS.md) · [Source register](CRITICAL_SOURCES.md) · [Test catalogue](critical-test-catalogue.csv) · [Quality and verification](CRITICAL_VERIFICATION.md) · [Case results](critical-case-results.csv)

Run only the extension:

```bash
python -m pytest tests/native-observability tests/read-controller tests/settlement-dynamics tests/boundary-response tests/energy-clock
```

## Earlier discovery suites

The original eight discovery suites contain 58 test functions with 173 parameterized cases. Each function has an inline mathematical docstring and a detailed README specification covering purpose, method, parameter values, acceptance criterion, research source and interpretation. Nine experiments were strengthened and repetitive parameter sweeps pruned (250 → 173 cases); nine targeted deliberate defects were detected. They reuse existing mathematics and test cross-research interfaces, candidate mechanisms and discriminating countermodels. No standalone engine is introduced. `conftest.py` supplies only the inherited H36 geometry fixture. The research and proof folders remain the authorities for their mathematics.

[Source register](DISCOVERY_SOURCES.md) · [Test catalogue (CSV)](discovery-test-catalogue.csv) · [Recorded execution](DISCOVERY_VERIFICATION.md) · [Quality audit](DISCOVERY_AUDIT.md) · [Individual case results](discovery-case-results.csv) · [Targeted defect checks](discovery-mutation-results.csv)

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
