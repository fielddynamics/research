import unittest
import sympy as s
from conserve import step,np,HEX,run,traversal
from shell import mp, density, moments, spectral_data, restriction, bright, H


class Energy(unittest.TestCase):
    def test_exact_reflection(self):
        u,v,w,z=s.symbols('u v w z',real=True)
        a=u+s.I*v
        b=w+s.I*z
        def flip(a):
            return b*a.conjugate()/b.conjugate()
        def work(a):
            return a.conjugate()*b+a*b.conjugate()
        self.assertEqual(s.cancel(work(flip(a))-work(a)),0)
        self.assertEqual(s.cancel(flip(a)*flip(a).conjugate()-a*a.conjugate()),0)
        self.assertEqual(s.cancel(flip(flip(a))-a),0)

    def test_all_ports(self):
        r=np.random.default_rng(3528)
        x=r.normal(size=36)+1j*r.normal(size=36)
        for i in range(8):
            y=step(x,i)
            np.testing.assert_allclose(step(y,i),x,atol=1e-12)
            self.assertLess(abs(np.vdot(x,HEX@x)-np.vdot(y,HEX@y)),1e-11)
            self.assertLess(abs(np.vdot(x,x)-np.vdot(y,y)),1e-11)

    def test_sequence(self):
        y=run(traversal(333))
        self.assertLess(abs(((y@HEX)*y.conj()).sum(axis=1)).max(),1e-10)

    def test_spectrum(self):
        with mp.workdps(80):
            k,r=spectral_data()
            self.assertEqual(len(k),26)
            A=restriction(bright((0,1,2))[0],H)
            f=A.charpoly().all_coeffs()
            for a in k:
                self.assertLess(abs(mp.polyval([int(v) for v in f],a)),1e-30)
            for j in range(1,27):
                self.assertLess(abs(sum(y**j for y in k)-int((A**j).trace())),mp.mpf('1e-25'))
            for g in r:
                self.assertLess(abs(sum(g.values())-1),mp.mpf('1e-44'))

    def test_density(self):
        with mp.workdps(80):
            self.assertEqual(density([0,1],mp.mpf('0.25')),1)
            self.assertEqual(density([0,0,1],mp.mpf('0.25')),mp.mpf('1.5'))
            self.assertEqual(density([0,1,1],mp.mpf('0.25')),mp.mpf('0.5'))
            k,_=spectral_data()
            # Conditional simplex shares must sum to one.
            total=sum(density(k+[v],0) for v in k)/(len(k)*density(k,0))
            self.assertLess(abs(total-1),mp.mpf('1e-35'))

    def test_bias(self):
        with mp.workdps(80):
            w,D=moments()
        with mp.workdps(90):
            u,d=moments()
            self.assertLess(abs(D-d),mp.mpf('1e-35'))
            self.assertLess(abs(12*u[0]+12*u[1]+4*u[2]-1),mp.mpf('1e-80'))
            self.assertTrue(u[0]<u[1]<u[2] and d>mp.mpf(1)/28)


if __name__=='__main__':
    unittest.main()
