# Tests

Repository-level tests and test traceability for Gravity Field Dynamics.

The curated mathematical proofs carry their own checks and Lean audits in [`proofs/`](../proofs/README.md), and individual research packages keep their scripts beside the work in [`research/`](../research/). This folder holds tests that span the repository: traceability to the historical DFP engine suite and checks of the documentation built on it.

## Running

From the repository root:

```bash
pip install numpy pytest
pytest tests/
```

## Contents

| Folder | What it holds |
|---|---|
| [`engine-synthesis/`](engine-synthesis/) | Tests and traceability for the [GFD engine synthesis](../docs/06-engine-synthesis/README.md) |

### `engine-synthesis/`

- [`TEST_COVERAGE_INDEX.md`](engine-synthesis/TEST_COVERAGE_INDEX.md): the 150 selected historical DFP engine test classes, each pinned to [DFP commit 301d5661ebd7](https://github.com/fielddynamics/dfp-gravity-field-model/tree/301d5661ebd71b5966176eed6052e41abfc8260e) and assigned to one synthesis chapter.
- [`test_coverage.csv`](engine-synthesis/test_coverage.csv): the same index in machine-readable form; `primary_synthesis` is a repository-relative path.
- [`verification/`](engine-synthesis/verification/): the synthesis check record ([`SYNTHESIS_CHECKS.md`](engine-synthesis/verification/SYNTHESIS_CHECKS.md)) and the earlier native H36 results, copied verbatim and not re-executed.
- [`test_engine_synthesis_checks.py`](engine-synthesis/test_engine_synthesis_checks.py): recomputes the synthesis's arithmetic claims so they are not taken on trust (what is checked and why):
  - **3+1 face completion.** Every first-visit order of a tetrahedron completes faces at steps [3, 4, 4, 4], and a designated TIME face ties last in exactly 75% of orders. This is the null model any claim of a privileged TIME face has to beat.
  - **Tetrahedral frame.** Four tetrahedral directions sum to zero with second moment (4/3) I, so they resolve one common mode and three spatial contrasts exactly.
  - **Four-port junction.** The equal-impedance scattering matrix S = J/2 − I is orthogonal and an involution, and −DSD is the normalized Hadamard matrix.
  - **Neighbour overlap.** W has rank 4, the central branch W_c has rank 1, and their central columns agree.
  - **Eight-address read.** The coupon-collector baseline is 8H₈ = 761/35 ≈ 21.743 draws.
  - **Traceability and links.** The index holds exactly 150 distinct classes, each assigned once, and every relative link and diagram in the synthesis resolves.

The 150 historical classes themselves are not installed or executed here; they live in the [DFP repository](https://github.com/fielddynamics/dfp-gravity-field-model).
