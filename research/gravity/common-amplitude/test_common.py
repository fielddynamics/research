"""Study 12. Exact identities and direct propagation on the 15, 33 and 72 graphs."""
import unittest
from itertools import combinations
import numpy as np
import sympy as s
from scipy.linalg import expm
import common as a

o, p = a.o, a.p
C, P, z = a.C, a.P, a.z
x = np.arange(21)**2/100 + 1j*(np.arange(21)%7-3)


class Scalar(unittest.TestCase):
    def test_embedding(self):
        E = p.encoder()
        self.assertEqual(E.T*E, s.eye(16))
        self.assertEqual(a.TABLE.T*a.TABLE, s.eye(21))
        self.assertEqual(s.kronecker_product(p.I, E[15:, :])*a.TABLE, o.FIRST)
        self.assertTrue(E[0,:].is_zero_matrix)

    def test_means_from_geometry(self):
        E = p.encoder()
        for block, norm, expected in [(E[1:7,:],s.sqrt(6),a.F),
                                      (E[7:11,:],2,a.D), (E[11:15,:],2,a.D)]:
            row = s.ones(1,block.rows)*block/norm
            self.assertEqual(s.kronecker_product(p.I,row)*a.TABLE, expected)

    def test_duplicates(self):
        for A in (a.F, a.D):
            self.assertEqual(A[1,:], A[2,:])
            self.assertEqual(A[1,:], A[3,:])

    def test_silent_uniform(self):
        self.assertTrue((o.FIRST*a.u).is_zero_matrix)
        self.assertTrue((o.OTHER*a.u).is_zero_matrix)
        self.assertEqual(C*a.u, a.u)
        self.assertEqual(a.R*a.u, (3+z)*s.Matrix([3,4]))

    def test_complement(self):
        self.assertTrue((a.F*o.FIRST.T).is_zero_matrix)
        self.assertTrue((a.D*o.FIRST.T).is_zero_matrix)
        self.assertEqual(a.F0.col_join(a.D0).rank(), 4)

    def test_scalar_minor(self):
        q = s.symbols('q')
        b = -3/s.sqrt(2)
        B = s.Matrix([[-1,b,b],[b,0,0],[b,0,2]])
        minor = B.charpoly(q).as_expr()
        full = (q+4)*q*(q-2)*(q-4)
        self.assertEqual(minor, q**3-q**2-11*q+9)
        weights = [minor.subs(q,k)/full.diff(q).subs(q,k) for k in (-4,0,2,4)]
        self.assertEqual(sum(weights), 1)
        self.assertEqual(weights[1:3], [s.Rational(9,32),s.Rational(3,8)])

    def test_ratio_bounds(self):
        for (lo,hi), (i,j) in zip(a.ratio_bounds(), [(-919,-915),(-283,-281)]):
            self.assertTrue(s.Rational(i,1000) < lo < hi < s.Rational(j,1000))

    def test_half_row_by_exponential(self):
        h2, z2, _, _ = a.coefficients()
        np.testing.assert_allclose(a.center(np.pi/2)[:2],h2*np.array(a.R.subs(z,z2),float),atol=1e-13)

    def test_quarter_row_by_exponential(self):
        h2, z2, h0, z0 = a.coefficients()
        calc = 2*h0*np.array(a.R.subs(z,z0),float)-(1-1j)*h2*np.array(a.R.subs(z,z2),float)/2
        np.testing.assert_allclose(a.center(np.pi/4)[:2],calc,atol=1e-13)

    def test_full_endpoint(self):
        H, _ = a.full_cell()
        np.testing.assert_allclose(expm(-1j*np.pi*H), np.array(p.RETURN,float), atol=1e-13)
        np.testing.assert_allclose(a.center(np.pi),0,atol=1e-13)

    def test_central_is_a_mixture(self):
        self.assertNotEqual(a.R[1,0],a.R[1,5])
        self.assertEqual(a.R[1,0],0)
        self.assertEqual(a.R[1,5],3+z)


class Return(unittest.TestCase):
    def test_one_sample_exact(self):
        M = a.stack(a.U,(0,3,6))[:20,:].col_join(a.R[1,:])
        self.assertEqual(s.expand(M.det(method='domain-ge') - 2**19*(z+3)), 0)

    def test_one_sample_raw(self):
        np.testing.assert_allclose(a.one_extra(x),x,atol=1e-11,rtol=0)

    def test_single_setting_bounds(self):
        self.assertEqual(a.V.to_DM().rank(),11)
        self.assertEqual(s.Matrix.vstack(a.U,a.F0,a.D0,a.F0*P,a.D0*P).rank(),13)

    def test_gap_certificate(self):
        M = a.stack(a.V,[0,8])
        self.assertEqual(s.factor(M[:21,:].det(method='domain-ge')-10616832*(z-1)**4*(z+3)**3),0)

    def test_all_distances(self):
        for k,r in enumerate([19,21,21,21,21,21,21,21,20,20],1):
            rank,rows,cols,det = a.minor(k)
            self.assertEqual(rank,r)
            # Generic rank is an upper bound. This minor gives a matching lower bound.
            self.assertEqual(s.Poly(det,z).count_roots(s.Rational(-919,1000),s.Rational(-915,1000)),0)
            self.assertEqual(np.linalg.matrix_rank(a.samples((0,k)),tol=1e-10),r)
            self.assertEqual(np.linalg.matrix_rank(a.samples((0,21-k)),tol=1e-10),r)

    def test_two_shifts_raw(self):
        M = a.samples((0,8))
        recovered = np.linalg.lstsq(M,M@x,rcond=1e-10)[0]
        np.testing.assert_allclose(recovered,x,atol=1e-11,rtol=0)

    def test_endpoint_does_not_help(self):
        M = a.samples((0,3,6),times=(np.pi,))
        self.assertEqual(np.linalg.matrix_rank(M,tol=1e-10),20)

    def test_two_times_any_gap(self):
        M = s.Matrix.vstack(a.U,a.F0,a.D0,a.F0*P,a.D0*P)
        for k in range(1,11):
            self.assertEqual(a.stack(M,[0,k]).rank(),21)
            self.assertEqual(np.linalg.matrix_rank(a.samples((0,k),times=(np.pi/4,np.pi/2)),tol=1e-10),21)


