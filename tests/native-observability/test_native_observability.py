"""Explorations of what port histories reveal about the native H36 cell."""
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
    """Question: Can a short history of port readings recover a cell's whole state?

    What the model shows: Full-port readings at four times recover all 36 complex
    coordinates; a single snapshot does not.

    Open: Noise and unknown driving are not included.
    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md
    """
    h = native[0]
    c = ports(native)
    r = history(h, c, [0, 0.2, 0.4, 0.6])
    assert np.linalg.matrix_rank(c) < 36
    assert np.linalg.svd(r, compute_uv=False)[-1] > 0.01
    rng = np.random.default_rng(43)
    z = rng.normal(size=36) + 1j * rng.normal(size=36)
    np.testing.assert_allclose(np.linalg.lstsq(r, r @ z, rcond=None)[0], z, atol=1e-11)


def test_two_cell_receiver_history_exposes_link_choice(native):
    """Question: Could a receiving cell tell which kind of link it is joined by?

    What the model shows: Its port history over eight times differs clearly between a
    full and a filtered link.

    Open: Which link the field uses.
    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md
    """
    f = native[4]
    c = np.hstack([np.zeros((32, 36)), ports(native)])
    z = np.r_[f[0] @ np.array([1, -1, 0, 0]) / np.sqrt(2), np.zeros(36)]
    t = np.linspace(0, 0.8, 8)
    full = history(pair(native), c, t) @ z
    filt = history(pair(native, True), c, t) @ z
    assert np.linalg.norm(full - filt) > 0.15
    assert np.linalg.norm(full) > np.linalg.norm(filt)

def test_cell_read_depends_on_neighbours(native):
    """Question: Can a cell be read as if it were alone when its neighbour is active?

    What the model shows: No: reading it with an isolated model leaves a state error and
    a residual, so the read depends on the neighbour.

    Open: This agrees with Proof 26's starting point, that a closure depends on its
    neighbours and so reads them; how it reads them is open.
    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md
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


def test_graph_distance_controls_first_nonzero_transfer(native):
    """Question: How does a signal first reach a site three links away?

    What the model shows: Transfer starts at the third order in time, with the amplitude
    the shortest path predicts.

    Open: Hopping gives an onset set by distance, not a strict light cone.
    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md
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

def test_symmetry_breaking_brightens_dark_mode(native):
    """Question: Can a dark mode become visible at the ports?

    What the model shows: A single onsite change breaks its cancellation, and its energy
    appears in the filtered read.

    Open: Which physical asymmetry, if any, does this.
    Source: research/distributed-vortex-recruitment/research/energy-registration/README.md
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
