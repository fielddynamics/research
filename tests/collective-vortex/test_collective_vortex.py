"""Native linear modes and exact quadratic axial read; no inserted nonlinear core."""
import numpy as np
import pytest
from scipy.linalg import expm, null_space


def axial(z):
    """Return the real axial quadratic read −i(conj(z) × z)."""
    return np.real(-1j * np.cross(z.conj(), z))


@pytest.mark.parametrize('seed', [0, 3])
def test_axial_covariance_under_proper_rotation(seed):
    """Generate complex three-component states and proper orthogonal rotations.

    Expected: Axial vector transforms as C(Qz)=QC(z).
    Scope: Quadratic axial read, not dynamical vortex creation.
    """
    r = np.random.default_rng(seed)
    z = r.normal(size=3) + 1j * r.normal(size=3)
    Q, _ = np.linalg.qr(r.normal(size=(3, 3)))
    Q[:, 0] *= np.linalg.det(Q)
    assert np.allclose(axial(Q @ z), Q @ axial(z))


@pytest.mark.parametrize('seed', [0, 3])
def test_axial_is_even_under_spatial_parity_odd_under_conjugation(seed):
    """Apply spatial inversion and complex conjugation to the same complex vector.

    Expected: Inversion preserves the axial read; conjugation reverses it.
    Scope: Algebraic chirality; no assignment of physical electric charge.
    """
    r = np.random.default_rng(seed)
    z = r.normal(size=3) + 1j * r.normal(size=3)
    assert np.allclose(axial(-z), axial(z))
    assert np.allclose(axial(z.conj()), -axial(z))


@pytest.mark.parametrize('theta', [0, 0.2, 1.2, 2.9])
def test_phase_controls_circulation_at_fixed_intensity(theta):
    """Vary relative phase between equal-magnitude orthogonal components.

    Expected: Norm stays one and axial component is sin θ.
    Scope: Fixed-intensity counterexample to intensity-only circulation.
    """
    z = np.array([1, np.exp(1j * theta), 0]) / np.sqrt(2)
    assert np.isclose(np.vdot(z, z), 1)
    assert np.allclose(axial(z), [0, 0, np.sin(theta)])


@pytest.mark.parametrize('seed', [0, 3])
def test_axial_bound_and_global_phase_invariance(seed):
    """Use random complex vectors and a common phase shift.

    Expected: Axial magnitude is bounded by total squared norm and phase invariant.
    Scope: Finite complex-vector identity, not physical clock capacity.
    """
    r = np.random.default_rng(seed)
    z = r.normal(size=3) + 1j * r.normal(size=3)
    assert np.linalg.norm(axial(z)) <= np.vdot(z, z).real + 1e-12
    assert np.allclose(axial(z * np.exp(1j * 0.9)), axial(z))


@pytest.mark.parametrize('time', [0.1, 0.5, 1.0, 2.0])
def test_native_evolution_preserves_norm_energy(native, time):
    """Evolve a normalized complex native state at four times.

    Expected: Norm and Hamiltonian expectation are constant.
    Scope: Linear Hermitian dynamics only.
    """
    H = native[0]
    r = np.random.default_rng(918)
    z = r.normal(size=36) + 1j * r.normal(size=36)
    z /= np.linalg.norm(z)
    y = expm(-1j * time * H) @ z
    assert np.isclose(np.vdot(y, y), 1)
    assert np.isclose(np.vdot(y, H @ y), np.vdot(z, H @ z))


@pytest.mark.parametrize('seed', [0, 3])
def test_native_bond_current_continuity(native, seed):
    """Calculate antisymmetric edge currents and direct Schrödinger density derivatives.

    Expected: Net row current equals density derivative at every coordinate.
    Scope: Local continuity for the supplied graph; not physical mass flux.
    """
    H = native[0]
    r = np.random.default_rng(seed)
    z = r.normal(size=36) + 1j * r.normal(size=36)
    z /= np.linalg.norm(z)
    J = 2 * np.imag(z.conj()[:, None] * H * z[None, :])
    derivative = 2 * np.real(z.conj() * (-1j * H @ z))
    assert np.allclose(J, -J.T)
    assert np.allclose(J.sum(axis=1), derivative)


@pytest.mark.parametrize('energy', [0, 2])
def test_dark_subspace_is_invariant_and_filtered_link_cannot_recruit(native, energy):
    """Propagate the entire five-dimensional dark eigenspace through a two-cell link.

    Expected: Filtered links leave all five modes localized and full links couple
    at least one; the full filtered observation remains zero.
    Scope: Linear native transport; distinguishes observation and recruitment.
    """
    H, O, A, S, F, C, base, W = native
    N = null_space(np.vstack([H-energy*np.eye(36), C, np.eye(36)[O]]))
    assert N.shape == (36, 5)
    Z = np.vstack([N, np.zeros_like(N)])
    for i in range(4):
        v = np.array([1,1,1,6]); Wc = np.outer(v,v)/54
        def linked(Wi):
            B = -F[i] @ Wi @ F[i+4].T
            return np.block([[H,B],[B.T,H]])
        y = expm(-0.7j*linked(Wc)) @ Z
        np.testing.assert_allclose(y[:36], np.exp(-0.7j*energy)*N, atol=1e-10)
        assert np.linalg.norm(y[36:]) < 1e-10
        assert np.linalg.norm((linked(W) @ Z)[36:]) > 0.1


@pytest.mark.parametrize('seed', [0, 3])
def test_vortex_perturbation_linear_distance_not_attraction(native, seed):
    """Propagate two nearby states under the same unitary operator.

    Expected: Their distance stays unchanged.
    Scope: Counterexample to attraction in linear evolution; does not rule out nonlinear
    synchronization.
    """
    H = native[0]
    r = np.random.default_rng(seed)
    z = r.normal(size=36) + 1j * r.normal(size=36)
    delta = r.normal(size=36) * 0.001
    U = expm(-0.8j * H)
    assert np.isclose(np.linalg.norm(U @ (z + delta) - U @ z), np.linalg.norm(delta))
