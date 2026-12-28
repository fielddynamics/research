"""Thirty exact checks for Study 20. Run from this directory with unittest."""
from collections import Counter
from itertools import permutations, product
import csv
import unittest

import sympy as s

import selection as m
from selection import (D, INNER, WORDS, OUTER, V, CHI, ETA, E, LEAK, L, H,
                       W8, A, ALT, I, CONTACT, PARITY, SLOTS, PA)


def rank(a):
    return a.to_DM().rank()


def norm(a):
    return a.dot(a)


class Register(unittest.TestCase):
    def test_01_pascal_products_and_shells(self):
        actual = Counter(m.pascal(w) for w in WORDS)
        self.assertEqual(actual, {(1,147):4, (7,99):12, (21,67):12,
                                  (35,51):12, (105,35):24})
        self.assertEqual({w for w in WORDS if m.pascal(w)[0] == 105}, set(INNER))

    def test_02_every_study16_sector(self):
        with (m.HERE.parent/'hexagram-controls'/'hexagrams.csv').open() as f:
            records = list(csv.DictReader(f))
        self.assertEqual({r['paired_digits'] for r in records},
                         {''.join(map(str,w)) for w in WORDS})
        for row in records:
            w = tuple(map(int,row['paired_digits']))
            expected = {1:'2M', -1:'M', 0:'shared' if any(w) else 'zero'}
            self.assertEqual(row['sector'], expected[m.word_sign(w)])

    def test_03_independent_walsh_convention(self):
        self.assertEqual(s.kronecker_product(m.F, m.F, m.F), W8)
        self.assertEqual(W8*W8, 64*s.eye(64))

    def test_04_full_leakage_gram(self):
        self.assertEqual(4*LEAK.T*LEAK, 3*(I-A))
        self.assertEqual(rank(LEAK), 20)

    def test_05_contact_is_complete_graph_on_missing_symbols(self):
        direct = L*E*ALT
        self.assertEqual(direct.T*direct, 2*(4*s.eye(4)-s.ones(4)))
        self.assertEqual(rank(LEAK.col_join(L*E)), 23)
        self.assertEqual(LEAK*CHI, s.zeros(40,1))
        self.assertEqual(L*E*CHI, s.zeros(36,1))


class Frame(unittest.TestCase):
    def test_06_volume_changes_root(self):
        self.assertEqual(m.volume(V), 4*E*CHI)
        self.assertEqual(m.volume(-V), -4*E*CHI)
        self.assertEqual(V.T*V, 4*s.eye(4)-s.ones(4))

    def test_07_general_frame_closure_control(self):
        g = s.Matrix([[2,1,0],[0,1,2],[1,0,3]])
        x = g*V
        self.assertEqual(m.volume(x), g.det()*m.volume())
        self.assertEqual(L*m.volume(x), s.zeros(36,1))
        x[0,0] += 1
        self.assertNotEqual(norm(L*m.volume(x)), 0)
        self.assertEqual(LEAK*E.T*m.volume(x), s.zeros(40,1))

    def test_08_trilinear_intersection_before_any_projection(self):
        t = m.trilinear_map()
        repeated = t.extract([WORDS.index(w) for w in OUTER], range(27))
        self.assertEqual((rank(t),rank(repeated)), (27,26))
        self.assertEqual(rank(t.row_join(E)), 50)
        self.assertEqual(rank(t.row_join(E*CHI)), 27)

    def test_09_proper_rotations_and_sign_projector(self):
        projected = s.zeros(24)
        for p in permutations(D):
            g = m.eps(p)*V[:,p]*V.T/4
            self.assertEqual(g.det(), 1)
            self.assertEqual(g.T*g, s.eye(3))
            self.assertEqual(g*V, m.eps(p)*V[:,p])
            projected += m.eps(p)*m.relabel(p)
        self.assertEqual(projected, CHI*CHI.T)

    def test_10_oriented_density_mixed_derivative(self):
        t,u,v = s.symbols('t u v')
        base = s.Matrix([[2,1,0],[1,2,0],[0,1,3]])
        for w in WORDS:
            z = base + V[:,list(w)]*s.diag(t,u,v)
            tetrad = s.diag(2,z)
            self.assertEqual(s.diff(tetrad.det(), t,u,v), 8*m.word_sign(w))


