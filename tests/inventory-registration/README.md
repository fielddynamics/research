# Inventory registration

**21 executed cases · 6 test functions · final quality edition**

Compare filtered optical observability with a work-conjugate energy read on native H36.

[Source register](../DISCOVERY_SOURCES.md) · [Quality audit](../DISCOVERY_AUDIT.md) · [Case results](../discovery-case-results.csv)

## Run

```bash
python -m pytest -q tests/inventory-registration/
```

## Test catalogue

| Test | Cases | Role |
|---|---:|---|
| [`test_equal_filtered_history_different_energy`](test_inventory_registration.py#L14) | 5 | Research diagnostic / countermodel |
| [`test_central_incident_vertex_cannot_detect_dark_energy`](test_inventory_registration.py#L31) | 5 | Research diagnostic / countermodel |
| [`test_full_port_read_resolves_entire_filtered_dark_subspace`](test_inventory_registration.py#L45) | 1 | Strengthened discriminator |
| [`test_work_read_requires_energy_zero_convention`](test_inventory_registration.py#L63) | 3 | Strengthened discriminator |
| [`test_lapse_candidate_vertex_matches_finite_difference`](test_inventory_registration.py#L81) | 2 | Research diagnostic / countermodel |
| [`test_dark_superposition_energy_without_filtered_signal`](test_inventory_registration.py#L107) | 5 | Research diagnostic / countermodel |

## Findings

The combined ten-dimensional dark subspace is resolved by full-port observations, but not by the filtered read. Shifting H by a scalar preserves density histories while shifting the proposed work read; an energy-reference convention is needed. All cases passed; these are model diagnostics, not independent physical confirmations.

## Next research gate

Derive the physical registration interaction and its source units. The candidate lapse dressing is a diagnostic, not a derived gravitational clock.

## Individual test specifications

### `test_equal_filtered_history_different_energy`

**Purpose.** Compare normalized eigenvectors with equal filtered signal and different energies.

**Method.** Choose paired eigenvectors at energies zero and two and evolve at three times.

**Inputs.** 'i': range(5) (5 pytest cases).

**Acceptance criterion.** Filtered histories coincide; energy differs by two model units. [Implementation](test_inventory_registration.py#L14).

**Scope.** Native linear hidden-energy obstruction, not proof of a gravitational source.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md).

### `test_central_incident_vertex_cannot_detect_dark_energy`

**Purpose.** Test whether the origin incident-bond derivative detects either dark eigenspace.

**Method.** Apply the symmetric origin-incident work vertex to each dark eigenvector.

**Inputs.** 'i': range(5) (5 pytest cases).

**Acceptance criterion.** Both energy eigenspaces are annihilated. [Implementation](test_inventory_registration.py#L31).

**Scope.** Obstruction for this particular candidate vertex only.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md).

### `test_full_port_read_resolves_entire_filtered_dark_subspace`

**Purpose.** Compare observability singular values over both dark eigenspaces together.

**Method.** Compare observability singular values over both dark eigenspaces together.

**Inputs.** Complete deterministic experiment (no external parameterization) (1 pytest cases).

**Acceptance criterion.** Filtered read has zero singular values, full read has ten nonzero singular values and reconstructs every coefficient in the combined subspace. [Implementation](test_inventory_registration.py#L45).

**Scope.** Finite linear observability, not a claim gravity uses the full ports.

**Quality decision.** Combined ten-dimensional observability and conditioning replace repeated basis-vector checks. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md).

### `test_work_read_requires_energy_zero_convention`

**Purpose.** Shift the Hamiltonian by a scalar and evolve the same normalized state.

**Method.** Shift the Hamiltonian by a scalar and evolve the same normalized state.

**Inputs.** 'offset': [-2.0, 0.5, 3.0] (3 pytest cases).

**Acceptance criterion.** Density histories remain identical while the summed candidate work read shifts by exactly the offset, including in the filtered dark sector. [Implementation](test_inventory_registration.py#L63).

**Scope.** Energy-reference ambiguity for a proposed source, not a GR gauge theorem.

**Quality decision.** Replaced bookkeeping identity with energy-reference ambiguity for candidate gravitational source. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md).

### `test_lapse_candidate_vertex_matches_finite_difference`

**Purpose.** Differentiate the candidate lapse-dressed energy independently using finite differences.

**Method.** Perturb a subset of coordinates with square-root lapse factors and difference the energy.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Derivative agrees with the anticommutator work vertex. [Implementation](test_inventory_registration.py#L81).

**Scope.** Conditional candidate dressing, not a derivation of lapse dynamics.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md).

### `test_dark_superposition_energy_without_filtered_signal`

**Purpose.** Vary the mixture of dark modes continuously without changing the filtered read.

**Method.** Mix zero- and two-energy dark eigenvectors at five angles.

**Inputs.** 'theta': [0, 0.2, 0.6, 1.1, 1.57] (5 pytest cases).

**Acceptance criterion.** Filtered read vanishes while energy follows 2 sin²θ. [Implementation](test_inventory_registration.py#L107).

**Scope.** Continuum of indistinguishable energies in a specific linear observation model.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md).
