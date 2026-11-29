# Geometric Algebra Atlas

*GFD research · Electromagnetic sector · November 2026*

A visual and mathematical investigation of eleven supplied geometric references, organized around four paired tetrahedral directions, signed edge algebra, spectral elimination, recursive subdivision and collective vortex modes. Each plate is an editable SVG reconstruction and has a dedicated mathematical chapter. Ten designs are distinct; one reference is repeated intentionally. The overview shows the original nine plates; the two additions are linked below.

![Atlas overview](figures/atlas-overview.png)

## Reading guide

| Plate | Chapter and mathematical question | Vector drawing |
|---|---|---|
| 01 | [Recursive star cluster](chapters/01-recursive-star-cluster.md) — fivefold versus tetrahedral symmetry | [SVG](figures/01-recursive-star-cluster.svg) |
| 02 | [Stellated circular envelope](chapters/02-stellated-circular-envelope.md) — dual-triangle intersection and overlap | [SVG](figures/02-stellated-circular-envelope.svg) |
| 03 | [Hexagonal block wireframe](chapters/03-hexagonal-block-wireframe.md) — projection and hidden coordinates | [SVG](figures/03-hexagonal-block-wireframe.svg) |
| 04 | [Trisected cube network](chapters/04-trisected-cube-network.md) — exact spectral decimation | [SVG](figures/04-trisected-cube-network.svg) |
| 05 | [Sixfold flower](chapters/05-sixfold-flower.md) — cyclic phase and compact modes | [SVG](figures/05-sixfold-flower.svg) |
| 06 | [Trihexagonal refinement](chapters/06-trihexagonal-refinement.md) — four-child subdivision and line graphs | [SVG](figures/06-trihexagonal-refinement.svg) |
| 07 | [Twelve-direction junction](chapters/07-twelve-direction-junction.md) — second neighbours and oriented EM edge algebra | [SVG](figures/07-twelve-direction-junction.svg) |
| 08 | [Sixfold flower, repeated reference](chapters/08-sixfold-flower-repeat.md) — intensity and phase conjugation | [SVG](figures/08-sixfold-flower-repeat.svg) |
| 09 | [Cube and trefoil ring](chapters/09-cube-and-trefoil-ring.md) — triple overlap and threefold modes | [SVG](figures/09-cube-and-trefoil-ring.svg) |
| 10 | [Eightfold collective flywheel](chapters/10-eightfold-collective-flywheel.md) — internal circulation, Walsh reads and core activation | [SVG](figures/12-eightfold-collective-flywheel.svg) |
| 11 | [Radial vortex recruitment](chapters/11-radial-vortex-recruitment.md) — exact interface power, temporal onset and coherent source multipoles | [SVG](figures/13-radial-vortex-recruitment.svg) |

**Read next:** [Synthesis — exact polar/axial edge basis and Maxwell comparator](SYNTHESIS.md), [verification](VERIFICATION.md), [source register](SOURCES.md).

## What was established

- An exact oriented edge basis $U=[D\;A]/4$ intertwines all 24 tetrahedral symmetries with a polar and axial triplet. Its signed duality squares to minus identity. A known Maxwell symbol can be written in this basis; its derivation from native dynamics remains open.
- The 32-node edge-trisected cube has an exact spectral map $z^3-4z$. Keeping the odd axial channel as a Schur residue distinguishes actual network response from a naive projected merge.
- The twelve directed second-neighbour vectors have two different projected radii. Their planar second and fourth moments are isotropic, while their sixth moment contains a sixfold angular term.
- The inherited filtered H36 cycle lift was independently rerun on a 16-dimensional honeycomb patch at fourteen contrast frequencies. All 224 eigenvector preparations and their scaled inner products passed.

The original two added chapters derive the current–port capacity identity, an interface-dependent reversal of directional recruitment, distinct early-time excitation orders, and the full Bloch source derivative. [Combined verification](verification-extended.log): 30 named tests passed.

## Further algebra and relation to GFD

Each chapter now ends with a section that carries its plate's algebra one step further and states where it meets an established GFD structure. Exact results are marked [T]; readings are marked as readings.

