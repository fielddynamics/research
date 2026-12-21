# Proof 47 · Dual-chamber equilibrium and the squared vacancy law

*Gravity Field Dynamics · Field response*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [46 exact checks](verification.txt) · [Lean](lean/DualChamber.lean) · [Audit](LEAN_AUDIT.md)

Two chambers can each be half vacant yet transmit 31/144, 36/144 or 41/144 of a unit load. The difference comes from the alignment of their vacancy patterns. Theorem 1 isolates that contribution, and Theorem 2 bounds it sharply for identical patterns. Exact multiplication of means for *every* pair would erase all contrasts.

[Proof 44](../proof-44-open-and-bound-vacancy-laws/) gives the scalar feedback law. Theorem 3 extends its convergence to coupled chambers under a fixed common drive. Any nonnegative row-stochastic transfer suffices. Theorem 4 uses the gains of [Proof 46](../proof-46-conservation-across-the-hexagonal-port/) to determine how rapidly small spatial contrasts decay. At equilibrium the measured two-pass share equals the squared vacancy. The feedback prescription and physical calibration remain separate assumptions.

The verifier checks exact polynomial identities, rational sample trajectories, the Jacobian and its eight eigenmodes. The arbitrary-time argument is in the manuscript and the Lean enclosure proof. Lean also proves the interval property for stochastic matrices and the limiting serial share.

## Reproduce

From this directory, with Python 3, SymPy, pdfLaTeX and the pinned Lean toolchain installed, run

```sh
python3 verify.py
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
cd lean
lake exe cache get Mathlib.Analysis.SpecificLimits.Normed Mathlib.Tactic
lake build
lake env lean DualChamber.lean
```
