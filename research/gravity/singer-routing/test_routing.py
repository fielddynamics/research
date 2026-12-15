"""Independent algebraic checks for the routing note. No numerical tolerances."""
import unittest
from math import prod
from itertools import product
from sympy import Matrix, eye, ones, zeros
from routing import (V, P, E1, E2, E3, MUL, scale, square, dot, act, point, route,
                     flags, swap, advance, passes_flag, perm, cycles, walk, middle,
                     census, LINE, MASK, scans, hidden)


def power(p, n, v):
    for _ in range(n):
        v = p[v]
    return v


def line_sizes(pts):
    return sorted(sum(dot(x, v) == 0 for v in pts) for x in P)


def walsh(v, x):
    # 8 times the normalized real character in the field trace convention.
    return 1 if dot(v, x) in (0, 1) else -1


class Walsh(unittest.TestCase):
    def test_scalar_partition(self):
        self.assertEqual(len(P), 21)
        self.assertEqual({scale(k, v) for k in (1, 2, 3) for v in P}, set(V[1:]))

    def test_contrasts(self):
        U = Matrix([[sum(walsh(scale(k, v), x) for k in (1, 2, 3))
                     for x in V] for v in P])
        self.assertEqual(U, Matrix([[4*int(dot(v, x) == 0)-1 for x in V] for v in P]))
        self.assertEqual(U*U.T, 192*eye(21))

    def test_walsh_pullback(self):
        for k, rev in product((2, 3), (False, True)):
            A = route(k)
            AT = tuple(zip(*A))
            for x in V:
                y = act(AT, x)
                if rev:
                    y = square(y)
                for v in V:
                    self.assertEqual(walsh(act(A, v, rev), x), walsh(v, y))

    def test_swap_fixed_points(self):
        self.assertEqual({v for v in P if point((v[0], v[2], v[1])) == v},
                         {v for v in P if v[1] == v[2]})
        self.assertEqual(sum(v[1] == v[2] for v in P), 5)

    def test_turn_orientation(self):
        for rev, v in product((False, True), V):
            self.assertEqual(act(route(2), scale(2, v), rev),
                             scale(3 if rev else 2, act(route(2), v, rev)))

    def test_coordinate_frobenius(self):
        orb, = cycles(perm(route(2)))
        self.assertEqual([i for i, v in enumerate(orb) if square(v) == v],
                         [0, 1, 2, 7, 14, 15, 20])
        for v in V:
            self.assertEqual(square(act(route(2), square(v))), act(route(3), v))


class Selection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = tuple(census())

    def test_independent_flag_enumeration(self):
        # Start with arbitrary nonzero rows. Enforce the two zero sets directly.
        thirds = [w for w in V[1:] if point(w) == w and
                  all((dot(w, v) == 0) == (v[1] == v[2]) for v in V)]
        found = {(u, v, w) for w in thirds for v in V[1:]
                 if all((dot(v, x) == dot(w, x) == 0) == (x[0] == x[1] == x[2]) for x in V)
                 for u in V[1:] if dot(u, (1, 1, 1))}
        self.assertEqual(found, set(flags()))
        self.assertEqual(len(found), 576)

    def test_flag_and_invertibility(self):
        for A in flags():
            self.assertTrue(passes_flag(A))
            self.assertEqual(len({act(A, v) for v in V}), 64)

    def test_combined_counts(self):
        for rev, expected in [(False, [(576,240,144),(144,60,36),(12,5,4),(3,2,2)]),
                              (True, [(576,216,0),(144,54,0),(12,9,0),(3,2,0)])]:
            for (want_s, want_e), target in zip(product((0,1), repeat=2), expected):
                ls = [lengths for r,A,s,e,lengths in self.data if r == rev
                      and s >= want_s and e >= want_e]
                self.assertEqual((len(ls),sum(1 not in z for z in ls),ls.count((21,))),target)

    def test_swap_family(self):
        self.assertEqual({A for A in flags() if swap(A)},
                         {route(k,t) for k in (1,2,3) for t in range(4)})

    def test_minimal_connections(self):
        for A in flags():
            if swap(A):
                count = sum(x != 0 for row in A for x in row)
                self.assertEqual(count, 5 if advance(A) else 7)

    def test_selected_routes(self):
        self.assertEqual({A for r,A,s,e,ls in self.data if not r and s and e and 1 not in ls},
                         {route(2),route(3)})

    def test_trivial_twist(self):
        self.assertEqual([x for x,y in perm(route(1)).items() if x == y], [(1,0,1)])

    def test_without_advance(self):
        self.assertEqual(sorted(map(len,cycles(perm(route(1,1))))), [7]*3)
        self.assertEqual(middle(cycles(perm(route(2,2)))[0]), (1,6,8,18))

    def test_without_swap(self):
        A = ((0,0,2),(2,0,2),(0,1,1))
        self.assertTrue(passes_flag(A) and advance(A) and not swap(A))
        orb, = cycles(perm(A))
        self.assertEqual(middle(orb), (1,6,8,18))


