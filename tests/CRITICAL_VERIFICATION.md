# Verification and final quality review

## Execution

- Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, pytest 9.0.2.
- Command: `OPENBLAS_NUM_THREADS=1 python -m pytest -q tests --junitxml=results.xml` (run in the staged archive; the historical engine-synthesis folder is not included).
- **223/223 cases passed**, consisting of the previous 173 and exactly 50 new, unparameterized test functions.
- All 24 existing baseline files outside the master README and interpreter caches were checked byte-for-byte. Existing suite code and results were preserved.
- [Execution log](critical-pytest.log) · [50 individual results](critical-case-results.csv) · [catalogue](critical-test-catalogue.csv).

## Quality gates

Every new function has a stable C01–C50 research ID, a purpose and method, acceptance criteria, source and interpretation; each suite README mirrors those specifications. Each case addresses a distinct question; basis, time and frequency samples are grouped within the relevant experiment rather than counted as extra cases. The previous 58 test-function names were reviewed before selecting these additions. Some source constraints are independently reproduced on purpose (see source register); a full repository-wide deduplication was not performed.

The first execution passed 48/50. A nearly zero projected observation matrix made a relative nullspace threshold inappropriate; the test now uses the stacked eigenvalue/observation nullspace. The series/parallel separation was .0307764 rather than the initial .05 margin; the revised test uses the independently derived exact root and a .025 separation. The independent energy minimizer, phase-sensitive aliasing read, dynamic frequency transfer and time-domain kinetic comparison were then strengthened. All 223 cases passed after the changes.

## Deliberate defects

Five temporary copies were modified, one per suite. All five selected tests failed with assertion failures. The source files shipped in this ZIP were not mutated. See [defect results](critical-defect-results.csv) and [actual pytest outputs](critical-defect-tests.log). This is targeted defect testing, not exhaustive mutation analysis.

## Limits

No upstream Lean proofs, archived research tests or historical DFP classes were rerun; the prior baseline audit records are retained as historical records. No physical rate, lapse, π schedule, gravitational constant or attenuation was newly established. All results are model-conditional or finite mathematical diagnostics.
