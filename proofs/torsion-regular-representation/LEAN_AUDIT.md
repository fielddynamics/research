# Lean audit: Torsion as the Regular Representation of S₄ (Proof 5)

| | |
|---|---|
| **Formalisation source** | [`lean/TorsionRegularRepresentation.lean`](lean/TorsionRegularRepresentation.lean) |
| **Toolchain** | Lean 4.36.0, Lean core only (no Mathlib) |
| **Build status** | **Passed** on GitHub Actions, run [50438174470](https://github.com/fielddynamics/research/actions/runs/50438174470), 19 December 2026; local `lake build` also clean |
| **Axioms** | 42 `#print axioms` reports. Locally every theorem depends only on Lean's standard axioms (`propext`, `Quot.sound`, and in a few cases `Classical.choice`), or on none. No `sorry`, no custom axiom, no native decision procedure. |
| **Method** | Explicit finite models; the finite checks are kernel `decide +kernel` proofs, the general statements are ordinary proofs. |
| **Reproduce** | `cd proofs/torsion-regular-representation/lean`, then `lake build`. No Mathlib cache is needed. |
| **CI** | [`lean-torsion-regular-representation.yml`](../../.github/workflows/lean-torsion-regular-representation.yml) rebuilds on every change and fails on any warning, `sorry`, missing axiom report or non-standard axiom. [![Lean proof](https://github.com/fielddynamics/research/actions/workflows/lean-torsion-regular-representation.yml/badge.svg)](https://github.com/fielddynamics/research/actions/workflows/lean-torsion-regular-representation.yml) |

**What is formalised is the mathematics.** Python checks are separate and are not added to the Lean theorem count.

## Statement coverage

| Manuscript | Lean statements | Limitations |
|---|---|---|
| Setting | `perm_injective`, `perm_distinct`, `perm_complete`, `perm_comp`, `inv_comp`, `act_comp` | `S₄` is an explicit table of 24 permutations, proved to be all of them; the action is a left action. Tensors are integer-valued functions `t a b c`; over ℝ the same matrices apply. |
| Lemma (two orbits) | `tau_is_23`, `tau_fixes_t001`, `tau_negates_t023`, `stab_t001`, `stab_t023`, `two_orbits`, `incident_count` | Complete. |
| Theorem 1 | `xi_orbit_spans`, `xi_orbit_independent`, `xi_split`, `phi_equivariant`, `basis_coord` | The 24 vectors `σξ` form a basis (integer certificate `N·M = M·N = 2I`) and `Φ` intertwines the action. |
| Corollary 1 | `chiT_regular`, `chiInc_values`, `chiNon_values`, `corollary1_multiplicities`, `sgn_matches_class` | Multiplicities are computed from the character table of `S₄`, which is entered, not derived. The identification of `T_inc`, `T_non` with induced modules is not formalised; their characters are. |
| Theorem 2 | `sgn_once_in_T_not_in_C`, `omega_sign`, `omega_props` | Complete for the stated multiplicities and the vector `ω`. |
| Theorem 3 | `tv_incident`, `tax_nonincident`, `tv_equivariant`, `tax_equivariant`, `chiV_values`, `tensor_halves`, `tensor_half_decomposition`, `swap01_is_01`, `axial_not_invariant_with_signed_eta`, `omega_is_axial` | Characters and equivariance are checked. `omega_is_axial` proves that Theorem 2's sign pattern is `ε_{abcd} w^d` with `w = (1,1,1,1)`, an element of `T_ax`, totally antisymmetric. The orthogonal-complement description of `T_t` (trace-free, no totally antisymmetric part) is not formalised. |
| Proposition | `four_legs_small`, `four_legs_large`, `two_legs_regular` | Complete: `K·C(K,2) = K!` exactly for `K = 2, 4`. |
| Scope | — | Spatial parity is not a permutation of the legs; nothing here concerns it, as the manuscript states. |

**Build of 19 December 2026.** `omega_is_axial` was built fresh locally and on CI run [50493688792](https://github.com/fielddynamics/research/actions/runs/50493688792): no warnings, 42 axiom reports; it depends on no axioms.

**Verdict:** the finite and algebraic statements listed above build with no `sorry`, no warnings and standard axioms only. The rows marked as not formalised remain prose proofs or citations, and no physical premise is formalised.
