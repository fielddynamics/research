"""Native H36 transport and measurement: distinguish state, energy, and accessible histories."""
import numpy as np
from scipy.linalg import expm, null_space

def ports(native):
    return np.vstack([f.T for f in native[4]])

def pair(native, filtered=False):
    h, _, _, _, f, _, _, w = native
    if filtered:
        v = np.array([1, 1, 1, 6])
        w = np.outer(v, v) / 54
    b = f[0] @ w @ f[4].T
    return np.block([[h, -b], [-b.T, h]])

def history(h, c, times):
    return np.vstack([c @ expm(-1j * h * t) for t in times])

def test_finite_history_can_reconstruct_native_state(native):
    """
    C01 | Independent numerical reconstruction.

    Purpose and method:
    Finite-time measurement replaces ideal derivatives. Full ports at t=0,.2,.4,.6 must
    reconstruct all 36 complex coordinates by SVD; one snapshot must not. This tests
    known isolated H36, not a physical detector.

    Acceptance:
    SVD minimum > 0.01; reconstruct arbitrary coherent state to 1e-11.

    Interpretation:
    Finite isolated coherent histories are sufficient; noise robustness and unknown
    driving remain open.

    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md (pinned in CRITICAL_SOURCES.md).
    """
    h = native[0]
    c = ports(native)
    r = history(h, c, [0, 0.2, 0.4, 0.6])
    assert np.linalg.matrix_rank(c) < 36
    assert np.linalg.svd(r, compute_uv=False)[-1] > 0.01
    rng = np.random.default_rng(43)
    z = rng.normal(size=36) + 1j * rng.normal(size=36)
    np.testing.assert_allclose(np.linalg.lstsq(r, r @ z, rcond=None)[0], z, atol=1e-11)

def test_sampling_aliases_distinct_native_eigenenergies(native):
    """
    C02 | Native counterexample.

    Purpose and method:
    Sampling once per π aliases eigenvalues 0 and 2. Compare propagator restricted to
    their eigenspaces with a noncommensurate interval; a read clock must avoid this
    alias. No π clock is inferred.

    Acceptance:
    Two eigenstates give equal scalar samples at 0, π, 2π; at t=.3 their readings differ
    >.4.

    Interpretation:
    A sampling law needs an anti-aliasing argument, not simply a count.

    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md (pinned in CRITICAL_SOURCES.md).
    """
    h = native[0]
    e, v = np.linalg.eigh(h)
    a = v[:, np.argmin(abs(e))]
    b = v[:, np.argmin(abs(e - 2))]
    assert np.linalg.norm(h @ a) < 1e-10 and np.linalg.norm(h @ b - 2 * b) < 1e-10
    u = expm(-1j * np.pi * h)
    np.testing.assert_allclose(u @ a, a, atol=1e-10)
    np.testing.assert_allclose(u @ b, b, atol=1e-10)
    c = (a + b).conj() / np.sqrt(2)
    samples = history(h, c[None, :], [0, np.pi, 2 * np.pi])
    np.testing.assert_allclose(samples @ a, samples @ b, atol=1e-10)
    assert abs(c @ expm(-0.3j * h) @ (a - b)) > 0.4

def test_two_cell_receiver_history_exposes_link_choice(native):
    """
    C03 | Native model discriminator.

    Purpose and method:
    Use only receiver full-port histories at eight fixed times. Compare visibility of a
    lateral launch across the two inherited interfaces; measurable histories must
    differ, rather than just instantaneous matrices.

    Acceptance:
    Receiver histories differ in L2 by >.15 for full versus filtered overlap.

    Interpretation:
    A detector could discriminate candidate interface models.

    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md (pinned in CRITICAL_SOURCES.md).
    """
    f = native[4]
    c = np.hstack([np.zeros((32, 36)), ports(native)])
    z = np.r_[f[0] @ np.array([1, -1, 0, 0]) / np.sqrt(2), np.zeros(36)]
    t = np.linspace(0, 0.8, 8)
    full = history(pair(native), c, t) @ z
    filt = history(pair(native, True), c, t) @ z
    assert np.linalg.norm(full - filt) > 0.15
    assert np.linalg.norm(full) > np.linalg.norm(filt)

