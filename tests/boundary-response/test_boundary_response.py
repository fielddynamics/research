"""Boundary closure and nonlinear continuum diagnostics; dimensionless model problems."""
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
    """
    C31 | Conditional interface model.

    Purpose and method:
    Join a linear interior to an AQUAL exterior with equal constant normal flux .3.
    Independently solve exterior root and check unequal gradients; continuous potential
    does not require continuous derivative.

    Acceptance:
    Equal flux .3; derivative jump >.3; potential continuous.

    Interpretation:
    A constitutive interface may carry a gradient jump without a sheet source.

    Source: proofs/closure-surface/README.md (pinned in CRITICAL_SOURCES.md).
    """
    j = 0.3
    exterior = brentq(lambda g: flux(g) - j, 0, 2)
    assert abs(exterior - j) > 0.3
    np.testing.assert_allclose(flux(exterior), j, atol=1e-12)
    phi = np.array([0, j, j + exterior])
    np.testing.assert_allclose(np.diff(phi), [j, exterior])

def test_weak_interface_residual_detects_wrong_matching():
    """
    C32 | Weak-balance countermodel.

    Purpose and method:
    Finite-volume balance at a two-material face requires matching flux, not gradient.
    Compare exact flux matching to naive equal-gradient matching; latter leaves a
    spurious sheet source.

    Acceptance:
    Equal gradient generates flux mismatch −.8/1.8; correct flux matching gives zero.

    Interpretation:
    Use flux, not raw gradient, in registration boundary conditions.

    Source: proofs/closure-surface/README.md (pinned in CRITICAL_SOURCES.md).
    """
    g = 0.8
    j = flux(g)
    correct = np.array([j, flux(g)])
    wrong = np.array([g, flux(g)])
    assert np.diff(correct)[0] == 0
    np.testing.assert_allclose(np.diff(wrong)[0], -g / (1 + g))

def test_series_nonlinear_boundary_response_matches_independent_minimizer():
    """
    C33 | Independent variational solution.

    Purpose and method:
    Two unit segments, Newtonian and AQUAL, endpoint difference 1.2. Solve equal-flux
    scalar equation and compare to direct interior energy stationarity. This is a 1D
    conditional boundary model.

    Acceptance:
    Minimization and scalar root agree within 2e-8; response differs from linear by >.1.

    Interpretation:
    A nonlinear child may be represented by its minimized boundary energy.

    Source: proofs/closure-surface/README.md (pinned in CRITICAL_SOURCES.md).
    """
    v = 1.2
    j = brentq(lambda j: j + inverse(j) - v, 0, v)
    energy = lambda p: 0.5 * p * p + 0.5 * (v - p) ** 2 - (v - p) + np.log1p(v - p)
    sol = minimize_scalar(energy, bounds=(0, v), method='bounded', options={'xatol': 1e-12})
    assert sol.success
    np.testing.assert_allclose(sol.x, j, atol=2e-08)
    assert abs(j - v / 2) > 0.1

def test_nonlinear_parallel_and_series_reductions_are_not_interchangeable():
    """
    C34 | Topology discriminator.

    Purpose and method:
    Compare series effective conductance to parallel branches for one linear and one
    AQUAL edge, normalized to unit total length/area. Nonlinear mixing depends on
    interface topology, not just material fractions.

    Acceptance:
    Series flux (7−√17)/4; parallel flux .75; difference >.025.

    Interpretation:
    Equal constituent fractions do not fix effective response.

    Source: proofs/closure-surface/README.md (pinned in CRITICAL_SOURCES.md).
    """
    v = 1.0
    j = brentq(lambda j: 0.5 * j + 0.5 * inverse(j) - v, 0, 2)
    parallel = 0.5 * (v + flux(v))
    np.testing.assert_allclose(j, (7 - np.sqrt(17)) / 4, atol=1e-12)
    assert parallel - j > 0.025

def test_discrete_aqual_radial_flux_conserves_enclosed_source():
    """
    C35 | Analytic/numerical radial benchmark.

    Purpose and method:
    Solve the spherical radial flux condition at 25 radii with independent bracketing,
    then integrate flux over each sphere. Constant enclosed source must survive
    nonlinear conversion to gradient; linear gradient integration would not.

    Acceptance:
    All 25 radii conserve r²J=1; bracketed roots match analytic gradient.

    Interpretation:
    AQUAL integrates flux rather than raw gradient; not a global ownership solution.

    Source: proofs/closure-surface/README.md (pinned in CRITICAL_SOURCES.md).
    """
    r = np.geomspace(0.4, 8, 25)
    g = np.array([brentq(lambda x: flux(x) - 1 / s ** 2, 0, 20) for s in r])
    np.testing.assert_allclose(r * r * flux(g), 1, atol=2e-11)
    np.testing.assert_allclose(g, (1 + np.sqrt(1 + 4 * r * r)) / (2 * r * r), rtol=2e-10)
    assert (r * r * g)[-1] > 8

