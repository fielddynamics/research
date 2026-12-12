# GFD and Known Physics: A Bridge Map from the Proofs

*Research note · Gravity Field Dynamics (GFD) · Field Dynamics Research · December 2026*

Written after reading all 28 proof packages in `proofs/`, the Maxwell research in [`research/em/`](../../research/em/), [`GFD_COLES_NOTES.md`](../../GFD_COLES_NOTES.md) and [`llms.txt`](../../llms.txt). Paths are relative to the root of `fielddynamics/research`. Every new identity below is checked by [`verify_bridges.py`](verify_bridges.py) (57/57).

Status tags follow [`llms.txt`](../../llms.txt): **[T]** theorem, checked; **[D]** derived from stated premises; **[E]** exploratory reading; **[O]** observational.

---

## What this note is

A map of where each GFD proof meets an equation physicists already use: which of those meetings the repository has already made exact, and which new ones are worth making. It changes nothing in the framework. Where it suggests a direction, it says what known physics would ask of GFD, not what the field must do.

## The short version

1. **The repository has already built more bridges than its summaries show.** AQUAL, QUMOND and Milgrom's BIMOND, Blanchet–Marsat's khronon theory, Einstein–aether theory, Flanagan's stability test, teleparallel "new GR", Hill's problem, potential theory (balayage), Newman–Penrose null tetrads, Berry's phase, the Burgers and Lamb–Oseen vortices, Hassan–Rosen (a negative result) and AME2020 nuclear data. Each is exact where it is tagged [T].
2. **Eleven of those bridges land on the same number, the TetB share 1 − μ** (§1), from AQUAL's anisotropy to the Bloch sphere. That convergence is the strongest structural argument in the repository, and it is not yet written down in one place.
3. **The SST's fourth term is Bekenstein's 1982 varying-α coupling, locked to the lapse** (§3). Atomic clocks and free-fall experiments, independently, rule out reading its Φ as the local potential (by factors of about 10⁸ and 10¹²) or as the galaxy's slope across the solar system (by a few hundred standard deviations). Two readings survive: the galaxy's tide, which is invisible, and a **pointer reading**, constant inside each star system, which predicts α rising outward through the Galaxy by about 0.14 ppm per kpc.
4. **Maxwell on the cube lifts exactly to the spacetime algebra** (§4). One tetrahedron's corners carry the three rotation generators, the other's the three boost generators. The corner exchange is the Hodge dual, and i times it is γ⁵. So the cube's electric–magnetic duality, the self-dual split behind Ashtekar's variables, and spinor chirality are one operator, whose conserved charge for light is its helicity.
5. **Three exact identities turned up while reading.**
   - The central octahedron |x|+|y|+|z| ≤ 1 is the single-qubit stabilizer polytope, and the two tetrahedra are the qubit's two SIC-POVMs (§5).
   - The nuclear magic-number gate is, shell by shell, the Mayer–Jensen spin–orbit regrouping (§6).
   - The coupling polynomial's TetB value 13 is the trace of the strong reflection PT, the inversion of the CPT theorem (§7).
6. **One open step gates most of the remaining tests: the drained level**, what a galaxy's pointer registers in its host (§8). The galaxy-scale external field effect that Chae et al. measured, the pointer reading's α predictions and the fourth term's cosmological role all wait on it.

---

## 1. One quantity in eleven languages

Each row is a bridge the repository already built. In every one, the quantity that carries the physics is the TetB share.

