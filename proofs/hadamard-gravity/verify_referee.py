"""Supplementary exact checks for the revisions to Proof 35, sections 1-6.

Run with Python 3.10+ and SymPy. Uses the field operations from verify_gravity
and constructs the scans independently from the coordinate recurrence.
"""
from itertools import product
from math import prod

import sympy as sp

from verify_gravity import L, grade, mul, trace


def run():
    passed = []

    def check(label, ok):
        if not ok:
            raise AssertionError(label)
        passed.append(label)
        print(f"{len(passed):02d}  PASS  {label}")

    H = sp.Matrix([[1, 1, 1, 1], [1, 1, -1, -1],
                   [1, -1, 1, -1], [1, -1, -1, 1]])
    field = sp.Matrix([[(-1)**trace(mul(i, j)) for j in range(4)] for i in range(4)])
    binary = sp.Matrix([[(-1)**(i & j).bit_count() for j in range(4)] for i in range(4)])
    check("both row conventions", H[[0, 1, 3, 2], :] == field == binary[[0, 2, 3, 1], :])
    words = list(product(range(4), repeat=3))
    centers = {tuple(4*H[a,i] + 2*H[b,i] + H[c,i] for i in (1, 2, 3))
               for a, b, c in words}
    check("64 distinct Tetrix centers in eighths", len(centers) == 64)
    monomials = {tuple(sum(w for w, a in zip((4, 2, 1), word) if a == j)
                       for j in range(4)) for word in words}
    z = sp.symbols("z:4")
    odd = sp.Poly(sum(z)**7, *z, modulus=2)
    check("odd multinomial support", set(odd.monoms()) == monomials and len(monomials) == 64)
    P = sp.ones(4)/4
    I4 = sp.eye(4)
    kron = sp.kronecker_product
    wired = kron(I4, I4, I4-P) + kron(I4, 2*P-I4, P)
    check("full 64-dimensional signed wiring", wired == sp.eye(64)-2*kron(I4, I4-P, P))

    orbit = [(1, 0, 0)]
    c = [0, 0, 1]
    for i in range(20):
        orbit.append(L(orbit[-1]))
        if i < 18:
            c.append(c[i+2] ^ c[i+1] ^ mul(2, c[i]))
    check("all printed third coordinates", c == [v[2] for v in orbit] ==
          [0, 0, 1, 1, 0, 3, 1, 2, 2, 2, 3, 2, 2, 1, 0, 2, 0, 2, 1, 3, 1])
    D = [i for i, value in enumerate(c) if value == 0]
    check("mask from recurrence and grade classification",
          D[1:] == [i for i, v in enumerate(orbit) if grade(v) == 2] == [1, 4, 14, 16])
    diffs = [[(i-j) % 21 for j in D if i != j] for i in D]
    check("ordered differences in the table", diffs == [
        [20, 17, 7, 5], [1, 18, 8, 6], [4, 3, 11, 9], [14, 13, 10, 19], [16, 15, 12, 2]])
    I = sp.eye(21)
    A = sp.Matrix(21, 21, lambda k, i: int((i-k) % 21 in D))
    B = A-I
    bad = A.copy()
    for k in range(21):
        bad[k, 0 if A[k, 0] else k] = 0
    check("one arbitrary deletion per row can erase a column",
          bad*sp.ones(21, 1) == 4*sp.ones(21, 1) and bad[:, 0] == sp.zeros(21, 1))
    check("all five translated deletion choices are invertible",
          all((A-I[:, [(i-d) % 21 for i in range(21)]]).det(method="domain-ge") != 0 for d in D))

    p = sp.ones(21, 1)/4
    changed = p.copy()
    changed[6], changed[7] = sp.Rational(1, 2), sp.Rational(1, 8)
    rows = [0, 1, 20]
    check("three masks cover eleven inputs", sum(bool(sum(B[rows, j])) for j in range(21)) == 11)
    check("same product and three sums with nonuniform grade three",
          grade(orbit[6]) == grade(orbit[7]) == 3 and prod(p) == prod(changed)
          and B[rows, :]*p == B[rows, :]*changed)
    check("shift two detects the change", (B*p)[2] == 1 and (B*changed)[2] == sp.Rational(5, 4))

    C = I[:, list(range(1, 21)) + [0]]
    U = sp.diag(*(1-2*int(i in D[1:]) for i in range(21)))
    T = U*C.T
    returned = (C*T)**21
    check("unitary routing preserves every intensity but reverses four signs",
          T.det() == 1 and returned.H*returned == I and returned == C*U*C.T and returned.trace() == 13)
    check("the cycle and identity agree on all scans and the full unperturbed return",
          C != I and C.T*C == I and (C*C)**21 == C**21 == I)
    # An arbitrary diagonal amplitude mask contributes each factor once iff
    # the list of visited indices is a permutation, for every starting input.
    check("every diagonal perturbation gives the same product on both routes",
          all(sorted((i+step*j) % 21 for j in range(21)) == list(range(21))
              for step in (1, 2) for i in range(21)))

    e, b, a = sp.symbols("e b a", real=True)

    def curvature(f):
        log_f = sp.log(f)
        return sp.simplify(-log_f.diff(e, 2).subs(e, 0) / log_f.diff(e).subs(e, 0)**2)

    pencil = (1+e/13)**17
    signed = pencil*(1-e**2/169)**60
    check("alternative signed comparison", pencil.diff(e).subs(e, 0) == signed.diff(e).subs(e, 0)
          and curvature(signed) == sp.Rational(137, 289))
    # The signed exponents: on the 273 points of PG(2,16), in CRT coordinates
    # (x mod 21, x mod 13), Frobenius is (a,b)->(a,-b) and inversion (a,b)->(-a,-b).
    pts = [(x % 21, x % 13) for x in range(273)]
    frob = {p: (p[0], -p[1] % 13) for p in pts}
    inv = {p: (-p[0] % 21, -p[1] % 13) for p in pts}
    even = sum(1 for p in pts if inv[p] == p) + sum(1 for p in pts if inv[p] != p) // 2
    tr_frob_even = (sum(frob[p] == p for p in pts) + sum(frob[inv[p]] == p for p in pts)) // 2
    check("signed exponents 77 and 60 from Frobenius on the inversion-even register",
          even == 137 and tr_frob_even == 17 and (even+tr_frob_even)//2 == 77
          and (even-tr_frob_even)//2 == 60)
    altered = (1+e)**16*(1+e+b*e**2)*(1-e)**4
    check("quadratic local change preserves slope and changes curvature",
          altered.diff(e).subs(e, 0) == 13 and sp.simplify(curvature(altered)-(21-2*b)/169) == 0)
    check("amplitude perturbation halves normalized curvature",
          curvature(((1+e)**17*(1-e)**4)**2) == sp.Rational(21, 338))
    ratio = ((1+a*e)**17).diff(e).subs(e, 0) / (((1+b*e)**17*(1-b*e)**4).diff(e).subs(e, 0))
    check("independent scale factor", sp.simplify(ratio-17*a/(13*b)) == 0)
    print(f"\n{len(passed)} supplementary checks passed. No physical calibration assumed.")


if __name__ == "__main__":
    run()
