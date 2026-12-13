# GFD Standard Field Model (SFM)

*Gravity Field Dynamics · Field Dynamics Research · November 2026*

**One complete stellated octahedron per field. Eight constituent vortices. One Field Origin. Four reciprocal external ports.**

The Standard Field Model (SFM) is the proposed internal research reference architecture joining the Hadamard geometry, Triforce vortex dynamics, overlapping Flower of Life lattice, optical resonator and Distributed Field Processing (DFP). It is a mathematical candidate for the microscopic field, not a replacement for the full covariant SST action or an experimentally validated theory of gravity.

![Unified field architecture](figures/27_unified_field_architecture.svg)

## Start here

**Three Hadamard sweeps.** The [coupled oscillator calculation](closure-audit/electron-hadamard/OSCILLATOR_SWEEPS.md) connects the four-port clock to the 64-address transform. The [diagram](closure-audit/electron-hadamard/oscillator_sweeps.pdf) shows which of the 21 invariant modes a proposed cyclic read recovers.

**TetA–TetB exchange.** The [15-site derivation and tests](closure-audit/core-exchange/README.md) show that matched energies and couplings give periodic exchange through the octahedral core. The [illustrated summary](closure-audit/core-exchange/exchange.pdf) distinguishes this exact result from the proposed four-port response. Permanent capture remains open.

**December closure audit:** [Flywheel closure and resonance studies](closure-audit/) collects the current-based frame reconstruction, time-face carrier matching, Flower surface and return-layer calculations, and directional registration experiments. The reports give the tested model assumptions and reproduction commands.

**Current dynamical research:** [Vortex-induced recursive refinement](../vortex-induced-triforce-refinement/) integrates the [eight-ring/core flywheel](../vortex-induced-triforce-refinement/core-flywheel/) and the [refined octahedral current decomposition](../vortex-induced-triforce-refinement/core-hodge/). The core has five visible and twelve invisible circulation directions at the secondary resolution; aggregation must follow circulation separation. The original Stage VII and IX models remain distinct; the physical fine action and torsion map are open.

**Collective engine and geometry bridge:** [One collective flywheel](../vortex-induced-triforce-refinement/collective-engine/) derives the twelve central edge currents from the four face currents, [its closed algebra](../vortex-induced-triforce-refinement/collective-engine/closed-algebra/) reduces the flywheel to a two-link chain with sharp occupation bounds, and [the geometry bridge](../vortex-induced-triforce-refinement/collective-engine/geometry-bridge/) shows the four oriented stellation cycles have the regular tetrahedral Gram matrix $4I-J$, intrinsically and with an explicit sign twist under reflections. This is conditional on the existing incidence structure; it does not yet show that the vortices generate an embedded geometry.


**Latest geometric extension:** [Recursive Triforce geometry](../recursive-triforce-geometry/) — one candidate 64-address hierarchy, fixed-lattice depth-two criterion, 40/24 pointing parity and explicit symmetry obstructions; actual subchannel dynamics remain open. The π and projective corner-pair calculations are computational representations, not another physical ledger. Earlier: [Three sub-reads of one closure engine](THREE_SUBREAD_CLOSURE.md) — exact reversible radix-four hierarchy, native phase-neutral Pauli read, 21 invariant contrast modes and conditional collective optical attenuation. Earlier: [Projective Walsh–G bridge](PROJECTIVE_WALSH_G_BRIDGE.md) — exact 64-address quotient into 22 orbit modes, 1/4/16 flag, and the reduced FWHT; physical attenuation remains open. Earlier: [Native Walsh read](NATIVE_WALSH_READ.md) — complete core history decoder from the unchanged vortex Hamiltonian, exact grade resolvents, and symmetry obstruction to autonomous raw butterflies. Earlier: [π-addressed FWHT closure](PI_WALK_FWHT.md) — exact two-index Walsh read, π scheduling, sparse digit decoder and coverage-mask obstruction. Earlier: [Inside the closure engine](CLOSURE_ENGINE_INTERNALS.md) — boundary conjugate energy, exact angular flux through actual Triforce tiles, radial optical feedback and original-H vortex exchange clock. Earlier: [Electron closure settlement](ELECTRON_CLOSURE_SETTLEMENT.md) — simultaneous mass, closure radius and G, idempotent radial energy, conditional four-port impedance matching and normalization limits. Earlier: [Dynamic tetrad settlement](DYNAMIC_TETRAD_SETTLEMENT.md) — exact central-first response, scalar and full-cell optical observability, coexistence with circulating vortices, static slip counterexample and conditional GR settlement constraint. Earlier: [Collective optical closure normalization](G_CLOSURE_DERIVATION.md) — conditional electromagnetic-reference derivation and microscopic normalization obstruction. [Matter vortex and signed charge](MATTER_VORTEX_CHARGE.md) — complete eight-register read, chamber-charge conservation obstruction, conditional inward/outward vortex equilibria and static electric/gravity ledger. The [spectral gravity read](SPECTRAL_GRAVITY_READ.md) remains the microscopic scalar response bridge.

