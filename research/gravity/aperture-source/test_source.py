"""Thirty checks for gravity study 22. See README for numerical controls."""
from itertools import permutations
import unittest

import numpy as np
from numpy.polynomial.legendre import leggauss
import sympy as s

import source as a
from source import (m, V, WORDS, CHI, C, TILES, D, SIGNED, JA, JB, SHIFT,
                    triple, projection, amplitude, evolve)


class Orientation(unittest.TestCase):
    def test_01_port_registration_and_reversed_label_order(self):
        for i, j, k, ell in WORDS:
            neighbour = -2*V[:, ell]/3
            self.assertEqual(m.point((i, j, k, ell)),
                             neighbour-m.point((k, j, i, ell)))
        self.assertEqual(a.SWAP_SIDES*CHI, -CHI)
        self.assertNotEqual(a.SWAP_SIDES, C)

    def test_02_two_outward_frames_agree_on_the_local_pseudoscalar(self):
        for chi, (i, j, k, ell) in zip(CHI, WORDS):
            normal = -V[:, ell]
            u, v = (V[:, k]-V[:, j])/3, (V[:, j]-V[:, i])/3
            self.assertEqual(3*normal.dot(u.cross(v)), 4*chi)
            self.assertEqual(3*(-normal).dot(v.cross(u)), 4*chi)
            self.assertEqual(normal.dot(u.cross(v))+(-normal).dot(u.cross(v)), 0)

    def test_03_symmetry_cannot_turn_a_scalar_into_the_sign(self):
        projector = s.zeros(24)
        for p in permutations(D):
            r = m.previous.relabel(p)
            self.assertEqual(r*CHI, m.previous.eps(p)*CHI)
            projector += r
        self.assertEqual(projector, s.ones(24))
        self.assertEqual(projection(s.ones(24, 1)), 0)

    def test_04_homogeneous_conservation_and_source_equation(self):
        u, g = s.symbols('u g', real=True)
        for z in (m.LOCAL, m.DIRECT):
            h = m.joint(u, g, z)
            self.assertEqual(SIGNED.T*h, s.zeros(1, 60))
            self.assertEqual(h*SIGNED, s.zeros(60, 1))
            self.assertEqual(SIGNED.T*m.CELL_A.T, s.zeros(1, 16))
        self.assertEqual(projection(SIGNED), 1)

    def test_05_common_point_or_pair_sum_cannot_excite(self):
        self.assertEqual(CHI.T*m.R.T, s.zeros(1, 12))
        self.assertEqual(CHI.T*(m.I+C), s.zeros(1, 24))
        self.assertEqual((m.I-C)*CHI, 2*CHI)
        self.assertEqual(m.previous.LEAK*CHI, s.zeros(40, 1))


