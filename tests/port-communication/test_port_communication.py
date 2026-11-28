"""Explorations of transfer between two native cells and of loop phase."""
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
def test_lateral_impulse_distinguishes_transfer_orders(native, i):
    """Question: How quickly does a lateral contrast cross a full link compared with a filtered one?

    What the model shows: Through a full link the receiver's probability grows as
    (4/81)t²; through a filtered link it starts at a higher order in t.

    Open: Which link the field uses; this gives a short-time signature that would tell
    them apart.
    Source: research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py
    """
    z = np.r_[native[4][i] @ np.array([1., -1, 0, 0]) / np.sqrt(2), np.zeros(36)]
    def scaled(filtered, t):
        receiver = (expm(-1j * t * pair(native, i, filtered)) @ z)[36:]
        return np.vdot(receiver, receiver).real / t**2
    full = scaled(False, 0.001)
    np.testing.assert_allclose(full, 4/81, rtol=2e-5, atol=1e-10)
    coarse, fine = scaled(True, 0.002), scaled(True, 0.001)
    assert fine < 1e-6 and fine < 0.35 * coarse + 1e-15


@pytest.mark.parametrize('phi', [0, 0.2, 1.1, np.pi])
def test_loop_flux_not_removable_by_local_phase(phi):
    """Question: Is the phase carried around a closed loop of cells a real quantity, or an artefact of local phase choices?

    What the model shows: Local phase changes alter every edge but leave the loop
    product exp(iφ) and the cosine spectrum unchanged.

    Vortex reading: Circulation around a closed loop is a property of the loop (Kelvin),
    not of any one edge.

    Open: Shown on a six-site ring, not yet on a six-cell H36 network.
    Source: research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py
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
