# Proof 47 · Lean coverage

[Source](lean/DualChamber.lean) · [Workflow](../../.github/workflows/lean-proof-47-dual-chamber-equilibrium-and-the-squared-vacancy-law.yml)

## Checked declarations

| Declarations in `DualChamber` | Scope |
|---|---|
| `split_serial`, `uniform_serial` | The exact residual identity for the concrete weighted port and the product on constant inputs |
| `sharp_bounds`, `example_nonuniform` | Both inequalities for arbitrary real tiles and the 41/144 example |
| `balance` | Equivalence of the scalar fixed point and the uniform serial balance |
| `error_step`, `recover_error`, `global_limit` | Scalar convergence by the error coordinate of Proof 44, reproduced here for a standalone build |
| `orbit_pos`, `decreasing`, `chamber_limit` | Nonnegativity, order reversal and convergence of every coordinate under an interval-preserving transfer |
| `stochastic_encloses`, `serial_limit` | Every finite row-stochastic transfer preserves enclosing intervals. Componentwise convergence to the same vacancy forces the measured serial share to converge to its square. |

The convergence theorem takes a nonnegative odds parameter q, with drive x = q(1 + q). Every finite x ≥ 0 occurs by choosing q = (√(1 + 4x) − 1)/2. The trap begins with a finite upper bound B on all nonnegative initial entries. The index type can represent both chambers together. The theorem assumes the transfer maps every common interval into itself. The finite stochastic matrix lemma supplies this hypothesis for weighted averages, including a block matrix exchanging the two chambers.

The manuscript supplies the two-chamber block identification, the rank-one characterization, attainment of the sharp bounds, the explicit two-step rate and the Jacobian analysis. The assumed common drive and feedback rule are physical inputs.

## Verification

Lean and Mathlib v4.36.0. See the [package commands](README.md#reproduce). Local `lake build` and direct elaboration passed without warnings. All thirteen reports listed exactly `propext`, `Classical.choice` and `Quot.sound`.
