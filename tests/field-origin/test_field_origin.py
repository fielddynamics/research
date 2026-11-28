"""An exploration of how the Field Origin responds to several ports at once."""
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
def test_nonlinear_port_mixing_has_quadratic_leading_residual(seed):
    """Question: Does the Field Origin respond to two ports at once as the sum of each alone?

    What the model shows: No: the mixed response departs from the sum, and the departure
    shrinks quadratically as the drive is halved, beyond what a frozen gain gives.

    Open: This uses the inherited stationary gain; the vertex's own dynamics are not
    derived here.
    Source: research/distributed-vortex-recruitment/research/gfd-orbital-throat-bridge/README.md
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
