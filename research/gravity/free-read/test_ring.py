"""Study 13. Geometry, independent synthesis, exact ranks, and clock certificates."""
from itertools import combinations, permutations, product
import unittest
import numpy as np
import sympy as s
import ring as r
import certify as cert


def symmetry(g, reverse=False):
    """Permute tile labels on both chambers, rotating the polar Origin coordinates."""
    S = np.array(r.o.S, int)
    Q = S.T@S[list(g)]//4
    cell = np.zeros((36,36), int)
    cell[0,0] = 1
    cell[1:4,1:4] = Q
    for a,i,j in product(range(2),range(4),range(4)):
        cell[r.o.port(a,i,j),r.o.port(a,g[i],g[j])] = 1
    order = [0,2,1] if reverse else [0,1,2]
    return np.kron(np.eye(3,dtype=int)[order],np.kron(np.eye(2,dtype=int),cell))


class Network(unittest.TestCase):
    def test_preparation(self):
        np.testing.assert_array_equal(r.E.T@r.E,12*np.eye(21))
        np.testing.assert_array_equal(r.LOAD.T@r.LOAD,np.eye(64))
        self.assertFalse((r.SENSOR@r.LOAD).any())

    def test_real_links(self):
        K = r.graph()
        self.assertEqual(K.shape,(216,216))
        np.testing.assert_array_equal(K,K.T)
        self.assertEqual(abs(K).sum(axis=0).max(),126)

    def test_collapsed_quotient(self):
        for filtered in (True,False):
            K = r.graph((0,)*4,1,filtered)
            expected = r.o.bloch((1,)*4,filtered)
            np.testing.assert_array_equal(K,np.array((54 if filtered else 9)*expected,int))

    def test_bloch_exact(self):
        # Integer arithmetic in Z[w], w^2+w+1=0, for both nontrivial characters.
        K = r.graph()
        w = s.Symbol('w')
        for m in (0,1,2):
            phases = tuple(w**(m*d % 3) for d in r.SHIFTS)
            H = (9*r.o.bloch(phases)).subs(s.conjugate(w),w**2)
            for j in range(3):
                row = sum((s.Matrix(K[72*j:72*j+72,72*l:72*l+72])*w**((l*m)%3)
                           for l in range(3)),s.zeros(72))
                diff = row-w**(j*m%3)*H
                self.assertTrue(all(s.rem(x,w*w+w+1,w)==0 for x in set(diff)))

    def test_geometric_fourier_synthesis(self):
        for j in range(3):
            for dt in (np.pi/2,np.pi):
                np.testing.assert_allclose(r.samples(j,dt,21),r.from_bloch(j,dt,21),
                                           atol=2e-13,rtol=0)

    def test_no_injected_phase(self):
        x = np.arange(21) + 1j*np.arange(21)[::-1]
        self.assertAlmostEqual(np.linalg.norm(r.LOAD@r.E@x)/np.sqrt(12),np.linalg.norm(x))
        self.assertTrue(np.isrealobj(r.graph()))

    def test_oriented_labels(self):
        for g,reverse,induced in [((1,0,2,3),False,r.L),((0,1,3,2),True,r.R)]:
            G = symmetry(g,reverse)
            K = r.graph()
            np.testing.assert_array_equal(K@G,G@K)
            np.testing.assert_array_equal(G[:72,:72]@r.LOAD,r.LOAD@induced)
            self.assertEqual(G[0,0],1)
            self.assertEqual(G[72,144],int(reverse))


