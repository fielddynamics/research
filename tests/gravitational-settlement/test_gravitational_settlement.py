"""Proof 27 response, competing capacity laws and determinant normalization."""
import numpy as np
import pytest
from scipy.optimize import minimize
T = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 2


def flux(x):
    """Evaluate Proof 27 dimensionless effective flux μ(|x|)x."""
    return x * np.linalg.norm(x) / (1 + np.linalg.norm(x))


def energy(x):
    """Evaluate the normalized effective potential after eliminating collective response."""
    r = np.linalg.norm(x)
    return r * r / 2 - r + np.log1p(r)


@pytest.mark.parametrize('r', [0.01, 0.1, 1, 10])
def test_flux_is_energy_gradient(r):
    """Differentiate the scalar effective energy at four drive magnitudes using centered
    differences.

    Expected: Gradient equals μ(r)x.
    Scope: Verification of Proof 27 under its premises, not derivation of vacancy from H36.
    """
    x = r * np.array([1, 2, -3]) / np.sqrt(14)
    e = 1e-05
    I = np.eye(3)
    g = np.array([(energy(x + e * v) - energy(x - e * v)) / (2 * e) for v in I])
    assert np.allclose(g, flux(x), atol=2e-08)


@pytest.mark.parametrize('r', [0.01, 0.1, 1, 10])
def test_flux_jacobian_eigenvalues(r):
    """Differentiate the vector flux in three independent directions and diagonalize its
    Jacobian.

    Expected: Two transverse eigenvalues μ and one radial μ+r/(1+r)².
    Scope: Static flux ellipticity away from zero; no relativistic stability claim.
    """
    x = r * np.array([1, 2, 3]) / np.sqrt(14)
    e = 1e-05
    J = np.column_stack([(flux(x + e * v) - flux(x - e * v)) / (2 * e) for v in np.eye(3)])
    mu = r / (1 + r)
    assert np.allclose(np.linalg.eigvalsh(J), [mu, mu, mu + r / (1 + r) ** 2], atol=1e-08)


@pytest.mark.parametrize('r', [0.01, 0.1, 1, 10])
def test_work_minimum_from_independent_optimization(r):
    """Minimize the constrained work potential numerically without inserting its analytic
    minimizer.

    Expected: Optimizer converges to x/(1+r).
    Scope: Independent numerical check of the inherited convex energy, not proof of its
    physical source.
    """
    x = r * np.array([1, 2, 3]) / np.sqrt(14)

    def f(p):
        b = np.linalg.norm(p)
        return 0.5 * r * r - x @ p - b - np.log1p(-b) if b < 1 else 1000000.0 + 1000000.0 * b
    sol = minimize(f, np.zeros(3), method='SLSQP', constraints=[{'type': 'ineq', 'fun': lambda p: 0.999999 - np.linalg.norm(p)}], options={'ftol': 1e-13, 'maxiter': 300})
    assert sol.success
    assert np.allclose(sol.x, x / (1 + r), atol=3e-06)


@pytest.mark.parametrize('r', [0.1, 0.5, 2, 8])
def test_projected_face_local_saturation_breaks_isotropy(r):
    """Compare two equal-norm zero-sum face drives under projected componentwise saturation and
    shared vacancy.

    Expected: Face-local responses have unequal norms; collective responses have equal
    norms.
    Scope: Counterexample to isotropy from projection alone.
    """
    a = np.array([1, 1, -1, -1]) * r / 2
    b = np.array([3, -1, -1, -1]) * r / np.sqrt(12)
    P0 = T @ T.T
    f = lambda z: P0 @ (z / (1 + abs(z)))
    assert not np.isclose(np.linalg.norm(f(a)), np.linalg.norm(f(b)))
    assert np.isclose(np.linalg.norm(a / (1 + r)), np.linalg.norm(b / (1 + r)))


@pytest.mark.parametrize('r', [0.1, 0.5, 2, 8])
def test_alternative_capacity_preserves_symmetry_not_target(r):
    """Evaluate an alternative radial saturation on axes and in its limiting regimes.

    Expected: Same endpoint limits and isotropy, different finite response.
    Scope: Endpoint and symmetry conditions alone do not force degree-one law.
    """
    directions = np.eye(3)

    def response(vector):
        return vector / np.sqrt(1 + np.linalg.norm(vector) ** 2)
    outputs = np.array([response(r * direction) for direction in directions])
    np.testing.assert_allclose(np.linalg.norm(outputs, axis=1), r / np.sqrt(1 + r * r))
    np.testing.assert_allclose(response(np.array([1e-07, 0, 0]))[0] / 1e-07, 1, rtol=1e-12)
    np.testing.assert_allclose(np.linalg.norm(response(np.array([100000.0, 0, 0]))), 1, rtol=1e-09)
    assert not np.isclose(np.linalg.norm(outputs[0]), r / (1 + r))


@pytest.mark.parametrize('alpha', [0.00729735256, 0.02, 0.2, 0.8])
def test_determinant_and_trace_are_distinct_response_observables(alpha):
    """Compute the log determinant and normalized trace of αI21 for several gains.

    Expected: Log determinant is 21 log α and differs from log(mean eigenvalue).
    Scope: Conditional uniform attenuation; does not select α or prove determinant is work.
    """
    A = alpha * np.eye(21)
    sign, log = np.linalg.slogdet(A)
    assert sign == 1
    assert np.isclose(log, 21 * np.log(alpha))
    assert not np.isclose(log, np.log(np.trace(A) / 21))


@pytest.mark.parametrize('spread', [0.01,0.05,0.15])
def test_same_trace_and_dimension_do_not_fix_collective_determinant(spread):
    """Compare positive 21-mode gains with identical mean and unequal eigenvalues.

    Expected: Trace agrees exactly while nonuniform determinant is strictly smaller;
    a basis rotation cannot restore the uniform result.
    Scope: Countermodel to inferring determinant normalization from counts or trace.
    """
    mean = 0.2
    gains = mean + np.linspace(-spread,spread,21)
    Q,_ = np.linalg.qr(np.random.default_rng(41).normal(size=(21,21)))
    uniform = mean*np.eye(21); varied = Q@np.diag(gains)@Q.T
    np.testing.assert_allclose(np.trace(varied),np.trace(uniform),atol=1e-12)
    a,b = np.linalg.slogdet(uniform),np.linalg.slogdet(varied)
    assert a[0] == b[0] == 1 and b[1] < a[1]-1e-3
    np.testing.assert_allclose(b[1],sum(np.log(gains)),atol=1e-11)


@pytest.mark.parametrize('depth', [1, 2, 3, 4])
def test_recursive_depth_changes_determinant_exponent(depth):
    """Build actual block-diagonal gain operators for depths one through four.

    Expected: Dimension and log determinant follow the geometric-series exponent.
    Scope: Depth sensitivity; does not derive physical stopping at three grades.
    """
    gain = 0.2
    blocks = [gain * np.eye(4 ** i) for i in range(depth)]
    from scipy.linalg import block_diag
    operator = block_diag(*blocks)
    sign, logdet = np.linalg.slogdet(operator)
    expected_dimension = (4 ** depth - 1) // 3
    assert operator.shape == (expected_dimension, expected_dimension)
    assert sign == 1
    np.testing.assert_allclose(logdet, expected_dimension * np.log(gain), rtol=1e-12)
