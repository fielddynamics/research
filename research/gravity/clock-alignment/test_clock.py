"""Exact algebra, followed by numerical cross-checks of the unprojected dynamics."""
from unittest import TestCase
from itertools import product
from math import pi
import numpy as np
from scipy.linalg import expm
import sympy as s
import clock as c
import paired as p


class Spectrum(TestCase):
    def test_clock_constraint(self):
        # Scalar phase and odd frequency 1 are both present in the code.
        E = p.encoder()[:15,:]
        G = s.diag(s.zeros(1), (s.eye(6)-p.X)/2,p.I-p.P,p.I-p.P)
        self.assertEqual((G*E).rank(),9)
        self.assertEqual(((s.eye(15)-p.RETURN)*E).rank(),9)
        self.assertEqual(((s.eye(15)+p.RETURN)*E).rank(),4)

    def test_cycles(self):
        self.assertEqual(c.A*c.V,c.V*p.kron(s.ones(2),s.eye(3)))
        self.assertEqual(c.PATH.T*c.PATH,s.eye(12))

    def test_ports(self):
        for i in p.F:
            T=c.ports[i].T*c.CA
            self.assertEqual(c.W*T,-s.Rational(2,9)*T)
            self.assertEqual(c.WC*T,s.zeros(4,3))
            self.assertEqual(T,c.ports[i+4].T*c.CB)

    def test_paths(self):
        k=s.symbols('k',real=True)
        for f in [False,True]:
            H=c.cell72(f,k)
            K=c.path(0 if f else 2*k/9)
            self.assertEqual(H*c.PATH,c.PATH*p.kron(K,s.eye(3)))

    def test_exact_polynomial(self):
        h,x=s.symbols('h x')
        Q=c.path(h)-s.eye(4)
        self.assertEqual(s.expand(Q.charpoly(x).as_expr()-(x*x-h*x-1)*(x*x+h*x-1)),0)

    def test_reciprocal_splitting(self):
        h=s.Symbol('h',positive=True)
        a,b=(s.sqrt(4+h*h)+h)/2,(s.sqrt(4+h*h)-h)/2
        self.assertEqual(s.expand(a*b),1)
        self.assertEqual(s.expand(a-b),h)
        # B1 and its first three powers span all four path coordinates.
        Q=c.path(h)
        self.assertEqual(s.Matrix.hstack(*[(Q**i)[:,0] for i in range(4)]).det(),h**2)

    def test_all_gamma_modes(self):
        for f,roots in [(False,{}),(True,{0:10,2:10})]:
            a=c.gamma_poly(f)
            self.assertEqual(s.degree(a,s.Symbol('x')),72)
            self.assertEqual(s.polys.polytools.ground_roots(a),roots)

    def test_prepared_exception(self):
        # kappa=27/4 gives shifted frequencies 2,1/2. Only the first pair works.
        H=c.path(s.Rational(3,2))
        self.assertEqual(H.eigenvals(),{-1:1,3:1,s.Rational(1,2):1,s.Rational(3,2):1})

    def test_rate_vs_offset(self):
        # Relative energy zero is a separate premise for coherent recombination.
        a,b=s.symbols('a b', real=True)
        residual=(a*c.A+b*s.eye(36))*c.V-c.V*p.kron(a*s.ones(2)+b*s.eye(2),s.eye(3))
        self.assertEqual(residual.applyfunc(s.expand),s.zeros(36,6))
        self.assertEqual((2*s.Rational(1,2))%2,1)
        self.assertEqual((2+1)%2,1)


class Momentum(TestCase):
    def test_gram(self):
        G=[]
        for i in p.F:
            T=c.ports[i].T*c.CA
            gi=(3*s.eye(3)-p.S[i,:].T*p.S[i,:])/8
            self.assertEqual(T.T*T,gi)
            G.append(gi)
        self.assertEqual(sum(G,s.zeros(3)),s.eye(3))
        for i,j in product(p.F,repeat=2):
            self.assertEqual(s.trace(G[i]*G[j]),s.Rational(9,32) if i==j else s.Rational(5,32))

    def test_nonuniform_leakage(self):
        for z in [(1,1,1,1),(1,-1,1,-1),(1,s.I,-1,-s.I),(1,1,s.I,1)]:
            H=c.cell72(False,1,z)
            L=(s.eye(72)-c.PATH*c.PATH.T)*H*c.PATH
            expected=2*s.Rational(4,81)*s.Rational(5,32)*(16-sum(z)*s.conjugate(sum(z)))
            self.assertEqual(s.expand(s.trace(L.H*L)-expected),0)


