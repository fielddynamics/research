# Proof 45 · Lean coverage

[Source](lean/AngularInformation.lean) · [Workflow](../../.github/workflows/lean-proof-45-angular-information-in-the-triforce-subdivision.yml)

The real algebra of the two-stage inverse is formalized. The paper derives its moment rows from integrals. In the first stage the coefficients are rescaled by the nonzero octant moments. In the second, A and B are the first two scaled diagonal coefficients, the third equals −A−B, and the two cubic triples carry their respective moment scalings. The kernel theorem takes the implication from vanishing first-stage coefficients to the residual rows as its geometric hypothesis.

## Declarations

- `AngularInformation.cone` identifies the reference cone in coordinates.
- `AngularInformation.moment` proves the pointwise sign on the least-coordinate patch for the symmetric cubic.
- `AngularInformation.separate` proves the four-sign inversion at zero.
- `AngularInformation.octants` separates the eight scaled octant coefficients.
- `AngularInformation.lateral` recovers all eight scaled residual coefficients from the lateral rows.
- `AngularInformation.kernel` composes both stages into the zero-kernel criterion.

The continuous spherical partition, integral identities and signs of the integrated moments, basis argument, equivariance, comparison ranks and physical example are in the manuscript. The verifier checks their finite consequences and samples the integrals numerically.

## Verification

Local Lean and Mathlib v4.36.0. Both `lake build` and direct elaboration passed without warnings. Each of the six declarations reported only `propext`, `Classical.choice` and `Quot.sound`. See [reproduction commands](README.md#reproduce).
