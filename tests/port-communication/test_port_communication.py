"""Two-cell H36 transport; full and filtered interface are competing models."""
import numpy as np
import pytest
from scipy.linalg import expm


def pair(native, i, filtered=False, phase=0, detuning=0):
    """Assemble the Hermitian two-cell H36 block for matched face i and chosen interface."""
    H, O, A, S, F, C, base, W = native
    if filtered:
        W = np.outer([1, 1, 1, 6], [1, 1, 1, 6]) / 54
    B = -np.exp(1j * phase) * F[i] @ W @ F[i + 4].T
    return np.block([[H, B], [B.conj().T, H + detuning * np.eye(36)]])


@pytest.mark.parametrize('i', range(4))
def test_current_matches_probability_derivative(native, i):
    """Evolve a seeded complex two-cell state forward and backward by a small time step.
    Compare receiver probability derivative with the cross-block current.

    Expected: Numerical derivative equals 2 Im⟨ψ_R,H_RL ψ_L⟩ at every matched face.
    Scope: H36 linear transport identity; not a measured signal velocity.
    """
    H = pair(native, i)
    rng = np.random.default_rng(50 + i)
    z = rng.normal(size=72) + 1j * rng.normal(size=72)
    z /= np.linalg.norm(z)
    dt = 1e-05
    f = lambda t: np.linalg.norm((expm(-1j * H * t) @ z)[36:]) ** 2
    current = 2 * np.imag(np.vdot(z[36:], H[36:, :36] @ z[:36]))
    assert np.isclose((f(dt) - f(-dt)) / (2 * dt), current, atol=1e-09)


@pytest.mark.parametrize('i', range(4))
def test_lateral_impulse_distinguishes_transfer_orders(native, i):
    """Evolve an initially localized lateral contrast under full and filtered links.

    Expected: Full receiver probability divided by t² tends to 4/81; filtered
    probability divided by t² tends to zero. Halving t reduces the latter.
    Scope: Short-time discrimination in the native linear two-cell model.
    """
    z = np.r_[native[4][i] @ np.array([1., -1, 0, 0]) / np.sqrt(2), np.zeros(36)]
    def scaled(filtered, t):
        receiver = (expm(-1j * t * pair(native, i, filtered)) @ z)[36:]
        return np.vdot(receiver, receiver).real / t**2
    full = scaled(False, 0.001)
    np.testing.assert_allclose(full, 4/81, rtol=2e-5, atol=1e-10)
    coarse, fine = scaled(True, 0.002), scaled(True, 0.001)
    assert fine < 1e-6 and fine < 0.35 * coarse + 1e-15


@pytest.mark.parametrize('i', range(4))
def test_center_impulse_initial_response_equal(native, i):
    """Inject the fourth/base channel and compare the two cross-block vectors.

    Expected: Vectors agree and are nonzero.
    Scope: Positive control: base-only probes cannot select an interface.
    """
    z = native[4][i][:, 3]
    a = pair(native, i)[36:, :36] @ z
    b = pair(native, i, True)[36:, :36] @ z
    assert np.allclose(a, b) and np.linalg.norm(a) > 0


@pytest.mark.parametrize('phase', [0, 0.3, 1.7, 3.14])
def test_single_link_phase_is_gauge(native, phase):
    """Conjugate the zero-phase two-cell Hamiltonian by a phase on one whole cell.

    Expected: All matrix entries equal the phase-dressed Hamiltonian.
    Scope: Single-link gauge identity; loops require separate treatment.
    """
    H = pair(native, 0)
    D = np.diag(np.r_[np.full(36, np.exp(1j * phase)), np.ones(36)])
    assert np.allclose(pair(native, 0, phase=phase), D @ H @ D.conj().T)


@pytest.mark.parametrize('i', range(4))
def test_reciprocity_of_time_reversal(native, i):
    """Exponentiate the real symmetric Hamiltonian at t=0.37 for each face.

    Expected: Propagator is symmetric and unitary.
    Scope: Reciprocity in this real time-independent model, not arbitrary magnetic or
    nonlinear dynamics.
    """
    U = expm(-0.37j * pair(native, i))
    assert np.allclose(U, U.T, atol=1e-12)
    assert np.allclose(U.conj().T @ U, np.eye(72), atol=1e-12)


@pytest.mark.parametrize('d', [0, 0.5, 2, 8])
def test_detuned_pair_energy_conserved(native, d):
    """Prepare a coherent two-cell superposition with nonzero energy and propagate at four
    detunings.

    Expected: Norm and energy remain equal to their initial values.
    Scope: Conservation test, not a detuning-dependent transfer-efficiency prediction.
    """
    H = pair(native, 1, detuning=d)
    z = np.r_[native[4][1][:, 3], native[4][5][:, 3]].astype(complex) / np.sqrt(2)
    y = expm(-0.6j * H) @ z
    initial_energy = np.vdot(z, H @ z)
    assert abs(initial_energy) > 0.1
    np.testing.assert_allclose(np.vdot(y, H @ y), initial_energy, atol=1e-11)
    np.testing.assert_allclose(np.linalg.norm(y), 1, atol=1e-12)


@pytest.mark.parametrize('phi', [0, 0.2, 1.1, np.pi])
def test_loop_flux_not_removable_by_local_phase(phi):
    """Diagonalize a six-site ring with uniform phase and apply a nonuniform local gauge.

    Expected: Spectrum matches cosine dispersion and the loop product remains exp(iφ).
    Scope: Minimal ring countermodel, not a full six-cell H36 network.
    """
    H = np.zeros((6, 6), complex)
    for i in range(6):
        H[i, (i + 1) % 6] = np.exp(1j * phi / 6)
        H[(i + 1) % 6, i] = np.exp(-1j * phi / 6)
    expected = np.sort(2 * np.cos((2 * np.pi * np.arange(6) + phi) / 6))
    np.testing.assert_allclose(np.linalg.eigvalsh(H), expected, atol=1e-12)
    gauge = np.diag(np.exp(1j * np.array([0.2, -0.8, 0.5, 1.1, -0.4, 0.7])))
    transformed = gauge @ H @ gauge.conj().T
    loop = lambda matrix: np.prod([matrix[i, (i + 1) % 6] for i in range(6)])
    np.testing.assert_allclose(loop(transformed), np.exp(1j * phi), atol=1e-12)
    np.testing.assert_allclose(np.linalg.eigvalsh(transformed), expected, atol=1e-12)
    if not np.isclose(phi, 0):
        assert not np.isclose(loop(transformed), 1)


@pytest.mark.parametrize('i', range(4))
def test_no_immediate_transfer_to_disconnected_cell(native, i):
    """Remove both cross blocks and exponentiate each disconnected two-cell model.

    Expected: Receiver/source propagator block remains zero.
    Scope: Negative control for coupling, not a finite-speed bound.
    """
    H = pair(native, i)
    H[:36, 36:] = 0
    H[36:, :36] = 0
    assert np.linalg.norm(expm(-0.7j * H)[36:, :36]) < 1e-12
