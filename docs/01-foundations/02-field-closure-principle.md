# Field Closure Principle

> **Visual research edition** · DOC-04 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/02-field-closure-principle.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![Field Closure Principle — explanatory diagram](../diagrams/01-foundations/02-field-closure-principle.svg)

**In one paragraph.** General relativity already demands closure: at every point the metric must be invertible, $\det g\neq0$, so the four legs of the tetrad must be present and independent. GFD takes that requirement seriously as geometry. In three dimensions the closing frame is forced to be a regular tetrahedron whose legs sum to zero. Read in half-spaces, exactly two such tetrahedra close. Closure is also a statement about how a field object settles: a proof shows that a nonlinear response cannot be computed face by face. It needs shared information across the whole frame.

## Closure, three ways

The word *closure* does three jobs in GFD. Each has an exact form.

1. **Frame closure.** A nondegenerate Lorentzian metric has a local tetrad, $g=e^T\eta e$. Then $\det g=\det\eta\,(\det e)^2$, so $\det g\neq0$ exactly when the four legs span the tangent space. Remove one and the inverse metric, index raising and the field equations all lose their meaning. There is no partial frame.
2. **Enclosure closure.** A bounded polyhedron's oriented face areas sum to zero, $\sum_i A_i\mathbf n_i=0$ (Minkowski). With four faces and positive areas, this determines a tetrahedron up to translation. The same condition, four face normals summing to zero, is the discrete tetrahedron of simplicial gravity (Barbieri). The forced-frame theorem joins the two: the tetrad's legs, drawn in space, are forced to satisfy $\sum_a v_a=0$.
3. **Settlement closure.** A field object completes its internal accounting and registers the result at its boundary before the surrounding NET Field reads it. This is GFD's distributed-closure principle. It goes beyond the metric condition, and its mathematical consequences are proved below.

The soap bubble is the picture: a film either closes and holds a volume or it does not. A ninety-percent bubble does not exist.

## Two exact checks

For the four unit tetrahedral directions,

$$\sum_i\mathbf n_i=0,\qquad \sum_i\mathbf n_i\mathbf n_i^{T}=\tfrac43 I.$$

The first is closure: the frame balances. The second is isotropy: the frame's quadratic response has no preferred direction. Of the sixteen ways to choose a half-space $\pm\mathbf n_a\cdot\mathbf x\le1$ for each leg, a region is bounded **exactly when all four signs agree**. So exactly two regions close: TetA and its parity image TetB. One tetrahedron is not the whole answer.

## Closure constrains settlement

Closure has a finite form. The four signed face drives of a frame live in $V=\mathbf 1^\perp$, the space of four numbers summing to zero. The [collective settlement proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/collective-tetrad-settlement/) shows:

- **No independent faces.** Any continuous response applied identically and separately to each face that preserves $V$ for every drive must be linear. A nonlinear closure law therefore needs shared information across the faces. Projecting afterwards and committing atomically is not enough, and an explicit counterexample shows why.
- **One shared vacancy.** The only normalized, face-permutation-invariant quadratic capacity is the norm. With one shared vacancy and degree-one settlement, the settled response is uniquely $q=z/(1+\lVert z\rVert)$. Its magnitude is $\mu(\lVert z\rVert)$, the constitutive law.
- **AQUAL follows.** A vacancy-weighted work potential gives the AQUAL kinetic function $F(y)=y-2\sqrt y+2\ln(1+\sqrt y)$ and the field equation $\nabla\cdot[\mu\nabla\Phi]=4\pi G\rho$. It also predicts a rank-3 cross-face susceptibility as a falsifiable signature.
- **Complete reads are path-independent.** A complete read registers the same record by any lossless traversal. Early per-face commits can be wrong.

This is a conditional theorem: its premises (complete read, one shared vacancy, degree-one settlement, work conjugacy) are stated, and identifying the vacancy with the native vortex Hamiltonian is open. The direction of the result is unconditional. **A nonlinear gravitational response cannot be local face by face. It requires collective settlement.** See [Why k = 4](03-why-k4-d3.md) and [Field Closure in GR](06-field-closure-in-gr.md).

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [forced tetrahedral frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/forced-tetrahedral-frame/) | 36 + Lean | Distinct unit legs with equal pair relations in three dimensions are forced to the regular tetrahedron, unique up to $O(3)$. Closure is derived, not assumed. |
| [half space two bounded regions](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/half-space-two-bounded-regions/) | 29 + Lean | Of sixteen half-space selections exactly two are bounded, TetA and TetB. Their intersection is the regular octahedron and their union the stellated octahedron. Each face splits into a core and three corner channels. |
| [collective tetrad settlement](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/collective-tetrad-settlement/) | 90 | Independent-face obstruction, the unique invariant quadratic capacity, the shared-vacancy response $z/(1+\lVert z\rVert)$, AQUAL from a work potential, the rank-3 cross-face signature, and lossless completed registration. Conditional on stated premises. |

## Research continuity

Related engine synthesis: **Geometry; variational action; snapshot registration**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/02-field-closure-principle.md) · Git blob `e4d32f3f59ab7eaf206f651b79fc082e97715fbf`.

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

