# Gravitational settlement

**31 executed cases · 8 test functions · final quality edition**

Independently check the variational consequences of collective settlement and challenge the determinant normalization.

[Source register](../DISCOVERY_SOURCES.md) · [Quality audit](../DISCOVERY_AUDIT.md) · [Case results](../discovery-case-results.csv)

## Run

```bash
python -m pytest -q tests/gravitational-settlement/
```

## Test catalogue

| Test | Cases | Role |
|---|---:|---|
| [`test_flux_is_energy_gradient`](test_gravitational_settlement.py#L20) | 4 | Research diagnostic / countermodel |
| [`test_flux_jacobian_eigenvalues`](test_gravitational_settlement.py#L35) | 4 | Research diagnostic / countermodel |
| [`test_work_minimum_from_independent_optimization`](test_gravitational_settlement.py#L50) | 4 | Research diagnostic / countermodel |
| [`test_projected_face_local_saturation_breaks_isotropy`](test_gravitational_settlement.py#L69) | 4 | Research diagnostic / countermodel |
| [`test_alternative_capacity_preserves_symmetry_not_target`](test_gravitational_settlement.py#L86) | 4 | Research diagnostic / countermodel |
| [`test_determinant_and_trace_are_distinct_response_observables`](test_gravitational_settlement.py#L104) | 4 | Regression / control |
| [`test_same_trace_and_dimension_do_not_fix_collective_determinant`](test_gravitational_settlement.py#L118) | 3 | Strengthened discriminator |
| [`test_recursive_depth_changes_determinant_exponent`](test_gravitational_settlement.py#L136) | 4 | Regression / control |

## Findings

Equal trace and dimension can conceal different determinants. Independent optimization and numerical differentiation check the inherited work law, not its microscopic selection. All cases passed; these are model diagnostics, not independent physical confirmations.

## Next research gate

Derive the collective vacancy and work map from native H36 dynamics; derive rather than insert α or 17/13, and justify the selected recursion depth.

## Individual test specifications

### `test_flux_is_energy_gradient`

**Purpose.** Compare effective energy gradient to constitutive flux.

**Method.** Differentiate the scalar effective energy at four drive magnitudes using centered differences.

**Inputs.** 'r': [0.01, 0.1, 1, 10] (4 pytest cases).

**Acceptance criterion.** Gradient equals μ(r)x. [Implementation](test_gravitational_settlement.py#L20).

**Scope.** Verification of Proof 27 under its premises, not derivation of vacancy from H36.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/collective-tetrad-settlement/PROOF.md).

### `test_flux_jacobian_eigenvalues`

**Purpose.** Check numerical Jacobian against the transverse and longitudinal eigenvalues.

**Method.** Differentiate the vector flux in three independent directions and diagonalize its Jacobian.

**Inputs.** 'r': [0.01, 0.1, 1, 10] (4 pytest cases).

**Acceptance criterion.** Two transverse eigenvalues μ and one radial μ+r/(1+r)². [Implementation](test_gravitational_settlement.py#L35).

**Scope.** Static flux ellipticity away from zero; no relativistic stability claim.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/collective-tetrad-settlement/PROOF.md).

### `test_work_minimum_from_independent_optimization`

**Purpose.** Recover the stationary response by independent constrained optimization.

**Method.** Minimize the constrained work potential numerically without inserting its analytic minimizer.

**Inputs.** 'r': [0.01, 0.1, 1, 10] (4 pytest cases).

**Acceptance criterion.** Optimizer converges to x/(1+r). [Implementation](test_gravitational_settlement.py#L50).

**Scope.** Independent numerical check of the inherited convex energy, not proof of its physical source.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/collective-tetrad-settlement/PROOF.md).

### `test_projected_face_local_saturation_breaks_isotropy`

**Purpose.** Construct equal-norm directional drives with distinct projected face-local responses.

**Method.** Compare two equal-norm zero-sum face drives under projected componentwise saturation and shared vacancy.

**Inputs.** 'r': [0.1, 0.5, 2, 8] (4 pytest cases).

**Acceptance criterion.** Face-local responses have unequal norms; collective responses have equal norms. [Implementation](test_gravitational_settlement.py#L69).

**Scope.** Counterexample to isotropy from projection alone.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/collective-tetrad-settlement/PROOF.md).

### `test_alternative_capacity_preserves_symmetry_not_target`

**Purpose.** Discriminate an alternative isotropic saturation function.

**Method.** Evaluate an alternative radial saturation on axes and in its limiting regimes.

**Inputs.** 'r': [0.1, 0.5, 2, 8] (4 pytest cases).

**Acceptance criterion.** Same endpoint limits and isotropy, different finite response. [Implementation](test_gravitational_settlement.py#L86).

**Scope.** Endpoint and symmetry conditions alone do not force degree-one law.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/collective-tetrad-settlement/PROOF.md).

### `test_determinant_and_trace_are_distinct_response_observables`

**Purpose.** Distinguish determinant and mean trace responses on the same 21-dimensional sector.

**Method.** Compute the log determinant and normalized trace of αI21 for several gains.

**Inputs.** 'alpha': [0.00729735256, 0.02, 0.2, 0.8] (4 pytest cases).

**Acceptance criterion.** Log determinant is 21 log α and differs from log(mean eigenvalue). [Implementation](test_gravitational_settlement.py#L104).

**Scope.** Conditional uniform attenuation; does not select α or prove determinant is work.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/recursive-field-closure-response/README.md).

### `test_same_trace_and_dimension_do_not_fix_collective_determinant`

**Purpose.** Compare positive 21-mode gains with identical mean and unequal eigenvalues.

**Method.** Compare positive 21-mode gains with identical mean and unequal eigenvalues.

**Inputs.** 'spread': [0.01, 0.05, 0.15] (3 pytest cases).

**Acceptance criterion.** Trace agrees exactly while nonuniform determinant is strictly smaller; a basis rotation cannot restore the uniform result. [Implementation](test_gravitational_settlement.py#L118).

**Scope.** Countermodel to inferring determinant normalization from counts or trace.

**Quality decision.** Same trace and dimension but distinct determinants directly challenge normalization inference. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/recursive-field-closure-response/README.md).

### `test_recursive_depth_changes_determinant_exponent`

**Purpose.** Test determinant exponent at multiple recursion depths.

**Method.** Build actual block-diagonal gain operators for depths one through four.

**Inputs.** 'depth': [1, 2, 3, 4] (4 pytest cases).

**Acceptance criterion.** Dimension and log determinant follow the geometric-series exponent. [Implementation](test_gravitational_settlement.py#L136).

**Scope.** Depth sensitivity; does not derive physical stopping at three grades.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/recursive-field-closure-response/README.md).
