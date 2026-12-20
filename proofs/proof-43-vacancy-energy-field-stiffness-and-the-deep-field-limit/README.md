# Proof 43 · Vacancy energy, field stiffness and the deep-field limit

*Gravity Field Dynamics · Field response*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [34 exact checks](verification.txt) · [Lean](lean/FieldStiffness.lean) · [Audit](LEAN_AUDIT.md)

Shared vacancy and unit work give a strictly convex energy. Fixed Dirichlet data admit a unique weak solution on a bounded Lipschitz domain under the stated source assumptions. A uniform ball exhibits the central cusp.

Starting with [Proof 42](../proof-42-from-the-hadamard-record-to-the-collective-drive/) and the work convention of [Proof 27](../collective-tetrad-settlement/), the minimum is half the kinetic function of [Proof 8](../aqual-energy-functional/) in squared-strength coordinates. At unit drive the longitudinal response is one quarter and the flux stiffness is three quarters. The asymptotic speed calculation assumes an isolated spherical source and circular orbits.

The verifier differentiates the energy, compares Hessians and tests the spherical branch. A uniform ball checks the weak formulation against a zero-trace test, and an oscillating gradient tests the limits of pointwise differentiation. The bounded-domain theorem assumes an L² source and an H¹ lift of the trace.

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
