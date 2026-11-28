# Gravity Field Dynamics — Documentation

`gravity` `general-relativity` `modified-gravity` `tetrad` `theoretical-physics` `cosmology` `documentation`

**Jump to:** [Index](#index) · [Start here](#start-here) · [Foundations](#foundations) · [Gravitation](#gravitation) · [Fundamental Constants](#fundamental-constants) · [Galactic Dynamics](#galactic-dynamics) · [API Reference](#api-reference) · [Engine Synthesis](#engine-synthesis) · [Formal proofs](#formal-proofs) · [Diagrams](#diagrams) · [Elsewhere in the repository](#elsewhere-in-the-repository)

These pages are the written documentation of the Gravity Field Dynamics (GFD) framework, by Stephen Nelson, Field Dynamics Research. They were originally published at docs.fielddynamics.org and are reproduced here as plain Markdown so they remain readable on GitHub whether or not that site is online. Equations are written in LaTeX and render directly on GitHub.

**November 2026 revision.** Each page in sections 0–5 opens with a revised reading of the page. It starts with an *In one paragraph* summary and an explanatory diagram, gives the proof results that bear on the page, and ends with a *What the proofs establish* table. The page as originally published follows in full under *Original treatment*, with its text unchanged. On 28 November 2026 every revised page was audited against the proof catalogue and rewritten. Results the proofs establish are now stated plainly; earlier drafts had hedged them. Results the earlier drafts omitted have been added: $G$ to 12 ppm with its look-elsewhere test, the $a_0$-free RAR slope test, the Tully–Fisher redshift test, the closed-frame spinor sign, and the null-rotation reading of 21/17/13. Genuine open premises are named once per page. The engine-synthesis notes gained proof-alignment tables. The per-page findings, including errors noted in the preserved originals, are in the [audit log](edition-notes/AUDIT_2026-11-28.md). The [formal proof register](PROOF_REGISTER.md) maps the proofs to the pages, and the earlier task register is in [`edition-notes/`](edition-notes/UPGRADE_TASKS.md).

![From geometry to observation: a reading map for the documentation](diagrams/overview/reading-map.svg)

Only completed pages are included. The documentation site also planned pages on nuclear physics, gauge and particle physics, quantum theory and cosmology, and several further gravitation topics; those exist only as outlines in the documentation repository and are not reproduced here. The research behind many of them is in [`research/`](../research/) and [`papers/`](../papers/).

## Index

**Evidence tags used in the revised pages** (as in the root README): **[T]** mathematical theorem · **[L]** machine-checked in Lean 4 · **[D]** derived under stated physical premises · **[O]** observational comparison · **[E]** exploratory.

**Headline results, with their grades:** two-root TetA/TetB geometry and $D=3$ [T+L] · $\mu=x/(1+x)$ forced within its premise class [T+L] · the net-field rule, where $\mu$ acts [T+L] · SPARC RAR, 164 galaxies, 0.181 dex, nothing fitted per galaxy [D/O] · $G=\tfrac{17}{13}\alpha^{21}\hbar c/m_e^2(1+\alpha/2\pi)$ to 12 ppm [D] · $m_e$ to 0.1% [D] · $1/\alpha=137+1/28$ to 2 ppm [E] · $H_0=70.2$ km/s/Mpc [E].

### Sections at a glance

| # | Section | What it covers | Pages | Begin with |
|---|---|---|---:|---|
| 0 | [Start here](#start-here) | The framework in plain language | 2 | [The Other Root](00-start-here/01-the-other-root.md) |
| 1 | [Foundations](#foundations) | Field closure, K = 4 and D = 3, the dual tetrahedron, the Field Origin and the stellated octahedron | 10 | [The Gravity Field](01-foundations/01-the-gravity-field.md) |
| 2 | [Gravitation](#gravitation) | The coupling polynomial, the field equation, μ(x), G, scale invariance and the covariant action | 7 | [Coupling Polynomial](02-gravitation/01-coupling-polynomial-structural-states.md) |
| 3 | [Fundamental Constants](#fundamental-constants) | α, the electron mass and spin, E = mc², H₀ and the constants suite | 6 | [Fine Structure Constant α](03-fundamental-constants/01-fine-structure-constant-alpha.md) |
| 4 | [Galactic Dynamics](#galactic-dynamics) | Rotation curves, mass decoding and the radial acceleration relation on SPARC | 3 | [Rotation Curves](04-galactic-dynamics/01-rotation-curves.md) |
| 5 | [API Reference](#api-reference) | Endpoints of the documentation site's computation API | 3 | [Rotation Curves API](05-api-reference/01-api-rotation-curves.md) |
| 6 | [Engine Synthesis](#engine-synthesis) | 150 historical DFP engine tests read alongside the current closure, vortex and coupling research | 14 | [Overview](06-engine-synthesis/README.md) |
| — | [Formal proofs](#formal-proofs) | The proof register and the proof-to-page crosswalk | 1 | [Proof register](PROOF_REGISTER.md) |

### Reading paths

| If you want | Read in this order |
|---|---|
| The ideas, without equations | [The Other Root](00-start-here/01-the-other-root.md) → [Closure of Closures](../CLOSURE_OF_CLOSURES.md) → [The Gravity Field](01-foundations/01-the-gravity-field.md) |
| The geometry, from first principles | [Field Closure Principle](01-foundations/02-field-closure-principle.md) → [Why K = 4 and D = 3](01-foundations/03-why-k4-d3.md) → [Dual Tetrahedron and Field Origin](01-foundations/04-dual-tetrahedron-field-origin.md) → [The Stellated Octahedron](01-foundations/10-stellated-octahedron.md) |
| The gravitational law | [Coupling Polynomial](02-gravitation/01-coupling-polynomial-structural-states.md) → [The Field Equation](02-gravitation/02-field-equation.md) → [Constitutive Law μ(x)](02-gravitation/03-constitutive-law-mu-x.md) → [Covariant Completion](02-gravitation/06-covariant-completion.md) |
| The constants | [Coupling Polynomial](02-gravitation/01-coupling-polynomial-structural-states.md) → [G from Topology](02-gravitation/04-g-from-topology.md) → [Fine Structure Constant α](03-fundamental-constants/01-fine-structure-constant-alpha.md) → [Electron Mass](03-fundamental-constants/02-electron-mass.md) → [Capstone Constants Suite](03-fundamental-constants/06-capstone-constants-suite.md) |
| The data | [Rotation Curves](04-galactic-dynamics/01-rotation-curves.md) → [Decoded Velocity to Effective Mass](04-galactic-dynamics/02-decoded-velocity-to-effective-mass.md) → [Radial Acceleration Relation](04-galactic-dynamics/03-radial-acceleration-relation.md) |
| The proofs behind the pages | [Formal proof register](PROOF_REGISTER.md) → [proof-to-page crosswalk](PROOF_TO_DOCUMENTATION.csv) → [`proofs/`](../proofs/README.md) |
| The engine and its tests | [Engine Synthesis overview](06-engine-synthesis/README.md) → [Recursive Triforce](06-engine-synthesis/02-recursive-triforce-3-plus-1-and-64-address-closure.md) → [Falsification and acceptance gates](06-engine-synthesis/14-falsification-countermodels-and-research-acceptance-gates.md) → [test traceability](../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) |

### Find by topic

| Topic | Pages |
|---|---|
| TetA, TetB and the two roots | [The Other Root](00-start-here/01-the-other-root.md) · [Dual Tetrahedron and Field Origin](01-foundations/04-dual-tetrahedron-field-origin.md) · [Bound/unbound states and TetB inventory](06-engine-synthesis/09-bound-unbound-field-states-hydrogen-and-tetb-inventory.md) |
| Field closure | [Field Closure Principle](01-foundations/02-field-closure-principle.md) · [Field Closure in GR](01-foundations/06-field-closure-in-gr.md) · [Closure of Closures](../CLOSURE_OF_CLOSURES.md) · [Variational action and recursive gluing](06-engine-synthesis/10-variational-action-boundary-flux-and-recursive-gluing.md) |
| The Field Origin | [Dual Tetrahedron and Field Origin](01-foundations/04-dual-tetrahedron-field-origin.md) · [Native H36 resonance and the Hadamard junction](06-engine-synthesis/06-native-h36-resonance-and-hadamard-junction.md) |
| Stellated octahedron and the cube | [The Stellated Octahedron](01-foundations/10-stellated-octahedron.md) · [The 28 Geometric Elements](01-foundations/09-twenty-eight-geometric-elements.md) · [Field geometry: cube, sphere and dual tetrahedra](06-engine-synthesis/01-field-geometry-cube-sphere-dual-tetrahedra.md) |
| Faces, ports and neighbours | [Face Structure and Spin](01-foundations/08-face-structure-and-spin.md) · [Propagation Requires Neighbors](01-foundations/05-propagation-requires-neighbors.md) · [Four-port neighbour coupling](06-engine-synthesis/05-four-port-neighbour-coupling-and-interface-parity.md) |
| 3+1 and the TIME face | [Why K = 4 and D = 3](01-foundations/03-why-k4-d3.md) · [Recursive Triforce](06-engine-synthesis/02-recursive-triforce-3-plus-1-and-64-address-closure.md) · [TIME-face completion](06-engine-synthesis/08-time-face-completion-clock-and-causal-propagation.md) |
| Coupling polynomial (21, 17, 13) | [Coupling Polynomial](02-gravitation/01-coupling-polynomial-structural-states.md) · [derivation](02-gravitation/01-coupling-polynomial-structural-states-derivation.md) · [Coupling polynomial, α²¹ and normalization](06-engine-synthesis/12-coupling-polynomial-alpha-21-and-gravitational-normalization.md) |
| Constitutive law μ(x) and $a_0$ | [Constitutive Law μ(x)](02-gravitation/03-constitutive-law-mu-x.md) · [The Characteristic Scale](01-foundations/07-characteristic-scale.md) |
| The field equation and the action | [The Field Equation](02-gravitation/02-field-equation.md) · [Covariant Completion](02-gravitation/06-covariant-completion.md) · [Poisson Equation and Scale Invariance](02-gravitation/05-poisson-scale-invariance.md) |
| G | [G from Topology](02-gravitation/04-g-from-topology.md) · [Coupling polynomial, α²¹ and normalization](06-engine-synthesis/12-coupling-polynomial-alpha-21-and-gravitational-normalization.md) |
| α, the electron and spin | [Fine Structure Constant α](03-fundamental-constants/01-fine-structure-constant-alpha.md) · [Electron Mass](03-fundamental-constants/02-electron-mass.md) · [Electron Spin](03-fundamental-constants/03-electron-spin.md) |
| Inverse square, E = mc² and electromagnetism | [Inverse Square, E = mc², Force Hierarchy](03-fundamental-constants/04-inverse-square-emc2-force-hierarchy.md) · [Spherical envelopes, Gauss law and electromagnetism](06-engine-synthesis/11-spherical-field-envelopes-gauss-law-and-electromagnetism.md) |
| Cosmology and H₀ | [H0 Prediction](03-fundamental-constants/05-h0-prediction.md) · [Cosmology API](05-api-reference/03-api-cosmology.md) |
| Rotation curves and mass decoding | [Rotation Curves](04-galactic-dynamics/01-rotation-curves.md) · [Decoded Velocity to Effective Mass](04-galactic-dynamics/02-decoded-velocity-to-effective-mass.md) · [Radial Acceleration Relation](04-galactic-dynamics/03-radial-acceleration-relation.md) |
| Vortex picture | [The Other Root](00-start-here/01-the-other-root.md) · [Vortex circulation, through-flow and stability](06-engine-synthesis/07-vortex-circulation-through-flow-and-stability.md) |
| π, BBP and the Walsh read | [Pi, BBP, binary addressing and Walsh spectral read](06-engine-synthesis/04-pi-bbp-binary-addressing-and-walsh-spectral-read.md) · [Deterministic engine ledger](06-engine-synthesis/03-deterministic-engine-ledger-and-snapshot-registration.md) |
| Gravitational waves | [Tensor modes and continuum limit](06-engine-synthesis/13-gravitational-wave-tensor-modes-and-continuum-limit.md) |
| Formal proofs and Lean audits | [Formal proof register](PROOF_REGISTER.md) · [proof-to-page crosswalk](PROOF_TO_DOCUMENTATION.csv) · [`proofs/`](../proofs/README.md) |
| Tests, falsification and verification | [Falsification and acceptance gates](06-engine-synthesis/14-falsification-countermodels-and-research-acceptance-gates.md) · [test traceability](../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [`tests/`](../tests/README.md) |

## Contents

### Start here

1. [The Other Root](00-start-here/01-the-other-root.md): the story of the missing mass for a general reader, from Rubin's flat rotation curves to the tug of war between TetA and TetB, what $a_0$ is, and how a galaxy works like a vortex. The same article is at the top level of the repository as [`THE_MISSING_MASS.md`](../THE_MISSING_MASS.md).
2. [Closure of Closures](../CLOSURE_OF_CLOSURES.md): how gravity might keep its books locally, once and by reference. Every object closes, and to the level above it is a pointer; what the mountain-scale and closure-surface proofs have shown, and what they have not.

<sub>[↑ Index](#index)</sub>

### Foundations

1. [The Gravity Field](01-foundations/01-the-gravity-field.md): gravity as a field that carries its own topology rather than inheriting geometry from a background.
2. [Field Closure Principle](01-foundations/02-field-closure-principle.md): if the field has parts, those parts must be complete.
3. [Why K = 4 and D = 3](01-foundations/03-why-k4-d3.md): why closure selects three space dimensions and four faces.
4. [Dual Tetrahedron and Field Origin](01-foundations/04-dual-tetrahedron-field-origin.md): the tetrahedral field chamber, its dual, and the Field Origin where they meet.
5. [Propagation Requires Neighbors](01-foundations/05-propagation-requires-neighbors.md): the link between "the field has parts" and "the parts have geometry".
6. [Field Closure in GR](01-foundations/06-field-closure-in-gr.md): where closure already lives in five independent formalisms of general relativity.
7. [The Characteristic Scale](01-foundations/07-characteristic-scale.md): the scale at which the field crosses from one regime to the other.
8. [Face Structure and Spin](01-foundations/08-face-structure-and-spin.md): each face as an active coupling port of the field chamber.
9. [The 28 Geometric Elements](01-foundations/09-twenty-eight-geometric-elements.md): a count of every component of the field envelope.
10. [The Stellated Octahedron](01-foundations/10-stellated-octahedron.md): the complete object.

<sub>[↑ Index](#index)</sub>

### Gravitation

1. [Coupling Polynomial and Structural States](02-gravitation/01-coupling-polynomial-structural-states.md): $f(K,s) = 1 + sK + K^2$ and its values 21, 17 and 13 · [full derivation](02-gravitation/01-coupling-polynomial-structural-states-derivation.md)
2. [The Field Equation](02-gravitation/02-field-equation.md): from the three structural states to the field equation.
3. [Constitutive Law μ(x)](02-gravitation/03-constitutive-law-mu-x.md): how the field responds, $\mu = x/(x+1)$.
4. [G from Topology](02-gravitation/04-g-from-topology.md): the gravitational constant from the coupling polynomial.
5. [Poisson Equation and Scale Invariance](02-gravitation/05-poisson-scale-invariance.md): closure holding at every scale, from atom to star to galaxy.
6. [Covariant Completion](02-gravitation/06-covariant-completion.md): the covariant action and what it predicts.

<sub>[↑ Index](#index)</sub>

### Fundamental Constants

1. [Fine Structure Constant α](03-fundamental-constants/01-fine-structure-constant-alpha.md)
2. [Electron Mass](03-fundamental-constants/02-electron-mass.md)
3. [Electron Spin](03-fundamental-constants/03-electron-spin.md)
4. [Inverse Square, E = mc², Force Hierarchy](03-fundamental-constants/04-inverse-square-emc2-force-hierarchy.md)
5. [H0 Prediction](03-fundamental-constants/05-h0-prediction.md)
6. [Capstone Constants Suite](03-fundamental-constants/06-capstone-constants-suite.md): the constants together, from a single starting equation.

<sub>[↑ Index](#index)</sub>

### Galactic Dynamics

1. [Rotation Curves](04-galactic-dynamics/01-rotation-curves.md): predicted rotation curves for SPARC galaxies from baryonic mass alone, alongside MOND and ΛCDM.
2. [Decoded Velocity to Effective Mass](04-galactic-dynamics/02-decoded-velocity-to-effective-mass.md): the inverse mass-decode pipeline.
3. [Radial Acceleration Relation](04-galactic-dynamics/03-radial-acceleration-relation.md): observed against baryonic acceleration across the SPARC sample.

<sub>[↑ Index](#index)</sub>

### API Reference

1. [Rotation Curves](05-api-reference/01-api-rotation-curves.md): predicted circular velocities for a named SPARC galaxy.
2. [Galaxy Catalog](05-api-reference/02-api-galaxy-catalog.md): the SPARC catalogue of 175 galaxies.
3. [Cosmology](05-api-reference/03-api-cosmology.md): plot-ready cosmology data bundles.

<sub>[↑ Index](#index)</sub>

### Engine Synthesis

A connected reading of 150 selected historical DFP engine tests with the current closure, vortex and neighbour-coupling research. Each chapter separates exact algebra, conditional model calculations, physical hypotheses and observations. [Overview](06-engine-synthesis/README.md) · [test traceability](../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [diagrams](diagrams/engine-synthesis/)

| # | Chapter | Focus | Classes |
|---:|---|---|---:|
| 1 | [Field Geometry: Cube, Sphere and Dual Tetrahedra](06-engine-synthesis/01-field-geometry-cube-sphere-dual-tetrahedra.md) | The cube address system, the two parity tetrahedra and their symmetries | 8 |
| 2 | [Recursive Triforce: the 3+1 Architecture and 64-Address Read](06-engine-synthesis/02-recursive-triforce-3-plus-1-and-64-address-closure.md) | Three spatial faces plus a TIME face; the 4·4·4 = 64 paired-address refinement | 17 |
| 3 | [Deterministic Engine Ledger and Snapshot Registration](06-engine-synthesis/03-deterministic-engine-ledger-and-snapshot-registration.md) | The single-pass traversal ledger and what it does and does not register | 26 |
| 4 | [Pi, BBP, Binary Addressing and Walsh Spectral Read](06-engine-synthesis/04-pi-bbp-binary-addressing-and-walsh-spectral-read.md) | The octal π traversal, BBP structure and the Walsh read | 21 |
| 5 | [Four-Port Neighbour Coupling and Interface Parity](06-engine-synthesis/05-four-port-neighbour-coupling-and-interface-parity.md) | Face channels, the overlap matrix W and neighbour currents | 10 |
| 6 | [Native H36 Resonance and the Hadamard Junction](06-engine-synthesis/06-native-h36-resonance-and-hadamard-junction.md) | The lossless four-port junction and H36 scattering resonances | 9 |
| 7 | [Vortex Circulation, Through-Flow and Stability](06-engine-synthesis/07-vortex-circulation-through-flow-and-stability.md) | The fluid and stability simulations and their vortex observables | 16 |
| 8 | [TIME-Face Completion, Clock and Causal Propagation](06-engine-synthesis/08-time-face-completion-clock-and-causal-propagation.md) | The 3+1 completion event and its 75% null model | 7 |
| 9 | [Bound/Unbound States, Hydrogen and TetB Inventory](06-engine-synthesis/09-bound-unbound-field-states-hydrogen-and-tetb-inventory.md) | Empty and retained TetB inventory; hydrogen as one activated field | 6 |
| 10 | [Variational Action, Boundary Flux and Recursive Gluing](06-engine-synthesis/10-variational-action-boundary-flux-and-recursive-gluing.md) | Boundary matching and nested registration without reopening interiors | 8 |
| 11 | [Spherical Field Envelopes, Gauss Law and Electromagnetism](06-engine-synthesis/11-spherical-field-envelopes-gauss-law-and-electromagnetism.md) | Spherical flux and the inverse-square law | 5 |
| 12 | [Coupling Polynomial, α²¹ and Gravitational Normalization](06-engine-synthesis/12-coupling-polynomial-alpha-21-and-gravitational-normalization.md) | 21, 17/13 and the 1, 4, 16 grade dimensions | 6 |
| 13 | [Gravitational Wave Tensor Modes and Continuum Limit](06-engine-synthesis/13-gravitational-wave-tensor-modes-and-continuum-limit.md) | Two transverse-traceless polarizations as a continuum test | 4 |
| 14 | [Falsification, Countermodels and Research Acceptance Gates](06-engine-synthesis/14-falsification-countermodels-and-research-acceptance-gates.md) | Countermodels and the gates a claim has to pass | 7 |

The engine synthesis was written in this repository and is not part of the docs-site copy described [below](#the-full-documentation-site-flask-app).

<sub>[↑ Index](#index)</sub>

## Formal proofs

The [formal proof register](PROOF_REGISTER.md) lists each proof in the catalogue with its recorded checks, whether it is formalised in Lean, the result it establishes and its scope. The [proof-to-page crosswalk](PROOF_TO_DOCUMENTATION.csv) shows which proofs each page draws on, and every revised page carries its own proof table. The counts are those recorded in the proof catalogue at the time of the revision, not reruns.

![The GFD mathematical proof architecture](diagrams/overview/formal-proof-architecture.svg)

<sub>[↑ Index](#index)</sub>

## Diagrams

Documentation figures are kept in [`diagrams/`](diagrams/), one subfolder per section, so `diagrams/02-gravitation/03-constitutive-law-mu-x.svg` belongs to `02-gravitation/03-constitutive-law-mu-x.md`. They are self-contained SVGs that render on GitHub in light and dark themes.

| Folder | Figures |
|---|---|
| [`diagrams/overview/`](diagrams/overview/) | The reading map, the proof architecture and the design reference |
| [`diagrams/00-start-here/`](diagrams/00-start-here/) | One figure per page, named after the page |
| [`diagrams/01-foundations/`](diagrams/01-foundations/) | One figure per page, named after the page |
| [`diagrams/02-gravitation/`](diagrams/02-gravitation/) | One figure per page, named after the page |
| [`diagrams/03-fundamental-constants/`](diagrams/03-fundamental-constants/) | One figure per page, named after the page |
| [`diagrams/04-galactic-dynamics/`](diagrams/04-galactic-dynamics/) | One figure per page, named after the page |
| [`diagrams/05-api-reference/`](diagrams/05-api-reference/) | One figure per page, named after the page |
| [`diagrams/engine-synthesis/`](diagrams/engine-synthesis/) | One figure per engine-synthesis chapter, 01–14 |
| [`01-foundations/assets/`](01-foundations/assets/) | The original images of the Foundations pages |
| [`../diagrams/`](../diagrams/) | Repository-wide framework diagrams |

<sub>[↑ Index](#index)</sub>

## Elsewhere in the repository

| Where | What |
|---|---|
| [Repository README](../README.md) | The framework summary, results on SPARC and status |
| [`proofs/`](../proofs/README.md) | Curated mathematical proofs and their Lean audits |
| [`tests/`](../tests/README.md) | Repository-level tests and traceability to the historical engine suite |
| [`papers/`](../papers/) | Preprints, LaTeX sources and revisions |
| [`research/`](../research/) | The research trail and numerical investigations |
| [`RESEARCH_INDEX.md`](../RESEARCH_INDEX.md) | The detailed catalogue of papers and research |
| [`GFD_COLES_NOTES.md`](../GFD_COLES_NOTES.md) | Condensed technical reference |
| [`llms.txt`](../llms.txt) | Machine-readable ontology and terminology |

<sub>[↑ Index](#index)</sub>

## The full documentation site (Flask app)

The complete documentation site is available as a separate repository, **[fielddynamics/docs](https://github.com/fielddynamics/docs)**. It is a small Flask application that renders these pages with section navigation, interactive figures and the per-page validation scripts (`tests/validate.py`), and it serves the machine-readable `llms.txt`. To run it locally:

```bash
git clone https://github.com/fielddynamics/docs
cd docs
pip install -r requirements.txt
python app.py
```

Then open <http://localhost:5000/framework/>.

The pages in this folder are a copy of the completed pages in that repository, taken in October 2026. The November 2026 revision (diagrams, proof alignment and evidence tags) was made here and has not been applied to the docs repository; the original page text is preserved under each page's *Original treatment*.
