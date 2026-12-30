# GFD measurements and validation

This supplement uses the Field Lab v3 kernel from local commit 9c78eef. Open **GFD-Metrics.html** offline. The first tab computes the two-cube experiment in JavaScript. The other tabs display measured samples from the Python calculations.

**The main finding** is that wave spreading alone cannot identify the interface. A second measurement, power received from a signed preparation, separates two models whose long-wave behavior has been matched. A second finding is a symmetry-protected line of paired bands in the periodic lattice. All quantities below use dimensionless units. Neither comparison supplies empirical calibration.

## 1. What is measurable?

| Quantity | Where to read it | Meaning and limitations |
|---|---|---|
| Squared norm and energy | Field Lab Inspector, trace | Conservation diagnostics. Small drift alone cannot guarantee an accurate trajectory. |
| Local complex amplitude, phase and power | Inspector, state JSON | A phase comparison requires occupied coordinates and a shared reference. |
| Cell power, signed power and intercell flux | Trace, Inspector | Signed power is a squared projection. Flux is a directed rate of transfer. Neither determines a loop current. |
| Individual bond weights, phase differences and currents | Session → Export interfaces | All directed tile pairs, including zero overlaps. Reverse matrix is the transpose. |
| Oriented 12-edge loop sums | Inspector, cell 0 TetB and cell 1 TetA/TetB traces | Only these specified cycles are tested. Zero sums allow local flow. |
| Peak vacancy radius | Refined trace | Diagnostic for proximity to the singularity if the vacancy term is active. |
| Energy bands, degeneracies, curvature and direct gaps | Periodic supplement, spectrum.csv and controls.csv | Properties of the spatially periodic linear extension. A gap at one wave vector need not be a global gap. |
| Lowest-band power fraction, packet center, width and shape discrepancy | Packet preparation tab and launch.csv | Measure how a chosen input projects onto the long-wave mode and how the whole profile evolves. |
| Geometric phase, transverse splitting and gap response | Band crossing tab, loops.csv, cuts.csv and line.csv | Diagnostics of eigenvectors and their symmetry. These calculations do not assign particle identities. |

The finite pair has 264 complex amplitudes. The periodic calculation uses two sites per primitive cell, also 264 amplitudes, with all four bond directions repeated. They have different boundary conditions. Throughout this study the depth and nonlinear terms are off. Unless specified, the resolved law uses unit hopping. The underlying microscopic equation already assumes complex Hamiltonian dynamics.

## 2. Fit one measurement and predict others

We extracted the four signed port blocks from the five-cell star. For each interface let the energy of the lowest band near zero momentum be E(k) = E(0) + D|k|² + O(|k|⁴). The band is isolated there. Symmetry makes the quadratic term isotropic. We computed D using eigenvector perturbation theory and checked it against finite differences along three directions. The discrepancy was below 5 × 10⁻¹⁰ for the three parameter choices below. The full spectrum at two wave vectors also agreed with an independent cell and port reconstruction in a different Bloch gauge.

Only D was used to tune the uniform coupling. The first row's coupling and the resolved geometry were held fixed. All transfer percentages refer to a pair, source in cell 0, receiver empty, time 1, reported as a fraction of total squared norm.

| Metric | Resolved κ = 1 | Uniform κ = 1 | Uniform κ = 1.22567321 |
|---|---:|---:|---:|
| D | 0.10012429 | 0.08719819 | 0.10012429 |
| First gap at zero momentum | 0.673005 | 0.532362 | 0.569908 |
| Lowest energy change from X to W | 0.00262075 | 0.00000377 | 0.00000632 |
| Opposite signed chambers | 3.51281% | 0% | 0% |
| Port contrast | 10.62605% | 1.62243% | 2.40309% |
| Scalar origin | 1.91143% | 0.63243% | 0.93263% |

