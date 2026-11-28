# Gravity Field Dynamics — Documentation

`gravity` `general-relativity` `modified-gravity` `tetrad` `theoretical-physics` `cosmology` `documentation`

These pages are the written documentation of the Gravity Field Dynamics (GFD) framework, by Stephen Nelson, Field Dynamics Research. They were originally published at docs.fielddynamics.org and are reproduced here as plain Markdown so they remain readable on GitHub whether or not that site is online. Equations are written in LaTeX and render directly on GitHub.

Only completed pages are included. The documentation site also planned pages on nuclear physics, gauge and particle physics, quantum theory and cosmology, and several further gravitation topics; those exist only as outlines in the documentation repository and are not reproduced here. The research behind many of them is in [`research/`](../research/) and [`papers/`](../papers/).

## Contents

### Start here

1. [The Other Root](00-start-here/01-the-other-root.md): the story of the missing mass for a general reader, from Rubin's flat rotation curves to the tug of war between TetA and TetB, what $a_0$ is, and how a galaxy works like a vortex. The same article is at the top level of the repository as [`THE_MISSING_MASS.md`](../THE_MISSING_MASS.md).
2. [Closure of Closures](../CLOSURE_OF_CLOSURES.md): how gravity might keep its books locally, once and by reference. Every object closes, and to the level above it is a pointer; what the mountain-scale and closure-surface proofs have shown, and what they have not.

### Foundations

1. [The Gravity Field](01-foundations/01-the-gravity-field.md)
2. [Field Closure Principle](01-foundations/02-field-closure-principle.md)
3. [Why K = 4 and D = 3](01-foundations/03-why-k4-d3.md)
4. [Dual Tetrahedron and Field Origin](01-foundations/04-dual-tetrahedron-field-origin.md)
5. [Propagation Requires Neighbors](01-foundations/05-propagation-requires-neighbors.md)
6. [Field Closure in GR](01-foundations/06-field-closure-in-gr.md)
7. [The Characteristic Scale](01-foundations/07-characteristic-scale.md)
8. [Face Structure and Spin](01-foundations/08-face-structure-and-spin.md)
9. [The 28 Geometric Elements](01-foundations/09-twenty-eight-geometric-elements.md)
10. [The Stellated Octahedron](01-foundations/10-stellated-octahedron.md)

### Gravitation

1. [Coupling Polynomial and Structural States](02-gravitation/01-coupling-polynomial-structural-states.md) · [derivation](02-gravitation/01-coupling-polynomial-structural-states-derivation.md)
2. [The Field Equation](02-gravitation/02-field-equation.md)
3. [Constitutive Law μ(x)](02-gravitation/03-constitutive-law-mu-x.md)
4. [G from Topology](02-gravitation/04-g-from-topology.md)
5. [Poisson Equation and Scale Invariance](02-gravitation/05-poisson-scale-invariance.md)
6. [Covariant Completion](02-gravitation/06-covariant-completion.md)

### Fundamental Constants

1. [Fine Structure Constant α](03-fundamental-constants/01-fine-structure-constant-alpha.md)
2. [Electron Mass](03-fundamental-constants/02-electron-mass.md)
3. [Electron Spin](03-fundamental-constants/03-electron-spin.md)
4. [Inverse Square, E = mc², Force Hierarchy](03-fundamental-constants/04-inverse-square-emc2-force-hierarchy.md)
5. [H0 Prediction](03-fundamental-constants/05-h0-prediction.md)
6. [Capstone Constants Suite](03-fundamental-constants/06-capstone-constants-suite.md)

### Galactic Dynamics

1. [Rotation Curves](04-galactic-dynamics/01-rotation-curves.md)
2. [Decoded Velocity to Effective Mass](04-galactic-dynamics/02-decoded-velocity-to-effective-mass.md)
3. [Radial Acceleration Relation](04-galactic-dynamics/03-radial-acceleration-relation.md)

### API Reference

