# Proof 43 · Lean coverage

[Source](lean/FieldStiffness.lean) · [Workflow](../../.github/workflows/lean-proof-43-vacancy-energy-field-stiffness-and-the-deep-field-limit.yml)

Lean checks the marginal cost, stationary substitution, radial and longitudinal derivatives, complementary eigenvalue algebra, energy growth bounds, weak-field remainder, rescaled flux error, scaling cancellation and circular identity conditional on the spherical flux. The central obstruction rules out a linear bound at sufficiently small radii given the radial balance. The vector calculus, direct method in Sobolev space, weak PDE, radial integration and limiting arguments remain manuscript proofs.

## Checked declarations

- `FieldStiffness.work`
- `FieldStiffness.eliminate`
- `FieldStiffness.flux`
- `FieldStiffness.longitudinal`
- `FieldStiffness.complement`
- `FieldStiffness.remainder`
- `FieldStiffness.dilation`
- `FieldStiffness.circular`
- `FieldStiffness.growth`
- `FieldStiffness.centre_obstruction`
- `FieldStiffness.scaled_error`

## Verification

Lean and Mathlib v4.36.0. Run the [package commands](README.md#reproduce). The workflow requires 11 axiom reports and rejects warnings, placeholders and axioms outside the standard set (`propext`, `Classical.choice`, `Quot.sound`). No empirical premise is certified by this check.

Local verification passed with Lean 4.36.0. Both `lake build` and direct elaboration completed without warnings. Every declaration listed above reported exactly the three standard axioms.
