# GP-10 · Antechamber spectral selection and the coupled Gallery–Antechamber–King's Chamber junction

*What the surveyed Antechamber and its low connecting passages force in rigid-wall linear acoustics: reflection symmetry without Z₃ spatial order, an analytic parity-selective band of the stepped wainscot section, passive three-groove scattering against Z₃ character projection, single-mode passage bottlenecks below 138.9 Hz, the exact three-subdomain Dirichlet-to-Neumann Schur complement, bright/dark splitting of GP-7's chamber degeneracies at the off-axis doorway, and passivity and reciprocity across the whole chain · Great Pyramid core framework · Gravity Field Dynamics (GFD), exploratory*

`Neumann-Laplacian` `parity` `Rayleigh-bounds` `transfer-matrix` `Dirichlet-to-Neumann` `Schur-complement` `reciprocity` `proof`

[![Scripted checks](https://img.shields.io/badge/scripted_checks-10_passing-2563eb.svg)](verify_output.txt) [![Lean 4](https://img.shields.io/badge/Lean_4-not_yet_formalised-64748b.svg)](#verification) [![Figures](https://img.shields.io/badge/figures-4-0d9488.svg)](figures/) [![Research status](https://img.shields.io/badge/status-exploratory-64748b.svg)](../../CORE_FRAMEWORK.md)

Inputs and their provenance are in [SOURCES.md](SOURCES.md). Builds on [GP-4](../gp4-registration-and-coherence/), [GP-5](../gp5-two-site-transfer-bound/), [GP-6](../gp6-structural-boundary-response/), [GP-7](../gp7-chamber-spectral-selection/), [GP-8](../gp8-reciprocal-resonator-matching/) and [GP-9](../gp9-grand-gallery-spectral-selection/). GP-1 to GP-9 are unchanged.

**Scope.** [T] mathematical theorem of the specified rigid-wall linear acoustic model; [N] numerical evaluation on survey-informed geometry; [O] published Petrie (1883) survey measurements; [E] proposed GFD or historical interpretation. No new GFD constant, hidden coupling or non-reciprocal element is introduced. The proof does not identify acoustic parity with the GFD parity operator, and the acoustic Dirichlet-to-Neumann map is not the scalar GFD gravitational boundary operator. Not Lean-certified.

## Inputs

Every input is one of three kinds (full register in [SOURCES.md](SOURCES.md)):

- **Verified rows** of [`metrics/METRICS.md`](../../metrics/METRICS.md) (Tier P): Antechamber length 116.3 in (N–S), breadth above the wainscots 65.0 in (E–W), height 149.35 in (Petrie §48); passage heights 46.2–48.6 in (§150); King's Chamber 412.24 × 206.12 × 230.09 in (§155); the cubit 20.632 in (§52). The Grand Gallery's ideal area (318/7)a² and length 88a are GP-9's.
- **Appendix E rows** ([`E_petrie_measurements.md`](../../pyramid_portal_research/99_appendices/E_petrie_measurements.md), Petrie §154), not yet in `metrics/dataset.py`: breadth between the wainscots 41.2–41.45 in (midpoint 41.325 in used), east wainscot height 103.01 in.
- **Illustrative defaults**, pending verbatim transcription of Petrie §§47–52: the two low passages (52.0 × 41.5 × 43.0 in and 100.5 × 41.5 × 42.0 in), the groove pairs (21.6 × 4.0 × 103.0 in, spacing 26.8 in), and the King's Chamber doorway at 10.0 in from the east end of the north wall. Every result that uses them is marked as illustrative.

**Axis correction.** [04.6](../../pyramid_portal_research/04_apparatus_engineering/04.6_antechamber_Z3_filter.md) gives the Antechamber as ~2.85 m E–W by ~1.04 m N–S. Petrie (§48, §154) has the length N–S (116.3 in = 2.954 m) and the breadth E–W (65.0 in = 1.651 m above the wainscots, 41.2–41.45 in ≈ 1.05 m between them). The 1.04 m is the breadth between the wainscots, not a N–S width.

## Setting

Homogeneous, stationary, inviscid air (density ρ, sound speed c = 343 m/s, nominal) obeys (Δ + k²)p = 0, k = ω/c, with rigid walls, ∂ₙp = 0. The interior is

𝒟 = Ω_GG ∪ P₁ ∪ Ω_AC ∪ P₂ ∪ Ω_KC,

joined at the apertures Γ₁ (gallery side of the Antechamber) and Γ₂ (King's Chamber doorway). The Antechamber section is the two-tier set Ω_AC^⊥ = [(−w₁, w₁) × (0, h_w)] ∪ [(−w₂, w₂) × [h_w, H_AC)], wᵢ = Wᵢ/2, w₁ < w₂, extruded along the N–S length. Ω_KC is GP-7's box. The model excludes mean flow, gain, time modulation, wall elasticity and unidentified coupling.

![Section and band](figures/01_section_band.svg)

## Theorem 1 — Isometries and an analytic parity-selective band [T]

**(a) No spatial Z₃.** For the idealised Antechamber, symmetric about x = 0 and about its mid-length, the Euclidean isometry group is contained in C₂ × C₂ = {I, R_x, R_s, R_xR_s}, with R_x(x,y,s) = (−x,y,s) and R_s(x,y,s) = (x,y,L_AC−s). The granite leaf at the north end breaks R_s; a difference between the east and west wainscot heights (Appendix E notes one; the west value is not yet transcribed) would break R_x as well. Every element satisfies g² = I, so no isometry of order 3, 7 or 21 exists. Rigid-wall Antechamber geometry alone therefore cannot force the cyclic Z₃ character action assumed in 04.6, as GP-7 found for the King's Chamber.

**Proof.** The section is not symmetric under y ↦ H − y (the tiers differ) and the box is not cubic, so the only candidate isometries are the two midplane reflections and their product. Each is an involution. □

**(b) Band.** R_x commutes with the Neumann Laplacian on Ω_AC^⊥, so every eigenspace splits into even and odd sectors. Let A = ∫1, M₁ = ∫y, M₂ = ∫y², X₂ = ∫x² over the section. Then

$$\lambda_{e,1}\le \frac{A}{M_2-M_1^2/A},\qquad \frac{\pi^2}{W_2^2}\le\lambda_{o,1}\le\frac{A}{X_2}.$$

**Proof.** As GP-9 Theorem 2: for odd functions apply on almost every horizontal slice the mixed Dirichlet-at-0, Neumann-at-w(y) bound (π/(2w(y)))² ≥ (π/W₂)²; test the Neumann form with the mean-zero even function y − M₁/A and the odd function x, both of unit gradient. □

**Application [T given the geometry].** With W₂ = 1.6510 m, W₁ = 1.04966 m, h_w = 2.61645 m, H_AC = 3.79349 m:

$$f_{e,1}\le 48.7302\ \mathrm{Hz},\qquad 103.8764\ \mathrm{Hz}\le f_{o,1}\le 141.9509\ \mathrm{Hz}.$$

Every frequency strictly between **48.74 and 103.87 Hz** (conservative rounding: the lower end rounded up, the upper end down) supports at least two propagating even modes, the constant mode included, and no propagating odd mode. The finite-volume solver (48 × 72 cells) gives 41.45 and 90.41 Hz for the first two non-constant even modes and 109.91 Hz for the first odd mode, inside the bounds. The band overlaps GP-9's gallery band (25.64–81.81 Hz) between 48.74 and 81.81 Hz.

## Theorem 2 — Passive three-groove scattering versus Z₃ character projection [T]

Model the three portcullis groove pairs as lossless side-branch shunts B(Yⱼ) = [[1, 0], [iYⱼ, 1]] on a uniform duct of effective area A_eff, separated by segments D(A_eff, ℓⱼ) (GP-9 Theorem 4). Yⱼ = kVⱼ for small compliances, or Yⱼ = A_g tan(k h_g) for a closed vertical stub of area A_g and height h_g, away from its poles.

**(a) Passivity and a position-independent bound.** M₃ = D₄B(Y₃)D₃B(Y₂)D₂B(Y₁)D₁ has det M₃ = 1 and M₃†JM₃ = J, J = [[0,1],[1,0]]. In power-normalised leads the scattering matrix is unitary and symmetric, and for any non-overlapping positions on a matched duct

$$\mathcal R\le\tanh^2\Bigl(\sum_{j=1}^{3}\operatorname{arsinh}\frac{|Y_j|}{2A_{\rm eff}}\Bigr).$$

**Proof.** As GP-9 Theorem 5, with kVⱼ replaced by the real admittance Yⱼ: each shunt is a pseudo-unitary matrix with off-diagonal modulus |Yⱼ|/(2A), singular values e^{±ηⱼ}, and the spectral norm is submultiplicative. □ The bound reaches 0.9985 of its value in the 390 random cascades checked, so it is close to sharp here.

**(b) Not a character projector.** A passive single-mode two-port has a scalar transmission S₂₁(ω), analytic away from stub poles. Its zeros are isolated frequencies — stub quarter-wave poles k h_g = (m + ½)π, or the nulls k d = π/3, 2π/3 of the three-element Born factor

$$F_3(k)=e^{2ikd}\,\frac{\sin 3kd}{3\sin kd}$$

— and not a rank-2 orthogonal projection I − P₀ on a three-sector state space. Even if some non-acoustic mechanism imposed a Z₃ lock C₃ = 1 here and a Z₇ lock C₇ = 1 in the gallery, GP-4 Theorem 4 gives C₃ = C₇ = 1 ⇒ C₁ = 1, full single-phase coherence rather than 21-sector registration; and suppressing the a ≡ 0 (mod 3) sector leaves GP-4 Theorem 5's aliases F₁₄(7) = F₁₄(14) = −½.

## Theorem 3 — The low passages are single-mode bottlenecks [T]

A straight rigid rectangular passage of section W_p × H_p and length ℓ_p has transverse eigenvalues (mπ/W_p)² + (nπ/H_p)² and lowest nonzero cutoff f_{p,1} = c/(2 max(W_p, H_p)). Below f_{p,1} only the plane wave propagates, and every non-planar mode crosses the passage with amplitude factor at most

$$\exp\Bigl(-\ell_p\sqrt{(\pi/\max(W_p,H_p))^2-k^2}\Bigr).$$

**Proof.** Separation of variables in the rectangle, then the longitudinal ODE of GP-9 Theorem 1 with k_j² < 0. □

**Application [T given Petrie §150].** Taking the largest passage height recorded anywhere in the pyramid, 48.6 in = 1.2344 m, f_{p,1} ≥ 343/(2 × 1.2344) = 138.93 Hz for any passage no wider than it. The illustrative passages give 157.02 Hz (P₁, 43.0 in) and 160.76 Hz (P₂, 42.0 in). So across GP-7's 89 King's Chamber modes below 120 Hz and across GP-9's band, both passages carry only the plane wave. Across the illustrative P₂ (2.553 m) the first non-planar mode is reduced to 7.9 × 10⁻⁴ at 50 Hz and 1.55 × 10⁻³ at 81.8 Hz. Higher transverse structure of the corbels or the wainscots does not reach the King's Chamber except through the plane wave.

![Passage decay](figures/02_passage_decay.svg)

## Theorem 4 — The coupled three-subdomain secular equation [T]

For real ω away from the Dirichlet spectra of the subdomains, let Λ_GG(ω) on Γ₁ and Λ_KC(ω) on Γ₂ be the outward Dirichlet-to-Neumann maps, and

$$\Lambda_{\rm AC}(\omega)=\begin{pmatrix}\Lambda_{11}&\Lambda_{12}\\\Lambda_{21}&\Lambda_{22}\end{pmatrix}$$

the Antechamber's two-port map on L²(Γ₁) ⊕ L²(Γ₂).

- **Reciprocity.** By Green's second identity all three maps are self-adjoint at real non-pole ω; in particular Λ₂₁ = Λ₁₂*.
- **Secular equation.** Continuity of pressure and normal velocity across Γ₁ and Γ₂ (GP-9 Theorem 7) holds for a free coupled mode with traces (f₁, f₂) if and only if

$$\begin{pmatrix}\Lambda_{\rm GG}+\Lambda_{11}&\Lambda_{12}\\\Lambda_{21}&\Lambda_{22}+\Lambda_{\rm KC}\end{pmatrix}\begin{pmatrix}f_1\\f_2\end{pmatrix}=0.$$

- **Antechamber loading on the King's Chamber.** Where Λ_GG + Λ₁₁ is invertible, eliminating f₁ gives exactly

$$\bigl[\Lambda_{\rm KC}+\Lambda_{\rm load}\bigr]f_2=0,\qquad \Lambda_{\rm load}=\Lambda_{22}-\Lambda_{21}(\Lambda_{\rm GG}+\Lambda_{11})^{-1}\Lambda_{12}.$$

- **Foster monotonicity.** In the weak (Galerkin) form S(λ) = (L_ΓΓ − λM_ΓΓ) − L_ΓI(L_II − λM_II)⁻¹L_IΓ, λ = ω²/c²,

$$\frac{dS}{d\lambda}=-M_{\Gamma\Gamma}-L_{\Gamma I}(L_{II}-\lambda M_{II})^{-1}M_{II}(L_{II}-\lambda M_{II})^{-1}L_{I\Gamma}\prec0$$

at every non-pole λ.
- **Mediator bound (GP-8 §4).** Below the lowest interior Dirichlet eigenvalue of the Antechamber, A = (L_II − λM_II)⁻¹ ≻ 0, and the cross-aperture transfer obeys (v₁ᵀAv₂)² ≤ (v₁ᵀAv₁)(v₂ᵀAv₂).

**Proof.** Standard domain decomposition: the joined weak form is the sum of the subdomain forms, and elimination of interior unknowns is a Schur complement. Differentiating the inverse gives the Foster formula, and M_ΓΓ ≻ 0 with the second term ⪰ 0 gives the sign. Cauchy–Schwarz in the A inner product gives the bound. □

The check builds a random three-subdomain graph, confirms the reduced secular matrix is singular (relative smallest singular value 2 × 10⁻⁸) at six global eigenvalues and regular between them (0.645), and confirms the sign of dS/dλ. That verifies the algebra, not a computation of the real aperture maps, which needs a 3D model.

## Theorem 5 — The off-axis doorway breaks parity and splits doublets [T for the rank-one model; application D]

Let Γ₂ = [x₁, x₂] × {y = 0} × [0, H_p2] lie on the north wall near the east end. For a normalised GP-7 mode pₙ = Nₙ cos(n_xπx/L) cos(n_yπy/W) cos(n_zπz/H), Nₙ = √(ε_{n_x}ε_{n_y}ε_{n_z}/(LWH)), the monopole overlap is exactly

$$g_n=\int_{\Gamma_2}p_n\,dS=N_n\,I_{n_x}(x_1,x_2;L)\,I_{n_z}(0,H_{p2};H),$$

with I₀(a,b;D) = b − a and I_m(a,b;D) = (D/mπ)[sin(mπb/D) − sin(mπa/D)].

**(a) Parity breaking.** cos(n_yπ·0/W) = 1, so the wall position gives no y-parity selection. [x₁, x₂] is not symmetric about L/2 and [0, H_p2] not about H/2, so x- and z-parities are broken as well: all eight characters of GP-7's C₂³ couple, except at accidental zeros of I_{n_x} or I_{n_z}.

**(b) Bright and dark states.** Let {p_a, p_b} be a degenerate GP-7 doublet; the floor-ratio pairs (2,2,k)/(4,1,k) survive the survey for every k because 412.24 = 2 × 206.12. If, by Theorem 3, the passage carries only the plane wave and the loading is taken as rank one in the aperture's uniform profile, its restriction to the doublet is β(ω₀) g gᵀ with g = (g_a, g_b). Its eigenstates are

- **dark**, ψ_dark = (g_b p_a − g_a p_b)/|g|: no first-order shift and no monopole flux through Γ₂;
- **bright**, ψ_bright = (g_a p_a + g_b p_b)/|g|: shift δλ = β(g_a² + g_b²).

Because n_x, n_y ≥ 1 in both modes, Nₙ and the z-factor are equal for (2,2,k) and (4,1,k), so |g_(2,2,k)/g_(4,1,k)| = |I₂(x₁,x₂;L)/I₄(x₁,x₂;L)| for every k. For the illustrative doorway (10.0 to 51.5 in from the east wall) the ratio is 1.5859.

**Status.** The rank-one algebra is exact [T]. That the real doorway loading is rank one is an approximation: the evanescent passage modes of Theorem 3 are small but not zero, and the aperture's plane-wave profile is uniform only to leading order. So the splitting of the real chamber is [D]. A measured split of a floor-ratio doublet would test it.

![Bright/dark ratio](figures/03_bright_dark.svg)

## Theorem 6 — Passivity, reciprocity and no acoustic diode across the chain [T]

For any linear cascade of lossless or passively damped rigid-wall segments, expansions, contractions and side-branch recesses joining the gallery, P₁, the Antechamber (grooves and granite leaf included), P₂ and the King's Chamber:

- **Passivity.** S_tot†S_tot ⪯ I, with equality when losses vanish. No segment provides gain.
- **Reciprocity.** S_totᵀ = S_tot, so |S₁₂(ω)| = |S₂₁(ω)| at every frequency. Asymmetric geometry (the leaf, the stepped wainscots, unequal passages) cannot make a one-way acoustic diode or reverse-blocking valve in stationary linear acoustics.
- **No frequency conversion.** Monochromatic drive at ω gives response only at ω; GP-5's two-site coupling budget applies unchanged.

**Proof.** Every element has det = 1 and preserves J (lossless) or satisfies M†JM ⪯ J with a passive conductance (Re(iY) ≥ 0, i.e. Y = kV − ig, g ≥ 0, in this convention). Products preserve both. Reciprocity follows from det M = 1, linearity and time invariance from the model. □

The check runs the full chain at 100 frequencies (unitarity and reciprocity errors ≈ 10⁻¹⁴) and a damped groove (largest singular value 1, up to 9.5% of power absorbed).

![Chain transmission](figures/04_chain_transmission.svg)

## What is established and what is not

**Established in the model.** The Antechamber's section has an analytic band, 48.74–103.87 Hz, with at least two even modes and no odd one. The geometry has only order-2 isometries, so it cannot force a Z₃ action. Three passive grooves give a scalar transmission with isolated zeros, not a character projector, and their reflection is bounded wherever they sit. Both passages carry only the plane wave below 138.9 Hz. The three-chamber coupled problem reduces exactly to the King's Chamber with a Schur-complement load. An off-axis doorway couples every parity class and splits each degenerate doublet into a bright and a dark state. The whole chain is passive and reciprocal.

**Not established.** The actual aperture maps (no 3D solution), the passage and groove dimensions (illustrative until Petrie §§47–52 are transcribed), wall impedances, the leaf's effect beyond breaking R_s, the west wainscot height, or any measured spectrum. No Z₃ filter, 21-channel registration, nonlocal channel, historical intent or missing hardware is proved, and nothing here bears on the GFD constitutive law, which the net-field rule makes μ = 1 at Giza (GP-2).

## Verification

```bash
python verify_gp10_antechamber_junction.py   # 10 named checks, ~1 s
python generate_figures.py                   # the four SVG figures
```

| Check | Theorem | What it recomputes |
|---|---|---|
| 01 | 1(a) | element orders of C₂ × C₂ (1, 2, 2, 2) |
| 02 | 1(b) | exact section moments against 64-point Gauss–Legendre; the three bounds |
| 03 | 1(b) | finite-volume Neumann modes, parity classification, bounds respected |
| 04 | 2(a) | det, J-unitarity, S unitarity and symmetry, reflection bound on 390 cascades |
| 05 | 2(b) | Born nulls, isolated zeros of S₂₁, rank of I − P₀, GP-4 aliases |
| 06 | 3 | passage cutoffs and evanescent factors |
| 07 | 4 | secular singularity, off-spectrum control, Foster sign, Cauchy–Schwarz |
| 08 | 5(a) | closed-form overlap against quadrature; all parities couple |
| 09 | 5(b) | doublet degeneracy, dark and bright eigenpairs, k-independence of the ratio |
| 10 | 6 | full-chain unitarity and reciprocity; damped element passive |

The checks verify the mathematics and its implementation, not the physical premises. Requires numpy and scipy (matplotlib for the figures). No Lean formalisation yet.
