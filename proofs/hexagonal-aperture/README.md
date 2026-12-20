# Proof 40 · The hexagonal aperture between dual tetrahedral faces

*Gravity Field Dynamics · Port geometry*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [30 exact checks](verification.txt) · [Lean](lean/HexagonalAperture.lean) · [Audit](LEAN_AUDIT.md)

## When is a port hexagonal?

The opening three-panel TikZ figure shows two complete dual-tetrahedral cells in a schematic exploded view with the shared port marked in gold, the registered faces and the six sectors. For parallel frames of half-edge $3s$ with the selected opposite parities, the unique centre displacement is $2s(1,1,1)$. The tetrahedra meet at the aperture while the cube frames overlap in volume.

Two coplanar congruent equilateral faces sharing a centroid have a regular hexagonal intersection precisely at a relative rotation of 60 degrees modulo 120. The half-turn in Figure 1 of [Four-Port Field Closure and Triforce Coupling](../../research/four-port-triforce-closure/) meets this condition. The common solid of two concentric dual tetrahedra is an octahedron.

Using the midpoint tiles of [Proof 23](../recursive-triforce-closure/), the aperture covers two thirds of each face. Each uncovered tip occupies one ninth of its face and four ninths of its lateral tile. [Proof 41](../triforce-transmission/) uses the ordered vertices and tile cuts.

For cube half-edge $c$, the field sphere has radius $\sqrt{3}c$. Its two latitude rings at heights $\pm c$ have radius $\sqrt{2}c$ and pass through the eight corner nodes. Panel A uses one orthographic projection for the cube corners, their selected face triangles and the six aperture vertices. Only the cell spacing is exaggerated along the projected [111] axis. Panels B and C show the port face-on.

The verifier needs only the Python standard library.

## Reproduce

From this directory run `python3 verify.py` and compare with [verification.txt](verification.txt). Build with `latexmk -pdf proof.tex`. All figures are drawn in TikZ.