The ideal signed input has zero mean in every parent patch. The uniform interface annihilates it, and the local Hamiltonian preserves the signed orbit. Its exact receiving power is zero at all times in this linear model. The resolved interface transmits the child contrasts. Independent real symmetric exponentiation confirmed the time-1 results for all four ports to within 10⁻¹⁰ percentage points. The three inputs use the engine's opposite, bridge and origin settings.

### Preparation tolerance

Let v be the ideal unit signed preparation and let the actual normalized state have fraction ε of its squared norm orthogonal to v. Up to a common phase, write it as √(1−ε) v + √ε w with w orthogonal and normalized. Unitary evolution preserves each norm, and projection onto the receiver cannot increase it. If the ideal resolved receiving fraction is p, the triangle inequality gives

    resolved ≥ max(0, √((1−ε)p) − √ε)²
    uniform  ≤ ε.

For p = 0.03512813473 the bounds are disjoint if ε < p/(4+p) ≈ 0.87056%. At 0.50% contamination the lower and upper bounds are **1.35129%** and **0.50%**. That leaves a 0.85129 percentage point separation. For a symmetric additive readout error alone the two intervals remain disjoint below 0.42564 percentage points per measurement. This calculation excludes coupling errors, timing errors, loss and nonlinear changes to the Hamiltonian. The slider changes the bounds, leaving the ideal curves intact.

## 3. When is a free-particle envelope useful?

The coefficient D sets the effective mass 1/(2D) under the convention ℏ = 1. For resolved coupling κ = 0.95, 1 and 1.05 that mass is respectively 5.1481, 4.9938 and 4.8533. Proximity to five at unit coupling does not establish quantization. Along the edge, face diagonal and body diagonal, the largest relative error of the quadratic energy shift was 0.903% at |k| = 0.30 and 1.241% at 0.35. Those are sampled directions, not a bound over all directions.

We propagated a broad nominal width-8 Gaussian varying along x, constant in the transverse directions. For the ordinary input tests the local pattern was repeated under the envelope on both sublattices. Each wave number was expanded in the full 264-dimensional eigenbasis. An additional reference preparation follows the lowest eigenvector separately at every wave number. A simpler alternative uses just the eigenvector at zero momentum, Γ, repeated throughout space. Its 264 real coefficients are in gamma_resolved.csv.

At time 360 the same nominal free-envelope prediction is **9.18152**. Its accuracy depends strongly on the input.

| Pattern under the envelope | Initial lowest-band share | Final measured width | Total variation from the reference |
|---|---:|---:|---:|
| Exact band | 100% | 9.18467 | 0.000138 |
| Fixed Γ | 99.9660% | 9.19351 | 0.000577 |
| All tiles equal, origins empty | 61.6645% | 8.77601 | 0.02414 |
| Scalar Field Origin | 3.9055% | 8.38561 | 0.05117 |
| TetB contrast | 0.000000259% | 11.33661 | 0.08026 |
| Single tile | 0.9133% | 19.49139 | 0.10837 |

The fixed pattern is computed from the model. These results do not show that a localized source autonomously prepares it. Width is the square root of the position variance about the measured center. Total variation is half the sum of absolute differences between measured plane power and the continuum Gaussian sampled at unit spacing. Profiles were checked at times 0, 30, 90, 180 and 360. Doubling the periodic domain from 512 to 1,024 planes changed all measured widths by less than 10⁻⁸. The exact-band results also reproduced the earlier 384-plane measurements at the common times. Agreement of a single width can conceal a different profile.

## 4. Why pairs of bands meet

Take global axes shared by the cells. Let H(k) be the 264-dimensional Bloch Hamiltonian with identical diagonal cell blocks and off-diagonal C(k) = Σᵢ Mᵢ exp(i k·sᵢ). The four sign triples sᵢ are the TetA directions. On the line k = (π/2, q, 0), the model has a symmetry forcing **every eigenvalue to have even multiplicity**.

