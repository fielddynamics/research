# Field Origin response

**12 executed cases · 6 test functions · final quality edition**

Use the inherited stationary Flower-port projection, measuring directional susceptibility and its scope.

[Source register](../DISCOVERY_SOURCES.md) · [Quality audit](../DISCOVERY_AUDIT.md) · [Case results](../discovery-case-results.csv)

## Run

```bash
python -m pytest -q tests/field-origin/
```

## Test catalogue

| Test | Cases | Role |
|---|---:|---|
| [`test_arbitrary_complex_port_sum_matches_inherited_reduction`](test_field_origin.py#L39) | 2 | Regression / control |
| [`test_individual_ports_metric_self_adjoint`](test_field_origin.py#L54) | 2 | Regression / control |
| [`test_directional_stationary_tangent_matches_finite_difference`](test_field_origin.py#L68) | 2 | Research diagnostic / countermodel |
| [`test_nonlinear_port_mixing_has_quadratic_leading_residual`](test_field_origin.py#L88) | 2 | Strengthened discriminator |
| [`test_unprojected_port_drive_can_leave_matched_subspace`](test_field_origin.py#L117) | 2 | Research diagnostic / countermodel |
| [`test_core_intensity_is_not_complete_state_observable`](test_field_origin.py#L137) | 2 | Research diagnostic / countermodel |

## Findings

Mixed-port residuals scale quadratically on the chosen stationary branch. Their magnitudes exceed the independently computed frozen-gain response by more than a factor of ten at the selected drives. Nonadditivity alone would not establish feedback. All cases passed; these are model diagnostics, not independent physical confirmations.

## Next research gate

Extend beyond the fixed-orientation branch to the native complex state, test stability and derive physical source normalization before identifying susceptibility with a clock or gravity.

## Individual test specifications

### `test_arbitrary_complex_port_sum_matches_inherited_reduction`

**Purpose.** Check sum of complex projected port maps against the inherited reduction.

**Method.** Generate unit complex orientations and project all four port matrices with the inherited metric.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Sum equals the explicit three-coordinate reduction T. [Implementation](test_field_origin.py#L39).

**Scope.** Matched-state projection, not arbitrary full-cell transport.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-orbital-throat-bridge/README.md).

### `test_individual_ports_metric_self_adjoint`

**Purpose.** Check self-adjointness in the induced metric for each port.

**Method.** Evaluate the metric adjoint of each projected complex port.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** GB equals B†G for every port. [Implementation](test_field_origin.py#L54).

**Scope.** Metric self-adjointness in the fixed-orientation sector.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-orbital-throat-bridge/README.md).

### `test_directional_stationary_tangent_matches_finite_difference`

**Purpose.** Compare directional susceptibility from the augmented Jacobian to numerical stationary solves.

**Method.** Differentiate the constrained stationary equation by an augmented tangent system and solve at ±ε.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Centered derivative of the stationary solution agrees with the tangent. [Implementation](test_field_origin.py#L68).

**Scope.** Local derivative of the inherited real stationary branch, not a measured clock response.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-orbital-throat-bridge/README.md).

### `test_nonlinear_port_mixing_has_quadratic_leading_residual`

**Purpose.** Compute mixed-port stationary response at three decreasing drive scales.

**Method.** Compute mixed-port stationary response at three decreasing drive scales.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Nonadditive residual is resolved above solver error and shrinks quadratically as drive halves and exceeds the frozen-gain eigenvector response. [Implementation](test_field_origin.py#L88).

**Scope.** Inherited stationary nonlinear gain, not proof of microscopic dynamics.

**Quality decision.** Measures nonlinear order across refinement rather than an arbitrary nonzero residual. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-orbital-throat-bridge/README.md).

### `test_unprojected_port_drive_can_leave_matched_subspace`

**Purpose.** Construct an excitation outside the matched subspace and check residual outside it after overlap.

**Method.** Find a unit vector orthogonal to the matched port embedding using SVD and propagate it through W.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Nonzero output remains outside the projected sector. [Implementation](test_field_origin.py#L117).

**Scope.** Counterexample to arbitrary-port closure in three coordinates.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-orbital-throat-bridge/README.md).

### `test_core_intensity_is_not_complete_state_observable`

**Purpose.** Show that equal core intensity and norm can conceal distinct overlap.

**Method.** Flip the core coordinate sign at fixed G-normalized intensity.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Norm and core intensity agree, but overlap χ differs. [Implementation](test_field_origin.py#L137).

**Scope.** Intensity is not a complete state observable; not a physical mass relation.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-orbital-throat-bridge/README.md).
