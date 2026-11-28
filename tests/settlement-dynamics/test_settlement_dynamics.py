"""Dynamic consequences and countermodels for Proof 27's optional rate law."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root

def rhs(q, z, k=1.0):
    return k * ((1 - np.linalg.norm(q)) * z - q)

def solve(q, z, t, k=1.0):
    return solve_ivp(lambda time, y: rhs(y, z(time), k), (0, t), q, rtol=2e-10, atol=2e-12, dense_output=True)

def equilibrium(z):
    return z / (1 + np.linalg.norm(z))

def cost(q, z):
    b = np.linalg.norm(q)
    return -z @ q - b - np.log1p(-b)

def test_nonaligned_settlement_converges_without_capacity_violation():
    """
    C21 | Conditional numerical integration.

    Purpose and method:
    Integrate Proof 27 optional rate from transverse initial q of norm .9 under drive
    (3,0,0). Every sampled state stays within unit capacity and converges to the exact
    equilibrium; check transverse decay independently.

    Acceptance:
    Capacity <1; transverse decay matches .9 exp(−t); final equilibrium within 7e-6.

    Interpretation:
    Nonaligned convergence is consistent with shared vacancy, not evidence of a physical
    rate.

    Source: proofs/collective-tetrad-settlement/PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    z = np.array([3.0, 0, 0])
    q = np.array([0.0, 0.9, 0])
    sol = solve(q, lambda t: z, 12)
    t = np.linspace(0, 12, 200)
    y = sol.sol(t)
    assert np.max(np.linalg.norm(y, axis=0)) < 1
    np.testing.assert_allclose(y[1], 0.9 * np.exp(-t), atol=1e-09)
    np.testing.assert_allclose(y[:, -1], equilibrium(z), atol=7e-06)

def test_rate_jacobian_has_distinct_longitudinal_and_transverse_times():
    """
    C22 | Independent numerical derivative.

    Purpose and method:
    At R=3 compare finite-difference rate Jacobian to predicted eigenvalues −4,−1,−1.
    Static isotropy does not imply equal relaxation times around a driven state.

    Acceptance:
    Jacobian eigenvalues −4,−1,−1 to 1e-8.

    Interpretation:
    Longitudinal and transverse time constants differ.

    Source: proofs/collective-tetrad-settlement/PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    z = np.array([3.0, 0, 0])
    q = equilibrium(z)
    e = 1e-06
    j = np.column_stack([(rhs(q + e * v, z) - rhs(q - e * v, z)) / (2 * e) for v in np.eye(3)])
    np.testing.assert_allclose(np.linalg.eigvalsh(j), [-4, -1, -1], atol=1e-08)

def test_settlement_cost_is_lyapunov_along_fixed_drive():
    """
    C23 | Conditional numerical integration.

    Purpose and method:
    Use the independent vacancy potential −b−ln(1−b) minus work. Sample its time series
    under a fixed nonaligned drive; it must decrease and approach the static minimum,
    not oscillate or overshoot.

    Acceptance:
    Cost monotonically decreases and matches minimum to 1e-8.

    Interpretation:
    The candidate rate admits Lyapunov relaxation, not necessarily microscopic
    dissipation.

    Source: proofs/collective-tetrad-settlement/PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    z = np.array([1.0, 2.0, 0])
    sol = solve(np.array([0.2, -0.5, 0.1]), lambda t: z, 10)
    vals = np.array([cost(q, z) for q in sol.sol(np.linspace(0, 10, 150)).T])
    assert np.max(np.diff(vals)) < 1e-10 and vals[0] - vals[-1] > 0.5
    np.testing.assert_allclose(vals[-1], cost(equilibrium(z), z), atol=1e-08)

def test_finite_time_commit_has_nonzero_residual():
    """
    C24 | Analytic/numerical comparison.

    Purpose and method:
    For aligned drive R=2 and unloaded q, analytic rate predicts residual exp(−3t).
    Numerically evaluate at t=1; finite exact commit is not implied. Derive tolerance-
    based completion time from residual.

    Acceptance:
    Residual at t=1 matches (2/3)exp(−3); tolerance crossing at predicted time.

    Interpretation:
    Exact finite-time completion is not implied.

    Source: proofs/collective-tetrad-settlement/PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    z = np.array([2.0, 0, 0])
    sol = solve(np.zeros(3), lambda t: z, 5)
    residual = np.linalg.norm(sol.sol(1) - equilibrium(z))
    np.testing.assert_allclose(residual, 2 / 3 * np.exp(-3), rtol=1e-08)
    t = np.log(2 / 3 / 1e-05) / 3
    np.testing.assert_allclose(np.linalg.norm(sol.sol(t) - equilibrium(z)), 1e-05, rtol=0.0001)

def test_rotating_drive_generates_transverse_lag():
    """
    C25 | Independent steady-state solver.

    Purpose and method:
    For constant-magnitude rotating drive solve steady rotating-frame equation
    independently. At R=2, angular frequency .7, integration must converge to the lagged
    vector; transverse response is nonzero although static response is parallel.

    Acceptance:
    Rotating-frame root residual <1e-10; transverse component <−.2; ODE matches to 1e-8.

    Interpretation:
    Time-dependent drive generates a directional lag.

    Source: proofs/collective-tetrad-settlement/PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    r = 2.0
    omega = 0.7
    j = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]])
    z = lambda t: r * np.array([np.cos(omega * t), np.sin(omega * t), 0])
    ans = root(lambda q: rhs(q, z(0)) - omega * j @ q, equilibrium(z(0)))
    assert ans.success and np.linalg.norm(rhs(ans.x, z(0)) - omega * j @ ans.x) < 1e-10 and (ans.x[1] < -0.2)
    t = 22.0
    q = solve(np.zeros(3), z, t).sol(t)
    rot = np.array([[np.cos(omega * t), -np.sin(omega * t), 0], [np.sin(omega * t), np.cos(omega * t), 0], [0, 0, 1]])
    np.testing.assert_allclose(q, rot @ ans.x, atol=1e-08)

