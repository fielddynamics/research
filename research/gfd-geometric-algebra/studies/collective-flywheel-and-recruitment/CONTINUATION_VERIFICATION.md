# Continuation verification and reproducibility

## Scope and status

This is an additive mathematical investigation. Task I uses the inherited Stage VII 33-coordinate model without modification. Task II uses that same local action on every vertex and adds the inherited Flower interface as a new conservative intercell energy; this is a research candidate, not an upstream proven action. No physical charge, clock, propagation speed, or mass normalization is derived. Full nonlinear orbital stability and existence on the infinite graph are open. No upstream Lean or numbered proof was changed or executed.

## Sources and method

- [Stage VII core model](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/core_model.py), blob `41ab7304e6ae46f1e621d8867b001e096e0a6719`, reopened and compared with `stage_vii.py`.
- [Stage VII flywheel](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md), [collective engine](https://github.com/fielddynamics/research/tree/main/research/vortex-induced-triforce-refinement/collective-engine), [Stage IX](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/COUPLED_FIELD_ORIGINS.md), [Proof 26](https://github.com/fielddynamics/research/tree/main/proofs/recursive-field-closure-response).
- Original chapters and implementation from the preceding collective algebra archive were extracted and its 30 tests rerun before new code was written. `baseline-verification.log` records that execution. The original code files are unchanged.
- Exact symbolic algebra and matrix decompositions support the mathematical claims; finite differences, full Jacobian eigenvalues, original nonlinear time integration, independent Schur elimination, momentum samples and padded residuals check the numerical implementation. Results are in model units.

## Quality corrections and limitations

The initial Stage VII/IX port mapping grouped original faces rather than apex rings. This was corrected, and a dedicated isometric comparison verifies every inherited unweighted tile adjacency entry. Results use the corrected mapping only. A full-interface direct seed lost the desired branch; gradual η continuation retained it. An ARPACK auxiliary eigenvector did not converge on one run; three nearby eigenvectors and a larger Krylov subspace were used, with overlap guards and full residual verification. The unstable time-domain test initially missed its error threshold at perturbation 1e-6; a finer 1e-7 perturbation was added without loosening the threshold. An exact SymPy identity test initially used structural equality of equivalent expressions and was corrected to simplify the difference to zero. None of these failed preliminary calculations is counted as verification.

## New test register

Each test has a docstring specifying its mathematical purpose. Parameterized cases are execution counts, not independent theorems.

| Function | Independent verification |
|---|---|
| test_stage7_native_tile_dictionary | All 33 unweighted coordinates and bond dictionary match |
| test_collective_invariant_subspace_both_operators | H0 and V intertwine independently with the whitened nine-dimensional embedding |
| test_full_jacobian_against_rhs | Full real Jacobian versus original nonlinear finite differences and Hamiltonian identity |
| test_norm_derivative_and_susceptibility | Centered derivatives of frequency, h and norm |
| test_rank_one_criterion_and_full_spectrum | Turning point, rank-one criterion and full 66-coordinate growth spectrum |
| test_orientation_independence_full_jacobian | Compare spectra for real, elliptical and circular preparations |
| test_equal_norm_different_branches | Both norm-one states satisfy original equation; contrasting growth |
| test_time_domain_growth_rate | Original nonlinear integration converges to linearized growth prediction |
| test_exact_background_upper_edge | Two interfaces: global upper bound attained at k=0; random momentum checks |
| test_small_coupling_coefficients | Two interfaces: independent resolvent coefficients and coupling refinement |
| test_self_consistency_and_schur | Two interfaces: gain equations, full eigen-equation and independent boundary elimination |
| test_domain_refinement | Two interfaces: decreasing exterior error over three radii |
| test_conservative_network_action | Two interfaces: energy derivative, norm and energy rates |
| test_network_full_jacobian_small_domain | Full feedback derivative, five-cell spectrum |
| test_background_scalar_decimation | Two interfaces: complete H66 Schur response compared with analytic two-origin reduction |
| test_symbolic_background_transmission_zeros | Exact rational numerator identity for arbitrary η in both models |

16 new test functions, 22 cases; 30 inherited cases; 52 passed. See [execution log](continuation-verification.log). All 136 sampled isolated branch states agree in the sign of the rank-one criterion and the observed exponential-growth classification using a 1e-5 threshold; neutral roots are sensitive to numerical rounding. The network spectral stability test is only a five-cell test. Neither a finite-domain residual nor a sampled stability scan is a universal proof.

## Results

- [Summary](results/continuation-summary.json)
- [Full isolated-cell branch](results/full-stage-vii-stability.csv)
- [Stationary lattice branches](results/nonlinear-network-continuation.csv)
- [Shell occupations](results/nonlinear-shell-norms.csv)
- [Small-domain stability](results/network-small-patch-stability.csv)
- Complex state arrays `results/{filtered,full}-depth-{3,4,5}-state.npz` contain positions, sublattice labels, gains, frequency and state for independent checks.

Reproduce with `OPENBLAS_NUM_THREADS=1 python -m pytest -q` and `OPENBLAS_NUM_THREADS=1 python generate_continuation.py`. The scripts require the packages in `requirements.txt`.
