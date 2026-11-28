# Physical read controller

**Research question.** Does the proposed finite read have a valid state space, snapshot and reset operation?

**Sources:** [primary](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md) · [companion](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/3%20sweep%20understanding/sweep_engine.py). See [source and scope register](../CRITICAL_SOURCES.md).

All quantities are dimensionless unless explicitly indicated. Tests are independently named and unparameterized; loops test a single analytical property, not extra case counts. A counterexample passing means the stated alternative fails, not that GFD is physically validated.

Run: `python -m pytest tests/read-controller/ -v` from the repository root.

## Individual experiments

### C11 · Pure core ledger has only fourteen local degrees of freedom

[Python implementation](test_read_controller.py#L8) · `test_pure_core_ledger_has_only_fourteen_local_degrees_of_freedom`

**Type:** Numerical rank test.

**Purpose and method.** Compute real Jacobian of z→zz† on normalized complex 8-space. Radial and global-phase directions disappear; rank 14, not 64. Uses generic deterministic state and centered finite differences.

**Acceptance.** Normalized 8-complex pure-state Jacobian has 14 singular values >.5 and remaining <1e-8.

**Interpretation.** 64 real Hermitian coordinates do not mean 64 independent pure-state values.

### C12 · Pure and incoherent ledgers same populations different purity

[Python implementation](test_read_controller.py#L40) · `test_pure_and_incoherent_ledgers_same_populations_different_purity`

**Type:** Counterexample.

**Purpose and method.** A uniform coherent state and maximally mixed 8-state ensemble share diagonal populations. Purities 1 versus 1/8 and a common-mode Walsh measurement distinguish them; address counts alone cannot specify a physical density.

**Acceptance.** Same diagonal, purities 1 and 1/8; distinct common-mode probabilities.

**Interpretation.** The register must distinguish ensemble from coherent amplitude.

### C13 · Rank one density constraint rejects independent ledger edit

[Python implementation](test_read_controller.py#L65) · `test_rank_one_density_constraint_rejects_independent_ledger_edit`

**Type:** Counterexample.

**Purpose and method.** Change one diagonal of a pure-state density while preserving trace and Hermiticity. The resulting negative eigenvalue rejects arbitrary independent register edits as physical pure-state operations.

**Acceptance.** Trace and Hermiticity preserved but minimum eigenvalue <−.02.

**Interpretation.** Arbitrary register edits may violate positivity.

### C14 · Time transport recovers common snapshot from asynchronous reads

[Python implementation](test_read_controller.py#L88) · `test_time_transport_recovers_common_snapshot_from_asynchronous_reads`

**Type:** Native reconstruction.

**Purpose and method.** Read one coordinate at a time from native H36 at specified times. With known dynamics, invert the transported rows to recover initial state; treating samples as simultaneous gives a biased record.

**Acceptance.** Transport matrix condition <2; reconstructed state error <1e-12, naive record error >.04.

**Interpretation.** A common-time read is possible given a known isolated generator.

### C15 · Reversing asynchronous order changes naive record

[Python implementation](test_read_controller.py#L117) · `test_reversing_asynchronous_order_changes_naive_record`

**Type:** Native counterexample.

**Purpose and method.** Read identical native coordinates over the same interval in forward and reversed order. Static permutation invariance does not imply dynamic snapshot equivalence; exact evolution yields different naive records.

**Acceptance.** Forward and reversed asynchronous records differ by norm >.1.

**Interpretation.** Static permutation independence does not justify live read-order independence.

### C16 · Passive walsh change is not active walsh gate

[Python implementation](test_read_controller.py#L142) · `test_passive_walsh_change_is_not_active_walsh_gate`

**Type:** Operator counterexample.

**Purpose and method.** A passive Walsh basis change transforms both state and Hamiltonian, conserving energy; applying the same matrix to the state alone changes energy in a noncommuting model. Tests the work cost of interpreting a read as a gate.

**Acceptance.** Passive energy unchanged; active gate changes selected state energy from 0 to 3.5.

**Interpretation.** A physical Walsh gate needs work accounting; passive coordinates do not.

### C17 · Reset permutation requires work for noncommuting inventory

[Python implementation](test_read_controller.py#L166) · `test_reset_permutation_requires_work_for_noncommuting_inventory`

**Type:** Illustrative countermodel.

**Purpose and method.** Use a three-level inventory with unequal energies. Cyclic reset is reversible yet changes mean energy; commutator and per-basis work expose the separate conservation condition.

**Acceptance.** Reversible cycle is unitary but work per level is 4,4,−8 in illustrative units.

**Interpretation.** Reversibility alone is not conservation; 13/17/21 are not assumed physical energies.

### C18 · Nonselective read can destroy coherent inventory

[Python implementation](test_read_controller.py#L189) · `test_nonselective_read_can_destroy_coherent_inventory`

**Type:** Measurement countermodel.

**Purpose and method.** Candidate projective address measurement is applied without retaining outcomes to a coherent state. It preserves populations but destroys off-diagonal terms and changes Walsh common power. This is a measurement countermodel, not assumed GFD physics.

**Acceptance.** Same populations; common-mode power decreases from 1 to .25.

**Interpretation.** Destructive projective read is not equivalent to passive recording.

### C19 · Scalar threshold does not imply resolution selector

[Python implementation](test_read_controller.py#L213) · `test_scalar_threshold_does_not_imply_resolution_selector`

**Type:** Information counterexample.

**Purpose and method.** Two 64-leaf unit snapshots share norm but occupy orthogonal Haar resolution sectors (coarse versus within-channel contrast). A scalar norm trigger cannot determine which read depth is complete.

**Acceptance.** Both records have norm 1, but coarse projection norms 1 and 0.

**Interpretation.** A norm threshold cannot specify read depth without additional observables.

### C20 · Local commit requires consistent epoch even if counts match

[Python implementation](test_read_controller.py#L238) · `test_local_commit_requires_consistent_epoch_even_if_counts_match`

**Type:** Protocol counterexample.

**Purpose and method.** Construct two complete conserved four-address epochs with disjoint occupied positions. Mixing samples from both epochs yields a full address ledger with twice the inventory, despite complete coverage. Detect need for common-time or version-consistent commit.

**Acceptance.** Complete but mixed-epoch record contains 4 instead of 2 inventory units.

**Interpretation.** Atomic commit requires consistent epochs, not just address coverage.
