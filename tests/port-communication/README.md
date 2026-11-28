# Four-port communication

**32 executed cases · 8 test functions · final quality edition**

Compare full and rank-one filtered interfaces on the inherited two-cell H36 geometry.

[Source register](../DISCOVERY_SOURCES.md) · [Quality audit](../DISCOVERY_AUDIT.md) · [Case results](../discovery-case-results.csv)

## Run

```bash
python -m pytest -q tests/port-communication/
```

## Test catalogue

| Test | Cases | Role |
|---|---:|---|
| [`test_current_matches_probability_derivative`](test_port_communication.py#L17) | 4 | Research diagnostic / countermodel |
| [`test_lateral_impulse_distinguishes_transfer_orders`](test_port_communication.py#L35) | 4 | Strengthened discriminator |
| [`test_center_impulse_initial_response_equal`](test_port_communication.py#L53) | 4 | Regression / control |
| [`test_single_link_phase_is_gauge`](test_port_communication.py#L66) | 4 | Regression / control |
| [`test_reciprocity_of_time_reversal`](test_port_communication.py#L78) | 4 | Regression / control |
| [`test_detuned_pair_energy_conserved`](test_port_communication.py#L91) | 4 | Regression / control |
| [`test_loop_flux_not_removable_by_local_phase`](test_port_communication.py#L108) | 4 | Research diagnostic / countermodel |
| [`test_no_immediate_transfer_to_disconnected_cell`](test_port_communication.py#L130) | 4 | Regression / control |

## Findings

For lateral contrast input, the full link exhibits a leading receiver probability of (4/81)t², unlike the filtered link. Base input and disconnected cases are controls. All cases passed; these are model diagnostics, not independent physical confirmations.

## Next research gate

Extend this to an explicitly routed full H36 network with multiple simultaneously excited neighbours; single-bond reciprocity does not establish physical propagation speed.

## Individual test specifications

### `test_current_matches_probability_derivative`

**Purpose.** Compare probability-current formula with centered time evolution.

**Method.** Evolve a seeded complex two-cell state forward and backward by a small time step. Compare receiver probability derivative with the cross-block current.

**Inputs.** 'i': range(4) (4 pytest cases).

**Acceptance criterion.** Numerical derivative equals 2 Im⟨ψ_R,H_RL ψ_L⟩ at every matched face. [Implementation](test_port_communication.py#L17).

**Scope.** H36 linear transport identity; not a measured signal velocity.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py).

### `test_lateral_impulse_distinguishes_transfer_orders`

**Purpose.** Evolve an initially localized lateral contrast under full and filtered links.

**Method.** Evolve an initially localized lateral contrast under full and filtered links.

**Inputs.** 'i': range(4) (4 pytest cases).

**Acceptance criterion.** Full receiver probability divided by t² tends to 4/81; filtered probability divided by t² tends to zero. Halving t reduces the latter. [Implementation](test_port_communication.py#L35).

**Scope.** Short-time discrimination in the native linear two-cell model.

**Quality decision.** Replaced instantaneous matrix multiplication with native time evolution and different leading transfer orders. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py).

### `test_center_impulse_initial_response_equal`

**Purpose.** Use base-channel excitation as a deliberately nondiscriminating control.

**Method.** Inject the fourth/base channel and compare the two cross-block vectors.

**Inputs.** 'i': range(4) (4 pytest cases).

**Acceptance criterion.** Vectors agree and are nonzero. [Implementation](test_port_communication.py#L53).

**Scope.** Positive control: base-only probes cannot select an interface.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py).

### `test_single_link_phase_is_gauge`

**Purpose.** Remove one link phase by a local unitary gauge change.

**Method.** Conjugate the zero-phase two-cell Hamiltonian by a phase on one whole cell.

**Inputs.** 'phase': [0, 0.3, 1.7, 3.14] (4 pytest cases).

**Acceptance criterion.** All matrix entries equal the phase-dressed Hamiltonian. [Implementation](test_port_communication.py#L66).

**Scope.** Single-link gauge identity; loops require separate treatment.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py).

### `test_reciprocity_of_time_reversal`

**Purpose.** Verify reciprocal propagator and norm conservation at each matched face.

**Method.** Exponentiate the real symmetric Hamiltonian at t=0.37 for each face.

**Inputs.** 'i': range(4) (4 pytest cases).

**Acceptance criterion.** Propagator is symmetric and unitary. [Implementation](test_port_communication.py#L78).

**Scope.** Reciprocity in this real time-independent model, not arbitrary magnetic or nonlinear dynamics.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py).

### `test_detuned_pair_energy_conserved`

**Purpose.** Check energy conservation with receiver detuning.

**Method.** Prepare a coherent two-cell superposition with nonzero energy and propagate at four detunings.

**Inputs.** 'd': [0, 0.5, 2, 8] (4 pytest cases).

**Acceptance criterion.** Norm and energy remain equal to their initial values. [Implementation](test_port_communication.py#L91).

**Scope.** Conservation test, not a detuning-dependent transfer-efficiency prediction.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py).

### `test_loop_flux_not_removable_by_local_phase`

**Purpose.** Distinguish physical loop holonomy from single-edge phase in a six-site control.

**Method.** Diagonalize a six-site ring with uniform phase and apply a nonuniform local gauge.

**Inputs.** 'phi': [0, 0.2, 1.1, np.pi] (4 pytest cases).

**Acceptance criterion.** Spectrum matches cosine dispersion and the loop product remains exp(iφ). [Implementation](test_port_communication.py#L108).

**Scope.** Minimal ring countermodel, not a full six-cell H36 network.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py).

### `test_no_immediate_transfer_to_disconnected_cell`

**Purpose.** Verify the disconnected-cell null model.

**Method.** Remove both cross blocks and exponentiate each disconnected two-cell model.

**Inputs.** 'i': range(4) (4 pytest cases).

**Acceptance criterion.** Receiver/source propagator block remains zero. [Implementation](test_port_communication.py#L130).

**Scope.** Negative control for coupling, not a finite-speed bound.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py).
