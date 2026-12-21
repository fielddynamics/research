# Proof 48 · Lean coverage

[Source](lean/RecursiveRegistration.lean) · [Workflow](../../.github/workflows/lean-proof-48-recursive-field-closure-and-conservation-of-the-source.yml)

The formalization separates the variational argument from the Sobolev analysis. The predicate `Value ok E m` says that a real number bounds the admissible costs from below exactly when it is at most `m`. This characterizes an infimum without requiring a minimizer.

## Checked declarations

- `RecursiveRegistration.radialLaw` proves the derivative of the dimensionless density.
- `RecursiveRegistration.growth` proves both quadratic bounds.
- `RecursiveRegistration.strictResponse` proves strict increase of the radial derivative on the nonnegative axis.
- `RecursiveRegistration.minimumValue` passes from an attained minimum to the lower-bound characterization.
- `RecursiveRegistration.valueUnique` proves uniqueness of that value.
- `RecursiveRegistration.glue` transfers the global value to a set of compatible traces given restriction bounds and assembly witnesses.
- `RecursiveRegistration.orderIndependent` proves equality of the two iterated values over a general compatibility relation, assuming the indicated inner and outer infima exist. It excludes empty fibres.
- `RecursiveRegistration.shift` derives the constant-shift formula given forward and backward translations of admissible fields with the specified change in energy.
- `RecursiveRegistration.addCharges` adds two such shift identities.

The manuscript supplies the analytic hypotheses, including existence and uniqueness of the field, trace compatibility, Sobolev gluing, differentiability, the weak flux statement and the integral origin of the translation identities. The Lean proofs are abstract at those points. The finite Python examples do not certify the continuum argument.

## Verification

Direct local elaboration passed with Lean and Mathlib v4.36.0 using the repository's cached dependencies. All nine declarations reported only `propext`, `Classical.choice` and `Quot.sound`. There were no warnings or placeholders. The workflow builds the standalone package and audits the reports. See the [reproduction commands](README.md#reproduce).
