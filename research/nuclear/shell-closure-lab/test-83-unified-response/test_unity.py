"""Test 83. Exact identities, numerical cross-checks and adverse controls."""
import unittest
from itertools import permutations
import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.integrate import quad
from response import (Q, R, ONES, action, drop, gradient, response, isolated, recover,
                      weights, levels, spectral, tree_frame, physical_echo, return_map, Echo)
from balance import subset_means, thirds, leakage, compare, cluster_packing
from verify import period_phase, slope

W=weights()
P=levels(W)
I=np.eye(64)
D=[b-a for a,b in zip(P,P[1:])]


def close(a,b,tol=2e-11):
    np.testing.assert_allclose(a,b,atol=tol,rtol=0)


class Algebra(unittest.TestCase):
    def test_radial_action(self):
        r,q=sp.symbols('r q',positive=True)
        L=lambda z:z**2/2+sp.Rational(2,3)*z**sp.Rational(3,2)
        primitive=sp.Rational(2,3)*q**sp.Rational(3,2)*sp.log(r)-q**2/(2*r)
        self.assertEqual(sp.simplify(primitive.diff(r)-r*r*L(q/r**2)),0)

    def test_polynomial(self):
        x=sp.symbols('x')
        f=(7-x)*(x-1)/8
        self.assertEqual([f.subs(x,i) for i in (7,3,1)],[0,1,0])
        self.assertEqual(sp.rem(f**2-f,(x-1)*(x-3)*(x-7),x),0)

    def test_general_response(self):
        a,b,c=sp.symbols('a b c',positive=True)
        projection=lambda x:(x-c)*(a+b+c-x)/(a*b)
        self.assertEqual([sp.simplify(projection(x)) for x in (c,b+c,a+b+c)],[0,1,0])

    def test_echo_derivative(self):
        g=sp.symbols('g',positive=True)
        f=sp.Function('omega')(g)
        phase=-8*sp.pi*(f-1)/g
        self.assertEqual(sp.simplify(g**2*phase.diff(g)/(8*sp.pi)-f+1+g*f.diff(g)),0)

    def test_symbolic_leakage(self):
        # Multiply B^-T(I-U^T U)B^-1 by B^T and B before simplification.
        U=sp.Matrix(4,4,sp.symbols('x:16'))
        B=sp.eye(4)-U
        self.assertEqual((B.T+B-B.T*B-sp.eye(4)+U.T*U).applyfunc(sp.expand),sp.zeros(4))


class Geometry(unittest.TestCase):
    def test_angles(self):
        close(W.reshape(4,16).sum(1),.25)
        close(W.reshape(4,4,4).sum(2),(np.ones((4,4))+2*np.eye(4))/24)
        close(W[:4],[.043869914023,.027043361992,.027043361992,.027043361992])
        self.assertTrue(np.all(W>0))

    def test_permutations(self):
        for p in permutations(range(4)):
            C=np.eye(4)[list(p)]
            T=np.kron(C,np.kron(C,C))
            close(T@W,W)
            for op in P:
                close(T@op,op@T)

    def test_flag(self):
        for j,A in enumerate(P):
            close(W[:,None]*A,A.T*W)
            for k,B in enumerate(P):
                close(A@B,P[min(j,k)])
            close(R@A,A@R)

    def test_ranks(self):
        self.assertEqual([np.linalg.matrix_rank(Q@d) for d in D],[1,4,16])
        self.assertEqual([np.linalg.matrix_rank(d) for d in D],[3,12,48])

    def test_direct_radial_integration(self):
        for b in (0,1):
            for q in (.02,1,7):
                def field(r):
                    z=q/r**2
                    return z+np.sqrt(z) if b else (z+np.sqrt(z**2+4*z))/2
                close(drop(q,1.,3.,b),quad(field,1.,3.)[0])

    def test_first_and_second_variations(self):
        rng=np.random.default_rng(8302)
        x=rng.uniform(.25,2,64)
        v=rng.normal(size=64)
        eps=1e-5
        close((action(x+eps*v,W)-action(x-eps*v,W))/(2*eps),v@(W*gradient(x,W)),2e-9)
        for b in (0,1):
            diff=(gradient(x+eps*v,W,regime=b)-gradient(x-eps*v,W,regime=b))/(2*eps)
            close(diff,response(x,W,regime=b)@v,2e-9)

    def test_both_regimes_any_shell_width(self):
        for b in (0,1):
            for radii in ([1,2,4,8],[.5,.8,5.,9.5],[1,3,4,5]):
                for load in (.05,1.,17.):
                    d,values=spectral(response(load*ONES,W,radii,b),W)
                    close(d,D[1])
                    self.assertTrue(np.all(np.diff(values)>0))

    def test_nonuniform_control(self):
        x=np.linspace(.3,5.,64)
        with self.assertRaises(ValueError):
            spectral(response(x,W),W)
        self.assertGreater(np.linalg.norm(response(x,W)@D[1]-D[1]@response(x,W)),.01)

    def test_shuffled_addresses(self):
        rng=np.random.default_rng(8311)
        for b in (0,1):
            for _ in range(10):
                K=response(rng.lognormal(size=64),W,regime=b)
                ix=rng.permutation(64)
                w,p=recover(K[np.ix_(ix,ix)])
                close(w,W[ix])
                for orig,got in zip(P,p):
                    close(orig[np.ix_(ix,ix)],got)

    def test_two_load_operator(self):
        rng=np.random.default_rng(8312)
        T=4*P[1]+2*P[2]+I
        for _ in range(25):
            x=rng.lognormal(size=64)
            close(8*isolated(x,W),T)
            close(8*(gradient(4*x,W)/2-gradient(x,W)),T@x)
            close((7*I-T)@(T-I)/8,D[1])
        # A potential measurement also works for empty sectors.
        close(8*(gradient(4*I[12],W)/2-gradient(I[12],W)),T[:,12])

    def test_exterior_does_not_cancel(self):
        K=2*response(4*ONES,W,regime=0)-response(ONES,W,regime=0)
        self.assertGreater(np.linalg.norm(K-isolated(ONES,W)),.1)

    def test_depth_clock(self):
        # The log part counts shells. The raw dyadic 7:3:1 spectrum fails
        # a single-time pulse because its two adjacent gaps are 4 and 2.
        count=2/np.log(2)*(response(ONES,W)-isolated(ONES,W))
        close(count,sum(P[1:]))
        close((count-I)@(3*I-count),D[1])
        close(expm(1j*np.pi*(3*I-count)),I-2*D[1])


