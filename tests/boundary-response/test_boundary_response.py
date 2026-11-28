"""Explorations of what a closed object's boundary carries: flux, energy and response."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar

def flux(g):
    return abs(g) * g / (1 + abs(g))

def inverse(j):
    return np.sign(j) * (abs(j) + np.sqrt(j * j + 4 * abs(j))) / 2

def schur(a, keep):
    drop = [i for i in range(len(a)) if i not in keep]
    return a[np.ix_(keep, keep)] - a[np.ix_(keep, drop)] @ np.linalg.solve(a[np.ix_(drop, drop)], a[np.ix_(drop, keep)])

def chain(stiffness):
    n = len(stiffness) + 1
    b = np.diff(np.eye(n), axis=0)
    return b.T @ np.diag(stiffness) @ b

def test_boundary_flux_continuous_but_gradient_jumps_across_ownership():
    """Question: At a closure surface, is it the flux or the slope that carries across?

    What the model shows: Joining a Newtonian interior to an AQUAL exterior with equal
    flux 0.3 leaves the potential continuous and the slope with a jump.

    Open: This matches the kink at the closure surface in the mountain-scale proof;
    junction conditions are open there.
    Source: proofs/sst-mountain-scale/README.md
    """
    j = 0.3
    exterior = brentq(lambda g: flux(g) - j, 0, 2)
    assert abs(exterior - j) > 0.3
    np.testing.assert_allclose(flux(exterior), j, atol=1e-12)
    phi = np.array([0, j, j + exterior])
    np.testing.assert_allclose(np.diff(phi), [j, exterior])


def test_series_nonlinear_boundary_response_matches_independent_minimizer():
    """Question: Can a nonlinear child be registered by its boundary energy alone?

    What the model shows: For a Newtonian segment in series with an AQUAL one, matching
    flux and minimising the interior energy give the same response.

    Open: Shown in one dimension.
    Source: proofs/sst-mountain-scale/README.md
    """
    v = 1.2
    j = brentq(lambda j: j + inverse(j) - v, 0, v)
    energy = lambda p: 0.5 * p * p + 0.5 * (v - p) ** 2 - (v - p) + np.log1p(v - p)
    sol = minimize_scalar(energy, bounds=(0, v), method='bounded', options={'xatol': 1e-12})
    assert sol.success
    np.testing.assert_allclose(sol.x, j, atol=2e-08)
    assert abs(j - v / 2) > 0.1


def test_linear_boundary_schur_gluing_is_associative():
    """Question: Can linear children be glued at their boundaries without opening them?

    What the model shows: Eliminating a six-edge chain in two stages gives exactly the
    one-stage result.

    Open: Nonlinear three-dimensional gluing.
    Source: proofs/sst-mountain-scale/README.md
    """
    k = np.array([1.0, 2.0, 4.0, 3.0, 7.0, 0.5])
    a = chain(k)
    direct = schur(a, [0, 6])
    staged = schur(schur(a, [0, 3, 6]), [0, 2])
    target = np.array([[1, -1], [-1, 1]]) / np.sum(1 / k)
    np.testing.assert_allclose(direct, staged, atol=1e-12)
    np.testing.assert_allclose(direct, target, atol=1e-12)

def test_boundary_response_beyond_inventory():
    """Question: Does a child's inventory fix how it responds at its boundary?

    What the model shows: Two children with the same count and total stiffness respond
    with 0.75 and 1.

    Open: What else a pointer's boundary record holds; this suggests a response, not
    only an inventory.
    Source: proofs/sst-mountain-scale/README.md
    """
    a = np.array([1.0, 3.0])
    b = np.array([2.0, 2.0])
    assert a.sum() == b.sum()
    np.testing.assert_allclose([schur(chain(a), [0, 2])[0, 0], schur(chain(b), [0, 2])[0, 0]], [0.75, 1])


def test_anisotropic_response_about_host_field():
    """Question: In a host field, does a small change answer the same along the field and across it?

    What the model shows: About x = (2, 0, 0) an oblique change gives the response (8/9,
    2/3, 0), not parallel to the change.

    Vortex reading: As in a stream, a nudge along the current and one across it are
    answered differently.

    Open: This is the anisotropy the mountain-scale proof finds at the Sun (Theorem 9).
    Source: proofs/sst-mountain-scale/README.md
    """
    x = np.array([2.0, 0, 0])
    p = np.array([1.0, 1, 0])
    j = lambda v: np.linalg.norm(v) * v / (1 + np.linalg.norm(v))
    d = (j(x + 1e-06 * p) - j(x - 1e-06 * p)) / 2e-06
    np.testing.assert_allclose(d, [8 / 9, 2 / 3, 0], atol=1e-09)
    assert np.linalg.norm(np.cross(d, p)) > 0.2
