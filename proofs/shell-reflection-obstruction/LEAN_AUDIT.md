# Lean audit: Shell Reflection and the Limits of a Common Binding Forecast (Proof 32)

| | |
|---|---|
| **Formalisation source** | [`lean/ShellReflectionObstruction.lean`](lean/ShellReflectionObstruction.lean) and [the grid supplement](lean/GridInverse.lean) |
| **Toolchain** | Lean 4.36.0, Lean core only (no Mathlib) |
| **Build status** | Original 29 reports passed on GitHub Actions, run [50438174404](https://github.com/fielddynamics/research/actions/runs/50438174404), 19 December 2026; the separate `GridInverse` target was checked locally with Lean 4.36.0 |
| **Axioms** | 33 `#print axioms` reports. Locally every theorem depends only on Lean's standard axioms (`propext`, `Quot.sound`, and in a few cases `Classical.choice`), or on none. No `sorry`, no custom axiom, no native decision procedure. |
| **Method** | Explicit finite models; the finite checks are kernel `decide +kernel` proofs, the general statements are ordinary proofs. |
| **Reproduce** | `cd proofs/shell-reflection-obstruction/lean`, then `lake build`. No Mathlib cache is needed. |
| **CI** | [`lean-shell-reflection-obstruction.yml`](../../.github/workflows/lean-shell-reflection-obstruction.yml) rebuilds on every change and fails on any warning, `sorry`, missing axiom report or non-standard axiom. [![Lean proof](https://github.com/fielddynamics/research/actions/workflows/lean-shell-reflection-obstruction.yml/badge.svg)](https://github.com/fielddynamics/research/actions/workflows/lean-shell-reflection-obstruction.yml) |

**What is formalised is the mathematics.** Python checks are separate and are not added to the Lean theorem count.

## Statement coverage

| Manuscript | Lean statements | Limitations |
|---|---|---|
| Theorem 1 | `reflect_first`, `reflect_second`, `shell_reflection` | Proved for any load function symmetric under `k ↦ L − k` and any `Φ`; the corner identities hold in any codomain, the mixed-difference form is stated for integer values. |
| Six-pair shell | `loads`, `shared_load_values`, `folded_form` | Exact rationals. |
| Lemma 1 | `prefix_traces`, `K*_projection_*`, `K_symmetric`, `prefix_contrasts` | For `M = 192 K_j`, Lean checks symmetry and `M² = 192 M`. Dividing by `192²` gives `K_j² = K_j`. Thus `K_j` is an orthogonal projection and its rank equals its trace. |
| Theorem 2 | `symmetry_difference`, `wigner_difference`, `pair_minimax` | The pair minimax lemma is formalised; the characterisation of the forecast class (interpolation through `h_i`) is not. |
| Theorem 3 | `signed_load`, `floor_signed` | The signed load and the vector `w` are checked; the general inequality `|w·v| ≤ ‖w‖₁‖v‖∞` and attainment are not formalised. |
| Corollary | `table_values`, `floor_at_fixed_a`, `floor_free_a`, `floor_signed` | All numbers are recomputed in Lean from the 19 AME2020 mass excesses. The lower bound for every `a` is argued in prose; Lean checks its value and its attainment at `a⋆`. |
| [Chapter 9 supplement](reconstruction.pdf) | `Grid.row`, `Grid.inverse`, `Grid.prefix_zero`, `Grid.kernel` | All rectangular sizes with integer entries, including empty sums. Lean indexes each square by its lower corner. The PDF proves the real-valued version by the same additions and subtractions. |
| Remark | — | The uncertainty propagation is not formalised. |

**Verdict:** the finite and algebraic statements listed above build with no `sorry`, no warnings and standard axioms only. The rows marked as not formalised remain prose proofs or citations, and no physical premise is formalised.
