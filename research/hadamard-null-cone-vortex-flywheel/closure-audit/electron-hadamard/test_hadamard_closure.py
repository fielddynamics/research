"""Exact, full-graph, normalization, response and electron mass checks."""
from itertools import combinations, product
import unittest
import numpy as np
import sympy as sp

import hadamard_closure as c
from hadamard_closure import A, B, C, H, L, O, T, U, V, Z


def near(a, b, tol=3e-12):
    np.testing.assert_allclose(a, b, rtol=0, atol=tol)


def block(m, i, j):
    return m.extract(list(map(int, i)), list(map(int, j)))


def inverse_on_range(m):
    n = sp.Matrix.hstack(*m.nullspace())
    p = n*(n.T*n).inv()*n.T
    return (m+p).inv()-p


class Geometry(unittest.TestCase):
    def test_independent_cell_from_triangles(self):
        h = np.zeros_like(H)
        tiles = []
        signs = np.array([p for p in product((-1,1), repeat=3) if np.prod(p)==1])
        for tet in (signs, -signs):
            for j in range(4):
                face = set(range(4))-{j}
                for i in range(4):
                    if i == j:
                        h[len(tiles), 32:] = [-1, *tet[j]]
                        tiles.append({tuple(tet[k]+tet[l]) for k,l in combinations(face,2)})
                    else:
                        tiles.append({tuple(2*tet[i])} |
                                     {tuple(tet[i]+tet[k]) for k in face-{i}})
        for i,j in combinations(range(32), 2):
            if len(tiles[i]&tiles[j]) == 2:
                h[i,j] = -1
        self.assertEqual(np.count_nonzero(h), 128)
        np.testing.assert_array_equal(h+h.T, H)

    def test_two_sign_frames(self):
        near(U.T@U, np.eye(4))
        near(V.T@V, np.eye(4))
        near(T.T@T, 8*np.eye(4))
        near(V, U@np.diag([1,-1,-1,-1]))

    def test_singular_modes_do_not_touch_ports(self):
        h = sp.Matrix(H)
        n = sp.Matrix.hstack(*h.nullspace())
        self.assertEqual(n.shape, (36,5))
        self.assertEqual(block(n, np.r_[C,O], range(5)), sp.zeros(12,5))

    def test_exact_lateral_elimination(self):
        h = sp.Matrix(H)
        ll, cl = block(h,L,L), block(h,C,L)
        n = sp.Matrix.hstack(*ll.nullspace())
        self.assertEqual(n.cols,5)
        self.assertEqual(cl*n, sp.zeros(8,5))
        reduced = block(h,C,C)-cl*inverse_on_range(ll)*cl.T
        parity = sp.Matrix([1]*4+[-1]*4)
        self.assertEqual(reduced, sp.eye(8)+parity*parity.T/4)
        self.assertEqual(reduced*sp.Matrix(T), sp.Matrix(T))


