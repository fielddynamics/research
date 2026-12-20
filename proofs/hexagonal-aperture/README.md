# Proof 40 · The hexagonal aperture between dual tetrahedral faces

*Gravity Field Dynamics · Port geometry*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [18 exact checks](verification.txt) · [Lean](lean/HexagonalAperture.lean) · [Audit](LEAN_AUDIT.md)

## When is a port hexagonal?

Two coplanar congruent equilateral faces sharing a centroid have a regular hexagonal intersection precisely at a relative rotation of 60 degrees modulo 120. The half-turn in Figure 1 of [Four-Port Field Closure and Triforce Coupling](../../research/four-port-triforce-closure/) meets this condition. The common solid of two concentric dual tetrahedra is an octahedron.

Using the midpoint tiles of [Proof 23](../recursive-triforce-closure/), the aperture covers two thirds of each face. Each uncovered tip occupies one ninth of its face and four ninths of its lateral tile. [Proof 41](../triforce-transmission/) uses the ordered vertices and tile cuts.

The verifier needs only the Python standard library.

## Reproduce

From this directory run `python3 verify.py` and compare with [verification.txt](verification.txt). Build with `latexmk -pdf proof.tex`. All figures are drawn in TikZ.
