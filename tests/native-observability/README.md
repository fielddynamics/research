# Native observability and transport

**Research question.** Can existing ports expose a complete dynamical state and transfer energy correctly?

**Sources:** [primary](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/energy-registration/README.md) · [companion](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py). See [source and scope register](../CRITICAL_SOURCES.md).

All quantities are dimensionless unless explicitly indicated. Tests are independently named and unparameterized; loops test a single analytical property, not extra case counts. A counterexample passing means the stated alternative fails, not that GFD is physically validated.

Run: `python -m pytest tests/native-observability/ -v` from the repository root.

## Individual experiments

### C01 · Finite history can reconstruct native state

[Python implementation](test_native_observability.py#L19) · `test_finite_history_can_reconstruct_native_state`

**Type:** Independent numerical reconstruction.

**Purpose and method.** Finite-time measurement replaces ideal derivatives. Full ports at t=0,.2,.4,.6 must reconstruct all 36 complex coordinates by SVD; one snapshot must not. This tests known isolated H36, not a physical detector.

**Acceptance.** SVD minimum > 0.01; reconstruct arbitrary coherent state to 1e-11.

**Interpretation.** Finite isolated coherent histories are sufficient; noise robustness and unknown driving remain open.

### C02 · Sampling aliases distinct native eigenenergies

[Python implementation](test_native_observability.py#L46) · `test_sampling_aliases_distinct_native_eigenenergies`

**Type:** Native counterexample.

**Purpose and method.** Sampling once per π aliases eigenvalues 0 and 2. Compare propagator restricted to their eigenspaces with a noncommensurate interval; a read clock must avoid this alias. No π clock is inferred.

**Acceptance.** Two eigenstates give equal scalar samples at 0, π, 2π; at t=.3 their readings differ >.4.

**Interpretation.** A sampling law needs an anti-aliasing argument, not simply a count.

### C03 · Two cell receiver history exposes link choice

[Python implementation](test_native_observability.py#L77) · `test_two_cell_receiver_history_exposes_link_choice`

**Type:** Native model discriminator.

**Purpose and method.** Use only receiver full-port histories at eight fixed times. Compare visibility of a lateral launch across the two inherited interfaces; measurable histories must differ, rather than just instantaneous matrices.

**Acceptance.** Receiver histories differ in L2 by >.15 for full versus filtered overlap.

**Interpretation.** A detector could discriminate candidate interface models.

### C04 · Unknown neighbor drive biases isolated inverse

[Python implementation](test_native_observability.py#L103) · `test_unknown_neighbor_drive_biases_isolated_inverse`

**Type:** Native counterexample.

**Purpose and method.** Reconstruct a driven source using an isolated-cell observation model. A known two-cell evolution with occupied receiver produces residual and state bias; a perfect isolated inversion is not valid for arbitrary neighbors.

**Acceptance.** Isolated inverse incurs state error >.01 and residual >.001.

**Interpretation.** Include neighbor dynamics or an input estimator in a physical read.

### C05 · Energy reconstruction is sensitive to phase not power

[Python implementation](test_native_observability.py#L133) · `test_energy_reconstruction_is_sensitive_to_phase_not_power`

**Type:** Native counterexample.

**Purpose and method.** Choose an existing native bond and compare equal-coordinate-power states with opposite relative phase. Their energy differs by twice the bond magnitude; an intensity-only ledger cannot recover it.

**Acceptance.** Equal populations; energy difference equals twice the existing bond weight.

**Interpretation.** An intensity ledger is insufficient for phase-sensitive energy.

### C06 · Owned energy continuity matches commutator

[Python implementation](test_native_observability.py#L159) · `test_owned_energy_continuity_matches_commutator`

**Type:** Independent numerical derivative.

**Purpose and method.** For a native two-cell pair use the inherited symmetric ownership operator E_A={P_A,H}/2. The time derivative of its expectation must match i[H,E_A] and cancel E_B's derivative. This tests local energy accounting, not mass.

**Acceptance.** Finite-difference owned energy agrees with commutator to 1e-9; rates cancel.

**Interpretation.** Symmetric ownership gives a local conservation identity in this model.

### C07 · Local energy current differs from probability current

[Python implementation](test_native_observability.py#L192) · `test_local_energy_current_differs_from_probability_current`

**Type:** Native operator discriminator.

**Purpose and method.** Compute norm and owned-energy current operators across the native link. They cannot be scalar multiples; local probability transfer is not a sufficient energy transfer observable.

**Acceptance.** Energy-current operator residual after fitting norm current exceeds .5.

**Interpretation.** A norm-current channel cannot generally stand in for energy transfer.

### C08 · Graph distance controls first nonzero transfer

[Python implementation](test_native_observability.py#L217) · `test_graph_distance_controls_first_nonzero_transfer`

**Type:** Native short-time asymptotics.

**Purpose and method.** For a native pair select a connected source/target separated by at least three edges. Powers below graph distance must vanish; the first nonzero Taylor coefficient predicts propagator transfer at small time. This is not a strict relativistic light cone.

**Acceptance.** For distance 3, lower powers vanish; leading amplitude agrees within 2e-4 relative.

**Interpretation.** Local hopping gives distance-dependent onset, not a strict causal cone.

### C09 · Rank one defect can brighten dark mode

[Python implementation](test_native_observability.py#L247) · `test_rank_one_defect_can_brighten_dark_mode`

**Type:** Candidate perturbation.

**Purpose and method.** An onsite defect on a port-supported dark eigenvector breaks its cancellation. Verify C H'ψ becomes visible while C Hψ vanishes. One possible symmetry-breaking diagnostic, not an inherited defect mechanism.

**Acceptance.** Original filtered derivative <1e-9; defective derivative >1e-3.

**Interpretation.** Onsite symmetry breaking can expose hidden energy; physical defects are not selected.

### C10 · Nonunitary observation is not physical hopping

[Python implementation](test_native_observability.py#L277) · `test_nonunitary_observation_is_not_physical_hopping`

**Type:** Native operator countermodel.

**Purpose and method.** The inherited W has singular values below one. Treating W as a standalone step loses norm on contrasts; embedding it as a Hermitian coupling conserves norm. Distinguish an overlap from a physical evolution law.

**Acceptance.** Overlap contracts contrast norm below .3; Hermitian embedding preserves norm and transfers >.2 amplitude.

**Interpretation.** Separate a coupling matrix from a physical time propagator.