class Return(unittest.TestCase):
    def test_powers_and_order(self):
        for k in (2,3):
            p = {v: act(route(k), v) for v in V[1:]}
            self.assertEqual(list(map(len,cycles(p))), [63])
            for v in V[1:]:
                self.assertEqual(power(p,21,v),scale(k,v))
                for j in (3,7):
                    self.assertNotEqual(point(power(p,j,v)),point(v))

    def test_middle_positions(self):
        for k in (2,3):
            orb, = cycles(perm(route(k)))
            self.assertEqual(middle(orb), (1,4,14,16))

    def test_weighted_return(self):
        for k in (2,3):
            p = perm(route(k))
            for block in (None, E3):
                gains = {v: (0 if v == block else i+2) for i,v in enumerate(P)}
                for v in P:
                    self.assertEqual(walk(p,v,21,gains), (v,prod(gains.values())))

    def test_reversed_return(self):
        for k in (2,3):
            p = perm(route(k),True)
            a,b = cycles(p)
            self.assertEqual((len(a),len(b)), (14,7))
            gains = {v:i+2 for i,v in enumerate(P)}
            for v in b:
                self.assertEqual(walk(p,v,21,gains), (v,prod(gains[w] for w in b)**3))
            for i,v in enumerate(a):
                target = prod(gains[w] for w in a)*prod(gains[w] for w in (a+a)[i:i+7])
                self.assertEqual(walk(p,v,21,gains), (a[(i+7)%14],target))

    def test_fourth_step(self):
        for k in (2,3):
            for rev in (False, True):
                p = perm(route(k),rev)
                self.assertEqual(power(p,3,E1), (k,1,1))
                self.assertEqual(power(p,4,E1), (1 if rev else MUL[k][k],1,0))

    def test_short_plane(self):
        for k in (2,3):
            p = perm(route(k),True)
            plane = {v for v in P if power(p,7,v) == v}
            self.assertEqual(len(plane),7)
            self.assertEqual(line_sizes(plane),[1]*14+[3]*7)
            self.assertNotEqual(plane, {v for v in P if square(v) == v})
            self.assertEqual(plane & MASK, {(MUL[k][k],1,0)})


class Detector(unittest.TestCase):
    def test_standard_scan(self):
        for k in (2,3):
            self.assertEqual(abs(Matrix(scans(perm(route(k)))).det()),76832)

    def test_period_and_support(self):
        for k in (2,3):
            p = perm(route(k),True)
            a,b = cycles(p)
            self.assertEqual(middle(a),(1,4,6))
            self.assertEqual(len(MASK.intersection(b)),1)
            rows = scans(p, count=28)
            self.assertEqual(rows[:14],rows[14:])
            self.assertEqual(Matrix(rows).rank(),14)

    def test_fano_recovery(self):
        D = (1,4,6)
        H = Matrix(7,7,lambda i,j:int((j-i)%7 in D))
        self.assertNotEqual(H*H.T, 2*eye(7)+ones(7))
        F = ones(7)-eye(7)-H
        self.assertEqual(F*F.T, 2*eye(7)+ones(7))
        self.assertEqual(abs((eye(7)+H).det()),32)
        signed = Matrix(7,7,lambda i,j:sum((-1)**((i+d)//7) for d in D if (i+d)%7==j))
        self.assertEqual(abs(signed.det()),29)

    def test_full_kernel(self):
        for k in (2,3):
            p = perm(route(k),True)
            U = Matrix([hidden(p,u) for u in eye(7).tolist()]).T
            self.assertEqual(U.rank(),7)
            self.assertEqual(Matrix(scans(p))*U,zeros(21,7))

    def test_positive_ambiguity(self):
        for k in (2,3):
            p = perm(route(k),True)
            h = Matrix(hidden(p,[1,-1,0,0,0,0,0]))
            x,y = 2*ones(21,1)+h, 2*ones(21,1)-h
            self.assertNotEqual(x,y)
            self.assertTrue(min(x)>0 and min(y)>0)
            self.assertEqual(prod(x),prod(y))
            self.assertEqual(sum(x),sum(y))
            self.assertEqual(Matrix(scans(p))*x,8*ones(21,1))
            self.assertEqual(Matrix(scans(p))*y,8*ones(21,1))

    def test_unique_same_line_repair(self):
        for k in (2,3):
            p = perm(route(k),True)
            for omit in LINE:
                A = Matrix(scans(p,count=14)+scans(p,LINE-{omit},7))
                special = omit == (MUL[k][k],1,0)
                self.assertEqual(abs(A.det()),928 if special else 0)
                self.assertEqual(A.rank(),21 if special else 14 if omit == E1 else 20)

    def test_reconstruct_from_sums(self):
        for k in (2,3):
            p = perm(route(k),True)
            a,b = cycles(p)
            h = next(i for i,v in enumerate(b) if v in MASK)
            b = b[h:] + b[:h]
            # Apply reconstruction to every basis input simultaneously.
            y = Matrix(scans(p,count=14))
            z = Matrix(scans(p,LINE-{b[0]},7))
            D = (1,4,6)
            F = Matrix(7,7,lambda i,j:int((j-i)%7 in (2,3,5)))
            K = ones(7)-F
            J = Matrix(7,7,lambda i,j:sum((-1)**((i+d)//7) for d in D if (i+d)%7==j))
            diff = J.inv()*(y[:7,:]-y[7:,:])
            # At the wrap, x[i+7] = x[i]-diff[i].
            wraps = Matrix(7,7,lambda i,j:int(j+7-i in D))
            start = K.inv()*(z+wraps*diff)
            other = start-diff
            short = y[:7,:]-z+start
            self.assertEqual(Matrix.vstack(start,other,short),
                             eye(21).extract([P.index(v) for v in a+b],range(21)))
