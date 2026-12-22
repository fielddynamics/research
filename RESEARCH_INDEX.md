# Gravity Field Dynamics

**A covariant theory of gravity whose interpolating function is derived from the tetrad**

Stephen Nelson · [Field Dynamics Research](https://fielddynamics.org) · [ORCID 0009-0008-6190-3269](https://orcid.org/0009-0008-6190-3269) · stephen@fielddynamics.org

[![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE) [![Proofs: 25, 1530 checks pass](https://img.shields.io/badge/proofs-25%20%C2%B7%201530%20checks%20pass-brightgreen.svg)](proofs/README.md) [![Lean: 17 machine-checked](https://img.shields.io/badge/Lean%204-17%20machine--checked-purple.svg)](proofs/README.md) [![Status: preprints, not yet peer reviewed](https://img.shields.io/badge/status-preprints%2C%20not%20peer%20reviewed-orange.svg)](#status-and-known-limitations)

Gravity Field Dynamics (GFD) reads the missing mass of galaxies as the second root of the tetrad equation. The equation that builds spacetime's geometry from Einstein's tetrad is quadratic, so it has two roots, mirror images of each other that interlock as a stellated octahedron: TetA, the root general relativity keeps, and TetB, the root it sets aside. GFD keeps both, and the gravitational field is shared between them as a tug of war. TetA pulls with the local acceleration $g$, TetB pulls with the fixed acceleration $a_0$, and TetA's share is

$$\mu = \frac{g}{g + a_0} = \frac{x}{x + 1}, \qquad x = \frac{g}{a_0}.$$

This is MOND's "simple" interpolating function, but here it is not chosen: the exchange symmetry of the two chambers reduces the possible laws to a single family, and flat rotation curves, equivalently the fact that both chambers pull with accelerations, select this one. On the SPARC radial acceleration relation (3284 points, 164 galaxies) it gives a scatter of 0.181 dex, the same as the best one-parameter empirical fit, with nothing adjusted per galaxy, and stacked across galaxies it stays flat where MOND's standard function and the nuclear bound law do not.

**Framework status.** An open research framework. The core geometry and the constitutive law are machine-checked in Lean 4; the observational tests use public data (SPARC) with one-command reproduction scripts. The papers are preprints and have not yet been peer reviewed.

### Start here

| If you want | Start with | Then |
|---|---|---|
| The ideas, in plain language | [**The Missing Mass**](THE_MISSING_MASS.md), a magazine-style article | [**Closure of Closures**](CLOSURE_OF_CLOSURES.md), how gravity keeps its books locally, then the [documentation](docs/README.md) |
| The mathematics | [the constitutive law as a tug of war](proofs/constitutive-law-tug-of-war/) | [exchange symmetry](proofs/constitutive-law-exchange-symmetry/), [Einstein's equation as the TetA partition](EINSTEIN_TETA_PARTITION.md), [TetB is the subspace](TETB_THE_SUBSPACE.md) |
| The data | [Results on SPARC](#results-on-sparc), below | [the radial acceleration relation letter](papers/letter-radial-acceleration-relation-sparc/) and `sparc_rar.py` |
| The formal core | [the proofs index](proofs/README.md), with its Lean audits | [`GFD_COLES_NOTES.md`](GFD_COLES_NOTES.md), every paper condensed |
| A machine-readable summary | [`llms.txt`](llms.txt) | |

---

## December 2026 research updates

- [Quantum Compute projective BCH study](<research/quantum compute/projective-bch/>)
- [The value at 001 · Teleparallel torsion as the field, and TetB’s share of it](research/value-at-001/)
- [A circular field read through four ports · The envelope, the chamber and the port ratio as an exact model](research/four-port-field-model/)
- [Four-port closure and Triforce coupling · Quadrature, Singer contrasts, reflected tips and the solar shell](research/four-port-triforce-closure/)
- [Spherical AQUAL boundary response](research/aqual/spherical-boundary-response/)
- [AQUAL angular geometry and mode mixing](proofs/aqual-angular-geometry/)
- [Orbital refinement and affine-connection slots](proofs/orbital-connection-refinement/)
- [Unified-action algebraic bridge audit](research/unified-closure-action/algebraic-bridges/)
- [Flywheel, resonance and settlement studies](research/hadamard-null-cone-vortex-flywheel/closure-audit/)
- [Isobar error floors for nuclear binding](proofs/isobar-error-floor/)
- [Isobar contrast bounds and the Stage VII charge response](research/isobar-contrast/)
- [Nuclear Shell Closure Lab · Ninety-one numbered tests of binding, shell gaps and electronic configurations](research/nuclear/shell-closure-lab/)
- [Field closure and BBP synthesis · Oxygen thresholds, π coverage and octahedral currents](research/nuclear/shell-closure-lab/CLOSURE_AND_BBP.md)
- [BBP near poles, six equal weights and body-diagonal current](research/nuclear/shell-closure-lab/test-54-bbp-core/) · [Diagram](research/nuclear/shell-closure-lab/test-54-bbp-core/bbp-core.pdf)
- [Closure energy, face reversal and quadrature instability](research/nuclear/shell-closure-lab/test-58-quadrature-stability/) · [Summary PDF](research/nuclear/shell-closure-lab/test-57-face-intensity/settlement.pdf)
- [Boundary feedback and hidden drift](research/nuclear/shell-closure-lab/test-62-intensity-lock/) · [Return window](research/nuclear/shell-closure-lab/test-60-return-window/) · [Nonlinear beat](research/nuclear/shell-closure-lab/test-61-phase-drift/return-drift.pdf)
- [100,000 verified octal π periods and matched random control](research/nuclear/shell-closure-lab/test-53-pi-100k/) · [Report](research/nuclear/shell-closure-lab/test-53-pi-100k/pi-100k.pdf)
- [Closure resets · Three-branch balance and address memory](research/nuclear/shell-closure-lab/test-51-address-memory/) · [Diagram](research/nuclear/shell-closure-lab/test-51-address-memory/resets.pdf)
- [Three I Ching closure curves · Step timing and energy](research/nuclear/shell-closure-lab/test-48-mode-routing/) · [Diagram](research/nuclear/shell-closure-lab/test-48-mode-routing/closure-curves.pdf)
- [Oxygen-16 and four helium nuclei · Screening and hexagram modes](research/nuclear/shell-closure-lab/test-46-quartet-modes/) · [Diagram](research/nuclear/shell-closure-lab/test-46-quartet-modes/oxygen-modes.pdf)
- [Four tetrahedral neighbors · Phase and polarization constraints](research/nuclear/shell-closure-lab/test-43-polarization/) · [Diagram](research/nuclear/shell-closure-lab/test-43-polarization/four-neighbors.pdf)
- [Facing ports, parity transfer and the release theorem](research/nuclear/shell-closure-lab/test-39-released-field/) · [Resonant step diagram](research/nuclear/shell-closure-lab/test-40-resonant-step/transfer.pdf)
- [Midpoint step · Origin-only bound and energy comparison](research/nuclear/shell-closure-lab/test-37-odd-occupancy/midpoint.pdf) · [Proof](research/nuclear/shell-closure-lab/test-35-native-midpoint/)
- [Four successive helium-sized gains · Oxygen, germanium and zinc](research/nuclear/shell-closure-lab/test-34-four-gains/)
- [The 1, 3, 3, 1 diagonal · Two tetrahedra and the third mass difference](research/nuclear/shell-closure-lab/test-33-diagonal-parity/)
- [Oxygen and zinc · Neighboring binding increments](research/nuclear/shell-closure-lab/test-30-origin-neighbors/) · [Two-input equilibrium bound](research/nuclear/shell-closure-lab/test-31-two-input-screen/) · [Four-nucleon steps and polynomial limits](research/nuclear/shell-closure-lab/test-32-alpha-steps/)
- [Recursive packing · Oxygen, zinc and the 64-cell control](research/nuclear/shell-closure-lab/test-29-recursive-packing/)
- [TetB chamber · Tests 26–28 on MeV thresholds and quartet rearrangement](research/nuclear/shell-closure-lab/shell-lab-26-28.pdf) · [Equilibrium inequality](research/nuclear/shell-closure-lab/test-28-equilibrium-bound/)
- [TetB chamber · Tests 21–25 on recursive packing and the limits of uniform mixing](research/nuclear/shell-closure-lab/shell-lab-21-25.pdf)
- [TetB chamber · Interior contacts and history-independent recursive packing](research/nuclear/shell-closure-lab/test-20-tetb-chamber/)
- [Shell distance · Transfer to three odd-inventory groups and the limits of mass recovery](research/nuclear/shell-closure-lab/test-19-parity-transfer/)
- [Rotational filling · Why most six-mass comparisons cancel in the prefix model](research/nuclear/shell-closure-lab/test-17-element-transfer/)
- [Six-mass comparisons · A complete basis of 403 contrasts on 663 even-even nuclei](research/nuclear/shell-closure-lab/test-13-mixed-asymmetry/)
- [Shell closure · Tests 11–15 in one page](research/nuclear/shell-closure-lab/shell-lab-11-15.pdf)
- [Tin-132 · Tetrahedral rotations and the individual mass differences](research/nuclear/shell-closure-lab/test-09-tetrahedral-phase/)
- [Tin-132 · Directional shell response and the bound on exchanged inputs](research/nuclear/shell-closure-lab/test-08-exchange-bound/)
- [Tin-132 · Why a monotone occupancy response misses one side of closure](research/nuclear/shell-closure-lab/test-06-tin-asymmetry/)
- [Loop increments, the coupling polynomial and filtered resonance weights](research/isobar-contrast/DELTA_POLYNOMIAL.md)
- [Recursive quartet networks and the 21 invariant loop modes](research/isobar-contrast/RECURSIVE_QUARTETS.md)
- [Recursive shell counts and the four-cell resonance test](research/isobar-contrast/PACKING_RESONANCE.md)
- [Six direct interactions and the carbon–oxygen face count](research/isobar-contrast/TETRAHEDRAL_DRIVE.md)
- [Four vortex impedances, phase reversal and the oxygen binding limit](research/isobar-contrast/VORTEX_IMPEDANCE.md)
- [Four local settlements, a shared receiver and the carbon–oxygen binding test](research/isobar-contrast/RETAINED_SETTLEMENT.md)
- [Sierpiński shell counts and proton-pair additions after tin and lead](research/isobar-contrast/WALK_TRANSFER.md)
- [Odd-proton gaps and bounds on the four-child response](research/isobar-contrast/PAIR_RESPONSE.md)
- [Exact Stage VII frequency matching and the half-period charge test](research/isobar-contrast/PARITY_RESPONSE.md)
- [Proof and research dependency graph](proofs/DAG.md)
- [Bridges from the proofs to known physics](research/bridges/)
- [Closure chemistry · An exploratory plan and seven check suites on occupation laws, the four-point read as hybridisation, electron screening as a race of two clocks, the bond, the six-ring, the signed read, the flywheel read as a p shell, and a forward test of the electron-configuration rule](research/closure-chemistry/)

## What is GFD?

<img src="docs/01-foundations/assets/stellated_octahedron.png" alt="The stellated octahedron: two interlocking tetrahedra, TetA and TetB, around a central octahedron" width="420" align="right">

**The geometric claim.** General relativity describes gravity with a tetrad, four arrows at every point of spacetime, and builds the metric by multiplying the tetrad by itself, $g_{\mu\nu} = \eta_{ab}\,e^a{}_\mu e^b{}_\nu$. The relation is quadratic, so it has two roots, $e$ and its mirror image $Pe$. Drawn in space, the four arrows are forced into a regular tetrahedron, and the two roots form two interlocking tetrahedra, TetA and TetB, the stellated octahedron inside a cube, meeting at its centre, the Field Origin. General relativity keeps one root by adding an orientation condition that the equations do not supply; the metric cannot even tell the two apart. GFD keeps both.

**The constitutive law.** The field is shared between the chambers. TetA carries the fraction $\mu$, the familiar Newtonian part, and TetB carries $1 - \mu$, the part that has been read as dark matter. The share is the tug of war above, $\mu = g/(g + a_0)$, and it sits inside a covariant action whose other consequences, the torsion sector, Tully–Fisher evolution with redshift and the constants, can be tested separately. The law acts only on a field that has a drain, as a galaxy's does. A star system's field has none, so inside it gravity is exactly Einstein's, with the bare $G$, and the galaxy reaches it only through its tide ([net-field rule](proofs/net-field-rule/)).

**What is measured and what is derived.** $a_0 \approx 1.2\times10^{-10}$ m/s² is the one measured scale; it is fixed once and never fitted galaxy by galaxy. The two roots, the stellated octahedron, the selection of $x/(x+1)$ among MOND's functions, the closed-form action, the 40/24 split of the connection and the decoding of mass from rotation curves are derived, and each derivation states its premises.

<br clear="right">

### Core equations

| Equation | What it says |
|---|---|
| $\mu(x) = \dfrac{x}{x+1}$ | TetA's share of the field: the tug of war of $g$ against $a_0$ |
| $g = \mu\,g + \mu\,a_0$ | Each chamber carries its share of its own strength; TetB's pull $\mu a_0$ never exceeds $a_0$ |
| $\dfrac{M_{\rm dec}}{M_{\rm phot}} = \dfrac{g + w}{g + a_0}$ | Mass decoded from a rotation curve reads TetB's measured strength $w$ against $a_0$: quiet, drive or brake |
| $v^4 = GMa_0$ | In the outskirts of a galaxy, rotation curves are flat (the baryonic Tully–Fisher relation) |

### Core claims at a glance

| Claim | Status |
|---|---|
| The tetrad equation has exactly two roots, mirror images that form the stellated octahedron | Theorem + Lean ([forced frame](proofs/forced-tetrahedral-frame/), [two regions](proofs/tetrad-scheme-two-bounded-regions/)) |
| Exchange symmetry and flat rotation curves select $\mu = x/(x+1)$, and every premise is necessary | Theorem + Lean ([tug of war](proofs/constitutive-law-tug-of-war/), [exchange symmetry](proofs/constitutive-law-exchange-symmetry/)) |
| The action has a closed form, with prefactors 16, 8, 4 from the geometry | Theorem + Lean ([energy functional](proofs/aqual-energy-functional/)) |
| Decoded mass measures TetB's pull against $a_0$ (quiet, drive, brake) | Theorem + Lean ([tug of war](proofs/constitutive-law-tug-of-war/)) |
| $\mu$ acts only on a field with a drain: inside a star system gravity is exactly Newton and GR with the bare $G$, and bound wide binaries are Newtonian to within $(s/r_J)^3$ | Theorem + Lean; tested on Cassini and globular clusters ([net-field rule](proofs/net-field-rule/)) |
| The radial acceleration relation on SPARC, with nothing fitted per galaxy | Derived; tested ([below](#results-on-sparc)) |
| $G$ and $m_e$ from the coupling polynomial's integers; $\alpha$ and $H_0$ as structural readings | $G$, $m_e$ derived; $\alpha$, $H_0$ exploratory ([details](#all-results-and-their-status)) |

Every claim with its evidence is in [All results and their status](#all-results-and-their-status).

---

## Results on SPARC

![The radial acceleration relation for 164 SPARC galaxies, with the GFD prediction and the McGaugh et al. (2016) empirical fit, and residual histograms for both](papers/letter-radial-acceleration-relation-sparc/sparc_rar.png)

***Figure.** Left: observed against baryonic gravitational acceleration for 3284 rotation-curve points in 164 SPARC galaxies (quality Q ≤ 2). Dashed: the Newtonian expectation. Solid red: the GFD covariant action in its weak-field, static, spherical limit, g<sub>obs</sub> = ½[g<sub>bar</sub> + √(g<sub>bar</sub>² + 4a₀g<sub>bar</sub>)]. Dotted orange, almost indistinguishable: the one-parameter empirical fit of McGaugh, Lelli & Schombert (2016). Right: residuals. GFD: mean −0.027 dex, σ = 0.181 dex. Empirical fit: mean −0.022 dex, σ = 0.182 dex. From [The Radial Acceleration Relation from a Zero-Parameter Covariant Action](papers/letter-radial-acceleration-relation-sparc/).*

**Inputs.** The SPARC baryonic rotation-curve components at the survey's standard stellar mass-to-light ratios (Υ<sub>disk</sub> = 0.5, Υ<sub>bulge</sub> = 0.7 at 3.6 μm), and a₀. Nothing is adjusted per galaxy: no halo profiles, no concentrations, no fitted interpolating function.

**Stacked across galaxies.** Binned by the visible acceleration, the median residual of each law (dex) shows which law the galaxies follow on average. GFD's stays flat; MOND's standard function prints a hump near $a_0$, and the bound law of nuclei a steady offset ([`GFD_COLES_NOTES.md`](GFD_COLES_NOTES.md) §4.8).

| log₁₀(g<sub>bar</sub>/a₀) | −1.7 | −1.3 | −0.9 | −0.6 | −0.2 | +0.2 | +0.6 | +0.9 |
|---|---|---|---|---|---|---|---|---|
| GFD, x/(x+1) | −0.05 | −0.03 | −0.01 | +0.01 | −0.01 | −0.01 | −0.02 | −0.03 |
| MOND standard, x/√(1+x²) | −0.02 | +0.01 | +0.05 | +0.09 | +0.09 | +0.10 | +0.05 | +0.02 |
| Bound law, x(1−μ)² = μ | −0.07 | −0.07 | −0.06 | −0.06 | −0.09 | −0.10 | −0.12 | −0.11 |

**Reproduce the figure in one command** (offline, from the bundled data table):

```bash
cd papers/letter-radial-acceleration-relation-sparc
python sparc_rar.py --from-csv supplementary/sparc_rar.csv
```

---

## All results and their status

Each claim is graded by what supports it. **Theorem**: proved, with a script that checks every step; **+ Lean** marks a proof whose theorems are also machine-checked in Lean 4 (see the proof's `LEAN_AUDIT.md` for exactly what is proved and what is cited). **Derived**: follows from the framework's stated assumptions, with validation code. **Exploratory**: a numerical correspondence or extension that is not yet a derivation.

| Claim | Status | How to check |
|---|---|---|
| The radial acceleration relation follows from the covariant action, with no parameter fitted to galaxies | Derived; tested on SPARC | [`sparc_rar.py`](papers/letter-radial-acceleration-relation-sparc/sparc_rar.py) |
| Under common norm, closure and S₄ symmetry, the regular tetrahedron, and hence the stellated octahedron, is the unique spatial realisation of the tetrad | Theorem | [forced tetrahedral frame](proofs/forced-tetrahedral-frame/) (36 checks + Lean); [`verify_gram_theorems.py`](papers/gram-matrix-of-tetrad-equation/verify_gram_theorems.py) (32 checks); [Gram matrix of the tetrad equation](proofs/gram-matrix-tetrad-equation/) (76 checks + Lean) |
| The spatial sector of a single tetrad bounds exactly two parity-related regions | Theorem | [half-space regions](proofs/half-space-two-bounded-regions/) (29 checks + Lean); [two bounded regions](proofs/tetrad-scheme-two-bounded-regions/) (39 checks + Lean) |
| μ(x) = x/(x + 1) is the unique law with exchange symmetry between those regions | Theorem, within the stated class of maps | [exchange symmetry](proofs/constitutive-law-exchange-symmetry/) (34 checks + Lean) |
| The kinetic functional has the closed form F(y) = y − 2√y + 2 ln(1 + √y), so the action can be written explicitly | Theorem | [AQUAL energy functional](proofs/aqual-energy-functional/) (24 checks + Lean) |
| In bimetric MOND (BIMOND) the second metric must enter with the opposite sign for the Newtonian potential to stay Newtonian, and μ then fixes Milgrom's free interaction function in closed form, the Legendre dual of F | Theorem (nonrelativistic limit); the sign from the second tetrad root rests on a stated premise | [bimetric two-potential energy](proofs/bimetric-two-potential-energy/) (39 checks + Lean); [`research/bimond-gfd/`](research/bimond-gfd/) |
| Transport round the eight null directions closes on vectors and gives −1 on spinors when read root-blind. Keeping TetB, it never closes, with exact angles that differ between the two directions of travel (a chirality), and relabelling the chambers equals reversing the direction | Theorem (discrete transport); the TetB step as a transpose is the Gram index grid's reading | [chiral holonomy](proofs/chiral-holonomy-closed-frame/) (32 checks) |
| The torsion sector carries the regular representation of S₄; the torsion-free condition keeps 40 and discards 24 of the 64 connection components, a split generated by the coupling polynomial | Theorem (counting); the identification of the 24 with TetB is the claim of Letter 3 | [torsion representation](proofs/torsion-regular-representation/) (36 checks); [Letter 3 validation](papers/letter-3-field-closure-of-tetrad-frame/Supplementary/run_all_validations.py) (52 claims) |
| The BBP formula for π lies on the coupling polynomial's cyclotomic ladder: its denominator is the Field Origin column (Φ₂, Φ₄, Φ₈; 5, 17, 257 at K = 4), every formula for π of its type drops the coupling row's Φ₄ (the prime 3), and π is read from Φ₈, the Field Origin one level up; read at BBP's point the rungs carry the Fermat numbers 3, 5, 17, 257, the Field Origin column, and climbing to periods 16–64 adds no formula for π; BBP follows from the octahedral lattice: its π poles are the core octahedron's neighbouring octahedra, π is the 45° they subtend, and one doubling plus closure gives BBP | Theorem (algebra); the type of formula is an input, and the GFD reading of the ladder is interpretive | [BBP and the coupling polynomial](proofs/bbp-coupling-polynomial-ladder/) (61 checks; blind lattice test, 9) |
| G's graded operator, drawn as Sierpiński blocks, is a null rotation at TetA: G reads only its diagonal (1 + 4 + 16 = 21), the blocks are the Sierpiński factors of the Walsh–Hadamard read (a rotation by π), and K = 4 is the null rotation's character, so f(K, s) = 1 + sχ + χ²; the chains split 16 = (5+3+1+1) + (3+3), a metric and a 2-form; the tetrad frame is the same 4-block read, and its legs are a Newman–Penrose null tetrad; TetB composes the null rotation with the total inversion, not spatial parity | Theorem (algebra); identifies the operator, does not derive G or K | [G's Sierpiński blocks are a null rotation](proofs/g-null-rotation/) (41 checks) |
| The SST (four-term covariant action), read with Φ the metric's Newtonian potential, gives in the quasi-static weak field ∇·[μ∇Φ] = 4πGρ, the exact spherical field equation g_s = g_t²/(a₀+g_t) with its solver and decoder, v⁴ = GMa₀, and γ = 1 (Ψ = Φ from the curvature term) with lensing mass = dynamical mass | Theorem (algebra) at leading order, with the framework's reading stated exactly (Lemma 1); metric equations beyond leading order open | [The SST covariant completion in its quasi-static limit](proofs/sst-quasi-static-limit/) (26 checks) |
| The SST's y is covariant: y = c⁴a·a/a₀² with a the acceleration of the tetrad's time leg, so y ≥ 0; c²a_i = ∂_iΦ exactly in a static metric (Φ is the lapse); the SST with the added function H = F − y (Proof 13 revision 2) has the field equations of Blanchet–Marsat's preferred-foliation theory with f = a₀²(F − y), giving μ = x/(x+1) exactly, γ = 1, and a GR cosmological background. f does not tend to a constant at large a, so on each mass's own time leg the action leaves a TetB tail → a₀ (excluded in the solar system); the net-field rule is stated covariantly | Theorem (algebra); the net-field mechanism and the preferred frame are now worked out in the mountain-scale and khronon proofs | [The SST covariant completion: y from the time leg](proofs/sst-covariant-time-leg/) (16 checks) |
| The Hassan–Rosen lock as geometry largely holds: its g ↔ f symmetry is exact iff β is palindromic, its odd terms vanish by total inversion (not spatial parity), and its partition carries μ(Ω) = Ω/(1+Ω) in its own odds, inverted by the metric exchange; the stellated octahedron S = P is the pole Ω = −1, which is why V(P) = 0. But μ(x) also needs Ω = x = g/a₀, which the derivative-free potential cannot supply (its weak-field odds stay at 1): the standard reduction gives a density law M/r³ on every branch for any β, and the theory is root-blind | Theorem (algebra) | [The locked bimetric potential and the constitutive law](proofs/bimetric-lock-constitutive-law/) (64 checks) |
| Phase winding and signed bond currents on the 15-site cube and 33-site tile graphs. A cycle at one tip measures exchange between three tiles. The graph leaves the field between sites open. | Discrete circulation | [Proof 16 · Phase Winding and Bond Currents on the Stellated Octahedron](proofs/vortices-of-the-stellated-octahedron/) (81 checks + Lean) |
| With TetA and TetB kept distinct, the cube's corners hold the Walsh standing waves exactly when they are alike, and in rotated pairs (1 ↔ xyz, x ↔ yz, …) when they differ, mode by mode in the whole cube; the cube's vortices are made of the six T₂ (vector and bivector) modes; among linear symmetric readouts of the corner states one root reads half of the Walsh spectrum, the time and space modes of TetA's 3+1, and field closure (both roots) reads all of it; in the linear reading μ = x/(1+x) makes the bonding A₁ mode ∝ (g_t, a₀), with TetA part the partition g_s = μ g_t | Theorem, for symmetric couplings and linear symmetric readouts; that the field reads this way is not claimed | [Walsh eigenmodes of the cube](proofs/walsh-eigenmodes-of-the-cube/) (47 checks + Lean) |
| μ(x) = x/(x + 1) is TetA's share of a tug of war in which TetA pulls with g and TetB with a₀: on the cube a symmetric state is two numbers, the exchange turns a screening law into a power of x, and flat rotation curves (equivalently, strengths that are accelerations) fix the power at 1; the decoded mass reads TetB's strength against a₀, so quiet, drive and brake are TetB pulling at, above or below a₀ | Theorem, within the stated premises | [tug of war](proofs/constitutive-law-tug-of-war/) (42 checks + Lean) |
| The SST's preferred frame (the khronon) carries the TetB share; the law is stable at every acceleration (only x/(x+1) in its family, with a bounded tail). Inside a solar system the galaxy's field is a flat slope and the Sun a drainless dimple, so the preferred-frame sector is empty, α₁ = α₂ = 0 | Theorem + Lean, using Flanagan's slow-motion limit | [SST khronon](proofs/sst-khronon-preferred-frame/) (32 checks + Lean) |
| The net-field rule follows from the action: each bound system (a field object) sweeps its own mass onto its own closure sphere, its Jacobi sphere; spheres overlap freely, and neighbours read each other. The law reads the field minus each system's own interior field; the split is exact: the mountain obeys the plain law on the swept density, and each system's own field is Newton with the bare G, the same for every law. A field object meets the NET Field through four leading channels, one temporal and three spatial (the four ports). Registration (Paper I's B*_Σ) plus least-energy settlement implies the sweep. Nested envelopes telescope with one Poisson constant (Paper VII §IX), and an envelope's four faces read the ports, exactly for the dual tetrad. No tail in 1D or 3D; every object closes locally (a pointer above its own level); the action does not choose where the edge sits. No anomalous solar-system quadrupole: the Sun's swept shell is a homoeoid in the mountain's anisotropic response, so Q₂ ≲ 10⁻³⁰ s⁻², a thousand times under the 2026 Cassini bound; the closure surface carries the TetB share as a kink, the potential continuous | Theorem + Lean; 3D solutions | [Mountain scale](proofs/sst-mountain-scale/) (36 checks + Lean) |
| Where closure sits: the level of the combined field (own field + host tide + turning) through its two stagnation points at the Jacobi radius. The Coriolis force does no work, so it is also the surface that matter below the critical Jacobi energy can never leave; above it, matter snaps to a neighbouring cell only through the two stagnation points. One surface, as a vortex's separatrix bounds its closed streamlines; without the host's tide there is no boundary, so the surroundings anchor the cell. Not a sphere. Holds the outer Oort cloud (a < r_J/3 ≈ 10⁵ AU), not α Cen; predicts a wide-binary speed edge √(2 − 3s/r_J) set before any velocity is inspected | Theorem + Lean | [Closure surface](proofs/closure-surface/) (16 checks + Lean) |
| With one shared vacancy across the four faces and degree-one settlement, the settled response is unique, q = z/(1+‖z‖), and a vacancy-weighted work potential gives AQUAL exactly; independent face-local nonlinear responses cannot keep closure | Conditional theorem | [collective tetrad settlement](proofs/collective-tetrad-settlement/) (90 checks) |
| One turn average loses two directions. Four oriented averages reconstruct the drive. A field of local readings admits a scalar potential exactly when all closed-loop integrals vanish. | Conditional theorem | [Proof 42 · Directional registration](proofs/proof-42-from-the-hadamard-record-to-the-collective-drive/) (29 checks) |
| Shared vacancy and unit work give a strictly convex energy. Fixed Dirichlet data admit a unique weak solution on a bounded Lipschitz domain under the stated source assumptions. A uniform ball exhibits the central cusp. | Conditional theorem | [Proof 43 · Field stiffness](proofs/proof-43-vacancy-energy-field-stiffness-and-the-deep-field-limit/) (34 checks) |
| The same bound occupancy admits distinct fluxes. A prescribed flux selects the correction variable at fixed bare energy. The vacancy update converges globally at every finite nonnegative drive. | Conditional theorem | [Proof 44 · Vacancy laws](proofs/proof-44-open-and-bound-vacancy-laws/) (52 checks) |
| Sixteen solid-angle means determine the spherical harmonics through degree three. Pooling the lateral readings of each face reduces the cumulative rank to eight. | Reconstruction theorem | [Proof 45 · Angular reconstruction](proofs/proof-45-angular-information-in-the-triforce-subdivision/) (31 checks + Lean) |
| Matching the planar output differences and conserving the angular mean uniquely determine a reciprocal transfer. Its two circulating gains are 2/9. | Unique under two requirements | [Proof 46 · Angular conservation](proofs/proof-46-conservation-across-the-hexagonal-port/) (29 checks + Lean) |
| At a common drive the reciprocal update equalizes both vacancy patterns. The remaining contrast term vanishes and the serial share becomes the squared vacancy. The update is a hypothesis. | Conditional equilibrium theorem | [Proof 47 · Two-chamber equilibrium](proofs/proof-47-dual-chamber-equilibrium-and-the-squared-vacancy-law/) (46 checks + Lean) |
| On a bounded partition, compatible traces give the same static AQUAL minimum in either order. The weak fluxes balance and a constant boundary shift counts each source once. | Static variational theorem | [Proof 48 · Static registration](proofs/proof-48-recursive-field-closure-and-conservation-of-the-source/) (29 checks + Lean) |
| Affine interpolation locates the eye. Eight strict face vortices force alternating equator signs on six sites. The addendum treats the 31-site hybrid and the full 77-site carrier. | Affine reconstruction and carrier study | [Proof 49 · Hadamard quadratures, face vortices and the shared-edge obstruction](proofs/proof-49-hadamard-quadratures-and-face-vortices/) (25 checks + Lean) |
| Equal common-input gain on tile segments and directed unit winding on the full carrier select 4:1:1 in strengths. The same geometry also admits 9:3:1 without calibration. | Conditional selection theorem | [Proof 50 · When does the Triforce select 4:1:1?](proofs/proof-50-triforce-coupling-ratio/) (11 checks + Lean) |
| μ acts only on a field that has a drain (a galaxy's); a star system, binary or cluster is TetA, Newton and GR with the bare G, every body's TetB enclosed in its GM. Applying μ to each star is forced to fail for every exchange-symmetric law (Cassini); the solar system is a rubber-sheet split (an identity, with the rule deciding which term carries μ) in which the galaxy acts only through its tide (~10⁻¹⁸ m/s² at Saturn); globular clusters require the bare G (>8σ), and with the coarse-graining scale at the Jacobi radius bound wide binaries are Newtonian to within (s/r_J)³ | Theorem, within the stated premises; tested | [net-field rule](proofs/net-field-rule/) (122 checks + Lean) |
| General relativity is the TetA partition, μ = 1; releasing μ opens the gap conventionally attributed to dark matter | Derived (Letter 3) | [`EINSTEIN_TETA_PARTITION.md`](EINSTEIN_TETA_PARTITION.md); [`FIELD_CLOSURE_OF_THE_TETRAD_FRAME.md`](FIELD_CLOSURE_OF_THE_TETRAD_FRAME.md) |
| Tully–Fisher velocities rise with redshift as [H(z)/H₀]^0.17 | Derived; compared with nine IFU measurements to z = 3 | [Paper X](papers/10-two-scale-kinematics-tully-fisher-h0/); [`tully-fisher-velocity-evolution/`](papers/tully-fisher-velocity-evolution/) (64 claims) |
| G and mₑ follow from the integers {13, 17, 21} of the coupling polynomial, given stated premises; α and H₀ are structural readings | G, mₑ derived; α, H₀ exploratory | [`docs/03-fundamental-constants/`](docs/03-fundamental-constants/); [Paper VI validation](papers/06-gravitational-constant-from-topology/validation/run_all_validations.py); [look-elsewhere test](research/g_from_topology/) |
| Nuclear magic numbers and binding energies from the bound form of the constitutive law | Exploratory | [Paper XI](papers/11-nuclear-shells-tetrahedral-packing/); [Paper XIII](papers/13-nuclear-binding-bidirectional-sst/) |
| A mass-number-only binding law has sharp within-isobar error floors for total binding and two-neutron gaps | Theorem with AME2020 evaluation | [Proof 28](proofs/isobar-error-floor/) |
| Spherical AQUAL and central-field orbitals share the angular eigenspaces. Pure dipole boundary data generate a second-order quadrupole in the drained law. | Theorem | [Proof 29](proofs/aqual-angular-geometry/) |
| Equal-weight orbital refinement assigns one quarter of the balanced-mode norm to nonincident torsion slots. The Euclidean trace and axial cancellations hold across the proper-rotation-equivariant parent-local family. | Theorem | [Proof 30](proofs/orbital-connection-refinement/) |
| An explicit 15-site Hamiltonian realizes a signed Hadamard read in each chamber. With recursive wiring it reverses the four invariant middle channels. | Theorem | [Proof 31](proofs/hadamard-vortex-return/) |
| Shell reflection limits a common binding forecast even with all three invariant prefix grades. The six-target AME2020 application gives a sharp error bound. | Conditional theorem | [Proof 32](proofs/shell-reflection-obstruction/) |

**The argument in four lines** (the machine-readable chain is in [`llms.txt`](llms.txt); a condensed digest of every paper with its algebra is in [`GFD_COLES_NOTES.md`](GFD_COLES_NOTES.md)):

```text
Uniqueness:        2(D + 1) = 2^D        ⇒  D = 3, K = 4
Polynomial:        f(K, s) = 1 + sK + K²  →  {21, 17, 13}  (TetA, Field Origin, TetB)
Constitutive law:  μ(x) = x/(x + 1)          selected by exchange symmetry and flat rotation curves, not fitted
Action prefactors: 16 = K², 8 = 2^D, 4 = K
```

---

## Relation to prior work

GFD builds directly on existing work, and the galactic result should be read against it.

- **MOND** (Milgrom 1983, *ApJ* 270, 365) introduced the acceleration scale a₀ and an interpolating function chosen to fit rotation curves. GFD keeps a₀ and the simple function, and replaces the choice with a derivation.
- **AQUAL** (Bekenstein & Milgrom 1984, *ApJ* 286, 7) wrote MOND as a field theory with a kinetic function F. GFD's scalar sector is AQUAL with the simple μ; the [closed form of F](proofs/aqual-energy-functional/) makes it explicit.
- **The simple interpolating function** was found to fit Milky Way and galaxy data well by Famaey & Binney (2005, *MNRAS* 363, 603). GFD's agreement on the radial acceleration relation is therefore expected; the derivation, not the fit, is the contribution.
- **The radial acceleration relation** and **SPARC**: McGaugh, Lelli & Schombert (2016, *PRL* 117, 201101); Lelli, McGaugh & Schombert (2016, *AJ* 152, 157). A review of the field is Famaey & McGaugh (2012, *Living Rev. Relativ.* 15, 10).
- **Ghost-free bimetric gravity** (Hassan & Rosen 2012, *JHEP* 02, 126). Papers VIII and XII fix its five interaction coefficients to {1, 0, 16, 0, 1} from the same polynomial.
- **Torsion and the tetrad connection.** Letters 2 and 3 work in the tetrad formalism of general relativity and its torsionful extensions, and locate the second tetrahedron in the 24 torsion components that the torsion-free condition removes.

---

## Status and known limitations

The work is independent and has not yet been peer reviewed. The papers are preprints on Zenodo. The open problems below are stated so that readers can test the framework where it is weakest.

- **The radial acceleration relation alone cannot separate GFD from MOND's simple function.** They are the same curve. It does separate that function from MOND's standard function and from the bound law ([Results on SPARC](#results-on-sparc)), but distinguishing GFD from simple-function MOND has to come from the parts of the action MOND lacks: the redshift evolution of Tully–Fisher, the torsion sector and the constants. Because a₀ was calibrated on SPARC, only the shape of the stacked residuals counts as evidence, not their level.
- **a₀ is empirical in the galactic test.** Its link to the Hubble rate is one relation, a₀ = (cH/2π)√(4/π), where H is the measured rate. The plain a₀ = cH/2π applies to the flat-space rate H_flat = H√(4/π) (78.9 km/s/Mpc), so the two are different frames of one relation, not rival relations. The frame factor √(4/π) = 1.128 rests on a dimensional argument (Paper IV) and still needs a derivation.
- **H₀ is quoted at three values from one formula,** H = 2πa₀/(c√(4/π)), evaluated with different inputs. 69.92 km/s/Mpc uses the empirical a₀ = 1.220 × 10⁻¹⁰ m/s². 70.21 uses a₀ = 16 G mₑ/rₑ² = 1.225 × 10⁻¹⁰. 70.29 is 70.21 with the one-loop factor (1 + α/2π) carried through G. Some letters mix these inputs in one place. The ±6% band contains both the Planck and SH0ES values, so it does not yet discriminate between them.
- **The bimetric bridge does not hold in the standard form.** It has now been computed ([proof](proofs/bimetric-lock-constitutive-law/), 64 checks; [derivation](research/bimetric-projection/), 23 checks). The lock does carry the form of μ: its exchange symmetry inverts the odds Ω between the TetA and TetB parts of the potential, so the TetB share is exactly Ω/(1+Ω), and the stellated octahedron sits at the pole Ω = −1. But μ(x) also needs the odds to equal the acceleration, Ω = x = g/a₀. Hassan–Rosen's potential has no derivatives, so in any weak field its odds stay at 1. In the standard reduction the response depends on M/r³, not on x ∝ M/r², on every branch, for any coefficients, and by Letter 2's Lemma the theory cannot see the two roots. The step Ω = x is what the SST supplies through the time leg's acceleration; supplying it from the two chambers themselves is open ([research note](research/two-connection-dual-chamber/)). Papers VIII, IX and XII state the two theories are "two projections of one geometry", which overstates this.
- **Lensing and the electromagnetic term.** γ = 1 is argued from a single-potential weak-field metric; the metric field equations of the full action are not yet solved. As written, the term −¼e^(−2Φ/c²)F² makes the fine-structure constant vary with the gravitational potential, and the papers do not yet confront this with clock and spectroscopy bounds.
- **Galaxy clusters and lensing.** Clusters, including the Bullet Cluster, are discussed qualitatively in Paper VII. There is no quantitative lensing or cluster mass reconstruction yet.
- **The CMB.** Paper II computes a single enhancement factor at recombination (6.46 against the ≈ 6.4 required). The full temperature power spectrum has not been computed.
- **Where μ acts.** The [net-field rule](proofs/net-field-rule/) makes exact the framework's rule that μ acts only on a field with a drain, and tests it against Cassini and globular clusters. The drain criterion is still a premise: there is no marker yet of a drained field that does not use its rotation curve, which time leg enters μ is now written into the action, at each bound system's Jacobi radius ([mountain scale](proofs/sst-mountain-scale/)), and wide binaries, which the rule predicts to be Newtonian, are a live test.
- **Matter coupling.** The action leaves 𝓛<sub>matter</sub> unspecified. Its source term, how matter couples to the scalar Φ, needs to be stated explicitly ([`research/aqual/`](research/aqual/) shows what each choice gives).
- **The constants.** G and mₑ are derived given stated premises. G = (17/13)α²¹ħc/mₑ²(1 + α/2π) is within 12 ppm, inside G's own uncertainty, and unique among 1,953 alternatives of its form ([look-elsewhere test](research/g_from_topology/)); its premises are one factor of α per coupling level and the combination rule (21 as exponent, 17/13 as ratio), which is still marked proposed. mₑ follows from closure saturation, a₀ = K²Gm/r² with m = αħ/(rc), to 0.1%. The two share one relation, so one mass scale is an input. The 1/28 in α is a structural reading, and α remains exploratory.

Criticism of any of these, or of anything else here, is welcome: open an issue or write to stephen@fielddynamics.org.

---

## The framework in one page

GFD proposes that the local gravitational frame has a definite interior geometry: the **stellated octahedron**, two interpenetrating tetrahedra of opposite orientation (**TetA** and **TetB**) sharing a common centre (the **Field Origin**). TetA is the exterior, where baryonic tracers orbit; TetB is the throat interior, reached only through the Field Origin. From that geometry GFD derives a covariant theory of gravity with no free function, and follows the same structure into constants, nuclei and atoms.

| Object | Statement |
|---|---|
| Dimension selection | `2(D + 1) = 2^D  ⇒  D = 3`, `K = D + 1 = 4` |
| Tetrad | `g_μν = η_ab e^a_μ e^b_ν` — the 2⁴ sign combinations of the spatial frame give exactly two bounded regions (TetA, TetB) |
| Coupling polynomial | `f(K, s) = 1 + sK + K²` → at K = 4: **21** (TetA, s = +1), **17** (Field Origin, s = 0), **13** (TetB, s = −1) |
| Constitutive law | `μ(x) = x/(x + 1)`, with `x = g_t / a₀` — the "simple" AQUAL/MOND interpolating function, derived rather than fitted |
| Covariant action (the SST) | `S = ∫ d⁴x √−g [ R/16πG − (a₀²/8πG) F(y) − ¼ e^{−2Φ/c²} F_μν F^μν + L_m ]` — prefactors 16 = K², 8 = 2^D, 4 = K |
| Kinetic functional | `F(y) = y − 2√y + 2 ln(1 + √y)`, with `dF/dy = μ(√y)` |
| Spherical field equation | `g_s = g_t² / (a₀ + g_t)`, the spherical, static limit of the action; inverted as `g_t = (g_s + √(g_s² + 4 g_s a₀))/2` |
| Connection split | `K³ = 64 = 40 + 24`: GR's torsion-free condition keeps 40 Christoffel components and discards the 24 torsion components, which GFD identifies with TetB |
| Gravitational constant (derived) | `G = (17/13) α²¹ ħc / m_e²` |

For a guided explanation of each step, see the [documentation](docs/README.md): Foundations, Gravitation, Fundamental Constants and Galactic Dynamics. Two plain-language summaries of the tetrad letters are at the top level: [Einstein's equation as the TetA partition](EINSTEIN_TETA_PARTITION.md) and [The twenty-four that were set aside](FIELD_CLOSURE_OF_THE_TETRAD_FRAME.md).

---

## Verification

The scripts are standalone research code, not an installable package. Most need only Python 3 and NumPy.

```bash
pip install numpy scipy sympy mpmath matplotlib
```

**Canonical suite.** These check the curated claims. Each runs from its own folder and prints PASS/FAIL.

| Script | Checks |
|---|---|
| [`papers/letter-radial-acceleration-relation-sparc/sparc_rar.py`](papers/letter-radial-acceleration-relation-sparc/sparc_rar.py) `--from-csv supplementary/sparc_rar.csv` | SPARC radial acceleration relation: figure, mean and scatter |
| [Proof package verifiers](proofs/README.md) | Thirty-two proofs with 2,357 primary checks and 568 optional appendix checks. Twenty-one also have Lean 4 formalisations, and the unregistered Proof 35 has one. |
| [`papers/letter-1-tetrad-frame-geometry/Supplementary/run_all_validations.py`](papers/letter-1-tetrad-frame-geometry/Supplementary/run_all_validations.py) | Letter 1: tetrad frame geometry (29 claims) |
| [`papers/letter-2-other-half-of-gravity-torsion/v2/Supplementary/run_all_validations.py`](papers/letter-2-other-half-of-gravity-torsion/v2/Supplementary/run_all_validations.py) | Letters 1–2: geometry, torsion = TetB (52 claims) |
| [`papers/letter-3-field-closure-of-tetrad-frame/Supplementary/run_all_validations.py`](papers/letter-3-field-closure-of-tetrad-frame/Supplementary/run_all_validations.py) | Letter 3: 40/24 split, polynomial identity, partition (52 claims) |
| [`papers/gram-matrix-of-tetrad-equation/verify_gram_theorems.py`](papers/gram-matrix-of-tetrad-equation/verify_gram_theorems.py) | Gram-matrix and forced-Gram theorems (32 checks) |
| [`papers/null-cone-boolean-operator/verify_null_cone_boolean.py`](papers/null-cone-boolean-operator/verify_null_cone_boolean.py) | Boolean universality and the null cone of the frame (26 checks) |

Framework-wide checks, from the repository root:

```bash
python research/gfd_algebra.py                        # algebra self-checks
python research/gfd_enterprise_validation-v2.py       # end-to-end framework validation (92 checks)
python research/gfd_fundamental_constants.py          # constants from {K, D} (exploratory)
```

The computational model, with 989 further tests, is in the companion repository [fielddynamics/dfp-gravity-field-model](https://github.com/fielddynamics/dfp-gravity-field-model). Its physics groups cover field theory, emergent constants, stellar mechanics, particle physics and black holes; it also contains exploratory groups that are not part of the claims above.

---


## Papers

Paper PDFs and their LaTeX sources live in [`papers/`](papers/). Two series were published: the numbered **Distributed Field Processing / GFD papers I–XIII** (January–March 2026) and the shorter **tetrad letters** (March 2026 onward). Each description below summarises the paper's own claim. DOIs are given where a Zenodo record exists.

### Numbered series — Papers I–XIII (January–March 2026)

Each paper has its own numbered folder, `papers/01-…` to `papers/13-…`, holding its PDFs, sources, revisions and, where they exist, validation scripts and supplementary material. For Papers I–V several dated PDF revisions are kept, and the latest date is the final version.

**I — The Gravitational Constitutive Law (No Dark Matter Required)**
[`papers/01-gravitational-constitutive-law/`](papers/01-gravitational-constitutive-law/) · final version [`2026-01_28_Nelson_DFP_Gravitational_Constitutive_Law.pdf`](papers/01-gravitational-constitutive-law/2026-01_28_Nelson_DFP_Gravitational_Constitutive_Law.pdf) — [doi:10.5281/zenodo.18332595](https://doi.org/10.5281/zenodo.18332595)
Asks why MOND's interpolating function has the form it does. From the requirement that gravitational field coupling be lossless and locally evaluable, it derives μ(x) = x/(1 + x) as the unique equilibrium solution instead of a curve-fit choice.

**II — A Covariant Theory Without Dark Matter**
[`papers/02-covariant-theory-without-dark-matter/`](papers/02-covariant-theory-without-dark-matter/) · final version [`2026-01_28_Nelson_DFPII_A_Covariant_Theory_Without_Dark_Matter.pdf`](papers/02-covariant-theory-without-dark-matter/2026-01_28_Nelson_DFPII_A_Covariant_Theory_Without_Dark_Matter.pdf) — [doi:10.5281/zenodo.18360354](https://doi.org/10.5281/zenodo.18360354)
Extends Paper I to cosmological scales. Using a₀ = cH₀/2π and the geometry of tetrahedral closure packing, it derives a gravitational enhancement of 6.46 at recombination against the ≈ 6.4 that Planck's CMB peaks require, without cold dark matter.

**III — The Unit of Gravity**
[`papers/03-unit-of-gravity/`](papers/03-unit-of-gravity/) · final version [`2026-01_28_Nelson_DFPIII_The_Unit_Of_Gravity.pdf`](papers/03-unit-of-gravity/2026-01_28_Nelson_DFPIII_The_Unit_Of_Gravity.pdf) — [doi:10.5281/zenodo.18362768](https://doi.org/10.5281/zenodo.18362768)
Asks what sets the size of the gravitational field tile. An electromagnetic route and a gravitational-topology route both land on ≈ 2.82 fm, the classical electron radius, which the paper identifies as the unit of gravity.

**IV — Resolving the Hubble Tension Through Tetrad Topology**
[`papers/04-hubble-tension-through-tetrad-topology/`](papers/04-hubble-tension-through-tetrad-topology/) · final version [`2026-01_28_Nelson_DFPIV_Resolving_The_Hubble_Tension_Through_Tetrad_Topology.pdf`](papers/04-hubble-tension-through-tetrad-topology/2026-01_28_Nelson_DFPIV_Resolving_The_Hubble_Tension_Through_Tetrad_Topology.pdf) — [doi:10.5281/zenodo.18371849](https://doi.org/10.5281/zenodo.18371849)
Projects the flat-space MOND value H₀ = 78.9 km/s/Mpc through the k = 4 tetrad topology to obtain 69.92 km/s/Mpc, and runs the same chain in reverse to derive the electron mass from the measured Hubble constant.

**V — Field Closure and the Topology of Gravity**
[`papers/05-field-closure-and-topology-of-gravity/`](papers/05-field-closure-and-topology-of-gravity/) · final version [`2026-01_29_Nelson_DFPV_Field_Closure_And_The_Topology_Of_Gravity.pdf`](papers/05-field-closure-and-topology-of-gravity/2026-01_29_Nelson_DFPV_Field_Closure_And_The_Topology_Of_Gravity.pdf) — [doi:10.5281/zenodo.18419531](https://doi.org/10.5281/zenodo.18419531)
Explains why the number four recurs across ADM, tetrad gravity, Loop Quantum Gravity, Regge calculus and LIGO's two polarizations, via the simplex theorem, and connects the tetrahedron of those formalisms to the Field Chamber of this framework.

**VI — Deriving the Gravitational Constant from Spacetime Topology**
[`papers/06-gravitational-constant-from-topology/`](papers/06-gravitational-constant-from-topology/) — [doi:10.5281/zenodo.18463038](https://doi.org/10.5281/zenodo.18463038)
Argues that spinor theory, chiral gravity, ghost-free bimetric gravity and stability analysis all require two oppositely oriented tetrahedra, and from that dual-chamber structure derives Newton's constant with no adjustable parameters. Includes an arXiv-format build and `validation/run_all_validations.py`.

**VII — Dual Tetrad Topology and the Field Origin: From Nuclear Decay to Galactic Dynamics**
[`papers/07-dual-tetrad-topology-field-origin/`](papers/07-dual-tetrad-topology-field-origin/)
Derives the stellated octahedron as the minimal closure topology in 3+1 dimensions and builds the covariant action (the SST) from it, testing predictions from the neutron-lifetime beam–bottle discrepancy to Milky Way rotation. Revisions `v2`–`v7` are kept; `v7` is the latest.

**VIII — Gravity Field Dynamics and Bimetric Gravity**
[`papers/08-gfd-and-bimetric-gravity/`](papers/08-gfd-and-bimetric-gravity/)
Shows how the coupling polynomial fixes the five free Hassan–Rosen bimetric coefficients to {1, 0, 16, 0, 1}, while its continuous form, normalised, gives the constitutive law μ(x) = x/(x + 1).

**IX — Complete Field Closure from Stellated Octahedron Topology**
[`papers/09-complete-field-closure/`](papers/09-complete-field-closure/)
Derives both the topology and the closure condition of gravity from the single equation 2(d + 1) = 2^d, whose only solution d = 3 fixes K = 4 and produces the stellated octahedron and the 3+1 split. Comes with the largest test collection (`Tests/`, `supplementary/`).

**X — Two-Scale Kinematics from a Single Field Equation**
[`papers/10-two-scale-kinematics-tully-fisher-h0/`](papers/10-two-scale-kinematics-tully-fisher-h0/)
Applies the same spherical field equation, `g_s = g_t² / (a₀ + g_t)`, at galactic and cosmological scales to predict the redshift evolution of the baryonic Tully–Fisher relation to z = 3 and H₀ = 70.21 km/s/Mpc, with a ±6% band containing both the Planck and SH0ES values.

**XI — Nuclear Shell Structure and Binding Energies from Tetrahedral Packing at K = 4**
[`papers/11-nuclear-shells-tetrahedral-packing/`](papers/11-nuclear-shells-tetrahedral-packing/)
Gives a one-line binding-energy formula from the coupling polynomial, tested across the stable elements from hydrogen to bismuth, and a tetrahedral packing algebra that produces all seven nuclear magic numbers.

**XII — Dual Tetrad Covariance: The GFD Action and the Hassan–Rosen Potential as Two Projections of a Single Geometry**
[`papers/12-dual-tetrad-covariance-hassan-rosen/`](papers/12-dual-tetrad-covariance-hassan-rosen/) (source only)
Develops Paper VIII into a term-by-term correspondence between the two actions, locks the bimetric coefficients through three theorems and three axioms, and checks the result against six concordance tests (expansion history, BBN, CMB, Vainshtein screening, Galileon hierarchy, mixing angle).

**XIII — Nuclear Binding Energy from the Bidirectional Constitutive Law**
[`papers/13-nuclear-binding-bidirectional-sst/`](papers/13-nuclear-binding-bidirectional-sst/)
Uses the self-consistent (bound) form of the constitutive law, $x(1-\mu)^2 = \mu$, the bidirectional counterpart of the law used for galaxy rotation curves, evaluated along a 64-step walk to reproduce the seven magic numbers (including the 20 → 28 gap without spin–orbit coupling) and binding energy per nucleon from helium to lead. The earlier draft is in `working-draft/`.

**Companion — Topological Field Closure: A Bidirectional Derivation of the Hubble Constant and the Electron Mass**
[`2026-01-26-Topological_Field_Closure_…pdf`](papers/2026-01-26-Topological_Field_Closure_A_Bidirectional_Derivation_of_the_Hubble_Constant_and_the_Electron_Mass.pdf)
A short paper presenting the Hubble-constant ↔ electron-mass link from Papers III–IV as a bidirectional test: forward from electron properties to H₀, and in reverse from H₀ to the electron mass.

### Tetrad letters — March 2026 onward

Short, self-contained letters that rebuild the framework from the tetrad equation alone. Each folder holds `letter.tex` / `letter.pdf`, a cover letter, supplementary proofs and, in most cases, a `run_all_validations.py` that checks every number in the letter.

**Letter 1 — The Coordinate-Space Geometry of the Tetrad Frame**
[`papers/letter-1-tetrad-frame-geometry/`](papers/letter-1-tetrad-frame-geometry/)
Takes the four half-space inequalities of a single orthonormal tetrad and shows that their 16 sign combinations give exactly two bounded regions, which together form a stellated octahedron. No second frame is assumed; every structural constant reduces to K = 4 and D = 3.

**Letter — The Gravitational Constitutive Law from the Tetrad Frame Geometry**
[`papers/letter-constitutive-law-tetrad-geometry/`](papers/letter-constitutive-law-tetrad-geometry/)
Derives the AQUAL interpolating function μ(x) = x/(x + 1) by three independent routes: the rank structure of the metric, equilibrium field closure, and the exchange symmetry between the tetrad's two bounded regions.

**Letter 2 — The Other Half of Gravity: Torsion and the Two-Chamber Structure of the Tetrad Frame**
[`papers/letter-2-other-half-of-gravity-torsion/`](papers/letter-2-other-half-of-gravity-torsion/) (`v1`, `v2`)
Proves that a torsion-free connection cannot tell the two tetrahedral chambers apart, so the 24 torsion components that general relativity discards are what carry the TetA/TetB distinction. The TetB field fraction comes out as 1/(x + 1).

**Letter 3 — Gravity Field Dynamics: Field Closure of the Tetrad Frame**
[`papers/letter-3-field-closure-of-tetrad-frame/`](papers/letter-3-field-closure-of-tetrad-frame/)
Shows that the torsion-free condition keeps the s = +1 projection of the coupling polynomial (40 components) and discards the s = −1 projection (24 components). Restoring them gives the full 64-component connection, which the constitutive law partitions spatially.

**Letter — The Radial Acceleration Relation from a Zero-Parameter Covariant Action**
[`papers/letter-radial-acceleration-relation-sparc/`](papers/letter-radial-acceleration-relation-sparc/)
Shows that the radial acceleration relation follows kinematically from the covariant action with F(y) written out explicitly, and tests it against the SPARC database (164 galaxies, 3284 points), reaching 0.181 dex scatter with no fitted parameters.

**Letter — Decoding Mass from Observed Rotation Curves**
[`papers/letter-decoding-mass-from-rotation-curves/`](papers/letter-decoding-mass-from-rotation-curves/) — [doi:10.5281/zenodo.18721752](https://doi.org/10.5281/zenodo.18721752)
Runs the field equations in reverse: the same algebraically invertible relations that give rotation velocity from mass give enclosed mass from observed velocity. Applied to the Milky Way and M33, with no fitted gravitational parameters (only G and a₀), the decoded mass profiles match independently inferred baryonic mass to within a factor of order unity, with no dark-matter halo. Includes an arXiv build, Supplemental Material with the uniqueness argument, and `run_all_validations.py`.

### Manuscripts in preparation (sources only)

**The Gram Matrix of the Tetrad Equation** — [`papers/gram-matrix-of-tetrad-equation/`](papers/gram-matrix-of-tetrad-equation/); revised, referee-reviewed version in [`proofs/gram-matrix-tetrad-equation/`](proofs/gram-matrix-tetrad-equation/)
Treats the tetrad equation as a Gram matrix, $G = M^TM$. Its two sign-related solutions give root-blind self-coupling and sign-reversing cross-coupling; their columns form a tetrahedron, its inverse and their stellated-octahedron compound. The affine connection splits canonically as 24 + 16 + 24 = 64, and the torsion-free projection retains 40 and discards the TetB sector. The companion *forced Gram-matrix theorem* (supplement to the radial acceleration relation letter) proves the regular tetrahedron, and hence the stellated octahedron, is the unique spatial realisation of the Lorentz tetrad under common norm, closure and $S_4$-invariance. A third proof, [*The Coupling Polynomial Generates the 40/24 Split*](papers/letter-3-field-closure-of-tetrad-frame/Supplementary/proof_polynomial_40_24.tex) (Letter 3 supplement), shows that the torsion-free split is the coupling polynomial at its two opposite states: $(f(K,+1)-1)/2 = 10$ retained and $(f(K,-1)-1)/2 = 6$ discarded per face, restoring $K^3 = 64$ when both are active. The counting and polynomial results are checked by the letters' `run_all_validations.py` scripts (Letter 3: 52/52), and the Gram products and forced-Gram theorem by [`verify_gram_theorems.py`](papers/gram-matrix-of-tetrad-equation/verify_gram_theorems.py) (32/32).

**Tully–Fisher Velocity Evolution from Dual-Tetrad Gravity: A Zero-Parameter Prediction Compared to IFU Survey Data** — [`papers/tully-fisher-velocity-evolution/`](papers/tully-fisher-velocity-evolution/)
Because a₀ = (cH/2π)√(K/π) tracks the Hubble parameter, galaxies should rotate faster in the past: v(z)/v(0) = [H(z)/H₀]^0.17, with the exponent derived from the scalar–tensor action rather than fitted. All nine IFU measurements from z = 0 to z = 3 fall within the predicted band, against a flat ΛCDM expectation of 1.0, and the same K = 4 topology gives H₀ = 70.29 km/s/Mpc. A focused companion to Paper X; `run_all_validations.py` checks 64 claims.

**GFD Essentials: Tetrads, Field Closure, and the Inverse Pipeline** — [`papers/gfd-essentials-tetrads-field-closure-inverse-pipeline/`](papers/gfd-essentials-tetrads-field-closure-inverse-pipeline/)
A short primer for relativists. It walks from tetrads and non-degeneracy to tetrahedral field chambers with four active channels, then to field closure, the constitutive law and the scalar–tensor action, and ends with the inverse pipeline that decodes observed velocity into effective mass M_dec(r). A good first read before the decoding-mass letter.

**Boolean Universality and the Null Cone of the Tetrad Frame** — [`papers/null-cone-boolean-operator/`](papers/null-cone-boolean-operator/)
Makes precise the archive's claim that the null cone of the frame is a universal Boolean operator. The eight null directions are the eight 3-bit words. Parity gates, including the TetA/TetB split, are not universal (Post). The Walsh read factors as H₈ = S·D·Sᵀ, an AND table and a half-turn per bit. On the two-bit block, read as spinor indices, the light rays are exactly the separable gates, which are universal (NOR alone suffices), while parity lies off the cone.

**Papers A, B and C** — [`papers/algebraic-papers-a-b-c/`](papers/algebraic-papers-a-b-c/)
- *A — An Algebraic Origin for the Simple AQUAL Interpolation Function* (`gfd_phase1_letter_final.tex`): derives μ(x) = x/(1 + x) from the reciprocal ℤ₂ structure of the tetrad-frame sector algebra, whose parity-weighted trace is f(K, s).
- *B — The Torsion Sector of the Tetrad Connection as the Regular Representation of S₄* (`gfd_paper_b_torsion_S4.tex`): shows that at K = 4 the 24-dimensional torsion sector carries the regular representation of S₄, and so contains the sign (parity) representation that the Christoffel sector lacks.
- *C — The Hadamard Sign Kernel of the Tetrahedral Frame* (`gfd_paper_c_hadamard_tetrad.tex`): identifies the 4 × 4 Hadamard matrix of signal processing, the sign skeleton of the isotropic tetrad and the axis structure of the stellated octahedron as one object.

**Closed-Form Energy Functional for the Simple Interpolating Function in AQUAL** — [`papers/closed-form-aqual-energy-functional/`](papers/closed-form-aqual-energy-functional/)
Gives the closed form F(y) = y − 2√y + 2 ln(1 + √y) for μ(x) = x/(x + 1), so the AQUAL action can be written explicitly instead of only through its derivative.

---

## Repository map

This is a working research framework. The [papers](papers/), the [proofs](proofs/README.md) and the [documentation](docs/README.md) are the curated statements of the framework; [`research/`](research/) is the trail that led there, kept as it was left at the end of each session, with some files in several versions. The repository has four top-level folders:

| Folder | Contents |
|---|---|
| [`papers/`](papers/) | The published and in-preparation papers (above) |
| [`proofs/`](proofs/README.md) | Formal proofs, each with a plain-language summary and a verification script |
| [`docs/`](docs/README.md) | The framework documentation: 28 completed pages copied from the documentation site, as readable Markdown. The full site is available as a Flask app in the [fielddynamics/docs](https://github.com/fielddynamics/docs) repository |
| [`research/`](research/) | Every research thread, described in the tables below |

Most research folders follow the same pattern: a **`*_synthesis.md`** that explains the result in prose, and a **Python suite** (often named `*_20.py`, `*_enterprise_*.py` or `*_validation.py`) that checks every claim numerically and prints PASS/FAIL. Read the synthesis first, then run the suite.

### Framework core ([`research/`](research/))

| File | What it is |
|---|---|
| [`llms.txt`](llms.txt) | Machine-readable specification of the framework: equations, dependency chain, glossary |
| [`gfd_algebra.py`](research/gfd_algebra.py) | Every algebraic object used in the RAR letter and its supplementary proofs, with self-checks |
| [`gfd_enterprise_validation-v2.py`](research/gfd_enterprise_validation-v2.py) | The main end-to-end validation: stellated octahedron from `2(D+1) = 2^D`, coupling polynomial, constitutive law, gauge structure (v1 kept for reference) |
| [`gfd_fundamental_constants.py`](research/gfd_fundamental_constants.py) | Capstone suite: G, α, θ_W, H₀ and field-equation prefactors derived from {K, D} |

### Gravity, galaxies and cosmology

| Folder | Contents |
|---|---|
| [`constitutive-law-u(x)/`](<research/constitutive-law-u(x)/>) | Constitutive law suites and TetA/TetB roulette visualisations |
| [`aqual/`](research/aqual/) | AQUAL in GFD, consolidated: two-chamber partition and coupling polynomial, energy functional proof exposition, galactic dynamics and mass decoder, dualities and bound law, covariant action and time leg, net field and recursive hierarchy, READ → SETTLE → REGISTER, and a research audit (eight chapters, 91 tests) |
| [`galaxy-rotation/`](research/galaxy-rotation/) | Rotation-curve pipeline, interior/exterior synthesis, mass decoding, vortex viewers |
| [`cdm/`](research/cdm/) | Translation of the cold-dark-matter halo into the TetB share of the field |
| [`cmb/`](research/cmb/) | The oldest light: the recombination enhancement of 6.46 from packed closure boundaries, one law across two epochs, and the 0.17 velocity exponent |
| [`g_from_topology/`](research/g_from_topology/) | G as a matrix read; one-loop (Schwinger) correction to G; look-elsewhere test; *What Is Gravity?*, an open question |
| [`field-closure/`](research/field-closure/) | Where the research began: why a gravitational field must close, the accounting closure demands, the field closure pipeline, and the closure walk |
| [`read-settle-register-bridge/`](research/read-settle-register-bridge/) | From the Hadamard read to the gravitational action: a conditional torsion-response bridge in which the dual read gives the local time-leg acceleration, finite-capacity settlement at the Field Origin fixes a registered torsion response, and eliminating it gives the SST's scalar sector; companion to Field Closure and Recursive Registration (30 checks) |
| [`bbp and pi field closure stepping/`](<research/bbp and pi field closure stepping/>) | The BBP π formula read as field closure; BBP and the coupling polynomial as one cyclotomic family (shared Φ₄), and how much the slot-to-vertex labelling matters |
| [`bound-gravity-and-packing/`](research/bound-gravity-and-packing/) | How a gravity field becomes matter: one field, two states, driven by stellar compression |
| [`quantum gravity/`](<research/quantum gravity/>) | Contact with Regge / LQG / spin-foam programs; two-state Hilbert space of the octahedral core |
| [`deep-structure/`](research/deep-structure/) | Number-theoretic and topological structure of K = 4 |
| [`polynomial coupling fn/`](<research/polynomial coupling fn/>) | Structural analysis of `f(K, s)`, Sierpiński structure, prime sieve |
| [`faces/`](research/faces/) | "Enterprise Triforce" 40-test face-structure suite |
| [`hawking/`](research/hawking/) | Singularities, information and holography: where black holes sit on the TetA/TetB partition, the Raychaudhuri equation for the full 64-component connection, and the information, renormalisation and holography identities; with a verification script (16 checks) |
| [`universe-is-pixelated/`](research/universe-is-pixelated/) | The universe is pixelated: the stellated octahedron as the Walsh spectrum of the binary cube, the tetrad as a Hadamard matrix, the octahedron bounded by the eight null directions, and G as an operator read; reality as a photonic matrix of light; Letters 1–3 read on the cube; the octahedral resonance node, a coupled oscillator that computes on the null cone; with a verification script (52 checks) |
| [`hadamard-null-cone-vortex-flywheel/`](research/hadamard-null-cone-vortex-flywheel/) | The Hadamard null cone as one vortex flywheel: the eight stellations, one on each face of the shared octahedron, are the eight constituent vortex rings, built from the Triforce tiles, and the central core is their collective response. Exact finite and conditional Hamiltonian results through stage IX: eight rings sustained while the central triangles develop a conserved current; an open directional throat in which, with one uniform bond weight, all eight stellations feed net inward flux; then a directional Field Origin that the eight rings drive directly, origin-to-origin transfer between two coupled cells, exact interface conservation, and a fully back-reacting axial receiver. Stage X (bound-field capture) is a research specification. The unified Hadamard–Flower synthesis tests neighbour geometry: an FCC four-of-twelve selector, a corner-first theorem (four regular tetrahedral contacts allow at most eight equal touching neighbours), and an overlapping-origin diamond model with an exact Triforce overlap kernel, simulated across 54 fields; and a four-port optical resonator reading 12 channels as 4 bright plus 8 coherent dark modes, of which three still reach the Field Origin through column coupling. Later notes add a Field Origin gravity read (a source-directed polar read and a Newtonian lattice limit), a spectral read with stiffness computed from the cell Hamiltonian, and an eight-register matter and chamber-charge study. The native Walsh closure read adds the Triforce tetrad read, dynamic tetrad settlement, closure-engine internals, a π-addressed Walsh–Hadamard read, a conditional realization of the inherited G = (17/13)α²¹ħc/m_e² (21-mode closure, 17/13 from the swap-projected capacities), and a joint electron-closure solution for m_e, R and G from a₀. A projective Walsh bridge shows the 63 nonzero pair addresses fall into 21 orbits, the points of the projective plane over GF(4), whose flag strata have dimensions 1, 4, 16 in the computational representation; a recursive Triforce tree gives 64 = 1 + 3 + 12 + 48 with 21 four-way readers. No spatial-rotation-equivariant bijection to corner pairs exists, and physical sign grading and attenuation are open. Interactive explorers; Lean draft; stages I–VI archived. The physical neighbour rule and Hamiltonian are open |
| [`recursive-triforce-geometry/`](research/recursive-triforce-geometry/) | Primary candidate geometric hierarchy: two complete medial depths fit the specified fixed Flower lattice (16 triangles per coupled face, 64 paired addresses); 40/24 pointing parity, 21/17/13 structural traces, reflection obstruction to identifying parity with connection swap, and no rotation-equivariant bijection to corner pairs (22 vs 24 invariant dimensions). Refined optical overlaps; actual unequal radial child weights and rotation checks (26 geometry checks, 35 refined-weight checks). Physical lattice selection, fine dynamics, settlement and source operator remain open |
| [`vortex-induced-triforce-refinement/`](research/vortex-induced-triforce-refinement/) | Eight-vortex/core flywheel continuation: native winding carrier, exact local-refinement leakage obstruction, collective cubic orientation and core stream function, refined core Hodge decomposition (five visible plus twelve invisible cycle modes), exact aggregate-projection contamination, axis-aligned scalar orientation no-go, and conditional Stage VII/IX trajectories. Physical fine action, metric and through-flow remain open; three research suites, figures and CSVs included |
| [`vortex-induced-triforce-refinement/collective-engine/`](research/vortex-induced-triforce-refinement/collective-engine/) | The collective flywheel read in its own coordinates, with no new dynamical variables: the twelve central edge currents are fixed by differences of the four face currents with one common gain; a two-link closed algebra with sharp winding/core occupation bounds; and a [geometry bridge](research/vortex-induced-triforce-refinement/collective-engine/geometry-bridge/) showing the four oriented stellation cycles have Gram matrix $4I-J$, the regular tetrahedral frame, derived intrinsically from the incidence structure (with an explicit sign twist under reflections). Not yet a dynamical generation of spacetime geometry (126, 146 and 167 checks) |
| [Proof 24](proofs/flywheel-tetrad-geometry/) and [Proof 25](proofs/tetrad-flywheel-convergence/) | The common spatial, cycle, cut and row-closed flywheel Gram; signed complementary-edge correspondence; path-independent maps; octahedral pair incidence; sharp metric-deviation bounds. 65 and 297 exact checks, both + Lean. Physical geometry selection remains open. |

### Particles, nuclei and atoms

| Folder | Contents |
|---|---|
| [`em/`](research/em/) | Electromagnetic sector: gauge structure S₄ → A₄ → V₄, coupling constants |
| [`gfd-geometric-algebra/`](research/gfd-geometric-algebra/) | Geometric algebra atlas (moved out of `em/`): eleven geometric plates, each with an SVG reconstruction and a chapter carrying its algebra to GFD — the exact polar/axial edge basis, spectral decimation of the trisected cube, the twelve-direction junction, the eightfold collective flywheel and radial vortex recruitment; a second research pass on plates 01–09; consolidated studies of the collective flywheel and twelve-direction settlement (200 tests) |
| [`mass-spectrum-particle-physics/`](research/mass-spectrum-particle-physics/) | Particle mass spectrum from A₄ → V₄ × Z₃ |
| [`proton/`](research/proton/) | Proton–electron mass ratio proof chain |
| [`photonic/`](research/photonic/) | Photon equations, "light substrate" suites and teaching notes |
| [`diamond-tetrad-lattice/`](research/diamond-tetrad-lattice/) | One stellated octahedron per cube: neighbouring cubes swap TetA and TetB, one root alone cannot close a lattice, and the pixels' legs, joined at the shared corners, form diamond nets, the landmark photonic crystal; sp³ hybrids are the Hadamard matrix, and the TetA–TetB bond gives μ(x) (52 checks); 20 pre-registered tests, including the field equation reproduced on the lattice and a validated photonic-gap solver; μ from each bond's own spectrum via a Λ system (TetA and TetB coupled to the Field Origin) |
| [`nuclear/`](research/nuclear/), [`nuclear-triforce/`](research/nuclear-triforce/) | Nuclear binding from the constitutive law; intersection with the face suite |
| [`matter/`](research/matter/) | Nuclear binding (Bethe–Weizsäcker coefficients, 3-scale model, Sierpiński walk), electron configurations, particle properties |
| [`electron-configurations/`](research/electron-configurations/) | Electron configurations: sub-shell capacities, Madelung order and the transition-metal exceptions from the coupling polynomial |
| [`atomic-properties/`](research/atomic-properties/), [`atom-vortex-horizon/`](research/atom-vortex-horizon/) | Overdetermined atomic predictions; the vortex horizon picture of the atom |
| [`distributed-vortex-recruitment/`](research/distributed-vortex-recruitment/) | Distributed vortex recruitment and temporal registration: a bound field excites pre-existing vortices in the surrounding unbound fields while the Hadamard processor stays fixed; AQUAL settlement, causal workload, core vortex modulation, recursive causal closure, Flower deformation (kept as a control), hydrogen recruitment, and the radial synthesis with the shared nonspatial core |

### Computation and signal processing

| Folder | Contents |
|---|---|
| [`quantum compute/`](<research/quantum compute/>) | The oscillator Ising machine: the GFD oscillator as a D-Wave-compatible solver for Ising and QUBO problems, benchmarked against D-Wave's classical solvers. Also the original graph solver (Max-Cut, colouring, TSP, community detection), the t-bit algebra and earlier oscillator versions. Start with its README |
| [`spectral/`](research/spectral/) | Walsh–Hadamard spectral kernel (PyTorch) |
| [`3 sweep understanding/`](<research/3 sweep understanding/>) | Three-sweep understanding v3: face → channel → subchannel reads (13 → 17 → 21, immediate reset), daughter-mask rank theorem, certified π address banks, finite sweep engine with tests; original closure-algebra and Walsh-spectral syntheses kept in `legacy/` |
| [`unified-closure-action/`](research/unified-closure-action/) | Illustrated unified closure action: weighted three-subcycle settlement (21 contrast modes, weighted boundary conservation), microscopic stiffness from the H36 spectrum with the 21/17/13 exchange traces, the π-sweep gravity bridge, and a 27-figure visual atlas with offline HTML companions (four verifiers, all re-run). Native selection of the balanced π walk, attenuation and dimensional normalization are open |
| [`antenna theory/`](<research/antenna theory/>) | Antenna theory v2: TetA and TetB communicate through the nonlinear Field Origin by resonance, not through space (three-mode vertex model with no direct chamber term, vortex-core nonlinearity, resonance selection), a sourced review of measured Sierpiński antennas, and an audit of the original files kept in `legacy/` |

### Exploratory work — [`research/exploratory/`](research/exploratory/)

Programmes that carry the framework's structures into other domains: historical systems (the I Ching) and architecture (the Great Pyramid). They are kept with the research record and are not part of the claims above; each folder states its own results.

- [Hexagram coordinates for the TetB chamber](research/exploratory/i-ching/tetb-coordinates/) · Five radial shells, the shared zone, two rank-17 projections and the octal π walk. [Illustrated HTML](research/exploratory/i-ching/tetb-coordinates/synthesis.html) · [3D atlas](research/exploratory/i-ching/tetb-coordinates/atlas.html)

### Other notes

| Folder | Contents |
|---|---|
| [`earth-365-days/`](research/earth-365-days/) | Note on the 365/360 relation |
| [`formalisms-tetrad/`](research/formalisms-tetrad/) | The dual-chamber structure across tetrad, bimetric, loop-quantum, spinor and stability formalisms, read against GFD |
| [`trash-bin/`](research/trash-bin/) | Superseded material kept to track the course of the research; not reliable and not to be cited |

### External reference material

[`stellated octahedron geometry/On the 14-Octahedron Backbone of the Bimetric.pdf`](<research/stellated octahedron geometry/On the 14-Octahedron Backbone of the Bimetric.pdf>) is a third-party paper by Bruno R. Galeffi, kept as background reading. It is not part of the GFD work.

Notes on running research scripts: many paths contain spaces and parentheses, so quote them in the shell; scripts are meant to be run from their own folder; a few files under `research/exploratory/` and `papers/09-complete-field-closure/Tests/` import `gravity_field_model` from the companion repository.

---

## About the author

I'm an engineer who has spent his career building enterprise and government systems, including encryption systems, and GFD grew from one idea from that world: a field, like a transaction, must close, with nothing left unaccounted for. The papers follow what that requirement implies, from the constitutive law that shapes galaxy rotation to the value of Newton's constant. The full account of where the idea came from is in [`ABOUT.md`](ABOUT.md).

## Citing

Cite the relevant Zenodo preprint for any result taken from this archive. For the framework as a whole, cite this repository; GitHub's "Cite this repository" button uses [`CITATION.cff`](CITATION.cff).

## Licence

Released under the [MIT License](LICENSE) © 2026 Stephen Nelson, Field Dynamics Research. The code, notes and paper sources may be used, modified and redistributed, provided the copyright and licence notice are retained. Papers deposited on Zenodo also carry the licence shown on their Zenodo records.

## Contact

Stephen Nelson — Field Dynamics Research
[fielddynamics.org](https://fielddynamics.org) · [documentation](docs/README.md) · stephen@fielddynamics.org · or open an issue on this repository