class Timing(TestCase):
    def test_digit_definition(self):
        self.assertEqual(c.pi_walk(),(332,333,(3,2)))
        self.assertIsNone(c.pi_walk(331))

    def test_certified_records(self):
        self.assertEqual(c.certified_records(),[1,3,5,7,9]+list(range(333,2926,324)))

    def test_first_improvement(self):
        x=s.sqrt(82)-9
        self.assertTrue(36*x<2<37*x)
        self.assertTrue(37*x-2<x<2-35*x)
        self.assertTrue(x<s.Rational(1,9))

    def test_pell_subsequence(self):
        a,b=9,1
        for _ in range(5):
            self.assertEqual(a*a-82*b*b,-1)
            self.assertEqual((a%2,b%2),(1,1))
            a,b=163*a+1476*b,18*a+163*b
        self.assertEqual(s.expand((9+s.sqrt(82))**3),2943+325*s.sqrt(82))

    def test_numerical_hopping_control(self):
        for k,t in [(.999,811),(1.,333),(1.001,809)]:
            self.assertEqual(next(m for m in c.record_numbers(k) if m>9),t)

    def test_numerical_full_graph(self):
        # Direct eigensolve of the original Bloch matrix without path reduction.
        ms=[1,3,9,333,2925]
        np.testing.assert_allclose(c.spatial_errors((0,0,0),ms),
                                   [c.error(m) for m in ms],rtol=0,atol=1.e-10)
        self.assertGreater(c.spatial_errors((pi/4,0,0),[333])[0],1.4)

    def test_numerical_projection_amplitude(self):
        H=np.array(c.path(2/9),float)
        for m in [1,3,5,9,333,2925]:
            a=expm(-1j*pi*m*H)[0,0]
            self.assertLess(abs(a+c.retained(m)),2.e-11)
            self.assertLess(abs(c.retained(m)),1)