class Variation(unittest.TestCase):
    def test_11_two_potential_vacuum_fluxes(self):
        # Proof 9 at a0=1 and z>0. Vary the two gradients independently.
        p, q, y, x = s.symbols('p q y x', positive=True)
        # y=p-q>0. Use the closed expression of Proof 9 in y, then
        # differentiate the two-potential density before taking p=1, q=1/2.
        M = s.sqrt(y)*(y+2)*s.sqrt(y+4)/2 - y**2/2 - 4*s.asinh(s.sqrt(y)/2)
        derivative = s.simplify(s.diff(M,y)/(2*y))
        self.assertEqual(s.simplify(derivative-(s.sqrt(1+4/y)-1)/2),0)
        self.assertEqual(s.simplify((1+2/x)**2-(1+4*(1+x)/x**2)),0)
        lag = (p*p-q*q-M.subs(y,p-q))/2
        point = {p:1, q:s.Rational(1,2)}
        fluxes = [s.simplify(s.diff(lag,z).subs(point)) for z in (p,q)]
        self.assertEqual(fluxes, [s.Rational(1,2),0])

    def test_12_settlement_stationarity_and_positive_hessian(self):
        p,q,density = m.bridge_energy()
        point = dict(zip([*p,*q],[1,0,0,s.Rational(1,2),0,0]))
        grad = lambda v: s.Matrix([s.diff(density,x).subs(point) for x in v])
        self.assertEqual(grad(q),s.zeros(3,1))
        self.assertEqual(grad(p),s.Matrix([s.Rational(1,2),0,0]))
        self.assertEqual(s.hessian(density,q).subs(point),s.diag(4,2,2))
        self.assertTrue(s.hessian(density,[*p,*q]).subs(point).is_positive_definite)

    def test_13_all_registered_responses_fail_both(self):
        t = m.bridge_basis()
        self.assertEqual(t.T*t,s.eye(3))
        self.assertEqual((L*E*t).T*(L*E*t),2*s.eye(3))
        self.assertEqual((LEAK*t).T*(LEAK*t),(9*s.eye(3)+s.ones(3))/16)
        self.assertEqual(t.T*CHI,s.zeros(3,1))

    def test_14_unrestricted_cubic_response_slot_sums(self):
        full = m.trilinear_map()*m.third_response()
        self.assertEqual(full.dot(E*CHI),0)
        for a,b in SLOTS:
            for i,j in product(D,repeat=2):
                self.assertEqual(sum(full[n] for n,w in enumerate(WORDS)
                                     if w[a]==i and w[b]==j),0)
        self.assertGreater(norm(full),norm(E.T*full))

    def test_15_truncation_breaks_closure(self):
        z = E.T*m.trilinear_map()*m.third_response()
        self.assertEqual(z, s.Matrix([-V[0,m.missing(w)]/4 for w in INNER]))
        self.assertEqual((norm(z),norm(L*E*z),norm(LEAK*z)),
                         (s.Rational(3,2),1,s.Rational(9,8)))


class Orientation(unittest.TestCase):
    def test_16_torsion_sign_tensor(self):
        tensor = s.Matrix(m.st18.M)*CHI
        omega = s.Matrix([m.word_sign((i,k,l))
                          for i,k,l in m.st18.BASIS])
        self.assertEqual(tensor,2*omega)
        self.assertEqual(norm(tensor)/2,24)

    def test_17_frame_parity_is_not_label_sign(self):
        self.assertEqual(PARITY**2,I)
        self.assertEqual([norm((I+e*PARITY)*CHI/2) for e in [1,-1]], [18,6])
        self.assertEqual(rank(ALT.row_join(PARITY*ALT)),8)

    def test_18_sharp_definite_parity_bound(self):
        star = s.Matrix([[0,1,1,1],[1,0,0,0],[1,0,0,0],[1,0,0,0]])
        self.assertEqual(ALT.T*PARITY*ALT,2*star)
        floor = (3-s.sqrt(3))/8
        for sign in [-1,1]:
            p = (I+sign*PARITY)/2
            vals = (p*LEAK.T*LEAK*p).eigenvals()
            self.assertEqual(vals[floor],1)
            self.assertTrue(all(x==0 or (x-floor).is_nonnegative for x in vals))

    def test_19_lorentz_axial_control(self):
        # Lowering the upper index of a pure Lorentz axial tensor changes its time sign.
        basis = s.Matrix([[(-1 if w[0]==0 else 1)*m.word_sign(w)*int(w[1]==j)
                           for j in D] for w in INNER])
        self.assertEqual(basis.T*basis,6*s.eye(4))
        self.assertEqual(m.spectrum((LEAK*basis).T*(LEAK*basis)),
                         {3:2,s.Rational(9,2):2})
        self.assertEqual(L*E*basis,s.zeros(36,4))

    def test_20_walsh_focus_and_contact_average(self):
        z = W8*E*CHI/8
        self.assertEqual(z,s.Matrix([-2*m.word_sign(w) if 0 not in w else 0 for w in WORDS]))
        self.assertEqual((z+s.Matrix(m.st18.B)*z)/2,s.Matrix(m.st18.Y))
        self.assertEqual(L*z,L*s.Matrix(m.st18.Y))


