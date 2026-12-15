"""Infinite-time mean of squared skew readings, before normalization."""
from itertools import combinations
import sympy as s
from experiment import x,poly,modes,H,LABELS,cost,subpowers

# Representative Walsh indices for the scalar, one dipole and parity.
representatives = (0,1,7)


def resolvent_numerator(k):
    f=poly(k)
    v=modes[:,k]
    m=[(v.T*H**j*v)[0]/8 for j in range(f.degree())]
    return s.Poly(sum(f.nth(i)*m[j]*x**(i-j-1)
                      for i in range(1,f.degree()+1) for j in range(i)),x)


def residue_power(k):
    f=poly(k)
    r=(resolvent_numerator(k)*s.invert(f.diff(),f)).rem(f)
    # Trace of multiplication by r^2 in Q[x]/f = sum over roots.
    return sum(s.Poly(x**j*r.as_expr()**2,x).rem(f).nth(j) for j in range(f.degree()))


def differences(k,l):
    t=s.Symbol('t')
    return s.Poly(s.resultant(poly(k).as_expr().subs(x,t),
                              poly(l).as_expr().subs(x,t+x),t),x)


def averaged(initial):
    # Per-mode initial powers. All three dipoles have the same complex amplitude.
    A,B,C=[p*residue_power(k) for p,k in zip(initial,representatives)]
    by_weight={1:A*B,2:B*C,3:A*C}
    w=s.Matrix([by_weight[k.bit_count()] for d,k,g in LABELS])
    return w/sum(w)


if __name__=='__main__':
    powers=[residue_power(k) for k in representatives]
    print('Mean core return powers (scalar, each dipole, parity)',powers)
    for label,inputs in [('equal',(1,1,1)),('instantaneous witness',(1,1,2)),
                         ('compensated',[1/p for p in powers])]:
        w=averaged(inputs)
        print(label,'initial powers',inputs)
        print('mean raw power, normalized after averaging, by k',list(subpowers(w)))
        print('direct and redistributed costs',[s.N(val,10) for val in cost(w)])
