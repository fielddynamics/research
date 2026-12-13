import unittest
import numpy as np
import sympy as sp
from scipy.linalg import expm, svdvals

from echo import Echo, sv, PLUS, MINUS, MID, Z, G_FAST
from experiment import inventory, power, unit, free_scale_floor
from algebra import H0, V, A, C, G, spaces, certificate, resonance, g, w, F
from core import grade, orbit_rows
from null_bridge import transported
from matter import inputs, STENCIL


def close(x,y,tol=2e-11):
    np.testing.assert_allclose(x,y,atol=tol,rtol=0)


class Algebra(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.U,cls.W = spaces()
        cls.cert = {(n,m):certificate(n,m) for n,m in [(1,0),(2,1),(3,2),(4,-1),(4,1),(4,3)]}

    def test_vector_sectors(self):
        self.assertEqual(self.U.T*self.U,8*sp.kronecker_product(sp.eye(3),G))
        for operator,block in [(H0,A),(V,C)]:
            self.assertEqual(operator*self.U,self.U*sp.kronecker_product(sp.eye(3),block))

    def test_dark_sectors(self):
        for s,B in self.W.items():
            self.assertEqual(B.rank(),5)
            self.assertEqual(H0*B,B)
            self.assertEqual(V*B,s*B/2)
            self.assertEqual(self.U.T*B,sp.zeros(9,5))
        self.assertEqual(self.W[1].T*self.W[-1],sp.zeros(5))

    def test_resonance(self):
        self.assertEqual(sp.expand(2560*resonance(4,1)-g*(1715*g**2+12340*g-15456)),0)
        self.assertEqual(sp.expand(40*resonance(1,0)-g*(10*g**2+209*g-138)),0)

    def test_secant_bounds(self):
        # The highest eigenvalue is convex. Check endpoints and right derivative.
        self.assertEqual((-F.diff(g)/F.diff(w)).subs({g:0,w:1}),-sp.Rational(1,6))
        for point,val in [(0,1),(2,2)]:
            K = G*(val*sp.eye(3)-A-point*C)
            K = K.extract([0,2,1],[0,2,1])
            self.assertTrue(K == K.T)
            self.assertTrue(all(K[:i,:i].det()>0 for i in (1,2)))
            self.assertTrue(K.det()==0 if point==0 else K.det()>0)

    def test_reference_admissibility(self):
        self.assertTrue(self.cert[4,-1]['h']<0)
        for key in ((2,1),(3,2),(4,3)):
            self.assertTrue(self.cert[key]['h']>sp.Rational(1,4))
        for key in ((1,0),(4,1)):
            self.assertTrue(0<self.cert[key]['h']<sp.Rational(1,4))

    def test_threshold(self):
        self.assertTrue(sp.Rational(70,100)<self.cert[1,0]['critical']<sp.Rational(71,100))
        self.assertTrue(sp.Rational(148,100)<self.cert[4,1]['critical']<sp.Rational(149,100))

    def test_branch_numerics(self):
        for key,model in [((1,0),Echo(G_FAST,1)),((4,1),Echo())]:
            c = self.cert[key]
            close([float(c[k]) for k in ('gain','h','norm','delta')],
                  [model.g,model.h,model.n,model.delta])


class Cell(unittest.TestCase):
    def setUp(self):
        self.e = Echo()
        self.rng = np.random.default_rng(82)

    def test_code_isometry(self):
        close(self.e.code.T@self.e.code,np.eye(8))
        close(self.e.code.T@sv.V@self.e.code,2*self.e.h*np.eye(8))

    def test_port_visibility(self):
        inner=list(sv.inner.values())
        close(PLUS[inner],0)
        close(MINUS[inner],0)
        self.assertEqual(np.linalg.matrix_rank(self.e.bright[inner]),3)

    def test_not_closed_at_intermediate_time(self):
        z = np.eye(8)[4]
        state = self.e.analytic(z,self.e.time/8)
        self.assertGreater(np.linalg.norm(state-self.e.code@(self.e.code.T@state)),0.1)

    def test_constant_gain_and_native_rhs(self):
        e=self.e
        for _ in range(50):
            z=unit(self.rng,8)
            t=self.rng.uniform(0,5*e.time)
            state=e.analytic(z,t)
            close(sv.gain(np.vdot(state,sv.V@state).real/2),e.g)
            close(sv.rhs(state),-1j*(sv.H0+e.g*sv.V)@state)

    def test_nonconstant_gain_control(self):
        y = np.sqrt(self.e.n)*PLUS[:,0]
        self.assertGreater(abs(sv.gain(np.vdot(y,sv.V@y).real/2)-self.e.g),0.02)

    def test_echo_entire_basis(self):
        for j,z in enumerate(np.eye(8)):
            close(self.e.analytic(z,self.e.time)*np.exp(1j*self.e.time),
                  (-1 if j<3 else 1)*self.e.analytic(z,0))

    def test_native_energy(self):
        e=self.e
        ref=sv.energy(e.analytic(np.eye(8)[7],0))
        for _ in range(40):
            z=unit(self.rng,8)
            close(sv.energy(e.analytic(z,9.1))-ref,e.delta*np.linalg.norm(z[:3])**2)

    def test_code_packing_energy(self):
        e=self.e
        ref=sv.energy(e.analytic(np.eye(8)[7],0))
        for x in np.eye(21):
            cells=e.pack(x)
            close(np.linalg.norm(cells,axis=1),1)
            close(sum(sv.energy(e.analytic(z,0))-ref for z in cells),
                  e.delta*np.linalg.norm(x[MID])**2)

    def test_all_eight_strobes(self):
        e=self.e
        x=unit(self.rng,21)
        for j in range(9):
            t=j*e.time/4
            evolved=np.array([e.analytic(z,t) for z in e.pack(x)])
            x1=e.decode(evolved)*np.exp(1j*(t-e.time))*(-1)**j
            expected=x.copy()
            expected[MID]*=np.exp(3j*np.pi*j/4)
            close(x1,expected)

    def test_origin_quadrature_and_null_relation(self):
        e=self.e
        for j,s in ((0,1),(2,0),(4,-1)):
            t=j*e.time/4
            out=[]
            for x in np.eye(21):
                states=np.array([e.analytic(z,t) for z in e.pack(x)])
                out.append((e.decode(states)*np.exp(1j*(t-e.time))).real)
            projected=Z@np.array(out).T@Z.T
            close(projected,grade(s))
            close(projected@transported(),transported(s))

    def test_full_nonlinear_evolution(self):
        e=self.e
        x=unit(self.rng,21)
        final=np.array([e.evolve(e.analytic(z,0)).y[:,-1] for z in e.pack(x)])
        expected=x.copy()
        expected[MID]*=-1
        close(e.decode(final),expected,2e-9)

    def test_fast_growth_control(self):
        fast=Echo(G_FAST,1)
        self.assertGreater(np.linalg.eigvals(fast.generator(np.eye(8)[0])).real.max(),7)
        self.assertLess(np.linalg.eigvals(fast.generator(np.eye(8)[4])).real.max(),1e-6)

    def test_phase_drift(self):
        gen=self.e.generator(np.eye(8)[0])
        self.assertLess(np.linalg.eigvals(gen).real.max(),1e-6)
        self.assertGreater(svdvals(expm(self.e.time*gen))[0],30)

    def test_scale_nonuniqueness(self):
        # Alter Stage VII gain parameter tau, adjust norm, retain the same clock.
        e=self.e
        for tau in (0.5,1,2):
            n=tau*sv.CHI*e.g/((1+tau-e.g)*e.h)
            z=unit(self.rng,8)
            y=e.analytic(z,0)*np.sqrt(n/e.n)
            close(sv.rhs(y,tau),-1j*(sv.H0+e.g*sv.V)@y)
            if tau!=1:
                self.assertGreater(abs(n-e.n),0.01)


class MassChecks(unittest.TestCase):
    def test_exact_alpha_powers(self):
        W = orbit_rows()[0].sum(axis=2)
        def exact_ratio(k):
            t = W[:k].sum(axis=0)
            return sp.Rational(int(t[MID]@t[MID]), int(t@t))
        self.assertEqual(exact_ratio(1),sp.Rational(4,21))
        self.assertEqual(exact_ratio(2),sp.Rational(36,61))
        self.assertEqual(exact_ratio(4)-4*exact_ratio(1),sp.Rational(4,105))
        self.assertTrue(exact_ratio(2)>2*exact_ratio(1))

    def test_sector_wrap(self):
        close(inventory(64,64),0)
        close(inventory(2,65),inventory(2,1))

    def test_symmetric_stencil(self):
        for n in range(1,64):
            for sign in (1,-1):
                close(sum(c*power(n+i,n+j,sign) for i,j,c in STENCIL),0)

    def test_free_scale_lower_bound(self):
        sites,rows,obs=inputs()
        use=np.array([i for i,r in enumerate(rows[:400]) if int(r['transfer'])])
        self.assertEqual(len(use),357)
        y=obs[use]-np.array([float(rows[i]['previous']) for i in use])
        for sign in (1,-1):
            x=np.array([sum(c*power(p+i,q+j,sign) for i,j,c in STENCIL)
                        for p,q,d in sites[use]])
            self.assertGreater(free_scale_floor(x,y),0.233)
