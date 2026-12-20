# Proof 42 · Lean coverage

[Source](lean/CollectiveDrive.lean) · [Workflow](../../.github/workflows/lean-hadamard-collective-drive.yml)

The Lean input consists of four normalized face sums. The declarations verify directional reconstruction, the energy split, rotation invariance, the axial mean, its squared loss and the impossibility of recovering the norm from that mean. The last declaration assumes scalar balance and the four-dimensional middle grade count. The 64-entry lift, classification of invariant forms, projector ranks and physical registration are outside this formalization.

## Checked declarations

- `CollectiveDrive.reconstruct`
- `CollectiveDrive.energy`
- `CollectiveDrive.turn`
- `CollectiveDrive.axial`
- `CollectiveDrive.loss`
- `CollectiveDrive.no_recovery`
- `CollectiveDrive.balance`

## Verification

Lean and Mathlib v4.36.0. Run the [package commands](README.md#reproduce). The workflow requires 7 axiom reports and rejects warnings, placeholders and axioms outside the standard set (`propext`, `Classical.choice`, `Quot.sound`). No empirical premise is certified by this check.

Local verification passed with Lean 4.36.0. Both `lake build` and direct elaboration completed without warnings. Every declaration listed above reported exactly the three standard axioms.
