# Proof 45 · Angular information in the Triforce subdivision

*Gravity Field Dynamics · Port geometry*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [Verification output](verification.txt) · [Lean](lean/AngularInformation.lean) · [Audit](LEAN_AUDIT.md)

Two equal masses turn from one cube axis to another. Every corner reads the same potential before and after the turn. A lateral tile can distinguish the two orientations even in the full Newtonian field.

Theorem 1 gives a two-stage Hadamard inverse for the sixteen solid-angle means on the first radial subdivision of a regular tetrahedron. The inverse recovers all spherical harmonics through degree three under that cutoff. Theorem 2 compares corner and axis readings, face pooling, one global threefold average and the per-face transfer from [Proof 41](../triforce-transmission/). The four angular weights differ from the planar weights. [Proof 46](../proof-46-conservation-across-the-hexagonal-port/) considers the consequences for conservation.

## Reproduce

From this directory with Python 3, NumPy, SymPy, pdfLaTeX and the pinned Lean toolchain installed, run

```sh
python3 verify.py
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
cd lean
lake exe cache get Mathlib.Tactic
lake build
lake env lean AngularInformation.lean
```

The verifier reports groups of related tests. Thirteen exact groups cover Walsh signs and moment scaling, point ranks, the planar comparison, the residual matrix and all 24 tetrahedral symmetries and the calibrated inverse on all sixteen basis inputs. Eighteen numerical groups use tensor Gauss quadrature on the actual triangles at orders 48 and 72, including an independent check of all 256 matrix entries. The rank tolerance is absolute at 1e-10. The proof of injectivity uses symmetry and strict signs on positive-area regions. It is independent of this tolerance.
