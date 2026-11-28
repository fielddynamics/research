# Three-sweep dynamics

**11 executed cases · 6 test functions · final quality edition**

Compare complete finite read operators, recursive resolutions, reset reversibility and snapshot timing.

[Source register](../DISCOVERY_SOURCES.md) · [Quality audit](../DISCOVERY_AUDIT.md) · [Case results](../discovery-case-results.csv)

## Run

```bash
python -m pytest -q tests/three-sweep-dynamics/
```

## Test catalogue

| Test | Cases | Role |
|---|---:|---|
| [`test_three_radix_four_sweeps_equal_walsh_on_complete_basis`](test_three_sweep_dynamics.py#L29) | 1 | Strengthened discriminator |
| [`test_sweep_order_commutes_not_unique`](test_three_sweep_dynamics.py#L49) | 2 | Regression / control |
| [`test_prefix_projection_innovations_partition_energy`](test_three_sweep_dynamics.py#L60) | 2 | Regression / control |
| [`test_coarse_record_cannot_recover_subchannel_detail`](test_three_sweep_dynamics.py#L74) | 2 | Research diagnostic / countermodel |
| [`test_reversible_reset_requires_retained_record`](test_three_sweep_dynamics.py#L88) | 2 | Research diagnostic / countermodel |
| [`test_complete_address_permutations_equivalent_in_static_snapshot`](test_three_sweep_dynamics.py#L111) | 2 | Research diagnostic / countermodel |

## Findings

All 64 basis columns of the three-stage transform agree with H64. Omitted-stage and relabeling controls distinguish different operators; this is not a physical timing result. All cases passed; these are model diagnostics, not independent physical confirmations.

## Next research gate

Derive an event-controlled read from the native generator; a reversible logical reset and a full Walsh transform do not establish a physical clock or a π-selected schedule.

## Individual test specifications

### `test_three_radix_four_sweeps_equal_walsh_on_complete_basis`

**Purpose.** Reconstruct the entire three-stage read operator from 64 basis impulses.

**Method.** Reconstruct the entire three-stage read operator from 64 basis impulses.

**Inputs.** Complete deterministic experiment (no external parameterization) (1 pytest cases).

**Acceptance criterion.** Every column agrees with independent bit-parity Walsh H64; omitting one axis or reversing address labels changes the operator. [Implementation](test_three_sweep_dynamics.py#L29).

**Scope.** Exhaustive finite linear operator check, not autonomous timing.

**Quality decision.** Complete basis replaces five random probes; includes omitted-stage and address-order negative controls. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/3%20sweep%20understanding/sweep_engine.py).

### `test_sweep_order_commutes_not_unique`

**Purpose.** Check that two axis sweeps commute; sequence uniqueness needs extra dynamics.

**Method.** Reverse two distinct tensor-axis transforms.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Both orders give the same full vector. [Implementation](test_three_sweep_dynamics.py#L49).

**Scope.** Commutation counterexample to unique scheduling.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/3%20sweep%20understanding/sweep_engine.py).

### `test_prefix_projection_innovations_partition_energy`

**Purpose.** Check orthogonal prefix detail reconstruction and Parseval partition.

**Method.** Construct four nested prefix projectors and their differences.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Innovations reconstruct the snapshot and partition squared norm. [Implementation](test_three_sweep_dynamics.py#L60).

**Scope.** Orthogonal information decomposition, not a physical work law.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/3%20sweep%20understanding/sweep_engine.py).

### `test_coarse_record_cannot_recover_subchannel_detail`

**Purpose.** Construct a fine-detail state invisible to coarse projections.

**Method.** Project a complex state onto the complement of the channel-resolution subspace.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Nonzero fine detail is invisible at face and channel resolution. [Implementation](test_three_sweep_dynamics.py#L74).

**Scope.** Finite read observability, not a proof of actual subchannel inventory.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/3%20sweep%20understanding/sweep_engine.py).

### `test_reversible_reset_requires_retained_record`

**Purpose.** Contrast reversible XOR record retention with destructive reset.

**Method.** Apply an XOR-based reversible record transformation twice and compare with erasure.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Both records are recovered; erasure collapses distinct inputs. [Implementation](test_three_sweep_dynamics.py#L88).

**Scope.** Candidate logical reset only; no autonomous H36 controller.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/3%20sweep%20understanding/sweep_engine.py).

### `test_complete_address_permutations_equivalent_in_static_snapshot`

**Purpose.** Compare complete shuffled static snapshots with a time-varying read.

**Method.** Read identical addresses in a shuffled and canonical order with and without time-dependent values.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Static outputs agree; changing snapshots differ. [Implementation](test_three_sweep_dynamics.py#L111).

**Scope.** Protocol consistency benchmark; does not privilege π.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/3%20sweep%20understanding/sweep_engine.py).
