# Proof 44 · Open and bound vacancy laws

*Gravity Field Dynamics · Field response*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [52 exact checks](verification.txt) · [Lean](lean/BoundVacancy.lean) · [Audit](LEAN_AUDIT.md)

The same bound occupancy admits distinct fluxes. A prescribed flux selects the correction variable at fixed bare energy. The vacancy update converges globally at every finite nonnegative drive.

[Paper XIII](../../papers/13-nuclear-binding-bidirectional-sst/letter.tex) motivates the second vacancy factor. [Proof 42](../proof-42-from-the-hadamard-record-to-the-collective-drive/) supplies the open law. Extending the linear work convention of [Proof 43](../proof-43-vacancy-energy-field-stiffness-and-the-deep-field-limit/) to occupancy gives a logarithmic term. [Bridge B1](../../research/unified-closure-action/algebraic-bridges/) couples to the correction amplitude and gives a cubic cost. The paper explains the difference and compares two possible updates. A nuclear calibration remains independent.

The verifier compares common and shifted energy references, recovers the B1 selector and checks the ratio 2 − b. It also checks the two-step derivative, exact transformed error, Fibonacci orbit and the polynomial iteration at its threshold.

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
