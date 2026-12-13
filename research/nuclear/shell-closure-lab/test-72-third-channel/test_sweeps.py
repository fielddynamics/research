"""Test 72. Probe spaces under grade filters and partial Walsh sweeps."""
from itertools import permutations
from pathlib import Path
import sys
import unittest

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "test-49-reset-symmetry"))
from verify_symmetry import h, budget, loads, save

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

F = sp.Rational
I, R, J, T = h.I, h.R, h.J, h.T
K = h.P*T-h.common
M = F(4,3)*(K-K*h.W*K*h.W*K)
B = T*(I-J)/2
records = list(loads())
Z = sp.Matrix.hstack(*(y for p,j,y in records if j!=4))
O = sp.Matrix.hstack(*(y for p,j,y in records if j==4))
E = [sp.Matrix([[int(x[:k]==y[:k]) for y in h.words] for x in h.words])/4**(3-k)
     for k in range(4)]
grades = [(r-l)*T for l,r in zip(E,E[1:])]
D1,D2,D3 = grades
G = 2*M*D2*M
V = (D3-D2)*G*(D3-D2)


def sweep(i):
    def entry(x,y):
        if x[:i]+x[i+1:] != y[:i]+y[i+1:]:
            return 0
        return -1 if x[i] and y[i] and x[i]!=y[i] else 1
    return sp.Matrix([[entry(x,y) for y in h.words] for x in h.words])/2


S = [sweep(i) for i in range(3)]


def span(*matrices):
    return sp.Matrix.hstack(*sp.Matrix.hstack(*matrices).columnspace())


def projector(cols):
    return cols*(cols.T*cols).inv()*cols.T


def close(ops):
    cols = span(M)
    while True:
        nxt = span(cols,*(A*cols for A in ops))
        if cols.cols == nxt.cols:
            return projector(cols)
        cols = nxt


spaces = dict(original=M, grades=close(grades), sweeps=close(S),
              combined=close(grades+S), odd_sector=B)


def rows():
    unit,_ = budget()
    for family,L in spaces.items():
        for kind,A in [('raw',I),('stored',K)]:
            rank = (L*A*Z).rank()
            for p,j,y in records:
                d = y.dot(K*y)
                x = A*y
                power = x.dot(L*x)
                yield dict(family=family, preparation=kind, dimension=int(L.trace()),
                           carbon_rank=rank, parent=p, omitted=j, power=str(power),
                           fraction=str(power/d), keV=float(unit*power/d))


class Sweeps(unittest.TestCase):
    def test_01_every_sweep_order(self):
        for i,j,k in permutations(range(3)):
            self.assertEqual(S[i]*S[j]*S[k], h.W)
        for A in S:
            self.assertEqual(A*A,I)

    def test_02_sector_symmetries(self):
        for A in S+grades+[K,M]:
            self.assertEqual(A*R,R*A)
            self.assertEqual(A*J,J*A)

    def test_03_partner_is_new_and_outside_K(self):
        self.assertEqual((G.trace(),V.trace()),(1,1))
        self.assertEqual(K*V,sp.zeros(64))
        self.assertEqual(M*V,sp.zeros(64))
        self.assertEqual(spaces['grades'],M+V)

    def test_04_minimal_closed_dimensions(self):
        self.assertEqual([A.trace() for A in spaces.values()],[2,3,5,6,7])
        for A in spaces.values():
            self.assertEqual(A,A*A)
            self.assertEqual(B*A,A)
            self.assertEqual(A.T,A)

    def test_05_only_one_scalar_survives_on_quartets(self):
        for A in spaces.values():
            for prep in (I,K):
                self.assertEqual((A*prep*Z).rank(),1)
                self.assertEqual(A*prep*O,sp.zeros(64,4))

    def test_06_partner_reflects_existing_signal(self):
        self.assertEqual(D3*Z,sp.zeros(64,16))
        self.assertEqual(Z.T*V*Z, Z.T*M*Z)
        self.assertEqual(Z.T*B*Z, 2*Z.T*M*Z)
        self.assertEqual((M-G)*Z,sp.zeros(64,16))

    def test_07_one_more_arbitrary_row_is_insufficient(self):
        # The four loads omitting digit zero are disjoint and invisible to M.
        Y = Z[:,[0,4,8,12]]
        self.assertEqual(Y.T*Y,12*sp.eye(4))
        self.assertEqual(M*Y,sp.zeros(64,4))
        self.assertEqual(12/(Y.T*K*Y).trace(),F(15,28))
        self.assertLess(F(15,28),budget()[1])

    def test_08_equilateral_plane_is_removed(self):
        U = O[:,1:]
        L = U*(sp.eye(3)-sp.ones(3)/3)
        self.assertEqual(L.T*L,16*(sp.eye(3)-sp.ones(3)/3))
        self.assertEqual(T*L,sp.zeros(64,3))
        self.assertEqual(K*L,sp.zeros(64,3))
        self.assertEqual(R*L,L[:,[2,0,1]])

    def test_09_parent_hadamard_recovers_triangle_after_centering(self):
        P = sp.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
        self.assertEqual(P*P.T,4*sp.eye(4)-sp.ones(4))
        sides = (sp.eye(3)-sp.ones(3)/3)*P[1:,:]
        self.assertEqual(sides*P[0,:].T,sp.zeros(3,1))
        self.assertEqual(sides*sides.T,4*(sp.eye(3)-sp.ones(3)/3))

    def test_10_grade_support(self):
        self.assertEqual([int(D.trace()) for D in grades],[1,4,16])
        self.assertEqual([(D*Z).rank() for D in [E[0]]+grades],[1,1,4,0])
        self.assertEqual([(D*K*Z).rank() for D in [E[0]]+grades],[1,1,4,2])


if __name__=='__main__':
    if not unittest.main(exit=False).result.wasSuccessful():
        sys.exit(1)
    save(HERE/'responses.csv',list(rows()))
