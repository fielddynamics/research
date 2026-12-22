# Proof 50 · When does the Triforce select 4:1:1?

[Proof and figures](proof.pdf) · [Source](proof.tex) · [Diagrams](diagram.tex) · [SymPy checks](verify.py) · [Results](verification.txt) · [Lean coverage](LEAN_AUDIT.md)

A two-tile contact and a four-tile contact see the same input on each tile. Requiring equal common-input amplitude gain gives twice the hopping magnitude on a two-tile contact. Squaring sets the segment strength ratio to 4:1. The origin link remains free.

[Proof 49, Theorem XIV](../proof-49-hadamard-quadratures-and-face-vortices/proof.pdf) constructs a stationary state on the 33 original sites and 44 intermediate sites. Here we require directed unit winding on all eight tip paths and both core paths of that full graph. With positive strengths, the mixed Walsh equations force the normalized origin strength to be the square of one minus twice the normalized four-tile strength. Combining both conditions selects **4:1:1 in strengths**, or **2:1:1 in hopping magnitudes**.

Page 4 gives 9:3:1 on the same contacts without equal gain. Page 5 checks the planar and angular transfer laws of Proofs 40, 41, 45 and 46. Page 6 draws the two gains and the family of carrier solutions. The gain condition is an extra model assumption. No physical selection of that condition is claimed.

## Reproduce

Run from this folder with Python 3.10 or later, SymPy (tested with 1.14), pdfLaTeX and Lean 4.36.0.

```sh
python verify.py
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
cd lean
lake exe cache get Mathlib.Tactic
lake build
lake env lean TriforceRatio.lean
```

The 11 reported groups include the contact orbits, fixed port data, Walsh restrictions, first-branch controls including the exceptional ratio, the symbolic stationary construction and three complete carrier checks. Each complete check tests all 77 site equations, all site balances and all 64 path steps. The text proves the general branch exclusion.