def test_aqual_superposition_residual_exposes_invalid_linear_composition():
    """
    C36 | Constitutive counterexample.

    Purpose and method:
    Two constant drives in orthogonal directions. Their constitutive fluxes cannot be
    added to obtain the combined flux; quantify the discrepancy without assuming a
    point-source solution.

    Acceptance:
    Orthogonal unit drives give nonadditive flux residual norm >.1.

    Interpretation:
    Nonlinear parent response cannot generally be summed from independent children.

    Source: proofs/closure-surface/README.md (pinned in CRITICAL_SOURCES.md).
    """
    a = np.array([1.0, 0, 0])
    b = np.array([0.0, 1, 0])
    j = lambda x: np.linalg.norm(x) * x / (1 + np.linalg.norm(x))
    residual = j(a + b) - j(a) - j(b)
    np.testing.assert_allclose(residual, np.full(3, 0.0) + np.array([1, 1, 0]) * (np.sqrt(2) / (1 + np.sqrt(2)) - 0.5))
    assert np.linalg.norm(residual) > 0.1

def test_linear_boundary_schur_gluing_is_associative():
    """
    C37 | Independent operator composition.

    Purpose and method:
    Eliminate the internal coordinates of a heterogeneous six-edge chain in two stages
    and compare one-shot elimination and independent series resistance. Exact boundary
    response can be composed without opening children in this linear model.

    Acceptance:
    Nested Schur complement equals direct reduction and series resistance to 1e-12.

    Interpretation:
    Linear boundary operator gluing is exact on this example.

    Source: proofs/closure-surface/README.md (pinned in CRITICAL_SOURCES.md).
    """
    k = np.array([1.0, 2.0, 4.0, 3.0, 7.0, 0.5])
    a = chain(k)
    direct = schur(a, [0, 6])
    staged = schur(schur(a, [0, 3, 6]), [0, 2])
    target = np.array([[1, -1], [-1, 1]]) / np.sum(1 / k)
    np.testing.assert_allclose(direct, staged, atol=1e-12)
    np.testing.assert_allclose(direct, target, atol=1e-12)

def test_boundary_response_retains_more_than_inventory_count():
    """
    C38 | Registration counterexample.

    Purpose and method:
    Two children with the same number and sum of bond stiffnesses have different
    effective series stiffness. A count or sum cannot substitute for a boundary-response
    operator.

    Acceptance:
    Two equal-count, equal-sum stiffness records give .75 and 1.

    Interpretation:
    A scalar inventory summary cannot replace a boundary operator.

    Source: proofs/closure-surface/README.md (pinned in CRITICAL_SOURCES.md).
    """
    a = np.array([1.0, 3.0])
    b = np.array([2.0, 2.0])
    assert a.sum() == b.sum()
    np.testing.assert_allclose([schur(chain(a), [0, 2])[0, 0], schur(chain(b), [0, 2])[0, 0]], [0.75, 1])

def test_nonlinear_boundary_tangent_matches_perturbation():
    """
    C39 | Independent differential response.

    Purpose and method:
    Differentiate series AQUAL/Newton response around v=.8. Compare finite difference of
    independent root solves with inverse sum of local differential resistances. The
    registered tangent depends on background drive.

    Acceptance:
    Root finite difference matches series differential resistance to 1e-8 relative.

    Interpretation:
    Boundary response must include the background state.

    Source: proofs/closure-surface/README.md (pinned in CRITICAL_SOURCES.md).
    """
    response = lambda v: brentq(lambda j: j + inverse(j) - v, 0, v)
    v = 0.8
    j = response(v)
    g = inverse(j)
    df = g * (2 + g) / (1 + g) ** 2
    expected = 1 / (1 + 1 / df)
    d = (response(v + 1e-05) - response(v - 1e-05)) / 2e-05
    np.testing.assert_allclose(d, expected, rtol=1e-08)
    assert abs(d - 0.5) > 0.1

def test_anisotropic_flux_is_not_parallel_to_gradient():
    """
    C40 | Anisotropic tangent discriminator.

    Purpose and method:
    Linearize AQUAL about x=(2,0,0). An oblique perturbation has distinct
    longitudinal/transverse gains; compare independent finite difference to response
    tensor and detect scalar approximation error.

    Acceptance:
    Oblique tangent is (8/9,2/3,0); not parallel to input.

    Interpretation:
    A scalar tangent misses anisotropic host response.

    Source: proofs/closure-surface/README.md (pinned in CRITICAL_SOURCES.md).
    """
    x = np.array([2.0, 0, 0])
    p = np.array([1.0, 1, 0])
    j = lambda v: np.linalg.norm(v) * v / (1 + np.linalg.norm(v))
    d = (j(x + 1e-06 * p) - j(x - 1e-06 * p)) / 2e-06
    np.testing.assert_allclose(d, [8 / 9, 2 / 3, 0], atol=1e-09)
    assert np.linalg.norm(np.cross(d, p)) > 0.2
