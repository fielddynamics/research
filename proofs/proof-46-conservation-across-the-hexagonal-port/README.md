# Proof 46 · Conservation across the hexagonal port

*Gravity Field Dynamics · Port geometry*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [29 exact checks](verification.txt) · [Lean](lean/AngularPort.lean) · [Audit](LEAN_AUDIT.md)

The central tile occupies one quarter of a planar face and half of its solid angle. Applied to angular means, the flat port sends a central unit input from mean 1/2 to 7/18. Restoring the missing 1/9 equally to each output preserves every pairwise difference.

[Proof 41](../triforce-transmission/) supplies the planar transfer with same-tile return. [Proof 45](../proof-45-angular-information-in-the-triforce-subdivision/) supplies the angular weights and the reconstruction theorem. Here the two requirements of angular conservation and planar contrast preservation uniquely determine the transfer for every input. Full lateral permutation symmetry explains detailed balance. The inverse has sharp norm 9/2 in the angular inner product, and four independent copies preserve the sixteen angular degrees of freedom through harmonic degree three. A physical flux law would require a separate identification of the transmitted quantity.

The script assembles the planar transfer from its six sectors, solves the mean and contrast constraints, and checks the weighted spectrum, inverse and four-face composition. It also tests a family of symmetric kernels and the failure of balance for directed rotation.

## Reproduce

From this directory, with Python 3, SymPy, pdfLaTeX and the pinned Lean toolchain installed, run

```sh
python3 verify.py
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
cd lean
lake exe cache get Mathlib.Tactic
lake build
lake env lean AngularPort.lean
```