class Excitation(unittest.TestCase):
    def test_06_axis_table_and_real_chamber_load(self):
        for i, j in TILES:
            self.assertEqual([k for k in range(3) if V[k, i] == V[k, j]], [a.axis(i, j)])
        q = triple([1, 2, -3])
        self.assertEqual((m.ROW*q, m.ROW*s.Matrix(m.previous.st19.REV)*q),
                         (s.zeros(4, 1), s.zeros(4, 1)))
        self.assertEqual(m.H*(JA*q), (JA-JB)*q)
        self.assertEqual(m.H*(JB*q), (JB-JA)*q)

    def test_07_local_potential_gradient(self):
        rng = np.random.default_rng(22)
        y = .1*(rng.normal(size=60)+1j*rng.normal(size=60))
        v = rng.normal(size=60)+1j*rng.normal(size=60)
        for law, eta in [('global', 1), ('pair', 0), ('pair', .3), ('pair', 1), ('quartic', 1)]:
            eps = 1e-6
            diff = (a.potential(y+eps*v, law, contrast=eta)
                    - a.potential(y-eps*v, law, contrast=eta))/(2*eps)
            grad = a.site_gradient(y, law, contrast=eta)
            self.assertAlmostEqual(diff, 2*np.vdot(v, grad).real, places=8)
        rms, z = a.pair_response(y[:24], 1)
        np.testing.assert_allclose(z, y[:24], atol=1e-16)
        np.testing.assert_allclose(rms, np.sqrt(np.mean(abs(y[:24].reshape(12, 2))**2, axis=1)))
        with self.assertRaises(ValueError):
            a.site_gradient(np.ones(60, complex), 'pair')

    def test_08_pair_radii_use_exactly_the_shared_points(self):
        self.assertEqual(C, s.kronecker_product(s.eye(12), s.Matrix([[0, 1], [1, 0]])))
        for n in range(0, 24, 2):
            self.assertEqual(m.point(WORDS[n]), m.point(WORDS[n+1]))

    def test_09_first_two_coefficients_all_chamber_signs(self):
        x, y, u, g, sigma = s.symbols('x y u g sigma', real=True)
        q = triple([x, y, -x-y])
        p = m.R.T*q
        b, c = a.coefficients(q, sigma, u, g)
        self.assertEqual(b.expand(), (s.I*g*p).expand())
        self.assertEqual((2*c+g*((u+1+sigma)*p+u*m.A*p)).expand(), s.zeros(24, 1))

    def test_10_contact_coefficient_by_independent_pair_expansion(self):
        for x in [(1, 0, -1), (2, 1, -3), (1, 1, -2), (-4, 3, 1)]:
            for sigma in [1, -1, 0]:
                b, c = a.coefficients(triple(x), sigma, 2, -3)
                rhs = s.Matrix([abs(b[n])*c[n]+abs(b[n])**2*b[n] for n in range(24)])
                self.assertEqual(-s.I*projection(rhs)/4, a.rate4(x, 2, -3))

        for i in range(-6, 7):
            for j in range(-6, 7):
                x = (i, j, -i-j)
                self.assertEqual(a.rate4(x) == 0, len(set(x)) < 3)

    def test_11_full_dynamics_fourth_order_and_reversal(self):
        t = np.array([.01, .02])
        for sigma in [-1, 0, 1]:
            f = amplitude(evolve(t, sigma=sigma))/t**4
            self.assertLess(abs(2*f[0]-f[1]-1j/24), 1e-5)
            rev = amplitude(evolve(t, sigma=sigma, x=(1, -1, 0)))
            np.testing.assert_allclose(rev, -f*t**4, atol=3e-17, rtol=0)

        for eta in [0, .25, .5, 1]:
            f = amplitude(evolve(t, contrast=eta))/t**4
            self.assertLess(abs(2*f[0]-f[1]-1j*eta/24), 1e-5)

    def test_12_collective_vs_local(self):
        for law in ['global', 'linear']:
            for sign in [1, -1]:
                self.assertLess(abs(amplitude(evolve([.2], law, sigma=sign))[0]), 3e-15)
        self.assertLess(abs(amplitude(evolve([.2], contrast=0))[0]), 3e-15)
        self.assertGreater(abs(amplitude(evolve([.2]))[0]), 6e-5)
        self.assertLess(abs(amplitude(evolve([.2], x=(1, 1, -2)))[0]), 3e-15)

    def test_13_pure_winding_and_phase_covariance(self):
        z = a.initial(a.helicity(), -1)
        self.assertLess(abs(amplitude(evolve([.2], initial_state=z))[0]), 3e-15)
        t = [.1, .2]
        phase = np.exp(.37j)
        z = np.asarray(a.initial(triple()), complex).ravel()
        np.testing.assert_allclose(evolve(t, initial_state=phase*z), phase*evolve(t),
                                   rtol=0, atol=5e-14)

    def test_14_norm_and_energy_no_external_pump(self):
        h = np.asarray(m.joint(), float)
        for law in ['pair', 'quartic']:
            trajectory = evolve([0., .08, .16, .24, .32], law)
            norms = [np.vdot(z, z).real for z in trajectory]
            energy = [np.vdot(z, h@z).real + a.potential(z, law) for z in trajectory]
            self.assertLess(np.ptp(norms), 3e-12)
            self.assertLess(np.ptp(energy), 3e-12)

    def test_15_quartic_independent_taylor_recurrence(self):
        for x, u, g in [((1, 0, -1), 1, 1), ((2, 1, -3), 2, -3), ((3, -2, -1), 3, 1)]:
            series = a.quartic_series(a.initial(triple(x)), m.joint(u, g))
            self.assertEqual(series[:5], [0]*5)
            self.assertEqual(series[5], a.rate5(x, u, g))
        self.assertEqual(a.rate5((1, 0, -1)), s.I/30)


