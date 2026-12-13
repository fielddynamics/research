# GP-10 · Antechamber spectral selection and the coupled junction

*What the surveyed Antechamber and its low connecting passages force in rigid-wall linear acoustics: isometries of order two only, an analytic parity-selective band of the stepped wainscot section, position-independent bounds on three-groove scattering, single-mode passages below 138.93 Hz, the exact three-subdomain Schur complement, bright and dark states at the off-axis doorway, and passivity and reciprocity along the whole chain · Great Pyramid core framework · Gravity Field Dynamics (GFD), exploratory*

`Neumann-Laplacian` `parity` `Rayleigh-bounds` `transfer-matrix` `Dirichlet-to-Neumann` `Schur-complement` `reciprocity` `proof`

[![Scripted checks](https://img.shields.io/badge/scripted_checks-31_passing-2563eb.svg)](verify_output.txt) [![Regression tests](https://img.shields.io/badge/pytest-101_passing-2563eb.svg)](results/verify_output.txt) [![Lean 4](https://img.shields.io/badge/Lean_4-not_yet_formalised-64748b.svg)](#verification) [![Figures](https://img.shields.io/badge/figures-4-0d9488.svg)](figures/) [![Research status](https://img.shields.io/badge/status-exploratory-64748b.svg)](../../CORE_FRAMEWORK.md)

The numerical tables are in [RESULTS.md](RESULTS.md); inputs and their provenance are in [SOURCES.md](SOURCES.md). Builds on [GP-4](../gp4-registration-and-coherence/), [GP-5](../gp5-two-site-transfer-bound/), [GP-7](../gp7-chamber-spectral-selection/), [GP-8](../gp8-reciprocal-resonator-matching/) and [GP-9](../gp9-grand-gallery-spectral-selection/), and carries out the junction computation that GP-9 Theorem 7 defines.

**Scope.** [T] mathematical theorems of a specified rigid-wall linear acoustic model; [N] numerical calculations on survey-informed geometry; [O] published survey dimensions; [E] proposed historical or GFD physical function. The proof does not identify acoustic parity with the GFD parity operator, and the acoustic Dirichlet-to-Neumann map is not the scalar GFD gravitational boundary operator. No new GFD constant or force law is introduced. GP-1 to GP-9 are unchanged. This is not Lean-certified.

## Setting

Homogeneous, stationary, inviscid air (sound speed c = 343 m/s, nominal) obeys (Δ + k²)p = 0, k = ω/c, with rigid walls, ∂ₙp = 0, and the time dependence exp(+iωt). The interior is the connected domain

𝒟 = Ω_GG ∪ P₁ ∪ Ω_AC ∪ P₂ ∪ Ω_KC,

joined at the apertures Γ₁ (gallery side of the Antechamber) and Γ₂ (King's Chamber doorway). The Antechamber's section, looking north, is the two-tier set

Ω_AC^⊥ = [(−w₁, w₁) × (0, h_w)] ∪ [(−w₂, w₂) × [h_w, H)],  wᵢ = Wᵢ/2, w₁ < w₂,

extruded along its north–south length L. Ω_KC is GP-7's box. The model excludes mean flow, gain, time modulation, wall elasticity and unidentified coupling.

**Inputs** (register in [SOURCES.md](SOURCES.md)). From verified rows of [`metrics/`](../../metrics/): L = 116.3 in north–south, W₂ = 65.0 in east–west above the wainscots, H = 149.35 in (Petrie §48); passage heights 46.2–48.6 in (§150); King's Chamber 412.24 × 206.12 × 230.09 in, ±0.12 in on length and width (§155). From Appendix E (Petrie §154), not yet verbatim in `metrics/`: W₁ = 41.2–41.45 in (midpoint 41.325 in used) and the east wainscot height h_w = 103.01 in. Illustrative until Petrie §§47–52 are transcribed: the passages (52.0 × 41.5 × 43.0 and 100.5 × 41.5 × 42.0 in), the three groove pairs (21.6 in wide, 4.0 in deep into each wainscot, 103.01 in high, pitch 26.8 in) and the doorway (north wall, 10.0 to 51.5 in from the east wall, floor to 42.0 in). Every result that uses an illustrative input says so.

![Section and band](figures/01_section_band.svg)

## Theorem 1 — Isometries and an analytic parity-selective band [T]

**(a)** For the idealised Antechamber, symmetric about x = 0 and about mid-length, the isometry group is contained in C₂ × C₂ = {I, R_x, R_s, R_xR_s}, with R_x(x,y,s) = (−x,y,s) and R_s(x,y,s) = (x,y,L−s). Every element has order at most two, so no isometry of order 3, 7 or 21 exists. The granite leaf near the north end breaks R_s. Unequal east and west wainscot heights would break R_x; Appendix E gives only the east height.

**Proof.** An isometry of a region maps its convex hull onto itself. The hull is the box [−w₂, w₂] × [0, H] × [0, L], whose sides 1.651, 3.793 and 2.954 m are distinct, so its isometries are the eight sign changes about its midplanes, C₂³. The reflection y ↦ H − y maps the step at h_w = 2.616 m to H − h_w = 1.177 m and so does not preserve the region. The remaining four elements form C₂ × C₂, and each is an involution. □

Rigid-wall Antechamber geometry alone therefore cannot force the cyclic Z₃ character action that [04.6](../../pyramid_portal_research/04_apparatus_engineering/04.6_antechamber_Z3_filter.md) assigns to it, as GP-7 found for the King's Chamber.

**(b)** R_x commutes with the Neumann Laplacian on Ω_AC^⊥, so each eigenspace splits into even and odd sectors (GP-9 Theorem 1). With A = ∫1, M₁ = ∫y, M₂ = ∫y², X₂ = ∫x² over the section,

$$\lambda_{e,1}\le \frac{A}{M_2-M_1^2/A},\qquad \frac{\pi^2}{W_2^2}\le\lambda_{o,1}\le\frac{A}{X_2}.$$

**Proof.** As GP-9 Theorem 2. Every horizontal slice is one interval (−w(y), w(y)) with 2w(y) ≤ W₂. For odd functions apply on almost every slice the mixed Dirichlet-at-0, Neumann-at-w(y) bound (π/(2w(y)))² ≥ (π/W₂)², then integrate in y. Test the Neumann form with the mean-zero even function y − M₁/A and the odd function x, both of unit gradient. □

**Application [T given the geometry].** A = 4.689660 m², M₁ = 9.821059 m³, M₂ = 26.452564 m⁴, X₂ = 0.693575 m⁴, so

$$f_{e,1}\le 48.7302\ \mathrm{Hz},\qquad 103.8764\ \mathrm{Hz}\le f_{o,1}\le 141.9509\ \mathrm{Hz}.$$

Every frequency strictly between **48.74 and 103.87 Hz** (lower end rounded up, upper end down) supports at least two propagating even modes, the constant mode included, and no propagating odd mode. The interval overlaps GP-9's gallery band (25.64–81.81 Hz) on 48.74–81.81 Hz. The mesh-aligned finite-volume solver converges to 41.62 and 90.60 Hz for the first two non-constant even modes and 109.94 Hz for the first odd mode (RESULTS.md), all inside the bounds.

**Necessity.** The parity split needs R_x. With the west wainscot 3 in lower than the east, every one of the first seven modes overlaps both the odd probe x and the even probe y − ȳ (each overlap at least 0.0022); in the symmetric section each mode is blind to one of them (below 10⁻¹⁴). The band's "no odd mode" statement then has no meaning.

## Theorem 2 — Three grooves: position-independent bounds, and why they are not a character projector [T]

Each groove pair cuts 4.0 in into both wainscots over their full height and is open to the room along its face. In the plane-wave model it is therefore a **widened segment** of area A + ΔA (ΔA = 2 d_g h_g = 0.5317 m²) and length b_g, not a side branch fed from one end. Write v = (p, ρcU)ᵀ, D(A,ℓ) for a uniform segment and B(Y) = [[1,0],[iY,1]] for a shunt, as in GP-9 Theorem 4. In power-normalised waves every lossless element is [[α,β],[β̄,ᾱ]] with |α|² − |β|² = 1; define its size η = arsinh|β|. For a shunt in a duct of area A, |β| = |Y|/(2A). For a segment of area ratio m, |β| = ½|m − m⁻¹||sin kℓ|.

**(a)** For any lossless cascade of such elements between matched leads, at any non-overlapping positions,

$$\mathcal R\le\tanh^2\Bigl(\sum_j\eta_j\Bigr),\qquad \mathcal T\ge\operatorname{sech}^2\Bigl(\sum_j\eta_j\Bigr).$$

**Proof.** As GP-9 Theorem 5. Uniform segments of the lead area are diagonal unitary phases. Each element has singular values e^{±ηⱼ}, the spectral norm is submultiplicative, so the product has η ≤ Σηⱼ, and with no returning wave |r| = |β|/|α| = tanh η. Unitarity gives 𝒯 = 1 − ℛ. □

**Application [N, illustrative grooves].** The bound on reflected power is 0.414% at 20 Hz and 2.38% at 50 Hz for the exact segments, so at least 97.6% of the plane-wave power passes the three grooves at 50 Hz, wherever they sit. The bound is nearly sharp here: the 480 random cascades checked reach 0.9990 of it.

**Model choice.** GP-9 modelled its slots as compliances, Y = kV. For an open-faced groove that model is not the low-frequency limit. A widened segment is a shunt compliance *plus* a reduced series inertance of the same order, and at low frequency its reflection amplitude is (2A + ΔA)/(A + ΔA) = 1.898 times the compliance-only value. The compliance figures (0.117% at 20 Hz, 0.73% at 50 Hz) are kept for comparison with GP-9 only.

**(b)** To first order in the element sizes, three equal elements at pitch d reflect in proportion to the Born sum

$$F_3(k)=\tfrac13\sum_{j=0}^{2}e^{2ijkd}=e^{2ikd}\,\frac{\sin 3kd}{3\sin kd}.$$

This is the sum of the three Z₃ characters at the phase step e^{2ikd}: it equals 1 when the step is the trivial character (kd = mπ, the Bragg condition, 251.94 Hz for the illustrative pitch) and vanishes when it is a non-trivial one (kd = π/3, 2π/3; first at 83.98 Hz). These are nulls of **reflection**: at 83.98 Hz the exact-segment transmission is 0.9999999. The transmission S₂₁ of a lossless cascade of finite elements never vanishes, since |S₂₁| ≥ sech(Σηⱼ) > 0.

So the most the grooves can do with Z₃ is to evaluate one scalar character sum as a function of frequency, weakly (part a). They do not act as the projector I − P₀ onto non-trivial sectors. That projector has rank two on a three-dimensional sector space, whereas the single-mode device acts on the two port amplitudes, and by part (a) of Theorem 1 no order-3 symmetry acts on the field. Even if some non-acoustic mechanism imposed a Z₃ lock C₃ = 1 here and a Z₇ lock C₇ = 1 in the gallery, GP-4 Theorem 4 gives C₁ = 1, full single-phase coherence rather than 21-sector registration; and suppressing the a ≡ 0 (mod 3) sector leaves GP-4 Theorem 5's aliases F₁₄(7) = F₁₄(14) = −½.

**Necessity.** The bounds need finite elements. A closed vertical stub of the groove's height would have admittance A_g tan(k h_g), unbounded at k h_g = π/2 (32.8 Hz), and there |S₂₁| → 0. That is why the stub is not used: it is a different structure from an open-faced groove.

## Theorem 3 — The low passages are single-mode bottlenecks [T]

A straight rigid rectangular passage of section W_p × H_p and length ℓ_p has transverse eigenvalues (mπ/W_p)² + (nπ/H_p)² and first nonzero cutoff f_{p,1} = c/(2 max(W_p, H_p)). Below it only the plane wave propagates, and every other mode crosses the passage with amplitude factor at most exp(−ℓ_p √((π/max(W_p, H_p))² − k²)).

**Proof.** Separation of variables in the rectangle, then the longitudinal equation of GP-9 Theorem 1 with k_j² < 0; the lowest nonzero transverse eigenvalue bounds the decay rate of all the others. □

**Application [T given Petrie §150 and the illustrative widths].** Any passage whose height and width are both at most 48.6 in = 1.2344 m, the largest passage height recorded anywhere in the pyramid, has f_{p,1} ≥ 138.93 Hz. The widths are illustrative (41.5 in) and must be checked against Petrie §47. The illustrative passages give 157.02 Hz (P₁) and 160.76 Hz (P₂). Across GP-7's 89 King's Chamber modes below 120 Hz and across GP-9's band, both passages carry only the plane wave. Across P₂ the first non-planar mode is reduced to 7.89 × 10⁻⁴ at 50 Hz and 1.55 × 10⁻³ at 81.81 Hz. The corbels' and wainscots' transverse structure reaches the King's Chamber only through the plane wave. This does not make the chambers single-mode: they are multimode above 16.38 Hz (King's Chamber) and about 25 Hz (gallery).

![Passage decay](figures/02_passage_decay.svg)

## Theorem 4 — The coupled three-subdomain secular equation [T]

For real ω away from the Dirichlet spectra of the subdomains, let Λ_GG(ω) on Γ₁ and Λ_KC(ω) on Γ₂ be the outward Dirichlet-to-Neumann maps of GP-9 Theorem 7, and let

$$\Lambda_{\rm AC}(\omega)=\begin{pmatrix}\Lambda_{11}&\Lambda_{12}\\\Lambda_{21}&\Lambda_{22}\end{pmatrix}$$

be the Antechamber's two-port map on L²(Γ₁) ⊕ L²(Γ₂).

1. **Reciprocity.** By Green's second identity all three maps are self-adjoint at real non-pole ω; in particular Λ₂₁ = Λ₁₂*.
2. **Secular equation.** A free coupled mode with traces (f₁, f₂) exists if and only if

$$\begin{pmatrix}\Lambda_{\rm GG}+\Lambda_{11}&\Lambda_{12}\\\Lambda_{21}&\Lambda_{22}+\Lambda_{\rm KC}\end{pmatrix}\begin{pmatrix}f_1\\f_2\end{pmatrix}=0.$$

3. **Antechamber load on the King's Chamber.** Where Λ_GG + Λ₁₁ is invertible, eliminating f₁ gives exactly

$$\bigl[\Lambda_{\rm KC}+\Lambda_{\rm load}\bigr]f_2=0,\qquad \Lambda_{\rm load}=\Lambda_{22}-\Lambda_{21}(\Lambda_{\rm GG}+\Lambda_{11})^{-1}\Lambda_{12}.$$

4. **Foster monotonicity.** In the Galerkin form S(λ) = (L_ΓΓ − λM_ΓΓ) − L_ΓI(L_II − λM_II)⁻¹L_IΓ, λ = ω²/c²,

$$\frac{dS}{d\lambda}=-M_{\Gamma\Gamma}-L_{\Gamma I}(L_{II}-\lambda M_{II})^{-1}M_{II}(L_{II}-\lambda M_{II})^{-1}L_{I\Gamma}\prec0$$

at every non-pole λ.
5. **Mediator bound (GP-8 §4).** Below the Antechamber's lowest interior Dirichlet eigenvalue, A = (L_II − λM_II)⁻¹ ≻ 0, and the transfer between the two apertures obeys (v₁ᵀAv₂)² ≤ (v₁ᵀAv₁)(v₂ᵀAv₂).

**Proof.** Continuity of pressure and of normal velocity (outward normals opposite) across Γ₁ and Γ₂ gives item 2, as GP-9 Theorem 7 does for one aperture; conversely a nonzero kernel vector gives a joined solution by the weak Green identity. Item 3 is block elimination. Differentiating the inverse gives item 4, and M_ΓΓ ≻ 0 with the second term ⪰ 0 gives its sign. Item 5 is Cauchy–Schwarz in the A inner product. Zero-trace modes at excluded subdomain poles need separate treatment. □

The checks build random three-subdomain graphs with the same block structure and confirm items 1–5. This verifies the algebra; the real aperture maps need a 3D computation, which is not done here.

## Theorem 5 — The off-axis doorway breaks parity and splits doublets [T for the rank-one model; D for the chamber]

Let Γ₂ = [x₁, x₂] × {y = 0} × [0, z₂] lie on the north wall near the east end. For a normalised GP-7 mode pₙ = Nₙ cos(n_xπx/L) cos(n_yπy/W) cos(n_zπz/H), Nₙ = √(ε_{n_x}ε_{n_y}ε_{n_z}/(LWH)), ε₀ = 1, ε_{m≥1} = 2, the overlap with a uniform aperture profile is exactly

$$g_n=\int_{\Gamma_2}p_n\,dS=N_n\,I_{n_x}(x_1,x_2;L)\,I_{n_z}(0,z_2;H),$$

with I₀(a,b;D) = b − a and I_m(a,b;D) = (D/mπ)[sin(mπb/D) − sin(mπa/D)].

**(a) Parity.** cos(n_yπ·0/W) = 1, so the wall position gives no y-parity selection. [x₁, x₂] is not symmetric about L/2 and [0, z₂] not about H/2, so all eight characters of GP-7's C₂³ couple, except at accidental zeros of I_{n_x} or I_{n_z}. GP-7's reflection selection rules therefore do not apply to excitation through the doorway.

**(b) Bright and dark states.** The floor-ratio pairs (2,2,k)/(4,1,k) are degenerate for every k because 412.24 = 2 × 206.12 (GP-7). Suppose the doorway load is rank one in the aperture's uniform profile, β(ω₀) ggᵀ on the doublet with g = (g_a, g_b). Then

- the **dark** state (g_b p_a − g_a p_b)/|g| has no first-order shift and no flux through Γ₂;
- the **bright** state (g_a p_a + g_b p_b)/|g| shifts by δλ = β(g_a² + g_b²).

Both modes have n_x, n_y ≥ 1 and the same n_z, so Nₙ and the z-factor cancel and |g_(2,2,k)/g_(4,1,k)| = |I₂(x₁,x₂;L)/I₄(x₁,x₂;L)| for every k: 1.5859 for the illustrative doorway.

**Proof.** The overlap integral separates. A rank-one symmetric matrix βggᵀ has eigenvalues 0 and β|g|² with eigenvectors orthogonal and parallel to g; first-order degenerate perturbation theory diagonalises the load on the doublet. □

**Status and test.** The algebra is exact [T]. That the real load is rank one is an approximation [D]: Theorem 3's evanescent passage modes are small but not zero, and the passage's plane wave is uniform across the aperture only to leading order. The survey tolerance alone (±0.12 in on length and width) allows the doublets at 73.25, 78.91, 93.86 and 114.52 Hz (k = 0 to 3) to split by up to 0.038, 0.036, 0.030 and 0.025 Hz. A measured split larger than that, with one member of each doublet strongly excited through the doorway and the other weakly, would test the reading.

![Bright and dark ratio](figures/03_bright_dark.svg)

## Theorem 6 — Passivity, reciprocity and no acoustic diode across the chain [T]

For the full rigid-wall problem on 𝒟 with linear, time-invariant, passive walls and terminations:

- **Passivity.** Sᴴ S ⪯ I, with equality when losses vanish. No segment provides gain.
- **Reciprocity.** Sᵀ = S, so |S₁₂(ω)| = |S₂₁(ω)| at every frequency. Asymmetric geometry (the granite leaf, the stepped wainscots, unequal passages) cannot make a one-way acoustic valve.
- **No frequency conversion.** A drive at ω gives a response only at ω, and GP-5's two-site coupling budget applies unchanged.

**Proof.** Reciprocity in 3D is Green's second identity for the Helmholtz operator with reciprocal (symmetric) boundary operators; passivity is the energy balance with non-negative absorption; time invariance gives the third item. In the plane-wave network each lossless element has det M = 1 and MᴴJM = J (J = [[0,1],[1,0]], flux ∝ vᴴJv). A passive conductance Y = kV − ig, g ≥ 0, has det M = 1 and MᴴJM ⪰ J for this left-from-right convention: the power entering on the left is at least the power leaving on the right. Products preserve both properties, and det M = 1 gives S₁₂ = S₂₁ in power-normalised leads. □

**Necessity.** Reversing the sign of the loss term makes the element active (‖S‖ = 1.0513 in the check). An element with det M = 1.3, as a mean flow or a moving boundary can produce, gives |S₁₂| = 1.1304 and |S₂₁| = 0.8696. Neither is present in the stated model.

**Illustration [N].** The check runs the plane-wave chain gallery → P₁ → Antechamber (three widened segments) → P₂ → King's Chamber, entering the chamber north–south, at 150 frequencies: unitary and symmetric to about 10⁻¹⁴, and passive with a damped element (up to 92.7% absorbed). The 1D chain is a physical approximation only below 16.38 Hz, the King's Chamber's first transverse cutoff; above it the transmission curve of figure 4 is an illustration of the algebra, not a predicted spectrum.

![Chain reciprocity](figures/04_chain_reciprocity.svg)

## Numerical verification [N]

The regression suite (101 pytest cases in `tests/`, recorded in `results/verify_output.txt`) covers the section moments, rectangular benchmarks against analytic Neumann eigenvalues, mass orthogonality, exact parity, mesh refinement, the parity premise, exact single-element reflection laws, the cascade bounds at random positions, the compliance-versus-segment ratio, the Born null, lossless, lossy, gain and non-reciprocal networks, passage decay, the domain decomposition and Foster sign, doorway overlaps against quadrature, the doublet ratio and dark-state flux, GP-7's count of 89 modes below 120 Hz, and the tolerance split. `results/cutoffs.csv`, `results/grooves.csv` and `results/summary.txt` hold the numerical values, and [RESULTS.md](RESULTS.md) tabulates them with their limitations. The tests corroborate the implementation and algebra; they do not replace the analytic proofs or validate the physical premises.

## What is established and what is not

**Established in the model.** The Antechamber has only order-2 isometries, so its geometry cannot force a Z₃ action. Its stepped section has an analytic band, 48.74–103.87 Hz, with at least two even modes and no odd one. Three open-faced grooves reflect at most 2.38% of the plane-wave power at 50 Hz wherever they sit; their Born response is one scalar Z₃ character sum, whose nulls are nulls of reflection. Both passages carry only the plane wave below 138.93 Hz. The three-chamber problem reduces exactly to the King's Chamber with a Schur-complement load. The off-axis doorway couples every parity class and, in the rank-one model, splits each floor-ratio doublet into a bright and a dark state. The whole chain is passive and reciprocal.

**Not established.** The actual aperture maps (no 3D solution); the passage, groove and doorway dimensions (illustrative until Petrie §§47–52 are transcribed); the west wainscot height; wall impedances; the granite leaf beyond breaking R_s; any measured spectrum. No Z₃ filter, 21-channel registration, nonlocal channel, historical intent or missing hardware is proved. Nothing here bears on the GFD constitutive law, which the net-field rule makes μ = 1 at Giza (GP-2).

## Verification

```bash
python verify_gp10_antechamber_junction.py   # 31 named checks; the last runs the 101-case pytest suite
python generate_figures.py                   # the four SVG figures and results/*.csv, summary.txt
```

The named checks recompute every number stated above independently of the test suite: the isometry argument, the moments and the three bounds (stated values are conservative roundings), the mesh-aligned cutoffs and their refinement, the parity premise, the groove bounds in both models and their application, the Born sum and null, the model-choice ratio, the passage cutoffs and decay, the secular equation with its off-spectrum control, the Foster sign and the mediator bound, the doorway overlaps, ratio and tolerance split, and the chain's passivity and reciprocity with their counterexamples. They verify the mathematics and the model's implementation, not the physical premises. Requires numpy, scipy, matplotlib and pytest. No Lean formalisation yet.
