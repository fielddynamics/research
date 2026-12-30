# Static gauge probes and recursive closure

Run `node fields_test.js`. The seven experiments in `fields.js` use the [engine model](MODEL.md) in dimensionless units. They use separate preparations so the current simulation is unchanged.

## What changes the TIME loop current?

Following [EM05](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/em/paired-field-synthesis/studies/algebraic-exploration/tasks/EM05-gauge-links-and-continuity.md), replace the bare real matrix elements by Hᵢⱼ exp(iθᵢⱼ) with θⱼᵢ = −θᵢⱼ. Use the one-cell linear engine, g = ω = 0. The complex multiply feeds its exponential step. A static change of basis multiplies each amplitude by exp(iχᵢ) and adds χᵢ − χⱼ to each link angle. These increments telescope around every loop. Report the **additional** loop phase relative to the signed bare hopping.

The outgoing current is Jᵢⱼ = −2 Im(conj(ψᵢ) Hᵢⱼ exp(iθᵢⱼ) ψⱼ). The local continuity equation gives d|ψᵢ|²/dt = −Σⱼ Jᵢⱼ. Differentiating both directions of an edge in the energy at fixed state gives ∂E/∂θᵢⱼ = Jᵢⱼ. A loop reading sums the oriented currents on the 12 TetB TIME edges in the order defined by `engine.js`.

* **Change of basis.** Use χᵢ = 1.2 sin(0.71 i). Joint rephasing must leave all densities and currents unchanged. The state-only control changes relative phases and produces a current even with zero added loop phase.
* **Imposed phase.** Add ±π/2 to B010 → B012 and its negative in reverse. Both initial endpoint amplitudes equal 1/2, with bare weight −1. The edge energy is −cos(θ)/2 and the initial current is sin(θ)/2. The phase also affects other cycles through that edge.
* **Slope test.** Scan from −180° to 180° in 5° increments. Compare initial current to a centered energy derivative with step 10⁻⁵ radians. Also read the whole TIME loop at t = 0.5. The unit tests check local continuity, reversal under complex conjugation and reversed time, and full-turn periodicity.

A current can occur without additional loop phase. This test supplies static links and has no evolution equation for them. An electromagnetic interpretation still needs independent field degrees of freedom, constraints, units and a test of backreaction.

## Does the 64-address recursion close the evolution?

Following [Study 19](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/native-transfer/refine.py), E maps each parent to four child amplitudes of half its amplitude, keeping the four origin components. EᵀE = I. For the two-cell test, E has 264 rows and 72 columns. With g = ω = 0, both [interface laws](INTERFACE.md) obey Eᵀ Hf E = Hc. Each interface block scales linearly with intercell κ. Once the identity holds separately for the isolated cells and the interface, it holds at every κ. The 25-point scan checks every matrix entry and measures the receiving cell's power after one time unit from an origin pulse. Scaling every term by a common positive factor s simply replaces t by st.

Set Q = I − EEᵀ. Expanding both propagators shows the first correction to the compressed evolution.

    Eᵀ exp(−it Hf) E − exp(−it Hc) = −t² Eᵀ Hf Q Hf E / 2 + O(t³)

The coefficient involves (Q Hf E)†(Q Hf E). Exact closure for all parent states requires zero coupling to the discarded detail. Start a normalized TetB contrast on cell one at κ = 1 and sample every 0.025 through t = 3. The peak detail power ‖Qψf‖² is 78.49%. The peak squared distance ‖Eᵀψf − ψc‖² reaches 102.88% of initial norm. This second quantity need not be bounded by one. The result excludes exact parent evolution under this projection. A reduced description could retain detail or include a history term.

## Does TIME select a particular clock?

The GFD64 calculations in `gfd64/stability.py`, `clock.py` and `clock.txt` specialize the phase-crossing protocol of `gfd-closure/clock/README.md` to the refined cell. The TIME versus spatial comparison follows `gfd-clock/analysis.md`. Rates from a different state space cannot be transferred directly.

Prepare A = χ/2, B = −A with permutation sign χ on distinct triples, zero elsewhere, and g = 1. Apply a TIME phase kick of 0.001 qᵐ radians to both chambers. Under permutations fixing TIME, the alternating sector has seven independent orbits of size six. The opposite chamber and zero origin are preserved. The experiment constructs the seven-mode Hamiltonian from the engine weights and removes the carrier frequency 6 + 2ω. At the unperturbed radius 1/2 the rotating-frame linearization gives x′ = Ay and y′ = −Bx. A adds the contact mask to the rotating linear matrix, and B adds the contact difference matrix to A. Bisection of det(zI + BA) for z in [0.01, 1] gives the growing rate γ = √z.

Integrate the nonlinear amplitudes with fourth-order Runge–Kutta at step 0.005. Interpolate the first crossing τₘ of 0.001 radians in the phase of the signed TIME mean relative to the signed spatial mean. The tests compare a halved step, independent GFD64 timing records, and the full 132-coordinate engine at m = 4. Depth here labels separate trials.

| ω | γ | γ(τ₁₁ − τ₁₀), q = 1/2 | q = 1/3 |
|---|---|---|---|
| 0 | 0.446987 | 0.69249 | 1.09860 |
| 1 | 0.510490 | 0.69399 | 1.09861 |

For a growing response proportional to qᵐ exp(γt), a fixed threshold gives γΔτ approaching −ln q. The ternary control shifts the observed limit from ln 2 toward ln 3 without changing the dynamics. Neither the kick ratio nor the initial unstable signed orbit is generated here. An autonomous clock claim would require producing both from evolution and observing repeated crossings without external resets.
