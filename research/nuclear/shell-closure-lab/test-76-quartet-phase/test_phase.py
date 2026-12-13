"""Test 76. Full-cycle inner products of separate parent and quartet reads."""
from pathlib import Path
import sys
import unittest

import sympy as sp

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0, str(LAB/'test-72-third-channel'))
sys.path.insert(0, str(LAB/'test-75-cycle-coherence'))
from test_sweeps import K, R, J, O, F, records, h, save
from test_cycle import gram, paths, mean, theta, sq

triangle = sp.eye(3)-sp.ones(3)/3
digit = sp.Matrix.hstack(sp.zeros(3,1),triangle)
# The two separate marginals, keeping the centered nonzero labels only.
selectors = [sp.Matrix([[int(x[pos]==i) for x in h.words] for i in range(4)])
             for pos in (0,1)]
P,Q = [digit*S/4 for S in selectors]
cases = {(p,j):(P*y,Q*y,y.dot(K*y)) for p,j,y in records}
prepared,empty = gram(1),gram(0)


def read(a,b,g):
    return sp.simplify(g[0,0]*a.dot(a)+g[1,1]*b.dot(b)
                       +2*sp.re(g[0,1])*a.dot(b))


def class_name(p,j):
    if j==4:
        return "complete"
    if p==0 or j==0:
        return "zero_label"
    return "equal" if p==j else "different"


def rows():
    for (p,j),(a,b,d) in cases.items():
        yield dict(parent=p,omitted=j,category=class_name(p,j),denominator=str(d),
                   first_power=str(a.dot(a)),second_power=str(b.dot(b)),
                   overlap=str(a.dot(b)),prepared_cross='0',empty_cross=str(a.dot(b)/4),
                   prepared_sum=str(read(a,b,prepared)),empty_sum=str(read(a,b,empty)),
                   reversed_empty_sum=str(read(a,-b,empty)))


class Phase(unittest.TestCase):
    def test_01_parent_and_quartet_probes_are_orthogonal(self):
        self.assertEqual(P*P.T,triangle)
        self.assertEqual(Q*Q.T,triangle)
        self.assertEqual(P*Q.T,sp.zeros(3))
        proj = P.T*P+Q.T*Q
        self.assertEqual(proj*proj,proj)
        self.assertEqual(proj.trace(),4)

    def test_02_read_from_actual_addresses(self):
        for (p,j),(a,b,_) in cases.items():
            self.assertEqual(a,(4 if j==4 else 3)*digit[:,p])
            self.assertEqual(b,sp.zeros(3,1) if j==4 else -digit[:,j])

    def test_03_three_level_overlap(self):
        for (p,j),(a,b,_) in cases.items():
            expected = 0 if j==4 or p*j==0 else 1-3*int(p==j)
            self.assertEqual(a.dot(b),expected)

    def test_04_rotation_and_exchange_act_on_both_paths(self):
        for action,perm in [(R,[2,0,1]),(J,[1,0,2])]:
            pi = sp.eye(3)[:,perm]
            for L in (P,Q):
                self.assertEqual(L*action,pi*L)
            self.assertEqual(action.T*P.T*Q*action,P.T*Q)

    def test_05_time_integral_reproduces_gram_prediction(self):
        for k,g in [(0,empty),(1,prepared)]:
            x,y,_ = paths(k)
            distinct = {(a.dot(a),b.dot(b),a.dot(b)):(a,b) for a,b,_ in cases.values()}
            for a,b in distinct.values():
                self.assertEqual(mean(sum(sq(z) for z in x*a+y*b)),read(a,b,g))

    def test_06_prepared_state_cannot_see_alignment(self):
        for p in range(1,4):
            self.assertEqual({read(*cases[p,j][:2],prepared) for j in range(1,4)},{F(10,3)})

    def test_07_empty_state_splits_in_opposite_order(self):
        for p in range(1,4):
            a0,b0,d0 = cases[p,p]
            for j in {1,2,3}-{p}:
                a,b,d = cases[p,j]
                self.assertEqual(read(a0,b0,empty)-read(a,b,empty),-F(3,4))
                self.assertEqual(d0-d,F(11,15))
                self.assertLess(read(a0,b0,empty)/d0,read(a,b,empty)/d)

    def test_08_reversing_sign_changes_order_but_does_not_equalize_ratios(self):
        a,b,d = cases[1,1]
        c,e,f = cases[1,2]
        self.assertEqual(read(a,-b,empty)-read(c,-e,empty),F(3,4))
        self.assertNotEqual(read(a,-b,empty)/d,read(c,-e,empty)/f)
        self.assertEqual(read(*cases[0,0][:2],empty),0)

    def test_09_completed_parent_has_no_quartet_cross_signal(self):
        self.assertEqual(Q*O,sp.zeros(3,4))
        self.assertEqual((P*O).rank(),2)
        for p in range(4):
            a,b,_ = cases[p,4]
            self.assertEqual(read(a,b,empty),0 if p==0 else 4)

    def test_10_frequency_mismatch_and_three_sample_alias(self):
        a,b,_ = paths(1)
        for n in (2,4):
            z = sp.expand_complex(sp.conjugate(a)*b.subs(theta,n*theta))
            self.assertEqual(mean(z),F(1,4))
            sampled = sp.simplify(sum(z.subs(theta,k*2*sp.pi/3) for k in range(3))/3)
            self.assertEqual(sampled,F(1,4) if n==2 else 0)


if __name__=='__main__':
    if not unittest.main(exit=False).result.wasSuccessful():
        sys.exit(1)
    save(HERE/'alignment.csv',list(rows()))
