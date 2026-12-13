"""Symbolic identities and solver checks. Run the data generation scripts first."""
import csv
import sys
import unittest
from itertools import product
import numpy as np
import sympy as s
from radial import HERE,profiles,load_from_ratio
from nonlinear import Solver,boundary,coefficients
from fourth import hierarchy
from compare import measure,opposed_chi
sys.path.insert(0,str(HERE.parent/'04-shell-algebra'))
from constitutive import channel

def rows(path):
    with (HERE/path).open() as f:
        return list(csv.DictReader(f))

class Identities(unittest.TestCase):
    def test_circulation(self):
        x,y,z=s.symbols('x y z')
        u=s.Matrix([x,y,z])
        n=s.Matrix([1,1,1])
        normal=n/s.sqrt(3)
        a=s.Matrix([2,-1,-1])/s.sqrt(6)
        b=normal.cross(a)
        polynomials=[x*y*z,s.prod(normal.cross(u))]
        for p in polynomials:
            self.assertEqual(s.expand(sum(s.diff(p,i,2) for i in u)),0)
        for j in range(12):
            angle=s.pi*j/6
            p=a*s.cos(angle)+b*s.sin(angle)
            self.assertEqual(s.simplify(s.sqrt(54)*s.prod(p)),s.cos(3*angle))
            self.assertEqual(s.simplify(s.sqrt(54)*s.prod(normal.cross(p))),s.sin(3*angle))

    def test_boundary(self):
        n=np.ones(3)/np.sqrt(3)
        a=np.array([2,-1,-1])/np.sqrt(6)
        for z,t,psi in product([-.61,.2,.85],[-.5,.3,2.1],[0,.4,np.pi/2]):
            v=z*n+np.sqrt(1-z*z)*(np.cos(t)*a+np.sin(t)*np.cross(n,a))
            true=np.cos(psi)*np.prod(v)+np.sin(psi)*np.prod(np.cross(n,v))
            self.assertAlmostEqual(true,boundary(z,t-psi/3,psi),places=14)

    def test_j_and_forcing(self):
        m,j=s.symbols('m j',positive=True)
        expected=[
            [-4*m*(1-m)/(2-m)**2,-6*(6-m)/(2-m),18*m/(2-m)],
            [-2*m/(1+m)**3,-6*(5*m+3)/(1+m),9*m*(m+2)/(1+m)]]
        for b in (0,1):
            g=(1-m)/(1+b*m)
            q=1+g
            x=m/(1-m)**(b+1)
            mux=1/s.diff(x,m)
            c=s.factor(1+x*s.diff(mux,m)/2)
            dm=-2*m*g/q
            log=lambda f:s.factor(dm*s.diff(f,m)/f)
            h=log(mux)
            e=1+log(q*m)
            self.assertEqual(s.simplify(e-[m*(4-3*m)/(2-m)**2,2*m/(1+m)][b]),0)
            dj=j*j-e*j-12/q
            B=c*j*j-s.Rational(9,2)
            rhs=-(h-2*j)*B-s.diff(B,m)*dm-s.diff(B,j)*dj-21*j
            self.assertEqual(s.factor(rhs-sum(t*j**(2-i) for i,t in enumerate(expected[b]))),0)
            slope=expected[b][1]
            # Negative linear term and negative value already at j=2.
            v=s.Symbol('v',positive=True)
            for f in (slope,2*slope+expected[b][2]):
                self.assertTrue(s.factor(f.subs(m,v/(1+v))).is_negative)

    def test_implicit_shift(self):
        x,xp,u,up,v,R,q,j=s.symbols('x xp u up v R q j',nonzero=True)
        a=-u/x
        b=-(v+up*a+xp*a*a/2)/x
        k=(R*b/a**2).subs({up:-j*u/R,xp:-2*x/(q*R)})
        self.assertEqual(s.simplify(k+j-1/q+R*x*v/u**2),0)

    def test_newtonian_limit(self):
        a,t=s.symbols('a t')
        A=(3+4*a)/(1-a)
        C=(10+4*a)/(1-a)
        y=-t-A*t**2-(A**2+6)*t**3-(A**3+18*A+C)*t**4
        # Keep only terms of total order <= 4 in the implicit equation.
        y2=t**2+2*A*t**3+(3*A**2+12)*t**4
        y3=-t**3-3*A*t**4
        F=1-A*y+6*y2-C*y3
        exact=(1-a)*(1-A*t+6*t**2-C*t**3)
        for k in range(4):
            self.assertEqual(s.simplify(s.expand(exact).coeff(t,k)-s.binomial(-3,k)+a*s.binomial(4,k)),0)
        for k in range(5):
            self.assertEqual(s.cancel(s.expand(y+t*F).coeff(t,k)),0)

    def test_channel_shape(self):
        r,k=s.symbols('r k',positive=True)
        B=(1-r*r)*(2-k*(1+r*r))/r**6
        self.assertEqual(s.simplify(r**8*s.diff(B,r,2)-42*(2-k)+40*r*r-6*k*r**4),0)
        self.assertEqual(s.simplify(s.diff(B,r,2).subs(r,1)/(8*s.diff(B,r).subs(r,1))
                                    +s.Rational(11,8)+k/(4*(1-k))),0)

    def test_load_inverse(self):
        for h in [.04,.1,.4,.7,.9,.999]:
            r=channel(np.pi/6,h)/2
            self.assertAlmostEqual(load_from_ratio(r),h,places=9)
            self.assertAlmostEqual(opposed_chi(r)[1]*(1-r)**2,channel(np.pi/12,h)/2-(1+r)/2,places=12)
        with self.assertRaises(ValueError):
            load_from_ratio(1.01)

