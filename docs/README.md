# Gravity Field Dynamics

**Research documentation · Field Dynamics Research**  
Stephen Nelson · November 2026 research edition

[Research repository](../README.md) · [Proof register](PROOF_REGISTER.md) · [Subject index](REFERENCE_INDEX.md#subject-index) · [Documentation website](https://docs.fielddynamics.org)

## Preface

Gravity Field Dynamics (GFD) investigates whether the geometry of the relativistic tetrad, together with field closure, can provide a common foundation for gravitation, fundamental constants and galactic dynamics. Its starting point is the dual tetrahedral frame: two parity-related chambers, TetA and TetB, whose geometric completion forms a stellated octahedron. From this foundation, the framework develops a constitutive response, a covariant action and a programme of observational and computational tests.

This handbook follows the development of that argument. The first four parts move from geometry to dynamics, constants and observation. Part V opens the computational research programme: the recursive field engine, spectral addressing, neighbouring field objects and the registration of closed systems. Technical reference and the mathematical proof apparatus follow as appendices.

![Reading map from geometric foundations through field dynamics to observation](diagrams/overview/reading-map.svg)

## How to use this handbook

Read the parts in sequence for a systematic introduction, or enter through the route that best suits your purpose.

<a id="reading-paths"></a>

| Reader | Recommended starting point |
| --- | --- |
| New to GFD | [Introduction](#introduction), then [Part I — Foundations](#part-i--foundations) |
| Physicist or mathematician | [Part II — Gravitation](#part-ii--gravitation), with the [formal proof register](PROOF_REGISTER.md) |
| Observational researcher | [Part IV — Galactic dynamics](#part-iv--galactic-dynamics), then the [research papers](../papers/) |
| Computational researcher | [Part V — Engine synthesis](#part-v--engine-synthesis), with the [test coverage index](../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) |
| Looking up a specific concept | [Subject index](REFERENCE_INDEX.md#subject-index) or [technical reference](#appendix-a--technical-reference) |

The revised chapters distinguish mathematical results from their physical premises and empirical tests. Evidence notation used throughout: **[T]** mathematical theorem; **[L]** Lean 4 formalisation; **[D]** derivation under stated physical premises; **[O]** observational comparison; **[E]** exploratory result. For the scope of each theorem, consult the [proof register](PROOF_REGISTER.md).

<a id="index"></a>
<a id="sections-at-a-glance"></a>
<a id="contents"></a>

## Table of contents

<a id="start-here"></a>

### Introduction

The conceptual motivation for a dual-root field and a hierarchy of closure. No prior knowledge of the GFD formalism is required.

- [The other root](00-start-here/01-the-other-root.md) — the missing-mass problem, the second tetrad root and the two field chambers.
- [Closure of closures](../CLOSURE_OF_CLOSURES.md) — distributed field accounting, local closure and recursive registration from individual objects to galaxies. *(Companion essay.)*

<a id="foundations"></a>

### Part I — Foundations

The geometry comes first. This part develops enclosure and closure, the selection of the four-leg frame in three spatial dimensions, its parity partner, the Field Origin and the completed stellated geometry.

| Chapter | Title and scope |
| --- | --- |
| 1.01 | [The gravity field](01-foundations/01-the-gravity-field.md) — topology carried by the field itself. |
| 1.02 | [Field closure principle](01-foundations/02-field-closure-principle.md) — geometric enclosure, completeness and collective settlement. |
| 1.03 | [Why K = 4 and D = 3](01-foundations/03-why-k4-d3.md) — selection of the tetrahedral frame under the stated symmetry and closure premises. |
| 1.04 | [Dual tetrahedron and Field Origin](01-foundations/04-dual-tetrahedron-field-origin.md) — the two roots and their common origin. |
| 1.05 | [Propagation requires neighbors](01-foundations/05-propagation-requires-neighbors.md) — the relation between local geometry and propagation. |
| 1.06 | [Field closure in general relativity](01-foundations/06-field-closure-in-gr.md) — closure across five formulations of GR. |
| 1.07 | [The characteristic scale](01-foundations/07-characteristic-scale.md) — the acceleration scale $a_0$ and the crossover between field regimes. |
| 1.08 | [Face structure and spin](01-foundations/08-face-structure-and-spin.md) — the four faces as coupling ports and their relation to spin. |
| 1.09 | [The twenty-eight geometric elements](01-foundations/09-twenty-eight-geometric-elements.md) — the geometric inventory of the field envelope. |
| 1.10 | [The stellated octahedron](01-foundations/10-stellated-octahedron.md) — the completed dual-frame geometry. |

<a id="gravitation"></a>

### Part II — Gravitation

From a closed geometry to a gravitational law. The structural polynomial supplies the states 21, 17 and 13; the constitutive law governs the acceleration-dependent response. The part proceeds from local response and the net-field rule to scale invariance and covariant completion.

| Chapter | Title and scope |
| --- | --- |
| 2.01 | [Coupling polynomial and structural states](02-gravitation/01-coupling-polynomial-structural-states.md) — $f(K,s)=1+sK+K^2$ and its three states. |
| 2.01a | [Coupling polynomial: full derivation](02-gravitation/01-coupling-polynomial-structural-states-derivation.md) — the mathematical development behind the structural states. |
| 2.02 | [The field equation](02-gravitation/02-field-equation.md) — the transition from structural states to gravitational response. |
| 2.03 | [Constitutive law μ(x)](02-gravitation/03-constitutive-law-mu-x.md) — the exchange-symmetric response $\mu(x)=x/(1+x)$ and its derivation. |
| 2.04 | [G from topology](02-gravitation/04-g-from-topology.md) — Newton's constant from the coupling polynomial, $\alpha^{21}$ and the electron mass, derived under stated premises. |
| 2.05 | [Poisson equation and scale invariance](02-gravitation/05-poisson-scale-invariance.md) — the field equation across scales and boundary conditions. |
| 2.06 | [Covariant completion](02-gravitation/06-covariant-completion.md) — the SST action, AQUAL functional, preferred foliation and relativistic limits. |

<a id="fundamental-constants"></a>

### Part III — Fundamental constants

The framework's geometric and dynamical relations are assembled into a constants programme: coupling, the electron, spin, the force hierarchy and the cosmic horizon. Newton's constant and the electron mass are derived under stated premises **[D]**; the structural reading of $\alpha$ and the Hubble-scale relation are exploratory **[E]**. The capstone collects every relation with its grade.

| Chapter | Title and scope |
| --- | --- |
| 3.01 | [Fine-structure constant α](03-fundamental-constants/01-fine-structure-constant-alpha.md) — the structural reading of electromagnetic coupling, $1/\alpha=137+1/28$ (exploratory). |
| 3.02 | [Electron mass](03-fundamental-constants/02-electron-mass.md) — three routes to the closure scale and the derivation of $m_e$ from closure saturation. |
| 3.03 | [Electron spin](03-fundamental-constants/03-electron-spin.md) — closed-frame holonomy and its spinor interpretation. |
| 3.04 | [Inverse square, E = mc² and force hierarchy](03-fundamental-constants/04-inverse-square-emc2-force-hierarchy.md) — flux, mass–energy and relative coupling strengths. |
| 3.05 | [Hubble constant H₀](03-fundamental-constants/05-h0-prediction.md) — the exploratory relation between the characteristic scale and the horizon. |
| 3.06 | [Capstone constants suite](03-fundamental-constants/06-capstone-constants-suite.md) — the relations, numerical comparisons and evidence grades in one place. |

<a id="galactic-dynamics"></a>

### Part IV — Galactic dynamics

The field law meets observation. This part develops the forward prediction of rotation curves, the inverse problem of effective mass and the radial acceleration relation (RAR). The SPARC analysis includes both the fitted-curve comparison and a test of the response slope independent of $a_0$; see chapter 4.03 for the stated sample and assumptions.

| Chapter | Title and scope |
| --- | --- |
| 4.01 | [Rotation curves](04-galactic-dynamics/01-rotation-curves.md) — circular velocities from baryonic mass and comparison with other models. |
| 4.02 | [Decoded velocity to effective mass](04-galactic-dynamics/02-decoded-velocity-to-effective-mass.md) — the inverse mass-decode pipeline. |
| 4.03 | [Radial acceleration relation](04-galactic-dynamics/03-radial-acceleration-relation.md) — the SPARC relation, residuals and slope test. |

<a id="engine-synthesis"></a>

### Part V — Engine synthesis

The computational counterpart to Parts I–IV. Fourteen chapters bring 150 selected historical Distributed Field Processing (DFP) test classes into contact with the newer closure, spectral, interface and vortex research. Exact identities, model calculations and proposed physical mechanisms are distinguished; the historical tests are not independent experimental validation.

[Engine overview](06-engine-synthesis/README.md) · [Test traceability](../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Engine figures](diagrams/engine-synthesis/)

| Chapter | Title and scope |
| --- | --- |
| 5.01 | [Field geometry: cube, sphere and dual tetrahedra](06-engine-synthesis/01-field-geometry-cube-sphere-dual-tetrahedra.md) — parity, addresses and geometric symmetries. |
| 5.02 | [Recursive Triforce: 3+1 architecture and 64-address read](06-engine-synthesis/02-recursive-triforce-3-plus-1-and-64-address-closure.md) — spatial faces, TIME face and paired refinement. |
| 5.03 | [Deterministic engine ledger and snapshot registration](06-engine-synthesis/03-deterministic-engine-ledger-and-snapshot-registration.md) — traversal and registration semantics. |
| 5.04 | [Pi, BBP, binary addressing and Walsh spectral read](06-engine-synthesis/04-pi-bbp-binary-addressing-and-walsh-spectral-read.md) — digit traversal and spectral addressing. |
| 5.05 | [Four-port neighbour coupling and interface parity](06-engine-synthesis/05-four-port-neighbour-coupling-and-interface-parity.md) — face channels, overlap matrix and neighbour currents. |
| 5.06 | [Native H36 resonance and the Hadamard junction](06-engine-synthesis/06-native-h36-resonance-and-hadamard-junction.md) — lossless junction and resonance structure. |
| 5.07 | [Vortex circulation, through-flow and stability](06-engine-synthesis/07-vortex-circulation-through-flow-and-stability.md) — circulation and stability observables. |
| 5.08 | [TIME-face completion, clock and causal propagation](06-engine-synthesis/08-time-face-completion-clock-and-causal-propagation.md) — the completion event and its null model. |
| 5.09 | [Bound/unbound states, hydrogen and TetB inventory](06-engine-synthesis/09-bound-unbound-field-states-hydrogen-and-tetb-inventory.md) — retained inventory and the hydrogen model. |
| 5.10 | [Variational action, boundary flux and recursive gluing](06-engine-synthesis/10-variational-action-boundary-flux-and-recursive-gluing.md) — the mechanics of nested registration and boundary matching. |
| 5.11 | [Spherical field envelopes, Gauss law and electromagnetism](06-engine-synthesis/11-spherical-field-envelopes-gauss-law-and-electromagnetism.md) — spherical flux and inverse-square behaviour. |
| 5.12 | [Coupling polynomial, α²¹ and gravitational normalization](06-engine-synthesis/12-coupling-polynomial-alpha-21-and-gravitational-normalization.md) — the coupling grades and the ratio 17/13. |
| 5.13 | [Gravitational-wave tensor modes and continuum limit](06-engine-synthesis/13-gravitational-wave-tensor-modes-and-continuum-limit.md) — transverse-traceless modes as a continuum test. |
| 5.14 | [Falsification, countermodels and research acceptance gates](06-engine-synthesis/14-falsification-countermodels-and-research-acceptance-gates.md) — criteria for accepting or rejecting model claims. |

<a id="api-reference"></a>

### Appendix A — Technical reference

The computation API of the original documentation website, organized by resource. These are endpoint references, not chapters in the physical argument.

| Reference | Title and scope |
| --- | --- |
| A.01 | [Rotation curves API](05-api-reference/01-api-rotation-curves.md) — predicted circular velocities for a named SPARC galaxy. |
| A.02 | [Galaxy catalog API](05-api-reference/02-api-galaxy-catalog.md) — the 175-galaxy SPARC catalogue. |
| A.03 | [Cosmology API](05-api-reference/03-api-cosmology.md) — plot-ready cosmological data bundles. |

<a id="formal-proofs"></a>

### Appendix B — Mathematical proofs and verification

The formal catalogue records 27 proof packages, 18 formalised in Lean 4, at the revision pinned in the proof register. The register states the established result and the scope boundary of each proof; its check counts are catalogue records, not reruns. For the current catalogue and reproducibility instructions, follow the source links below.

- [Formal proof register](PROOF_REGISTER.md) — theorem statements, premises, formalisation and recorded checks.
- [Proof-to-documentation crosswalk](PROOF_TO_DOCUMENTATION.csv) — machine-readable links between proofs and chapters.
- [Proof catalogue and source packages](../proofs/README.md) — the mathematical development and Lean audits.
- [Test library](../tests/README.md) — computational tests and traceability.
- [Documentation audit](edition-notes/AUDIT_2026-11-28.md) — chapter-level proof alignment and corrections.

<a id="find-by-topic"></a>
<a id="diagrams"></a>
<a id="elsewhere-in-the-repository"></a>
<a id="the-full-documentation-site-flask-app"></a>

### Appendix C — Indexes and companion resources

- [Subject index](REFERENCE_INDEX.md#subject-index) — alphabetical entry points for specific concepts and equations.
- [Results at a glance](REFERENCE_INDEX.md#results-at-a-glance) — selected results with evidence grades and primary chapters.
- [Figure library](REFERENCE_INDEX.md#figure-library) — diagrams organized by subject and chapter.
- [Research resources](REFERENCE_INDEX.md#research-resources) — papers, research notes, machine-readable terminology and the original Flask application.
- [About this edition](REFERENCE_INDEX.md#about-this-edition) — provenance, revision history and maintenance guidance.

---

*This handbook contains the completed documentation and the integrated engine synthesis. It does not reproduce unfinished outlines from the original documentation site. The underlying research, proofs and papers are maintained in their respective repository directories.*