| Resource | Purpose |
|---|---|
| [Unified technical synthesis](UNIFIED_HADAMARD_FIELD_DYNAMICS.md) | The full field architecture and network equations |
| [Optical four-port resonator](OPTICAL_FOUR_PORT_RESONATOR.md) | Latest 12-channel / 4-bright / 8-dark result and its conditions |
| [Detailed illustrated walkthrough](TECHNICAL_WALKTHROUGH.md) | Preserved full earlier README: internal vortex mathematics, historical results and upstream context |
| [Interactive Flower lattice](hadamard_flower_explorer.html) | Rotate the field lattice and examine the projection |
| [Verification record](VERIFICATION.md) · [Visual index](VISUAL_INDEX.md) | Reproduction commands, proof logs and illustrations |

## Gravitational normalization — one G, not two

The SFM inherits the existing GFD tree-level normalization $G^{(0)}_{\rm GFD}=(17/13)\alpha_{\rm EM}^{21}\hbar c/m_e^2$ [D, conditional on photonic attenuation and the proposed structural combination rule]. Upstream also proposes the factor $1+\alpha_{\rm EM}/(2\pi)$. The spectral coefficient $\eta^2f_0^2/(2\pi K)$ is a **matching target**, not a free alternative G. The [collective optical closure extension](G_CLOSURE_DERIVATION.md) realizes the tree-level target conditionally via a full 21-mode amplitude and locked trace stiffness ratio, without fitting G. The existing SFM has not derived the required physical read selection or the loop correction. See the [G normalization bridge](G_NORMALIZATION_BRIDGE.md) for the dimensionless target and explicit missing steps.

## 1. Standard field specification

| Component | Definition in the candidate model |
|---|---|
| Field unit | One whole stellated octahedron, not one vortex or one tetrahedron |
| Geometry | Hadamard cube with two complementary regular tetrahedra, TetA and TetB |
| Constituent vortices | Eight stellations, each with a three-lateral-tile ring |
| Core | Shared octahedron; collective circulation generated by constituent dynamics |
| Triforce graph | 24 lateral tiles, eight central tiles, one central position; 104 original bonds |
| Directional Field Origin | One position with a scalar and polar triplet; 36 complex amplitudes in the extended field model |
| Direct external ports | Four alternating Hadamard directions; reciprocal active parity on the neighbouring sublattice |
| Optical mode space | Twelve lateral input channels: four symmetric bright modes and eight zero-sum winding modes |
| External embedding | Overlapping-origin diamond lattice; distinct from the original cubic-centre/junction tiling |
| Accounting | Antisymmetric interface flux and conservative regional boundary ledger |
| Structural capacities | 21, 17, 13 from the existing coupling polynomial, not derived from the optical mode counts |

![Eight constituent vortex envelopes](figures/05_hollow_vortex_envelopes.png)

