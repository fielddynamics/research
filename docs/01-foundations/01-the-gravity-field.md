# The Gravity Field

> **Visual research edition** · DOC-03 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/01-the-gravity-field.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![The Gravity Field — explanatory diagram](../diagrams/01-foundations/01-the-gravity-field.svg)

## Locality before geometry

In general relativity, gravity is the geometry of spacetime rather than an instantaneous force between distant masses. Gravitational waves demonstrate that changes in geometry propagate. GFD takes this locality as the starting point for a model of connected field regions.

The continuum weak-field wave equation has the schematic form

$$\partial_t^2 h-c^2\nabla^2 h=0.$$

A finite-difference approximation uses surrounding values to approximate spatial derivatives; it is a useful way of constructing a candidate discrete model. However, the existence of the continuum Laplacian does not establish a physical lattice or a particular coordination number. The water-wave analogy explains local influence, not microscopic identity.

## What GFD adds

A field region is proposed to have a minimal closed tetrahedral frame and a reciprocal connection to neighbouring regions. The regular four-direction frame offers a concrete reason to investigate this model: its second moment is isotropic. A physical theory must additionally derive the propagation operator, speed, tensor polarization and causal response. The original DFP traversal tracks addresses and completion; it is not itself a gravitational wave simulation.

**Evidence boundary:** observed gravitational propagation [O]; continuum equations [T within their assumptions]; discrete GFD realization [E]. Next: [Field Closure Principle](02-field-closure-principle.md), then [Propagation Requires Neighbors](05-propagation-requires-neighbors.md).

## Formal proof foundations — November 2026

The geometry is not an arbitrary drawing. Under the equal-length, equal-pair and distinct-leg premises the spatial frame is forced to the regular tetrahedron. Proof 25 then identifies five realizations of the same three-dimensional closure space via exact isometries. These theorems establish the finite geometry; locality of the continuum wave equation by itself is not their premise or proof.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [forced tetrahedral frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/forced-tetrahedral-frame/) | 36 + Lean | Equal-length distinct spatial legs with equal pair relations force the regular tetrahedral Gram, unique up to O(3); closure follows. |
| [hadamard cube frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/hadamard-cube-frame/) | 25 + Lean | The bordered sign simplex is Hadamard; closure and isotropy follow. A simplex and its parity partner exhaust the cube only in D=3; W8 factors into parity and frame. |
| [tetrad flywheel convergence](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-flywheel-convergence/) | 297 + Lean | Proof 25: five common frame realizations, unique path-independent partial isometries, intrinsic dual-solid reconstruction and sharp rigidity bounds. |

## Research continuity

Related engine synthesis: **Four-port neighbour coupling; continuum limit**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/01-the-gravity-field.md) · Git blob `02d8483e3486016ab8d55fc31222069a84f0e57a`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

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
