# Collective settlement dynamics

**Research question.** What new dynamical predictions follow from the optional rate law in Proof 27?

**Sources:** [primary](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/collective-tetrad-settlement/PROOF.md) · [companion](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/collective-tetrad-settlement/README.md). See [source and scope register](../CRITICAL_SOURCES.md).

All quantities are dimensionless unless explicitly indicated. Tests are independently named and unparameterized; loops test a single analytical property, not extra case counts. A counterexample passing means the stated alternative fails, not that GFD is physically validated.

Run: `python -m pytest tests/settlement-dynamics/ -v` from the repository root.

## Individual experiments

### C21 · Nonaligned settlement converges without capacity violation

[Python implementation](test_settlement_dynamics.py#L19) · `test_nonaligned_settlement_converges_without_capacity_violation`

**Type:** Conditional numerical integration.

**Purpose and method.** Integrate Proof 27 optional rate from transverse initial q of norm .9 under drive (3,0,0). Every sampled state stays within unit capacity and converges to the exact equilibrium; check transverse decay independently.

**Acceptance.** Capacity <1; transverse decay matches .9 exp(−t); final equilibrium within 7e-6.

**Interpretation.** Nonaligned convergence is consistent with shared vacancy, not evidence of a physical rate.

### C22 · Rate jacobian has distinct longitudinal and transverse times

[Python implementation](test_settlement_dynamics.py#L46) · `test_rate_jacobian_has_distinct_longitudinal_and_transverse_times`

**Type:** Independent numerical derivative.

**Purpose and method.** At R=3 compare finite-difference rate Jacobian to predicted eigenvalues −4,−1,−1. Static isotropy does not imply equal relaxation times around a driven state.

**Acceptance.** Jacobian eigenvalues −4,−1,−1 to 1e-8.

**Interpretation.** Longitudinal and transverse time constants differ.

### C23 · Settlement cost is lyapunov along fixed drive

[Python implementation](test_settlement_dynamics.py#L68) · `test_settlement_cost_is_lyapunov_along_fixed_drive`

**Type:** Conditional numerical integration.

**Purpose and method.** Use the independent vacancy potential −b−ln(1−b) minus work. Sample its time series under a fixed nonaligned drive; it must decrease and approach the static minimum, not oscillate or overshoot.

**Acceptance.** Cost monotonically decreases and matches minimum to 1e-8.

**Interpretation.** The candidate rate admits Lyapunov relaxation, not necessarily microscopic dissipation.

### C24 · Finite time commit has nonzero residual

[Python implementation](test_settlement_dynamics.py#L92) · `test_finite_time_commit_has_nonzero_residual`

**Type:** Analytic/numerical comparison.

**Purpose and method.** For aligned drive R=2 and unloaded q, analytic rate predicts residual exp(−3t). Numerically evaluate at t=1; finite exact commit is not implied. Derive tolerance-based completion time from residual.

**Acceptance.** Residual at t=1 matches (2/3)exp(−3); tolerance crossing at predicted time.

**Interpretation.** Exact finite-time completion is not implied.

### C25 · Rotating drive generates transverse lag

[Python implementation](test_settlement_dynamics.py#L116) · `test_rotating_drive_generates_transverse_lag`

**Type:** Independent steady-state solver.

**Purpose and method.** For constant-magnitude rotating drive solve steady rotating-frame equation independently. At R=2, angular frequency .7, integration must converge to the lagged vector; transverse response is nonzero although static response is parallel.

**Acceptance.** Rotating-frame root residual <1e-10; transverse component <−.2; ODE matches to 1e-8.

**Interpretation.** Time-dependent drive generates a directional lag.

### C26 · Drive reversal preserves memory transiently

[Python implementation](test_settlement_dynamics.py#L144) · `test_drive_reversal_preserves_memory_transiently`

**Type:** Conditional numerical integration.

**Purpose and method.** Start at equilibrium for +R then reverse drive. At early time q still has old sign although new static solution is negative; dynamic flux is history-dependent. No physical timescale assigned.

**Acceptance.** Old sign survives .05 units after reversal, flips by t=1, reaches new equilibrium.

**Interpretation.** The proposed rate has transient memory.

### C27 · Static law does not select relaxation rate

[Python implementation](test_settlement_dynamics.py#L166) · `test_static_law_does_not_select_relaxation_rate`

**Type:** Rate countermodel.

**Purpose and method.** Compare rate coefficients 1 and 4 for same constant drive. Time-rescaled solutions coincide, but at equal physical model time differ substantially. Static Proof 27 cannot determine clock calibration.

**Acceptance.** Time-rescaled trajectories agree; equal-time responses differ >.15.

**Interpretation.** Static law cannot calibrate physical time.

### C28 · Small signal frequency response matches linearized settlement

[Python implementation](test_settlement_dynamics.py#L189) · `test_small_signal_frequency_response_matches_linearized_settlement`

**Type:** Independent frequency-domain prediction.

**Purpose and method.** Drive the aligned rate law about R=2 with amplitude 1e-3 and frequency 1.3. Extract complex Fourier gain from the late trajectory and compare to the independently linearized transfer function 1/[3(3+iω)]. This makes the optional rate law a falsifiable dynamical model.

**Acceptance.** Complex gain matches 1/[3(3+iω)] within 3e-5 relative; imaginary part <−.03.

**Interpretation.** A precise frequency-dependent discriminator for the optional rate.

### C29 · Frozen equilibrium cannot predict periodic work loss

[Python implementation](test_settlement_dynamics.py#L220) · `test_frozen_equilibrium_cannot_predict_periodic_work_loss`

**Type:** Work-loop discriminator.

**Purpose and method.** For aligned nonnegative sinusoidal drive compare dynamic versus instantaneous q over a late cycle. The loop integral ∮q dz is nonzero only with lag; a static response cannot determine dissipation.

**Acceptance.** Periodic dynamic loop integral magnitude >.02; quasi-static integral zero to 1e-10.

**Interpretation.** Static constitutive law cannot specify dynamic loss.

### C30 · Explicit euler can break capacity despite stable continuous law

[Python implementation](test_settlement_dynamics.py#L245) · `test_explicit_euler_can_break_capacity_despite_stable_continuous_law`

**Type:** Numerical-method counterexample.

**Purpose and method.** Discretize aligned Proof 27 rate at R=5. Large time step .5 overshoots unit capacity while .05 remains admissible and converges. Distinguishes numerical instability from failure of the continuous model.

**Acceptance.** Euler step .5 leaves unit ball; step .05 remains admissible and converges to 1e-10.

**Interpretation.** A failing discretization is not necessarily a failing continuum law.
