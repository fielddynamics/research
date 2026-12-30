"""Exact slot coordinates and the six-route map. See SEVEN_READ.md."""
from itertools import permutations

import mpmath as mp
import sympy as s


def slot_map():
    """Pair conjugate logarithms in the eighth-root filter, then extract coefficients."""
    r = s.sqrt(2)
    pi, log2, log3, log5, angle, silver, tilt = s.symbols("P L2 L3 L5 A B C")
    basis = (pi, log2, log3, log5, angle, silver, tilt)
    pairs = [(log2 / 2, pi / 4),
             ((log2 - log3) / 2, tilt / r),
             ((log2 - log5) / 2, pi / 4 - angle)]
    slots = []
    for j in range(1, 9):
        v = log2 / 2 + silver / r + (-1)**j * (log2 / 2 - silver / r)
        for m, (a, b) in enumerate(pairs, 1):
            theta = s.pi*m*j / 4
            v += 2*(a*s.cos(theta) + b*s.sin(theta))
        slots.append((r**j * v / 8).expand())
    return s.Matrix(slots).jacobian(basis).T


def route_map():
    """Columns are the six dual path divergences from CORE_TEAM.md."""
    unit = s.eye(6)
    cols, signs = [], []
    for a, b, c in permutations((1, 2, 4)):
        cols.append(4*unit[:, a-1] - 2*unit[:, b-1] - unit[:, a+b-1] - unit[:, 6-a])
        word = [2*((a >> k) & 1) + ((b >> k) & 1) for k in (2, 1, 0)]
        word.append(word[0] ^ word[1] ^ word[2])
        assert len(set(word)) == 4 and a+b == 7-c
        signs.append((-1)**sum(x > y for j, x in enumerate(word) for y in word[j+1:]))
    return s.Matrix.hstack(*cols), s.Matrix(signs)


def check():
    M = slot_map()
    assert M.shape == (7, 8) and M.rank() == 7
    assert M.nullspace() == [s.Matrix([8, -8, -4, -8, -2, -2, 1, 0])]
    B = M[:, :6]
    assert B.rank() == 6 and B[1, :] == s.zeros(1, 6)
    checks = (0, None, s.Rational(5, 2), s.Rational(9, 2), s.Rational(3, 4),
              s.Rational(15, 4), s.Rational(-5, 4))
    for j, closure in enumerate(checks):
        target = s.eye(7)[:, j]
        if closure is None:
            assert B.row_join(target).rank() == 7
            continue
        w, params = B.gauss_jordan_solve(target)
        assert not params.rows and sum(w) == closure
    print("PASS exact 7 x 8 coordinates, TIME-silent weight sums", checks)
    V, signs = route_map()
    assert V[:5, :5].det() == 32
    assert s.ones(1, 6)*V == s.zeros(1, 6)
    assert V.rank() == (B*V).rank() == 5 and V*signs == s.zeros(6, 1)
    assert list(signs) == [1, -1, -1, 1, 1, -1]
    assert B*V[:, 1] == s.eye(7)[:, 0]
    assert B*V[:, 0] == s.Matrix([1, -6, 3, 2, 2, 6]).row_insert(1, s.zeros(1, 1))/4
    print("PASS six routes span the closed child space, kernel", list(signs))
    print("PASS 1456 gives pure pi, 1236 gives a mixed constant")
    with mp.workdps(85):
        r = mp.sqrt(2)
        values = [mp.pi, mp.log(2), mp.log(3), mp.log(5), mp.atan(mp.mpf(1)/2),
                  r * mp.log(1+r), r * mp.atan(1/r)]
        for j in range(8):
            direct = mp.fsum(mp.mpf(16)**(-k)/(8*k+j+1) for k in range(80))
            transformed = mp.fsum(values[i]*int(8*M[i, j])/8 for i in range(7))
            assert all((8*z).is_Integer for z in M[:, j])
            assert abs(direct-transformed) < mp.mpf("1e-80")
    print("PASS all eight slot sums independently within 1e-80")


if __name__ == "__main__":
    check()
