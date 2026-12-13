"""Full graph, analytic certificate, and negative controls for the feedback model."""
import unittest
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

import reciprocal as m
import feedback_proof as p


def near(x,y,tol=2e-12):
    np.testing.assert_allclose(x,y,atol=tol,rtol=tol)


def sample(seed=33):
    a,b = np.random.default_rng(seed).normal(size=(2,36))
    return (a+1j*b)/10


class Vertex(unittest.TestCase):
    def test_group_average(self):
        near(m.sweep(),m.MEAN+(np.eye(4)-m.MEAN)/3)
        near(m.hc.U.T@m.sweep()@m.hc.U,np.diag([1,1/3,1/3,1/3]))

    def test_iterates(self):
        for n in range(6):
            near(np.linalg.matrix_power(m.sweep(),n),m.MEAN+3.**(-n)*(np.eye(4)-m.MEAN))
        with self.assertRaises(ValueError):
            m.vertex(-1)

    def test_previous_density_drive(self):
        for x in (sample(),m.WAVE,m.WA):
            near(m.vertex(0)@(abs(x)**2),m.hc.density_source(x))

    def test_static_solution_all_phases(self):
        for lam in (1.,1.57,2.):
            for phi in np.linspace(0,2*np.pi,9):
                x = m.stationary(lam,phi)
                for n in range(4):
                    near(m.flow(x,lam,m.vertex(n)),0)
                    near(m.energy(x,lam,m.vertex(n)),0)

    def test_equal_ring_force(self):
        x = m.stationary()
        near(m.R@abs(x)**2, np.ones(8)/8)
        near(m.H@m.E0,-m.D@np.ones(8))

    def test_gain_depends_on_denominator(self):
        for lam in (1.,2.):
            x = m.stationary(lam)
            power = abs(x[32])**2
            near(power,lam**2/64)
            near(power/np.linalg.norm(m.pooled_drive(x))**2,lam**2/16)
            near(power/np.vdot(x,x),lam**2/(64+lam**2))

    def test_reciprocal_energy_gradients(self):
        x = sample()
        h = sample(17)
        for f,energy in [(m.flow,m.energy),(m.referenced_flow,m.referenced_energy)]:
            for n in (0,3):
                k = m.vertex(n)
                dx = f(x,1.7,k)
                eps = 1.e-5
                derivative = (energy(x+eps*h,1.7,k)-energy(x-eps*h,1.7,k))/(2*eps)
                near(derivative,2*np.vdot(h,1j*dx).real,1e-9)

    def test_energy_conservation_full_nonlinear(self):
        k = m.vertex(3)
        x = sample()
        y = solve_ivp(lambda t,v:m.flow(v,1.3,k),(0,4),x,method='DOP853',
                      rtol=1e-11,atol=1e-13).y.T
        near([m.energy(v,1.3,k) for v in y], m.energy(x,1.3,k),2.e-9)
        self.assertGreater(np.ptp((abs(y)**2).sum(axis=1)),.001)

    def test_fixed_phase_breaks_norm(self):
        x = sample()
        self.assertGreater(abs(np.vdot(x,m.flow(x,2,m.vertex(3))).real),1.e-4)

    def test_internal_reference_conserves_norm_and_phase(self):
        x = sample()
        for n in (0,3):
            y = m.referenced_flow(x,1.9,m.vertex(n))
            near(np.vdot(x,y).real,0.)
            near(m.referenced_flow(1j*x,1.9,m.vertex(n)),1j*y)

    def test_internal_reference_selection(self):
        for n in (0,3):
            for b in [0., 1., 1j, .22-.3j]:
                x = m.WAVE+b*m.E0
                near(m.referenced_flow(x,8,m.vertex(n)),0)
                near(m.referenced_flow(x,2,m.vertex(n)),.75j*b*m.D@np.ones(8))


