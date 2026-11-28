# Geometric Algebra Atlas

*GFD research · Electromagnetic sector · November 2026*

A visual and mathematical investigation of nine supplied geometric references, organized around four paired tetrahedral directions, signed edge algebra, spectral elimination, recursive subdivision and collective vortex modes. Each plate is an editable SVG reconstruction and has a dedicated mathematical chapter. Eight designs are distinct; one reference is repeated intentionally.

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

**Read next:** [Synthesis — exact polar/axial edge basis and Maxwell comparator](SYNTHESIS.md), [verification](VERIFICATION.md), [source register](SOURCES.md).

## What was established

- An exact oriented edge basis $U=[D\;A]/4$ intertwines all 24 tetrahedral symmetries with a polar and axial triplet. Its signed duality squares to minus identity. A known Maxwell symbol can be written in this basis; its derivation from native dynamics remains open.
- The 32-node edge-trisected cube has an exact spectral map $z^3-4z$. Keeping the odd axial channel as a Schur residue distinguishes actual network response from a naive projected merge.
- The twelve directed second-neighbour vectors have two different projected radii. Their planar second and fourth moments are isotropic, while their sixth moment contains a sixfold angular term.
- The inherited filtered H36 cycle lift was independently rerun on a 16-dimensional honeycomb patch at fourteen contrast frequencies. All 224 eigenvector preparations and their scaled inner products passed.

The drawings are idealizations based on visible structural motifs, not calibrated surveys, and do not identify physical dynamics. The fifth and eighth references repeat the same design. The ninth view is incomplete; its missing perimeter was completed by a sixfold drawing convention. Exact mathematical statements concern specified constructions, not their real-world origin. Existing GFD proofs remain unchanged.

## Reproduce

```bash
python -m pip install -r requirements.txt
python draw_atlas.py
python -m pytest -q test_atlas.py
```

The source for every SVG is `draw_atlas.py`. `atlas_algebra.py` contains the new calculations. `native_h36.py`, `spatial_algebra.py` and `geometry.py` preserve inherited implementation conventions. All frequencies and lengths in the graph calculations are dimensionless.
