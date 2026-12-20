# Proof 42 · From the Hadamard record to the collective drive

*Gravity Field Dynamics · Field response*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [29 exact checks](verification.txt) · [Lean](lean/CollectiveDrive.lean) · [Audit](LEAN_AUDIT.md)

One turn average loses two directions. Four oriented averages reconstruct the drive. A field of local readings admits a scalar potential exactly when all closed-loop integrals vanish.

[Proof 4](../hadamard-cube-frame/) supplies the sign frame. [Proof 37](../nested-hadamard-reflection/) counts invariant grades. The two calculations have different domains. The directional read of [Proof 27](../collective-tetrad-settlement/) acts on the full snapshot. Its scalar magnitude can then parameterize the invariant trace. Identifying that reading with the physical gradient is an assumption.

The verifier builds the full projectors, then independently enumerates all addresses and all four turns. It tests a positive pair, a field with circulation and a compatible gradient. The extra views require separate orientations of the same snapshot.

## Reproduce

From this directory, with Python 3, SymPy, pdfLaTeX and the pinned Lean toolchain installed, run

```sh
python3 verify.py
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
cd lean
lake exe cache get Mathlib.Analysis.SpecialFunctions.Log.Deriv Mathlib.Tactic
lake build
lake env lean CollectiveDrive.lean
```
