"""Thirty tests for Study 21. Exact arithmetic except test 29's time evolution."""
from itertools import permutations
import unittest

import numpy as np
from scipy.linalg import expm
import sympy as s

import comparisons as m
from comparisons import (A, B, C, H, I, M, R, TA, U, V, CHI, WORDS, LAT, LOCAL,
                         DIRECT, CELL_A, WITNESS, joint, shell, rank, profile)


def squared(x):
    return x.dot(x)


def points(w):
    return [m.center(w) + V[:, d]/8 for d in range(4)]


def outputs_at_zero(link, u, t):
    return shell(u).row_join(t*link.T).col_join(link.row_join(H))


class Register(unittest.TestCase):
    def test_01_collective_drive_has_a_large_kernel(self):
        drives = [s.Matrix.hstack(*[V[:, w[a]] for w in WORDS])/8 for a in range(3)]
        for a, x in enumerate(drives):
            for b, y in enumerate(drives):
                self.assertEqual(8*x*y.T, (3 if a == b else -1)*s.eye(3))
        all_drives = s.Matrix.vstack(*drives)
        self.assertEqual((rank(drives[0]), rank(all_drives)), (3, 9))
        self.assertEqual(all_drives*CHI.row_join(m.previous.ETA), s.zeros(9, 2))

    def test_02_depth_grades_are_not_rotated_loads(self):
        j = s.ones(4)/4
        p1 = s.kronecker_product(s.eye(4), j, j)
        p2 = s.kronecker_product(s.eye(16), j)
        e = m.previous.E
        self.assertEqual(rank(p2*e), 12)
        self.assertEqual(e.T*(4*p2 + 16*p1)*e, m.previous.curvature(0, 1))
        self.assertEqual(p1*p2, p1)

    def test_03_geometric_turn_does_not_cycle_depth(self):
        e = m.previous.E
        turn = e.T*s.Matrix(m.previous.st18.R)*e
        self.assertEqual(profile(R, turn), [12, 12, 12])
        self.assertEqual(turn**3, I)
        self.assertNotEqual(turn, U)

    def test_04_only_one_face_has_a_two_dimensional_footprint(self):
        for w in WORDS:
            p = points(w)
            self.assertEqual([sum(V[:, d].dot(x) == -1 for x in p) for d in w],
                             [0, 0, 0, 3])
            footprint = sum([p[d] for d in w[:3]], s.zeros(3, 1))/3
            bary = [6*(V[:, d].dot(footprint)+1) for d in w]
            self.assertEqual(bary, [13, 7, 4, 0])

    def test_05_nearest_physical_aperture_vertex(self):
        for w in WORDS:
            p = points(w)
            c = sum([p[d] for d in w[:3]], s.zeros(3, 1))/3
            face = [v for v in WORDS if v[3] == w[3]]
            costs = {v: squared(c-m.point(v)) for v in face}
            self.assertEqual([v for v in face if costs[v] == min(costs.values())], [w])
            self.assertEqual(3*m.point(w), 2*V[:, w[0]] + V[:, w[1]])

    def test_06_buried_pairs_and_coincident_vertices(self):
        ids = {tuple(m.point(w)) for w in WORDS}
        self.assertEqual(len(ids), 12)
        for i, j, k, ell in WORDS:
            w, v = (i, j, k, ell), (i, j, ell, k)
            self.assertEqual(m.point(w), m.point(v))
            self.assertEqual(set(map(tuple, points(w))) & set(map(tuple, points(v))),
                             {tuple(points(w)[ell])})
            self.assertNotEqual(points(w)[ell], m.point(w))
        self.assertEqual(C, m.previous.CONTACT)


