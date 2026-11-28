# Field Closure Principle

> **Visual research edition** · DOC-04 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/02-field-closure-principle.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![Field Closure Principle — explanatory diagram](../diagrams/01-foundations/02-field-closure-principle.svg)

## Three meanings of closure

GFD uses closure as a bridge between geometric completeness and a proposed accounting mechanism. To make the bridge rigorous, distinguish three statements:

1. **Frame closure:** a nondegenerate Lorentzian metric admits a local tetrad. If $g=e^T\eta e$, then $\det g=\det\eta\,(\det e)^2$. Invertibility is necessary for the ordinary local geometric description.
2. **Enclosure closure:** a bounded polyhedron has oriented area vectors satisfying $\sum_i A_i\mathbf n_i=0$. A nondegenerate tetrahedron is the minimal three-dimensional simplex; the area-vector condition plus suitable noncoplanarity and positive areas determines a convex tetrahedron up to translation.
3. **Settlement closure:** in GFD, a field object registers its boundary response and inventory. This is an additional modeling principle, not an identity implied by the metric determinant.

The soap-bubble analogy captures the difference between a closed and an open geometric surface. It should not equate a continuous tangent frame with a physical polyhedral cell. A successful microscopic theory must construct that map.

## A useful exact check

For the four normalized tetrahedral directions $\mathbf n_i$, $\sum_i\mathbf n_i=0$ and $\sum_i\mathbf n_i\mathbf n_i^T=4I/3$. The first relation closes the symmetric directional sum; the second preserves isotropic quadratic response. They are stronger, independently verifiable starting points than a visual analogy. See [Why k = 4](03-why-k4-d3.md) and [Field Closure in GR](06-field-closure-in-gr.md).

## Formal proof foundations — November 2026

Closure has a concrete finite form: four signed face drives live in $V=\mathbf 1^\perp$. The collective settlement proof shows that an identical continuous componentwise map preserving $V$ for arbitrary drives must be linear. Hence a nonlinear closure law requires reconciliation or shared information. This is a theorem, not merely a design preference; the shared-vacancy constitutive model is a constructive conditional realization.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [forced tetrahedral frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/forced-tetrahedral-frame/) | 36 + Lean | Equal-length distinct spatial legs with equal pair relations force the regular tetrahedral Gram, unique up to O(3); closure follows. |
| [half space two bounded regions](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/half-space-two-bounded-regions/) | 29 + Lean | Exactly two of sixteen half-space choices are bounded; their intersection is the regular octahedron and each face has a central and three corner channels. |
| [collective tetrad settlement](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/collective-tetrad-settlement/) | 90 | Independent-face obstruction, normalized permutation-invariant quadratic capacity, shared-vacancy vector equilibrium, AQUAL elimination, rank-3 cross-face susceptibility, lossless completed registration. |

## Research continuity

Related engine synthesis: **Geometry; variational action; snapshot registration**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/02-field-closure-principle.md) · Git blob `e4d32f3f59ab7eaf206f651b79fc082e97715fbf`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/02-field-closure-principle.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

If the gravitational field has parts, those parts must be complete. This is not a proposal. It is a requirement that general relativity has enforced for over a century.
At every point in spacetime, the gravitational field must define a full local frame: one time direction and three space directions, all independent, none missing. If any direction were absent, geometry would be undefined there. Clocks could not tick. Rulers could not measure. Light could not know which way to bend. The field equations themselves could not be written down. A gap in the frame is not a minor deficiency. It is the collapse of spacetime at that point.
General relativity expresses this requirement in a single condition: the determinant of the metric must never vanish. In the language of the metric tensor, det(g) != 0. Without this condition, the inverse metric is undefined, indices cannot be raised and lowered, and Einstein's equations have no meaning. Every student of general relativity encounters this in their first course. It is treated as mathematical housekeeping, a condition you check and move on from.
Field closure is that same condition, taken seriously as geometry.

In the tetrad formalism, the metric decomposes into four basis vectors at each point, the tetrad, and the condition det(g) != 0 becomes the requirement that these four vectors span the full tangent space. No vector can be zero. No two can point in the same direction. Four independent legs must stand, everywhere, always. In simplicial quantum gravity, Barbieri showed that the equivalent discrete condition, four face normal vectors summing to zero, uniquely defines a tetrahedron at each node of the gravitational field. The continuous condition and the discrete condition say the same thing: four independent directions must close around a volume.

Think of a soap bubble. A bubble either closes and holds volume, or it pops and there is nothing. There is no such thing as a ninety percent bubble. The film must form a complete, unbroken surface or no volume is enclosed. This is what makes gravitational field closure different from, say, the magnetic field. Magnetic field lines can be deflected, interrupted, left open, and the field continues to exist in a weakened or distorted state. The gravitational field cannot afford this. If it does not close at a point, spacetime is not merely weakened there. It is undefined. There is no partial closure. The field encloses, or there is a hole.

This binary character is the reason field closure is so constraining. It does not ask the field to be strong or weak, fast or slow. It asks only one thing: are four independent directions present, forming a complete enclosure? Yes or no. The answer must be yes at every point in the universe, at every moment in time, without exception. This single requirement, the demand that the gravitational field form a complete topology everywhere, is the foundation on which the entire framework rests.

The next question follows immediately. If the field must close, and closure in three spatial dimensions requires four faces, what geometry does that closure produce? The answer is the simplest solid in three dimensions: the tetrahedron. And as we will see, one tetrahedron is not enough.

