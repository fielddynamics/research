"""Revision 2 of Proof 35. Exact finite checks with deterministic sample cycles."""
from collections import Counter
from itertools import combinations, product
from math import prod
from random import Random

import sympy as sp

from guide.draw import H
from verify_gravity import L, grade, mul, scale


def dot(v, x):
    return mul(v[0], x[0]) ^ mul(v[1], x[1]) ^ mul(v[2], x[2])


def run():
    passed = []

    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        passed.append(name)
        print(f"{len(passed):02d}  PASS  {name}")

    n = 21
    I = sp.eye(n)
    C = I[:, list(range(1, n)) + [0]]
    rng = Random(35)
    # Conjugate the cycle but leave T in the original basis.
    gains = [sp.I**j * sp.Rational(j+1, 23) for j in range(n)]
    trials = []
    for j in range(24):
        order = rng.sample(range(n), n)
        Q = I[:, order]
        T = sp.diag(*gains)
        if j % 4 == 0:
            T[order[0], order[0]] = 0
        trials.append((Q*C*Q.T*T)**n == T.det()*I)
    check("Theorem 1 on 24 shuffled cycles including six blocked cases", all(trials))

    points = [(1, 0, 0)]
    for _ in range(n-1):
        points.append(L(points[-1]))
    middle = [i for i, v in enumerate(points) if grade(v) == 2]
    D2 = sp.diag(*[int(i in middle) for i in range(n)])
    masks = {"I": I, "E": I-D2, "U": I-2*D2}
    x = sp.Symbol("x")

    def slope(Y, p):
        return sp.Poly(prod(v*(1+x*a) for v, a in zip(p, Y.diagonal())), x).nth(1)

    p = [sp.Rational(j+1, 24) for j in range(n)]
    tr = {"I": 21, "E": 17, "U": 13}
    sample = {k: slope(Y, p) for k, Y in masks.items()}
    ref = {k: slope(Y, [1]*n) for k, Y in masks.items()}
    check("Six ordered distinct mask pairs and three equal pairs",
          ref == tr and all(sample[a]/ref[b] == sp.Rational(tr[a], tr[b])*prod(p)
                            for a, b in product(masks, repeat=2)))

    B = sp.Matrix(n, n, lambda k, i: int((i-k) % n in middle))
    T = sp.eye(n)/2
    T[:, 1] = (3*I[:, 0]+4*I[:, 1])/10
    TT = T.H*T
    shifts = [C**k*D2*(C**k).T for k in range(n)]
    check("All 21 unit-trace mixtures give one quarter of each scan, including mixing",
          all(M.trace() == 4 and (T*(M/4)*T.H).trace() == (B*TT.diagonal().T)[k]/4
              for k, M in enumerate(shifts)))

    target = (x-16)*(x-7)**2*(x-2)**6*(x*x-7*x+7)**6
    check("Full squared singular spectrum from the Gram polynomial",
          (B.T*B).charpoly(x).as_expr() == sp.expand(target))
    # Isolate the smaller root using rational comparisons only.
    lo, hi = sp.Rational(1099414, 10**6), sp.Rational(1099415, 10**6)
    q = lambda z: z*z-7*z+7
    check("Sharp minimum rounds to 1.0994 and inverse norm is below 0.910",
          q(lo**2) > 0 > q(hi**2) and hi**2 < 2 and 1/lo < sp.Rational(910, 1000))

    # Each column of M flattens the commutator of a diagonal basis element.
    M = sp.Matrix.hstack(*[(C*E-E*C).reshape(n*n, 1)
                            for E in (I[:, i]*I[i, :] for i in range(n))])
    G = sp.Matrix(n, 3, lambda i, j: int(grade(points[i]) == j+1))
    check("Only constant diagonals commute, including a noncommuting grade example",
          M.nullspace() == [sp.ones(n, 1)] and C*G != G)
    F = sp.Matrix(n, 3, lambda i, j: int(i % 3 == j))
    A = (B*F)[[0, 1, 20], :]
    check("Shifts 0, 1, 20 recover residue patterns fixed by C cubed",
          C**3*F == F and C*F != F and A == sp.Matrix([[0, 3, 1], [1, 0, 3], [3, 1, 0]])
          and A.rank() == 3 and (B*G)[[0, 1, 20], :].rank() == 3)

    # Use field linear forms independently of the four-entry scan mask.
    lines = {frozenset(i for i, v in enumerate(points) if dot(a, v) == 0) for a in points}
    orbits = [{(r+3*j) % n for j in range(7)} for r in range(3)]

    def fano(orbit):
        hits = [orbit & line for line in lines]
        triples = [t for t in hits if len(t) == 3]
        return (Counter(map(len, hits)) == {1: 14, 3: 7}
                and all(sum(set(pair) <= t for t in triples) == 1
                        for pair in combinations(orbit, 2))
                and all(len(a & b) == 1 for a, b in combinations(triples, 2)))

    check("Three projective L cubed orbits have Fano incidence",
          L(points[-1]) == scale(2, points[0]) and len(lines) == n
          and all(len(line) == 5 for line in lines)
          and len(set.union(*orbits)) == n and all(map(fano, orbits)))

    turn = tuple(mul(2, a) for a in range(4))
    pull = tuple(H.index(tuple(row[a] for a in turn)) for row in H)
    check("Guide cell turn and row pullback have opposite directions",
          turn == (0, 2, 3, 1) and pull == (0, 3, 1, 2))

    def triple(w, perm):
        v = tuple(perm[a] for a in w)
        return frozenset((w, v, tuple(perm[a] for a in v)))

    words = list(product(range(4), repeat=3))
    check("All 64 words agree on the orbit under either convention",
          all(triple(w, turn) == triple(w, pull) for w in words)
          and len({triple(w, turn) for w in words[1:]}) == n)
    print(f"\n{len(passed)} revision checks passed. No physical selection or calibration assumed.")


if __name__ == "__main__":
    run()
