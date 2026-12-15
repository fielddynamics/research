"""Frequency exclusions and constitutive comparisons, in exact arithmetic."""
import sympy as s
from experiment import x, poly


def beat_polynomials():
    # |E_a-E_b| comes with both signs. Keep zero frequencies too.
    t = s.Symbol('t')
    polynomials = [poly(k).as_expr() for k in [0, 1, 3, 7]]
    outputs = [s.Poly(1,x),s.Poly(1,x)]
    for i,p in enumerate(polynomials):
        for j,q in enumerate(polynomials):
            res = s.resultant(p.subs(x,t), q.subs(x,t+x), t)
            group = (i+j)%2
            outputs[group] = s.lcm(outputs[group],s.Poly(res,x))
    return outputs


b,r,h = s.symbols('b r h',nonnegative=True)


def C(y):
    return y**2/2+b*y**3/3


def constrained_energy():
    return s.expand(137*C(r)+28*C(r/28))


def signed_probe():
    # For a fixed external field amplitude r, relax 28 independent real auxiliaries.
    expr = 137*r**2/2+28*(h**2/2-r*h/28)
    return s.simplify(expr.subs(h,s.solve(s.diff(expr,h),h)[0]))


if __name__ == '__main__':
    even,odd = beat_polynomials()
    print('Beat polynomial degrees (even, odd):',even.degree(),odd.degree())
    print('GCD:',s.gcd(even,odd).as_expr())
    print('Constrained energy:',constrained_energy())
    print('Small-signal curvature:',s.diff(constrained_energy(),r,2).subs(r,0))
    print('Relaxed linear probe curvature:',s.diff(signed_probe(),r,2))
