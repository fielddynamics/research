"""Explorations of the cube lattice at long wavelengths and of the Walsh gradient read."""
import numpy as np
import pytest
A = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])


def band(k):
    """Return the scalar diamond acoustic eigenvalue at dimensionless wavevector k."""
    return 4 - abs(np.exp(1j * A @ k).sum())


@pytest.mark.parametrize('k', [0.025, 0.05, 0.1, 0.2])
def test_anisotropy_decreases_under_refinement(k):
    """Question: Does the cube lattice look isotropic at long wavelengths?

    What the model shows: The difference between axis and body-diagonal dispersion falls
    by about four each time the spacing halves.

    Open: No physical lattice spacing is inferred.
    Source: research/distributed-vortex-recruitment/latest/README.md
    """

    def delta(s):
        return abs(band(np.array([s, 0, 0])) - band(np.ones(3) * s / np.sqrt(3))) / band(np.array([s, 0, 0]))
    assert np.isclose(delta(k / 2) / delta(k), 0.25, rtol=0.02)


@pytest.mark.parametrize('seed', [0, 3])
def test_walsh_gradient_has_second_order_error(seed):
    """Question: Can the Walsh read of a cube's eight corners give the field's gradient?

    What the model shows: For a smooth field the corner read gives the gradient with an
    error that falls by four as the cube halves.

    Open: A static reconstruction; propagation is separate.
    Source: research/read-settle-register-bridge/READ_SETTLE_REGISTER_BRIDGE.md
    """
    r = np.random.default_rng(seed)
    v = r.normal(size=3)
    v /= np.linalg.norm(v)
    S = np.vstack((A, -A))
    f = lambda l: S.T @ np.sin(l * S @ v) / (8 * l)
    assert np.isclose(np.linalg.norm(f(0.05) - v) / np.linalg.norm(f(0.1) - v), 0.25, rtol=0.01)
