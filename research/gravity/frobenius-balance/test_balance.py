import unittest
from itertools import combinations
from collections import Counter
import numpy as np
import sympy as s
from balance import (bright,flip,powers,modular_lie,snapshot,bonds,score,I,H,C,
                     O,E,skew,LABELS,PRIME,loads,vertices)
from walk import (traversal,ports,steps,OBS,trajectory,measure,CERTIFIED)
from experiment import skew as readings


class Geometry(unittest.TestCase):
    def test_filter(self):
        self.assertEqual(C.T*C,39*s.eye(8))
        for i in range(8):
            F=flip(i)
            self.assertEqual(F.T*F,I)
            self.assertEqual(F*C[:,i],-C[:,i])
            self.assertNotEqual(F*H*F,H)

    def test_spans(self):
        for k,n,r in [(1,12,4),(2,19,6),(3,26,8),(4,26,8)]:
            B,P=bright(tuple(range(k)))
            self.assertEqual(B.cols,n)
            self.assertEqual(P.T,P)
            self.assertEqual(P**2,P)
            self.assertEqual(H*P,P*H)
            self.assertEqual(P*O[:,0],O[:,0])
            self.assertEqual((P*E).rank(),r)
            for i in range(8):
                self.assertEqual(P*C[:,i]==C[:,i], k>=3 or i%4<k)
        self.assertEqual(bright((0,1,2))[1]*E,E)
        self.assertEqual(bright((0,1,2))[1],bright((1,2,3))[1])

    def test_same_opposite_span(self):
        for k in (1,2,3):
            base=bright(tuple(range(k)))[1]
            self.assertEqual(base,bright(tuple(range(4,k+4)))[1])

    def test_axis_permutations(self):
        # S4 generators on tetrahedral labels, and inversion. The moment
        # matrices certify equivalence of the generated cyclic subspaces.
        W=C
        perms=[(1,0,2,3,5,4,6,7),(1,2,3,0,5,6,7,4),(4,5,6,7,0,1,2,3)]
        for _ in range(36):
            G=C.T*W
            for perm in perms:
                self.assertEqual(G.extract(perm,perm),G)
            W=H*W

    def test_inversion(self):
        inv=[vertices.index(v^7) for v in vertices]
        for d,k,_ in LABELS:
            S=skew(d,k)
            self.assertEqual(S.extract(inv,inv),(-1)**k.bit_count()*S)
        self.assertEqual(sum(k.bit_count()%2==0 for d,k,g in LABELS),12)


class Mixing(unittest.TestCase):
    def test_modular_lie(self):
        self.assertTrue(s.isprime(PRIME))
        for ids in [(0,),(0,1),(0,5),(0,1,2),(0,1,6)]:
            n=bright(ids)[0].cols
            self.assertEqual(modular_lie(ids),(n*(n-1)//2,n*(n+1)//2))

    def test_power_costs(self):
        for k,bound in enumerate([s.Rational(13,324),s.Rational(11,300),
                                  s.Rational(1,28),s.Rational(1,28)],1):
            self.assertEqual(score(powers(tuple(range(k)))),bound)

    def test_28_equal(self):
        w=powers((0,1,2))
        self.assertEqual(w,4*s.ones(28,1)/351)
        self.assertEqual(loads(w)/sum(w),s.ones(7,1)/7)
        self.assertEqual(score(loads(w))/4,score(w))

    def test_snapshot_moments(self):
        self.assertEqual(snapshot(),([3]*7,s.Rational(1,12),s.Rational(11,240)))
        for i,j in combinations(range(28),2):
            A=skew(*LABELS[i][:2])
            B=skew(*LABELS[j][:2])
            cross=A.T*B
            self.assertEqual(cross.trace(),0)
            self.assertEqual(cross.T*cross,s.eye(8))
            self.assertTrue(cross.T==cross or cross.T==-cross)

    def test_norm_energy_and_currents(self):
        B,P=bright((0,1,2))
        self.assertEqual((O.T*H*O)[0,0],0)
        self.assertEqual((P*H).trace()/B.cols,-s.Rational(5,13))
        j=bonds((0,1,2))
        self.assertEqual(Counter(j.values()),{s.Rational(1,351):44,s.Rational(7,4212):48,
                          s.Rational(19,22464):24,s.Rational(49,50544):12})
        self.assertEqual(sum(j.values()),s.Rational(1997,24*351))

    def test_bond_subsets(self):
        B=E.T*H*E
        self.assertEqual({vertices[i]^vertices[j] for i,j in combinations(range(8),2)
                          if B[i,j]}, {1,2,4})
        self.assertEqual(sum(d in (1,2,4) for d,k,g in LABELS),12)


class Schedules(unittest.TestCase):
    def test_addresses(self):
        seq=traversal(333)
        self.assertEqual(len(CERTIFIED),333)
        self.assertEqual(len(set(zip(seq,seq[1:]))),64)
        self.assertEqual(len(set(zip(seq[:-1],seq[1:-1]))),63)

    def test_slots(self):
        self.assertEqual([i for v in range(8) for i in ports(v,'slots')],[1,3,6,5])
        self.assertEqual([i for v in range(8) for i in ports(v,'one_side')],[1,2,3,3,2,1])

    def test_normalization(self):
        for rule in ('slots','independent','paired','one_side'):
            for M in steps(1,rule):
                np.testing.assert_allclose(M.conj().T@M,np.eye(36),atol=1e-13)

    def test_numeric_against_symbolic(self):
        y=np.arange(8)+1j*np.arange(8)**2
        r=2*np.outer(y.imag,y.real).flatten()@OBS.reshape(28,64).T
        np.testing.assert_allclose(r,np.array(readings(s.Matrix(y)),float).flatten())

    def test_finite_walk(self):
        seq=traversal(333)
        for rule,n in [('independent',28),('paired',12),('slots',28),('one_side',28)]:
            r=measure(trajectory(seq,rule))
            self.assertEqual(r['active'],n)
            self.assertLess(r['norm_drift'],1e-10)
            self.assertGreater(r['cost'],1/n)


if __name__=='__main__':
    unittest.main()
