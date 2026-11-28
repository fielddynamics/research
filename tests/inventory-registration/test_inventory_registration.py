"""Energy observability and candidate work-conjugate registration in H36."""
import numpy as np
import pytest
from scipy.linalg import null_space


def dark(native, e):
    """Find the simultaneous filtered, origin and eigenvalue nullspace for energy e."""
    H, O, A, S, F, C, base, W = native
    return null_space(np.vstack([H - e * np.eye(36), C, np.eye(36)[O]]))


@pytest.mark.parametrize('i', range(5))
def test_equal_filtered_history_different_energy(native, i):
    """Choose paired eigenvectors at energies zero and two and evolve at three times.

    Expected: Filtered histories coincide; energy differs by two model units.
    Scope: Native linear hidden-energy obstruction, not proof of a gravitational source.
    """
    from scipy.linalg import expm
    H = native[0]
    C = native[5]
    a, b = (dark(native, 0)[:, i], dark(native, 2)[:, i])
    for time in (0, 0.2, 1.7):
        U = expm(-1j * H * time)
        np.testing.assert_allclose(C @ (U @ a), C @ (U @ b), atol=1e-10)
    np.testing.assert_allclose(b @ H @ b - a @ H @ a, 2, atol=1e-10)


@pytest.mark.parametrize('i', range(5))
def test_central_incident_vertex_cannot_detect_dark_energy(native, i):
    """Apply the symmetric origin-incident work vertex to each dark eigenvector.

    Expected: Both energy eigenspaces are annihilated.
    Scope: Obstruction for this particular candidate vertex only.
    """
    H, O = native[:2]
    P0 = np.zeros_like(H)
    P0[O, O] = 1
    V = (P0 @ H + H @ P0) / 2
    for e in (0, 2):
        assert np.linalg.norm(V @ dark(native, e)[:, i]) < 1e-10


def test_full_port_read_resolves_entire_filtered_dark_subspace(native):
    """Compare observability singular values over both dark eigenspaces together.

    Expected: Filtered read has zero singular values, full read has ten nonzero
    singular values and reconstructs every coefficient in the combined subspace.
    Scope: Finite linear observability, not a claim gravity uses the full ports.
    """
    N = np.column_stack([dark(native,0),dark(native,2)])
    R = np.concatenate(native[4],axis=1).T
    np.testing.assert_allclose(N.T@N,np.eye(10),atol=1e-10)
    assert np.linalg.norm(native[5]@N) < 1e-10
    observed = R@N
    singular = np.linalg.svd(observed,compute_uv=False)
    assert singular[-1] > 0.1
    np.testing.assert_allclose(np.linalg.pinv(observed)@observed,np.eye(10),atol=1e-10)


@pytest.mark.parametrize('offset', [-2., 0.5, 3.])
def test_work_read_requires_energy_zero_convention(native, offset):
    """Shift the Hamiltonian by a scalar and evolve the same normalized state.

    Expected: Density histories remain identical while the summed candidate work
    read shifts by exactly the offset, including in the filtered dark sector.
    Scope: Energy-reference ambiguity for a proposed source, not a GR gauge theorem.
    """
    from scipy.linalg import expm
    H = native[0]; z = dark(native,2)[:,0].astype(complex)
    shifted = H+offset*np.eye(36)
    y = expm(-0.37j*H)@z; ys = expm(-0.37j*shifted)@z
    np.testing.assert_allclose(abs(y)**2,abs(ys)**2,atol=1e-12)
    before = np.real(z.conj()*(H@z)); after = np.real(z.conj()*(shifted@z))
    np.testing.assert_allclose(after-before,offset*abs(z)**2,atol=1e-12)
    np.testing.assert_allclose(sum(after)-sum(before),offset,atol=1e-12)


@pytest.mark.parametrize('seed', [0, 3])
def test_lapse_candidate_vertex_matches_finite_difference(native, seed):
    """Perturb a subset of coordinates with square-root lapse factors and difference the
    energy.

    Expected: Derivative agrees with the anticommutator work vertex.
    Scope: Conditional candidate dressing, not a derivation of lapse dynamics.
    """
    H = native[0]
    r = np.random.default_rng(seed)
    z = r.normal(size=36) + 1j * r.normal(size=36)
    z /= np.linalg.norm(z)
    ids = r.choice(36, 9, replace=False)
    p = np.zeros(36)
    p[ids] = 1
    Q = np.diag(p)
    V = (Q @ H + H @ Q) / 2

    def energy(e):
        D = np.sqrt(1 + e * p)
        y = D * z
        return np.vdot(y, H @ y).real
    eps = 1e-05
    assert np.isclose((energy(eps) - energy(-eps)) / (2 * eps), np.vdot(z, V @ z).real, atol=1e-10)


@pytest.mark.parametrize('theta', [0, 0.2, 0.6, 1.1, 1.57])
def test_dark_superposition_energy_without_filtered_signal(native, theta):
    """Mix zero- and two-energy dark eigenvectors at five angles.

    Expected: Filtered read vanishes while energy follows 2 sin²θ.
    Scope: Continuum of indistinguishable energies in a specific linear observation model.
    """
    H = native[0]
    a = dark(native, 0)[:, 0]
    b = dark(native, 2)[:, 0]
    z = np.cos(theta) * a + np.sin(theta) * b
    assert np.isclose(np.linalg.norm(z), 1)
    assert np.linalg.norm(native[5] @ z) < 1e-10
    assert np.isclose(z @ H @ z, 2 * np.sin(theta) ** 2)