class Dynamics(unittest.TestCase):
    def test_tree_metric(self):
        root,layers=tree_frame(W)
        close(root,W)
        for d,L in zip(D,layers):
            close(sum(B.T@B for B in L),W[:,None]*d)
        rows=np.vstack([root,*[L.reshape(-1,64) for L in layers]])
        close((rows/W)@rows.T,I)

    def test_echo_traces(self):
        sign=return_map(W,-np.eye(3))
        close(sign,I-2*D[1])
        for s in [-1,0,1]:
            M=Q@((1+s)*I/2+(1-s)*sign/2-P[0])
            close(np.trace(M),17+4*s)
            close(np.linalg.slogdet(expm(np.log(.3)*M))[1],(17+4*s)*np.log(.3))

    def test_synchronizing_all_durations_fails(self):
        close(return_map(W,I[:3,:3]),I)
        self.assertGreater(np.linalg.norm(2*P[0]-I-(I-2*D[1])),1)

    def test_halfway_real_part_requires_two_paths(self):
        temp=return_map(W,-1j*np.eye(3))
        close(np.trace(Q@(temp.real-P[0])),-15.)
        close(np.trace(Q@((I+return_map(W,-np.eye(3)))/2-P[0])),17.)

    def test_phase_slope(self):
        e=Echo()
        dt=1e-5
        close((period_phase(e.g+dt)-period_phase(e.g-dt))/(2*dt),slope(e),1e-7)

    def test_equal_energy_with_different_returns(self):
        e=Echo()
        z=np.eye(8)[1]
        from echo import sv
        for n in [0,1,2]:
            y=e.analytic(z,e.time*n)
            close(np.exp(1j*e.time*n)*y,(-1)**n*e.analytic(z,0))
            close(sv.energy(y),sv.energy(e.analytic(z,0)))

    def test_full_graph(self):
        x=Q@np.linspace(-.4,.4,64)
        out,cells=physical_echo(x,W)
        self.assertEqual(cells,20)
        close(out,(I-2*D[1])@x,2e-9)


class Nuclear(unittest.TestCase):
    def test_minimum(self):
        x=np.array(cluster_packing())
        close(x,x[1]*np.arange(5))

    def test_real_contractions(self):
        rng=np.random.default_rng(8313)
        for _ in range(256):
            a,b=np.linalg.qr(rng.normal(size=(4,4)))[0],np.linalg.qr(rng.normal(size=(4,4)))[0]
            U=(a*rng.uniform(size=4))@b
            p,q=thirds(subset_means(U))
            close(np.linalg.det(I[:4,:4]-U),q-p)
            close(leakage(U),-p-q)
            self.assertLessEqual(abs(q),abs(p)+1e-12)

    def test_orthogonal_equality(self):
        rng=np.random.default_rng(83)
        for _ in range(25):
            U=np.linalg.qr(rng.normal(size=(4,4)))[0]
            U[:,0]*=np.linalg.det(U)
            close(sum(thirds(subset_means(U))),0)

    def test_singular_limit(self):
        for t in [-1.,0.,.5,1.]:
            p,q=thirds(subset_means(np.diag([1,t,t,t])))
            close(p,q)

    def test_real_scalar_sufficiency(self):
        for r in [-1.,-.5,0.,.95]:
            p,q=thirds(subset_means(r*np.eye(4)))
            close(q/p,r)

    def test_complex_exception(self):
        U=np.diag(np.exp(1j*np.pi*np.array([1,1,1,6])/4))
        close(U.conj().T@U,np.eye(4))
        p,q=thirds(subset_means(U).real)
        self.assertGreater(abs(q),abs(p))

    def test_data(self):
        result=compare()
        close(result['oxygen']['excess'],.11282957)
        self.assertEqual([result[k] for k in ('windows','outside','conservative_3sigma')],
                         [516,245,155])
