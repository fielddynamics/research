"""Finite operator diagnostics; a schedule is not a physical clock."""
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
    """Reconstruct the entire three-stage read operator from 64 basis impulses.

    Expected: Every column agrees with independent bit-parity Walsh H64; omitting
    one axis or reversing address labels changes the operator.
    Scope: Exhaustive finite linear operator check, not autonomous timing.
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
def test_sweep_order_commutes_not_unique(seed):
    """Reverse two distinct tensor-axis transforms.

    Expected: Both orders give the same full vector.
    Scope: Commutation counterexample to unique scheduling.
    """
    x = snapshot(seed)
    assert np.allclose(sweep(sweep(x, 0), 2), sweep(sweep(x, 2), 0))


@pytest.mark.parametrize('seed', [0, 3])
def test_prefix_projection_innovations_partition_energy(seed):
    """Construct four nested prefix projectors and their differences.

    Expected: Innovations reconstruct the snapshot and partition squared norm.
    Scope: Orthogonal information decomposition, not a physical work law.
    """
    x = snapshot(seed)
    ps = [proj(i) for i in range(4)]
    terms = [ps[0] @ x] + [(ps[i] - ps[i - 1]) @ x for i in range(1, 4)]
    assert np.allclose(sum(terms), x)
    assert np.isclose(sum((np.vdot(t, t) for t in terms)), np.vdot(x, x))


@pytest.mark.parametrize('seed', [0, 3])
def test_coarse_record_cannot_recover_subchannel_detail(seed):
    """Project a complex state onto the complement of the channel-resolution subspace.

    Expected: Nonzero fine detail is invisible at face and channel resolution.
    Scope: Finite read observability, not a proof of actual subchannel inventory.
    """
    x = snapshot(seed)
    d = (np.eye(64) - proj(2)) @ x
    assert np.linalg.norm(d) > 1
    assert np.allclose(proj(1) @ d, 0)
    assert np.allclose(proj(2) @ d, 0)


@pytest.mark.parametrize('seed', [0, 3])
def test_reversible_reset_requires_retained_record(seed):
    """Apply an XOR-based reversible record transformation twice and compare with erasure.

    Expected: Both records are recovered; erasure collapses distinct inputs.
    Scope: Candidate logical reset only; no autonomous H36 controller.
    """
    rng = np.random.default_rng(seed)
    a = rng.integers(0, 2, 64)
    b = rng.integers(0, 2, 64)

    def reset(record, scratch):
        return (record.copy(), record ^ scratch)
    record, encoded = reset(a, b)
    restored_record, restored_scratch = reset(record, encoded)
    np.testing.assert_array_equal(restored_record, a)
    np.testing.assert_array_equal(restored_scratch, b)
    erased_a = np.zeros_like(a)
    erased_b = np.zeros_like(b)
    assert not np.array_equal(a, b)
    np.testing.assert_array_equal(erased_a, erased_b)


@pytest.mark.parametrize('seed', [0, 3])
def test_complete_address_permutations_equivalent_in_static_snapshot(seed):
    """Read identical addresses in a shuffled and canonical order with and without
    time-dependent values.

    Expected: Static outputs agree; changing snapshots differ.
    Scope: Protocol consistency benchmark; does not privilege π.
    """
    x = snapshot(seed)
    order = np.random.default_rng(seed + 99).permutation(64)

    def read(schedule, changing=False):
        record = np.empty(64, complex)
        for step, address in enumerate(schedule):
            record[address] = x[address] + (step / 64 if changing else 0)
        return h(64) @ record
    canonical = np.arange(64)
    np.testing.assert_allclose(read(order), read(canonical), atol=1e-12)
    assert np.linalg.norm(read(order, True) - read(canonical, True)) > 0.1
