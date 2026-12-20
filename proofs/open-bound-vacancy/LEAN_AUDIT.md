# Proof 44 · Lean coverage

[Source](lean/BoundVacancy.lean) · [Workflow](../../.github/workflows/lean-open-bound-vacancy.yml)

The declarations check the bound vacancy root, uniqueness, ordering, cost derivatives, alternative equilibrium, the local slope threshold and B1 cost and flux algebra. The manuscript supplies global minimization, asymptotic expansions, the iteration arguments and physical qualifications. The open balance is also checked in Proof 42.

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

## Verification

Lean and Mathlib v4.36.0. Run the [package commands](README.md#reproduce). The workflow requires 9 axiom reports and rejects warnings, placeholders and axioms outside the standard set (`propext`, `Classical.choice`, `Quot.sound`). No empirical premise is certified by this check.

Local verification passed with Lean 4.36.0. Both `lake build` and direct elaboration completed without warnings. Every declaration listed above reported exactly the three standard axioms.
