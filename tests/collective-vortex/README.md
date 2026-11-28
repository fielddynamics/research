# Collective vortex dynamics

**20 executed cases · 8 test functions · final quality edition**

Separate phase-dependent axial circulation from intensity and verify constraints of native linear evolution.

[Source register](../DISCOVERY_SOURCES.md) · [Quality audit](../DISCOVERY_AUDIT.md) · [Case results](../discovery-case-results.csv)

## Run

```bash
python -m pytest -q tests/collective-vortex/
```

## Test catalogue

| Test | Cases | Role |
|---|---:|---|
| [`test_axial_covariance_under_proper_rotation`](test_collective_vortex.py#L13) | 2 | Regression / control |
| [`test_axial_is_even_under_spatial_parity_odd_under_conjugation`](test_collective_vortex.py#L27) | 2 | Regression / control |
| [`test_phase_controls_circulation_at_fixed_intensity`](test_collective_vortex.py#L40) | 4 | Research diagnostic / countermodel |
| [`test_axial_bound_and_global_phase_invariance`](test_collective_vortex.py#L52) | 2 | Regression / control |
| [`test_native_evolution_preserves_norm_energy`](test_collective_vortex.py#L65) | 4 | Regression / control |
| [`test_native_bond_current_continuity`](test_collective_vortex.py#L81) | 2 | Regression / control |
| [`test_dark_subspace_is_invariant_and_filtered_link_cannot_recruit`](test_collective_vortex.py#L98) | 2 | Strengthened discriminator |
| [`test_vortex_perturbation_linear_distance_not_attraction`](test_collective_vortex.py#L121) | 2 | Research diagnostic / countermodel |

## Findings

The full five-dimensional dark eigenspaces remain localized through filtered links, while full overlap can couple them. Quadratic axial identities are controls, not evidence for spontaneous vortex formation. All cases passed; these are model diagnostics, not independent physical confirmations.

## Next research gate

Construct a nonlinear circulating background and test stability by the full perturbation spectrum, rather than infer attraction or a self-sustaining physical core from a stationary witness.

## Individual test specifications

### `test_axial_covariance_under_proper_rotation`

**Purpose.** Rotate complex vectors and compare their axial reads.

**Method.** Generate complex three-component states and proper orthogonal rotations.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Axial vector transforms as C(Qz)=QC(z). [Implementation](test_collective_vortex.py#L13).

**Scope.** Quadratic axial read, not dynamical vortex creation.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/latest/README.md).

### `test_axial_is_even_under_spatial_parity_odd_under_conjugation`

**Purpose.** Check axial parity and reversal of chirality under conjugation.

**Method.** Apply spatial inversion and complex conjugation to the same complex vector.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Inversion preserves the axial read; conjugation reverses it. [Implementation](test_collective_vortex.py#L27).

**Scope.** Algebraic chirality; no assignment of physical electric charge.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/latest/README.md).

### `test_phase_controls_circulation_at_fixed_intensity`

**Purpose.** Vary relative phase at fixed norm and measure circulation.

**Method.** Vary relative phase between equal-magnitude orthogonal components.

**Inputs.** 'theta': [0, 0.2, 1.2, 2.9] (4 pytest cases).

**Acceptance criterion.** Norm stays one and axial component is sin θ. [Implementation](test_collective_vortex.py#L40).

**Scope.** Fixed-intensity counterexample to intensity-only circulation.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/latest/README.md).

### `test_axial_bound_and_global_phase_invariance`

**Purpose.** Check the axial bound and invariance under common phase.

**Method.** Use random complex vectors and a common phase shift.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Axial magnitude is bounded by total squared norm and phase invariant. [Implementation](test_collective_vortex.py#L52).

**Scope.** Finite complex-vector identity, not physical clock capacity.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/latest/README.md).

### `test_native_evolution_preserves_norm_energy`

**Purpose.** Measure native conservation under time evolution.

**Method.** Evolve a normalized complex native state at four times.

**Inputs.** 'time': [0.1, 0.5, 1.0, 2.0] (4 pytest cases).

**Acceptance criterion.** Norm and Hamiltonian expectation are constant. [Implementation](test_collective_vortex.py#L65).

**Scope.** Linear Hermitian dynamics only.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md).

### `test_native_bond_current_continuity`

**Purpose.** Compare antisymmetric bond current divergence with state-density derivative.

**Method.** Calculate antisymmetric edge currents and direct Schrödinger density derivatives.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Net row current equals density derivative at every coordinate. [Implementation](test_collective_vortex.py#L81).

**Scope.** Local continuity for the supplied graph; not physical mass flux.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md).

### `test_dark_subspace_is_invariant_and_filtered_link_cannot_recruit`

**Purpose.** Propagate the entire five-dimensional dark eigenspace through a two-cell link.

**Method.** Propagate the entire five-dimensional dark eigenspace through a two-cell link.

**Inputs.** 'energy': [0, 2] (2 pytest cases).

**Acceptance criterion.** Filtered links leave all five modes localized and full links couple at least one; the full filtered observation remains zero. [Implementation](test_collective_vortex.py#L98).

**Scope.** Linear native transport; distinguishes observation and recruitment.

**Quality decision.** Replaced repeated single-vector darkness check with whole-eigenspace two-cell recruitment discrimination. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md).

### `test_vortex_perturbation_linear_distance_not_attraction`

**Purpose.** Show that unitary evolution does not dynamically attract nearby states.

**Method.** Propagate two nearby states under the same unitary operator.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Their distance stays unchanged. [Implementation](test_collective_vortex.py#L121).

**Scope.** Counterexample to attraction in linear evolution; does not rule out nonlinear synchronization.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md).
