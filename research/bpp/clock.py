"""Exact series recurrence and sampling obstructions for the previous Stage VII orbit.

This is an arithmetic compatibility calculation, distinct from the Stage IX
network. Physical time is not identified across the two models.
"""
from fractions import Fraction
from math import gcd, lcm
import sympy as sp

Z = sp.Symbol('z')
FREQUENCIES = (Fraction(1,2), Fraction(11,10), Fraction(3,2))


def kernel(visibility):
    """Derive the response from power and the amplitude arc, without slot input."""
    eps=sp.Symbol('eps')
    a=2*(1-Z)
    b=Z*(2-Z)
    d=1+(1-Z)**2
    r=((1+eps)*a)**2+b*b+2*visibility*(1+eps)*a*b
    return sp.cancel((4/d)*(sp.diff(r,eps)/r).subs(eps,0))


def normalized(visibility,n):
    """Taylor coefficients multiplied by sqrt(2)^j via exact division."""
    p,q=sp.fraction(kernel(visibility))
    p,q=sp.Poly(p,Z),sp.Poly(q,Z)
    seq=[]
    for j in range(n):
        seq.append((p.nth(j)-sum(q.nth(k)*seq[j-k]
                                 for k in range(1,min(j,q.degree())+1)))/q.nth(0))
    return [v*sp.sqrt(2)**j for j,v in enumerate(seq)]


def shortest_period(visibility,limit=72):
    """Certify a period using polynomial division, not repeated rounded values."""
    p,q=sp.fraction(kernel(visibility))
    for n in range(2,limit+1,2):
        # The obligatory pole 1+i requires n divisible by eight.
        poly=sp.cancel(p*(1-Z**n/2**(n//2))/q)
        if poly.is_polynomial(Z) and sp.degree(poly,Z)<n:
            return n
    raise ValueError("No normalized period in the scan")


def projective_period(m):
    """Phase differences at m samples per Stage VII quarter cycle."""
    return lcm(*(Fraction((u-v)/(4*m)).denominator
                 for u in FREQUENCIES for v in FREQUENCIES))


def first_subdivision(period):
    return period//gcd(period,projective_period(1))


def harmonics(visibility):
    """Find active harmonics via exact roots of the reduced denominator."""
    n=shortest_period(visibility)
    q=sp.fraction(kernel(visibility))[1]
    roots=[]
    for k in range(n):
        angle=2*sp.pi*sp.Rational(k,n)
        term=sp.sqrt(2)*(sp.cos(angle)+sp.I*sp.sin(angle))
        if sp.expand(q.subs(Z,term))==0:
            roots.append(k if k<=n//2 else k-n)
    return tuple(sorted(roots))
