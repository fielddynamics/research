# Proof 42 · Lean coverage

[Source](lean/CollectiveDrive.lean) · [Workflow](../../.github/workflows/lean-proof-42-from-the-hadamard-record-to-the-collective-drive.yml)

Lean starts with four normalized face sums. It proves reconstruction, the energy split, rotation invariance, axial averaging, loss, failure of recovery, the positive example and both four-view identities. The trace formula assumes scalar balance and the middle-grade count. The manuscript supplies the full 64-entry lift, projector ranks, invariant form classification and spatial compatibility theorem. The identification with acceleration is an assumption.

## Checked declarations

- `CollectiveDrive.reconstruct`
- `CollectiveDrive.energy`
- `CollectiveDrive.turn`
- `CollectiveDrive.axial`
- `CollectiveDrive.loss`
- `CollectiveDrive.no_recovery`
- `CollectiveDrive.balance`
- `CollectiveDrive.four_views`
- `CollectiveDrive.four_energies`
- `CollectiveDrive.positive_pair`

## Verification

Lean and Mathlib v4.36.0. Run the [package commands](README.md#reproduce). The workflow requires 10 axiom reports and rejects warnings, placeholders and axioms outside the standard set (`propext`, `Classical.choice`, `Quot.sound`). No empirical premise is certified by this check.

Local verification passed with Lean 4.36.0. Both `lake build` and direct elaboration completed without warnings. Every declaration listed above reported exactly the three standard axioms.
