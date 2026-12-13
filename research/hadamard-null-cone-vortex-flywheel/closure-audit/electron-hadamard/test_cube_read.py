"""Independent direct graph, spectral, timing and information checks."""
import unittest
from itertools import permutations
import numpy as np
from numpy.testing import assert_allclose as close, assert_array_equal as same
import sympy as s

import cube_read as c
import cube_proof as p
import cube_receivers as r
import cube_timing as timing


class Cube(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.h = c.hamiltonian()
        cls.output = c.read(cls.h,np.eye(64))

    def test_graph(self):
        self.assertEqual(self.h.shape,(2048,2048))
        self.assertEqual((self.h-self.h.T).nnz,0)
        close(self.h@np.ones(2048),3,atol=1.e-14)
        same(self.h.diagonal(),0)

    def test_opposite_corners_start_at_order_three(self):
        g = c.sector([1,2,1])
        for d in range(3):
            close(np.linalg.matrix_power(g,d)[-4:,:4],0,atol=1.e-14)
        self.assertGreater(np.linalg.norm(np.linalg.matrix_power(g,3)[-4:,:4]),0.01)

    def test_all_ordered_paths(self):
        f = c.base.factors3()
        u = c.base.H/2
        for q in c.WORDS:
            third = np.linalg.matrix_power(c.sector(q),3)[-4:,:4]
            paths = sum(f[k]@f[j]@f[i] for i,j,k in permutations(q))/27
            close(u@third@u,paths,atol=1.e-14)

    def test_blind_pair_single_route(self):
        f = c.base.factors3()
        same(f[1]@f[2]@f[1],0)
        self.assertGreater(c.endpoint([1,2,1])[0,0].real,0.29)

    def test_sparse_propagation(self):
        close(c.SWEEP@self.output@c.SWEEP.T,np.diag(c.gains()),atol=1.e-13,rtol=0)
        self.assertEqual(np.linalg.matrix_rank(self.output),64)
        close(c.decode(self.output),np.eye(64),atol=2.e-13,rtol=0)

    def test_uniform_return(self):
        close(c.endpoint([0,0,0]),-c.base.R2/2,atol=5.e-14)
        self.assertAlmostEqual(c.gains()[0],0.5)

    def test_all_four_sources(self):
        for q,y in zip(c.WORDS,c.gains()):
            shift = np.bitwise_xor.reduce(q)
            close(c.endpoint(q).diagonal(),y*c.base.H[shift],atol=1.e-13)

    def test_off_clock_all_classes(self):
        for t in [0.75,np.pi,7*np.pi/2,11*np.pi/2]:
            for q,y,z in zip(c.WORDS,c.gains(t),c.gains(t,True)):
                a = c.endpoint(q,t)
                close(a[0,0],y,atol=1.e-13)
                close(c.POLAR@a@c.POLAR,z,atol=1.e-13)

    def test_registration_control(self):
        out = c.read(c.hamiltonian(0.),np.eye(64)[:,0])
        close(out,0.5/64,atol=2.e-14)
        # Translation symmetry makes every other column a shift of this one.
        self.assertEqual(np.linalg.matrix_rank(np.repeat(out,64,axis=1)),1)

    def test_common_port_control(self):
        close(c.read(self.h,np.eye(64)[:,0],source=c.COMMON,receiver=c.COMMON),
              -1/64,atol=1.e-14)

    def test_no_sign_or_intensity_inverse(self):
        close(abs(self.output[:,1])**2,abs(-self.output[:,1])**2)
        self.assertGreater(np.linalg.norm(self.output[:,1]),0.2)
        with self.assertRaises(ValueError):
            c.decode(self.output,time=0.)

    def test_resolvent_functions(self):
        for q in [(0,0,0),(0,0,1),(0,1,1),(1,1,1),(0,1,2),(1,1,2),(1,2,3)]:
            self.assertEqual(s.cancel(p.resolvent(q)-p.reference()[c.kind(q)]),0)

    def test_exact_moment_determinants(self):
        self.assertEqual(p.moments(0).rank(),14)
        for j in [1,2]:
            self.assertEqual(p.moments(j).det(),(-1)**(j+1)*2**95*3**11*5**2*7)

    def test_certified_times(self):
        for j in [1,2]:
            self.assertLess(timing.certificate(j)[1],s.Rational(1,10**8))

    def test_stroboscopic_blind_spot(self):
        self.assertEqual(np.linalg.matrix_rank(p.matrix(1,(3,9,15))),19)
        self.assertEqual(np.linalg.matrix_rank(p.matrix(0)),14)
        for j in [1,2]:
            m = p.matrix(j)
            self.assertLess(np.linalg.cond(m),33)
            for n in (7,14,21):
                self.assertEqual(np.linalg.matrix_rank(m[:n]),n)

    def test_raw_to_invariant(self):
        out = r.three_snapshots()
        turn = c.base.h.PERMS[0]
        exact = (np.eye(64)+turn+turn.T)/3
        for j in (1,2):
            total,coeff = p.pooled_observations(out,j)
            recovered = p.reconstruct(total,coeff)
            close(recovered,exact,atol=1.e-12,rtol=0)
            close(recovered[:,1],recovered[:,2],atol=1.e-12)
            self.assertEqual(np.linalg.matrix_rank(coeff,tol=1.e-10),21)

    def test_one_sample_full_vs_pooled(self):
        _,_,pools = p.coordinates(1)
        self.assertEqual(np.linalg.matrix_rank(pools@self.output),7)
        self.assertEqual(np.linalg.matrix_rank(self.output.sum(axis=0,keepdims=True)),1)

    def test_grade_access(self):
        rows,L = c.ledger()
        bins = (L@c.SWEEP)@self.output
        ranks = [np.linalg.matrix_rank(bins[[int(z['depth'])==d for z in rows]])
                 for d in [1,2,3]]
        self.assertEqual(ranks,[1,4,16])
        self.assertEqual([ranks[0]+j*ranks[1]+ranks[2] for j in (-1,0,1)],[13,17,21])


if __name__=='__main__':
    unittest.main()