| Plate | Further result | GFD structure it meets |
|---|---|---|
| 01 | Fivefold symmetry appears only when the centre couples like a fifth face | Closure $2(D+1)=2^D$ fails at $D=4$; the Origin's state 17 differs from the chambers' |
| 02 | The hexagram is the six field corners; the centre is $1$ and $I$ | Maxwell's equations on the cube: $\mathbf E$, $\mathbf B$ and the invariants |
| 03 | Each cube face carries one edge of each tetrahedron, in its own bivector plane | The tetrahedron's edge field placed on the cube's faces |
| 04 | Any subdivision in closed form; the 4 in $z^3-4z$ is $K=D+1$; registration never mixes Walsh grades | Proof 26's boundary record, in a solvable model |
| 05 | The Flower of Life is the identical-cube tiling seen along a body diagonal; one cube is the seed | The framework's cube lattice; the Flower-of-Life goal of the flywheel research |
| 06 | Triangle counts follow $\begin{pmatrix}3&1\\1&3\end{pmatrix}$, eigenvalues $K$ and $D-1$ | Proof 23's pointing partition, $40/24$ on four faces |
| 07 | The tetrahedron's edges and the cube's field corners are one representation; $\mathcal J=I$; the Maxwell symbol is $\langle\mathbf kF\rangle_{1,2}$ | Maxwell's equations on the cube |
| 08 | Phase conjugation is time reversal: reversion, $\mathbf E$ kept, $\mathbf B$ reversed | Why the pointer needs a phase-sensitive record |
| 09 | The cube's corners are a Fano plane; Proof 26's 21 directions are three Fano planes | Proof 26's $\mathrm{PG}(2,4)$, $21=f(4,+1)$ |
| 10 | The flywheel as four vortex tubes through the Field Origin | GFD's spiral–throat–spiral vortex; Helmholtz's theorem |
| 11 | The twelve directions are the cube's edge neighbours, the only chamber-matched contacts; the source's next term | The framework's "twelve neighbours, four active" (a reading) |

![The Flower of Life from the cube tiling](figures/16-flower-of-life-from-the-cube-tiling.svg)

The 29 checks are in [`test_gfd_relations.py`](test_gfd_relations.py); the two diagrams are drawn by `draw_gfd_relations.py`.

The drawings are idealizations based on visible structural motifs, not calibrated surveys, and do not identify physical dynamics. The fifth and eighth references repeat the same design. The ninth view is incomplete; its missing perimeter was completed by a sixfold drawing convention. Exact mathematical statements concern specified constructions, not their real-world origin. Existing GFD proofs remain unchanged.

## Consolidated research: Chapters 10–11

The full verified derivations from the subsequent collective studies are now embedded directly in the two geometry chapters, rather than distributed across independent archives. Chapter 07 also contains the spatial-operator intersection.

| Primary chapter | Included algebra |
|---|---|
| [10 — Eightfold collective flywheel](chapters/10-eightfold-collective-flywheel.md) | Orientation tensor and tomography; exact temporal read; delayed activation; full-state linearization; nonlinear branch folds; Gram conservation; constrained energy and scaling |
| [11 — Radial vortex recruitment](chapters/11-radial-vortex-recruitment.md) | Native transit and shell powers; path interference; stationary nonlinear continuation; fixed-inventory frequency shift; boundary reduction; twelve-direction Laplacian; band edge and Green function; discrete gravitational settlement; AQUAL and closure flux |
| [07 — Twelve-direction junction](chapters/07-twelve-direction-junction.md) | Polar–axial edge basis and the second-neighbour spatial operator |

Supporting studies retain every original derivation, local figure, data file, test and verification log: [collective flywheel and recruitment](studies/collective-flywheel-and-recruitment/README.md) and [twelve-direction settlement](studies/twelve-direction-settlement/README.md). These are organized beneath the atlas, not parallel research folders. The primary chapters are the consolidated reading path; the study chapters are reproducibility records.

**Terminology:** low-acceleration regime means a small dimensionless gradient relative to $a_0$, not access to TetB. See [model and notation dictionary](MODEL_DICTIONARY.md), [consolidated verification](CONSOLIDATED_VERIFICATION.md) and [source register](SOURCES.md).

## Reproduce

```bash
python -m pip install -r requirements.txt
python draw_atlas.py
python draw_flywheel_recruitment.py
python draw_gfd_relations.py
python -m pytest -q test_atlas.py test_flywheel_recruitment.py test_gfd_relations.py
```

The original nine plates and two synthesis drawings are generated by `draw_atlas.py`. The four new diagrams are generated by `draw_flywheel_recruitment.py`, and figures 16 and 17 by `draw_gfd_relations.py`. `atlas_algebra.py` contains the new calculations. `native_h36.py`, `spatial_algebra.py` and `geometry.py` preserve inherited implementation conventions. All frequencies and lengths in the graph calculations are dimensionless.

Run `python verify_all.py` from this directory to execute the three suites in separate working directories. Their helper module names overlap, so do not collect them into a single pytest process.

## Further chapter investigations

See [the investigation register](CHAPTER_INVESTIGATIONS.md) for new algebra in plates 01–09 and the associated verification suite.

## Second algebraic research pass: Chapters 01–09

All nine earlier chapters now include a focused second investigation, derivations and a new scientific SVG. The strongest results are the native loop correction (01), exact internal pole modes (04), uniform ten-cell compact state under a candidate nonlinearity (05), reflection-resolved Proof 26 contrasts (06), and the finite-spacing gravitational tangent (07). The other chapters develop sign-sensitive transfer, dynamic observation, basis-independent circulation and nonlinear trefoil overlap. See the [task register](CHAPTER_INVESTIGATIONS.md#second-research-pass--nine-independent-tasks) and [verification](ROUND2_VERIFICATION.md). Original vector plates and previous studies are retained.

```bash
python -m pytest -q test_chapter_algebra_advanced.py
python plot_advanced_chapters.py
python verify_all.py
```
