# Propagation Requires Neighbors

> **Visual research edition** · DOC-07 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/05-propagation-requires-neighbors.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![Propagation Requires Neighbors — explanatory diagram](../diagrams/01-foundations/05-propagation-requires-neighbors.svg)

## Four reciprocal connections as a candidate mesh

Choose the unit tetrahedral directions $\mathbf n_i=(\pm1,\pm1,\pm1)/\sqrt3$ with an even number of minus signs. An alternating pair of origin sublattices, with directions reversed on the second, realizes four reciprocal bonds per site (diamond topology). The twelve second-neighbour displacement directions are differences of distinct first-neighbour directions. This is not twelve direct contacts.

Let $\ell$ denote bond length. The graph Laplacian has Bloch branches $4\pm|\sum_i e^{i\ell\mathbf k\cdot\mathbf n_i}|$. Near zero wavevector, the lower branch is

$$\lambda_-=\tfrac23\ell^2|\mathbf k|^2+O(\ell^4|\mathbf k|^4).$$

This establishes leading isotropy for the candidate graph. It does not establish the physical propagation speed or a spin-2 wave equation. Higher-order anisotropy is a concrete test target.

## Packing is not connectivity

The historical claim of four active and eight inactive contacts in a twelve-contact shell is a hypothesis, not a consequence of ordinary equal-sphere packing. Regular tetrahedral first directions cannot be selected as four exact FCC nearest directions. The research alternatives include overlapping spherical envelopes, corner-origin spacing and face-bisector spacing. Distinguish the active graph from envelope overlap.

The next step is to use exact Triforce overlaps as reciprocal interface kernels and measure the local flux ledger. Propagation in a continuum does not require a discrete material substrate; this construction is a proposed discrete realization of locality.

## Formal proof foundations — November 2026

Proof 26 establishes a sufficient-read criterion and exact recursive registration; the collective proof establishes that independent nonlinear face commits are inadequate in general. The mountain-scale theorem gives four leading boundary channels (clock and three free-fall components) for a registered object. These are concrete mathematical reasons to investigate the four-port architecture; the physical intercell propagation generator remains a separate target.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [hadamard cube frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/hadamard-cube-frame/) | 25 + Lean | The bordered sign simplex is Hadamard; closure and isotropy follow. A simplex and its parity partner exhaust the cube only in D=3; W8 factors into parity and frame. |
| [recursive field closure response](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-field-closure-response/) | 532 + Lean | Proof 26 Rev 4: sufficient reads, exact susceptibility, reversible three-sweep Walsh, Sierpinski factorization, invariant grades 1/4/16, inventory conservation; conditional collective determinant normalization. |
| [collective tetrad settlement](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/collective-tetrad-settlement/) | 90 | Independent-face obstruction, normalized permutation-invariant quadratic capacity, shared-vacancy vector equilibrium, AQUAL elimination, rank-3 cross-face susceptibility, lossless completed registration. |
| [sst mountain scale](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-mountain-scale/) | 34 + Lean | Ownership split from action, harmonic least-energy sweep, overlapping envelopes, telescoping, four leading ports, anisotropic shell result and field kink. |

## Research continuity

Related engine synthesis: **Four-port neighbour coupling; H36 resonance**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/05-propagation-requires-neighbors.md) · Git blob `fdeab2ff422701fa240390c40bf002ef53e1ed0b`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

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
