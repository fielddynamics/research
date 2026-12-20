"""Exact checks. Run with assertions enabled from any working directory."""
import sys
from pathlib import Path
from collections import Counter
from itertools import product
import sympy as s

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parents[1]/"v4"), str(here.parent/"flux")]
import model as m
from port import D

I, J, kron, eye = m.I, m.J, m.kron, m.Id
Y = m.C*m.S
A = eye[:, [0, 7, 14]]
P = A*D.T*D*A.T/6
d = s.Matrix([3, -1, -1, -1])
B = J + d*d.T/12
L = I-B


def sectors():
    parts = [s.zeros(64) for _ in range(4)]
    for bits in product(range(2), repeat=3):
        parts[sum(bits)] += kron(*[(B, L)[i] for i in bits])
    return parts


def address_test():
    def char(x, k):
        a, b, c = (m.mul(i, j) for i, j in zip(x, k))
        return 1 if (a ^ b ^ c) < 2 else -1

    H = s.Matrix([[char(x, k) for k in m.X] for x in m.X])/8
    E = s.eye(64)
    shift = E[:, [m.X.index(m.L(k)) for k in m.X]]
    C = H*shift*H.T
    S = E-2*kron(I, I-J, J)
    F = kron(m.F, m.F, m.F)
    assert H.T*H == E and C.T*C == E and set(C) == {0, 1}
    assert C**63 == (C*S)**63 == E and C**21 != E and C**9 != E
    assert m.restrict(C) == m.C and m.restrict(S) == m.S
    assert m.restrict(C*S*F) == m.T
    assert (C*S*F)*s.ones(64, 1) == s.ones(64, 1)
    assert m.F == J + 5*(B-J)/9 + 2*L/9
    assert B*B == B and L*L == L and B*L == s.zeros(4)
    assert Y**21 == eye and m.T.T*m.T == m.M**2
    print("64-address lift, signed return, invariant restriction and bond spectrum OK")


def probe_test(parts):
    assert D.T*D == 6*s.eye(3)-2*s.ones(3)
    assert P*P == P and P.rank() == 2
    G = m.U*P*m.U.T/192
    assert Counter(G.diagonal()) == {0: 28, s.Rational(1, 18): 36}
    assert 1-sum(x*x for x in G.diagonal())/2 == s.Rational(17, 18)
    print("binary address variance 17/18")
    assert sum(parts, s.zeros(64)) == s.eye(64)
    assert [a.trace() for a in parts] == [8, 24, 24, 8]
    blocks = [m.restrict(a) for a in parts]
    assert [a.trace() for a in blocks] == [7, 0, 12, 2]
    assert A.T*blocks[2]*A == s.diag(0, 2, 2)/3
    assert A.T*blocks[3]*A == s.zeros(3)
    a, c = s.Rational(2, 9), s.Rational(2, 3)
    var = 1+((a-c)/(a+c))**2
    assert var == s.Rational(5, 4)
    assert (1+var)*14/16-1 == s.Rational(31, 32)
    assert Y*(eye-m.M**2)*Y.T == eye-m.T*m.T.T
    for j, nums in [(0, [3, 7]), (2, [2, 6]), (3, [])]:
        cov = P*blocks[j]*P
        eigs = sorted(x for x in cov.eigenvals() if x)
        assert eigs == [s.Rational(x, 9) for x in nums]
        print("circulation count", j, "probe eigenvalues", eigs)
    for shift in (m.C, Y):
        orbit = [(shift**i).T*P*shift**i for i in range(21)]
        assert orbit == orbit[:7]*3
        R = sum(orbit[:7], s.zeros(21))
        assert R*R == R and R.rank() == 14 and R*shift == shift*R
        assert R != blocks[2]+blocks[3]
        print("stationary projector overlaps", [(R*a).trace() for a in blocks])
        hist = Counter((m.v.T*a*m.v)[0]/2 for a in orbit)
        assert hist == {0: 9, s.Rational(1, 3): 12}
        print("torsion seed, 21 energies", sorted(hist.items()))
    return blocks


def normalization():
    b, x, h = s.symbols("b x h", positive=True)
    W = -b-s.log(1-b)
    assert s.simplify(s.diff(W, b)-b/(1-b)) == 0
    for k in (1, 7):
        v = 1-b
        assert s.expand((2*k*v-2*k-2*k*s.log(v))/2-k*W) == 0
    f = x*x/2-x*b+h*W
    opt = x/(x+h)
    assert s.simplify(s.diff(f, b).subs(b, opt)) == 0
    assert s.simplify(s.diff(f.subs(b, opt), x)-x+opt) == 0
    assert s.simplify(s.limit((x-opt)/x, x, 0)-1+1/h) == 0
    n = s.symbols("n", positive=True)
    for rank in (2, 14):
        raw = [s.prod((1+s.Rational(2*i, rank))/(1+2*i/n)
                      for i in range(j)) for j in range(1, 4)]
        var = s.factor(raw[1]-1)
        mu3 = s.factor(raw[2]-3*raw[1]+2)
        assert s.simplify(var-2*(n-rank)/(rank*(n+2))) == 0
        print("sphere rank", rank, "variance", var,
              "curvature-matched third derivative in b", s.factor(mu3/var**2))
    print("KL, work and sphere moments OK")


if __name__ == "__main__":
    address_test()
    probe_test(sectors())
    normalization()
