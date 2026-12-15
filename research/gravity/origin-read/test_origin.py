"""Two independent paths: directed tile indices vs geometric vertex intersections."""
import unittest
from itertools import product, combinations
from collections import Counter
from fractions import Fraction
from pathlib import Path
import sys
import numpy as np
import sympy as s

import origin as o
from certificate import enclosure

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'clock-alignment'))
import clock as ref

SIGNS = list(product((1, -1), repeat=4))
COMPLEX = (1, s.I, -1, -s.I)
F = range(4)


class Frame(unittest.TestCase):
    def test_frame(self):
        self.assertEqual(o.T.T*o.T, 4*s.eye(4))
        self.assertEqual(o.W, (o.T/2)[[0, 1, 3, 2], :])
        self.assertEqual(o.W**2, s.eye(4))
        self.assertEqual(o.W, ref.p.W)

    def test_three_sweeps(self):
        A = s.kronecker_product(o.W, o.W, o.W)
        def entry(x, y):
            a, b, c = [o.mul(i, j) for i, j in zip(x, y)]
            return (-1)**o.tr(a ^ b ^ c)
        M = s.Matrix([[entry(x, y) for x in o.WORDS] for y in o.WORDS])
        self.assertEqual(8*A, M)
        self.assertEqual(M*M.T, 64*s.eye(64))

    def test_projective_bundles(self):
        self.assertEqual(o.TRIPLES.T*o.TRIPLES, 3*s.eye(21))
        self.assertEqual(Counter(2 if c else 1 if b else 0 for a,b,c in o.LABELS),
                         {0: 1, 1: 4, 2: 16})
        self.assertEqual(o.C**21, s.eye(21))
        for j in (3, 7):
            self.assertEqual((o.C**j).trace(), 0)

    def test_area_vs_hodge(self):
        self.assertEqual(o.Y, ref.p.encoder()[15:, :])
        self.assertEqual(o.Y*o.Y.T, s.eye(3))
        for row in o.Y.tolist():
            X = s.Matrix(4, 4, row)
            self.assertEqual(X, -X.T)
            self.assertEqual(X*s.ones(4, 1), s.zeros(4, 1))

    def test_independent_comparisons(self):
        C, B, D = ref.reduced()
        self.assertEqual(o.C, C)
        for Q, E in [(B, o.FIRST), (D, o.OTHER)]:
            self.assertEqual(E.T*E, Q)
            self.assertEqual(Q.rank(), 4)
            self.assertEqual(Q*Q, Q)

    def test_no_hidden_projection(self):
        for P, Q in zip(ref.pieces(), ref.reduced()[1:]):
            self.assertEqual(P*o.TRIPLES, o.TRIPLES*Q)

    def test_spectator_pattern(self):
        a,b,c,d = s.symbols('a b c d')
        Z = s.Matrix([a,a,a,b,c,d,c,d,b,d,b,c])
        E = o.FIRST
        self.assertEqual(E*E.T*Z, Z)
        self.assertEqual(E.rank(), 4)


