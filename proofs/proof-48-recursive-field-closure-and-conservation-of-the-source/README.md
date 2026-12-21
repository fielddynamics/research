# Proof 48 · Recursive field closure and conservation of the source

*Gravity Field Dynamics · Field response*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [29 exact checks](verification.txt) · [Lean](lean/RecursiveRegistration.lean) · [Audit](LEAN_AUDIT.md)

How much must a larger static calculation retain about a region? Its minimum energy as a function of boundary potential suffices. A constant shift measures the supplied source. Directional changes probe information that the total alone cannot convey.

This paper develops [Proof 26, Theorem 10](../recursive-field-closure-response/PROOF_26.md) using the static AQUAL energy of [Proof 43](../proof-43-vacancy-energy-field-stiffness-and-the-deep-field-limit/). It proves existence and uniqueness with an $L^{6/5}$ density on a bounded Lipschitz domain, differentiates the boundary response, glues minimizers, derives weak flux balance and proves order independence for a finite conforming partition. At junctions the traces must extend to the whole boundary of each cell. Prescribing point values on an edge would miss the fractional regularity condition.

The source belongs to exactly one cell almost everywhere. There are no sheet sources. The result assumes a partition and a static energy. Surface selection, time evolution and the gravitational coupling of binding energy require further physics.

The verifier uses SymPy to check the constitutive identities, a manufactured nonuniform field on a box split into three slabs, and elimination with dependent interface choices. Dropping compatibility or duplicating one slab's source changes the answer.

## Reproduce

From this directory, with Python 3, SymPy, pdfLaTeX and the pinned Lean toolchain installed, run

```sh
python3 verify.py
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
cd lean
lake exe cache get Mathlib.Analysis.SpecialFunctions.Log.Deriv Mathlib.Tactic
lake build
lake env lean RecursiveRegistration.lean
```
