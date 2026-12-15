"""Exact rank witnesses and independent numerical checks of the 45-coordinate model."""
from itertools import product
from unittest import TestCase

import numpy as np
import sympy as sp
from scipy.linalg import expm

import memory as w

SIGNS = tuple(product((1, -1), repeat=3))
CASES = tuple(product(range(1, 18, 2), SIGNS))


class Algebra(TestCase):
    def test_splitting(self):
        S, J = w.generators()
        self.assertEqual(S**2, sp.eye(4))
        self.assertEqual(J**2, sp.eye(4))
        self.assertEqual(S*J, J*S)
        self.assertEqual(9*(w.c.path(sp.Rational(2, 9))-sp.eye(4)), J+sp.sqrt(82)*S)

    def test_single_leg(self):
        S, J = w.generators()
        self.assertEqual(sp.sqrt(82)*S[:, 0], sp.Matrix([0, 9, 0, -1]))
        self.assertTrue(np.array_equal(w.rot(w.mod(J), pow(w.ZETA, 9, w.P)),
                                       (-np.eye(4, dtype=int)) % w.P))

    def test_alternating_echo(self):
        R = sp.diag(-1, 1, -1, 1)
        K = w.c.path(sp.Rational(2, 9))
        self.assertEqual(R*K*R, 2*sp.eye(4)-K)
        self.assertEqual(-sp.diag(-1, -1, 1, -1)*R, sp.diag(-1, 1, 1, 1))

    def test_residue_field(self):
        self.assertTrue(sp.isprime(w.P))
        self.assertEqual(w.SQ**2 % w.P, 82)
        self.assertEqual(sp.n_order(w.ZETA, w.P), 18)
        self.assertEqual((w.ZETA**6-w.ZETA**3+1) % w.P, 0)

    def test_comparisons(self):
        C, B, D = w.c.reduced()
        self.assertEqual(C**21, sp.eye(21))
        for Q in (B, D):
            self.assertEqual(Q.rank(), 4)
            self.assertEqual(Q**2, Q)
            self.assertEqual(Q.T, Q)
            self.assertEqual(Q*sp.ones(21, 1), sp.zeros(21, 1))

    def test_never_stored(self):
        self.assertEqual([d for _, d, _ in w.c.survivor_certificate()], [14, 8, 3, 1, 1])

    def test_modular_factorization(self):
        for m, s in CASES:
            G = w.exact_gate(m, s)
            # Powers of G on the input port span at most two dimensions
            # in the one-leg case. Verify separately from the full circuit.
            columns = [np.eye(4, dtype=int)[:, 0]]
            for _ in range(3):
                columns.append(G @ columns[-1] % w.P)
            self.assertEqual(w.rank(np.column_stack(columns)) == 2, w.one_leg(m, s))

    def test_all_endpoint_bounds(self):
        for m, s in CASES:
            hist = w.certificate(m, s)[0]
            expected = [14]+[13]*20 if w.one_leg(m, s) else [14, 8, 3]+[1]*18
            self.assertEqual(hist, expected, (m, s))

    def test_exact_amplitude(self):
        for m, s in CASES:
            self.assertEqual(w.certificate(m, s)[1], 1, (m, s))

    def test_bank_ranks(self):
        for m, s in CASES:
            r = 4 if w.one_leg(m, s) else 12
            self.assertEqual(w.certificate(m, s)[3:5], (r, r), (m, s))

    def test_origin_subspace(self):
        E = w.origin()
        self.assertEqual(w.rank(E), 17)
        self.assertEqual(np.trace(2*E-w.I), 13)
        for m, s in CASES:
            expect = (4, 4, 8) if w.one_leg(m, s) else (12, 12, 17)
            self.assertEqual(w.certificate(m, s)[5:], expect, (m, s))

    def test_slot_symmetry(self):
        T = w.swap_frame()
        self.assertTrue(np.array_equal(T @ T, w.I))
        self.assertEqual(w.rank(T+w.I), 13)
        for m, s in CASES:
            self.assertEqual(w.certificate(m, s)[2], 8 if w.one_leg(m, s) else 12)

    def test_residue_coverage(self):
        self.assertEqual(sum(w.one_leg(*case) for case in CASES), 20)
        self.assertEqual(w.certificate(9), w.certificate(333))

    def test_invalid_inputs(self):
        for m in (0, -1, 4):
            with self.assertRaises(ValueError):
                w.exact_gate(m)
        with self.assertRaises(ValueError):
            w.phases((1, 0, 1))


