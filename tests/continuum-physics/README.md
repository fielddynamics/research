# Continuum physics

**24 executed cases · 8 test functions · final quality edition**

Probe diamond acoustic dispersion, spatial-gradient consistency and long-wave alternatives.

[Source register](../DISCOVERY_SOURCES.md) · [Quality audit](../DISCOVERY_AUDIT.md) · [Case results](../discovery-case-results.csv)

## Run

```bash
python -m pytest -q tests/continuum-physics/
```

## Test catalogue

| Test | Cases | Role |
|---|---:|---|
| [`test_quartic_dispersion_expansion_general_direction`](test_continuum_physics.py#L13) | 2 | Research diagnostic / countermodel |
| [`test_leading_stiffness_is_direction_independent`](test_continuum_physics.py#L29) | 2 | Regression / control |
| [`test_anisotropy_decreases_under_refinement`](test_continuum_physics.py#L42) | 4 | Research diagnostic / countermodel |
| [`test_walsh_gradient_has_second_order_error`](test_continuum_physics.py#L55) | 2 | Research diagnostic / countermodel |
| [`test_uniform_offset_does_not_source_walsh_gradient`](test_continuum_physics.py#L71) | 2 | Regression / control |
| [`test_gapless_schur_complement_requires_counterterm`](test_continuum_physics.py#L86) | 4 | Research diagnostic / countermodel |
| [`test_spherical_flux_independent_of_radius`](test_continuum_physics.py#L103) | 4 | Regression / control |
| [`test_screened_green_function_not_inverse_square`](test_continuum_physics.py#L124) | 4 | Regression / control |

## Findings

The scalar diamond band exhibits the predicted leading stiffness and refinement behavior. Green-function tests are conventional benchmarks; they do not derive gravity from H36. All cases passed; these are model diagnostics, not independent physical confirmations.

## Next research gate

Establish a gapless circulating native band with a derived source vertex and units, then test relativistic dispersion, polarization and lensing.

## Individual test specifications

### `test_quartic_dispersion_expansion_general_direction`

**Purpose.** Compare general-direction dispersion with the quartic Taylor expansion.

**Method.** Evaluate exact diamond acoustic eigenvalue along four seeded directions and compare quartic expansion.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Absolute residual at |k|=0.04 stays within 2×10⁻⁹. [Implementation](test_continuum_physics.py#L13).

**Scope.** Long-wavelength scalar band, not full H36 continuum.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/latest/README.md).

### `test_leading_stiffness_is_direction_independent`

**Purpose.** Measure isotropic leading stiffness across deterministic directions.

**Method.** Sample unit directions at |k|=0.001 and estimate band/|k|².

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Leading coefficient equals two within numerical tolerance. [Implementation](test_continuum_physics.py#L29).

**Scope.** Isotropy at leading order; not exact lattice rotational symmetry.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/latest/README.md).

### `test_anisotropy_decreases_under_refinement`

**Purpose.** Measure anisotropy decay under lattice refinement.

**Method.** Compare axis and body-diagonal dispersion at each spacing and half spacing.

**Inputs.** 'k': [0.025, 0.05, 0.1, 0.2] (4 pytest cases).

**Acceptance criterion.** Relative anisotropy drops by approximately a factor of four. [Implementation](test_continuum_physics.py#L42).

**Scope.** Refinement diagnostic; no physical lattice spacing inferred.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/latest/README.md).

### `test_walsh_gradient_has_second_order_error`

**Purpose.** Measure second-order consistency of the Walsh gradient for a smooth wave.

**Method.** Reconstruct gradient of a smooth sine field from eight cube corners at two sampling scales.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Error decreases by a factor of approximately four. [Implementation](test_continuum_physics.py#L55).

**Scope.** Second-order static reconstruction, not causal dynamical propagation.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/read-settle-register-bridge/READ_SETTLE_REGISTER_BRIDGE.md).

### `test_uniform_offset_does_not_source_walsh_gradient`

**Purpose.** Test insensitivity of the gradient read to constant offsets.

**Method.** Add a constant offset to samples of a linear field and apply the Walsh gradient.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Gradient remains unchanged. [Implementation](test_continuum_physics.py#L71).

**Scope.** Constant-mode rejection for this finite read.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/read-settle-register-bridge/READ_SETTLE_REGISTER_BRIDGE.md).

### `test_gapless_schur_complement_requires_counterterm`

**Purpose.** Show the explicit counterterm is necessary for the candidate gapless Schur complement.

**Method.** Evaluate the Schur complement of a two-mode stiffness, then remove its counterterm.

**Inputs.** 'kappa': [0.2, 0.5, 1, 3] (4 pytest cases).

**Acceptance criterion.** Tuned model has Dk² response; bare model has a negative eigenvalue at small k. [Implementation](test_continuum_physics.py#L86).

**Scope.** Conditional gapless benchmark; no native mechanism selecting counterterm.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/latest/README.md).

### `test_spherical_flux_independent_of_radius`

**Purpose.** Integrate the Coulomb benchmark flux on spheres of different radii.

**Method.** Numerically differentiate 1/r at spherical quadrature points and integrate normal flux.

**Inputs.** 'r': [1, 2, 4, 8] (4 pytest cases).

**Acceptance criterion.** Surface flux equals 4π for all four radii. [Implementation](test_continuum_physics.py#L103).

**Scope.** Independent Coulomb benchmark, not evidence that GFD generates this Green function.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/latest/README.md).

### `test_screened_green_function_not_inverse_square`

**Purpose.** Compare screened and unscreened force laws as a continuum countermodel.

**Method.** Differentiate exp(−mr)/r numerically and compare with the analytic screened force.

**Inputs.** 'r': [0.5, 1, 2, 4] (4 pytest cases).

**Acceptance criterion.** Derivative matches screened expression and is below inverse-square force. [Implementation](test_continuum_physics.py#L124).

**Scope.** Massive scalar countermodel; no physical screening scale inferred.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/latest/README.md).