def test_unknown_neighbor_drive_biases_isolated_inverse(native):
    """
    C04 | Native counterexample.

    Purpose and method:
    Reconstruct a driven source using an isolated-cell observation model. A known two-
    cell evolution with occupied receiver produces residual and state bias; a perfect
    isolated inversion is not valid for arbitrary neighbors.

    Acceptance:
    Isolated inverse incurs state error >.01 and residual >.001.

    Interpretation:
    Include neighbor dynamics or an input estimator in a physical read.

    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md (pinned in CRITICAL_SOURCES.md).
    """
    h = native[0]
    c = ports(native)
    p = pair(native)
    ts = [0, 0.2, 0.4, 0.6]
    rng = np.random.default_rng(12)
    z = rng.normal(size=72)
    z /= np.linalg.norm(z)
    r = history(h, c, ts)
    actual = history(p, np.hstack([c, np.zeros_like(c)]), ts) @ z
    estimate = np.linalg.lstsq(r, actual, rcond=None)[0]
    assert np.linalg.norm(estimate - z[:36]) > 0.01
    assert np.linalg.norm(r @ estimate - actual) > 0.001

def test_energy_reconstruction_is_sensitive_to_phase_not_power(native):
    """
    C05 | Native counterexample.

    Purpose and method:
    Choose an existing native bond and compare equal-coordinate-power states with
    opposite relative phase. Their energy differs by twice the bond magnitude; an
    intensity-only ledger cannot recover it.

    Acceptance:
    Equal populations; energy difference equals twice the existing bond weight.

    Interpretation:
    An intensity ledger is insufficient for phase-sensitive energy.

    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md (pinned in CRITICAL_SOURCES.md).
    """
    h = native[0]
    i, j = np.argwhere(np.triu(h != 0, 1))[0]
    a = np.zeros(36)
    a[[i, j]] = 1 / np.sqrt(2)
    b = a.copy()
    b[j] *= -1
    np.testing.assert_array_equal(a * a, b * b)
    np.testing.assert_allclose(a @ h @ a - b @ h @ b, 2 * h[i, j], atol=1e-12)

def test_owned_energy_continuity_matches_commutator(native):
    """
    C06 | Independent numerical derivative.

    Purpose and method:
    For a native two-cell pair use the inherited symmetric ownership operator
    E_A={P_A,H}/2. The time derivative of its expectation must match i[H,E_A] and cancel
    E_B's derivative. This tests local energy accounting, not mass.

    Acceptance:
    Finite-difference owned energy agrees with commutator to 1e-9; rates cancel.

    Interpretation:
    Symmetric ownership gives a local conservation identity in this model.

    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md (pinned in CRITICAL_SOURCES.md).
    """
    h = pair(native)
    p = np.diag(np.r_[np.ones(36), np.zeros(36)])
    a = (p @ h + h @ p) / 2
    b = h - a
    rng = np.random.default_rng(19)
    z = rng.normal(size=72) + 1j * rng.normal(size=72)
    z /= np.linalg.norm(z)
    rate = lambda e: np.vdot(z, 1j * (h @ e - e @ h) @ z).real

    def e(t):
        u = expm(-1j * h * t) @ z
        return np.vdot(u, a @ u).real
    d = (e(1e-05) - e(-1e-05)) / 2e-05
    assert abs(rate(a)) > 0.0001
    np.testing.assert_allclose([d, rate(a) + rate(b)], [rate(a), 0], atol=1e-09)

