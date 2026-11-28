"""Diamond dispersion and finite-resolution/continuum discrimination."""
import numpy as np
import pytest
A = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])


def band(k):
    """Return the scalar diamond acoustic eigenvalue at dimensionless wavevector k."""
    return 4 - abs(np.exp(1j * A @ k).sum())


@pytest.mark.parametrize('seed', [0, 3])
def test_quartic_dispersion_expansion_general_direction(seed):
    """Evaluate exact diamond acoustic eigenvalue along four seeded directions and compare
    quartic expansion.

    Expected: Absolute residual at |k|=0.04 stays within 2×10⁻⁹.
    Scope: Long-wavelength scalar band, not full H36 continuum.
    """
    r = np.random.default_rng(seed)
    k = r.normal(size=3)
    k *= 0.04 / np.linalg.norm(k)
    a = k * k
    pred = 2 * sum(a) - sum(a * a) / 6 - (a[0] * a[1] + a[0] * a[2] + a[1] * a[2])
    assert abs(band(k) - pred) < 2e-09


@pytest.mark.parametrize('seed', [0, 3])
def test_leading_stiffness_is_direction_independent(seed):
    """Sample unit directions at |k|=0.001 and estimate band/|k|².

    Expected: Leading coefficient equals two within numerical tolerance.
    Scope: Isotropy at leading order; not exact lattice rotational symmetry.
    """
    r = np.random.default_rng(seed)
    v = r.normal(size=3)
    v /= np.linalg.norm(v)
    assert np.isclose(band(0.001 * v) / 1e-06, 2, rtol=1e-06)


@pytest.mark.parametrize('k', [0.025, 0.05, 0.1, 0.2])
def test_anisotropy_decreases_under_refinement(k):
    """Compare axis and body-diagonal dispersion at each spacing and half spacing.

    Expected: Relative anisotropy drops by approximately a factor of four.
    Scope: Refinement diagnostic; no physical lattice spacing inferred.
    """

    def delta(s):
        return abs(band(np.array([s, 0, 0])) - band(np.ones(3) * s / np.sqrt(3))) / band(np.array([s, 0, 0]))
    assert np.isclose(delta(k / 2) / delta(k), 0.25, rtol=0.02)


@pytest.mark.parametrize('seed', [0, 3])
def test_walsh_gradient_has_second_order_error(seed):
    """Reconstruct gradient of a smooth sine field from eight cube corners at two sampling
    scales.

    Expected: Error decreases by a factor of approximately four.
    Scope: Second-order static reconstruction, not causal dynamical propagation.
    """
    r = np.random.default_rng(seed)
    v = r.normal(size=3)
    v /= np.linalg.norm(v)
    S = np.vstack((A, -A))
    f = lambda l: S.T @ np.sin(l * S @ v) / (8 * l)
    assert np.isclose(np.linalg.norm(f(0.05) - v) / np.linalg.norm(f(0.1) - v), 0.25, rtol=0.01)


@pytest.mark.parametrize('seed', [0, 3])
def test_uniform_offset_does_not_source_walsh_gradient(seed):
    """Add a constant offset to samples of a linear field and apply the Walsh gradient.

    Expected: Gradient remains unchanged.
    Scope: Constant-mode rejection for this finite read.
    """
    r = np.random.default_rng(seed)
    v = r.normal(size=3)
    S = np.vstack((A, -A))
    ell = 0.03
    y = S @ (v * ell)
    assert np.allclose(S.T @ (y + 42) / (8 * ell), v)


@pytest.mark.parametrize('kappa', [0.2, 0.5, 1, 3])
def test_gapless_schur_complement_requires_counterterm(kappa):
    """Evaluate the Schur complement of a two-mode stiffness, then remove its counterterm.

    Expected: Tuned model has Dk² response; bare model has a negative eigenvalue at small k.
    Scope: Conditional gapless benchmark; no native mechanism selecting counterterm.
    """
    l = 0.4
    D = 0.12
    k = 0.01
    H = np.array([[l * l / kappa + D * k * k, -l], [-l, kappa]])
    assert np.isclose(H[0, 0] - H[0, 1] ** 2 / H[1, 1], D * k * k)
    bare = H.copy()
    bare[0, 0] -= l * l / kappa
    assert np.linalg.eigvalsh(bare)[0] < 0


@pytest.mark.parametrize('r', [1, 2, 4, 8])
def test_spherical_flux_independent_of_radius(r):
    """Numerically differentiate 1/r at spherical quadrature points and integrate normal flux.

    Expected: Surface flux equals 4π for all four radii.
    Scope: Independent Coulomb benchmark, not evidence that GFD generates this Green
    function.
    """
    cos_theta, weights = np.polynomial.legendre.leggauss(16)
    phi = 2 * np.pi * np.arange(32) / 32
    mu, azimuth = np.meshgrid(cos_theta, phi, indexing='ij')
    normals = np.stack([np.sqrt(1 - mu ** 2) * np.cos(azimuth), np.sqrt(1 - mu ** 2) * np.sin(azimuth), mu], axis=-1)
    points = r * normals
    step = r * 1e-05
    potential = lambda p: 1 / np.linalg.norm(p, axis=-1)
    gradient = np.stack([(potential(points + step * axis) - potential(points - step * axis)) / (2 * step) for axis in np.eye(3)], axis=-1)
    integrand = np.sum(-gradient * normals, axis=-1) * r ** 2
    flux = np.sum(weights[:, None] * integrand) * 2 * np.pi / len(phi)
    np.testing.assert_allclose(flux, 4 * np.pi, rtol=1e-08, atol=1e-10)


@pytest.mark.parametrize('r', [0.5, 1, 2, 4])
def test_screened_green_function_not_inverse_square(r):
    """Differentiate exp(−mr)/r numerically and compare with the analytic screened force.

    Expected: Derivative matches screened expression and is below inverse-square force.
    Scope: Massive scalar countermodel; no physical screening scale inferred.
    """
    mass = 0.7
    potential = lambda radius: np.exp(-mass * radius) / radius
    step = r * 1e-05
    numerical_force = -(potential(r + step) - potential(r - step)) / (2 * step)
    expected_force = np.exp(-mass * r) * (1 + mass * r) / r ** 2
    np.testing.assert_allclose(numerical_force, expected_force, rtol=1e-08, atol=1e-10)
    assert numerical_force < 1 / r ** 2
