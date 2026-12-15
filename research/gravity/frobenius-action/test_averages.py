import unittest
import sympy as s
from averages import (representatives,combinations,residue_power,resolvent_numerator,
                      poly,x,differences,averaged,cost)
from experiment import modes,H,LABELS,core,skew


class Averages(unittest.TestCase):
    def test_all_dipoles_transmit_identically(self):
        M=modes[:,[0,1,2,4,7]]
        for _ in range(36):
            g=modes.T*M
            self.assertEqual(g[1,1],g[2,2])
            self.assertEqual(g[1,1],g[4,3])
            for j,k in enumerate([0,1,2,4,7]):
                self.assertTrue(all(g[i,j]==0 for i in range(8) if i!=k))
            M=H*M

    def test_resolvents(self):
        for k,num in [(0,x*x+3*x),(1,x**3+x*x-4*x),(7,1)]:
            self.assertEqual(resolvent_numerator(k).as_expr(),num)
            R=(modes[:,k].T*(5*s.eye(36)-H).inv()*modes[:,k])[0]/8
            self.assertEqual(R,resolvent_numerator(k).eval(5)/poly(k).eval(5))

    def test_disjoint_differences_inside_each_pair(self):
        for k,l in combinations(representatives,2):
            f=differences(k,l)
            self.assertEqual(f.degree(),poly(k).degree()*poly(l).degree())
            self.assertEqual(f.sqf_part().degree(),f.degree())
            self.assertEqual(s.gcd(f,s.Poly(f.as_expr().subs(x,-x),x)).degree(),0)

    def test_amplitude_routing(self):
        a,b,c=s.symbols('a b c',real=True)
        d,e,f=s.symbols('d e f',real=True)
        z=core({0:a+s.I*d,1:b+s.I*e,2:b+s.I*e,4:b+s.I*e,7:c+s.I*f})
        for r,(_,k,_) in zip(skew(z),LABELS):
            det={1:a*e-d*b,2:b*f-e*c,3:a*f-d*c}[k.bit_count()]
            self.assertEqual(s.expand(r**2-256*det**2),0)

    def test_normalize_after_averaging(self):
        factors=[residue_power(k) for k in representatives]
        self.assertEqual(factors,[s.Rational(2315,5422),s.Rational(42735,109621),1])
        w=averaged([1/v for v in factors])
        self.assertEqual(w,s.ones(28,1)/28)
        for inputs in [(1,1,1),(1,1,2)]:
            self.assertTrue(all(v>s.Rational(1,28) for v in cost(averaged(inputs))))


if __name__=='__main__':
    unittest.main()
