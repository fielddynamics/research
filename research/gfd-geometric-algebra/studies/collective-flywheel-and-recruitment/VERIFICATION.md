# Verification and provenance

Final executed result: **30 passed**, comprising 12 inherited flywheel/recruitment tests and 18 additional cases (17 distinct new functions, one parametrized across both interfaces). The executable test docstrings state the purpose and acceptance. See `verification.log`.

The fresh code reads the previous atlas package (`gfd_geometric_algebra_atlas_extended.zip`), preserves `native_h36.py`, `spatial_algebra.py`, `flywheel_recruitment.py`, and its 12 tests, and reuses `stage_vii.py` from `gfd_exploratory_field_dynamics.zip`. The two vector plates are retained from the atlas. The previous two chapters were reopened and used as the baseline, rather than reasserting their results as new. Four generated SVG figures and four numerical CSVs are new.

Source lineage: [canonical algebra](https://github.com/fielddynamics/research/blob/main/research/gfd_algebra.py); [Stage IX native construction](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py) (earlier fetched blob `4127010d4edc088d815fe71507015a4af6b4be61`); [Stage VII sustained flywheel](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md); [collective engine](https://github.com/fielddynamics/research/tree/main/research/vortex-induced-triforce-refinement/collective-engine); [nonlinear core model](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/core_model.py); [Proof 26](https://github.com/fielddynamics/research/tree/main/proofs/recursive-field-closure-response). Upstream sources were inspected in the preceding research turns; this edition reruns the local executable transcriptions, not the upstream Lean proofs or entire repository.

## New experiments

| Test | Purpose |
|---|---|
| elliptic_orientation_capacity | General rank-two density and adjugate, not just circular states |
| joint_read_recovers_density | Recover complete generic pure-triplet density from two reads |
| joint_read_exceptional_support | Construct noninjectivity counterexample |
| circular_anisotropy_invariant | Calculate angular variance and limiting orientations |
| exact_collective_read_and_ode | Exact symbolic determinant and characteristic identity |
| dynamic_read_reconstructs_amplitudes | Independent exponential differentiation and inverse |
| maximum_initial_delay | Double-dark preparation and native release |
| sharp_filtered_brightness | Attainable norm-metric bound and actual port source |
| all_twenty_four_transits | Every distinct-port H² block in both sublattices |
| response_laurent_matches_native_moments | Independent rational resolvent coefficients |
| multishell_arrivals_and_path_reduction | Full sparse powers and path recursion, both interface alternatives |
| shortest_paths_factorize_geometrically | Every target of five shells, three preparations |
| path_gram_symmetry_and_interference | Integer Gram and common/contrast decomposition |
| second_shell_coefficient_formula | Direct coefficient with factorial and gain |
| real_time_second_shell_convergence | Sparse exponential and time refinement |
| nonlinear_branch_reversal_and_stationarity | Self-consistent branch, independent port contrast |
| exact_rank_two_transit_and_full_singular_values | Complementary-label formula and exact singular values |

The shell calculations use 83 and 147 cells for four and five shells respectively. Finite time validation uses a smaller open two-shell patch; the leading coefficients are insensitive to the removed outer graph at the tested orders. The algebraic statement about the leading order is a lower bound for general states, with equality measured for the chosen shell aggregate. No inferred physical velocity, clock, charge, bound-state formation or field normalization. All nonlinear branch comparisons use isolated Stage VII self-consistency and the inherited port interface as a trial read, not a coupled nonlinear equilibrium. The branch scan contains negative candidate norms; these are deliberately marked invalid, not interpreted as physical states. The geometric plates are idealizations.
