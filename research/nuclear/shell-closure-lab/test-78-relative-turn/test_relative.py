"""Test 78. A relative label turn synthesized from two signed Walsh operators."""
from pathlib import Path
import sys
import unittest
import sympy as sp

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
import csv
import numpy as np
sys.path.insert(0, str(LAB/'test-77-joint-read'))
from test_joint import I, R, T, J, U, E, F, h, save

rho = (0,3,1,2)
codes = ('001100000', '001010000', '001110000')
with (LAB/'test-65-walsh-keys/chords.csv').open() as handle:
    masks = {row['code']: np.array([1 if ch=='+' else -1 for ch in row['signs']])
             for row in csv.DictReader(handle) if row['code'] in codes}
H = np.array(8*h.W,dtype=np.int64)


def rot(x,k):
    for _ in range(k%3):
        x = rho[x]
    return x


def pairing(p,q):
    return ((p>>1)*(q&1)+(p&1)*(q>>1))%2


def direct_mask(k):
    return np.array([(-1)**(pairing(p,rot(q,k))+int(r!=0)) for p,q,r in h.words])


def perm(fn):
    return I[:,[h.words.index(fn(*w)) for w in h.words]]


def swap(k):
    return perm(lambda p,q,r:(rot(q,k),rot(p,-k),r))


def signed_word(code):
    # Apply D W D W D, representing the two W factors by H/8.
    d = masks[code]
    v = d[:,None]*((H*d)@H)*d
    assert not np.any(v%8)
    return v//8  # eight times the operator


def product(k):
    p = signed_word(codes[k%3])@signed_word(codes[0])
    assert not np.any(p%64)
    return sp.Matrix(p//64)


S = product(1)
C = U[:,4]
Zsin = U[:,5]
plane = sp.Matrix.hstack(C/sp.sqrt(72),Zsin/sp.sqrt(24))
rotation = sp.Matrix([[-1,-sp.sqrt(3)],[sp.sqrt(3),-1]])/2


class RelativeTurn(unittest.TestCase):
    def test_01_reconstruct_masks_from_digits(self):
        for k,code in enumerate(codes):
            np.testing.assert_array_equal(masks[code],direct_mask(k))

    def test_02_flat_and_walsh_negative(self):
        self.assertEqual(len(masks),3)
        for d in masks.values():
            np.testing.assert_array_equal(H@d,-8*d)

    def test_03_chirp_word_is_twisted_swap_times_walsh(self):
        for k,code in enumerate(codes):
            np.testing.assert_array_equal(signed_word(code),-np.array(swap(k),int)@H)

    def test_04_factorization_all_64_inputs(self):
        self.assertEqual(S,perm(lambda p,q,r:(rot(p,1),rot(q,-1),r)))
        self.assertEqual(S,swap(1)*swap(0))
        self.assertEqual(product(2),S.T)

    def test_05_orthogonal_order_three(self):
        self.assertEqual(S*S.T,I)
        self.assertEqual(S**3,I)
        self.assertEqual(S.trace(),4)

    def test_06_common_rotation_is_not_a_relative_turn(self):
        self.assertEqual(R*S,S*R)
        self.assertEqual(R*U,U)
        self.assertNotEqual(S*T,T)

    def test_07_reflection_reverses_turn(self):
        self.assertEqual(J*S*J,S.T)
        self.assertNotEqual(J*S,S*J)

    def test_08_only_the_last_two_coordinates_rotate(self):
        self.assertEqual(S*U[:,:4],U[:,:4])
        self.assertEqual(S*plane,plane*rotation)
        self.assertEqual(plane.T*plane,sp.eye(2))

    def test_09_digit_rotation_agrees_on_quartet_averages(self):
        second = perm(lambda p,q,r:(p,rot(q,1),r))
        self.assertEqual((S-second)*E[2]*T,sp.zeros(64))
        self.assertNotEqual(S,second)

    def test_10_all_three_turns_cancel_only_the_plane(self):
        invariant = (I+S+S.T)/3
        self.assertEqual(invariant*plane,sp.zeros(64,2))
        self.assertEqual(invariant*U[:,:4],U[:,:4])
        self.assertEqual(E[2]*T*(I-invariant),plane*plane.T)


def report():
    for i,(p,q,r) in enumerate(h.words):
        dest = list(S[:,i]).index(1)
        yield dict(index=i,word=f'{p}{q}{r}',output=dest,
                   new_word=''.join(map(str,h.words[dest])),
                   cosine_code=int(C[i]),sine_code=int(Zsin[i]),
                   new_cosine=int(C[dest]),new_sine=int(Zsin[dest]))


if __name__=='__main__':
    if not unittest.main(exit=False).result.wasSuccessful():
        sys.exit(1)
    save(HERE/'permutation.csv',list(report()))
