"""Run with python -m unittest research.test_gfd_knowledge from repository root."""
import json
import unittest
from itertools import product

import mpmath as mp
import numpy as np
import sympy as s

from proofs import verify_gfd_dag as dag
from research import gfd_algebra as gfd


class Knowledge(unittest.TestCase):
    def test_frame_and_faces(self):
        M = s.Matrix([[1,1,1], [1,-1,-1], [-1,1,-1], [-1,-1,1]])
        P = s.eye(4) - s.ones(4)/4
        self.assertEqual(M*M.T, 4*P)
        self.assertEqual(M.T*M, 4*s.eye(3))
        # Any mixed choice has a nonzero recession direction in 1-perp.
        for signs in product([-1,1], repeat=4):
            if len(set(signs)) == 2:
                v = -P*s.Matrix(signs)
                self.assertTrue(all(a*b < 0 for a,b in zip(v, signs)))
                self.assertEqual(M*(M.T*v/4), v)

    def test_coupling(self):
        k = s.Symbol('k')
        a,b,c = [gfd.coupling_polynomial(k,i) for i in (1,0,-1)]
        self.assertEqual(s.expand(a*c), 1+k**2+k**4)
        self.assertEqual(a-c, 2*k)
        self.assertEqual(a+c, 2*b)
        self.assertEqual((b/c).subs(k,4), s.Rational(17,13))

    def test_exchange_and_work(self):
        x = s.Symbol('x', positive=True)
        for n in (1,2,3):
            h = x**n/(1+x**n)
            self.assertEqual(s.simplify(h+h.subs(x,1/x)), 1)
            self.assertEqual(s.cancel(h-x*(1-h)) == 0, n==1)
        F = x**2-2*x+2*s.log(1+x)
        flux = s.cancel(s.diff(F,x)/2)
        self.assertEqual(s.simplify(flux-x*x/(1+x)),0)
        self.assertEqual(s.simplify(x*flux.diff(x)/flux), (x+2)/(x+1))
        self.assertEqual(s.limit(F/x**3,x,0), s.Rational(2,3))

    def test_weak_field(self):
        ys = np.array([0.,1e-60,1e-20,1e-12,.124999**2,.125**2,.126**2,1,1e120])
        with mp.workdps(120):
            us = [mp.sqrt(y) for y in ys]
            ref = [float(u*u-2*u+2*mp.log1p(u)) for u in us]
        np.testing.assert_allclose(gfd.aqual_energy_functional(ys),ref,rtol=5e-14,atol=0)
        self.assertGreater(gfd.aqual_energy_functional(1e-12),0)

    def test_read(self):
        H = s.Matrix([[(-1)**((i&j).bit_count())
                       for i in range(4)] for j in range(4)])/2
        I = s.eye(4)
        kron = s.kronecker_product
        W = kron(H,I,I)*kron(I,H,I)*kron(I,I,H)
        self.assertEqual(W,kron(H,H,H))
        self.assertEqual(W.T*W,s.eye(64))
        dims = []
        for d in range(4):
            def rotate(w):
                return tuple([0,2,3,1][i] for i in w)
            orbits = {min(w,rotate(w),rotate(rotate(w))) for w in product(range(4),repeat=d)}
            dims.append(len(orbits))
        ranks = np.diff(dims).tolist()
        self.assertEqual(ranks,[1,4,16])
        t = s.symbols('a b c',real=True)
        T = s.diag(*(v for v,r in zip(t,ranks) for _ in range(r)))
        self.assertEqual((T.T*T).det(),t[0]**2*t[1]**8*t[2]**32)
        b = s.Matrix([int(i<16) for i in range(64)])
        self.assertEqual((W*b)[0],2)
        self.assertTrue(all((W*b)[i]==0 for i in range(64) if i%16))

    def test_manifest(self):
        m = json.loads((dag.PROOFS/'dag_manifest.json').read_text())
        nodes,_ = dag.audit_graph(m)
        dag.audit_files(m,nodes,dag.REPO_ROOT)
        for bad in [[],['absent'],[nodes[0]['folder']],m['unregistered_folders']*2]:
            with self.assertRaises(ValueError):
                dag.audit_files(dict(m,unregistered_folders=bad),nodes,dag.REPO_ROOT)

    def test_source_discrimination(self):
        # P26 grades, preserving the trace and staying in the passive range
        # for a sufficiently small perturbation of any interior p.
        e, p = s.symbols('e p', positive=True)
        p1, p2, p3 = p+4*e, p-e, p
        trace = (p1+4*p2+16*p3)/21
        volume = p1*p2**4*p3**16
        self.assertEqual(trace,p)
        self.assertEqual(volume.diff(e).subs(e,0),0)
        self.assertEqual(volume.diff(e,2).subs(e,0),-20*p**19)
        self.assertEqual((volume/trace**21).subs({e:1,p:10}),s.Rational(45927,50000))
        # Identical column intensities do not determine a determinant.
        mixing = s.Matrix([[1,s.Rational(3,5)],[0,s.Rational(4,5)]])
        gram = mixing.T*mixing
        self.assertEqual(gram.diagonal(),s.Matrix([[1,1]]))
        self.assertEqual(gram.det(),s.Rational(16,25))

    def test_pointing_compression(self):
        # 3 choices of a nonzero symbol and one fixed symbol per digit.
        words = list(product(range(4),repeat=3))
        signs = [(-1)**(int(i==j)+int(i==k)) for i,j,k in words]
        self.assertEqual(signs.count(1),40)
        pos,neg = s.sqrt(s.Rational(40,64)),s.sqrt(s.Rational(24,64))
        mean,other = s.Matrix([pos,neg]),s.Matrix([-neg,pos])
        self.assertEqual(mean.dot(other),0)
        self.assertEqual(other.dot(s.diag(1,-1)*other),-s.Rational(1,4))

    def test_deep_speed_and_dual(self):
        k,r,b = s.symbols('k r b', positive=True)
        v2 = r*(r**-2)**(1/(k+1))
        self.assertEqual(s.simplify(r*v2.diff(r)/v2-(k-1)/(k+1)),0)
        x = (b+s.sqrt(b**2+4*b))/2
        self.assertEqual(s.simplify(x*x-b*(x+1)),0)

    def test_work_and_registration(self):
        R,b,a,c,u,v,z = s.symbols('R b a c u v z',positive=True)
        energy = R**2/2-R*b-b-s.log(1-b)
        settled = R/(1+R)
        self.assertEqual(s.simplify(energy.diff(b).subs(b,settled)),0)
        self.assertEqual(s.simplify(energy.subs(b,settled)-R**2/2+R-s.log(1+R)),0)
        pair = (a*(u-z)**2+c*(v-z)**2)/2
        common = (a*u+c*v)/(a+c)
        self.assertEqual(s.simplify(pair.diff(z).subs(z,common)),0)
        self.assertEqual(s.simplify(pair.subs(z,common)-a*c*(u-v)**2/(2*(a+c))),0)

    def test_prefix_recovery(self):
        mean = s.ones(4)/4
        identity = s.eye(4)
        p1 = s.kronecker_product(identity,mean,mean)
        p2 = s.kronecker_product(identity,identity,mean)
        eye = s.eye(64)
        response = 4*p1+2*p2+eye
        self.assertEqual((7*eye-response)*(response-eye)/8,p2-p1)
        returned = eye-p2+s.kronecker_product(identity,2*mean-identity,mean)
        self.assertEqual(returned,eye-2*(p2-p1))
        self.assertEqual(returned**2,eye)
        q,a,b = s.symbols('q a b',positive=True)
        slope = (1/a-1/b)*q+s.log(b/a)*s.sqrt(q)
        self.assertEqual(s.simplify(slope.subs(q,4*q)/2-slope-(1/a-1/b)*q),0)

    def test_primal_dual_curvature(self):
        x = s.Symbol('x',positive=True)
        b = x**2/(1+x)
        primal = x*b.diff(x)/b
        dual = (2/b.diff(x))/(2*x/b)
        self.assertEqual(s.simplify(primal*dual),1)
        self.assertEqual(s.limit(dual,x,0),s.Rational(1,2))

    def test_frame_counterexamples(self):
        t = s.sqrt(2)
        V = s.Matrix([[-1,0,0],[1,1,1],[1,-1+t,-1-t],[1,-1-t,-1+t]]).T
        self.assertEqual((V.T*V).applyfunc(s.expand),s.diag(2,4,8,8)-s.ones(4))
        self.assertEqual(V.rank(),3)
        self.assertNotEqual(V*s.ones(4,1),s.zeros(3,1))
        for k in range(2,9):
            P = s.eye(k)-s.ones(k)/k
            X = s.sqrt(s.Rational(k,k-1))*P
            self.assertEqual(X.T*X,k*P/(k-1))
            self.assertEqual(X.rank(),k-1)
            self.assertEqual(X*s.ones(k,1),s.zeros(k,1))