1. A half-turn about y acts on each of the three tile digits by XOR 2. It reverses the x and z polar origin components. Its matrix R permutes the four bond directions and rotates k to (−π/2, q, 0). The difference in k changes the sign of every bond phase since every x displacement is ±1.
2. Multiplying the second sublattice by −1 gives Z. The real involution U = ZR therefore commutes with H(k) on the whole line.
3. Let P exchange both sublattices and both chambers, reversing the three polar origin components. The antiunitary transformation P followed by complex conjugation commutes with H(k). It anticommutes with U because the sublattice exchange reverses Z.
4. A simultaneous eigenvector of H and U with U eigenvalue +1 maps to an orthogonal eigenvector at the same energy with U eigenvalue −1, and conversely. The proof uses no spin degree of freedom.

The verifier checks these identities on the individual port blocks after multiplication by 36 to clear denominators, for both interface laws. At 18 sampled points on X–W the largest disagreement inside a sorted pair was below 3.3 × 10⁻¹⁴. X = (π/2,0,0), W = (π/2,π/4,0).

For the resolved lowest two bands at q = 0.36, the gap opens to first order across the line with slopes 0.49396 along x and 0.15872 along z. It stays closed along y. All slopes refer to the separation of two eigenvalues. Adding a diagnostic offset +0.01 on one sublattice and −0.01 on the other breaks the exchange symmetry and produces a gap of 0.012067 at that point.

A circular loop in the transverse plane around the line gives a Berry phase of π modulo 2π. The same loop shifted by three radii along x gives zero. The numerical phase is the argument of the product of normalized overlaps of consecutive lowest-band eigenvectors, including the closing link. Two radii, 0.025 and 0.05, and 32 or 64 samples were tested. The minimum separation on those sampled paths exceeded 0.0038. Both interface laws have this behavior.

At Γ, X, L = (π/4,π/4,π/4) and W we examined every degenerate group. The projected first derivatives, after subtracting the common velocity, span at most two independent directions there. At Γ all first-order splitting vanishes. The line crossing is distinct from an isolated three-dimensional isotropic light cone. The scan leaves other momenta open. A geometric phase of π does not by itself establish physical spin, particle statistics or electromagnetism.

## 5. Next discriminating experiments

1. **Measure the interface independently.** Use the same cell normalization and time convention. Set the hopping from a long-wave measurement only. With that setting locked, compare the three held-out receiving powers above at multiple times and on all four orientations. Quantify timing, launch purity, loss and channel imbalance. An independent physical realization or data source is necessary to move beyond self-consistency.
2. **Test sensitivity to broken symmetry.** Vary the sublattice offset and individual bond strengths separately. Track the line position, the gap and the linked versus offset geometric phase. A gap at one fixed momentum may also mean the crossing moved. Scan its neighborhood before concluding the line disappeared.
3. **Test the reach of the continuum law.** Use a localized three-dimensional packet, vary its width and carrier direction, and record band occupancy, center, covariance and full-profile error. Keep the same D. The present packets are transversely uniform.
4. **Separate possible force laws from one-body propagation.** A localized source and a weak probe need a specified interaction. Compare the probe with and without the source, subtract independent evolution and test distance scaling with multiple box sizes. Linear superposition alone provides no probe deflection through a source-dependent potential. The present tests establish no gravitational force or light speed.

## Reproduce

Use Node 20+ and Python 3.10+ with NumPy and SciPy, from this directory. Allow several minutes depending on CPU.

    python -B checks.py
    python -B launch.py
    python -B verify.py
    python -B build.py

The optional browser test uses Playwright and Chromium. Set CHROMIUM if needed and run python -B browser_test.py. The template becomes runnable only after the build substitutes data and the kernel. The bundled GFD-Metrics.html is ready to open.

The release includes engine.js and the audited interface_weights.csv from Field Lab v3, the original GFD64 local model in reference.py, and the previous packet results for regression checks. The engine controls use a pair with unit coupling or the calibrated uniform value. The periodic calculation uses the same four port blocks. All numerical comparisons use double precision. Tiny nonzero results below numerical resolution should not be interpreted as weak physical signals.