| Known framework | Where in the repo | The TetB share 1 − μ appears as | Status |
|---|---|---|---|
| AQUAL (Bekenstein–Milgrom 1984) | [`proofs/aqual-energy-functional/`](../../proofs/aqual-energy-functional/) | the field equation's anisotropy, (xμ)′/μ = 1 + (1 − μ) | [T+L] |
| Phantom dark matter | [`proofs/sst-quasi-static-limit/`](../../proofs/sst-quasi-static-limit/) | phantom density ∇·[(μ − 1)g]/4πG; M_DM/M_bar = (1 − μ)/μ = 1/x | [T] |
| QUMOND and BIMOND (Milgrom 2009–10) | [`proofs/bimetric-two-potential-energy/`](../../proofs/bimetric-two-potential-energy/) | the second potential's field, (1 − μ)g = a₀μ ≤ a₀ | [T+L] |
| Khronon MOND (Blanchet–Marsat; Flanagan 2023) | [`proofs/sst-khronon-preferred-frame/`](../../proofs/sst-khronon-preferred-frame/) | the khronon's density and its inertia, ∝ (1 − μ) and (1 − μ)² | [T+L] |
| Einstein–aether (Jacobson–Mattingly) | [`research/aqual/aether-dictionary/`](../../research/aqual/aether-dictionary/) | c₁₄ = 2(1 − μ), so G_N/G = 1/(1 − c₁₄/2) = 1/μ | [D] |
| Vorticity of the flux | same | ∇×(μ∇Φ) has coefficient μ′ = (1 − μ)² | [T] |
| A channel in series | [`research/two-connection-dual-chamber/`](../../research/two-connection-dual-chamber/) (Route 4) | 1/g_B = 1/g + 1/a₀, so g_B = (1 − μ)g | [T] |
| Two-state statistics | same (Route 1) | TetB's occupation 1/Z, with Z = 1 + x | [T] |
| Parallel transport | [`proofs/chiral-holonomy-closed-frame/`](../../proofs/chiral-holonomy-closed-frame/) | each step turns by tan φ = σ tan θ, σ = 1 − 2(1 − μ) | [T] |
| Bloch sphere | [`research/em/paired-field-synthesis/`](../../research/em/paired-field-synthesis/) ch. 06 | the probability of the second state, (1 − r_z)/2 | [T] |
| Letter 2 | [`papers/letter-2-other-half-of-gravity-torsion/`](../../papers/letter-2-other-half-of-gravity-torsion/) | the torsion sector's share | [D] reading |

**Why it matters.** A referee who meets GFD through one of these sees one MOND-type theory among many. Read together, they are one quantity seen eleven ways, so a measurement that constrains one row constrains all of them. The table also says where any new bridge should look first: where does 1 − μ sit in it?

---

## 2. Proof by proof

"Built" means the repository already states the known equation and proves the match. "New here" points to a section of this note.

### The frame and its two roots

| Proof | Known physics it meets | Bridge |
|---|---|---|
| [`half-space-two-bounded-regions`](../../proofs/half-space-two-bounded-regions/) | Kepler's stella octangula; Minkowski's closure Σ A_f n_f = 0 (the LQG quantum tetrahedron) | Built. New here: the core octahedron is the qubit stabilizer polytope (§5) |
| [`tetrad-scheme-two-bounded-regions`](../../proofs/tetrad-scheme-two-bounded-regions/) | the four components of O(1,3); the SO⁺(1,3) restriction; det e in first-order (Cartan) gravity | Built. The root reaches an action only through orientation-odd terms (§10, item 5) |
| [`forced-tetrahedral-frame`](../../proofs/forced-tetrahedral-frame/) | the regular simplex; four vectors meeting the Welch bound; the qubit SIC-POVM | Built. New here: SIC reading (§5) |
| [`hadamard-cube-frame`](../../proofs/hadamard-cube-frame/) | Sylvester–Hadamard and Walsh matrices; Hadamard's condition 4 \| n | Built |
| [`gram-matrix-tetrad-equation`](../../proofs/gram-matrix-tetrad-equation/) | the Levi-Civita theorem; contorsion; the axial torsion vector | Built. Next: the Einstein–Cartan spin coupling of axial torsion (§10, item 6) |
| [`walsh-eigenmodes-of-the-cube`](../../proofs/walsh-eigenmodes-of-the-cube/) | molecular-orbital and ligand-field theory in T_d (A₁ ⊕ T₂, s–f and p–d mixing, sp³ bond orbitals) | Built (exact on the model) |
| [`g-null-rotation`](../../proofs/g-null-rotation/) | Newman–Penrose null tetrads; SL(2,C) → SO⁺(1,3); null rotations | Built. New here: the TetB state is the PT character (§7) |
| [`chiral-holonomy-closed-frame`](../../proofs/chiral-holonomy-closed-frame/) | Berry and Pancharatnam phases; the spinor sign after 2π; Gauss–Bonnet | Built. New here: its electromagnetic counterpart is helicity (§4) |

### The connection

| Proof | Known physics it meets | Bridge |
|---|---|---|
| [`torsion-regular-representation`](../../proofs/torsion-regular-representation/) | Einstein–Cartan; Hehl's split of torsion into vector (4), axial (4) and tensor (16) | Built |

### The constitutive law and its energy

