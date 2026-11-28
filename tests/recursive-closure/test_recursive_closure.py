"""Hierarchical registration under an explicit additive moment model."""
import numpy as np
import pytest


def reg(m, x):
    """Return mass, first moments and flattened raw second moments (13 entries)."""
    return np.r_[sum(m), m @ x, (x.T @ (m[:, None] * x)).ravel()]


def data(seed, n=64):
    """Generate deterministic positive masses and three-dimensional positions."""
    r = np.random.default_rng(seed)
    return (r.uniform(0.1, 2, n), r.normal(size=(n, 3)))


@pytest.mark.parametrize('seed', [0, 3])
def test_nested_registration_is_associative(seed):
    """Aggregate mass, first moments and raw second moments through groups of four.

    Expected: Hierarchical aggregate equals direct registration.
    Scope: Additive moment model, not full nonlinear gravity.
    """
    m, x = data(seed)
    children = [reg(m[i:i + 4], x[i:i + 4]) for i in range(0, 64, 4)]
    parents = [sum(children[i:i + 4]) for i in range(0, 16, 4)]
    assert np.allclose(sum(parents), reg(m, x))


@pytest.mark.parametrize('seed', [0, 3])
def test_incremental_registration_only_updates_ancestor_path(seed):
    """Build the complete four-way tree and change one leaf mass; update only ancestors.

    Expected: Exactly one node changes at each level, and root matches independent
    recomputation.
    Scope: Structural update locality in an explicit additive tree, not physical settlement
    speed.
    """
    masses, positions = data(seed)
    index = seed * 11
    levels = [np.array([reg(masses[i:i + 1], positions[i:i + 1]) for i in range(64)])]
    while len(levels[-1]) > 1:
        levels.append(levels[-1].reshape(-1, 4, 13).sum(axis=1))
    before = [level.copy() for level in levels]
    masses[index] *= 2
    levels[0][index] = reg(masses[index:index + 1], positions[index:index + 1])
    for level in range(1, len(levels)):
        index //= 4
        levels[level][index] = levels[level - 1][4 * index:4 * index + 4].sum(axis=0)
    for old, new in zip(before, levels):
        assert np.count_nonzero(np.any(old != new, axis=1)) == 1
    np.testing.assert_allclose(levels[-1][0], reg(masses, positions), atol=1e-12)


@pytest.mark.parametrize('index', [0,15,31])
def test_reassignment_updates_both_partitions_and_preserves_inventory(index):
    """Move a leaf between disjoint closures and independently rebuild both ledgers.

    Expected: Both registered aggregates equal direct recomputation; global total
    agrees, while stale registration produces an explicit overcount.
    Scope: Additive moment ownership protocol; no physical boundary crossing law.
    """
    m,x = data(12)
    left,right = np.arange(32),np.arange(32,64)
    a,b = reg(m[left],x[left]),reg(m[right],x[right])
    q = reg(m[index:index+1],x[index:index+1])
    left = left[left!=index]; right = np.r_[right,index]
    np.testing.assert_allclose(a-q,reg(m[left],x[left]),atol=1e-12)
    np.testing.assert_allclose(b+q,reg(m[right],x[right]),atol=1e-12)
    np.testing.assert_allclose(a-q+b+q,reg(m,x),atol=1e-12)
    assert abs((a+b+q)[0]-sum(m)) > 0.09


@pytest.mark.parametrize('seed', [0, 3])
def test_translation_of_moments_without_reopening_children(seed):
    """Translate the aggregate using first and raw second moments and compare with translated
    leaves.

    Expected: Mass, first and second moments match direct recomputation.
    Scope: Exact moment transformation; limited information content.
    """
    m, x = data(seed)
    d = np.random.default_rng(seed + 9).normal(size=3)
    r = reg(m, x)
    mass = r[0]
    p = r[1:4]
    Q = r[4:].reshape(3, 3)
    translated = np.r_[mass, p + mass * d, (Q + np.outer(p, d) + np.outer(d, p) + mass * np.outer(d, d)).ravel()]
    assert np.allclose(translated, reg(m, x + d))


@pytest.mark.parametrize('radius', [3.,6.,12.])
def test_same_mass_and_quadrupole_can_hide_higher_multipoles(radius):
    """Compare two collinear positive distributions with identical first two moments.

    Expected: Registered moments agree but direct external force differs; the
    relative discrepancy shrinks in the far field.
    Scope: Counterexample to exact finite-moment boundary compression, even in Newtonian gravity.
    """
    a = np.array([[-1.,0,0],[1.,0,0]])
    b = np.array([[-2.,0,0],[0.,0,0],[2.,0,0]])
    ma,mb = np.ones(2),np.array([0.25,1.5,0.25])
    np.testing.assert_allclose(reg(ma,a),reg(mb,b),atol=1e-12)
    def delta(r):
        fa = np.sum(ma/(r-a[:,0])**2); fb = np.sum(mb/(r-b[:,0])**2)
        return abs(fa-fb)/fa
    assert delta(radius) > 1e-5
    assert 0 < delta(2*radius) < 0.1*delta(radius)


@pytest.mark.parametrize('r', [8, 16, 32, 64])
def test_quadrupole_improves_far_field_for_symmetric_pair(r):
    """Compare exact symmetric-pair axial potential with monopole and quadrupole truncations.

    Expected: Quadrupole error is smaller, with error ratio 1/r².
    Scope: Far-field Newtonian benchmark, not exact arbitrary AQUAL boundary compression.
    """
    exact = 1 / (r - 1) + 1 / (r + 1)
    mono = 2 / r
    quad = mono + 2 / r ** 3
    assert abs(exact - quad) < abs(exact - mono)
    assert np.isclose((exact - quad) / (exact - mono), 1 / r ** 2)


@pytest.mark.parametrize('depth', [2, 3, 4, 5])
def test_update_cost_scales_with_tree_depth_not_leaf_count(depth):
    """Build scalar four-way trees and update one leaf across four depths.

    Expected: Root increments by one; visits equal depth plus one.
    Scope: Counts update work only; construction still scales with leaf count.
    """
    n = 4 ** depth
    tree = [np.ones(n)]
    while len(tree[-1]) > 1:
        tree.append(tree[-1].reshape(-1, 4).sum(axis=1))
    i = n // 3
    tree[0][i] += 1
    visits = 1
    for level in range(1, len(tree)):
        i //= 4
        tree[level][i] = sum(tree[level - 1][4 * i:4 * i + 4])
        visits += 1
    assert tree[-1][0] == n + 1
    assert visits == depth + 1


@pytest.mark.parametrize('seed', [0, 3])
def test_duplicate_registration_is_not_idempotent_without_identity(seed):
    """Add duplicate contributions then compare with replacement in an identity-keyed ledger.

    Expected: Naive addition overcounts; keyed replacement retains original aggregate.
    Scope: Bookkeeping counterexample, not proof of physical object identity.
    """
    m, x = data(seed)
    a = reg(m[:1], x[:1])
    b = reg(m[1:], x[1:])
    assert not np.allclose(a + a + b, reg(m, x))
    ledger = {0: a, 1: b}
    ledger[0] = a
    assert np.allclose(sum(ledger.values()), reg(m, x))