def test_local_energy_current_differs_from_probability_current(native):
    """
    C07 | Native operator discriminator.

    Purpose and method:
    Compute norm and owned-energy current operators across the native link. They cannot
    be scalar multiples; local probability transfer is not a sufficient energy transfer
    observable.

    Acceptance:
    Energy-current operator residual after fitting norm current exceeds .5.

    Interpretation:
    A norm-current channel cannot generally stand in for energy transfer.

    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md (pinned in CRITICAL_SOURCES.md).
    """
    h = pair(native)
    p = np.diag(np.r_[np.ones(36), np.zeros(36)])
    a = (p @ h + h @ p) / 2
    j = 1j * (h @ p - p @ h)
    q = 1j * (h @ a - a @ h)
    coeff = np.vdot(j, q) / np.vdot(j, j)
    assert np.linalg.norm(q - coeff * j) > 0.5

def test_graph_distance_controls_first_nonzero_transfer(native):
    """
    C08 | Native short-time asymptotics.

    Purpose and method:
    For a native pair select a connected source/target separated by at least three
    edges. Powers below graph distance must vanish; the first nonzero Taylor coefficient
    predicts propagator transfer at small time. This is not a strict relativistic light
    cone.

    Acceptance:
    For distance 3, lower powers vanish; leading amplitude agrees within 2e-4 relative.

    Interpretation:
    Local hopping gives distance-dependent onset, not a strict causal cone.

    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md (pinned in CRITICAL_SOURCES.md).
    """
    from scipy.sparse.csgraph import shortest_path
    h = pair(native)
    d = shortest_path((h != 0).astype(int), directed=False, unweighted=True)
    i, j = next(((i, j) for i in range(36) for j in range(36, 72) if d[i, j] == 3))
    for k in range(3):
        assert np.linalg.matrix_power(h, k)[j, i] == 0
    expected = np.linalg.matrix_power(h, 3)[j, i] / 6
    assert abs(expected) > 0
    t = 0.002
    observed = expm(-1j * h * t)[j, i] / (1j * t ** 3)
    np.testing.assert_allclose(observed.real, expected, rtol=0.0002)

def test_rank_one_defect_can_brighten_dark_mode(native):
    """
    C09 | Candidate perturbation.

    Purpose and method:
    An onsite defect on a port-supported dark eigenvector breaks its cancellation.
    Verify C H'ψ becomes visible while C Hψ vanishes. One possible symmetry-breaking
    diagnostic, not an inherited defect mechanism.

    Acceptance:
    Original filtered derivative <1e-9; defective derivative >1e-3.

    Interpretation:
    Onsite symmetry breaking can expose hidden energy; physical defects are not
    selected.

    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md (pinned in CRITICAL_SOURCES.md).
    """
    h = native[0]
    c = native[5]
    dark = null_space(np.vstack([h - 2 * np.eye(36), c]))
    assert dark.shape[1] >= 1
    z = dark[:, 0]
    i = np.argmax(abs(z) * np.linalg.norm(c, axis=0))
    assert abs(z[i]) > 0.001
    hp = h.astype(float).copy()
    hp[i, i] += 0.1
    assert np.linalg.norm(c @ h @ z) < 1e-09
    assert np.linalg.norm(c @ hp @ z) > 0.001

def test_nonunitary_observation_is_not_physical_hopping(native):
    """
    C10 | Native operator countermodel.

    Purpose and method:
    The inherited W has singular values below one. Treating W as a standalone step loses
    norm on contrasts; embedding it as a Hermitian coupling conserves norm. Distinguish
    an overlap from a physical evolution law.

    Acceptance:
    Overlap contracts contrast norm below .3; Hermitian embedding preserves norm and
    transfers >.2 amplitude.

    Interpretation:
    Separate a coupling matrix from a physical time propagator.

    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md (pinned in CRITICAL_SOURCES.md).
    """
    w = native[-1]
    z = np.array([1, -1, 0, 0]) / np.sqrt(2)
    assert np.linalg.norm(w @ z) < 0.3
    h = np.block([[np.zeros((4, 4)), w], [w, np.zeros((4, 4))]])
    u = expm(-1j * h) @ np.r_[z, np.zeros(4)]
    np.testing.assert_allclose(np.linalg.norm(u), 1, atol=1e-12)
    assert np.linalg.norm(u[4:]) > 0.2
