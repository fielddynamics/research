"""Explorations of circulation and dark modes in the native H36 cell."""
import numpy as np
import pytest
from scipy.linalg import expm, null_space


def axial(z):
    """Return the real axial quadratic read −i(conj(z) × z)."""
    return np.real(-1j * np.cross(z.conj(), z))


@pytest.mark.parametrize('theta', [0, 0.2, 1.2, 2.9])
def test_phase_controls_circulation_at_fixed_intensity(theta):
    """Question: Does the cell's circulation read follow intensity, or phase?

    What the model shows: For two equal orthogonal components the axial read is
    sin θ of their relative phase θ: equal intensity, any circulation.

    Vortex reading: In a water vortex circulation is set by how the flow winds, not by
    how much water there is.

    Open: Which phase winding a settled cell actually carries.
    Source: research/distributed-vortex-recruitment/latest/README.md
    """
    z = np.array([1, np.exp(1j * theta), 0]) / np.sqrt(2)
    assert np.isclose(np.vdot(z, z), 1)
    assert np.allclose(axial(z), [0, 0, np.sin(theta)])


@pytest.mark.parametrize('energy', [0, 2])
def test_dark_modes_under_filtered_and_full_links(native, energy):
    """Question: Can a neighbouring cell pick up the cell's dark modes, flow that never shows at its ports?

    What the model shows: Through a filtered link all five dark modes stay in their
    cell; through a full link at least one couples across, while the filtered port read
    stays zero.

    Vortex reading: Like an eddy enclosed in a basin: whether a neighbouring flow can
    draw it out depends on the opening between them.

    Open: Which interface, full or filtered, the field uses between cells.
    Source: research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md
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
