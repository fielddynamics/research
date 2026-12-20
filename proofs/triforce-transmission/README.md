# Proof 41 · Six-vertex boundary reflections and Triforce transmission

*Gravity Field Dynamics · Port geometry*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [34 exact checks](verification.txt) · [Lean](lean/TriforceTransmission.lean) · [Audit](LEAN_AUDIT.md)

## What does a hexagonal port determine?

[Proof 40](../hexagonal-aperture/) supplies the face registration, vertex order and tile cuts. Preserving each pair mean and reversing its difference gives two alternating matchings. Their product has order three. Independently, six interior sectors give the rank-four area matrix. Returning uncovered tips to their own tiles conserves the mean.

With the [Proof 37](../nested-hadamard-reflection/) trace and drive $(0,1,1)$ the ordered local detector reads $13,17,21,13$. Global chamber exchange gives $13,19,19,13$. A physical detector still needs specification.

The verifier requires SymPy. It clips each tile pair directly as a control on sector assembly and checks all six ordered second-label pairs. See the [boundary research notes](../../research/four-port-triforce-closure/hexagon/hex-boundary/).

## Reproduce

From this directory run `python3 verify.py` and compare with [verification.txt](verification.txt). Build with `latexmk -pdf proof.tex`. All figures are drawn in TikZ.