class Comparisons(unittest.TestCase):
    def test_07_pair_reflections_from_aperture_labels(self):
        a, b = m.pooled(0, 3), m.pooled(2, 3)
        self.assertEqual((a.T*a-I, b.T*b-I, R.T*R-I), (A, B, C))
        self.assertEqual((B*C, U**3), (C*B, I))
        self.assertEqual(U, m.permutation([2, 0, 1, 3]))

    def test_08_recover_the_three_study20_loads(self):
        self.assertEqual(DIRECT, m.previous.L*m.previous.E)
        for n, pair in enumerate([(0, 1), (2, 0), (1, 2)]):
            self.assertEqual(DIRECT*U**n, m.previous.loader(*pair))
        self.assertEqual(profile(R, U), [12, 4, 1])

    def test_09_equal_sharing_between_the_two_incident_tiles(self):
        self.assertEqual(LOCAL, LAT*(m.pooled(0, 3) + m.pooled(0, 2)))
        self.assertEqual(M.eigenvals(), {2: 4, -1: 8})
        self.assertEqual(profile(LOCAL, U), [12, 4, 1])
        self.assertEqual(profile(m.pooled(0, 3), shell(), 4), [12, 4, 4, 4])

    def test_10_all_four_label_permutations(self):
        for p in permutations(range(4)):
            relabel = m.previous.relabel(p)
            tile = s.Matrix(m.previous.st19.permutation(p))
            self.assertEqual(R*relabel, tile*R)
            self.assertEqual(M*tile, tile*M)
            self.assertEqual(shell()*relabel, relabel*shell())

    def test_11_from_static_susceptibility_to_pair_hopping(self):
        k, g, x, y, q = s.symbols('k g x y q', real=True)
        density = k*q*q - 2*g*q*(x+y)
        self.assertEqual(s.expand(density.subs(q, s.solve(s.diff(density, q), q)[0])
                                  + g**2*(x+y)**2/k), 0)
        a, b = m.pooled(0, 3), m.pooled(2, 3)
        self.assertEqual(-3*a.T*a-2*b.T*b, shell(3, 2))

    def test_12_constant_generator_and_no_clock(self):
        for u, d in [(1, 1), (2, 3), (1, -1), (-4, 7)]:
            self.assertEqual(profile(LOCAL, shell(u, d)), [12, 4, 1])
        self.assertEqual(A*C*A, m.swap(1, 3))
        self.assertEqual(B*A*C*A*B, m.swap(0, 3))
        self.assertEqual(profile(R, shell(0, 1)), [12, 12, 12])
        self.assertEqual(profile(R, shell(1, 0)), [12, 4, 4])

    def test_13_imperfect_pair_reflections(self):
        for x, y in [(s.I, -s.I), (-1, s.I), ((3+4*s.I)/5, (5-12*s.I)/13)]:
            step = m.phase(B, y)*m.phase(A, x)
            self.assertEqual((step.H*step).applyfunc(s.simplify), I)
            self.assertEqual(profile(R, step), [12, 4, 1])
            self.assertEqual((step*CHI-x*y*CHI).applyfunc(s.simplify), s.zeros(24, 1))

    def test_14_against_averaging_the_two_turns(self):
        self.assertEqual(profile(R, U+U.T), [12, 6, 6])
        self.assertEqual(profile(R, U.T), [12, 4, 1])

    def test_15_signed_pattern_follows_after_selection(self):
        unique = R.col_join(R*shell()).col_join(R*shell()**2).nullspace()
        self.assertEqual(len(unique), 1)
        b = unique[0]/unique[0][0]
        self.assertEqual(b, CHI)
        self.assertEqual(m.previous.LEAK*b, s.zeros(40, 1))
        self.assertEqual(DIRECT*b, s.zeros(36, 1))
        self.assertEqual(m.previous.E*b, -m.previous.volume(V)/4)


class StaticAction(unittest.TestCase):
    def test_16_joint_hermitian_generator(self):
        u, g = s.symbols('u g', real=True)
        for z in [LOCAL, DIRECT]:
            h = joint(u, g, z)
            self.assertEqual((h.H, h[24:, 24:]), (h, H))
            self.assertEqual(h*WITNESS, s.zeros(60, 1))

    def test_17_the_static_zero_is_a_saddle(self):
        h = joint()
        b = s.ones(24, 1).col_join(s.zeros(36, 1))
        self.assertLess(b.dot(h*b), 0)
        i, j = next((i, j) for i in range(36) for j in range(i) if H[i, j] == -1)
        c = s.eye(36)[:, i] - s.eye(36)[:, j]
        self.assertGreater(c.dot(H*c), 0)

    def test_18_degree_bounds_and_scaling(self):
        self.assertEqual(rank(I+A), 12)
        for z in [LOCAL, DIRECT]:
            self.assertEqual(rank(z), 12)
            q = s.diag(s.eye(24), -3*s.eye(36))
            self.assertEqual(joint(2, -3, z)*q, q*outputs_at_zero(z, 2, 9))
            self.assertEqual(m.determinant_at(-2, 17, z), m.formula(-2, 17, z == LOCAL))

    def test_19_local_polynomial_identity(self):
        self.assertEqual(m.certify(True), 169)

    def test_20_direct_polynomial_identity(self):
        self.assertEqual(m.certify(False), 169)

    def test_21_the_resonance_is_real(self):
        u = s.Symbol('u')
        for local, z, a in [(True, LOCAL, 8), (False, DIRECT, 2)]:
            h = outputs_at_zero(z, u, 3*(u+1)/a)
            self.assertEqual((h*m.resonance(local)).applyfunc(s.expand), s.zeros(60, 1))
            self.assertEqual(rank(h.subs(u, 2)), 58)
            self.assertNotEqual(z*m.resonance(local)[:24, :], s.zeros(36, 1))

    def test_22_why_the_diagonal_energy_matters(self):
        h = joint()
        self.assertEqual(rank(h), 59)
        self.assertEqual(h*WITNESS, s.zeros(60, 1))
        self.assertEqual((h+2*s.diag(I, s.zeros(36)))*WITNESS, 2*WITNESS)
        self.assertEqual(rank(joint(g=0)), 51)