1. [Rotation Curves](05-api-reference/01-api-rotation-curves.md)
2. [Galaxy Catalog](05-api-reference/02-api-galaxy-catalog.md)
3. [Cosmology](05-api-reference/03-api-cosmology.md)

### Engine Synthesis

A connected reading of 150 selected historical DFP engine tests with the current closure, vortex and neighbour-coupling research. [Overview](06-engine-synthesis/README.md) · [test traceability](../tests/engine-synthesis/TEST_COVERAGE_INDEX.md)

1. [Field Geometry: Cube, Sphere and Dual Tetrahedra](06-engine-synthesis/01-field-geometry-cube-sphere-dual-tetrahedra.md)
2. [Recursive Triforce: the 3+1 Architecture and 64-Address Read](06-engine-synthesis/02-recursive-triforce-3-plus-1-and-64-address-closure.md)
3. [Deterministic Engine Ledger and Snapshot Registration](06-engine-synthesis/03-deterministic-engine-ledger-and-snapshot-registration.md)
4. [Pi, BBP, Binary Addressing and Walsh Spectral Read](06-engine-synthesis/04-pi-bbp-binary-addressing-and-walsh-spectral-read.md)
5. [Four-Port Neighbour Coupling and Interface Parity](06-engine-synthesis/05-four-port-neighbour-coupling-and-interface-parity.md)
6. [Native H36 Resonance and the Hadamard Junction](06-engine-synthesis/06-native-h36-resonance-and-hadamard-junction.md)
7. [Vortex Circulation, Through-Flow and Stability](06-engine-synthesis/07-vortex-circulation-through-flow-and-stability.md)
8. [TIME-Face Completion, Clock and Causal Propagation](06-engine-synthesis/08-time-face-completion-clock-and-causal-propagation.md)
9. [Bound/Unbound States, Hydrogen and TetB Inventory](06-engine-synthesis/09-bound-unbound-field-states-hydrogen-and-tetb-inventory.md)
10. [Variational Action, Boundary Flux and Recursive Gluing](06-engine-synthesis/10-variational-action-boundary-flux-and-recursive-gluing.md)
11. [Spherical Field Envelopes, Gauss Law and Electromagnetism](06-engine-synthesis/11-spherical-field-envelopes-gauss-law-and-electromagnetism.md)
12. [Coupling Polynomial, α²¹ and Gravitational Normalization](06-engine-synthesis/12-coupling-polynomial-alpha-21-and-gravitational-normalization.md)
13. [Gravitational Wave Tensor Modes and Continuum Limit](06-engine-synthesis/13-gravitational-wave-tensor-modes-and-continuum-limit.md)
14. [Falsification, Countermodels and Research Acceptance Gates](06-engine-synthesis/14-falsification-countermodels-and-research-acceptance-gates.md)

The engine synthesis was written in this repository and is not part of the docs-site copy described below. Its diagrams are in [`diagrams/engine-synthesis/`](diagrams/engine-synthesis/).

## Diagrams

Documentation figures are kept in [`diagrams/`](diagrams/), one subfolder per section. They are self-contained SVGs that render on GitHub in light and dark themes. (The repository-wide framework diagrams remain in the top-level [`diagrams/`](../diagrams/) folder; the Foundations pages keep their original images in `01-foundations/assets/`.)

## The full documentation site (Flask app)

The complete documentation site is available as a separate repository, **[fielddynamics/docs](https://github.com/fielddynamics/docs)**. It is a small Flask application that renders these pages with section navigation, interactive figures and the per-page validation scripts (`tests/validate.py`), and it serves the machine-readable `llms.txt`. To run it locally:

```bash
git clone https://github.com/fielddynamics/docs
cd docs
pip install -r requirements.txt
python app.py
```

Then open <http://localhost:5000/framework/>.

The pages in this folder are a copy of the completed pages in that repository, taken in October 2026. If the two differ, the docs repository holds the source; changes made there are not synchronised here automatically.