class Grades(unittest.TestCase):
    def test_column_selection(self):
        self.assertEqual(s.ones(1,16)*a.PAIR, s.Matrix([[2*int(j==0) for i in range(4) for j in range(4)]]))

    def test_line_masks(self):
        self.assertEqual(a.grade_rows(),s.Matrix([[int(b==0 and c==0) for _,b,c in o.LABELS],
                                                  [int(b!=0 and c==0) for _,b,c in o.LABELS]]))

    def test_pencil(self):
        one,four = (a.grade_rows()[i,:] for i in range(2))
        shifts = [j for j in range(21) if ((one+four)*C**j*one.T)[0]==1]
        self.assertEqual(shifts,[0,1,4,14,16])
        parts = [(one+four)*C**j-one for j in shifts]
        for A,B in combinations(parts,2):
            self.assertEqual(A.dot(B),0)
        self.assertEqual(sum(parts,one),a.u.T)

    def test_direct_complex_grades(self):
        known = np.array([sum(t for t,(_,b,c) in zip(x,o.LABELS) if (2 if c else 1 if b else 0)==j)
                          for j in range(3)])
        np.testing.assert_allclose(a.three_grades(x), known,atol=1e-11,rtol=0)

    def test_uniform_counts(self):
        grades = a.three_grades(np.ones(21))
        np.testing.assert_allclose(grades,[1,4,16],atol=1e-11)
        np.testing.assert_allclose([grades@[1,r,1] for r in (-1,0,1)],[13,17,21],atol=1e-11)


class Core(unittest.TestCase):
    def test_complete_witness(self):
        H,B = a.flywheel()
        self.assertEqual(H,H.T)
        self.assertEqual(sum(H[i,j]!=0 for i,j in combinations(range(33),2)),104)
        M = s.Matrix([[-2,s.Rational(1,2),-2],[-s.Rational(1,2),1,-1],[-5,-1,-s.Rational(89,10)]])
        self.assertEqual(H*B, B*s.kronecker_product(M,s.eye(3)))
        self.assertTrue(B[-1,:].is_zero_matrix)

    def test_eight_rings_and_core(self):
        H,B = a.flywheel()
        v = s.Matrix([1,s.I,0])
        state = B*s.kronecker_product(s.Matrix([5,15,-4]),v)
        self.assertEqual(H*state,s.Rational(11,10)*state)
        self.assertEqual(state[32],0)
        def current(i,j):
            return 2*H[i,j]*s.im(s.conjugate(state[i])*state[j])
        for k in range(0,24,3):
            flow = [current(k+i,k+(i+1)%3) for i in range(3)]
            self.assertTrue(all(x>0 for x in flow) or all(x<0 for x in flow))
        core = [current(i,j) for i in range(24,28) for j in range(28,32)]
        self.assertTrue(any(core))
        self.assertEqual(sum(abs(x)**2 for x in state[24:32,:])/s.expand(state.dot(state,hermitian=True)),s.Rational(2,77))

    def test_phase_blind_current(self):
        H,B = a.flywheel()
        v = B*s.kronecker_product(s.Matrix([5,15,-4]),s.Matrix([1,s.I,0]))
        self.assertEqual(v*v.H,(s.I*v)*(s.I*v).H)
        self.assertNotEqual(v,s.I*v)


class Controls(unittest.TestCase):
    def test_zero_address_independent_mean(self):
        W64 = s.kronecker_product(o.W,o.W,o.W)
        address = W64*o.TRIPLES/s.sqrt(3)
        self.assertEqual(address[0,:],s.sqrt(3)*a.u.T/8)
        self.assertTrue((s.ones(1,64)*address).is_zero_matrix)
        self.assertTrue(o.TRIPLES[0,:].is_zero_matrix)

    def test_coherent_detection_required(self):
        M = a.samples((0,8))
        np.testing.assert_allclose(abs(M@x)**2,abs(M@(1j*x))**2,atol=1e-12)
        self.assertGreater(np.linalg.norm(M@x-M@(1j*x)),0.01)

    def test_same_mean_different_half_signals(self):
        r = a.center(np.pi/2)[1]
        self.assertGreater(abs(r[5]-r[0]),0.01)