class Dynamics(unittest.TestCase):
    def test_23_separating_cell_and_boundary_states(self):
        n = s.Matrix.hstack(*TA.col_join(TA*H).nullspace())
        self.assertEqual(n.cols, 4)
        self.assertEqual(abs((TA*H**2*n).row_join(TA*H*LAT).det()), 256)

    def test_24_joint_observability_for_full_teta(self):
        for z in [DIRECT, LOCAL]:
            for u, g in [(1, 1), (2, -3)]:
                self.assertEqual(profile(CELL_A, joint(u, g, z), 5), [44, 28, 12, 4, 1])
        self.assertEqual(profile(CELL_A, outputs_at_zero(LOCAL, 1, s.Rational(3, 4)), 5),
                         [44, 28, 12, 4, 1])

    def test_25_filtered_ports_are_insufficient(self):
        for z in [DIRECT, LOCAL]:
            h = joint(link=z)
            self.assertEqual(profile(m.PORT, h, 6), [52, 44, 36, 30, 24, 24])
            self.assertEqual(profile(m.PORT[:4, :], h, 11)[-2:], [24, 24])

    def test_26_initial_curvature_and_zero_tests(self):
        seq = [m.previous.PA*H*DIRECT*U**n for n in range(3)]
        k = sum((x.T*x for x in seq), s.zeros(24))
        self.assertEqual(k, m.previous.total(m.previous.curvature(*p) for p in m.previous.SLOTS))
        self.assertEqual((rank(k), k*CHI), (23, s.zeros(24, 1)))
        self.assertEqual([squared(x*m.previous.ETA) for x in seq], [0, 0, 24])

    def test_27_passive_norm_balance_and_unforced_amplitude(self):
        j = -s.I*joint()-CELL_A.T*CELL_A
        self.assertEqual(j+j.H, -2*CELL_A.T*CELL_A)
        self.assertEqual(j*WITNESS, s.zeros(60, 1))
        self.assertEqual(j.H*WITNESS, s.zeros(60, 1))

    def test_28_lateral_sources_cannot_create_the_mode(self):
        for x in (m.pooled(0, 3), m.pooled(2, 3), LOCAL, DIRECT):
            self.assertEqual(x*CHI, s.zeros(x.rows, 1))
        self.assertEqual(WITNESS.T*s.eye(60)[:, 24:], s.zeros(1, 36))
        self.assertEqual(squared(WITNESS), 24)

    def test_29_finite_time_passive_evolution(self):
        j = np.asarray(-s.I*joint()-CELL_A.T*CELL_A, complex)
        chi = np.asarray(WITNESS, float).ravel()/np.sqrt(24)
        initial = np.eye(60)[0]
        states = [expm(t*j)@initial for t in [0, 1, 10, 100]]
        self.assertTrue(np.all(np.diff([np.linalg.norm(x) for x in states]) < 0))
        np.testing.assert_allclose(np.array(states)@chi, chi[0], atol=1e-12, rtol=0)

    def test_30_single_scalar_continuity_excludes_the_sign(self):
        self.assertEqual(C*CHI, -CHI)
        self.assertEqual(rank(I-C), 12)
        self.assertEqual(rank((I-C).col_join(R)), 24)
        self.assertEqual(rank((I+C).col_join(I+A).col_join(I+B)), 23)


if __name__ == '__main__':
    unittest.main()