class Cell(unittest.TestCase):
    def test_21_native_time_evolution_subspace(self):
        v = L*W8*E*CHI/8
        self.assertEqual(v,2*s.Matrix(m.st19.v))
        w = H*v-v
        self.assertEqual(H*w,v+w)
        self.assertEqual((PA*v,PA*w),(s.zeros(36,1),w))
        self.assertEqual(s.Matrix(m.st19.C)*v.row_join(w),s.zeros(8,2))
        self.assertEqual((norm(v),norm(w),v.dot(w)),(24,24,0))

    def test_22_indistinguishable_inputs_with_different_leakage(self):
        self.assertEqual(norm(CHI),norm(ETA))
        self.assertEqual(L*E*(CHI-ETA),s.zeros(36,1))
        self.assertEqual(L*W8*E*(CHI-ETA),s.zeros(36,1))
        self.assertEqual((norm(LEAK*CHI),norm(LEAK*ETA)),(0,12))
        for op,sign in [(m.st18.R,1),(m.st18.J,-1),(m.st18.B,-1)]:
            self.assertEqual(s.Matrix(op)*E*ETA,sign*E*ETA)

    def test_23_observation_rank_and_unseen_amplitudes(self):
        obs = (L*E).col_join(L*W8*E)
        self.assertEqual(rank(obs),18)
        for i,j in permutations(D,2):
            if 0 in (i,j):
                d = s.Matrix([m.word_sign(w) if w[:2]==(i,j) else 0 for w in INNER])
                self.assertEqual(norm(d),2)
                self.assertEqual(norm(obs*d),0)

    def test_24_no_leakage_does_not_imply_direct_cancellation(self):
        b = ALT[:,0]
        self.assertEqual((norm(LEAK*b),norm(L*E*b)),(0,6))
        self.assertEqual(norm(L*E*ETA),0)
        self.assertNotEqual(norm(LEAK*ETA),0)

    def test_25_native_transfer_curvature(self):
        b = s.Matrix(m.st19.B)
        rows = s.Matrix(m.st19.ROW)
        self.assertEqual(b.T*H*PA*H*b,s.eye(12)+rows.T*rows)
        self.assertEqual(b.T*H*b,s.eye(12)-rows.T*rows)

    def test_26_any_two_slot_choices_are_insufficient(self):
        for order in permutations(SLOTS):
            self.assertEqual([24-rank(m.total(m.curvature(*p) for p in order[:k]))
                              for k in (1,2,3)],[12,4,1])

    def test_27_curvature_gap_and_spectrum(self):
        q = m.total(m.curvature(*p) for p in SLOTS)
        self.assertEqual(m.spectrum(q),{0:1,1:6,3:4,4:6,13:6,24:1})
        self.assertEqual(norm(q*CHI),0)

    def test_28_unequal_positive_weights_and_slot_reversal(self):
        for pairs in product(*[(p,p[::-1]) for p in SLOTS]):
            q = m.total(a*m.curvature(*p) for a,p in zip((2,5,11),pairs))
            self.assertEqual((rank(q),norm(q*CHI)),(23,0))

    def test_29_signed_energy_selects_a_different_ground_state(self):
        k = m.total(m.loader(*p).T*H*m.loader(*p) for p in SLOTS)
        self.assertEqual(m.spectrum(k),{-12:1,-3:6,0:4,1:6,3:4,4:3})
        self.assertEqual(k*s.ones(24,1),-12*s.ones(24,1))
        self.assertEqual(k*CHI,s.zeros(24,1))

    def test_30_rotated_preparation_breaks_fixed_read_ambiguity(self):
        def readings(b):
            return [norm(PA*H*m.loader(*p)*b)/norm(b) for p in SLOTS]
        self.assertEqual(readings(CHI),[0,0,0])
        self.assertEqual(readings(ETA),[0,1,0])


if __name__ == '__main__':
    unittest.main()