class ApertureCurrent(unittest.TestCase):
    def test_16_actual_face_groups_and_central_tile_ownership(self):
        for side, lo in [('A', 1), ('B', 17)]:
            all_tiles = s.Matrix.hstack(*[a.face(side, ell) for ell in D])
            self.assertEqual(all_tiles.T*all_tiles, s.eye(16))
            self.assertEqual(all_tiles*all_tiles.T, s.diag(*[int(lo <= k < lo+16)
                                                          for k in range(36)]))
        self.assertEqual(a.W.eigenvals(), {s.Rational(-2, 9): 2, s.Rational(7, 9): 1,
                                          s.Rational(1, 3): 1})

    def test_17_pair_reduction_from_full_matrix(self):
        q = a.helicity()
        f = a.carrier_basis(q)
        h = a.pair_hamiltonian()
        k = s.Matrix([[1, -1, 0, 0], [-1, 1, s.Rational(2, 9), 0],
                      [0, s.Rational(2, 9), 1, -1], [0, 0, -1, 1]])
        self.assertEqual(h.T, h)
        self.assertEqual((h*f-f*k).expand(), s.zeros(72, 4))
        self.assertEqual((f.H*f).expand(), 12*s.eye(4))

    def test_18_stationary_current_four_branches(self):
        f = a.carrier_basis(a.helicity())
        h = a.pair_hamiltonian()
        for sigma in [1, -1]:
            for branch in [1, -1]:
                r = (sigma+branch*s.sqrt(82))/9
                y = f*s.Matrix([-1/r, 1, sigma, -sigma/r])
                self.assertEqual(((h-(1+r)*s.eye(72))*y).expand().applyfunc(s.radsimp),
                                 s.zeros(72, 1))

    def test_19_current_is_pure_sign_with_no_net_transport(self):
        q = a.helicity()
        j = a.port_current(q, q)
        self.assertEqual(j, 2*s.sqrt(3)*CHI/9)
        for pair in [(0, 3), (2, 3), (0, 1)]:
            self.assertEqual(m.pooled(*pair)*j, s.zeros(12, 1))
        self.assertEqual(a.port_current(-q, -q), j)
        self.assertEqual(a.port_current(q.conjugate(), q.conjugate()), -j)
        self.assertEqual(a.port_current(q, -q), -j)

    def test_20_opposite_winding_real_wave_and_filter_controls(self):
        q = a.helicity()
        self.assertEqual(projection(a.port_current(q, q.conjugate())), 0)
        self.assertEqual(a.port_current(triple(), triple()), s.zeros(24, 1))
        self.assertEqual(s.Matrix(m.previous.st19.C)*JA*q, s.zeros(8, 1))
        self.assertEqual(s.Matrix(m.previous.st19.C)*JB*q, s.zeros(8, 1))
        self.assertEqual(projection(a.port_current(s.ones(12, 1), q)), 0)

    def test_21_sharp_current_bound_and_phase_derivative(self):
        d = a.cross_operator()
        f = m.pooled(0, 3)
        self.assertEqual(d.T, -d)
        self.assertEqual(d.T*d, 3*s.eye(12)-s.Matrix(m.previous.st19.COL).T
                         *s.Matrix(m.previous.st19.COL))
        t = s.symbols('t', real=True)
        x, y = a.helicity()[0], a.helicity()[1]
        energy = -s.Rational(4, 9)*s.re(s.exp(s.I*t)*s.conjugate(x)*y)
        self.assertEqual(s.diff(energy, t).subs(t, 0), s.Rational(4, 9)*s.im(s.conjugate(x)*y))
        self.assertEqual(f*CHI, s.zeros(12, 1))

    def test_22_neutral_current_is_not_a_charged_source(self):
        q = a.helicity()
        self.assertEqual(a.port_current(s.I*q, s.I*q), a.port_current(q, q))
        turn = m.previous.relabel((0, 2, 3, 1))
        p = m.R.T*q
        self.assertEqual((turn*p-a.ROOT.conjugate()*p).expand(), s.zeros(24, 1))
        self.assertEqual(turn*CHI, CHI)


