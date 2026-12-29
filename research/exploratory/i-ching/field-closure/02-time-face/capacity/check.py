"""Two incident response components at one and twelve tetrahedral contacts.
Run with Python 3 and SymPy. No source checkout required.
"""
from itertools import permutations, combinations
from decimal import Decimal, getcontext
import sympy as sp

D = range(4)
v = [sp.Matrix(r) for r in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]]
T = sp.Matrix.hstack(*v).T / 2
I = sp.eye(3)
assert T.T*T == I and T*T.T == sp.eye(4)-sp.ones(4)/4
zero = sp.zeros(3, 1)


def sign(w):
    return (-1)**sum(i > j for i, j in combinations(w, 2))


def data(w):
    i, j, k, l = w
    # Flag tetrahedron and uniform mean / covariance.
    X = sp.Matrix.hstack(v[i], (v[i]+v[j])/2, -v[l]/3, zero)
    assert abs(X[:, :3].det()) == sp.Rational(2, 3)
    center = X*sp.ones(4, 1)/4
    cov = (X*X.T-4*center*center.T)/20
    tang = I-v[l]*v[l].T/3
    assert sp.trace(tang*cov.inv()) == 80
    # Scale both P and U by sqrt(2) for rational arithmetic.
    P = sign(w)*(v[l]-v[k])/2
    A = sign(w)*(-40*v[l]*v[l].T/33 + tang*cov.inv()/22)
    c = sign(w)*(-6*v[l]/11 - tang*cov.inv()*center/22)
    Umean = A*center+c
    assert sp.trace(A) == 0
    assert P.dot(P)/2 == 1
    assert (Umean.dot(Umean)+sp.trace(A*cov*A.T))/2 == sp.Rational(4, 11)
    assert P.dot(Umean)/2 == sp.Rational(4, 11)
    for x in X[:, :3].columnspace():  # Independent columns are the three outer vertices.
        assert v[l].dot(A*x+c-P) == 0

    # Unit equal control and opposite trial, encoded as gradients.
    common = -(v[i]+v[j])/2
    assert common.dot(common) == 1
    assert (T*common)[k] == (T*common)[l] == sp.Rational(1, 2)
    trial = zero
    for r in [1, 2, 3]:
        grad = -3*sign(w)*(v[w[r-1]]-v[w[r]])/4
        assert grad.dot(grad) == sp.Rational(9, 2)
        trial = trial + grad*sp.Rational(r, 6)
    return X, P, A, c, common, trial


flags = {w: data(w) for w in permutations(D)}
interfaces = 0
for w, (X, P, A, c, common, trial) in flags.items():
    for r in [0, 1, 2]:
        nbr = list(w)
        nbr[r], nbr[r+1] = nbr[r+1], nbr[r]
        Y, Q, B, d, other, _ = flags[tuple(nbr)]
        normal = v[w[r]]-v[w[r+1]]
        assert normal.dot(P-Q) == 0
        for m in D:
            if m == r:
                continue
            x = X[:, m]
            assert x == Y[:, m]
            assert normal.dot((A-B)*x+(c-d)) == 0
            assert x.dot(common-other) == 0
        interfaces += 1
    i, j, k, l = w
    p = (trial + flags[(i, j, l, k)][5])/2
    assert (T*p)[l] == sp.Rational(sign(w), 2)
    assert (T*p)[k] == -sp.Rational(sign(w), 2)
assert interfaces == 72
print('Exact: 24 flags, 36 internal interfaces and 24 exterior triangles verified.')
print('Exact: mean squared norm of U = 4/11, of P-U = 7/11.')
print('Exact: both readings and the common and opposite trial norms verified.')
print('Asymptotic opposite / equal ratio')
print('  one pair     %.9f' % (0.5**1.5))
print('  simultaneous %.9f <= liminf <= limsup <= %.9f' %
      ((11/8)**1.5, (9/2)**1.5))

# Deterministic finite-amplitude bounds. This table concerns the joint action.
getcontext().prec = 60
F = Decimal


def excess(b):
    return -b-(1-b).ln()-b*b/2


def lower(a):
    # x = (3 J)^(1/6). Round to the smaller side of a monotone bisection.
    lo, hi = F(0), F(1)
    for _ in range(160):
        x = (lo+hi)/2
        if 2*x*x/F(11).sqrt() + (F(14)/33).sqrt()*x**3 < a/F(2).sqrt():
            lo = x
        else:
            hi = x
    return lo**6/3


print('Amplitude  single ratio   joint lower   trial upper')
for m in [1, 2, 3, 4, 6, 8]:
    a = F(10)**(-m)
    common = excess(a)
    single = excess(a/F(2).sqrt())/common
    low = lower(a)/common
    high = excess(3*a/F(2).sqrt())/common
    assert low < high
    print(f'1e-{m}        {single:.8f}     {low:.8f}    {high:.8f}')
