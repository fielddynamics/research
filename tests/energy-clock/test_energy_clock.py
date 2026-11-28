"""Energy-to-clock and normalization acceptance gates, not a physical lapse derivation."""
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp

def nonlinear(u):
    return 2 * (abs(u) - np.log1p(abs(u)))

def test_uniform_lapse_scales_nonlinear_energy_not_just_argument():
    """
    C41 | Independent derivative benchmark.

    Purpose and method:
    Compare finite-difference common lapse derivatives of N(E0+F(u)) and N E0+F(Nu). The
    naive nonlinear scaling has an extra positive work term. u=.7, E0=1.2; normalized
    benchmark of prior recursive causal work.

    Acceptance:
    Naive common-lapse work differs by 2[ln(1+u)−u/(1+u)] >.2.

    Interpretation:
    Uniform lapse must scale the whole nonlinear energy if it represents common time
    rescaling.

    Source: research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/README.md (pinned in CRITICAL_SOURCES.md).
    """
    u = 0.7
    e = 1.2
    d = 1e-05
    correct = lambda n: n * (e + nonlinear(u))
    wrong = lambda n: n * e + nonlinear(n * u)
    diff = lambda f: (f(1 + d) - f(1 - d)) / (2 * d)
    np.testing.assert_allclose(diff(correct), e + nonlinear(u), atol=1e-10)
    np.testing.assert_allclose(diff(wrong) - diff(correct), 2 * (np.log1p(u) - u / (1 + u)), atol=1e-10)
    assert diff(wrong) - diff(correct) > 0.2

def test_energy_ownership_gauge_preserves_total_not_local_sources(native):
    """
    C42 | Native ownership counterexample.

    Purpose and method:
    Allocate a native link's Hermitian interaction entirely to one cell versus split
    equally. Total energy operator is identical; local source expectations differ on a
    coherent port state. A physical local lapse coupling must select ownership.

    Acceptance:
    Total energy unchanged; local expectation differs >.2.

    Interpretation:
    A microscopic local source law must select how shared energy is assigned.

    Source: research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/README.md (pinned in CRITICAL_SOURCES.md).
    """
    h, _, _, _, f, _, _, w = native
    b = -f[0] @ w @ f[4].T
    interaction = np.block([[np.zeros_like(h), b], [b.T, np.zeros_like(h)]])
    a = np.block([[h, np.zeros_like(h)], [np.zeros_like(h), np.zeros_like(h)]])
    c = np.block([[np.zeros_like(h), np.zeros_like(h)], [np.zeros_like(h), h]])
    z = np.r_[f[0] @ np.ones(4), f[4] @ np.ones(4)] / np.sqrt(8)
    np.testing.assert_allclose(a + c + interaction, a + interaction / 2 + (c + interaction / 2))
    assert abs(z @ (interaction / 2) @ z) > 0.2

def test_mixed_lapse_derivatives_detect_shared_link_energy(native):
    """
    C43 | Candidate lapse derivative.

    Purpose and method:
    For candidate H(N)=DHD, mixed derivative of one link term sqrt(N_A N_B) is one
    quarter of its original energy at N=1. Independent finite differences show local
    clock responses are coupled.

    Acceptance:
    Mixed finite difference matches one quarter link energy to 1e-6 relative.

    Interpretation:
    Local clock derivatives can be coupled under DHD; physical lapse not derived.

    Source: research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/README.md (pinned in CRITICAL_SOURCES.md).
    """
    w = native[-1]
    x = np.ones(4) / 2
    e = -2 * x @ w @ x
    fun = lambda a, b: e * np.sqrt(a * b)
    d = 0.001
    mixed = (fun(1 + d, 1 + d) - fun(1 + d, 1 - d) - fun(1 - d, 1 + d) + fun(1 - d, 1 - d)) / (4 * d * d)
    np.testing.assert_allclose(mixed, e / 4, rtol=1e-06)
    assert abs(mixed) > 0.1

def test_clock_capacity_endpoints_do_not_select_interpolation():
    """
    C44 | Clock countermodel.

    Purpose and method:
    Construct two positive clock factors with the same N(0)=1, N(1)=0 and weak-load
    slope. At interior load they differ; endpoint matching is not a derivation of lapse.

    Acceptance:
    Same endpoints and weak slope; interior difference >.05.

    Interpretation:
    Endpoint constraints alone do not determine clock interpolation.

    Source: research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/README.md (pinned in CRITICAL_SOURCES.md).
    """
    f = lambda x: 1 - x
    g = lambda x: 1 - x + 0.5 * x * x * (1 - x)
    np.testing.assert_allclose([f(0), f(1)], [g(0), g(1)])
    assert abs((g(1e-06) - g(0)) / 1e-06 + 1) < 1e-06
    assert g(0.5) - f(0.5) > 0.05
    assert min((g(x) for x in np.linspace(0, 1, 101))) >= 0

def test_reciprocal_clock_slowing_cannot_create_one_way_transfer():
    """
    C45 | Reciprocity countermodel.

    Purpose and method:
    A real symmetric lapse-dressed two-site hopping matrix with unequal positive lapses
    has reciprocal transition probabilities. Even strong clock asymmetry is not a one-
    way causal horizon.

    Acceptance:
    Unequal lapse transition probabilities identical and nonzero.

    Interpretation:
    Reciprocal slowing does not create one-way causal transfer.

    Source: research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/README.md (pinned in CRITICAL_SOURCES.md).
    """
    h = np.array([[1.0, -0.4], [-0.4, 2.0]])
    d = np.diag(np.sqrt([0.01, 1.0]))
    u = expm(-1j * d @ h @ d * 3)
    np.testing.assert_allclose(abs(u[0, 1]) ** 2, abs(u[1, 0]) ** 2, atol=1e-14)
    assert abs(u[0, 1]) ** 2 > 1e-06

