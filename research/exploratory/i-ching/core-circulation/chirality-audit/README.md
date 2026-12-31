# Does repulsion select a chiral vortex?

Exploratory audit of the ten-iteration proposal. This uses the isolated 134-coordinate octahedron with corners in [GFD Study 36](https://github.com/fielddynamics/research/tree/0bbe2205855ad8dff7e9b822d5f5fa1b073569e8/research/exploratory/i-ching/gfd-engine), engine source c62b0f7. It adds no new term to the time step.

**A loaded signed Pascal background admits a growing perturbation that produces alternating directed core loops. Its growth is even under spatial inversion, which forbids net flow across the waist for an exactly inversion-even field.** The signed background and a small real tile defect are preparation choices. The run does not explain how the background assembles itself.

## What the proposed quartic law proves

Use unnormalized characters ψ_j = u ζ^j + v ζ^(−j), ζ = exp(2πi/3). The three-site norm is 3P with P = |u|² + |v|². Orthogonality gives

    (g/2) Σ |ψ_j|⁴ = (3g/2) [P² + 2 |u|² |v|²].

The maximum at equal populations is flat in relative phase. In the projected Hamiltonian equations the factor three in the Fourier metric cancels the factor three in the energy. Thus

    i u̇ = g (|u|² + 2|v|²) u
    i v̇ = g (|v|² + 2|u|²) v.

Both intensities are conserved. The curvature of the constrained energy alone cannot cause a population switch. Without projection, the constant Fourier coefficient of the force is g(u² v* + v² u*), generally nonzero. The two-mode space is then not closed. The engine instead uses a radial contact force on paired sites. Neither energy nor threshold from the quartic model can be imported without a reduction.

Multiplication of R characters gives charges modulo three. A Hamiltonian pair creation term T* u v plus conjugate conserves the difference of the two intensities. In classical equations u = v = 0 is an exact solution with any given pump. Opposite charges allow pair amplification from a seed and do not enforce identical local currents. That cubic Hamiltonian also needs weighted intensities or another mode to preserve a power law consistent with equal-charge amplitudes.

## Native tangent equations

Let χ equal ±1 on the 24 signed maximal Pascal addresses and zero elsewhere. Put X = (χ,χ,0₆). The exact reciprocal linear corner matrix H satisfies HX = X. The sign on the other member of each occupied contact is opposite, and on all 24 two-site contacts the load of rX is r. For 0 < r < 1 with unit contact the engine force is z r/(1−r) on a contact of radius r. Thus

    z(t) = r X exp(−i μt),    μ = 1 + r/(1−r)

is an exact solution. The total norm squared is 48r². Its sign alternation is real at launch and all bond currents vanish.

Write the perturbation in the co-rotating frame as x + i y. Let D be the occupied-site mask, and B the sum of the orthogonal rank-one projectors onto each contact's normalized real sign vector. Differentiating the radial force gives

    d/dt [ x ] = [  0     L− ] [ x ]
         [ y ]   [ −L+    0 ] [ y ]
    L− = H − I + [r/(1−r)](D−I)
    L+ = L− + [r/(1−r)²]B.

In particular the two real quadratures see different matrices. audit.py checks these expressions against centered numerical derivatives and eigensystem residuals. The full 268-real-coordinate spectrum at r = 0.40 has largest real part 0.0995054378. The rotating space includes the growing conjugate eigenvalues 0.0995054378 ± 0.8609857195 i. At r = 0.30 no positive real part above 10⁻⁶ was resolved. This is a comparison of two loads, not a universal critical value. Load 0.40 was chosen after exploring the spectrum. It is much larger in total power than the earlier norm-0.75 launches.

Active R cycles tetrahedral labels 1→3→2 and axes X→Z→Y. P projects onto eigenvalue ζ and its conjugate onto ζ². The active convention interchanges the two names used by the pullback transform in sectors34.js. In the rotating space the maximum growth at load 0.40 is 0.0995054378 in the inversion-even sector, and zero to numerical precision in the inversion-odd sector. Inversion swaps chambers and the two axial caps. This differs from the register exchange E that swaps X and Y. Equal cap vectors imply J_waist = −Im(q₋† q₊) = 0. This identity sums the six links between caps when the cap sums vanish. More generally the sum is Im[(Σq₋)* (Σq₊) − q₋† q₊], also zero when both caps match. The reported waist uses the full six-edge sum.

## Runs and controls

Real launch adds 10⁻⁴ at A012 (index 6, χ = −1) to rX, then rescales to restore power. This selects a spatial record while retaining zero initial phase current. Its mirror is −E applied to the full initial state, decreasing the magnitude of the positive A021 record. The reflected tilt preserves the background and reverses the orientation of the core triangles. The JavaScript replay also checks every one of the six signed TIME records at the same magnitude reduction, plus a contact-off and a sign-reversed defect. These are symmetry-related tests. They do not imply selection of an absolute handedness.

DOP853 samples every 0.05 time units. Both triangular caps must have their six directed bond currents in the same XYZ sign with magnitude above 10⁻⁸. Through-flow requires simultaneous agreement of the three net signs A→core, negative→positive cap, core→B at the same threshold. Direct A↔B links are separate. Each count excludes launch.

| Preparation | End | Positive | Negative | Also through | Peak core power |
|---|---:|---:|---:|---:|---:|
| Exact X, r = 0.40 | 160 | 0 | 0 | 0 | 0 |
| A012 tilt, r = 0.30 | 160 | 0 | 0 | 0 | 6.86×10⁻¹⁰ |
| A012 tilt, r = 0.40 | 160 | 1859 | 444 | 0 | 0.27382 |
| A021 mirror, r = 0.40 | 160 | 444 | 1859 | 0 | 0.27382 |
| A012 tilt 10⁻⁵, r = 0.40 | 180 | 1772 | 452 | 0 | 0.27742 |
| Real standing 111 target | 120 | 0 | 0 | 0 | 0.03344 |
| Standing 111 with fractional imbalance 10⁻⁵ | 120 | 0 | 0 | 0 | 0.03344 |

The 111 comparison uses norm 0.75 on chamber A only and the Study 36 real target expressed in the opposite rotating modes. It tests the proposed population switch independently of the Pascal branch. For the perturbed 111 run, relative imbalance among rotating modes never exceeded its initial 10⁻⁵. With the Pascal tilt the two signs both carried power and the absolute relative imbalance never exceeded 0.145. The two chamber contrasts differed by at most 5.35×10⁻⁵ while their individual peaks exceeded 0.117. No general opposite-handed chamber constraint follows.

The measured slope of log rotating amplitude over 35 < t < 80 is 0.09950426, or 0.09949830 with the smaller seed. This fitting window was chosen after inspecting growth. The JavaScript core31.js replay and the independent SciPy integration agree within 3×10⁻¹⁰ on the checked powers, imbalance and extremal cap currents and summed waist current. Two-dimensional information about the throat is not inferred from the sector difference, which is a real observable. In the designed hybrid the rank-two gate projector kills both rotating sectors exactly. The native cell has additional couplings.

The parity experiment adds 10⁻⁴ times (A012 ± B012)/√2 at load 0.40. The plus case reaches 0.25360 core power with 1,587 co-rotating samples out of 2,400 and waist current below 8×10⁻¹⁶. The minus case perturbs the even background in an odd direction and reaches 1.42×10⁻⁸ peak core power through time 120, with no detected co-rotation. Only the linearized odd perturbation is restricted to the odd sector.

## Interpretation of the continuum claims

An R eigenvalue fixes an internal rotation, and σ cycles the register slots. They are distinct maps. A rotation character alone gives no fractional link flux. A pure joint spatial character imposes W = −m mod 3 for the earlier oriented twelve-cell circuit when its phase read is well defined. A connection with γ = ±1/3 would instead require a nontrivial transport loop phase exp(±2πi/3).

A constant-density steady exterior drain fixes r ρ v_r through flux conservation. If v_r and v_θ scale as 1/r, the phase equation contains a 1/r² kinetic term. Constant density sets the quantum pressure to zero. A compensating potential or a varying density is needed. A density vanishing as r^(2|n−γ|) with nonzero constant sink flux would make v_r scale as r^(−1−2|n−γ|). The usual zero-flux vortex core argument cannot be applied unchanged. A finite sink profile, supply and boundary data are needed. A spherical flux law is not an acceleration law.

The determinant formula belongs to the prescribed isolated equal-angle hybrid. For nonlinear evolution one must specify a response map, operating state and linearization. Orthogonality alone gives neither equal transmission nor the determinant for this experiment.

## Reproduction

From the Study 36 engine directory set AUDIT to the extracted folder and run with Node, Python, NumPy and SciPy. Matplotlib is optional for the chart.

    export PYTHONPATH="$PWD"
    export OPENBLAS_NUM_THREADS=1
    python -B "$AUDIT/real.py"
    python -B "$AUDIT/parity.py"
    python -B "$AUDIT/audit.py"
    node "$AUDIT/verify.js"
    python -B "$AUDIT/plot.py"

CSV columns are full power, rotating power, signed sector imbalance, core power and imbalance, extrema across six cap currents, net waist current, A and B imbalances, inlet, outlet, direct chamber flow, energy and model time. The corrected waist uses all cross-cap edges. The modular scripts probe.py and trial.py supply the linearization and integrator.
