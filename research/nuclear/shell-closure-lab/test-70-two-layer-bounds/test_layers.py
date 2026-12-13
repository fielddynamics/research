"""Test 70. Sharp two-layer bounds using planar support directions."""
from pathlib import Path
from fractions import Fraction as F
import sys
import unittest
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0, str(LAB/'test-67-quadratic-mixing'))
from functools import lru_cache
from test_quadratic import (H, roots, M36, Y, den, norm, labels, scale, target,
                            carbons, oxygens, check, save, table)


def chambers(P):
    # Probe columns live in R². Sweep both sides of each perpendicular.
    a,b = P
    det = np.outer(a,b)-np.outer(b,a)
    dot = P.T@P
    rows = np.where(det,det,dot)
    signs = np.where(np.vstack((rows, np.where(det,det,-dot)))<0,-1,1)
    return np.unique(signs,axis=0)


def support(P, t):
    signs = chambers(P)
    a,b = [abs(t)@(signs*row).T for row in P]
    return norm(a,b),signs


def serialize(mask):
    return ''.join('+' if v>0 else '-' for v in mask)


def deserialize(text):
    return np.array([1 if c=='+' else -1 for c in text])


def optimize(y,order):
    # AW = address signs followed by spectral signs. WA reverses that order.
    load, P = (y,roots@H) if order=='AW' else (H@y,roots)
    active = np.flatnonzero(load)
    size = 2**(len(active)-1)
    assert 1 <= len(active) <= 16
    # The first active gain is fixed positive by global sign.
    bits = (np.arange(size)[:,None]>>np.arange(len(active)-1))&1
    g = np.column_stack((np.ones(size,dtype=int),1-2*bits))
    t = (g*load[active])@H[active]
    value,signs = support(P,t)
    i,j = np.unravel_index(value.argmax(),value.shape)
    first = np.ones(64,dtype=int)
    first[active] = g[i]
    second = np.where(t[i]<0,-1,1)*signs[j]
    return int(value[i,j]),first,second,size


@lru_cache(None)
def run():
    rows = []
    for order in ('AW','WA'):
        for i,(p,j) in enumerate(labels):
            peak,g,f,count = optimize(Y[i],order)
            ratio = F(peak,9*64**2)/den[i]
            rows.append(dict(order=order,parent=p,omit=j,first_cases=count,peak=str(ratio),
                             keV=float(scale*ratio),reaches=int(ratio>=target),
                             first=serialize(g),second=serialize(f)))
    return rows


def apply(y,order,first,second):
    # Returned vector carries a common factor of 64.
    z = y.copy()
    for tag,mask in zip(order,(first,second),strict=True):
        z = mask*z if tag=='A' else H@(mask*(H@z))
    return z


class Layers(unittest.TestCase):
    def test_01_planar_method_against_exhaustive_small_inputs(self):
        rng = np.random.default_rng(6701)
        for n in range(1,11):
            P = rng.integers(-4,5,(2,n))
            t = rng.integers(-8,9,(5,n))
            full = 1-2*((np.arange(1<<n)[:,None]>>np.arange(n))&1)
            a,b = [t@(full*row).T for row in P]
            np.testing.assert_array_equal(support(P,t)[0].max(axis=1),norm(a,b).max(axis=1))

    def test_02_zero_collinear_and_canceling_columns(self):
        p = np.array([[0,1,-2,1],[0,2,-4,2]])
        t = np.array([[1,-2,1,3],[0,0,0,0]])
        np.testing.assert_array_equal(support(p,t)[0].max(axis=1),[147,0])

    def test_03_first_layer_support_sizes(self):
        for r in run():
            n = (16 if r['omit']==4 else 12) if r['order']=='AW' else (4 if r['omit']==4 else 16)
            self.assertEqual(r['first_cases'],2**(n-1))

    def test_04_witnesses_reproduce_optima_on_original_projector(self):
        for i,r in enumerate(run()):
            z = apply(Y[i%20],r['order'],deserialize(r['first']),deserialize(r['second']))
            self.assertEqual(F(int(z@M36@z),36*64**2)/den[i%20],F(r['peak']))

    def test_05_norm_conservation_for_every_witness(self):
        for i,r in enumerate(run()):
            y = Y[i%20]
            z = apply(y,r['order'],deserialize(r['first']),deserialize(r['second']))
            self.assertEqual(z@z,64**2*(y@y))

    def test_06_every_result_contains_one_walsh_layer(self):
        prior = [r for r in table(LAB/'test-66-walsh-energy/bounds.csv') if r['preparation']=='raw']
        self.assertEqual(len(prior),20)
        for i,r in enumerate(run()):
            self.assertGreaterEqual(F(r['peak']),F(prior[i%20]['peak_fraction']))

    def test_07_every_result_contains_one_address_layer(self):
        for i,r in enumerate(run()):
            n = int(support(roots,Y[[i%20]])[0].max())
            self.assertGreaterEqual(F(r['peak']),F(n,9)/den[i%20])

    def test_08_interior_gains_obey_vertex_bound(self):
        rng = np.random.default_rng(6708)
        for i,r in enumerate(run()):
            for _ in range(20):
                x = apply(Y[i%20],r['order'],*rng.uniform(-1,1,(2,64)))/64
                self.assertLessEqual(x@M36@x/36,float(F(r['peak'])*den[i%20])+1e-12)

    def test_09_same_basis_collapse(self):
        m,n = [deserialize(run()[j]['second']) for j in (1,23)]
        np.testing.assert_array_equal(((H*m)@H)@((H*n)@H),64*(H*(m*n))@H)

    def test_10_continuous_interpolation_reaches_selected_level(self):
        # Scaling one full layer scales the measured power quadratically.
        for i,r in enumerate(run()):
            ratio = F(r['peak'])
            factor = np.sqrt(float(min(target,ratio)/ratio)) if ratio else 0
            z = apply(Y[i%20],r['order'],deserialize(r['first']),factor*deserialize(r['second']))
            self.assertAlmostEqual(z@M36@z/(36*64**2*float(den[i%20])),float(min(target,ratio)),12)


if __name__=='__main__':
    check(Layers)
    save(HERE/'maxima.csv',run())