def test_drive_reversal_preserves_memory_transiently():
    """
    C26 | Conditional numerical integration.

    Purpose and method:
    Start at equilibrium for +R then reverse drive. At early time q still has old sign
    although new static solution is negative; dynamic flux is history-dependent. No
    physical timescale assigned.

    Acceptance:
    Old sign survives .05 units after reversal, flips by t=1, reaches new equilibrium.

    Interpretation:
    The proposed rate has transient memory.

    Source: proofs/collective-tetrad-settlement/PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    z = np.array([2.0, 0, 0])
    sol = solve(equilibrium(z), lambda t: -z, 5)
    assert sol.sol(0.05)[0] > 0 and sol.sol(1)[0] < 0
    np.testing.assert_allclose(sol.sol(5), equilibrium(-z), atol=2e-06)

def test_static_law_does_not_select_relaxation_rate():
    """
    C27 | Rate countermodel.

    Purpose and method:
    Compare rate coefficients 1 and 4 for same constant drive. Time-rescaled solutions
    coincide, but at equal physical model time differ substantially. Static Proof 27
    cannot determine clock calibration.

    Acceptance:
    Time-rescaled trajectories agree; equal-time responses differ >.15.

    Interpretation:
    Static law cannot calibrate physical time.

    Source: proofs/collective-tetrad-settlement/PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    z = np.array([1.0, 0, 0])
    a = solve(np.zeros(3), lambda t: z, 4)
    b = solve(np.zeros(3), lambda t: z, 1, k=4)
    np.testing.assert_allclose(a.sol(2), b.sol(0.5), atol=1e-09)
    assert np.linalg.norm(a.sol(0.5) - b.sol(0.5)) > 0.15

def test_small_signal_frequency_response_matches_linearized_settlement():
    """
    C28 | Independent frequency-domain prediction.

    Purpose and method:
    Drive the aligned rate law about R=2 with amplitude 1e-3 and frequency 1.3. Extract
    complex Fourier gain from the late trajectory and compare to the independently
    linearized transfer function 1/[3(3+iω)]. This makes the optional rate law a
    falsifiable dynamical model.

    Acceptance:
    Complex gain matches 1/[3(3+iω)] within 3e-5 relative; imaginary part <−.03.

    Interpretation:
    A precise frequency-dependent discriminator for the optional rate.

    Source: proofs/collective-tetrad-settlement/PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    r = 2.0
    amp = 0.001
    omega = 1.3
    period = 2 * np.pi / omega
    drive = lambda t: np.array([r + amp * np.cos(omega * t), 0, 0])
    sol = solve(equilibrium(drive(0)), drive, 10 * period)
    t = np.linspace(8 * period, 10 * period, 2001)
    signal = (sol.sol(t)[0] - r / (1 + r)) / amp
    gain = 2 * np.trapezoid(signal * np.exp(-1j * omega * t), t) / (2 * period)
    expected = 1 / ((1 + r) * (1 + r + 1j * omega))
    np.testing.assert_allclose(gain, expected, rtol=3e-05, atol=1e-07)
    assert gain.imag < -0.03

def test_frozen_equilibrium_cannot_predict_periodic_work_loss():
    """
    C29 | Work-loop discriminator.

    Purpose and method:
    For aligned nonnegative sinusoidal drive compare dynamic versus instantaneous q over
    a late cycle. The loop integral ∮q dz is nonzero only with lag; a static response
    cannot determine dissipation.

    Acceptance:
    Periodic dynamic loop integral magnitude >.02; quasi-static integral zero to 1e-10.

    Interpretation:
    Static constitutive law cannot specify dynamic loss.

    Source: proofs/collective-tetrad-settlement/PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    z = lambda t: np.array([2 + 0.7 * np.sin(t), 0, 0])
    sol = solve(np.zeros(3), z, 12 * np.pi)
    t = np.linspace(10 * np.pi, 12 * np.pi, 1201)
    d = 0.7 * np.cos(t)
    dynamic = np.trapezoid(sol.sol(t)[0] * d, t)
    static = np.trapezoid(np.array([equilibrium(z(s))[0] for s in t]) * d, t)
    assert abs(dynamic) > 0.02 and abs(static) < 1e-10

def test_explicit_euler_can_break_capacity_despite_stable_continuous_law():
    """
    C30 | Numerical-method counterexample.

    Purpose and method:
    Discretize aligned Proof 27 rate at R=5. Large time step .5 overshoots unit capacity
    while .05 remains admissible and converges. Distinguishes numerical instability from
    failure of the continuous model.

    Acceptance:
    Euler step .5 leaves unit ball; step .05 remains admissible and converges to 1e-10.

    Interpretation:
    A failing discretization is not necessarily a failing continuum law.

    Source: proofs/collective-tetrad-settlement/PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    z = np.array([5.0, 0, 0])
    q = np.zeros(3)
    assert np.linalg.norm(q + 0.5 * rhs(q, z)) > 1
    for _ in range(80):
        q += 0.05 * rhs(q, z)
        assert np.linalg.norm(q) < 1
    np.testing.assert_allclose(q, equilibrium(z), atol=1e-10)