class Static(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = c.exact_green()

    def test_pseudoinverse(self):
        m, g = sp.Matrix(-H), self.g
        self.assertEqual(m*g*m,m)
        self.assertEqual(g*m*g,g)
        self.assertEqual(m*g,g*m)
        self.assertEqual(g.T,g)

    def test_exact_transfer(self):
        self.assertEqual(block(self.g,O,C), sp.Matrix(T.T)/8)
        self.assertEqual(block(self.g,O,O), sp.eye(4)/8)

    def test_single_and_double_chamber(self):
        for sites in (A,B):
            x = block(self.g,O,sites)
            self.assertEqual(x.T*x, sp.eye(4)/16)
        full = block(self.g,O,C)
        self.assertEqual(full*full.T, sp.eye(4)/8)
        self.assertEqual(full.rank(),4)

    def test_random_complex_drives(self):
        rng = np.random.default_rng(33)
        inp = rng.normal(size=(4,256))+1j*rng.normal(size=(4,256))
        x = np.linalg.lstsq(-H, np.eye(36)[:,A]@inp, rcond=1e-12)[0]
        near(x[O], U.T@inp/4)
        near((abs(x[O])**2).sum(axis=0), (abs(inp)**2).sum(axis=0)/16)

    def test_scalar_polar_read(self):
        def polar(x):
            return 2*np.real(x[0].conj()*x[1:])
        f = np.array([1+1j, -.3, 1j, .2+.5j])
        near(polar(c.response()@f), polar(U.T@f)/16)
        near(polar(c.response()@np.ones(4)), 0)

    def test_joint_cancellation_and_enhancement(self):
        d = np.array(self.g, float)[np.ix_(O,C)]
        e = np.ones(4)/2
        near(d@np.r_[e,-e],0)
        near(np.linalg.norm(d@np.r_[e,e]/np.sqrt(2))**2,1/8)

    def test_detuning_exact_derivative(self):
        self.assertEqual(block(self.g,A,O)*block(self.g,O,A), sp.eye(4)/16)

    def test_finite_detuning(self):
        k = np.diag(np.isin(np.arange(36),O).astype(float))
        base = np.array(self.g,float)[np.ix_(A,A)]
        for eta in (-2., .125, .5, 1., 4., 7.):
            g = np.linalg.pinv(-H-eta*k)
            near(g[np.ix_(A,A)]-base, eta/(16*(1-eta/8))*np.eye(4))

    def test_scalar_only_perturbation_is_rank_one(self):
        x = block(self.g,O,A)
        self.assertEqual(x.T*sp.diag(1,0,0,0)*x, sp.ones(4,4)/64)

    def test_pole_at_eight(self):
        m = sp.Matrix(-H)-8*sp.Matrix(c.UNIT[:,O])*sp.Matrix(c.UNIT[:,O]).T
        self.assertEqual(m.rank(),27)

    def test_symmetric_bond_changes(self):
        for a,d in product((.45, .9, 1.1, 1.7), (.71, 1., 1.8)):
            near(c.response(c.perturbed(a,d)),U.T/4)

    def test_origin_strength_and_asymmetry(self):
        for w in (.7,1.01,1.5):
            near(c.response(c.perturbed(origin=w)),U.T/(4*w))
        x = c.response(c.perturbed(imbalance=.1))@U
        self.assertGreater(abs(x[0,0]-x[1,1]), .005)

    def test_exact_norm_partition(self):
        y = self.g[:,A.tolist()]*sp.Matrix(T[:4])/2
        for sites, scalar, polar in [(A,sp.Rational(1,36),sp.Rational(1,4)),
                                     (B,sp.Rational(1,36),sp.Rational(1,4)),
                                     (L,0,1), (O,sp.Rational(1,16),sp.Rational(1,16))]:
            z = y[sites.tolist(),:]
            self.assertEqual(z.T*z,sp.diag(scalar,polar,polar,polar))
        self.assertEqual(y.T*y,sp.diag(17,225,225,225)/144)

    def test_port_record_sum_vs_transform(self):
        # The earlier two-index record is a separate linear observable.
        x = sp.Matrix(sp.symbols('x:4'))
        o = block(self.g,O,A)*x
        pair = (x*sp.ones(1,4)+sp.ones(4,1)*x.T)/2
        self.assertEqual(sp.expand(sum(pair)-32*o[0]),0)
        self.assertEqual(sp.expand((o.T*o)[0]),(x.T*x)[0]/16)

    def test_normalized_state_is_different(self):
        x = np.array(self.g,float)[:,A]@np.ones(4)/2
        near(np.linalg.norm(x[O])**2,1/16)
        self.assertGreater(abs(np.linalg.norm(x[O])**2/np.vdot(x,x)-1/16),.01)


class Frequency(unittest.TestCase):
    def test_exact_krylov_response(self):
        s,p = c.gains(Z)
        self.assertEqual((c.exact_channels()-sp.diag(s,p,p,p)).applyfunc(sp.cancel),
                         sp.zeros(4))

    def test_unique_flat_sixteenth(self):
        a,b = c.gains(Z)
        nums = [sp.cancel(16*x*x-1).as_numer_denom()[0] for x in (a,b)]
        self.assertEqual(sp.Poly(sp.gcd(*nums), Z).monic().as_expr(),Z)
        self.assertEqual(a.subs(Z,0),sp.Rational(1,4))
        self.assertEqual(b.subs(Z,0),sp.Rational(1,4))

    def test_common_slope(self):
        a,b = c.gains(Z)
        for f in (a,b):
            self.assertEqual(sp.diff(f,Z).subs(Z,0),-sp.Rational(1,32))
        self.assertEqual(sp.limit((a-b)/Z**2,Z,0),-sp.Rational(1,192))

    def test_nonzero_drive(self):
        for z in [-.25, .05, .35, .8, 1.4, 2., 1j, -.2+.1j]:
            a,b = c.gains(z)
            near(c.response(z=z)@U, np.diag([a,b,b,b]))

    def test_carrier_convention(self):
        for z in (.13, .8, 1.1):
            near(c.response(H+z*np.eye(36), z=z), c.response())
        self.assertGreater(np.linalg.norm(c.response(H+.1*np.eye(36))-c.response()),.001)


class Source(unittest.TestCase):
    def test_cycle_dark_and_normalized(self):
        for eps,t in product((0., .4, .9,1.), (0.,.32,1.7)):
            x = c.vortex(eps,t)
            near(np.linalg.norm(x),1)
            near(x[np.r_[C,O]],0)
            near((H@x)[np.r_[C,O]],0)
            near((H@H)@x,2*H@x)

    def test_quadratic_source_four_rings(self):
        for t in np.linspace(0,np.pi,12):
            x = c.vortex(.7,t)
            f = c.density_source(x)
            near(f.sum(),1)
            near(f[A], (.5+.7/1.49*np.cos(2*t))/4)
            near(f[B], (.5-.7/1.49*np.cos(2*t))/4)
            near((np.linalg.pinv(-H)@f)[O],[1/8,0,0,0])

    def test_odd_harmonic_is_invisible(self):
        f = c.density_source(c.vortex(.6,0))-c.density_source(c.vortex(.6,np.pi/2))
        self.assertGreater(np.linalg.norm(f), .1)
        for z in (0., .23, .6, 2., 2.01):
            y = np.linalg.pinv(z*np.eye(36)-H)@f
            near((z*np.eye(36)-H)@y,f)
            near(y[O],0)

    def test_static_drive_not_a_relaxation_process(self):
        vals, vec = np.linalg.eigh(H)
        x = np.linalg.pinv(-H)@np.eye(36)[:,A[0]]
        transient = vec@(np.exp(-1j*vals*7.3)*(vec.T@x))
        near(np.linalg.norm(transient), np.linalg.norm(x))


class Mass(unittest.TestCase):
    def test_original_closure_inputs(self):
        for row in c.mass_rows():
            m, radius = row['kg'], row['radius_fm']*1e-15
            near(m*radius*c.LIGHT/(c.ALPHA*c.HBAR),1)
            near(row['G']*m/radius**2/(row['a0']*row['beta']),1)

    def test_fixed_and_joint(self):
        rows = list(c.mass_rows())
        near([x['mass_error_pct'] for x in rows[3:6]],
             [-.13739211823978748,-.294738076735257,-.4104024045982313],1e-10)

    def test_scale_sensitivity(self):
        for route, power in [('fixed_G',1/3),('loop',1)]:
            m = c.closure(1.22e-10,1/16,route)[0]
            near(c.closure(1.22e-10,1/8,route)[0]/m, 2**power)

    def test_inverse_is_circular(self):
        a = 16*c.GRAVITY*c.REFERENCE**3*(c.LIGHT/(c.ALPHA*c.HBAR))**2
        near(c.closure(a, 1/16)[0]/c.REFERENCE,1)


if __name__ == '__main__':
    unittest.main()
