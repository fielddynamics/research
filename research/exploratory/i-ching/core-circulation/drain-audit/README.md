# TIME, spatial winding and the drain hypothesis

This is a separate exploratory audit using the Study 36 source at c62b0f7. See [the engine archive](https://github.com/fielddynamics/research/tree/0bbe2205855ad8dff7e9b822d5f5fa1b073569e8/research/exploratory/i-ching/gfd-engine). The analytical gate-only cubic lattice and simulated resolved diamond lattice have different interface operators.

## Main result

On the selected 12-cell circuit the measured winding W of the scalar TIME projection satisfies W = −m modulo 3 for a pure global rotation character ζ^m in the stored circuit order. This holds in all 1,181 unambiguous samples out of 1,200 for both positive and negative preparations in 41 cells, and all 1,181 unambiguous samples for the positive preparation in 83 cells. The imposed sign of the launch determines the congruence class. It does not specify a unique integer or sustain a drain.

| Initial field | Cells | Contact | Co-rotating core samples | Directed circuit samples | Also inward with positive waist |
|---|---:|---|---:|---:|---:|
| Positive | 41 | On | 1200 | 79 | 10 |
| Negative | 41 | On | 1200 | 79 | 10 |
| Positive | 83 | On | 1200 | 26 | 0 |
| Positive | 41 | Off | 1200 | 63 | 0 |
| Positive | 83 | Off | 1200 | 16 | 0 |
| Incoming symmetric | 41 | On | 0 | 0 | 0 |
| Incoming symmetric with −1 shift | 41 | On | 0 | 0 | 0 |

The 41-cell positive run has 74 directed samples against route order and five along it. Reflection exchanges these counts. The first directed sample shifts from 14.92 to 16.02 on increasing the depth. The time series are correlated, not independent trials. Net inflow measures power accumulating in the central cell. It does not establish loss, steady transport or the path of a parcel through the core. Direct chamber bonds remain active.

## Winding proof

The engine carries both the spatial sites and their internal coordinates by the same physical 120° rotation. The site permutation advances four vertices in the selected circuit. This loop projects to one negative turn around [111]. For the active convention R x = ζ^m x, the invariant read F_j = ⟨g111,x_A(j)⟩ obeys F_(j+4) = ζ^(−m) F_j. This follows by equivariance of the real links and nonlinear pair law, global phase covariance, and uniqueness. The center is fixed, so for m = ±1 its F vanishes identically. Adding a central detuning δ |g111⟩⟨g111| in A has exactly zero effect on this pure trajectory.

For a nonzero read along the circuit with no ambiguous phase steps, the four-step phase sum is −2πm/3 + 2πk. The same four phase increments repeat three times. Thus W = −m + 3k. For positive launch the observed values were −4, −1, 2 and 5. The chosen orientation and active convention affect the signs. The winding is of a projected complex amplitude in the fixed real basis. It can change as an amplitude crosses zero or a phase increment crosses its branch cut. It is distinct from transport holonomy and from the direction of the total link currents.

## Gate-only model

Use ζ = exp(2πi/3) and the real Study 35 target frame Y. Set Z = (Rᵀ − R)Y/√3, M = Y Zᵀ + Z Yᵀ and U(a) = exp(i a M). The real frame includes exchange-odd combinations for paired labels. U(a) fixes every gate and maps Y to Y cos a + i Z sin a. It commutes with σ and extended parity. The two-chamber chiral hybrid is the conjugate by the doubled U of the standing hybrid. The grade, throat, detuning, and every gate-only hopping are unchanged by this transformation. Even distinct static choices of a by site drop out of the link transport since all U fix the gates. Gate-only nonlinearities respect the same change of variables. For identical gate initial data there is no chirality-dependent gate current in this idealization. This also explains invariance of the isolated equal-coupling gate determinant. Adding hopping, detuning or nonlinear dynamics does not generally preserve the isolated return formula. A nonlinear flow would require a specified linearization and observable.

R is the internal order-three rotation. The cycle σ permutes coordinate positions. Its action on a pure R sector is not fixed by the R eigenvalue. Even assigning three scalar step phases of 2π/3 gives a unit loop product. A Berry twist needs a derived connection and gauge-invariant loop calculation. In the resolved model the geometric link maps act on the actual tiles and the gate-only change-of-basis argument no longer applies.

## TIME coupling

Write g_q = V_q/√192 with V_q = 4 times the hyperplane indicator minus 1. Componentwise multiplication gives g100 g011 = (g111 + g211 + g311)/(8√3) and cyclic variants using projective renormalization. A single Walsh character has only one sum frequency, but a gate is a sum of three such characters. The Fano identity allows the triad and also produces two generic companions. The proposed cubic Hamiltonian is cyclic, exchange and parity invariant for these labels. Symmetry alone does not pick a unique conjugation pattern, coefficient or direction of conversion.

For one triad write X = λ T* e f. With i ψ̇ = ∂H/∂ψ* and H = X + X*, the intensity derivatives of T,e,f are 2 Im X, −2 Im X, −2 Im X. The triad conserves 2|T|² + |e|² + |f|². It violates the equal-weight U(1) norm used by the engine. A possible norm-conserving completion uses X = λ T* b* e f with a dynamical uniform mode b. A fixed background approximation must account for its reservoir. Real static detuning is Hermitian and generates no loss by itself.

The resolved engine has nonzero linear elements ⟨A010|H|A111⟩ = 1 and ⟨B111|H|A111⟩ = 1 in projective gate notation. Its four first-crossing squared norms for a unit A111 gate are (59,211,211,211)/2592. Orthogonality of gate vectors does not set these matrix elements to zero.

The actual contact force is z r/(1−r), r² = (|z_i|²+|z_j|²)/2 on each contact. It has no constant three-wave coefficient at vacuum. There is a calculable local coefficient at a real background of B per tile, 0 < B < 1. This diagnostic background is imposed, not assumed stationary. Write the tile vector as B 1 + u g_e + v g_f. The holomorphic uv coefficient in the projected TIME force, holding conjugates independent, is

    (3−B, 3−B, 1−3B) / [256√3 (1−B)^3]

in coordinate slots (c,u,k) for unit contact strength. These are register slots, not three physical axes. To derive it let h(s) = √s/(1−√s) and D(a,b) be the two-entry dot product on each contact. The coefficient is

    [B h'(B²)/2](D(1,e)·D(T,f) + D(1,f)·D(T,e))
    + [B³ h''(B²)/4] Σ D(1,T) D(1,e) D(1,f).

Using the integer V columns in place of the three normalized gates gives the two contractions (96,96,0) and (96,96,−96) respectively. Divide by 192^(3/2) to restore normalization. algebra.py verifies the contractions and independently isolates the coefficient with a two-phase Fourier sum. Conjugate and mixed terms also occur. This is a local expansion, not a closed reduced theory. Its asymmetry is consistent with σ failing as a symmetry of the actual local surface Hamiltonian.

## Continuum limit

For nearest-neighbor +J hopping the dispersion near zero is 2J−Jk² in lattice units. The group velocity has the opposite sign from the +2J convention in the proposal. Write D for the signed quadratic coefficient. Each proposed port disperses along one axis. An isotropic scalar envelope requires a separate band reduction. With constant density ρ, an assumed two-dimensional steady sink of rate Γ and an imposed Aθ = γ/r, kinematics gives v_r = −Γ/(2πρr) and vθ = 2D(n−γ)/r. This solves the continuity equation away from zero. A steady solution also needs the phase equation, an outer supply and inner boundary conditions. Exchange symmetry alone cannot enforce radial symmetry. In three dimensions the spherical flux law constrains density times velocity, not gravitational acceleration. Nothing in the data fixes G.

## Reproduction

Requires Node, Python, NumPy and SciPy. Run in this folder with PYTHONPATH set to the engine directory. Matplotlib is used only for the chart.

    export PYTHONPATH=/path/to/gfd-engine
    export OPENBLAS_NUM_THREADS=1
    python -B algebra.py
    python -B lattice.py
    python -B long.py
    python -B wide.py
    python -B check.py
    python -B plot.py

The script reads the engine sparse matrix, contact list and route 7 via cluster35.js and paths35.js. It independently integrates the same equations using DOP853. All runs have initial norm 0.75. Outer uses the six equal real spatial gate amplitudes on each of the three off-axis neighboring A chambers. Plus and minus launch the pure chiral targets of label 111 on central A. Gate uses the real gate, mixed uses √α g111 + √(1−α) x with the positive target x. Numeric suffixes are signed detunings on central A. The shift suffix means −1. Linear disables contact. The long runs through t = 24 and wide runs use relative tolerance 2e−11 and maximum sampled power drift below 2.5e−11. The shorter runs through 8 use 3e−10. Samples are spaced by 0.02.

The waist is net flow from the negative to the positive axis triangle. Cap sign requires all six triangle edges in common XYZ order to exceed 1e−8 in a shared direction. The 12 currents are sums over the 49 links of each interface in stored circuit order. Directed means all 12 exceed 1e−10 in a common direction, with the same reported counts at 1e−8. Inward and positive waist require each to exceed 1e−8. Winding is excluded if any read magnitude is at most 1e−7 or a step is within 1e−5 radians of the branch cut. The selected route and central waist probe only part of this finite lattice.
