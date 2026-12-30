"""Exact certificates for the unknown-base quarter-turn criterion in BBP_FILTER.md."""
from itertools import accumulate, permutations
from math import gcd
import sympy as sp

x, r = sp.symbols('x r', positive=True)
CLOCKS = sorted(set(permutations((3,3,1,1))))
SHORT, LONG = (3,1,1,3), (1,3,3,1)


def taps(clock, sinks):
    offsets = tuple(accumulate((0,)+clock[:-1]))
    return sum(sinks)-sum(w*x**s for w,s in zip(sinks,offsets[1:],strict=True))


def null_conditions(p):
    """p(i sqrt(r)) = a + i sqrt(r) b, with rational polynomials a, b."""
    rem = sp.Poly(p,x).rem(sp.Poly(x**2+r,x))
    return sp.expand(rem.nth(0)),sp.expand(rem.nth(1))


def primitive(clock,t,u):
    if not (t>u>0 and gcd(t,u)==1):
        raise ValueError('Expected reduced t/u > 1')
    if clock==SHORT:
        return t*(t-u),u*u,u*(t-u)
    if clock==LONG:
        return t**3*(t-u),u*u*(t*t-t*u+u*u),u**3*(t-u)
    raise ValueError('Clock has equal-sign imaginary terms')


def classify():
    accepted=[]
    for clock in CLOCKS:
        for sinks in sorted(set(permutations((2,1,1)))):
            p=taps(clock,sinks)
            assert p.subs(x,1)==0
            a,b=null_conditions(p)
            # r = L^(1/4). Only common zeros at r>1 can annihilate the pole.
            common=sp.gcd(a,b)
            for root in sp.real_roots(common) if common.has(r) else []:
                if root>1:
                    accepted.append((clock,sinks,root**4))
    assert accepted==[(SHORT,(2,1,1),16)]
    print('PASS 18 schedules, arbitrary real base L>1. Unique match',accepted[0])
    a,b,c=sp.symbols('a b c')
    for clock in CLOCKS:
        re,im=null_conditions(taps(clock,(a,b,c)))
        if clock not in (SHORT,LONG):
            assert sp.expand(im).coeff(a)*sp.expand(im).coeff(c)>0
            continue
        assert sp.expand(re-(a+b+c-b*r**2))==0
        assert sp.expand(im-(r*(a-c*r) if clock==SHORT else c*r**3-a))==0
        # Normalized real sinks under the quarter-wave condition.
        q=1/r**2
        power=1 if clock==SHORT else 3
        w=(1-q)/(1+r**power)
        poly=taps(clock,(r**power*w,q,w))
        assert all(sp.cancel(v)==0 for v in null_conditions(poly))
        far=sp.sqrt(r/2)*(-1+sp.I)
        expected=(2-sp.sqrt(2*r)*(r-1) if clock==SHORT else 2+sp.sqrt(2*r)*r**3*w)
        assert sp.simplify(poly.subs(x,far)-expected)==0
        for t in range(2,21):
            for u in range(1,t):
                if gcd(t,u)!=1:
                    continue
                sinks=primitive(clock,t,u)
                assert gcd(*sinks)==1
                assert sum(sinks)==(t*t if clock==SHORT else t*t*(t*t-t*u+u*u))
                assert all(v.subs(r,sp.Rational(t,u))==0 for v in null_conditions(taps(clock,sinks)))
    assert sp.expand(2*(r-2)*(r*r+1) - (2*r*(r-1)**2-4))==0
    print('PASS joint quarter-turn and far pole criterion for positive real weights')
    print('PASS both primitive families, all reduced 1 < t/u with t ≤ 20')


def integral():
    p=taps(SHORT,(2,1,1))
    assert sp.expand(p-(1-x)*(x*x+2)*(x*x+2*x+2))==0
    antiderivative=2*sp.log((2-x*x)/(x*x-2*x+2))+4*sp.atan(x-1)
    assert sp.cancel(antiderivative.diff(x)-p/(1-x**8/16))==0
    assert antiderivative.subs(x,1)-antiderivative.subs(x,0)==sp.pi
    assert p.diff(x).subs(x,1)==-15
    counter=primitive(SHORT,3,1)
    assert counter==(6,1,2)
    q=taps(SHORT,counter)
    assert sp.integrate(q,(x,0,1))>4
    print('PASS exact integral π, endpoint slope −15, positive base-81 control > 4')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    classify()
    integral()
