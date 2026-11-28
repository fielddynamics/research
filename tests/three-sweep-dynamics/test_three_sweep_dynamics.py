"""Explorations of the three-sweep Walsh read over the 64 addresses."""
import numpy as np
import pytest


def h(n):
    """Construct the normalized dense Sylvester Walsh matrix for power-of-two n."""
    return np.array([[(-1) ** (i & j).bit_count() for j in range(n)] for i in range(n)]) / np.sqrt(n)


def snapshot(seed):
    """Generate a deterministic complex 64-address snapshot."""
    r = np.random.default_rng(seed)
    return r.normal(size=64) + 1j * r.normal(size=64)


def sweep(x, axis):
    """Apply a normalized four-way Walsh transform along one tensor axis."""
    a = np.moveaxis(x.reshape(4, 4, 4), axis, -1)
    return np.moveaxis(a @ h(4).T, -1, axis).ravel()


def proj(depth):
    """Return the orthogonal projector onto prefix-constant snapshots at a chosen depth."""
    a = np.eye(4 ** depth)
    return np.kron(a, np.ones((4 ** (3 - depth),) * 2) / 4 ** (3 - depth))


def test_three_radix_four_sweeps_equal_walsh_on_complete_basis():
    """Question: Are three four-way sweeps over the 64 addresses the full Walsh read?

    What the model shows: On all 64 basis impulses the three sweeps reproduce the
    64-point Walsh matrix exactly; dropping one sweep or reversing the address labels
    does not.

    Open: How the native dynamics carries out the sweeps in time.
    Source: research/3 sweep understanding/sweep_engine.py
    """
    basis = np.eye(64)
    def compose(v, axes):
        for axis in axes:
            v = sweep(v, axis)
        return v
    matrix = np.column_stack([compose(v, (0,1,2)) for v in basis])
    np.testing.assert_allclose(matrix, h(64), atol=1e-12, rtol=0)
    incomplete = np.column_stack([compose(v,(0,1)) for v in basis])
    assert np.linalg.norm(matrix-incomplete) > 1
    assert np.linalg.norm(matrix-matrix[:,::-1]) > 1


@pytest.mark.parametrize('seed', [0, 3])
def test_prefix_projection_innovations_partition_energy(seed):
    """Question: Do the sequential sub-reads (faces, then channels, then subchannels) divide the snapshot cleanly?

    What the model shows: Each level adds an orthogonal innovation; together they
    rebuild the snapshot and share its squared norm exactly.

    Open: This is an information split, not yet a physical energy law.
    Source: research/3 sweep understanding/sweep_engine.py
    """
    x = snapshot(seed)
    ps = [proj(i) for i in range(4)]
    terms = [ps[0] @ x] + [(ps[i] - ps[i - 1]) @ x for i in range(1, 4)]
    assert np.allclose(sum(terms), x)
    assert np.isclose(sum((np.vdot(t, t) for t in terms)), np.vdot(x, x))


@pytest.mark.parametrize('seed', [0, 3])
def test_subchannel_detail_below_coarse_reads(seed):
    """Question: What does a read that stops at faces or channels leave out?

    What the model shows: A state with only subchannel detail is invisible at face and
    channel resolution, though its norm is nonzero.

    Open: Which depth a closure actually reads to.
    Source: research/3 sweep understanding/sweep_engine.py
    """
    x = snapshot(seed)
    d = (np.eye(64) - proj(2)) @ x
    assert np.linalg.norm(d) > 1
    assert np.allclose(proj(1) @ d, 0)
    assert np.allclose(proj(2) @ d, 0)
