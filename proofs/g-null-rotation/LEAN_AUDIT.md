# Lean audit: G's Graded Operator as Sierpiński Blocks (Proof 12)

| | |
|---|---|
| **Formalisation source** | [`lean/GNullRotation.lean`](lean/GNullRotation.lean) |
| **Toolchain** | Lean 4.36.0, Lean core only (no Mathlib) |
| **Build status** | **Passed** on GitHub Actions, run [50438174422](https://github.com/fielddynamics/research/actions/runs/50438174422), 19 December 2026; local `lake build` also clean |
| **Axioms** | 43 `#print axioms` reports. Locally every theorem depends only on Lean's standard axioms (`propext`, `Quot.sound`, and in a few cases `Classical.choice`), or on none. No `sorry`, no custom axiom, no native decision procedure. |
| **Method** | Explicit finite models; the finite checks are kernel `decide +kernel` proofs, the general statements are ordinary proofs. |
| **Reproduce** | `cd proofs/g-null-rotation/lean`, then `lake build`. No Mathlib cache is needed. |
| **CI** | [`lean-g-null-rotation.yml`](../../.github/workflows/lean-g-null-rotation.yml) rebuilds on every change and fails on any warning, `sorry`, missing axiom report or non-standard axiom. [![Lean proof](https://github.com/fielddynamics/research/actions/workflows/lean-g-null-rotation.yml/badge.svg)](https://github.com/fielddynamics/research/actions/workflows/lean-g-null-rotation.yml) |

**What is formalised is the mathematics.** Python checks are separate and are not added to the Lean theorem count.

## Statement coverage

| Manuscript | Lean statements | Limitations |
|---|---|---|
| Theorem 1 | `S2_is_A_tensor_A`, `S4_is_A_tensor4`, `S4_lucas`, `S2_exp`, `S4_exp`, `traces_and_areas` | `S_m = e^L` is checked as the finite series `m! S_m = Σ (m!/k!) L^k` with `L^{m+1} = 0`. Checked for the blocks used, `m = 2, 4`. |
| Theorem 2 | `Ms_traces`, `Ms_triangular`, `S4_invertible` | Checked at the three states `s = 1, 0, −1`. The spectra follow from triangularity; `det e^X = e^{tr X}` is standard and not formalised. |
| Theorem 3 | `S2_vec`, `LamA_represents_S2`, `LamA_null_rotation`, `LamA_fixed_plane`, `lorU_y_axis` | Real Lorentz transformations are represented in light-cone coordinates `u = (t+z, t−z, x, y)`; `Cre`, `Cim` tie `Λ_A` to `S₂`. Orthochronous is checked on a future timelike vector, not on the whole cone. The one-parameter remark is not formalised. |
| Theorem 4 | `hadamard_factorisation`, `hadamard_half_turn`, `middle_factor_boost` | Checked for `m = 1, 2, 4`. `cosh ln 2 = 5/4` is entered through `e^η = 2`; no real analysis is used. |
| Theorem 5 | `tensor_block_even`, `field_origin_state`, `parity_is_not_tetB`, `characters`, `trace_is_square` | The trace classification of `SL(2,ℂ)` (Beardon) and the loxodromic example are standard and not formalised. |
| Theorem 6 | `nilpotency_indices`, `S4_commutes_with_exchange`, `rank_*` certificates, `chain_lengths` | Ranks are proved by integer certificates (a nonsingular minor and a factorisation); the step from ranks to chain lengths is the standard Jordan count, stated arithmetically. The `𝔰𝔩₂` interpretation is not formalised. |
| Theorem 7 | `tetrad_frame` | Complete, with `η = diag(1, −1, −1, −1)`. |
| Theorem 8 | `null_tetrad`, `hadamard_combinations` | Components and products are checked over Gaussian integers. The bound "at most two real light rays in any spinor reading" is not formalised. |

**Verdict:** the finite and algebraic statements listed above build with no `sorry`, no warnings and standard axioms only. The rows marked as not formalised remain prose proofs or citations, and no physical premise is formalised.
