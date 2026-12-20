# Lean audit: A Hadamard Cycle for the Gravitational Coupling (Proof 35)

| | |
|---|---|
| **Formalisation source** | [`lean/HadamardGravity.lean`](lean/HadamardGravity.lean) |
| **Toolchain** | Lean 4.36.0, Lean core only (no Mathlib) |
| **Build status** | **Passed** on GitHub Actions, [run 50662869700](https://github.com/fielddynamics/research/actions/runs/50662869700) at [3ff4ec1](https://github.com/fielddynamics/research/commit/3ff4ec1a24d2f2ceebb38394bdeb4d589616a958) |
| **Axioms** | 61 `#print axioms` reports. Each theorem depends only on Lean's standard axioms (`propext`, `Quot.sound`, and in a few cases `Classical.choice`), or on none. No `sorry`, no custom axiom, no native decision procedure. |
| **Method** | Explicit finite models; the finite checks are kernel `decide +kernel` proofs, the general statements are ordinary proofs. |
| **Reproduce** | `cd proofs/hadamard-gravity/lean`, then `lake build`. No Mathlib cache is needed. |
| **CI** | [`lean-hadamard-gravity.yml`](../../.github/workflows/lean-hadamard-gravity.yml) rebuilds on changes to the Lean package or its workflow and fails on any warning, `sorry`, missing axiom report or non-standard axiom. [![Lean proof](https://github.com/fielddynamics/research/actions/workflows/lean-hadamard-gravity.yml/badge.svg)](https://github.com/fielddynamics/research/actions/workflows/lean-hadamard-gravity.yml) |

**What is formalised is the mathematics.** Python checks are separate and are not added to the Lean theorem count.

## Statement coverage

| Manuscript | Lean statements | Limitations |
|---|---|---|
| Theorem 1 | `iter_formula`, `cyc_succ_left`, `cyc_rotate`, `cyc_start`, `circuit_return`, `intensity_of_return` | Proved for amplitudes in any commutative monoid, on the basis; the operator identity follows by linearity. `|det T|² = ∏ pᵢ` is stated for any multiplicative map. |
| Proposition | `grade_scans`, `grade_recovery`, `grade_example` | The claim that no two linear measurements suffice is not formalised. |
| Section 2, Lemma 1 | `f4_field`, `digits_mk`, `fadd_six`, `fmul_add_left`, `dot_vadd`, `ftr_add`, `sgnF_add_tr`, `chi_mul`, `chi_sum`, `sumF_congr`, `vadd_eq_zero`, `walsh_orthogonal`, `chi_symm`, `lemma1_triple_sums`, `lemma1_turn`, `lemma1_grades`, `orth_*`, `lemma1_orthogonal` | Complete in the integer scaling `u_[v] · √192`. |
| Lemma 2 | `lemma2_cycle` | Complete. |
| Link to [Proof 36](../frobenius-closure-cost/) | `liftedPeriod`, `normBuckets` | The first return of the starting vector occurs at step 63. The 21 projective exponents split into seven triples by residue modulo seven. Adding 21 or 42 preserves the ninth-power exponent modulo 63. |
| Section 3, Theorem 2 | `local_return`, `mask_traces`, `linProd_slope`, `theorem2_slopes`, `curvature_ratios` | Slopes are read with dual numbers; the masks are checked on the 21 Singer positions. The operators `D_j`, `U`, `E` on all 64 addresses are not formalised; their diagonal values on `𝒱` are. |
| Section 4 | `route_obstruction` | Checked as finite facts. |
| Section 5, Theorem 3 | `singer_set`, `perfect_difference_set`, `scan_invertible`, `missed_change` | Invertibility by the integer adjugate. The norm bound `‖Bz‖ ≥ ‖z‖` and the Corollary (Hadamard's inequality) are not formalised. |
| Theorem 4 | — | Not formalised: the variational field equation, Green's function and point limit are analytic. |
| Section 7 | `one_loop_order` | Only the first-order bookkeeping `(1+aδ)²/(1+bδ) = 1 + (2a−b)δ`. The CODATA arithmetic is checked in Python. |
| Physics | — | The routing, source law and the scale `|t|² = α` are physical premises, outside any formalisation. |

**Verdict:** the finite and algebraic statements listed above build with no `sorry`, no warnings and standard axioms only. The rows marked as not formalised remain prose proofs or citations, and no physical premise is formalised.
