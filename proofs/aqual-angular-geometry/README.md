# Proof 29 · AQUAL angular geometry and nonlinear mode mixing

**[T] Exact angular correspondence.** Linearized static AQUAL about a spherical vacuum background and a central-field Schrödinger problem use the same spherical harmonics. Their real angular modes agree for the full \(s,p,d,f,\ldots\) sequence, with dimensions \(1,3,5,7,\ldots\). The result identifies angular functions and their nodes for a common choice of real basis.

**[T] Tetrahedral selection.** The first nonconstant harmonic invariant under the rotations of a single tetrahedron is \(xyz\), an \(f\)-type shape. The first invariant of the full stellated octahedron has degree four. A scalar pattern that preserves either of these tetrahedral symmetries has no invariant \(p\) or \(d\) component.

**[T] Nonlinear prediction.** On a finite annulus with a small purely dipolar trace on each boundary, the drained AQUAL law produces a quadrupolar response at order \(\epsilon^2\). Its coefficient is strictly positive throughout the interior, vanishes on both spheres, and follows an explicit forced radial equation. This gives a definite test of AQUAL dynamics beyond the visual correspondence.

[Read the proof and the H–O comparison](PROOF.md) · [Proof PDF](GFD-Proof-29.pdf)

![Real angular modes shared by linearized AQUAL and central-field atomic orbitals.](figures/angular-mode-atlas.png)

| Figure | What it shows |
| --- | --- |
| [Angular mode atlas](figures/angular-mode-atlas.pdf) | Shared signed angular amplitudes and the tetrahedral and cubic invariants |
| [Tetrahedral harmonics](figures/tetrahedral-harmonics.pdf) | How the \(xyz\) lobes align with the two tetrahedra and how the cubic harmonic treats both alike |
| [Hydrogen radial nodes](figures/hydrogen-radial-nodes.pdf) | The same \(s\) angular shape with distinct \(1s\) and \(2s\) radial wavefunctions and probabilities |
| [Dipole–quadrupole mixing](figures/dipole-quadrupole-mixing.pdf) | AQUAL's forced second-order geometry and its numerical radial amplitude |

## Reproduction

Requires NumPy, SciPy and SymPy. Figure generation also uses Matplotlib. From this directory, run

~~~sh
python verify_aqual_angular_geometry.py
python plot_geometry.py
~~~

The verifier has 24 checks. It obtains the quadrupole forcing independently from the translation derivative and the second variation of the AQUAL flux, then solves a finite annulus example numerically. [Spherical AQUAL boundary response](../../research/aqual/spherical-boundary-response/)

The proof PDF builds from the Markdown with Pandoc and pdfLaTeX.

~~~sh
pandoc --from=markdown+tex_math_single_backslash --pdf-engine=pdflatex \
  -V geometry:margin=0.86in -V fontsize=11pt -V colorlinks=true \
  -o GFD-Proof-29.pdf PROOF.md
~~~
