# Proof 46 · Lean coverage

[Source](lean/AngularPort.lean) · [Workflow](../../.github/workflows/lean-proof-46-conservation-across-the-hexagonal-port.yml)

The formalization works on real four-component records in central-first order. It takes the two input tables from Proofs 41 and 45 as definitions. Given a planar output, the three differences relative to its central tile determine every pairwise difference. The uniqueness proof compares an arbitrary candidate output with the explicit corrected output. It requires no linearity hypothesis.

Lean proves reciprocity for the corrected port and the scalar stationarity implication for the pooled system. It proves a weighted orthogonal mode expansion, the action on all four modes and both inverse identities. The manuscript gives the geometric inputs, positivity by inspection, reduction of general permutation-invariant kernels, sharp norm estimate and application to angular reconstruction. The audit covers no physical flux identification.

## Checked declarations

- `AngularPort.planar_defect`
- `AngularPort.correction`
- `AngularPort.conserved`
- `AngularPort.contrasts`
- `AngularPort.unique_output`
- `AngularPort.reciprocal`
- `AngularPort.pooled_balance`
- `AngularPort.reconstruct`
- `AngularPort.transmission`
- `AngularPort.orthogonal`
- `AngularPort.left_inverse`
- `AngularPort.right_inverse`

## Verification

Lean and Mathlib v4.36.0. See [reproduction commands](README.md#reproduce). Local `lake build` and direct elaboration completed without warnings. All twelve declarations reported only `propext`, `Classical.choice` and `Quot.sound`.
