"""Test 67. Algebraic constraints on mixed-basis signs, no energy fit."""
import sys
from fractions import Fraction as F
from pathlib import Path
from itertools import product, combinations
from math import isqrt
import unittest

import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0, str(LAB/'test-49-reset-symmetry'))
from verify_symmetry import h, budget, loads, save, table

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def check(case):
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(case))
    if not result.wasSuccessful() or result.testsRun != 10 or result.skipped:
        raise SystemExit(1)


def integer(A):
    assert all(int(x) == x for x in A)
    return np.array(A, dtype=np.int64)


H = integer(h.W*8)
I = np.eye(64, dtype=np.int64)
K30 = integer((h.P*h.T-h.common)*30)
scale, target = [F(str(v)) for v in budget()]
labels, Y = zip(*[((p, j), integer(y).ravel()) for p, j, y in loads()])
Y = np.stack(Y)
stored = Y@K30
den = [F(int(x@y), 30) for x,y in zip(Y, stored)]
carbons = [i for i, (_,j) in enumerate(labels) if j != 4]
oxygens = [i for i, (_,j) in enumerate(labels) if j == 4]
modes = table(LAB/'test-48-mode-routing/modes.csv')
u, w = [np.array([int(r['integer']) for r in modes if r['mode']==name])
        for name in ('responsive','fixed')]
v = (u+w)//2
roots = np.stack((u,v))
M36 = 3*np.outer(u,u)+np.outer(w,w)
chords = table(LAB/'test-65-walsh-keys/chords.csv')
flat = np.array([[1 if c=='+' else -1 for c in r['signs']] for r in chords])
four = flat[[r['exchange']==r['anti_self_dual']=='1' for r in chords]]
a,b = [(s[:,None] >> np.arange(2,-1,-1)) & 1 for s in np.array(h.pairs).T]
terms = list((a+b+a*b).T)
for i,j in combinations(range(3),2):
    terms.append(a[:,i]*b[:,j]+a[:,j]*b[:,i])
    terms.append(a[:,i]*a[:,j]+b[:,i]*b[:,j]+a[:,i]*b[:,j])
coeff = np.array(list(product((0,1),repeat=9)))
diagonal = 1-2*((coeff@terms)%2)
generators = 1-2*(np.array(terms)%2)
ix = np.arange(64)
blocks = sorted({tuple(sorted({8*i+j,8*j+(i^j),8*(i^j)+i})) for i,j in h.pairs})
rep = [q[0] for q in blocks]
C = np.array([H[rep][:,q].sum(axis=1) for q in blocks]).T
expand = np.array([next(i for i,q in enumerate(blocks) if j in q) for j in ix])


def norm(a,b):
    return a*a-a*b+b*b


def nearest(t):
    # A candidate at b=0 gives a finite search radius by 4N = 3a² + (2b-a)².
    best = isqrt(int(t))**2
    limit = isqrt(int(4*(2*t-best)/3))
    for a in range(limit+1):
        b = (a+isqrt(max(0, int(4*t-3*a*a))))//2
        for c in (b,b+1):
            val = norm(a,c)
            if abs(t-val)<abs(t-best):
                best = val
    return best


def rows():
    for d in sorted({den[i] for i in carbons}):
        for name,k in (('raw',1),('stored',30)):
            t = 9*(8*k)**2*d*target
            n = nearest(t)
            yield dict(denominator=str(d),preparation=name,grid_target=str(t),
                       nearest_norm=n, gap_eV=float(1000*scale*target*abs(n-t)/t))


class Quadratic(unittest.TestCase):
    def test_01_flat_masks_span_all_nine_bits_by_products(self):
        codes = [int(r['code'],2) for r in chords]
        reach = {0}
        for code in codes:
            reach |= {k^code for k in reach}
        self.assertEqual(reach,set(range(512)))
        np.testing.assert_array_equal(diagonal[codes],flat)

    def test_02_chirp_converts_between_the_two_bases(self):
        d = diagonal[int('111000000',2)]
        np.testing.assert_array_equal(d[:,None]*((H*d)@H)*d, -8*H)

    def test_03_translations_conjugate_to_signed_modulated_shifts(self):
        # Characterize every first difference by a character and its sign.
        for d in generators:
            diff = d[ix[:,None]^ix]*d
            spectrum = diff@H
            np.testing.assert_array_equal((spectrum!=0).sum(axis=1),np.ones(64))
            np.testing.assert_array_equal(spectrum.max(axis=1)-spectrum.min(axis=1),64*np.ones(64))

    def test_04_walsh_exchanges_all_translations_and_modulations(self):
        for k in ix:
            np.testing.assert_array_equal(H[:,ix^k],H[:,k,None]*H)

    def test_05_cubic_counterexample_leaves_quadratic_family(self):
        d = 1-2*a.prod(axis=1)
        self.assertEqual(np.count_nonzero((d[ix^8]*d)@H),4)

    def test_06_quadratic_layer_column_sizes(self):
        t = diagonal@H
        self.assertEqual(set(np.count_nonzero(t,axis=1)),{1,4,16,64})
        np.testing.assert_array_equal(t%8,np.zeros_like(t))
        for r in t:
            self.assertEqual(len(set(abs(r[r!=0]))),1)

    def test_07_hexagonal_power_identity(self):
        np.testing.assert_array_equal(roots@roots.T,[[12,6],[6,12]])
        np.testing.assert_array_equal(2*roots.T@np.array([[2,-1],[-1,2]])@roots,M36)

    def test_08_stored_denominators_and_projector(self):
        np.testing.assert_array_equal(K30@K30,30*K30)
        self.assertEqual(set(den[i] for i in carbons),{F(47,15),F(58,15),F(6),F(54,5)})
        self.assertTrue(all(d>0 for d in den))

    def test_09_nearest_norm_against_brute_force(self):
        pool = {norm(i,j) for i in range(-30,31) for j in range(-30,31)}
        for k in range(0,1000,11):
            t = F(k,7)
            self.assertEqual(abs(t-nearest(t)),min(abs(t-n) for n in pool))

    def test_10_odd_denominator_survives_all_dyadic_layers(self):
        for r in rows():
            n = F(r['grid_target']).denominator
            self.assertGreater(F(r["grid_target"]),0)
            self.assertGreater(n//(n & -n),1)


if __name__ == '__main__':
    check(Quadratic)
    save(HERE/'lattice.csv', list(rows()))
