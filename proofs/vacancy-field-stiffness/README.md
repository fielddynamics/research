# Proof 43 · Vacancy energy, field stiffness and the deep-field limit

*Gravity Field Dynamics · Field response*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [23 exact checks](verification.txt) · [Lean](lean/FieldStiffness.lean) · [Audit](LEAN_AUDIT.md)

Linear field work and shared vacancy fix the normalized AQUAL energy. Internal response and flux have complementary stiffnesses. Spherical flux gives the finite-radius velocity law.

Starting with [Proof 42](../hadamard-collective-drive/) and the work convention of [Proof 27](../collective-tetrad-settlement/), the minimum is half the kinetic function of [Proof 8](../aqual-energy-functional/) in squared-strength coordinates. At unit drive the longitudinal response is one quarter and the flux stiffness is three quarters. The asymptotic speed calculation assumes an isolated spherical source and circular orbits.

The verifier differentiates the energy, compares Hessians on and off an axis, checks the zero-drive limit and evaluates the exact spherical branch.

## Reproduce

From this directory, with Python 3, SymPy, pdfLaTeX and the pinned Lean toolchain installed, run

```sh
python3 verify.py
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
cd lean
lake exe cache get Mathlib.Analysis.SpecialFunctions.Log.Deriv Mathlib.Tactic
lake build
lake env lean FieldStiffness.lean
```