class Recovery(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.C,cls.B,cls.D=c.reduced()

    def test_orbit_basis(self):
        X=c.compress()
        self.assertEqual(X.T*X,3*s.eye(21))
        self.assertEqual(self.C**21,s.eye(21))
        for A,K in zip([p.route(),*c.pieces()],[self.C,self.B,self.D]):
            self.assertEqual(A*X,X*K)

    def test_instantaneous_losses(self):
        for M in (self.B,self.D):
            self.assertEqual(M.T,M)
            self.assertEqual(M*M,M)
            self.assertEqual(s.trace(M),4)
        self.assertEqual(s.trace(self.B*self.D),s.Rational(3,2))
        self.assertEqual((self.B+self.D).rank(),7)
        self.assertNotEqual(self.B*self.D,self.D*self.B)

    def test_direct_projected_step(self):
        # Inject the attenuation into the native six edge differences before
        # constructing the gates. Then compare with the pulled-back projectors.
        r=s.Rational(3,5)
        E=p.encoder()
        gate=E.T*s.diag(p.RETURN,-r*s.eye(3))*E
        W=p.kron(p.W,p.W)
        h=p.kron(p.H,p.I)
        bc=p.kron(p.I,h*p.kron(p.J,p.J)*W*gate*W*h)
        flip=p.perm(p.TRIPLES,lambda v:(v[1],v[0],v[2]))
        rotate=p.perm(p.TRIPLES,lambda v:(p.MUL[2][v[2]],v[0],v[1]))
        A=rotate*flip*bc*flip*bc
        K=self.C*(s.eye(21)+(r-1)*self.D)*(s.eye(21)+(r-1)*self.B)
        self.assertEqual(A*c.compress(),c.compress()*K)
        self.assertEqual(K.det(),r**8)

    def test_four_steps(self):
        cert=list(c.survivor_certificate())
        self.assertEqual([n for j,n,z in cert],[14,8,3,1,1])
        self.assertEqual(cert[3][2],s.Rational(1300181309,4294967296))

    def test_uniform_signal(self):
        u=s.ones(21,1)
        self.assertEqual(self.C*u,u)
        self.assertEqual((self.B+self.D)*u,s.zeros(21,1))
        self.assertEqual(p.kron(p.W,p.W,p.W)*c.compress()*u,
                         (64*s.eye(64)[:,0]-s.ones(64,1))/8)

    def test_grade_response(self):
        X=c.compress()
        M=s.diag(*[int(b and c0==0) for a,b,c0 in p.TRIPLES])
        D=X.T*M*X/3
        u=s.ones(21,1)
        self.assertEqual((u.T*D*u)[0],4)
        self.assertEqual((u.T*(s.eye(21)-D)*u)[0],17)
        self.assertEqual((u.T*(s.eye(21)-2*D)*u)[0],13)

    def test_nonuniform_stationary_transmission(self):
        v=s.ones(21,1)+s.eye(21)[:,1]
        x=self.C*v
        T=s.diag(*[v[i]/(2*x[i]) for i in range(21)])
        self.assertEqual((T.diagonal().tolist()[0]).count(s.Rational(1,2)),19)
        self.assertEqual(set(T.diagonal()),{1,s.Rational(1,2),s.Rational(1,4)})
        self.assertEqual(T.det(),2**s.Integer(-21))
        self.assertEqual(self.B*v,s.zeros(21,1))
        self.assertEqual(self.D*v,s.zeros(21,1))
        self.assertEqual(self.C*T*x,x/2)

    def test_mirror(self):
        names=sorted(set(p.point(q) for q in p.TRIPLES[1:]))
        J=p.perm(names,lambda v:tuple(p.MUL[x][x] for x in v))
        X=c.compress()
        self.assertEqual(J*self.C*J,X.T*p.route(3)*X/3)
        self.assertEqual(J*self.B*J,self.B)
        self.assertEqual(J*self.D*J,self.D)

    def test_numerical_power_and_volume(self):
        for m in (1,9,333,2925):
            r,_,low,high,mean,wrong,e=c.cycle_result(m)
            self.assertLess(low,mean)
            self.assertAlmostEqual(high,1,places=11)
            self.assertGreater(wrong,0)
            self.assertAlmostEqual(np.linalg.det(c.measured_step(r)),r**8,places=11)


class MaskResponse(TestCase):
    def test_ideal_reference(self):
        from response import response
        self.assertEqual(response(1,1),(1,17,-17))
        self.assertEqual(response(1,2),(1,13,-21))

    def test_surviving_slopes(self):
        from response import response
        for r in (s.Rational(3,5),s.Rational(-1,2)):
            a,b=response(r,1),response(r,2)
            self.assertEqual(a[:2],(1,17))
            self.assertEqual(b[:2],(1,13))
            self.assertNotEqual(a[2],-17)
            self.assertEqual(b[2]+21,4*(a[2]+17))

    def test_equal_gain(self):
        from response import response
        self.assertEqual(response(0,2,s.eye(21)/2)[:2],(s.Rational(1,2**42),13))

    def test_different_gain(self):
        from response import response,counterexample
        a,b=[response(s.Rational(3,5),w,*counterexample()) for w in (1,2)]
        self.assertEqual(a[0],s.Rational(1,2**42))
        self.assertNotEqual(13*a[1],17*b[1])

    def test_independent_numerical_curvature(self):
        from response import response,middle
        r=s.Rational(3,5)
        M=c.measured_step(float(r))
        u=np.ones(21)/np.sqrt(21)
        for j in (1,2):
            y=np.diag(np.array(s.eye(21)-j*middle(),float))
            def log_power(e):
                x=np.linalg.matrix_power(M*np.sqrt(1+e*y),21)@u
                return np.log(x@x)
            h=.0003
            value=(log_power(h)+log_power(-h)-2*log_power(0))/h**2
            self.assertAlmostEqual(value,float(response(r,j)[2]),places=5)
