"""Rational enclosure at pi. Uses exact integer powers, no floating eigensolver."""
from fractions import Fraction as Q
from math import factorial
from functools import cache

import origin as o
from sympy import SparseMatrix

def atan(q, n=18):
    terms = [Q((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(n+1)]
    return sorted([sum(terms), sum(terms[:-1])])


@cache
def enclosure():
    # Machin's identity and alternating bounds for arctan.
    a, b = atan(5)
    c, d = atan(239)
    t = Q(314159265358979323846, 10**20)
    assert t < 16*a-4*d < 16*b-4*c < t+Q(1, 10**20)
    H = o.bloch()
    assert max(sum(abs(y) for y in H.row(i)) for i in range(72)) == 14
    assert 14*t < 44
    n = 180
    # Unitary evolution bounds the time derivative and integral Taylor remainder.
    err = 14*Q(1, 10**20)+Q(44**(n+1), factorial(n+1))
    R = SparseMatrix(9*H)
    v = 4*o.s.sqrt(2)*o.LIFT[:, 1]
    assert v.dot(v) == 32
    # All other output elements vanish by the moment identity.
    accum = [Q(0)]*4
    term = Q(1)
    for j in range(n+1):
        for i, row in enumerate((2, 39)):
            accum[2*i+j%2] += int(v[row])*term*(-1)**((j+1)//2)
        term *= t/(9*(j+1))
        v = R*v
    # Squared norm error bounded by 2 err + err^2 after projection.
    g = sum(x*x for x in accum)/32
    radius = 2*err+err**2
    return (g-radius)*Q(2, 3), (g+radius)*Q(2, 3)


if __name__ == '__main__':
    lo, hi = enclosure()
    scale = 10**16
    print('Power per unit norm squared at pi, in units of 10^-16')
    print(lo*scale//1, '< value <', -((-hi*scale)//1))
