# The Gravity Field

> **Visual research edition** · DOC-03 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/01-the-gravity-field.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![The Gravity Field — explanatory diagram](../diagrams/01-foundations/01-the-gravity-field.svg)

**In one paragraph.** Gravity is not a force reaching across empty space. It is a field that carries waves at the speed of light, and in general relativity it is the geometry itself, the stage rather than an actor on it. GFD starts from what propagation implies: each region of the field acts on its neighbours. It then asks what the structure of a region must be. The proofs answer the first part of that question exactly. A Lorentz tetrad, drawn in three-dimensional space, has one forced shape: the regular tetrahedron. That shape is also the shape of a cube's Hadamard frame and of five other closure-frame constructions, related by exact isometries.

## Gravity propagates

In September 2015 LIGO recorded gravitational waves from two merging black holes. In 2017 the neutron-star merger GW170817 showed, through its optical counterpart, that these waves travel at the speed of light. A field that carries waves is a field whose regions influence their neighbours. In the weak-field limit the metric perturbation obeys

$$\partial_t^2 h-c^2\nabla^2 h=0,$$

and the Laplacian $\nabla^2$ is by construction a comparison between a point and its surroundings. It cannot be evaluated at a point in isolation. Water waves are the everyday picture: no molecule crosses the ocean; each pushes the next.

## What GFD adds

GFD treats the gravitational field as a topology of locally coupled **field regions** rather than a featureless continuum. Each region has a closed frame and a reciprocal connection to its neighbours. This raises the next question: what shape is the frame of a region?

General relativity already supplies the frame: the tetrad, four legs (one time, three space) from which the metric is built. The [forced-frame theorem](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/forced-tetrahedral-frame/) shows that when these legs are drawn in three-dimensional space with the pattern the metric gives them, the shape is not a choice. That pattern is every pair alike, every leg a unit vector, all distinct. Under it, the legs must point to the corners of a regular tetrahedron, unique up to rotation and reflection, and they must sum to zero. Closure is a consequence, not an input.

That shape has the property a propagating field needs. For the four unit directions $\mathbf n_i$,

$$\sum_i\mathbf n_i=0,\qquad \sum_i\mathbf n_i\mathbf n_i^{T}=\tfrac43 I,$$

so the frame has no preferred direction to second order. A neighbour coupling along its four legs gives an isotropic Laplacian at leading order.

## What is established and what is next

| Layer | Status |
|---|---|
| Gravitational waves propagate at $c$ | Observed (LIGO/Virgo, GW170817) |
| The continuum wave equation and its Laplacian | Standard general relativity |
| The frame of a region is a regular tetrahedron, closed and isotropic | Theorem, machine-checked in Lean |
| The same frame arises from the cube (Hadamard) and from five closure-frame realizations | Theorems (Hadamard frame; Proof 25) |
| The field is built from such regions coupled through four ports, with the wave equation as its continuum limit | GFD model, developed in [Propagation Requires Neighbours](05-propagation-requires-neighbors.md) and the [engine synthesis](../06-engine-synthesis/13-gravitational-wave-tensor-modes-and-continuum-limit.md); a derivation of the full tensor dispersion is open |

The original Distributed Field Processing (DFP) traversal tracks addresses and completion. It is an accounting model of closure, not a gravitational-wave simulation. Next: [Field Closure Principle](02-field-closure-principle.md).

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [forced tetrahedral frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/forced-tetrahedral-frame/) | 36 + Lean | Distinct unit legs with equal pair relations, drawn in three dimensions, are forced to the regular tetrahedron, unique up to $O(3)$. Closure ($\sum v_a=0$) is derived. Three is the only dimension in which four such legs have exactly one shape. |
| [hadamard cube frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/hadamard-cube-frame/) | 25 + Lean | A regular simplex on the cube's corners, bordered by ones, is exactly a Hadamard matrix, which gives closure and isotropy. A simplex and its parity image fill the cube only in $D=3$. The Walsh matrix factors as parity × frame. |
| [tetrad flywheel convergence](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-flywheel-convergence/) | 297 + Lean | Proof 25: five closure-frame realizations share one tetrahedral Gram matrix, joined by unique path-independent partial isometries, with intrinsic reconstruction of the dual tetrahedra and sharp rigidity bounds. The equivalence is mathematical; physical self-assembly is not claimed. |

## Research continuity

Related engine synthesis: **Four-port neighbour coupling; continuum limit**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/01-the-gravity-field.md) · Git blob `02d8483e3486016ab8d55fc31222069a84f0e57a`.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/01-the-gravity-field.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

Gravity is a field. Not a force that reaches across empty space. Not a mysterious pull between distant objects. It lattices spacetime, carries its own topology, and propagates. Every other field in physics, the electromagnetic field, the strong nuclear field, and the weak field, lives on a stage. These fields inherit their geometry from a background spacetime that already exists. Gravity is different. Gravity is the stage. It does not borrow structure from an external background the way other fields do. Its structure is not imposed from outside. It arises from the topology of the fields that compose it, and that topology, as we will see, is shared with the field that carries light itself.

In September 2015, the LIGO observatory recorded this directly. Two black holes, spiralling into each other over a billion light years away, produced a ripple in the gravitational field that travelled across the universe at the speed of light and arrived at Earth as a gravitational wave.

Two years later, a neutron star collision confirmed that these waves travel at exactly the speed of light. The gravitational field carries waves. It propagates.

Now consider what propagation requires. An ocean is not one enormous water molecule. It is a topology of water molecules, and it is precisely that topology, molecule coupled to molecule in a connected lattice, that allows a wave to cross it. No single molecule travels from one shore to the other. Each molecule pushes its neighbour, that neighbour pushes the next, and the wave passes forward through a chain of local interactions. The wave exists because the water has parts, and those parts are connected.

Gravitational waves work the same way. Each region of the gravitational field influences its immediate neighbours through the geometric structure that general relativity requires. The wave passes from region to region, at the speed of light, across billions of light years.

This is not a metaphor. The wave equation that governs gravitational propagation contains a mathematical operation called the Laplacian, and the Laplacian, by its definition, computes the difference between a point and its surrounding neighbours. It cannot be evaluated in isolation. It requires knowledge of what is happening next door.

LIGO detected gravitational waves. Therefore gravity has neighbours. Therefore the gravitational field has parts. Therefore it has structure.

The gravitational field is not a monolithic, undifferentiated whole. It is a topology: many locally coupled field regions, each one interacting with the ones adjacent to it, forming a connected architecture that spans all of spacetime.

The parts have geometry. And the question that this framework is built to answer is immediate: if the gravitational field carries waves, and waves require structure, what is the structure of that field?
The answer begins with counting. In three spatial dimensions, the minimum number of faces required to enclose a volume is four. That number determines everything that follows.