class Differential(unittest.TestCase):
    def test_flux_law(self):
        for b in (0,1):
            x=np.geomspace(1e-7,1e4,60)
            m=coefficients(x,b)
            np.testing.assert_allclose(m,x*(1-m)**(b+1),rtol=2e-11)

    def test_previous_gap(self):
        for old in rows('../04-shell-algebra/gaps.csv'):
            y=profiles(float(old['share']),int(old['branch']))(2.)
            self.assertAlmostEqual(1.5*y['V6']/54,float(old['gap']),places=11)

    def test_profile_signs(self):
        data=rows('profiles.csv')
        self.assertEqual(len(data),2928)
        for r in data:
            self.assertGreater(float(r['j']),np.sqrt(6))
            self.assertGreater(float(r['V6']),0.)
            self.assertLess(float(r['kappa']),1-np.sqrt(6))

    def test_weighted_harmonics(self):
        solver=Solver(.5,0)
        self.assertLess(np.max(abs((solver.Y*solver.w)@solver.Y.T-np.eye(len(solver.modes)))),1e-12)
        angular=((solver.B*solver.w)@solver.B.T+(solver.C*solver.w)@solver.C.T)
        np.testing.assert_allclose(angular,np.diag([l*(l+1) for l,k in solver.modes]),atol=5e-11)

    def test_zero_drive(self):
        for b in (0,1):
            solver=Solver(.5,b).solve(0)
            self.assertEqual(np.max(abs(solver.v)),0.)
            self.assertAlmostEqual(solver.radius(.3),2.,places=12)

    def test_fourth_order(self):
        for b in (0,1):
            p=profiles(.5,b)
            h=hierarchy(.5,b)
            for r in [1.1,1.5,2,3]:
                for k in ['U','V6','kappa']:
                    self.assertAlmostEqual(p(r)[k],h(r)[k],places=7)

    def test_grid(self):
        data=rows('highest_modes.csv')
        self.assertEqual(len(data),192)
        self.assertGreater(min(float(r['chi']) for r in data),1.6)
        self.assertLess(max(float(r['stability']) for r in data),1e-4)

    def test_full_solution(self):
        for b in (0,1):
            solver=Solver(.5,b,n=42,L=15)
            limit=hierarchy(.5,b)(2)
            for psi in [0,np.pi/4,np.pi/2]:
                r=measure(solver,.1,psi)
                self.assertLess(r['flux_spread'],1e-10)
                wide=measure(solver,.2,psi)
                # Compare the small-drive limit after cancelling O(eps^2) drift.
                self.assertAlmostEqual((4*r['chi']-wide['chi'])/3,limit['chi'],delta=3e-5)
                self.assertAlmostEqual(r['kappa'],limit['kappa'],delta=.002)
                self.assertLess(r['channel_chi'],0)
                self.assertGreater(r['quarter_residual'],0)

    def test_survey(self):
        data=rows('nonlinear.csv')
        self.assertEqual(len(data),108)
        for row in data:
            self.assertLess(float(row['flux_spread']),1e-10)
            self.assertLess(float(row['trace_error']),1e-11)
            self.assertGreater(float(row['min_radial']),0)
            self.assertGreater(float(row['chi']),0)
            self.assertLess(float(row['channel_chi']),0)
        for row in rows('convergence.csv'):
            self.assertLess(float(row['chi_error']),1e-5)
            self.assertLess(float(row['kappa_error']),1e-5)

    def test_high_field(self):
        a=4**-7
        A=(3+4*a)/(1-a)
        C=(10+4*a)/(1-a)
        target=(A**3+18*A+C)/(4*A**2)
        for b in [0,1]:
            d=hierarchy(.999999,b)(2.)
            self.assertAlmostEqual(d['chi'],target,delta=4e-5)

if __name__=='__main__':
    unittest.main(verbosity=2)
