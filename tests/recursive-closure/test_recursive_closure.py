"""Explorations of hierarchical registration: closing in stages, ownership and pointers."""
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
    """Question: Does closing in stages give the same record as closing at once?

    What the model shows: Registering mass and first and second moments through groups
    of four equals registering everything directly.

    Vortex reading: Vortices nest: a small eddy enters the larger flow as one element.

    Open: Shown for additive moments; the nonlinear case is in boundary-response.
    Source: CLOSURE_OF_CLOSURES.md
    """
    m, x = data(seed)
    children = [reg(m[i:i + 4], x[i:i + 4]) for i in range(0, 64, 4)]
    parents = [sum(children[i:i + 4]) for i in range(0, 16, 4)]
    assert np.allclose(sum(parents), reg(m, x))


@pytest.mark.parametrize('index', [0,15,31])
def test_reassignment_updates_both_partitions_and_preserves_inventory(index):
    """Question: When matter snaps to a neighbouring cell, do both records stay correct?

    What the model shows: Rebuilt independently, both cells' records match direct
    recomputation and the total is unchanged; a stale record counts the matter twice.

    Open: The physical crossing, through the stagnation points, is not modelled here.
    Source: CLOSURE_OF_CLOSURES.md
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


@pytest.mark.parametrize('radius', [3.,6.,12.])
def test_pointer_moments_and_exterior_field(radius):
    """Question: How much of a closed object's exterior field do its mass, dipole and quadrupole carry?

    What the model shows: Two distributions with the same mass, first and second
    moments give different near-field forces; the difference fades with distance.

    Open: What a pointer's boundary record holds beyond its moments.
    Source: CLOSURE_OF_CLOSURES.md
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