The funnel rendering is conceptual; the finite graph establishes circulation in specific model states, not a physical funnel profile or universal through-flow. The model admits eight-ring solutions with an empty core, generated core circulation and a stationary eight-ring/core configuration. See the [sustained flywheel proof](SUSTAINED_TRIFORCE_FLYWHEEL.md) for the exact assumptions.

## 2. From one field to the lattice

![Exact Hadamard Flower projection](figures/24_hadamard_flower.svg)

[T] The body-diagonal projection has thirteen distinct planar positions and a 2:1 outer-to-inner radius ratio. Placing complete neighbouring field origins at the four active cube corners and reversing active parity gives a connected diamond graph. The planar circles are a Flower of Life construction, not literal projected spherical boundaries.

![Four reciprocal neighbour origins](figures/26_flower_diamond_network.svg)

The overlapping-origin model has **4 direct neighbours, 12 second neighbours and 12 further spherical-overlap neighbours** (16 solid-contact neighbours, 28 overlapping spherical envelopes in total). These counts must not be confused with the twelve optical channels. The original 12-total-neighbour / 4-active / 8-inactive spatial hypothesis remains open.

## 3. Optical interface and vortex read

![Overlapping Triforce interface](figures/25_flower_triforce_overlap.svg)

[T] The exact geometric overlap kernel is

$$W=\frac19\begin{pmatrix}0&2&2&1\\2&0&2&1\\2&2&0&1\\1&1&1&6\end{pmatrix}.$$

Its central-mediated rank-one factor is

$$W_c=\frac1{54}(1,1,1,6)^T(1,1,1,6).$$

For a direct bond from field $i$ to field $j$ along corner $s$, the candidate Hamiltonian block is $H_{ji}=-\kappa F_{-s}\mathcal W F_s^T$, with $\mathcal W=W$ (full interface) or $\mathcal W=W_c$ (filtered variant). Reverse blocks are adjoints. The model hopping scale $\kappa$ is dimensionless and not physically calibrated.

![Four bright and eight dark optical modes](figures/29_optical_projectors.svg)

[T/D] Each active port has one symmetric mode and two zero-sum winding modes. The coherent read has rank four and an eight-dimensional dark kernel. The full overlap kernel transmits winding modes; the central-mediated variant suppresses their direct external read. No individual basis channel is inherently dark. Three of the eight initially row-dark modes can reach the isolated directional Field Origin through internal dynamics; five remain origin-dark under the specified unfiltered local Hamiltonian. The physical selection of the central branch is [E], not derived.

![Calculated optical scattering](figures/30_optical_scattering.svg)

## 4. Distributed Field Processing and bound states

![Spectral gravity read](figures/33_spectral_read.svg)

[D] The [spectral extension](SPECTRAL_GRAVITY_READ.md) derives an isotropic band-edge stiffness and polar intensity-gradient read from the same 72-coordinate microscopic Bloch operator. Its static susceptibility has a conditional inverse-Laplacian pole. The real scalar reference is not a circulating solution, and the physical source, normalization and work coupling remain [E].

![Field read and static bridge checks](figures/32_field_read_bridge.svg)

[T/D] The [field-read extension](FIELD_ORIGIN_GRAVITY_READ.md) establishes the neutral origin read $\mathbf P=2\operatorname{Re}(a^*\mathbf b)$ and a source-directed leading-order read in both Flower interface variants. A separate static potential functional on the diamond graph produces a twelve-neighbour Schur stencil and the Newtonian/AQUAL formal continuum operators. Physical identification of the two reads, mass coupling and microscopic stiffness remain [E].

[D] The chosen Hermitian lattice dynamics conserve occupation and energy. For any set of cells $U$,

$$\frac{d}{dt}\sum_{i\in U}N_i=-\sum_{i\in U,\,j\notin U}J_{i\to j}.$$

Internal transfers cancel, leaving the boundary ledger. This is a candidate microscopic accounting mechanism, not a derivation of physical mass registration. Every Field Object in the existing GFD framework closes; overlapping closures retain single-valued ownership, and a larger closure does not reopen smaller internal accounting.

