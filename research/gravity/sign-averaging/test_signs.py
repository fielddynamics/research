"""Thirty tests grouped by the questions in questions.md. No measured constants."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations
from functools import reduce
from operator import xor
import unittest
import numpy as np
import sympy as sp
from scipy.sparse.csgraph import connected_components
import signs as s
from demo import example

o, r = s.o, s.r
eye = lambda n: np.eye(n,dtype=np.int64)
equal = np.testing.assert_array_equal
POINTS = np.array(o.TRIPLES[:,s.ORDER],dtype=np.int64)
W = s.address_walsh()
BASIS = W@POINTS  # scale sqrt(192)
I = eye(21)
ONES = np.ones((21,21),dtype=np.int64)


def address_flip():
    # U = I - 2 I tensor (I-P) tensor P. Return 8 U.
    J = np.ones((4,4),dtype=np.int64)
    return 8*eye(64)-np.kron(eye(4),np.kron(4*eye(4)-J,J))


def shift():
    # Pullback by the transpose of L on addresses, independent of frequency ordering.
    def pull(v):
        a,b,c = v
        return b,c,o.mul(2,a)^b^c
    return eye(64)[[o.WORDS.index(pull(v)) for v in o.WORDS]]


class FreeEvolution(unittest.TestCase):
    def test_01_incidence_vs_walsh(self):
        direct = np.array([[4*int(reduce(xor,(o.mul(i,j) for i,j in zip(x,v)))==0)-1
                            for v in s.LABELS] for x in o.WORDS])
        equal(BASIS,direct)
        equal(direct.T@direct,192*I)

    def test_02_reflection_and_all_shifts(self):
        A,U = shift(),address_flip()
        equal(A@BASIS,np.roll(BASIS,-1,axis=1))
        for w in s.FLIPS:
            equal(U@BASIS,8*BASIS*s.pattern(w))
            U = A@U@A.T

    def test_03_encoder_alignment(self):
        self.assertEqual(s.MIDDLE,[1,4,14,16])
        # Reconstruct the normalized table with integer arithmetic.
        T = np.array(o.T,dtype=int)
        G = np.kron(eye(4),np.kron(np.array(2*o.W,dtype=int)@T,np.array(2*o.W,dtype=int)))
        equal(G@POINTS,4*r.E[:,s.ORDER])
        equal(np.array(o.C,dtype=int)@I[:,s.ORDER],np.roll(I[:,s.ORDER],-1,axis=1))

    def test_04_energy_connects_all_21(self):
        B = s.compressed()
        self.assertEqual(connected_components(B)[0],1)
        self.assertEqual(np.count_nonzero(np.triu(B,1)),89)
        diff = np.array([I[i]-I[j] for i,j in zip(*np.triu(B,1).nonzero())])
        self.assertEqual(r.rank(diff),20)

    def test_05_conserved_energy_witness(self):
        F = r.LOAD@r.E[:,s.ORDER[:2]]
        K = r.graph()[:72,:72]
        plus,minus = F.sum(axis=1),F[:,0]-F[:,1]
        self.assertEqual(Q(int(plus@K@plus-minus@K@minus),216),-2)
        equal((I[0]+I[1])**2,(I[0]-I[1])**2)
        self.assertEqual(int(plus@plus),24)
        self.assertEqual(int(minus@minus),24)

    def test_06_all_slice_orders(self):
        counts = []
        for g in permutations(range(4)):
            B = s.compressed(g)
            self.assertEqual(connected_components(B)[0],1)
            counts.append(np.count_nonzero(np.triu(B,1)))
        self.assertEqual(Counter(counts),{84:12,89:12})

    def test_07_walsh_translation_loss(self):
        D = s.translations()
        equal(D.T@D,192*I)  # normalized by 64*9 gives I/3
        for a,row in enumerate(D):
            perm = np.arange(64)^a
            equal(BASIS.T@BASIS[perm],64*np.diag(row))

    def test_08_only_identity_is_lossless(self):
        D = s.translations()
        equal(np.sum(D**2,axis=1),[189]+[61]*63)
        self.assertFalse(np.array_equal(np.outer(D[0],D[0]),9*I))


class ControlAlgebra(unittest.TestCase):
    def test_09_single_shift_residuals(self):
        S = np.stack([s.pattern(w) for w in s.FLIPS])
        cross = S.T@S
        self.assertEqual(Counter(cross[np.triu_indices(21,1)]),{5:84,9:126})
        equal(np.diag(cross),21*np.ones(21,int))

    def test_10_repeated_independent_shifts(self):
        S = np.stack([s.pattern(w) for w in s.FLIPS])
        pairs = (S[:,None,:]*S[None,:,:]).reshape(-1,21)
        equal(pairs.T@pairs,(S.T@S)**2)
        self.assertGreater((S.T@S).min(),0)

    def test_11_binary_span(self):
        M = np.stack([(1-s.pattern(w))//2 for w in s.FLIPS])
        self.assertEqual(r.rank(M,2),17)
        self.assertEqual(len(s.shortest()),2**17)

    def test_12_four_independent_checks(self):
        H = np.array([[(s.syndrome(1<<i)>>j)&1 for i in range(21)] for j in range(4)])
        self.assertEqual(r.rank(H,2),4)
        self.assertTrue(all(s.syndrome(w)==0 for w in s.FLIPS))
        self.assertEqual(set(s.label(i) for i in range(7)),set(range(1,8)))

    def test_13_cyclic_polynomial(self):
        x = sp.symbols('x')
        m = sp.Poly(sum(x**j for j in s.MIDDLE),x,modulus=2)
        g = sp.gcd(m,sp.Poly(x**21-1,x,modulus=2))
        self.assertEqual(g,sp.Poly((x+1)*(x**3+x**2+1),x,modulus=2))
        for j in range(21):
            residue = sp.rem(x**j,x**3+x**2+1,x,modulus=2)
            self.assertEqual(sum((int(residue.coeff(x,i))%2)<<i for i in range(3)),s.label(j))

    def test_14_shortest_products(self):
        counts = Counter(k.bit_count() for k in s.shortest().values())
        self.assertEqual([counts[i] for i in range(9)],[1,21,210,1330,5985,19467,40635,43011,20412])
        # All distances are 1-Lipschitz on the generator graph, certifying minimality.
        lengths = np.full(1<<21,-1,np.int8)
        U = np.array(list(s.shortest()))
        lengths[U] = list(map(int.bit_count,s.shortest().values()))
        for flip in s.FLIPS:
            self.assertTrue(np.all(abs(lengths[U]-lengths[U^flip])<=1))
        for w,recipe in s.shortest().items():
            self.assertEqual(reduce(xor,(s.FLIPS[k] for k in s.bits(recipe)),0),w)

    def test_15_five_binary_switches(self):
        A = s.weights32()
        equal(A.T@A,32*I)
        for w in s.words(A):
            self.assertIn(w,s.shortest())
        for k in range(32):
            equal(A[k],np.prod(A[[1<<i for i in s.bits(k,5)]],axis=0))
        self.assertLess(2**4,21)


class MinimumSchedule(unittest.TestCase):
    def test_16_paley_by_euler_criterion(self):
        D = np.array([[1 if pow((j-i)%23,11,23)==1 else -1 for j in range(23)]
                      for i in range(23)])
        equal(D,s.H[1:,1:])
        equal(s.H.T@s.H,24*eye(24))

    def test_17_tags_and_even_intersections(self):
        equal(np.bincount(s.TAGS),np.full(8,3))
        B = (1-s.H)//2
        equal((B@B.T)%2,np.zeros((24,24),int))

    def test_18_sign_membership(self):
        A = s.schedule()
        self.assertEqual(np.flatnonzero(s.TAGS==0).tolist(),[0,4,5])
        self.assertTrue(all(s.syndrome(w)==0 and w in s.shortest() for w in s.words(A)))
        equal(A.T@A,24*I)

    def test_19_address_replay(self):
        A,U,ops = shift(),address_flip(),[]
        for _ in range(21):
            ops.append(U)
            U = A@U@A.T
        for w in s.words(s.schedule()):
            out = BASIS
            for j in s.bits(s.shortest()[w]):
                out = ops[j]@out
                self.assertFalse((out%8).any())
                out = out//8
            equal(out,BASIS*s.pattern(w))

    def test_20_cost_search(self):
        self.assertEqual(s.optimize(),(s.CHOICE,7,110,21234))
        costs = [s.shortest()[w].bit_count() for w in s.words(s.schedule())]
        self.assertEqual((max(costs),sum(costs)),(7,110))

    def test_21_all_matrix_units(self):
        A = s.schedule()
        units = np.einsum('ri,rj->rij',A,A)
        equal(units.sum(axis=0),24*I)
        X = np.arange(441).reshape(21,21)
        Q0 = X+X.T+1j*(X-X.T)
        equal((units*Q0).sum(axis=0),24*np.diag(np.diag(Q0)))

    def test_22_positive_weight_barrier(self):
        # Exact combinatorial inequalities used in the general lower bound.
        dots = [21-2*d for d in range(0,22,2)]
        self.assertEqual([a for a in dots if abs(a)<3],[1])
        for m in range(21,24):
            self.assertLess(3*Q(1,21)+(m-3)*Q(1,24),1)
        # Four heavy rows would give a strictly smaller diagonal than this
        # singular positive semidefinite matrix, with unchanged off-diagonals.
        limit = 4*eye(4)-np.ones((4,4),dtype=int)
        equal(limit@np.ones(4,int),np.zeros(4,int))
        self.assertEqual(r.rank(limit),3)
        # Check the complement against the actual attainable endpoint.
        A = s.schedule()
        residual = 24*eye(24)-A@A.T
        equal(residual@residual,24*residual)
        self.assertEqual(r.rank(residual),3)

    def test_23_unique_weights(self):
        A = s.schedule()
        # Gram matrix of flattened outer products.
        gram = (A@A.T)**2
        self.assertEqual(r.rank(gram),24)
        equal(gram@np.ones(24,int),np.full(24,21*24))

    def test_24_every_dropout(self):
        A = s.schedule()
        for i,row in enumerate(A):
            R = np.delete(A,i,axis=0)
            equal(R.T@R,24*I-np.outer(row,row))
            self.assertEqual(np.count_nonzero(R.T@R-23*I),420)

    def test_25_complex_phase_alternative(self):
        x = sp.symbols('x')
        phi = sp.cyclotomic_poly(21,x)
        for k in range(1,21):
            self.assertEqual(sp.rem(sum(x**((j*k)%21) for j in range(21)),phi,x),0)


class Transmission(unittest.TestCase):
    def test_26_recover_coherent_input(self):
        x = (np.arange(1,22)+1j*np.arange(21)[::-1])/32
        for unit in (1,2):
            p,mean = s.trial(unit,x)
            np.testing.assert_allclose(p,abs(x)**2,rtol=0,atol=1e-8)
            V = abs(r.samples(unit,np.pi/2,21))**2
            np.testing.assert_allclose(mean,V@(abs(x)**2),atol=2e-13,rtol=0)

    def test_27_source_ambiguity(self):
        x,y = example()
        p,q = abs(x)**2,abs(y)**2
        equal(r.LOCAL@r.E@np.rint((p-q)*2).astype(int),np.zeros(64))
        np.testing.assert_allclose(s.trial(0,x)[1],s.trial(0,y)[1],atol=1e-13,rtol=0)

    def test_28_recover_product_ratio(self):
        x,y = example()
        for j in (1,2):
            a,b = [s.trial(j,z)[0] for z in (x,y)]
            self.assertAlmostEqual(np.prod(a/b),5/9,places=8)

    def test_29_certify_mean_clocks(self):
        for j in (1,2):
            for stride in (1,2):
                self.assertLess(s.clock(j,stride),Q(1,10**8))

    def test_30_total_power_cannot_certify_determinant(self):
        # Every real signed probe has the same total power for this positive Gram
        # and the identity. The determinant changes and all diagonal entries stay one.
        G = sp.eye(21)
        G[0,1],G[1,0] = sp.I/2,-sp.I/2
        self.assertEqual(set(G.eigenvals()),{sp.Rational(1,2),1,sp.Rational(3,2)})
        A = sp.Matrix(s.schedule())
        self.assertEqual((A*G*A.T).diagonal(),21*sp.ones(1,24))
        self.assertEqual(G.det(),sp.Rational(3,4))
