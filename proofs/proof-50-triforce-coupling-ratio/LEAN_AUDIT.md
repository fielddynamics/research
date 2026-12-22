# Proof 50 · Lean coverage

[Source](lean/TriforceRatio.lean) · [Workflow](../../.github/workflows/lean-proof-50-triforce-coupling-ratio.yml)

- `contacts` checks the contact, incidence, pair and path-step arithmetic from the three class sizes.
- `calibration` proves the equivalence between equal gain and the squared segment relation for positive amplitudes.
- `equalRows` formalizes subtraction in a common Walsh class. `firstBranch` excludes two positive forward determinants through equal adjacent contact amplitudes.
- `originLaw` derives the normalized origin constraint from a nonzero real component of a mixed Walsh block.
- `selection` proves that under calibration the second-branch equation is equivalent to the 4:1:1 strength relations. `counterexample` checks the distinct scalar controls at 9:3:1 and 4:1:4.
- `singletonRows`, `pathSigns` and `splitTip` check the reduced witness equations, positivity of the factored determinants and splitting a segment at the sum of its endpoints.

The graph enumeration, Walsh decomposition, existence of a mixed block, phase winding and verification of the full carrier witness use the manuscript and SymPy. Lean checks the stated reductions. It does not certify the entire spectral equivalence or a physical calibration.

All ten declarations built locally with Lean and Mathlib 4.36.0. The axiom audit accepted only standard axioms. See [reproduction commands](README.md#reproduce).