class PhysicalCrossChecks(TestCase):
    def test_exponential(self):
        S, J = (np.array(A, float) for A in w.generators())
        for m in (1, 3, 9, 333):
            t = m*np.pi
            expected = -expm(-1j*t*np.sqrt(82)*S/9) @ expm(-1j*t*J/9)
            actual = expm(-1j*t*np.array(w.c.path(2/9), float))
            np.testing.assert_allclose(expected, actual, atol=2e-12)

    def test_unitarity(self):
        for s in SIGNS:
            V = w.circuit(3, s)
            np.testing.assert_allclose(V.conj().T @ V, np.eye(45), atol=2e-14)

    def test_reset_matches_initial_step(self):
        for m in (1, 9, 333):
            reference = w.c.measured_step(w.c.retained(m))
            for s in SIGNS:
                np.testing.assert_allclose(w.circuit(m, s)[:21, :21], reference, atol=1e-12)

    def test_uniform_fixed(self):
        u = np.r_[np.ones(21), np.zeros(24)]
        for s in SIGNS:
            np.testing.assert_allclose(w.circuit(1, s) @ u, u, atol=1e-14)

    def test_independent_endpoint(self):
        for m, s in CASES:
            full = np.linalg.matrix_power(w.circuit(m, s), 21)[:, :21]
            self.assertEqual(np.linalg.matrix_rank(full[21:], tol=1e-8),
                             8 if w.one_leg(m, s) else 20, (m, s))
            self.assertEqual(np.linalg.matrix_rank(full-np.eye(45, 21), tol=1e-8), 20)

    def test_control_cost(self):
        kept, flipped = (w.outcomes(333, s) for s in (1, -1))
        *_, total, wrong, error = w.c.cycle_result(333)
        self.assertLess(kept[1], total-wrong)
        self.assertGreater(flipped[1], total-wrong)
        self.assertGreater(flipped[4], error)
        for result in (kept, flipped):
            self.assertAlmostEqual(sum(result[1:4]), 1)


class Curvature(TestCase):
    def test_ideal_cycle(self):
        import response_memory as r
        V = np.eye(45)
        V[:21, :21] = w.physical_basis()[0]
        np.testing.assert_allclose(r.excess(V), [0, 0], atol=1e-25)
        for k, expected in [(1, [17, -17]), (2, [13, -21])]:
            np.testing.assert_allclose(r.derivatives(V, k), expected, atol=1e-10)

    def test_centered_norm_formula(self):
        import response_memory as r
        for m, s in CASES:
            V = w.circuit(m, s)
            a, b = r.excess(V)
            self.assertGreater(a+b/2, 0)
            for k, base in [(1, -17), (2, -21)]:
                for size, error in [(21, a+b/2), (45, a+b)]:
                    slope, curvature = r.derivatives(V, k, size)
                    self.assertAlmostEqual(slope, 21-4*k)
                    self.assertAlmostEqual(curvature, base+k*k*error)

    def test_fourfold_excess(self):
        import response_memory as r
        for m in [1, 9, 333]:
            for s in (1, -1):
                V = w.circuit(m, s)
                self.assertAlmostEqual(4*(17+r.derivatives(V, 1)[1]),
                                       21+r.derivatives(V, 2)[1])
