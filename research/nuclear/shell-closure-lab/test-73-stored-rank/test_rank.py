"""Test 73. Minimum real output dimension after rotation averaging and storage."""
from pathlib import Path
import sys
import unittest
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'test-72-third-channel'))
from test_sweeps import (I, R, T, K, Z, O, J, F, budget, save)

den = (Z.T*K*Z).diagonal()
den_o = (O.T*K*O).diagonal()
U = T*Z[:,[0,1,4,5,6,7]]
G = U.T*U
G0, G1 = G[:2,:2], G[2:,2:]
X = G.inv()*U.T*T*Z
d0 = sp.Matrix([sp.sqrt(den[0]),sp.sqrt(den[1])])
e = sp.Matrix([0,0,1,-1])
r = sp.Matrix([sp.sqrt(F(2,15))]*2+[sp.sqrt(F(1,5))]*2)
B0 = d0*d0.T
B1 = G1-F(2,3)*e*e.T-r*r.T
B = sp.diag(B0,B1)
unit,t = budget()
cost0 = (d0.T*G0.inv()*d0)[0]
cost1 = ((sp.sqrt(den[4])**2+sp.sqrt(den[6])**2)/2
         - (2*sp.sqrt(den[4])+2*sp.sqrt(den[6]))**2/18)
raw2 = 2/(cost0+3*cost1)
ceilings = [raw2,F(55,57),F(172,177)]


def control_floor(p):
    # Cauchy-Schwarz on the four loss vectors, preserving the actual lengths.
    total = sum(sp.sqrt(den[4*p+j]) for j in range(4))
    return 1-(1-t)*total**2/(9*den_o[p])


class Dimension(unittest.TestCase):
    def test_01_rotation_orbits(self):
        self.assertEqual((T*Z).rank(),6)
        self.assertEqual(U*X,T*Z)
        self.assertEqual(set(X),{0,1})
        self.assertEqual(list(X*sp.ones(16,1)),[1,3,3,3,3,3])

    def test_02_block_grams(self):
        self.assertEqual(G,sp.diag(sp.Matrix([[12,8],[8,F(28,3)]]),
                                   F(4,3)*sp.eye(4)+F(8,3)*sp.ones(4)))
        self.assertEqual(G1.eigenvals(),{12:1,F(4,3):3})
        self.assertEqual(sum(den[4:8]),14)

    def test_03_trace_threshold_excludes_three_after_T(self):
        # rho*54/5 <= 12*a, 14*rho <= 32/3 + 4*b/3, a+b <= 3
        self.assertEqual((3+8)/(F(9,10)+F(21,2)),F(55,57))
        self.assertLess(F(55,57),t)

    def test_04_axis_block_is_passive(self):
        self.assertTrue((1-cost0).is_positive)
        self.assertEqual(B0.rank(),1)
        self.assertTrue((G0-B0).is_positive_definite)

    def test_05_three_dimensional_second_block(self):
        self.assertEqual(e.dot(r),0)
        self.assertEqual(r.dot(r),F(2,3))
        self.assertEqual(B1*e,sp.zeros(4,1))
        self.assertEqual(B1.rank(),3)
        self.assertTrue(B1.is_positive_semidefinite)
        self.assertTrue((G1-B1).is_positive_semidefinite)

    def test_06_four_output_interpolation_without_scale(self):
        self.assertEqual(B.rank(),4)
        self.assertEqual((X.T*B*X).diagonal(),den)
        # An explicit square root on the six independent inputs.
        L = B1[:3,:3].cholesky().T
        A = sp.diag(d0.T,L.row_join(L[:,2]))
        self.assertEqual(A.shape,(4,6))
        self.assertEqual((A.T*A-B).applyfunc(sp.simplify),sp.zeros(6))
        self.assertEqual((A*G.inv()*U.T)*T*Z,A*X)

    def test_07_stored_spectrum_and_budget(self):
        gram = Z.T*K*Z
        poly = gram.charpoly()
        x = poly.gen
        self.assertEqual(sp.factor(poly.as_expr()-x**10*(x-2)*(x-4)**2*(x-36)
                                   *(5*x*x-124*x+288)/5),0)
        self.assertEqual((K*Z).rank(),6)
        self.assertEqual(gram.trace(),F(354,5))
        self.assertEqual(1-2/gram.trace(),F(172,177))
        self.assertLess(F(172,177),t)

    def test_08_stored_input_rank_splits_five_plus_one(self):
        self.assertEqual(((I+J)*K*Z).rank(),5)
        self.assertEqual(((I-J)*K*Z).rank(),1)
        self.assertEqual(R*K*Z,K*Z)

    def test_09_stored_parent_response_cannot_be_small(self):
        for p in range(4):
            self.assertEqual(K*Z[:,4*p:4*p+4]*sp.ones(4,1),3*K*O[:,p])
            self.assertTrue((control_floor(p)-F(99,100)).is_positive)
            self.assertTrue((t-control_floor(p)).is_positive)

    def test_10_raw_three_channel_witness_works_before_calibration(self):
        # Test 71 common-direction interpolation at ratio 1 instead of t.
        self.assertTrue((t-raw2).is_positive)
        self.assertTrue((1-cost0).is_positive)
        self.assertTrue((1-3*cost1/2).is_positive)
        triangle = sp.Matrix([[1,0],[-F(1,2),sp.sqrt(3)/2],[-F(1,2),-sp.sqrt(3)/2]])
        dirs = sp.diag(sp.ones(1,1),triangle)
        out = sp.Matrix.vstack(*(sp.sqrt(den[i])*dirs[i//4,:] for i in range(16)))
        A = out.T*(Z.T*Z).inv()*Z.T
        self.assertEqual((A*Z).T,out)
        self.assertEqual((A*A.T-sp.diag(cost0,3*cost1/2,3*cost1/2)).applyfunc(sp.simplify),
                         sp.zeros(3))


def report():
    for name,n,rank,c in zip(('raw','rotation_mean','stored'),(16,6,6),(3,4,6),ceilings):
        yield dict(input=name,inventory_rank=n,minimum_real_outputs=rank,
                   one_fewer_upper_ratio=float(c),one_fewer_upper_keV=float(c*unit),
                   unscaled_witness_keV=float(unit),target_keV=float(t*unit))


if __name__=='__main__':
    if not unittest.main(exit=False).result.wasSuccessful():
        sys.exit(1)
    save(HERE/'thresholds.csv',list(report()))
    save(HERE/'controls.csv',[dict(parent=p,minimum_retention=float(control_floor(p)),
                                   lower_keV=float(unit*control_floor(p))) for p in range(4)])
