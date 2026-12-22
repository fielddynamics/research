"""Recompute the currents on all three diagram pages from the complex amplitudes."""
from itertools import product
from sympy import I, Rational as R, im, simplify, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def J(x, y):
    return simplify(2*im(x.conjugate()*y))


def cycle(values):
    return [J(x, y) for x, y in zip(values, values[1:]+values[:1])]


v = [1+0*I, I, -2-I]
assert cycle(v) == [2, 4, 2]
assert 4*v[0]+2*v[1]+2*v[2] == 0
assert R(8, 4)/(9*sqrt(3)) == 2/(9*sqrt(3))
print("PASS planar diagram, three currents, eye and rotation factor")

m = sqrt(3)/2
w = -R(1, 2)+I*m
ring = cycle([R(3, 2), w+I/2, R(1, 2), w-I/2])
assert ring == [3*(m+R(1, 2)), -(m+R(1, 2)), m-R(1, 2), -3*(m-R(1, 2))]
assert sum(ring) == 2
print("PASS alternating equator, all four readings and sum")

def medial(a, b, c):
    return -a*b*c*(a+I*b)/2


for a, b, c in product((-1, 1), repeat=3):
    p = a*b*c
    z = [2*a-I*b, -a+2*I*b, -a-I*b]
    X = [p*(d+u/4) for d, u in zip([1, w, w.conjugate()], z)]
    assert simplify(sum(X)) == 0
    directed = cycle(X if p == 1 else [X[0], X[2], X[1]])
    expected = 2*p*(1+R(a, 2))*(m+R(3*b, 8))
    assert all(simplify(j-expected) == 0 and p*j > 0 for j in directed)
    y = medial(a, b, c)
    assert J(y, medial(b, -a, c)) == 1
    assert J(y, medial(a, b, -c)) == 0
print("PASS stationary diagram, eight eyes, 24 directed tip and eight clockwise core bonds")
