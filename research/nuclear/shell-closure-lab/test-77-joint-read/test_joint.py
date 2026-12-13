"""Test 77. Separate totals, joint structure and the exact stored-power split."""
from pathlib import Path
import sys
import unittest
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'test-72-third-channel'))
from test_sweeps import I, T, E, R, J, K, M, Z, O, h, records, budget, save, F

# Complete linear information in each raw digit marginal, DC counted once.
second = sp.Matrix([[int(x[1]==y[1]) for y in h.words] for x in h.words])/16
A = E[1]+second-E[0]
L = E[2]-A
unit,target = budget()


def features(p,q):
    a,b = 4*int(p==0)-1, 4*int(q==0)-1
    align = 3*int(p==q)-1 if p*q else 0
    if not p*q or p==q:
        orient = 0
    else:
        orient = 1 if (p,q) in [(1,3),(3,2),(2,1)] else -1
    return [1,a,b,a*b,align,orient]


U = sp.Matrix([features(p,q) for p,q,_ in h.words])
z = U[:,5]
f = h.f
predicted_odd = z*z.T/48
reduced = E[2]*T-E[2]*f*f.T*E[2]/30-predicted_odd


def report():
    for p,j,y in records:
        a,b = K*A*y,K*L*y
        d = y.dot(K*y)
        yield dict(parent=p,omitted=j,denominator=str(d),
                   marginal_budget=str(y.dot(A*y)),joint_budget=str(y.dot(L*y)),
                   marginal_ceiling_keV=float(unit*y.dot(A*y)/d),
                   stored_marginal=str(a.dot(a)),stored_joint=str(b.dot(b)),
                   stored_cross=str(2*a.dot(b)),rotation_power=str(y.dot(T*y)),
                   common_loss=str(f.dot(y)**2/30),orientation_loss=str(z.dot(y)**2/48))


class Joint(unittest.TestCase):
    def test_01_digit_projectors_and_dimensions(self):
        self.assertEqual(E[1]*second,E[0])
        self.assertEqual(A*A,A)
        self.assertEqual(L*L,L)
        self.assertEqual(A*L,sp.zeros(64))
        self.assertEqual((A.trace(),L.trace()),(7,9))
        self.assertEqual(E[2]*Z,Z)

    def test_02_separate_budget_on_every_load(self):
        for p,j,y in records:
            self.assertEqual(y.dot(A*y),16 if j==4 else F(39,4))
            self.assertEqual(y.dot(L*y),0 if j==4 else F(9,4))

    def test_03_best_uniform_separate_ceiling(self):
        ratios = {(p,j):y.dot(A*y)/y.dot(K*y) for p,j,y in records if j!=4}
        self.assertEqual(min(ratios.values()),F(65,72))
        self.assertEqual([key for key in ratios if ratios[key]<target],[(0,0)])
        # A itself is passive and attains every individual marginal ceiling.
        self.assertEqual(Z.T*A.T*A*Z,Z.T*A*Z)

    def test_04_one_joint_direction_recovers_threshold_capacity(self):
        y = Z[:,0]
        v = L*y
        P = A+v*v.T/v.dot(v)
        self.assertEqual(P**2,P)
        self.assertEqual(P.trace(),8)
        self.assertEqual(P*y,y)
        self.assertEqual(min(x.dot(P*x)/x.dot(K*x) for p,j,x in records if j!=4),F(10,9))
        self.assertGreater(F(10,9),target)

    def test_05_three_plus_three_invariant_basis(self):
        self.assertEqual(R*U,U)
        self.assertEqual(U.T*U,sp.diag(64,192,192,576,72,24))
        self.assertEqual(A*U[:,:3],U[:,:3])
        self.assertEqual(L*U[:,3:],U[:,3:])
        self.assertEqual(U*(U.T*U).inv()*U.T,T*E[2])

    def test_06_storage_preserves_independence(self):
        self.assertEqual((K*U[:,:3]).rank(),3)
        self.assertEqual((K*U[:,3:]).rank(),3)
        self.assertEqual((K*U).rank(),6)
        self.assertEqual((K*A*Z).rank(),3)
        self.assertEqual((K*L*Z).rank(),3)
        self.assertEqual((K*Z).rank(),6)

    def test_07_only_orientation_is_exchange_odd(self):
        self.assertEqual(J*U,U*sp.diag(1,1,1,1,1,-1))
        self.assertEqual(E[2]*M*E[2],predicted_odd)
        self.assertEqual(predicted_odd*2*z,z)

    def test_08_exact_identity_on_entire_quartet_subspace(self):
        self.assertEqual(E[2]*K*E[2],reduced)
        self.assertEqual(E[2]*T*(I-h.P)*T*E[2],predicted_odd)
        self.assertEqual(E[2]*T*h.P*h.P*T*E[2],E[2]*T-predicted_odd)

    def test_09_alignment_gap_separates_into_two_losses(self):
        for p in range(1,4):
            same = next(y for i,j,y in records if (i,j)==(p,p))
            for i,j,y in records:
                if i==p and j in {1,2,3}-{p}:
                    self.assertEqual(y.dot(T*y),same.dot(T*same))
                    self.assertEqual((f.dot(y)**2-f.dot(same)**2)/30,F(2,5))
                    self.assertEqual((z.dot(y)**2-z.dot(same)**2)/48,F(1,3))
                    self.assertEqual(same.dot(K*same)-y.dot(K*y),F(11,15))

    def test_10_storage_cross_term_is_internal_to_the_projection(self):
        for p,j,y in records:
            a,b = A*y,L*y
            self.assertEqual(a.dot(b),0)
            self.assertEqual(2*(K*a).dot(K*b),-f.dot(a)*f.dot(b)/15)
            self.assertEqual((K*a).dot(K*a)+(K*b).dot(K*b)+2*a.dot(K*b),y.dot(K*y))
        self.assertEqual(L*O,sp.zeros(64,4))


if __name__=='__main__':
    if not unittest.main(exit=False).result.wasSuccessful():
        sys.exit(1)
    save(HERE/'joint.csv',list(report()))