![Conservative filtered and unfiltered network](figures/31_optical_network.svg)

[E] The same geometry is the starting point for the proposed stellar-forge capture mechanism: compression of a complete incoming field into a receiving Field Origin and retained TetB occupation. This remains a nonlinear research target, not a result of the closed linear transport model. The [bound-field research](BOUND_FIELD_CAPTURE.md) connects this hypothesis to Papers VII, XI and XIII.

![Propagating and proposed bound field](figures/14_propagating_vs_bound.svg)

### Matter and electrical response

![Signed radial response and TetA circulation](figures/35_matter_response_rings.svg)

[T] The complete eight-coordinate Walsh read separates the two chamber intensities; their difference $q=n_B-n_A$ is chamber-odd and their total is chamber-even. The existing optical Hamiltonian does **not** conserve the bare tile occupation difference. [D/E] A separately specified conservative reduced energy supports neutral, inward (empty retained TetB) and occupied-TetB outward-read minima and neutral TetA circulation. A dressed transfer witness conserves a total signed charge even with chamber exchange, and a separate constrained diamond graph yields static Gauss settlement. This is not yet a physical electron, charge quantization, actual capture or an electromagnetic field theory. See [the new proof and research gates](MATTER_VORTEX_CHARGE.md).

![Reduced matter equilibria, charge compensation and electric kernel](figures/34_matter_charge.svg)

### Triforce–tetrad dictionary

![Triforce channels and coframe](figures/37_triforce_tetrad_read.svg)

[T/D] The [Triforce tetrad read](TRIFORCE_TETRAD_READ.md) defines a real lowered-index read $X$ on the actual 16 tiles of either chamber, $e=\eta UXU^T$, $g=UX^TJXU^T$, with flat reference $X=J$. It intertwines all 24 tetrahedral permutations and identifies 10 linear metric modes and 6 infinitesimal frame modes (3 edge-gradient boosts and 3 cycle rotations). In a specified weak scalar gauge, equal temporal and spatial potentials correspond to equal central contrasts. The continuous gauge symmetry, single physical metric, dynamical read, connection transport and Einstein action are not derived. The filtered optical interface transmits only four instantaneous dimensions, not all 16. The separate 40/24 connection split is not the coframe gauge split.

## 5. Status and decisive open questions

| Result | Status |
|---|---|
| Hadamard, Triforce, projection and overlap geometry | [T] Exact mathematical geometry |
| Eight-ring and generated collective-core circulation | [T/D] Specific finite graph solutions with stated coefficients and initial conditions |
| Four reciprocal ports and 4/12/12 neighbour shells | [T] In the chosen overlapping-origin embedding |
| Four bright / eight dark coherent modes | [T/D] Symmetric read and specified optical boundary selection |
| Lossless reciprocal transport and collective ledger | [D] For the chosen Hamiltonian |
| Physical interface selection, literal 12/4/8 neighbours, nonlinear stability and permanent capture | [E] Open |
| Full eight-register parity read; bare chamber charge obstruction | [T/D] Exact algebra and original-H counterexample |
| Reduced three-state vortex/charge model and neutral TetA response | [D] Conditional on chosen energy and response terms |
| Physical electron, elementary charge, capture, Maxwell dynamics and common source coupling | [E] Open |
| G normalization | [D] inherited upstream conditional formula; [E] microscopic matching and loop derivation open |
| Microscopic derivation of gravity laws, physical scales and continuum limit | [E] Open |