| Proof | Known physics it meets | Bridge |
|---|---|---|
| [`constitutive-law-exchange-symmetry`](../../proofs/constitutive-law-exchange-symmetry/) | MOND's "simple" interpolating function (Famaey–Binney 2005); the Langmuir isotherm; the logistic law | Built |
| [`constitutive-law-tug-of-war`](../../proofs/constitutive-law-tug-of-war/) | the Burgers vortex and Lamb–Oseen decay; the radial acceleration relation | Built |
| [`aqual-energy-functional`](../../proofs/aqual-energy-functional/) | AQUAL; convex, elliptic variational problems | Built |
| [`bimetric-two-potential-energy`](../../proofs/bimetric-two-potential-energy/) | BIMOND and QUMOND; Legendre duality | Built |
| [`bimetric-lock-constitutive-law`](../../proofs/bimetric-lock-constitutive-law/) | Hassan–Rosen; decoupling-limit Galileons; Vainshtein screening; the Higuchi bound | Built, negative: Hassan–Rosen cannot supply μ(x) |
| [`collective-tetrad-settlement`](../../proofs/collective-tetrad-settlement/) | AQUAL from a saturating mean field; Schur-complement response | Built (conditional theorem) |

### The SST and local systems

| Proof | Known physics it meets | Bridge |
|---|---|---|
| [`sst-quasi-static-limit`](../../proofs/sst-quasi-static-limit/) | the weak-field limit of GR; PPN γ; lensing | Built |
| [`sst-covariant-time-leg`](../../proofs/sst-covariant-time-leg/) | Blanchet–Marsat's preferred-foliation MOND; khronometric theory | Built |
| [`sst-khronon-preferred-frame`](../../proofs/sst-khronon-preferred-frame/) | Flanagan (2023); PPN α₁, α₂; Einstein–aether at c₁₃ = c₂ = 0 | Built |
| [`net-field-rule`](../../proofs/net-field-rule/) | MOND's external field effect; the strong equivalence principle; Cassini; globular clusters | Built for drainless systems. Open: the galaxy-scale effect (§8) |
| [`sst-mountain-scale`](../../proofs/sst-mountain-scale/) | balayage; Dirichlet's principle; Newton's homoeoid theorem; Kelvin images | Built |
| [`closure-surface`](../../proofs/closure-surface/) | Hill's problem; the Jacobi integral; the stagnation points are the L1 and L2 Lagrange points; the tidal radius | Built |

### The closure architecture

