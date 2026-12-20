# Proof 44 · Lean coverage

[Source](lean/BoundVacancy.lean) · [Workflow](../../.github/workflows/lean-proof-44-open-and-bound-vacancy-laws.yml)

Lean verifies the bound vacancy root, uniqueness and ordering, cost derivatives, alternative equilibrium, slope threshold, B1 algebra, work variable under the envelope identity and the flux ratio. The error map, inverse and global_limit prove convergence of every sequence with nonnegative starting vacancy and the stated recurrence at drive q(1+q) for any nonnegative odds q. The manuscript proves the variational selection argument, comparison at fixed normalization, asymptotics, polynomial iteration analysis and two-step bound. The physical feedback and flux prescriptions remain hypotheses.

## Checked declarations

- `BoundVacancy.solution`
- `BoundVacancy.unique`
- `BoundVacancy.comparison`
- `BoundVacancy.work`
- `BoundVacancy.curvature`
- `BoundVacancy.alternate_work`
- `BoundVacancy.threshold`
- `BoundVacancy.correction_cost`
- `BoundVacancy.correction_flux`
- `BoundVacancy.select_work`
- `BoundVacancy.ratio`
- `BoundVacancy.error_step`
- `BoundVacancy.recover_error`
- `BoundVacancy.global_limit`

## Verification

Lean and Mathlib v4.36.0. Run the [package commands](README.md#reproduce). The workflow requires 14 axiom reports and rejects warnings, placeholders and axioms outside the standard set (`propext`, `Classical.choice`, `Quot.sound`). No empirical premise is certified by this check.

Local verification passed with Lean 4.36.0. Both `lake build` and direct elaboration completed without warnings. Every declaration listed above reported exactly the three standard axioms.
