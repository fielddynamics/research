"""Projected Flower stationary model and directional countermodels."""
import numpy as np
import pytest
from scipy.optimize import root
G = np.array([[3, -1, 0], [-1, 3, 0], [0, 0, 1.0]])
C = np.array([[0, -0.5, 0], [-0.5, 0, -1], [1, -3, 1.0]])
M = np.array([[-2, 0.5, -2], [-0.5, 1, -1], [-5, -1, -8.9]])
x = np.array([1 / 3, 1, -4 / 15])
n = x @ G @ x
chi = x @ G @ C @ x / (2 * n)
w = 1.1
S = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1.0]])
W = np.array([[0, 2, 2, 1], [2, 0, 2, 1], [2, 2, 0, 1], [1, 1, 1, 6]]) / 9


def ports(z):
    """Project each of four Flower port maps onto the G-metric matched sector."""
    q = S @ z
    E = [np.array([[q[i], q[j], 0] for j in range(4) if j != i] + [[0, 0, q[i]]]) for i in range(4)]
    return [np.linalg.solve(4 * G, e.conj().T @ W @ e) for e in E]


def solve(B, eps):
    """Solve the real fixed-orientation stationary system near the inherited reference state."""

    def f(y):
        v = y[:3]
        ch = v @ G @ C @ v / (2 * n)
        gain = 2 * ch / (chi + abs(ch))
        return np.r_[(M + (gain - 1) * C - eps * B / 2) @ v - y[3] * v, v @ G @ v - n]
    sol = root(f, np.r_[x, w], tol=1e-11)
    residual = np.linalg.norm(f(sol.x))
    assert residual < 1e-9, f"Stationary residual={residual}; solver={sol.message}"
    assert np.linalg.norm(sol.x[:3] - x) < 0.2, "Root left reference branch"
    return sol.x[:3]


@pytest.mark.parametrize('seed', [0, 3])
def test_arbitrary_complex_port_sum_matches_inherited_reduction(seed):
    """Generate unit complex orientations and project all four port matrices with the inherited
    metric.

    Expected: Sum equals the explicit three-coordinate reduction T.
    Scope: Matched-state projection, not arbitrary full-cell transport.
    """
    r = np.random.default_rng(seed)
    z = r.normal(size=3) + 1j * r.normal(size=3)
    z /= np.linalg.norm(z)
    B = ports(z)
    assert np.allclose(sum(B), np.array([[4, -2, 1], [0, -2, 0], [3, -1, 6]]) / 9)


@pytest.mark.parametrize('seed', [0, 3])
def test_individual_ports_metric_self_adjoint(seed):
    """Evaluate the metric adjoint of each projected complex port.

    Expected: GB equals B†G for every port.
    Scope: Metric self-adjointness in the fixed-orientation sector.
    """
    r = np.random.default_rng(seed)
    z = r.normal(size=3) + 1j * r.normal(size=3)
    z /= np.linalg.norm(z)
    for B in ports(z):
        assert np.allclose(G @ B, B.conj().T @ G)


@pytest.mark.parametrize('seed', [0, 3])
def test_directional_stationary_tangent_matches_finite_difference(seed):
    """Differentiate the constrained stationary equation by an augmented tangent system and
    solve at ±ε.

    Expected: Centered derivative of the stationary solution agrees with the tangent.
    Scope: Local derivative of the inherited real stationary branch, not a measured clock
    response.
    """
    r = np.random.default_rng(seed)
    z = r.normal(size=3)
    z /= np.linalg.norm(z)
    B = ports(z)[seed % 4].real
    rr = x @ G @ C / n
    K = np.block([[M - w * np.eye(3) + np.outer(C @ x, rr) / (2 * chi), -x[:, None]], [(x @ G)[None, :], np.zeros((1, 1))]])
    expected = np.linalg.solve(K, np.r_[B @ x / 2, 0])[:3]
    eps = 1e-05
    assert np.allclose((solve(B, eps) - solve(B, -eps)) / (2 * eps), expected, atol=1e-08, rtol=1e-05)


@pytest.mark.parametrize('seed', [0, 3])
def test_nonlinear_port_mixing_has_quadratic_leading_residual(seed):
    """Compute mixed-port stationary response at three decreasing drive scales.

    Expected: Nonadditive residual is resolved above solver error and shrinks
    quadratically as drive halves and exceeds the frozen-gain eigenvector response.
    Scope: Inherited stationary nonlinear gain, not proof of microscopic dynamics.
    """
    r = np.random.default_rng(seed); z=r.normal(size=3); z/=np.linalg.norm(z)
    B=ports(z)
    def frozen(A, e):
        # Independent linear eigenproblem: even without feedback, the eigenvector moves.
        values, vectors = np.linalg.eig(M - e * A / 2)
        v = np.real(vectors[:, np.argmin(abs(values - w))])
        v *= np.sqrt(n / (v @ G @ v))
        return v if v @ G @ x > 0 else -v

    def mixed(e, response):
        return np.linalg.norm(response(sum(B), e) - x -
                              sum(response(b, e) - x for b in B))

    scales = (0.08, 0.04, 0.02)
    vals = np.array([mixed(e, solve) for e in scales])
    baseline = np.array([mixed(e, frozen) for e in scales])
    assert vals[-1] > 1e-9 and baseline[-1] > 1e-9
    np.testing.assert_allclose(vals[1:] / vals[:-1], 0.25, rtol=0.12)
    assert np.all(vals > 10 * baseline), (vals, baseline)


@pytest.mark.parametrize('seed', [0, 3])
def test_unprojected_port_drive_can_leave_matched_subspace(seed):
    """Find a unit vector orthogonal to the matched port embedding using SVD and propagate it
    through W.

    Expected: Nonzero output remains outside the projected sector.
    Scope: Counterexample to arbitrary-port closure in three coordinates.
    """
    r = np.random.default_rng(seed)
    q = S @ r.normal(size=3)
    i = seed % 4
    E = np.array([[q[i], q[j], 0] for j in range(4) if j != i] + [[0, 0, q[i]]])
    U = np.linalg.svd(E, full_matrices=True)[0]
    v = U[:, 3]
    assert np.linalg.norm(E.T @ v) < 1e-09
    assert np.linalg.norm(v) > 0.99
    assert np.linalg.norm(W @ v) > 0.1
    assert np.linalg.norm((np.eye(4) - E @ np.linalg.pinv(E)) @ W @ v) > 0.1


@pytest.mark.parametrize('seed', [0, 3])
def test_core_intensity_is_not_complete_state_observable(seed):
    """Flip the core coordinate sign at fixed G-normalized intensity.

    Expected: Norm and core intensity agree, but overlap χ differs.
    Scope: Intensity is not a complete state observable; not a physical mass relation.
    """
    rng = np.random.default_rng(seed)
    v = rng.normal(size=3)
    v /= np.sqrt(v @ G @ v)
    v2 = v.copy()
    v2[2] *= -1
    assert np.isclose(v @ G @ v, v2 @ G @ v2)
    assert np.isclose(v[2] ** 2, v2[2] ** 2)
    assert not np.isclose(v @ G @ C @ v, v2 @ G @ C @ v2)
