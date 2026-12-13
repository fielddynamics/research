"""Algebraic checks for the symmetry constraint and the inverse target."""
from itertools import product
import sympy as s
import numpy as np

import reciprocal as r
from hierarchy import T

X = s.Symbol('x')


def permutation(perm):
    """Act on both chamber labels and the actual scalar/polar sign coordinates."""
    m = np.zeros((36,36),int)
    for side,i,j in product([0,1],range(4),range(4)):
        m[16*side+4*perm[j]+perm[i],16*side+4*j+i] = 1
    # H_CO=-T, so the origin block intertwines the central permutation.
    signs = r.hc.T
    gram = signs.T@m[np.ix_(r.C,r.C)]@signs
    if np.any(gram%8):
        raise ArithmeticError('Expected an integral action on O')
    m[32:,32:] = gram//8
    return m


def lowest_terms():
    """Enumerate a^i b^j conjugate(a)^k conjugate(b)^l, total charge one."""
    out = []
    for i,j,k,l in product(range(4),repeat=4):
        if i+j+k+l<=3 and i+j-k-l==1 and (i-j-k+l)%3==0:
            out.append((i,j,k,l))
    return sorted(out)


def inverse_polynomial():
    """Squared frequencies in the uniform Walsh sector at the inverse target.

    The equal, in-phase standing mode has real lateral entries proportional to
    (2,-1,-1). At p=1/16 the elementary magnitude squared is 5/256.
    """
    u = r.frame(0)
    h = s.Matrix(u.T@r.H@u)/4
    k = s.Matrix((u.T@r.D@r.R@u).astype(int))/4
    sq = s.diag(0,4,1,1,0,4,1,1,0)*s.Rational(5,256)
    g = 512/(15*s.sqrt(5))
    t = s.Symbol('t')
    l = t*(k*sq+sq*k.T)
    return s.factor(((h+l)*(h+3*l)).charpoly(X).as_expr()).subs(t,g)


def certify():
    # Every pole rotation gives the same nontrivial character on a pure wave.
    perms = [s.Matrix(permutation(p)) for p in T]
    stack = s.Matrix.vstack(*(p-perms[0] for p in perms[1:]))
    basis = s.Matrix.hstack(*stack.nullspace())
    cyclic = perms[0]
    # The nontrivial part of the simultaneous eigenspace has no central entries.
    common = s.Matrix.vstack(stack,s.eye(36)+cyclic+cyclic**2)
    w = s.Matrix.hstack(*common.nullspace())
    yield 'all four turns commute with H', all(p*s.Matrix(r.H)==s.Matrix(r.H)*p for p in perms)
    yield 'fixed common-action sector', basis.cols==9
    yield 'four-dimensional real winding space', w.cols==4
    yield 'central tiles and origin absent', w[np.r_[r.C,r.O].tolist(),:]==s.zeros(12,4)
    yield 'two cubic scalar terms and no linear one', lowest_terms()==[(0,2,1,0),(2,0,0,1)]
    a,b,d=s.symbols('a b d',real=True)
    norm,ab=a*a+b*b,a*b
    gap=norm**3/2-ab**2*(norm+2*ab*d)
    factors=(a-b)**2*(norm**2/2+norm*ab+ab**2)+2*ab**3*(1-d)
    yield 'sharp cubic bound via nonnegative gap for a,b>=0 and d<=1',s.expand(gap-factors)==0
    p=s.Rational(1,16)
    g=512/(15*s.sqrt(5))
    yield 'minimum coupling for target',s.simplify(p-g**2*(1-p)**3/3072)==0
    f=25*X**3-590*X**2+2521*X-3876
    q=25*X**3+(320*s.sqrt(5)-1690)*X**2+(19041-5056*s.sqrt(5))*X-20736
    yield 'exact uniform-sector factorization',s.expand(inverse_polynomial()-X**2*(X-4)*f*q/625)==0
    yield 'nonreal squared frequencies imply growing exponents',s.discriminant(f,X)==-233287512000


if __name__=='__main__':
    for name,passed in certify():
        print('PASS' if passed else 'FAIL',name)
        if not passed:
            raise ArithmeticError(name)
    print('Uniform-sector polynomial:',inverse_polynomial())
