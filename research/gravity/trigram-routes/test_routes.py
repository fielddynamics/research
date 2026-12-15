"""Exact integer checks of the two representations and balanced read schedule."""
from itertools import combinations, product
from math import factorial
import unittest

import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup

import routes as r
from routes import (A, BITS, D, EDGES, I, INV, J, K, LABELS, NZ, ODD, R, S, SCALE,
                    W8, channel, cross, edge_action, h, inverse, mul, translation)

eq = np.testing.assert_array_equal
SHORT = (1, 2, 2, 1, 4, 6, 3, 2)
LINES = (2, 2, 2, 1, 4, 4, 1, 2, 2, 2)


class Register(unittest.TestCase):
    def test_01_three_radix_four_sweeps(self):
        h4 = np.array([[(-1)**(a*d+b*c) for c,d in product(range(2), repeat=2)]
                       for a,b in product(range(2), repeat=2)])
        keys = [tuple(2*((a>>j)&1)+((b>>j)&1) for j in [2,1,0]) for a,b in h.PAIRS]
        perm = sorted(range(64), key=keys.__getitem__)
        eq(W8[np.ix_(perm,perm)], np.kron(np.kron(h4,h4),h4))
        eq(W8@W8,64*I)
        eq(W8@R,R@W8)
        eq(W8@J,J@W8)

    def test_02_basis_and_complete_skew_projection(self):
        eq(A.T@A,8*np.eye(28,dtype=int))
        eq(A@A.T,4*(I-J))
        eq(J@A,-A)

    def test_03_two_different_negative_spaces(self):
        # Right multiplication by H8, numerator only.
        h8 = np.array([[(-1)**h.dot(a,b) for a in BITS] for b in BITS])
        B = np.kron(np.eye(8,dtype=int),h8)@A
        eq(W8@B,-8*B)
        eq(B@B.T,4*(8*I-W8))
        self.assertFalse(np.array_equal(A@A.T*8,B@B.T))

    def test_04_cross_product_as_field_formula(self):
        for a,b in product(BITS,repeat=2):
            x,y = h.trigram(a), h.trigram(b)
            v = h.mul8(h.power(x,2),h.power(y,4)) ^ h.mul8(h.power(x,4),h.power(y,2))
            self.assertEqual(h.trigram(cross(a,b)),v)
            self.assertEqual(cross(a,b),h.normal(a,b) or 0)

    def test_05_native_orientation_equals_determinant_phase(self):
        for u in BITS:
            phase = np.array([1-2*h.dot(u,cross(a,b)) for a,b in h.PAIRS])
            eq(S[u]@A,phase[:,None]*A)
            eq(S[u]@(I+J),I+J)
            for v in BITS:
                eq(S[u]@S[v],S[u^v])

    def test_06_all_channel_labels(self):
        self.assertEqual(set(LABELS),{(d,k) for d,k in product(BITS,repeat=2) if h.dot(d,k)})
        for a,b in EDGES:
            self.assertEqual(channel(a,b),channel(b,a))

    def test_07_old_frobenius_label_conversion(self):
        different = 0
        for (a,b),(d,k) in zip(EDGES,LABELS):
            x = h.field(a,d)
            old = h.mul8(h.power(x,9),h.power(h.trigram(d),4))
            self.assertEqual(h.trigram(k),h.mul8(h.trigram(d),h.power(old,2)))
            different += int(h.trigram(k)!=old)
        self.assertEqual(different,21)

    def test_08_walsh_as_reciprocal(self):
        eq(W8@A,8*A[:,edge_action(INV)])
        for i,j in enumerate(edge_action(INV)):
            self.assertEqual(LABELS[j],LABELS[i][::-1])

    def test_09_orientation_as_translation(self):
        for u in BITS:
            p = edge_action(translation(u))
            eq(S[u]@A,A[:,p])
            for (d,k),j in zip(LABELS,p):
                self.assertEqual(LABELS[j],(d,k^cross(u,d)))

    def test_10_conjugate_normal_bases(self):
        for seed in [2,h.power(2,2),h.power(2,4)]:
            for a in BITS:
                self.assertEqual(h.trigram(inverse(a),seed),h.power(h.trigram(a,seed),6))