class Geometry(unittest.TestCase):
    def test_full_72_by_tile_intersection(self):
        order = ref.n.O+[int(i) for f in ref.n.F for i in f.argmax(0)]
        perm = order+[36+i for i in order]
        for p in (o.PH, COMPLEX):
            for mode in (False, True):
                H = ref.cell72(mode, phases=p)
                self.assertEqual(H.extract(perm, perm), o.bloch(p, mode))
        self.assertEqual(ref.PATH[perm, :], o.LIFT)

    def test_origin_drive_distinct(self):
        # Earlier Stage IX winding has zero row sums and nonzero column sums.
        A = s.zeros(36, 3)
        for i, j in product(F, F):
            if i != j:
                A[o.port(0, i, j), :] = o.S[i, :]+3*o.S[j, :]
        self.assertEqual((o.isolated()**2*A)[:4, :], s.zeros(1,3).col_join(-32*s.eye(3)))
        self.assertEqual(o.moments()[2], s.zeros(8, 12))

    def test_gamma_chain(self):
        self.assertEqual(o.bloch((1,)*4)*o.LIFT,
                         o.LIFT*s.kronecker_product(o.K, s.eye(3)))

    def test_filtered_isolation(self):
        K = o.K.copy()
        K[1,2] = K[2,1] = 0
        for p in (o.PH, COMPLEX):
            self.assertEqual(o.bloch(p, True)*o.LIFT, o.LIFT*s.kronecker_product(K, s.eye(3)))

    def test_all_time_path(self):
        for p in SIGNS+[COMPLEX, (1,1,s.I,-1)]:
            A = o.path_frame(p)
            self.assertTrue((o.bloch(p)*A-A*o.K).applyfunc(s.expand).is_zero_matrix)
            self.assertEqual(o.O*A, s.zeros(8, 4))
            self.assertEqual(A.rank(), 0 if len(set(p)) == 1 else 4)

    def test_no_recurrence(self):
        x = s.symbols('x')
        self.assertEqual(o.K.charpoly(x).as_expr().expand(),
                         ((x-1)**4-s.Rational(166,81)*(x-1)**2+1).expand())
        e = s.eye(4)[:, 3]
        self.assertNotEqual(s.Matrix.hstack(*(o.K**j*e for j in F)).det(), 0)
        self.assertTrue((s.sqrt(82)).is_irrational)

    def test_moments_vs_cross_product(self):
        for p in SIGNS+[COMPLEX, (s.I, -1, 1, 1)]:
            R = o.moments(p)
            for n in range(3):
                self.assertTrue(R[n].is_zero_matrix)
            self.assertTrue(R[3][:,:3].is_zero_matrix)
            A = -o.h*o.cross(o.S.T*s.Matrix(p).conjugate())/s.sqrt(2)
            self.assertEqual(R[3][5:,3:6].applyfunc(s.expand), A.applyfunc(s.expand))
            self.assertEqual(R[4][5:,:3].applyfunc(s.expand), A.applyfunc(s.expand))
            self.assertTrue(R[4][:5,:3].is_zero_matrix)

    def test_sign_classification(self):
        counts = Counter()
        for p in SIGNS:
            M = o.read(p)
            counts[M.rank()] += 1
            if sum(p) == 0:
                self.assertEqual(M.T*M, s.Rational(64,243)*o.FIRST.T*o.FIRST)
        self.assertEqual(counts, {0: 2, 2: 2, 4: 12})

    def test_unrestricted_vector(self):
        A = o.moments()[4][5:,:3]
        self.assertEqual(A.rank(), 2)
        self.assertEqual(A*s.eye(3)[:,0], s.zeros(3,1))
        self.assertEqual(A.col_join(o.moments(tuple(o.S[:,1]))[4][5:,:3]).rank(), 3)

    def test_all_time_read(self):
        for Z in o.krylov_read():
            a, b = Z[2,1], Z[6,2]
            expect = s.zeros(8,3)
            expect[2,1], expect[3,2], expect[6,2], expect[7,1] = a,-a,b,-b
            self.assertEqual(Z, expect)

    def test_certified_time(self):
        lo, hi = enclosure()
        self.assertTrue(Fraction(69340568328872,10**16) < lo < hi < Fraction(69340568328873,10**16))
        self.assertAlmostEqual(float(lo), o.powers(1)[1], places=13)

    def test_numeric_methods(self):
        for m in (1,3,9,333):
            self.assertLess(o.powers(m)[0], 1e-11)