**Terminology:** follow the upstream [GFD conventions](https://github.com/fielddynamics/research/blob/main/llms.txt). SST names the full four-term covariant action only. $\mu(x)=x/(1+x)$ is the constitutive law, $x=g_t/a_0$; it acts at drained levels. Bound drainless systems use bare $G$ and Newton/GR at leading order. The proposed microscopic capture model has not derived $x(1-\mu_b)^2=\mu_b$. TetB is neither reverse time nor the deep field. Scale universality means compositional settlement and registration, not geometric self-similarity.

## 6. Complete research index

| Stage / extension | Proof or research specification | Recorded assertions |
|---|---|---:|
| I | [Hadamard null cone foundation](archive/stages-I-VI/TECHNICAL_FOUNDATION.md) | 501 |
| II | [Current registration and nonlinear core harmonics](archive/stages-I-VI/TECHNICAL_FOUNDATION.md) | 483 |
| III | [Extended validation](archive/stages-I-VI/EXTENDED_VALIDATION.md) | 211 |
| IV | [Core hardening](archive/stages-I-VI/CORE_HARDENING.md) | 170 |
| V | [Face/core clarification](archive/stages-I-VI/FACE_CORE_CLARIFICATION.md) | 132 |
| VI | [Triforce flywheel](archive/stages-I-VI/TRIFORCE_FLYWHEEL.md) | 271 |
| VII | [Sustained flywheel](SUSTAINED_TRIFORCE_FLYWHEEL.md) | 809 |
| VIII | [Open directional throat](OPEN_THROAT.md) | 160 |
| IX | [Coupled directional Field Origins](COUPLED_FIELD_ORIGINS.md) | 115 |
| X (exploratory) | [Bound-field capture](BOUND_FIELD_CAPTURE.md) | — |
| Packing | [Whole-field FCC four-port packing](FOUR_PORT_PACKING.md) | 348 |
| Corner-first | [Rigid-sphere contact bound](CORNER_FIRST_PACKING.md) | 43 |
| Flower | [Hadamard–Flower lattice](HADAMARD_FLOWER_LATTICE.md) | 314 |
| Unified | [Unified field dynamics](UNIFIED_HADAMARD_FIELD_DYNAMICS.md) | 316 |
| Optical | [Four-port optical resonator](OPTICAL_FOUR_PORT_RESONATOR.md) | 108 |
| Field read | [Field Origin gravity read](FIELD_ORIGIN_GRAVITY_READ.md) | 130 |
| Spectral read | [Microscopic spectral gravity read](SPECTRAL_GRAVITY_READ.md) | 194 |
| Matter read | [Matter vortex and signed charge](MATTER_VORTEX_CHARGE.md) | 157 |
| G normalization | [Collective optical closure](G_CLOSURE_DERIVATION.md) | 33 |
| Tetrad read | [Triforce–tetrad dictionary](TRIFORCE_TETRAD_READ.md) | 282 |
| Dynamic tetrad | [Dynamic tetrad settlement](DYNAMIC_TETRAD_SETTLEMENT.md) | 210 |
| Electron closure | [Electron closure settlement](ELECTRON_CLOSURE_SETTLEMENT.md) | 87 |
| Closure engine | [Inside the four-port closure engine](CLOSURE_ENGINE_INTERNALS.md) | 104 |
| π walk | [π-addressed FWHT](PI_WALK_FWHT.md) | 126 |
| Native Walsh | [Native core Walsh read](NATIVE_WALSH_READ.md) | 74 |
| Projective | [Projective Walsh–G bridge](PROJECTIVE_WALSH_G_BRIDGE.md) | 39 |
| Three sub-reads | [Recursive closure engine](THREE_SUBREAD_CLOSURE.md) | 91 |
| Vertex | [Field Origin vertex: resonance and nonspatial transfer](FIELD_ORIGIN_VERTEX.md) (opening note; candidate law) | 8 |
| Vertex research | [Factorisation, nonlinear dynamics, spectrum, curvature, constitutive vertex, ordered response and aperture](vertex-research/) ([interactive](vertex-research/interactive/index.html)) | 3,675 |
| | **Total recorded passing assertions** | **9,191** |

The assertions are not independent theorems. Historical Stages I–IX were rerun at Stage IX; subsequent counts refer to the respective extension's own run. Only the new three-subread verifier was run in this edition; previous assertions remain recorded. No new Lean compilation or browser regression is claimed. The original documents and historical results remain intact.

### Dynamic tetrad settlement — previous extension

![Central response, slip and observability](figures/38_dynamic_tetrad.svg)

[T/D] The [dynamic tetrad investigation](DYNAMIC_TETRAD_SETTLEMENT.md) proves central-first excitation and a five-coordinate scalar history read, exact filtered observability rank 26 versus full rank 36, and coexistence of stationary winding with a scalar mode in the filtered lattice. The raw static intensity dictionary fails the equal-potential GR constraint; two metric-sensitive E directions are hidden in the filtered histories. The GR settlement functional is expressed in channel coordinates as a matching target, not derived microscopic dynamics. G normalization, gauge, spin-2 and curvature remain open.

## 7. Reproduce the results

Install Python dependencies (NumPy, SciPy, SymPy and Matplotlib). From the package root:

```sh
python -m pip install numpy scipy sympy matplotlib
# Historical stages I–IX only:
python run_all_verifiers.py
# Later extensions, individually:
python verify_four_port_packing.py
python verify_corner_first.py
python verify_hadamard_flower.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_unified_flower.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_optical_ports.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_field_read.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_spectral_read.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_matter_charge.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_g_closure.py
OPENBLAS_NUM_THREADS=1 python verify_tetrad_read.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_dynamic_tetrad.py
python verify_electron_closure.py
python verify_closure_engine.py
python verify_pi_fwht.py
python verify_native_walsh.py
python verify_projective_walsh.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_three_subreads.py
```

See [VERIFICATION.md](VERIFICATION.md) for logs, environment notes and scope. Latest [three-subread log](three_subreads_verification_output.txt); [dynamic tetrad log](dynamic_tetrad_verification_output.txt); [tetrad-read log](tetrad_read_verification_output.txt); [matter-charge log](matter_charge_verification_output.txt) and [response data](matter_charge_rings.csv); historical [optical log](optical_ports_verification_output.txt), [scattering CSV](optical_scattering.csv) and [network CSV](optical_network_dynamics.csv) are included.

## 8. Explorers and supporting material

| Explorer | Function |
|---|---|
| [Flower lattice](hadamard_flower_explorer.html) | Rotate overlapping whole-field geometry |
| [Four-port packing](four_port_packing_explorer.html) | Compare FCC graph selectors |
| [Coupled origins](coupled_origins_explorer.html) | Two-field directional dynamics |
| [Sustained flywheel](sustained_explorer.html) | Exact eight-ring and collective-core trajectories |
| [Geometry explorer](explorer.html) | Hadamard/Walsh and core-current geometry |

Open HTML files locally in a browser. The [Visual index](VISUAL_INDEX.md) catalogs illustrations and regeneration commands. The [historical archive](archive/stages-I-VI/README.md) retains earlier derivations and draft Lean proofs.

Upstream: [GFD research repository](https://github.com/fielddynamics/research), [diamond tetrad lattice](https://github.com/fielddynamics/research/tree/main/research/diamond-tetrad-lattice), [Triforce synthesis](https://github.com/fielddynamics/research/blob/main/research/faces/enterprise_triforce_synthesis.md), [proof index](https://github.com/fielddynamics/research/tree/main/proofs). This package does not modify the upstream repository.

### Collective optical closure normalization

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_g_closure.py` ([log](g_closure_verification_output.txt)). 33 checks at that stage; 4,495 recorded assertions before the tetrad extension. The tetrad-read total was 4,777; the dynamic-tetrad total was 4,987.

## Electron closure and the static Hadamard response

[Static response theorem and 32 checks](closure-audit/electron-hadamard/) · The 36-coordinate cell gives a normalized four-port Hadamard transform times 1/4 for a steady central TetA drive. The squared response is 1/16 in unit hopping. The study tests whether this coefficient can enter the electron-mass relation and distinguishes the drive normalization from the normalized cell state.

## Electron closure settlement — preceding extension

![Joint closure energy and optical matching](figures/39_electron_closure.svg)

[Research note](ELECTRON_CLOSURE_SETTLEMENT.md): 87 new assertions; 5,074 recorded total. Uses the original electromagnetic, saturation and topology premises with independent a0; does not derive the physical saturation normalization, registered energy, or optical matching from the existing Hamiltonian. The rest energy is one registered record, not a sum of two independent energies.

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_electron_closure.py` ([log](electron_closure_verification_output.txt), [numerical cases](electron_closure_values.csv)).

## Inside the four-port closure engine — preceding extension

![Boundary registration and engine cycle](figures/40_closure_engine.svg)

[Research note](CLOSURE_ENGINE_INTERNALS.md): 104 new assertions, 5,178 recorded total. Boundary mass-energy conjugate and saturation capacity, exact solid-angle tile flux, signed radial mismatch feedback, and an explicit conservative exchange cycle in the unchanged 36-coordinate H. The cycle is dark to the filtered ports; its clock is not automatically the Compton clock.

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_closure_engine.py` ([log](closure_engine_verification_output.txt), [cycle CSV](closure_engine_cycle.csv)).

## Native Walsh read

![Native core Walsh reconstruction](figures/42_native_walsh_read.svg)

[Research note](NATIVE_WALSH_READ.md): 74 new checks; 5,378 cumulative recorded. Four coherent filtered port histories reconstruct eight core Walsh coefficients, not all 36 coordinates. Raw autonomous FWHT is excluded by inversion symmetry; controlled gates need additional physical controls. π remains a proposed addressing clock. Run `OPENBLAS_NUM_THREADS=1 python verify_native_walsh.py` ([log](native_walsh_verification_output.txt)).

## Projective Walsh–G bridge — preceding extension

![Projective Walsh and pi ledger](figures/43_projective_walsh.svg)

[Research note](PROJECTIVE_WALSH_G_BRIDGE.md): 39 recorded checks. The mathematical ordered-pair address space splits under an XOR cycle into zero plus 21 triple orbits. The FWHT preserves all 22 orbit-constant modes and mixes zero and projective mean. The projective 1/4/16 flag embedding is exact algebra, not a physical channel identification. Spatial rotation on ordered pairs has 24 invariant dimensions, whereas the recursive geometry has 22; see [recursive Triforce geometry](../recursive-triforce-geometry/). Run `python verify_projective_walsh.py` ([log](projective_walsh_verification_output.txt)).

## Recursive Triforce geometry and three nested sub-reads

![Recursive medial refinement](../recursive-triforce-geometry/recursive_triforce.svg)

![Faces, subfaces and subchannels](figures/44_three_subread_tree.svg)

[T/D] Four coupled face directions, each with two retained-center medial refinements, give 64 paired geometric addresses. The fixed Flower lattice admits maximum depth two; actual dynamics must establish the lattice and maximal-depth selection. The four-way tree has 21 internal readers, 63 contrasts and one mean. Physical rotation preserves prefix levels with invariant contrast ranks 1,4,16, not a derived sign grading or attenuation. The core Pauli coordinates are a separate mathematical observable, not a second physical closure ledger.

![Three-stage exact transform](figures/45_three_subread_factorization.svg)

![Native core to recursive closure](figures/48_native_recursive_read.svg)

[T/D] The Pauli cycle has an exact unitary implementation using controlled phases and real/imaginary cube bonds, but native inversion symmetry forbids that arbitrary gate under the unchanged Hamiltonian. The physical spatial C3 rotation yields 24 invariant operator coordinates rather than 22.

![Pauli versus spatial rotation](figures/46_pauli_cycle_obstruction.svg)

![Collective attenuation distinction](figures/47_three_subread_attenuation.svg)

[D/E] A common contrast splitter yields alpha^21 as the squared determinant on the invariant sector, not the ordinary transmission probability. Derive the physical read selection, signed middle grading, alpha coupling and 17/13 combination rule before identifying this with G. See [complete mathematical note](THREE_SUBREAD_CLOSURE.md) and [91 fresh checks](three_subreads_verification_output.txt).
