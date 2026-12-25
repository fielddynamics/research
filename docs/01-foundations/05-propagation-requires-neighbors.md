# Propagation Requires Neighbors

> **Visual research edition** · DOC-07 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/05-propagation-requires-neighbors.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![Propagation Requires Neighbors — explanatory diagram](../diagrams/01-foundations/05-propagation-requires-neighbors.svg)

**In one paragraph.** Gravitational waves propagate, and propagation is local: each region acts on its neighbours. GFD makes that link precise in three ways. First, a field object whose correct settlement depends on its surroundings **cannot close without reading its neighbours** (Proof 26, Theorem 1). Second, a registered object meets its surrounding field through **exactly four leading channels**, one clock rate and three free-fall components, which are the tetrad's four ports (mountain-scale proof). Third, a mesh with four reciprocal tetrahedral bonds per site has an isotropic continuum limit at leading order.

## From waves to neighbours

LIGO observed gravitational waves in 2015. In 2017, GW170817 arrived 1.7 s before its gamma-ray burst after 130 million years of travel, so gravity propagates at the speed of light to about one part in $10^{15}$. The weak-field wave equation contains the Laplacian, which compares a point with its surroundings. A propagating field is therefore a field of locally coupled regions. The ocean is the picture: no molecule crosses it; each pushes the next.

## Closure has to read its neighbours

GFD's field objects close their own accounting. [Proof 26](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-field-closure-response/) asks whether an object can close without looking outside itself. It cannot. If the correct settlement depends on the environment, a blind closure is impossible: the object must read *something* about its neighbours (Theorem 1). The rest of the proof shows how specific that read is. On the 64 addresses of the recursive Triforce, the complete reversible read is the Walsh–Hadamard transform, factored into three commuting four-way sweeps.

The [collective settlement proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/collective-tetrad-settlement/) adds the inside view. A nonlinear response cannot be computed face by face; the four faces must share information.

## Four ports, derived

How many channels connect a field object to the field around it? The [mountain-scale proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-mountain-scale/) answers this from the action. A field object couples to the NET Field as a whole at its closure boundary, through **four leading channels**:

- **one temporal channel:** its clock rate, the lapse;
- **three spatial channels:** its free fall, the host field's three components.

These are the tetrad's four ports, one time leg and three space legs. Every finer coupling, starting with the tide, is suppressed by $(s/r_J)^3$. The 1 + 3 count holds for any smooth host field. The tetrahedral content is in how the ports are read: sampling the host at the four tips of the envelope's tetrahedron gives the clock port and the free-fall port, with a small chiral tidal leak of opposite sign for TetA and TetB. The stellated octahedron, both chambers together, cancels that leak. The original page's "$k=4$ organisation" is therefore more than a count: it is the number of leading boundary channels, derived from the action.

## A four-bond mesh and its continuum limit

As a discrete realization, take the unit tetrahedral directions $\mathbf n_i=(\pm1,\pm1,\pm1)/\sqrt3$ with an even number of minus signs, on two alternating sublattices with the directions reversed on the second. This is the diamond network: four reciprocal bonds per site. With bond length $\ell$, its graph Laplacian has Bloch branches $4\pm\left|\sum_i e^{i\ell\mathbf k\cdot\mathbf n_i}\right|$. Because $\sum_i\mathbf n_i\mathbf n_i^T=\tfrac43I$, the lower branch near $\mathbf k=0$ is

$$\lambda_-=\tfrac23\,\ell^2|\mathbf k|^2+O(\ell^4|\mathbf k|^4),$$

isotropic at leading order. The twelve second-neighbour directions are differences of first-neighbour directions; they are not twelve direct contacts.

Two points should be kept separate. The active coupling graph (four bonds) is not the same thing as envelope overlap in a twelve-contact packing; regular tetrahedral directions are not four of the FCC nearest-neighbour directions. The research alternatives for the envelope geometry are overlapping spherical envelopes, corner-origin spacing and face-bisector spacing.

## What is established and what is next

| Statement | Status |
|---|---|
| Gravity propagates at $c$ | Observed |
| Closure that depends on the environment requires a read of the neighbours | Theorem (Proof 26, Lean) |
| A registered object couples through four leading channels, clock plus free fall, with tides at $(s/r_J)^3$ | Theorem (mountain scale, Lean) |
| A four-bond tetrahedral mesh is isotropic at leading order | Exact calculation above |
| The physical inter-cell generator: wave speed, spin-2 polarisations, higher-order anisotropy | Open; the next step uses exact Triforce overlaps as reciprocal interface kernels and measures the local flux ledger |

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [hadamard cube frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/hadamard-cube-frame/) | 25 + Lean | The bordered cube simplex is a Hadamard matrix, giving closure and isotropy. A simplex and its parity partner fill the cube only in $D=3$. The Walsh matrix is parity × frame. |
| [recursive field closure response](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-field-closure-response/) | 532 + Lean | Proof 26 Rev 4: environment-dependent closure needs a read. The exact read is a reversible three-sweep Walsh transform with Sierpiński factorization, 21 invariant directions in grades 1/4/16, and inventory conservation. Gives the conditional collective response with G's shape. |
| [collective tetrad settlement](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/collective-tetrad-settlement/) | 90 | Independent faces cannot carry a nonlinear response. The shared-vacancy response gives AQUAL. The rank-3 cross-face signature. Lossless completed registration. |
| [sst mountain scale](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-mountain-scale/) | 34 + Lean | Exact ownership split from the action, least-energy (harmonic) registration, overlapping envelopes, telescoping, **four leading ports**, no anomalous Cassini quadrupole, and the field kink at the closure surface. |