class Recovery(unittest.TestCase):
    def test_minimum_and_counterexamples(self):
        R = o.read()
        self.assertEqual(o.scan(R, [0]).rank(), 7)
        for shifts, r in [([0,1,2],18), ([0,3,6],20), ([0,7,14],17)]:
            self.assertEqual(o.scan(R, shifts).rank(), r)

    def test_invertible_minor(self):
        D = o.design()/4
        M = s.Matrix.vstack(D,D*o.C**3,D*o.C**6)
        self.assertEqual(M[:20,:20].det(), 2**17)
        self.assertTrue((M*s.ones(21,1)).is_zero_matrix)

    def test_reconstruct_complex_input(self):
        D = o.design()/4
        M = s.Matrix.vstack(D,D*o.C**3,D*o.C**6)
        x = s.Matrix([i*i + s.I*(i%5) for i in range(21)])
        y = M*x
        delta = (M[:20,:20].inv()*y[:20,:]).col_join(s.zeros(1,1))
        self.assertEqual(delta+s.ones(21,1)*(sum(x)-sum(delta))/21, x)

    def test_all_triples(self):
        self.assertEqual(Counter(r for _,_,r in o.scan_table()), {16:3,17:7,18:27,19:60,20:93})


class Selection(unittest.TestCase):
    def test_reference_label_exception(self):
        frame = s.sqrt(3)*o.FIRST[[0,3,4,5],:].T
        self.assertEqual(frame.T*frame, s.eye(4))
        self.assertEqual(frame*frame.T, o.FIRST.T*o.FIRST)
        for i in F:
            p = tuple(1-2*int(j==i) for j in F)
            A = o.read(p)*frame
            eig = (A.T*A*243/64).eigenvals()
            expected = {0:2, s.Rational(9,8):2} if i == 0 else {1:2, s.Rational(5,8):2}
            self.assertEqual(eig, expected)

    def test_symbolic_mean_bound(self):
        # Independent formal variables for q and its conjugate.
        q = s.Matrix(s.symbols('x y z'))
        r = s.Matrix(s.symbols('a b c'))
        F4 = s.sqrt(3)*o.FIRST[:, :]*o.FIRST[[0,3,4,5],:].T
        D = (s.eye(3)*r.dot(q)-q*r.T)
        G = (F4.T*s.kronecker_product(s.eye(4),D)*F4).applyfunc(s.expand)
        self.assertEqual(sum(G[i,i] for i in range(1,4)), 2*r.dot(q))
        self.assertEqual(s.expand(G[1,2]*3), -sum(q[i]*r[(i+1)%3] for i in range(3)))

    def test_fourth_roots_exhaustive(self):
        # Fix the global phase to 1. Test all 64 relative phase triples.
        frame = s.sqrt(3)*o.FIRST[[0,3,4,5],:].T
        optimal = []
        for tail in product((1, -1, s.I, -s.I), repeat=3):
            p = (1,*tail)
            M = o.read(p)*frame
            G = (M.H*M*243/64).applyfunc(s.expand)
            if all(G[i,i] >= 1 for i in range(1,4)):
                if (G[1:,1:]-s.eye(3)).is_positive_semidefinite:
                    optimal.append(p)
        self.assertEqual(set(optimal), set(map(tuple, o.S.T.tolist())))

    def test_independent_kernel_at_two_shifts(self):
        for j in range(1,21):
            self.assertLessEqual(o.scan(o.read(), (0,j)).rank(), 14)


class EndToEnd(unittest.TestCase):
    def test_spectator_one_spans_all_three(self):
        self.assertEqual(o.FIRST[3:6, :].rank(), 3)

    def test_raw_amplitudes_at_pi(self):
        # Use the geometric graph, not the 4-site path or a moment expansion.
        from scipy.linalg import expm
        H = np.array(ref.cell72(phases=o.PH), float)
        origins = ref.n.O+[36+i for i in ref.n.O]
        read = expm(-1j*np.pi*H)[origins, :] @ ref.PN[:, :3]
        measure = np.kron(np.eye(4), read)
        F, D, C = (np.array(A, float) for A in (o.FIRST, o.OTHER, o.C))
        samples = np.vstack([measure@A@np.linalg.matrix_power(C, j)
                             for j in (0,3,6) for A in (F,D)])
        self.assertEqual(np.linalg.matrix_rank(samples, tol=1e-11), 20)
        x = np.arange(21)+1j*np.arange(21)**2/17
        y = samples@x
        actual = np.linalg.lstsq(samples, y, rcond=1e-11)[0]+x.mean()
        np.testing.assert_allclose(actual, x, atol=1e-11, rtol=0)
