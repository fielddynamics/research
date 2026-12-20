# Proof 43 · Lean coverage

[Source](lean/FieldStiffness.lean) · [Workflow](../../.github/workflows/lean-vacancy-field-stiffness.yml)

The declarations check the marginal cost, substitution of the stationary occupancy, radial energy derivative, longitudinal derivative, complementary eigenvalue algebra, pointwise weak-field derivative bound, scaling cancellation and circular identity conditional on spherical flux. The manuscript supplies minimization, vector differentiation, integration, PDE variation, uniqueness and the limiting argument.

## Checked declarations

- `FieldStiffness.work`
- `FieldStiffness.eliminate`
- `FieldStiffness.flux`
- `FieldStiffness.longitudinal`
- `FieldStiffness.complement`
- `FieldStiffness.remainder`
- `FieldStiffness.dilation`
- `FieldStiffness.circular`

## Verification

Lean and Mathlib v4.36.0. Run the [package commands](README.md#reproduce). The workflow requires 8 axiom reports and rejects warnings, placeholders and axioms outside the standard set (`propext`, `Classical.choice`, `Quot.sound`). No empirical premise is certified by this check.

Local verification passed with Lean 4.36.0. Both `lake build` and direct elaboration completed without warnings. Every declaration listed above reported exactly the three standard axioms.
