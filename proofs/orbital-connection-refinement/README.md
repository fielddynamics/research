# Proof 30 · Refining orbital channels into affine-connection slots

**[T] Equal-weight refinement.** Each first-level tile lifts isometrically to four second-level children. The orbital \(d\) doublet and \(f\) triplet occupy off-diagonal tiles. Both therefore send one quarter of their squared norm to torsion slots and three quarters to symmetric slots.

**[T] Torsion type.** In the Euclidean label convention of the slot dictionary, these five modes give nonincident torsion with zero trace and zero fully antisymmetric part. The result extends to every normalized parent-local refinement equivariant under proper tetrahedral permutations. In that family the torsion fraction is the squared modulus of the central-child coefficient on an off-diagonal tile.

[Proof PDF](GFD-Proof-30.pdf) · [Proof source](PROOF.md) · [Python verifier](verify_orbital_connection_refinement.py)

## Reproduction

With Python, NumPy and SymPy installed, run

~~~sh
python verify_orbital_connection_refinement.py
~~~

The verifier reports 38 checks, including an independent tensor reconstruction on all 16 coarse basis vectors and 512 complex superpositions. It checks all 24 simultaneous label permutations and tests arbitrary complex parent-local weights symbolically.

Build the PDF with Pandoc and pdfLaTeX.

~~~sh
pandoc --from=markdown+tex_math_single_backslash --pdf-engine=pdflatex \
  -V geometry:margin=0.82in -V fontsize=10pt -V colorlinks=true \
  -o GFD-Proof-30.pdf PROOF.md
~~~
