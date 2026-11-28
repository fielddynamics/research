# Exploratory quality and verification

## Design

- Each E01–E50 function has one question, recorded observations and its own interpretation entry. Parameter scans are part of the experiment, not inflated pytest counts.
- Test assertions check numerical integrity: Hermiticity, eigenpair residuals, projector normalization, unitary norm and energy conservation, variational ledger ownership, orthogonal power decomposition, linear solve residuals and finite/rectangular output. No test prescribes a preferred phase, rank, gravitational constant, physical clock or sweep sequence as its scientific outcome.
- All 50 raw tables are included. Negative-norm stationary candidates are explicitly flagged, and energy/moment/growth are blank where the candidate state does not exist. No failed physical hypothesis is converted into a failure of the experiment.

## Review and corrections

1. The initial E21 scan exposed negative candidate squared norms in the inherited top-branch formula. Those are retained with `state_exists=0`; stationary residuals are checked only on valid positive-norm candidates. No claim is made about other branches.
2. The initial nonlinear runs had conservation drift above the selected numerical tolerance. DOP853 was tightened from 2e-9 to 2e-11 relative tolerance with max step .05. E30 independently evaluates tolerance convergence against a 2e-13 reference. Finest measured state difference 3.11e-8, energy drift 3.17e-9. The deliberately coarser convergence trials use explicitly tolerance-scaled energy checks; the main runs use fixed absolute checks of 4e-7 plus relative tolerance 2e-7.
3. The initial E36 attempted to correlate a face-grade history that was at roundoff in the four-leaf quadrature state. It was replaced with a two-leaf quadrature launch and an explicit nonzero-variation check. The E31 roundoff result is still retained, not presented as dynamics.
4. E22 was refined at .05–.10 in .005 increments and repeated at fixed norm after the initial scan showed a crossover. This is a disclosed adaptive exploration, not a preregistered confirmation.
5. E34 is within-trajectory PCA, E37 is a temporal holdout; neither estimates global state dimension. E43 reports sampled ordered eigenvalue widths; no branch tracking or exact flat-band theorem is implied. All parameters are dimensionless.

## Final execution

Python dependencies used: NumPy 2.3.5, SciPy 1.17.0, pytest 9.0.2. Matplotlib 3.10.8 and pandas used for visual/report generation only. The complete previous 223-case archive and the 50 new functions were executed together: **273 passed**. See [actual execution log](pytest.log). The earlier 150 historical DFP classes and upstream repository-only tests/Lean proofs are not part of this execution.

The previous test source files and parent fixture were preserved. No GitHub writes were made. The ZIP is a repository overlay; the upstream research and proofs stay authoritative. This review is not exhaustive scientific peer review or mutation testing.