class Differences(unittest.TestCase):
    def test_11_joint_space(self):
        eq(D@D.T,(I+R+R@R)@(I-J))
        eq(D.T@D,6*np.eye(7,dtype=int))

    def test_12_four_per_column(self):
        eq(W8@D,4*D@K)
        eq(K@K,4*np.eye(7,dtype=int))
        eq(K*K,[[h.dot(a,b) for a in NZ] for b in NZ])

    def test_13_power_propagation(self):
        incidence = K*K
        eq(incidence@incidence,2*np.eye(7,dtype=int)+2*np.ones((7,7),dtype=int))
        self.assertFalse(np.array_equal(incidence@incidence,(K@K)**2))

    def test_14_all_orientation_conventions(self):
        for s in product([-1,1],repeat=7):
            v = D*np.array(s)
            eq((v.T@W8@v)**2,24**2*(K*K))

    def test_15_three_binary_control_generators(self):
        for u in BITS:
            signs = [1-2*h.dot(u,n) for n in NZ]
            eq(S[u]@D,D*np.array(signs))
            bits = np.isin(h.c.F,h.recipe(h.mask(u))).astype(int)
            eq((h.c.ENC@bits%2)[ODD],(1-np.array(signs))//2)


class Routing(unittest.TestCase):
    def test_16_full_group_certificate(self):
        self.assertEqual(r.compose(r.step(7),r.compose(r.step(7),r.step(7))),
                         (7,1,2,3,4,5,6,0))
        group = PermutationGroup([Permutation(r.step(u)) for u in (1,2,4)])
        self.assertEqual(group.order(),factorial(8))

    def test_17_restricted_axes(self):
        for marks,order,orbits in [((0,7),12,[1,3,3,3,6,12]),((0,1,7),384,[4,24]),
                                   ((0,1,2),336,[28])]:
            self.assertEqual(len(r.search(marks)),order)
            self.assertEqual(r.orbit_sizes(marks),orbits)

    def test_18_all_pairs_of_marks(self):
        for a,b in combinations(NZ,2):
            self.assertEqual(r.orbit_sizes((0,a,b)),[4,24] if 7 in (a,b,a^b) else [28])

    def test_19_shortest_words(self):
        for marks,expected in [(BITS,SHORT),((1,2,4),LINES)]:
            words = r.search(marks)
            self.assertEqual(len(words),40320)
            self.assertEqual(words[SCALE],expected)
            self.assertEqual(r.route(expected),SCALE)

    def test_20_full_register_lift(self):
        mat = r.block(SHORT)
        eq(mat,r.block(LINES))
        eq(mat@A,8*A[:,edge_action(SCALE)])
        eq(mat@(I+J),8*(I+J))
        eq(np.linalg.matrix_power(mat,7),8**7*I)
        self.assertFalse(np.array_equal(mat,8*I))

    def test_21_contragredient_scaling(self):
        for (d,k),j in zip(LABELS,edge_action(SCALE)):
            self.assertEqual(LABELS[j],(SCALE[d],mul(k,r.BETA)))
        lift = I[:,[8*SCALE[a]+SCALE[b] for a,b in h.PAIRS]]
        mat = r.block(SHORT)
        eq(mat@D,8*lift@D)
        eq(mat@(I-J),8*lift@(I-J))
        self.assertFalse(np.array_equal(mat,8*lift))

    def test_22_singer_shadow(self):
        for a,b in h.PAIRS[1:]:
            i = h.index(a,b)
            j = h.index(SCALE[a],SCALE[b])
            self.assertEqual((j-i)%21,15)
            self.assertEqual((j-i)%7,1)
        # A full Singer advance would fail to commute with trigram exchange.
        self.assertNotEqual((8*1)%21,1)
        self.assertEqual([k for k in range(21) if (8*k-k)%21==0],list(range(0,21,3)))

    def test_23_signed_cycle_and_all_seven_inputs(self):
        block = r.block(SHORT)
        P = D.T@block@D//48
        eq(block@D,8*D@P)
        eq(np.argmax(abs(P),axis=0)+1,[mul(v,r.BETA) for v in NZ])
        eq(sum(abs(np.linalg.matrix_power(P,i)) for i in range(7)),np.ones((7,7),int))
        eq(np.linalg.matrix_power(P,7),np.eye(7,dtype=int))

    def test_24_four_seven_cycles(self):
        p = Permutation(edge_action(SCALE))
        self.assertEqual(p.cycle_structure,{7:4})
        for orb in p.cyclic_form:
            self.assertEqual(len({mul(*LABELS[j]) for j in orb}),1)


class Balance(unittest.TestCase):
    def test_25_exact_schedule(self):
        perms = [p for _,_,p in r.schedule()]
        self.assertEqual(len(set(perms)),56)
        eq(r.visits(perms),2*np.ones((28,28),int))

    def test_26_every_ordered_pair_once(self):
        for a,b in EDGES:
            self.assertEqual({(p[a],p[b]) for _,_,p in r.schedule()},
                             {(x,y) for x in BITS for y in BITS if x!=y})

    def test_27_independent_full_matrix_read(self):
        v = 8*A
        mat = r.block(SHORT)
        count = np.zeros((28,28),dtype=int)
        for _ in range(7):
            for sign in S:
                image = A.T@sign@v
                eq(image%64,np.zeros_like(image))
                count += (image//64)**2
            v = mat@v//8
        eq(count,2*np.ones_like(count))
        eq(v,8*A)

    def test_28_parity_obstruction(self):
        star = {i for i,e in enumerate(EDGES) if 0 in e}
        for triple in combinations(BITS,3):
            triangle = {EDGES.index(e) for e in combinations(triple,2)}
            self.assertIn(len(star&triangle),(0,2))
        self.assertEqual((7*3)%2,1)

    def test_29_one_mark_has_a_stationary_channel(self):
        i = EDGES.index((0,7))
        for p in r.search((0,7)):
            self.assertEqual(edge_action(p)[i],i)
        self.assertEqual(LABELS[i],(7,7))

    def test_30_uniform_powers_do_not_force_decoherence(self):
        ones = np.ones((28,28),dtype=int)
        for _,_,p in r.schedule():
            order = edge_action(p)
            eq(ones[np.ix_(order,order)],ones)
        self.assertFalse(np.array_equal(ones,np.eye(28,dtype=int)))


if __name__ == '__main__':
    unittest.main()
