"""Rational enclosure of the actual three-time measurement matrices."""
from fractions import Fraction as F
from math import factorial
import sympy as s
import cube_proof as p
import cube_read as c

PI = F(314159265358979323846,10**20)
SCALE = 10**12


def require(value):
    if not value:
        raise ArithmeticError('Enclosure failed')


def atan_partial(q,n):
    return sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))


def constants():
    # Alternating bounds applied to Machin's identity.
    lo = 16*atan_partial(5,18)-4*atan_partial(239,19)
    hi = 16*atan_partial(5,19)-4*atan_partial(239,18)
    require(PI<lo<hi<PI+F(1,10**20))
    require(11*PI/6< F(29,5) and 5*F(29,5)**2 < 13**2)
    require(F(13**97,factorial(97))<F(1,10**40))


def approximations(tick):
    """Rational Taylor polynomials of degree 96. Return four port gains."""
    require(tick in p.SAMPLES)
    a = tick*PI/6
    def sine(k):
        # sin(sqrt(k)*a)/sqrt(k)
        return sum((-k)**j*a**(2*j+1)/factorial(2*j+1) for j in range(48))
    u = sine(1)
    co = sum((-2)**j*a**(2*j)/factorial(2*j) for j in range(49))
    return (u**3/2,u*(1-co)/4,(u-sine(5))/4,(u-sine(4))/2)


def certificate(phase):
    constants()
    b,ids,_ = p.coordinates(phase)
    kinds = [p.TYPES.index(c.kind(c.WORDS[i])) for i in ids]
    m = []
    for tick in p.SAMPLES:
        w = [round(y*SCALE) for y in approximations(tick)]
        m.extend([[int(x)*w[k] for x,k in zip(row,kinds)] for row in b])
    a = s.Matrix(m)/SCALE
    # Each trig primitive errs by < 10^-18 (argument error plus Taylor bound).
    # Each gain errs by < 10^-16 before rounding, < 10^-12 afterwards.
    # Each integer Walsh orbit sum has magnitude at most 3.
    require(abs(b).max()<=3)
    inverse = a.inv()
    bound = max(sum(abs(x) for x in inverse.row(i)) for i in range(21))
    product = bound*s.Rational(63,SCALE)
    require(product<s.Rational(1,10**8))
    return bound,product


if __name__=='__main__':
    for j in (1,2):
        norm,err = certificate(j)
        print('Phase',j,'rounded inverse infinity norm',float(norm),
              'relative perturbation bound',float(err),'< 1e-8')