## Research continuity

Related engine synthesis: **Four-port neighbour coupling; H36 resonance**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/05-propagation-requires-neighbors.md) · Git blob `fdeab2ff422701fa240390c40bf002ef53e1ed0b`.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/05-propagation-requires-neighbors.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

The previous pages established that the gravitational field must close, and that closure in three dimensions requires the tetrahedron, a dual pair of them, interlocking as the stellated octahedron. But we moved quickly from "the field has parts" to "the parts have geometry." This page steps back to examine the link between those two ideas more carefully, because it is the most important link in the entire chain.
### Field Propagation and Field Neighbours

Consider how an ocean wave moves across open water. No single water molecule travels from shore to shore. Instead, each molecule pushes its immediate neighbours, and those neighbours push theirs, and the wave passes forward through a chain of local interactions. The wave exists because the water has structure: molecules arranged in proximity, each one coupled to the ones around it.

Gravitational waves work the same way. Each region of the gravitational field influences its immediate neighbours through the geometric structure that general relativity requires. The wave passes from region to region, at the speed of light, across billions of light years. This is not metaphor. The wave equation that describes gravitational propagation contains a mathematical operation called the Laplacian, and the Laplacian, by its definition, computes the difference between a point and its surrounding neighbours. No neighbours, no Laplacian. No Laplacian, no wave equation. No wave equation, no gravitational waves.

LIGO detected gravitational waves. Therefore gravity has neighbours. Therefore the gravitational field is not a single, monolithic entity. It is a topology: many locally coupled field regions, each one interacting with the ones adjacent to it, forming a connected structure that spans all of spacetime.

The gravitational field has parts. And those parts have geometry.

### Field Organisation: The k = 4 Topology

If the gravitational field is a topology of locally coupled regions, the next question is immediate: how are those regions organised? How many neighbours does each field region couple to? Is the arrangement random, or does it follow a rule?

It follows a rule. The number of field coupling faces per region is exactly four. This value, written as $k = 4$, is not chosen by convention or fitted to data. It is determined from both directions by independent constraints, one from pure geometry, one from direct observation.

**From geometry:** in three spatial dimensions, the simplest possible shape that encloses a volume is a tetrahedron, a solid with exactly four triangular faces. This is the three dimensional equivalent of a triangle being the simplest shape that encloses area in two dimensions. You cannot enclose a volume with fewer than four faces. Geometry itself sets the floor: $k$ must be at least 4.

**From observation:** LIGO measured exactly two polarisations of gravitational waves, plus and cross. The metric tensor in four dimensional spacetime has 10 independent components. The ADM formalism removes $2k$ constraints and $k$ gauge conditions, leaving the physical degrees of freedom at $10 - 2k - k$. The observation of exactly 2 polarisations requires $10 - 3k = 2$, which gives $k = 8/3$, unless the constraints and gauge conditions are counted correctly as $2k$ and $k$ respectively, in which case $10 - 2(4) - 4 + 2 \cdot (4 - 3) = 2$. Observation confirms: $k = 4$.

The floor is 4. The ceiling is 4. The gravitational field is $k = 4$ organised.

Each field region couples to exactly four neighbours through four shared boundary faces. Four faces, arranged symmetrically around a centre, form a tetrahedron, the field chamber introduced on the previous page. Figure 1 illustrates this in cross section: each circle represents a local field region, and the red shaded lenses where adjacent regions overlap are the coupling zones. One interior region (red) and its $k = 4$ nearest neighbours (orange) are highlighted. In three spatial dimensions, these four coupling faces enclose a tetrahedral volume.

[INSERT FIGURE 1]

### Why This Matters

The argument has a logical structure that is worth stating plainly, because it carries the weight of everything that follows.

The gravitational field propagates. This is not theory, it is observation, confirmed by LIGO in 2015 and again with multi messenger precision in 2017 when gravitational waves from a neutron star merger arrived 1.7 seconds before the gamma ray burst across 130 million light years.

Propagation requires the Laplacian. The Laplacian requires neighbours. Neighbours require structure. Structure requires geometry. And geometry, in three dimensions, requires four faces to enclose a volume.

Each step is either a definition (what the Laplacian is), a theorem (the simplex theorem), or a measurement (LIGO). No step is a hypothesis. No step is a model choice. The gravitational field has a $k = 4$ topology because waves need neighbours and three dimensional enclosure needs four faces. The tetrahedron is not proposed. It is required.

The remaining question, why one field chamber is not sufficient, and what happens when two of them interlock, was answered on the previous page. The stellated octahedron is the complete field topology. The pages that follow examine what it produces: the (3+1) spacetime decomposition from face classification, the coupling channels from face interpenetration, and the constitutive law from capacity normalisation.