def test_unitary_closed_read_cannot_create_alpha_attenuation():
    """
    C46 | Unitary obstruction.

    Purpose and method:
    The determinant magnitude of a 21-mode unitary evolution is one, not α^(21/2).
    Compute nontrivial random Hermitian generator evolution; attenuation requires
    projection, open subsystem, or other physical mechanism.

    Acceptance:
    Nontrivial unitary has determinant modulus 1 to 1e-12.

    Interpretation:
    Closed reversible evolution cannot generate amplitude attenuation without subsystem
    selection.

    Source: research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/README.md (pinned in CRITICAL_SOURCES.md).
    """
    rng = np.random.default_rng(73)
    a = rng.normal(size=(21, 21))
    h = (a + a.T) / 2
    u = expm(-0.3j * h)
    np.testing.assert_allclose(abs(np.linalg.det(u)), 1, atol=1e-12)
    assert np.linalg.norm(u - np.eye(21)) > 1
    assert abs(np.linalg.det(u)) > (1 / 137) ** (21 / 2) * 10000000000.0

def test_unitary_dilation_accounts_for_missing_attenuated_norm():
    """
    C47 | Constructive toy dilation.

    Purpose and method:
    Embed illustrative gain sqrt(α) into a two-mode unitary rotation. Signal power α,
    complementary power 1−α and total conserved. Gain alone does not identify a native
    sink or fix α.

    Acceptance:
    Signal/complement powers α and 1−α, norm preserved.

    Interpretation:
    A possible missing-channel accounting construction, not a derivation of α.

    Source: research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/README.md (pinned in CRITICAL_SOURCES.md).
    """
    alpha = 1 / 137.035999
    a = np.sqrt(alpha)
    b = np.sqrt(1 - alpha)
    u = np.array([[a, -b], [b, a]])
    output = u @ np.array([1.0, 0])
    np.testing.assert_allclose(u.T @ u, np.eye(2), atol=1e-14)
    np.testing.assert_allclose(output ** 2, [alpha, 1 - alpha])
    assert output[1] ** 2 > 0.99

def test_collective_determinant_not_equal_work_derivative():
    """
    C48 | Work observable discriminator.

    Purpose and method:
    For quadratic energy with 21 equal gains, derivative under common amplitude scaling
    is additive, while determinant is multiplicative. Explicit finite difference checks
    the physical work observable differs from α^21 even when determinant arithmetic is
    exact.

    Acceptance:
    Finite-difference work equals 21α; ratio to determinant exceeds 1e40.

    Interpretation:
    The physical response must select the determinant rather than ordinary quadratic
    work.

    Source: research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/README.md (pinned in CRITICAL_SOURCES.md).
    """
    alpha = 1 / 137.035999
    a = alpha * np.eye(21)
    z = np.ones(21)
    e = lambda s: 0.5 * (s * z) @ a @ (s * z)
    d = (e(1 + 1e-05) - e(1 - 1e-05)) / 2e-05
    np.testing.assert_allclose(d, 21 * alpha, rtol=1e-10)
    assert d / np.linalg.det(a) > 1e+40

def test_eliminating_auxiliary_mode_produces_frequency_dependent_response():
    """
    C49 | Dynamic operator reduction.

    Purpose and method:
    A stable two-coordinate coupled oscillator is driven at several frequencies. Direct
    linear solve matches dynamic Schur complement, while static elimination misses
    finite-frequency susceptibility. No native clock mapping assumed.

    Acceptance:
    Direct frequency solves agree with dynamic Schur complement; static differs >.5.

    Interpretation:
    Static elimination may fail to represent time-dependent response.

    Source: research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/README.md (pinned in CRITICAL_SOURCES.md).
    """
    k = np.array([[3.0, -1.0], [-1.0, 2.0]])
    for w in [0.0, 0.5, 1.0]:
        exact = np.linalg.solve(k - w * w * np.eye(2), [1, 0])[0]
        reduced = 1 / (3 - w * w - 1 / (2 - w * w))
        np.testing.assert_allclose(exact, reduced, atol=1e-12)
    assert abs(np.linalg.solve(k - np.eye(2), [1, 0])[0] - np.linalg.solve(k, [1, 0])[0]) > 0.5

def test_positive_static_stiffness_does_not_fix_propagation_speed():
    """
    C50 | Kinetic countermodel.

    Purpose and method:
    Two oscillator chains have identical positive stiffness but inertial matrices M=I
    and 4I. Step response from the same rest state has identical equilibrium yet time-
    rescaled trajectories. Independently integrate both ODEs to show that a static
    constitutive law cannot determine kinetic calibration or speed.

    Acceptance:
    ODE trajectories match under factor-two time rescaling, but differ >.2 at same time.

    Interpretation:
    Static stiffness alone does not calibrate dynamics or causal speed.

    Source: research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/README.md (pinned in CRITICAL_SOURCES.md).
    """
    k = np.array([[2.0, -1.0], [-1.0, 2.0]])
    f = np.array([1.0, 0])

    def response(mass):
        return solve_ivp(lambda t, y: np.r_[y[2:], np.linalg.solve(mass, f - k @ y[:2])], (0, 4), np.zeros(4), rtol=1e-10, atol=1e-12, dense_output=True)
    a = response(np.eye(2))
    b = response(4 * np.eye(2))
    ts = np.linspace(0, 2, 20)
    np.testing.assert_allclose(a.sol(ts)[:2], b.sol(2 * ts)[:2], atol=1e-09)
    assert np.linalg.norm(a.sol(1)[:2] - b.sol(1)[:2]) > 0.2