class Continuum(unittest.TestCase):
    def test_23_affine_and_centered_controls(self):
        normals = s.Matrix.hstack(*[-V[:, ell] for i, j, k, ell in WORDS])
        self.assertEqual(normals*CHI, s.zeros(3, 1))
        self.assertEqual(projection(a.flux(s.zeros(3, 1))), 0)
        self.assertEqual(projection(a.flux(s.Matrix([s.Rational(1, 4), 0, 0]))), 0)

    def test_24_positive_sphere_and_vertex_values(self):
        z = V.T*SHIFT
        self.assertEqual(list(4*z), [-3, -1, 1, 3])
        self.assertTrue(min(1+x for x in z)/s.sqrt(3) > s.Rational(1, 16))
        for w in WORDS:
            i, j, k, ell = w
            x = m.point(w)
            self.assertEqual((x-SHIFT).dot(x-SHIFT),
                             s.Rational(11, 9)+SHIFT.dot(SHIFT)-(4*z[i]+2*z[j])/3)
        self.assertAlmostEqual(float(projection(a.flux(SHIFT))), -.01739955280393952, 14)

    def test_25_signed_vandermonde_and_reflection(self):
        x, y, z = s.symbols('x y z')
        u = V.T*s.Matrix([x, y, z])
        delta = s.prod(u[j]-u[i] for j in D for i in range(j))
        self.assertEqual(s.expand(delta-64*(x*x-y*y)*(x*x-z*z)*(y*y-z*z)), 0)
        self.assertEqual(projection(a.flux(s.Matrix([SHIFT[1], SHIFT[0], 0]))),
                         -projection(a.flux(SHIFT)))

    def test_26_near_centre_exact_series(self):
        t = s.Symbol('t')
        z = V.T*SHIFT
        sums = [s.S.Zero]*7
        for chi, (i, j, k, ell) in zip(CHI, WORDS):
            h = (SHIFT.dot(SHIFT)*t*t-(4*z[i]+2*z[j])*t/3)*9/11
            poly = s.Poly((1+z[ell]*t)*sum(s.binomial(-s.Rational(3, 2), n)*h**n
                                            for n in range(7)), t)
            for n in range(7):
                sums[n] += chi*poly.nth(n)
        self.assertEqual(sums[:6], [0]*6)
        delta = s.prod(z[j]-z[i] for j in D for i in range(j))
        self.assertEqual(sums[6]/24, -s.Rational(385, 648)*s.Rational(9, 11)**5*delta)

    def test_27_opposing_normals_and_weak_jump(self):
        f = a.flux(SHIFT)
        g = -a.SWAP_SIDES*f
        self.assertEqual(f+a.SWAP_SIDES*g, s.zeros(24, 1))
        self.assertEqual(projection((f-a.SWAP_SIDES*g)/2), projection(f))
        self.assertEqual(projection(g), projection(f))

    def test_28_patch_area_and_vertex_limit(self):
        i, j, k, ell = WORDS[0]
        x = m.point(WORDS[0])
        u = (4*V[:, i]+V[:, j]+V[:, k])/6
        v = (V[:, i]+V[:, j])/2
        z = -V[:, ell]/3
        self.assertEqual(((x-u).cross(z-u).norm()+(x-v).cross(z-v).norm())/2, 2*s.sqrt(3)/9)
        self.assertAlmostEqual(float(a.sector_average(SHIFT, '0.00000001')),
                               float(projection(a.flux(SHIFT))), 8)

    def test_29_finite_patch_sign_change(self):
        vals = [float(a.sector_average(SHIFT, x)) for x in ['0.45', '0.50', '1']]
        self.assertLess(vals[0], -.0024)
        self.assertGreater(vals[1], .014)
        self.assertAlmostEqual(vals[2], .205815841135203, 13)

    def test_30_independent_area_quadrature(self):
        # Integrate the normal component directly, without the solid angle formula.
        z, wt = leggauss(72)
        s0, t0 = np.meshgrid((z+1)/2, (z+1)/2)
        weights = np.outer(wt, wt)*(1-s0)/4
        tips = np.asarray(V.T, float)
        offset = np.asarray(SHIFT, float).ravel()
        value = 0.
        for sign, (i, j, k, ell) in zip(CHI, WORDS):
            aa, bb, cc = tips[[i, j, k]]
            x, c = (2*aa+bb)/3, (aa+bb+cc)/3
            for p in ((4*aa+bb+cc)/6, (aa+bb)/2):
                y = x-offset+s0[..., None]*(p-x)+((1-s0)*t0)[..., None]*(c-x)
                integrand = (-y@tips[ell])/np.sqrt(3)/np.linalg.norm(y, axis=-1)**3
                value += int(sign)*np.sum(integrand*weights)*np.linalg.norm(np.cross(p-x, c-x))
        self.assertAlmostEqual(value/(24*2*np.sqrt(3)/9),
                               float(a.sector_average(SHIFT)), 11)


if __name__ == '__main__':
    unittest.main()