class Reduction(unittest.TestCase):
    def test_odd_eigenvalue(self):
        near(m.H@m.ODD,3*m.ODD)

    def test_exchange_sector(self):
        near(m.H@m.WA,m.WA-m.WB)
        near(m.H@m.WB,m.WB-m.WA)

    def test_exact_invariant_flow(self):
        rng = np.random.default_rng(18)
        for n in range(4):
            for lam in (1.,2.):
                a = rng.normal(size=3)+1j*rng.normal(size=3)
                a[:2] /= np.linalg.norm(a[:2])
                dx = m.flow(m.embed(a,lam),lam,m.vertex(n))
                near(dx,m.embed(m.reduced(a,lam),0))
                near(np.vdot(a[:2],m.reduced(a,lam)[:2]).real,0)

    def test_reduced_and_full_numerical_trajectory(self):
        def run(f,x):
            return solve_ivp(f,(0.,6.),x,method='DOP853',rtol=2e-12,
                             atol=1e-13,t_eval=np.linspace(0,6,31)).y.T
        a = np.array([1.,0.,0.],complex)
        reduced = run(lambda t,v:m.reduced(v,2),a)
        full = run(lambda t,x:m.flow(x,2,m.vertex(0)),m.embed(a,2))
        near(full,np.array([m.embed(v,2) for v in reduced]),1.e-9)
        near(full[:,32],.25,1e-9)
        self.assertGreater(np.max(abs(reduced[:,1])),.7)

    def test_linearization_independent_differences(self):
        for x in (sample(),m.stationary(2,.334)):
            k = m.vertex(2)
            y = np.eye(72)
            numeric = np.array([(m.flow(x+m.unpack(v),2,k)-m.flow(x-m.unpack(v),2,k))/2
                                for v in y]).T
            near(m.linearization(x,2,k),np.vstack([numeric.real,numeric.imag]))

    def test_orthogonal_frame(self):
        q = np.column_stack([m.real_frame(k) for k in range(4)])
        near(q.T@q,np.eye(72))

    def test_four_invariant_blocks(self):
        for n in range(4):
            j = m.linearization(m.stationary(1.9,.74),1.9,m.vertex(n))
            for k in range(4):
                q = m.real_frame(k)
                near(j@q,q@(q.T@j@q))

    def test_symbolic_matches_full_jacobian(self):
        lam,phi = 1.38,.473
        scale = np.diag([1.]*9+[np.sqrt(3)]*9)
        for n in (0,3):
            j = m.linearization(m.stationary(lam,phi),lam,m.vertex(n))
            for k in range(4):
                q = m.real_frame(k)
                w = lam/np.sqrt(6)/(3**n if k else 1)
                target = p.real_block(k).subs({p.a:w*np.cos(phi),p.b:w*np.sin(phi)/np.sqrt(3)})
                near(q.T@j@q,scale@np.array(target,float)@np.linalg.inv(scale)/np.sqrt(3))


class Stability(unittest.TestCase):
    def test_exact_certificate(self):
        for label, passed in p.certify():
            with self.subTest(label=label):
                self.assertTrue(passed)

    def test_polynomial_sign_checker_not_vacuous(self):
        self.assertFalse(p.positive_rectangle(p.r**2-1,(0,1),(-1,1)))
        self.assertFalse(p.positive_rectangle(p.r+1,(0,1),(-1,1)))
        self.assertTrue(p.positive_rectangle(p.r+2,(0,1),(-1,1)))

    def test_at_least_one_dangerous_contrast(self):
        phi = np.linspace(0,2*np.pi,2049)
        c = np.cos(phi[:,None]+2*np.pi*np.arange(3)/3)
        self.assertGreaterEqual(c.max(axis=1).min(),.5-1e-13)

    def test_numerical_threshold(self):
        for lam in (1.,1.48,2.):
            for phi in (0,np.pi/3,.713,2.3):
                for n in range(5):
                    high = np.max(m.spectrum(lam,n,phi).real)
                    if n<3:
                        self.assertGreater(high,.0001)
                    else:
                        self.assertLess(high,1.e-10)

    def test_zero_eigenvectors(self):
        for lam,phi in [(1.,.1),(2.,.7)]:
            j = m.linearization(m.stationary(lam,phi),lam,m.vertex(3))
            self.assertEqual(np.linalg.matrix_rank(j,tol=1.e-10),62)
            self.assertEqual(np.linalg.matrix_rank(j@j,tol=1.e-10),62)

    def test_scalar_reduction_misses_instability(self):
        j = m.linearization(m.stationary(),2,m.vertex(0))
        q = m.real_frame(0)
        self.assertLess(np.linalg.eigvals(q.T@j@q).real.max(),1e-10)
        self.assertGreater(np.linalg.eigvals(j).real.max(),.33)

    def test_three_passes_do_not_work_for_all_couplings(self):
        self.assertGreater(m.spectrum(4,3).real.max(),.5)

    def test_alternative_routes_same_steady_signal(self):
        for route in m.routes().values():
            near(route.sum(axis=1),3)
            near(route[:,m.hc.L].sum(axis=0),1)
            near(m.flow(m.stationary(),2,m.vertex(3,route)),0)

    def test_face_counterexample(self):
        k = m.vertex(3,m.routes()['face'])
        rate = np.linalg.eigvals(m.linearization(m.stationary(),2,k)).real.max()
        near(rate,.004420073068803432,1.e-10)

    def test_all_bonds_counterexample(self):
        k = m.vertex(2,m.routes()['all_bonds'])
        rate = np.linalg.eigvals(m.linearization(m.stationary(),2,k)).real.max()
        self.assertLess(rate,1e-10)
        self.assertGreater(m.spectrum(2,2).real.max(),.01)

    def test_same_seed_nonlinear(self):
        seed = m.largest_seed()
        for n in (0,3):
            t,y = m.trajectory(n,seed)
            d = np.linalg.norm(y-m.stationary(),axis=1)
            near(d[0],1e-6)
            if n==0:
                self.assertGreater(d[-1],.1)
            else:
                self.assertLess(d.max(),1.e-5)


if __name__ == '__main__':
    unittest.main()