class Observable(unittest.TestCase):
    def test_bounds(self):
        for M,n,b in [(r.LOCAL,24,17),(r.REMOTE,40,21)]:
            self.assertEqual(s.Matrix(M).to_DM().rank(),n)
            self.assertEqual(s.Matrix(M@r.E).to_DM().rank(),b)

    def test_residue_certificates(self):
        for prime in (1009,1013):
            self.assertTrue(s.isprime(prime))
            for j,T in enumerate(r.jets(prime=prime)):
                self.assertEqual(r.rank(T,prime),40 if j else 24)
                self.assertEqual(r.rank(T@r.E,prime),21 if j else 17)

    def test_leading_rows(self):
        for j,T in enumerate(r.jets()):
            orders = [i+1 for i in r.echelon((T@r.E).T)]
            self.assertEqual(orders,list(range(2,23) if j else range(1,18)))

    def test_reflected_traces(self):
        A,B,C = r.jets()
        self.assertFalse((A-A@r.R).any())
        np.testing.assert_array_equal(B@r.R,C)
        for mat in (A,B,C):
            np.testing.assert_array_equal(mat@r.L,mat)

    def test_hidden_grade(self):
        hidden = s.Matrix.hstack(*s.Matrix(r.LOCAL@r.E).nullspace())
        self.assertEqual(hidden.cols,4)
        coarse = [i for i,(_,_,c) in enumerate(r.o.LABELS) if not c]
        self.assertTrue(hidden[coarse,:].is_zero_matrix)
        self.assertTrue((r.grade_masks()*hidden).is_zero_matrix)

    def test_power_product_counterexample(self):
        h = s.zeros(21,1)
        i,j = [r.o.LABELS.index((0,k,1)) for k in (2,3)]
        h[i],h[j] = 1,-1
        x = s.ones(21,1)/2
        x[i] += s.I/4
        self.assertTrue((s.Matrix(r.LOCAL@r.E)*h).is_zero_matrix)
        self.assertFalse((s.Matrix(r.REMOTE@r.E)*h).is_zero_matrix)
        plus,minus = x+h/4,x-h/4
        p,q = [v.applyfunc(lambda a:s.expand(a*s.conjugate(a))) for v in (plus,minus)]
        self.assertEqual(r.grade_masks()*p,r.grade_masks()*q)
        self.assertEqual(s.prod(p)/s.prod(q),s.Rational(5,9))

    def test_smaller_periods(self):
        for n in (1,2):
            values = [s.Matrix(r.invariant(d)@r.E).to_DM().rank()
                      for d in product(range(n),repeat=4)]
            self.assertEqual(max(values),4 if n==1 else 17)

    def test_all_slice_orders(self):
        for g in permutations(range(4)):
            Z = r.E.reshape(4,16,21)[list(g)].reshape(64,21)
            self.assertEqual([r.rank(A@Z) for A in r.jets()],[17,21,21])

    def test_all_balanced_layouts(self):
        # Six layouts have repeated shift zero and put digit zero on a repeated link.
        layouts = set(permutations(r.SHIFTS))
        self.assertEqual(len(layouts),12)
        for d in layouts:
            target = 21 if d[0]==0 else 19
            self.assertEqual([r.rank(M@r.E) for M in r.jets(d)],[17,target,target])
            self.assertEqual(s.Matrix(r.invariant(d)@r.E).to_DM().rank(),target)

    def test_loss_on_filtered_links(self):
        self.assertEqual([r.rank(M@r.E) for M in r.jets(filtered=True)],[15,12,12])
        # All balanced row/column arrays stay dark under the filtered interface.
        pairs = [(i,j) for i in range(4) for j in range(4)]
        constraints = s.Matrix([[int(i==j==k) for i,j in pairs] for k in range(4)]
                             + [[int(i==k) for i,j in pairs] for k in range(4)]
                             + [[int(j==k) for i,j in pairs] for k in range(4)])
        self.assertEqual(s.kronecker_product(s.eye(4),constraints).multiply(s.Matrix(r.E)).rank(),15)


class Sampling(unittest.TestCase):
    def test_exact_time_bound(self):
        self.assertLess(cert.bounds(),cert.Q(1,10**31))

    def test_integer_certificates(self):
        for j in range(3):
            for stride in (1,2):
                size,_,err = cert.certify(j,stride)
                self.assertEqual(size,21 if j else 17)
                self.assertLess(err,cert.Q(1,10**6))

    def test_independent_fixed_point(self):
        for j in range(3):
            a,b = cert.fixed_rows(j)
            fixed = (a.astype(float)+1j*b.astype(float))/(float(cert.SCALE)*np.sqrt(12))
            np.testing.assert_allclose(fixed,r.samples(j,np.pi/2,42),atol=3e-13,rtol=0)

    def test_raw_reconstruction(self):
        x = np.arange(21)/21+1j*((np.arange(21)%5)-2)/5
        for j in (1,2):
            M = r.samples(j,np.pi/2,21)
            y = r.from_bloch(j,np.pi/2,21)@x
            np.testing.assert_allclose(np.linalg.solve(M,y),x,atol=1e-9,rtol=0)

    def test_power_ambiguity(self):
        M = r.samples(1,np.pi/2,21)
        a,b = np.ones(21),np.arange(21)
        x,y = np.linalg.solve(M,a),np.linalg.solve(M,(-1)**b)
        np.testing.assert_allclose(abs(M@x),abs(M@y),atol=1e-10)
        self.assertEqual(np.linalg.matrix_rank(np.stack([x,y])),2)

    def test_source_grade_recovery(self):
        M = r.samples(0,np.pi/2,17)
        G = np.array(r.grade_masks(),float)
        np.testing.assert_allclose(G@np.linalg.pinv(M)@M,G,atol=1e-10)

    def test_longer_observation(self):
        for unit in (1,2):
            short = np.linalg.cond(r.samples(unit,np.pi/2,21))
            long = np.linalg.cond(r.samples(unit,np.pi/2,84))
            self.assertLess(long,short/5)

    def test_timing_comparison(self):
        for j in (1,2):
            half = np.linalg.cond(r.samples(j,np.pi/2,21))
            full = np.linalg.cond(r.samples(j,np.pi,21))
            self.assertLess(half*20,full)


class Layouts(unittest.TestCase):
    def test_complete_layout_classification(self):
        successes = 0
        for d in product(range(3), repeat=4):
            upper = s.Matrix(r.invariant(d)@r.E).to_DM().rank()
            lower = max(r.rank(A@r.E) for A in r.jets(d))
            self.assertEqual(lower,upper,d)
            valid = len(set(d))==3 and d.count(d[0])==2
            self.assertEqual(upper==21, valid, d)
            successes += int(valid)
        self.assertEqual(successes,18)

    def test_indistinguishable_pair(self):
        for i,j in combinations(range(4),2):
            g = list(range(4))
            g[i],g[j] = g[j],g[i]
            self.assertEqual(s.Matrix((r.I+r.perm(g))@r.E).rank(),21 if i==0 else 19)

    def test_all_four_port_symmetries(self):
        S = np.array(r.o.S,int)
        for g in permutations(range(4)):
            Q = S.T@S[list(g)]//4
            np.testing.assert_array_equal(Q.T@Q,np.eye(3))
            np.testing.assert_array_equal(S@Q,S[list(g)])