| Proof | Known physics it meets | Bridge |
|---|---|---|
| [`vortices-of-the-stellated-octahedron`](../../proofs/vortices-of-the-stellated-octahedron/) | degenerate rotating states on symmetric graphs, as in molecular ring currents; Kelvin's vortex atoms | Reading |
| [`recursive-triforce-closure`](../../proofs/recursive-triforce-closure/) | the Sierpiński gasket; the FCC lattice (the octahedron's edge midpoints generate it) | Built (mathematics) |
| [`flywheel-tetrad-geometry`](../../proofs/flywheel-tetrad-geometry/) | cycle spaces of graphs (Kirchhoff) | Built (mathematics) |
| [`tetrad-flywheel-convergence`](../../proofs/tetrad-flywheel-convergence/) | tight frames; Gram rigidity | Built (mathematics) |
| [`recursive-field-closure-response`](../../proofs/recursive-field-closure-response/) | the six-qubit Walsh–Hadamard transform; the projective plane PG(2,4); Schur-complement linear response | Built (finite theorems). New here: the sufficient read as an informationally complete measurement (§5) |

### Number theory and nuclei

| Proof | Known physics it meets | Bridge |
|---|---|---|
| [`bbp-coupling-polynomial-ladder`](../../proofs/bbp-coupling-polynomial-ladder/) | the BBP formula; cyclotomic polynomials; Fermat numbers | Mathematics; no physical equation to meet |
| [`isobar-error-floor`](../../proofs/isobar-error-floor/) | Bethe–Weizsäcker; AME2020; the shell model | Built. New here: the magic-number gate is spin–orbit (§6) |

---

## 3. The SST's fourth term and the equivalence principle

### 3.1 What the term is [T, given the action]

The fourth term, −¼ e^{−2Φ/c²} F_{μν}F^{μν} with Φ = c² ln N, is the varying-α theory of Bekenstein (1982), in which F² is multiplied by e^{−2ψ}, with ψ = Φ/c² **locked to the lapse** rather than given its own kinetic term. The Maxwell note ([`research/em/maxwell-from-the-sst-action/`](../../research/em/maxwell-from-the-sst-action/)) already derives what follows: Maxwell's equations hold in a medium, the speed of light is unchanged, and α_eff = α e^{2Φ/c²}. It leaves open which Φ the factor reads.

### 3.2 The factor is a khronon coupling [T]

For a foliation with time function T and lapse N,

  e^{−2Φ/c²} = N^{−2} = −c² g^{μν} ∂_μT ∂_νT.

So the fourth term couples F² to the norm of the khronon's gradient (checks E1–E3). Two consequences:
- Relabelling time, T → f(T), multiplies the factor by f′². The factor therefore fixes a normalisation of time, as the time-leg proof notes ("defined relative to the foliation's normalized time").
- In FLRW with cosmic time, N = 1, so the factor is exactly 1 on the background. The cosmological role the Letter 3 supplement gives this term needs a time normalisation other than cosmic time, and that has to be stated.

### 3.3 Two kinds of experiment, one verdict [T for the arithmetic, O for the bounds]

**Clocks** test whether α depends on position (local position invariance). Lange et al. (2021) compared two Yb⁺ transitions as Earth's distance from the Sun changed over the year and found (c²/α)(dα/dΦ) = 14(11) × 10⁻⁹.

**Free fall** tests the same coupling a second way. If α depends on position, so does every body's electromagnetic self-energy, and a gradient in α pushes bodies differently according to how much of their mass is Coulomb energy. The nuclear Coulomb fraction is about 0.05% for beryllium, 0.20% for titanium and 0.41% for platinum. This is a standard route for bounding Bekenstein-type theories.

| What the factor reads | Clocks (annual α) | Free fall | Verdict |
|---|---|---|---|
| The full local potential, the Sun's included | 3.3 × 10⁻¹⁰, about 10⁸ σ from the measurement | η(Ti, Pt) ≈ 4 × 10⁻³ against MICROSCOPE's 2.7 × 10⁻¹⁵ | excluded |
| The galaxy's field read along its slope across the solar system | 6.6 × 10⁻¹⁶; almost exactly anti-phased with the solar signal, so it shows up in the same fit as (c²/α)(dα/dΦ) ≈ −4 × 10⁻⁶, about 350 σ off | Be and Ti pulled differently toward the Galactic Centre by 6 × 10⁻¹³ m/s², against Eöt-Wash's (−2.1 ± 3.1) × 10⁻¹⁵ | excluded |
| The galaxy's tide only | ~10⁻²⁴ | ~10⁻²¹ m/s² | allowed, invisible |
| The pointer: the galaxy's field at the star system's pointer, the same everywhere inside it | 0 | 0 | allowed, testable between systems |

**Why it matters.** The clock argument alone left room ("which Φ?"). Free fall closes the slope reading independently, so the question now has two surviving answers, and both are already in GFD's own vocabulary. The tide is all a bound system feels of its host (mountain-scale proof). The pointer is Rule 12: a closed object is seen from above as its registered state. In vortex terms, an eddy carried in a mountain stream feels the stream's level where it sits and the stream's strain, never the slope across itself. This note does not choose between the two; it only removes the others.

### 3.4 What the pointer reading would predict [E]

If the factor reads the galaxy's field at each star system's pointer, α differs from one star system to another by 2ΔΦ/c²:

- **Through the Milky Way:** α rises outward by about **0.14 ppm per kpc** at the solar circle (2g/c² for a flat rotation curve), and by about 0.8 ppm between the Sun and star systems 4 kpc from the centre.
- **Nearby Sun-like stars:** at most about 7 ppb across 50 pc. Solar-twin spectroscopy currently limits α variations within 50 pc to about 50 ppb (Murphy et al. 2022; Berke et al. 2022), so a sevenfold improvement, or twins out to about a kiloparsec, would test this reading.
- **Quasar absorbers against the lab:** of order +1 ppm, tracking how deep each absorber sits in its host galaxy rather than its redshift. Current quasar limits are near 1 ppm.

The Milky Way numbers need only the Galaxy's own, well-measured potential. The quasar number also needs to know how a galaxy's registered value composes with its host's, which is the drained-level question (§8). This is the question the Maxwell note leaves for the framework; known physics narrows it to two readings and makes one of them testable.

### 3.5 The reciprocal-medium duality has a known name

The paired-field synthesis (ch. 06) finds that F′ = Z⋆F, Z′ = 1/Z maps source-free solutions to solutions. This is the electric–magnetic duality of Einstein–Maxwell–dilaton theory with φ → −φ (Garfinkle, Horowitz and Strominger 1991). In GFD's terms Z → 1/Z is Φ → −Φ.

---

## 4. Maxwell on the cube, lifted to spacetime [T]

[`research/em/maxwell-on-the-cube/`](../../research/em/maxwell-on-the-cube/) puts Maxwell's four equations on the cube's four Clifford grades, Cl(3,0), and lists the lift to Cl(1,3) as its next step. The lift is standard (Hestenes' spacetime split), and here is what it gives (checks A1–A11):

- **The cube is the time leg's relative space.** With σ_k = γ_k γ₀, the cube's algebra is the even part of Cl(1,3) relative to the time leg e₀, the same leg whose acceleration is the SST's y. The cube's pseudoscalar I = σ₁σ₂σ₃ is the spacetime pseudoscalar.
- **One tetrahedron carries rotations, the other boosts.** With (+,+,+) as the scalar, TetA's three bivector corners are the rotation generators γ_iγ_j (they square to −1) and TetB's three vector corners are the boost generators γ_kγ₀ (they square to +1). **E** sits on the boosts and **B** on the rotations. The other corner convention swaps the labels, as the Maxwell note says.
- **The corner exchange is the Hodge dual, and i times it is γ⁵.** Multiplying by I sends every boost to a rotation, I² = −1, and iI = γ⁵, so (1 ± iI)/2 are the Weyl projectors. The complexified Lorentz algebra splits into two commuting sl(2,C) halves: the self-dual split behind Ashtekar's A = A⁺ ⊕ A⁻ and Plebański's formulation.
- **F = E + IB is the Riemann–Silberstein vector.** In the Pauli representation I = i, so F is E + iB, Białynicki-Birula's photon wave function.
- **The continuous duality e^{Iθ} maps free solutions to solutions** (checked on circularly polarised waves). Its conserved charge is the field's optical helicity (Calkin 1965; Deser and Teitelboim 1976).

**Why it matters.** Paper VI lists chirality (Ashtekar's split) and the SL(2,C) double cover among its routes to two tetrahedra, and the chiral-holonomy proof finds that closure of the frame is chiral. On the cube one operator, the exchange of the two tetrahedra's corners, is electric–magnetic duality, the chiral split of the Lorentz algebra and, times i, γ⁵. So GFD's chirality has a measured counterpart in electromagnetism: helicity. Matter breaks the duality (there is no magnetic charge), exactly where the Maxwell note says it does.

---

## 5. The cube as single-qubit geometry [T for the geometry, E for the reading]

The same polytopes are standard objects in quantum information (checks B1–B10):

- **The central octahedron is the stabilizer polytope.** TetA ∩ TetB = {|x| + |y| + |z| ≤ 1} (half-space proof) is exactly the convex hull of the six single-qubit stabilizer states (±x, ±y, ±z on the Bloch sphere). Its eight faces are GFD's eight half-spaces ±v_i ≤ 1.
- **The cube's corners are the magic states.** Scaled to unit length, the eight corners are the T-type magic states of Bravyi and Kitaev (2005), each sitting just above one face of the octahedron. TetA holds four of them and TetB the other four.
- **Each tetrahedron is a SIC-POVM.** Its four states overlap pairwise in 1/3, which is the forced frame's Gram entry −1/3 written on the Bloch sphere; they sum to the identity, which is the frame's closure Σ v_a = 0; and they are informationally complete.
- **The constitutive law already lives on this sphere** (EM synthesis ch. 06, the t-bit notes): σ(x) = (x − 1)/(x + 1) is the Bloch z-coordinate, and the exchange x → 1/x is the X gate.
- **Exchanging the two tetrahedra pointwise, r → −r, is antiunitary** (the spin flip). No physical evolution of a two-state system performs it, and its best physical approximation, the universal NOT of Bužek, Hillery and Werner, pulls every magic state into the central octahedron. This is a statement about two-state systems; it does not make TetB a time reversal (Rule 3).

**Why it matters.** Proof 26's first theorem is that closure needs a sufficient read. For a two-state share, the smallest complete read that treats every direction alike is a tetrahedral SIC, which is the forced frame. So the read that Proof 26 requires and the frame that the tetrad forces are, for the share, one object. It also gives the quantum-compute research a standard vocabulary: the stabilizer region (classically simulable) is the Field Origin's octahedron, and the magic lies in the spikes. That matches the t-bit note's own finding that the parity-symmetric sector is classically simulable and the exchange-breaking gates are the magic ones.

---

## 6. The magic-number gate is spin–orbit [T]

Papers XI and XIII give the magic numbers as M(n) = 2[T(n) − G(n)], tetrahedral numbers minus a Sierpiński gate G(n) = (n − 1)n/2 that starts at n = K = 4. Checks G1–G4 show this is, shell by shell, the Mayer–Jensen shell model:

- 2T(n) are exactly the closures of the three-dimensional harmonic oscillator: 2, 8, 20, 40, 70, 112, 168.
- The gate 2G = N(N + 1) is the oscillator shell's (N + 1)(N + 2) states minus its j = N + ½ intruder, 2N + 2 states, which is precisely the part spin–orbit coupling regroups.
- The gate's onset at n = K = 4 is the f shell (N = 3), where spin–orbit first moves a closure, 40 → 28.
- Both give 2, 8, 20, 28, 50, 82, 126, 184, 258.

**Why it matters.** Paper XIII presents the 20 → 28 gap as reached without spin–orbit coupling. The identity shows the gate *is* the spin–orbit regrouping, counted. That is worth stating plainly, because a referee will check it first, and it changes GFD's claim into a stronger one: a geometric reason for the regrouping and for where it begins. It also points to the isotope-sensitive term that Proof 28 shows any mass-number-only law lacks: the shell model applies the count to N and Z separately. The 6.04 MeV contrast between the tin-132 and tellurium-132 two-neutron gaps is the N = 82 closure.

---

## 7. The coupling polynomial and the strong reflection [T]

Paper A writes f(K, s) as the trace of Ω_s = I ⊕ sI ⊕ I on Λ⁴V ⊕ V ⊕ (V ⊗ V). At s = −1, Ω_s is −1 acting on the frame, (−1)^rank on each level. In field theory this is the **strong reflection PT** of Pauli and Lüders (checks H1–H4):

- 21 = f(4, +1) is the dimension of the space, 17 = f(4, 0) the dimension of its PT-even part (1 + 16), and 13 = f(4, −1) the trace of PT (1 − 4 + 16).
- −1 lies in the identity component of the complexified Lorentz group (Jost 1957). That is the connectedness of SO(4, C) the scheme proof cites, and it is why CPT is a theorem of local relativistic field theory.
- Spatial parity has det −1 and exchanges the scheme's two components, the roots. PT has det +1 and does not.

**Why it matters.** The null-rotation proof found that TetB's count of 13 needs total inversion, not spatial parity, and the bimetric-lock proof found that the lock's odd coefficients vanish by total inversion too. Both left the relation open. Known physics names the two operations and their roles: P exchanges the roots and is not a symmetry nature must keep; PT is the inversion every local relativistic field theory keeps (together with C). The open question becomes precise: how does GFD's exchange of chambers, which is P, relate to the PT character that fixes 13?

---

## 8. The drained level gates the remaining tests [O for the data, E for the reading]

The mountain-scale proof treats every drainless system exactly and leaves one level open: a galaxy as a pointer in its host, and what mass its pointer carries. Three bridges wait on that step.

- **The galaxy-scale external field effect.** Chae et al. (2020) report the external field effect in SPARC rotation curves: individually at 8–11σ in galaxies with unusually strong external fields, absent in isolated ones, and at more than 4σ statistically across 153 galaxies. In AQUAL and QUMOND it follows from the nonlinearity. GFD's net-field rule says a drainless system feels only its host's tide, but a galaxy is drained, and how the law composes at that level is not yet written. This is where GFD's rules most differ from AQUAL and QUMOND, and the data already exist.
- **The pointer reading's α predictions beyond the Milky Way** (§3.4) need to know how a galaxy's registered value composes with its host's.
- **The fourth term's cosmological role** needs the time normalisation (§3.2).

Cosmology sits next to these. AeST (Skordis and Złośnik 2021) is the relativistic MOND theory that fits the CMB and the matter power spectrum on linear scales. The SST's background is exactly GR (time-leg proof, Theorem 5), and F has no quadratic expansion at zero acceleration, so the SST's linear cosmology needs a stated prescription. Paper II's x(z) is one.

---

## 9. Vortex physics with known equations [E]

These are measured or exact vortex results that say, in equations already in use, what GFD's spiral → throat → spiral picture says in words.

- **The draining-bathtub acoustic metric** (Unruh 1981; Visser 1998). Inflow with swirl; a horizon where the inflow reaches the wave speed, so nothing returns outward across it; an ergoregion outside it where the total flow speed exceeds the wave speed. "TetB is reached only through the Field Origin" has this structure.
- **Rotational superradiance, measured in water** (Torres et al. 2017). A draining vortex amplifies waves whose pattern turns more slowly than the drain and absorbs the others: a measured way for a drain to drive or brake a pattern. The khronon proof predicts order-one corrections only for non-stationary systems such as bars, which is the case where a rotating pattern meets the drain. Any test would use the decoding-mass method (the area between the decoded and photometric mass curves).
- **The river model** (Hamilton and Lisle 2008). General relativity's own black holes written as space flowing inward with a twist, using tetrads. Near a galaxy's central black hole, the TetA side of the drain is already a vortex in GR.

---

## 10. Audit notes found while reading

1. **a₀ from horizon temperatures.** Paper IV sets T_GH = ħH/2πk_B equal to T_Unruh = ħa/2πck_B and writes a₀ = cH/2π. The equality gives **a = cH** (6.8 × 10⁻¹⁰ m/s² at H₀ = 70, about 5.7 a₀). The 2π is Milgrom's empirical coincidence, not a consequence of the temperatures. Papers II and VII (v3) also write T_GH with a stray 1/c. Coles Notes §7.1 tags the relation [D]; the temperature argument does not supply it.
2. **Coles §3.2's wave speed.** "Travel along it at c√(2 − μ)" is RAQUAL's characteristic speed, faster than light for μ < 1, one of the reasons RAQUAL was set aside. [`research/aqual/chapters/05_covariant_sst.md`](../../research/aqual/chapters/05_covariant_sst.md) correctly says not to transfer it to the SST, whose khronon does not propagate. §3.2 could carry the same scope note.
3. **The aether dictionary's G_cosmo/G_N = μ** is a local linear-response reading. The time-leg proof makes the FLRW background exactly GR (a = 0). It would help to say which applies to nucleosynthesis.
4. **The older EM suite** ([`research/em/gfd_em_sector_synthesis.md`](../../research/em/gfd_em_sector_synthesis.md)) still claims what chapter 08 of the paired-field synthesis has since withdrawn: that anomaly cancellation selects D = 3, that neutrino oscillations confirm a right-handed neutrino, that sin²θ_W = 1/4 holds at a geometric scale, and that 1/α = 137 + 1/28 is a zero-parameter derivation. Under Rule 11 these are [E]. In known physics, anomaly cancellation fixes the hypercharges for any number of colours, Witten's anomaly requires the number to be odd, and Standard Model running reaches sin²θ_W = 1/4 near 3.7 TeV (chapter 08 finds 3.68 TeV). Marking the older file as superseded would keep the folder consistent.
5. **Where the root enters the action.** Every term of the SST as written (R, F(y), F², minimally coupled matter) is even under the frame's orientation, so the action carries the TetB share but not the root itself. The root enters only through a tetrad-form term (det e R, Lemma 1 of the two-potential proof), the axial torsion (the Gram proof's Proposition 3; the two-connection note), or chiral transport. The two-connection note's first open step is where that would change. One sentence saying so, wherever "GFD keeps both roots" is said of the action, would pre-empt a referee.
6. **Einstein–Cartan.** In Einstein–Cartan–Sciama–Kibble theory the axial torsion, the part the Gram proof finds carries the root, is sourced by fermion spin and vanishes in vacuum. GFD gives torsion the TetB share in vacuum. The formalisms note already asks GFD to say how its torsion differs; the coupling of axial torsion to the Dirac axial current is the specific equation to meet.

---

## 11. A suggested order

1. **Settle the fourth term's reading** with §3's test bench. It needs only algebra and published bounds, and it is decisive.
2. **Write the Cl(1,3) lift of Maxwell on the cube** as a research note; §4 gives the expected results and the checks.
3. **State the magic-number gate as the spin–orbit regrouping** in Paper XIII's framing (§6), then build the isotope-sensitive term from per-species counts, Proof 28's target.
4. **Write the drained level** (§8). It unlocks the external-field, α and cosmology tests.
5. **A short qubit-geometry note** (§5) for the quantum-compute folder.

## What this note does not do

- It changes no proof, paper or README.
- It does not say the field is a qubit, a dilaton or a fluid. Each bridge says which known equation a GFD result already satisfies, or would have to meet.
- The numbers in §3.4 are orders of magnitude, with a Milky Way rotation speed of 230 km/s and simple halo potentials assumed.

## Reproduce

```bash
pip install numpy sympy scipy
python verify_bridges.py      # 57/57
```

Sections A–H of the script match §§3–7 and §10 above. Section F checks the formulas in §1's table (all rows but Letter 2's, which is a reading).

## Sources

- J. D. Bekenstein, Fine-structure constant: is it really a constant?, *Phys. Rev. D* 25, 1527 (1982).
- R. Lange et al., Improved limits for violations of local position invariance from atomic clock comparisons, *Phys. Rev. Lett.* 126, 011102 (2021).
- P. Touboul et al. (MICROSCOPE), Final results of the test of the equivalence principle, *Phys. Rev. Lett.* 129, 121102 (2022).
- S. Schlamminger et al., *Phys. Rev. Lett.* 100, 041101 (2008); T. A. Wagner et al., Torsion-balance tests of the weak equivalence principle, *Class. Quantum Grav.* 29, 184002 (2012).
- M. T. Murphy et al., A limit on variations in the fine-structure constant from spectra of nearby Sun-like stars, *Science* 378, 634 (2022); D. A. Berke et al., *MNRAS* (2022), arXiv:2210.08275.
- K.-H. Chae et al., Testing the strong equivalence principle: detection of the external field effect in rotationally supported galaxies, *Astrophys. J.* 904, 51 (2020).
- C. Skordis and T. Złośnik, New relativistic theory for modified Newtonian dynamics, *Phys. Rev. Lett.* 127, 161302 (2021).
- D. Hestenes, *Space-Time Algebra* (1966); C. Doran and A. Lasenby, *Geometric Algebra for Physicists* (2003).
- M. G. Calkin, *Am. J. Phys.* 33, 958 (1965); S. Deser and C. Teitelboim, *Phys. Rev. D* 13, 1592 (1976).
- I. Białynicki-Birula, Photon wave function, *Progress in Optics* 36, 245 (1996).
- D. Garfinkle, G. T. Horowitz and A. Strominger, Charged black holes in string theory, *Phys. Rev. D* 43, 3140 (1991).
- S. Bravyi and A. Kitaev, *Phys. Rev. A* 71, 022316 (2005); J. M. Renes et al., *J. Math. Phys.* 45, 2171 (2004); V. Bužek, M. Hillery and R. F. Werner, *Phys. Rev. A* 60, R2626 (1999).
- M. Goeppert Mayer, *Phys. Rev.* 75, 1969 (1949); O. Haxel, J. H. D. Jensen and H. E. Suess, *Phys. Rev.* 75, 1766 (1949).
- G. Lüders (1954); W. Pauli (1955); R. Jost, *Helv. Phys. Acta* 30, 409 (1957).
- G. W. Gibbons and S. W. Hawking, *Phys. Rev. D* 15, 2738 (1977); W. G. Unruh, *Phys. Rev. D* 14, 870 (1976).
- W. G. Unruh, *Phys. Rev. Lett.* 46, 1351 (1981); M. Visser, *Class. Quantum Grav.* 15, 1767 (1998); T. Torres et al., Rotational superradiant scattering in a vortex flow, *Nature Physics* 13, 833 (2017).
- A. J. S. Hamilton and J. P. Lisle, The river model of black holes, *Am. J. Phys.* 76, 519 (2008).
- F. W. Hehl et al., *Rev. Mod. Phys.* 48, 393 (1976).
- GFD sources: every proof in `proofs/`, [`research/em/`](../../research/em/), [`research/two-connection-dual-chamber/`](../../research/two-connection-dual-chamber/), [`research/aqual/aether-dictionary/`](../../research/aqual/aether-dictionary/), [`research/bimond-gfd/`](../../research/bimond-gfd/), [`research/formalisms-tetrad/`](../../research/formalisms-tetrad/), [`GFD_COLES_NOTES.md`](../../GFD_COLES_NOTES.md), [`llms.txt`](../../llms.txt).
