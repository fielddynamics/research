"""Explorations of Proof 27's optional settlement rate under changing drives."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root

def rhs(q, z, k=1.0):
    return k * ((1 - np.linalg.norm(q)) * z - q)

def solve(q, z, t, k=1.0):
    return solve_ivp(lambda time, y: rhs(y, z(time), k), (0, t), q, rtol=2e-10, atol=2e-12, dense_output=True)

def equilibrium(z):
    return z / (1 + np.linalg.norm(z))


def test_rate_jacobian_has_distinct_longitudinal_and_transverse_times():
    """Question: Under Proof 27's optional rate, does settlement relax at one rate in every direction?

    What the model shows: At drive R = 3 it relaxes at rate 4 along the drive and 1
    across it.

    Open: The rate is optional in Proof 27, and its units are dimensionless.
    Source: proofs/collective-tetrad-settlement/PROOF.md
    """
    z = np.array([3.0, 0, 0])
    q = equilibrium(z)
    e = 1e-06
    j = np.column_stack([(rhs(q + e * v, z) - rhs(q - e * v, z)) / (2 * e) for v in np.eye(3)])
    np.testing.assert_allclose(np.linalg.eigvalsh(j), [-4, -1, -1], atol=1e-08)


def test_rotating_drive_lag():
    """Question: What does settlement do when the drive turns?

    What the model shows: At R = 2 and angular rate 0.7 the response trails the drive by
    a fixed angle, matched by an independent rotating-frame solution.

    Vortex reading: A vortex stirred by a turning drive trails it.

    Open: Whether galaxies show such a lag.
    Source: proofs/collective-tetrad-settlement/PROOF.md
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


def test_small_signal_frequency_response_matches_linearized_settlement():
    """Question: How does settlement answer a small oscillating drive?

    What the model shows: About R = 2 the response has gain 1/[3(3 + iω)], in amplitude
    and phase.

    Open: A signature of the optional rate that a native model could be compared with.
    Source: proofs/collective-tetrad-settlement/PROOF.md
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
