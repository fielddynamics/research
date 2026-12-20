# Proof 44 · Open and bound vacancy laws

*Gravity Field Dynamics · Field response*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [37 exact checks](verification.txt) · [Lean](lean/BoundVacancy.lean) · [Audit](LEAN_AUDIT.md)

An extra vacancy factor changes the equilibrium and the saturation rate. The work variable determines which cost and flux accompany the same bound law.

[Paper XIII](../../papers/13-nuclear-binding-bidirectional-sst/letter.tex) motivates the second vacancy factor. [Proof 42](../hadamard-collective-drive/) supplies the open law. Extending the linear work convention of [Proof 43](../vacancy-field-stiffness/) to occupancy gives a logarithmic term. [Bridge B1](../../research/unified-closure-action/algebraic-bridges/) couples to the correction amplitude and gives a cubic cost. The paper explains the difference and compares two possible updates. A nuclear calibration remains independent.

The verifier checks both solution branches, inverse slopes, costs, limiting behaviour, local iteration thresholds and the B1 flux comparison.

## Reproduce

From this directory, with Python 3, SymPy, pdfLaTeX and the pinned Lean toolchain installed, run

```sh
python3 verify.py
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
cd lean
lake exe cache get Mathlib.Analysis.SpecialFunctions.Log.Deriv Mathlib.Tactic
lake build
lake env lean BoundVacancy.lean
```
