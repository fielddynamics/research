"""Test 74. Rotation of the parent labels and the order of power measurement."""
from pathlib import Path
import sys
import unittest
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'test-72-third-channel'))
from test_sweeps import (I, R, T, K, Z, O, records, budget, save, E, F)

P = sp.ones(3)/3
D = sp.eye(3)-P
shift = sp.eye(3)[:,[2,0,1]]
geometry = sp.Matrix.hstack(sp.ones(3,1)/sp.sqrt(3),D)*O.T/4
directions = sp.Matrix.hstack(sp.ones(3,1)/sp.sqrt(3),sp.sqrt(F(3,2))*D)
den = (Z.T*K*Z).diagonal()
desired = sp.Matrix.hstack(*(sp.sqrt(den[i])*directions[:,i//4] for i in range(16)))
weighted = desired*(Z.T*Z).inv()*Z.T
maps = dict(parent_only=geometry,denominator_aware=weighted)


def simple(M):
    return M.applyfunc(sp.simplify)


def turn(row):
    return sp.Matrix.vstack(row,row*R,row*R.T)


def power(v):
    return sp.simplify(v.dot(v))


def report():
    unit,_ = budget()
    for tag,A in maps.items():
        for p,j,y in records:
            d = y.dot(K*y)
            samples = simple(turn(A[0,:])*y)
            total = power(samples)
            coherent = power(P*samples)
            yield dict(model=tag,parent=p,omitted=j,first=str(samples[0]),second=str(samples[1]),
                       third=str(samples[2]),sum_power=str(total),mean_component=str(coherent),
                       contrast_power=str(total-coherent),ratio=str(total/d),
                       sum_keV=float(unit*total/d),coherent_keV=float(unit*coherent/d))


class Turns(unittest.TestCase):
    def test_01_cyclic_read(self):
        self.assertEqual(shift**3,sp.eye(3))
        for A in maps.values():
            self.assertEqual(A*R,shift*A)
            self.assertEqual(turn(A[0,:]),A)

    def test_02_orthogonal_geometry(self):
        self.assertEqual(geometry*geometry.T,sp.eye(3))
        self.assertEqual(geometry.T*geometry,E[1]*(I-T)+O[:,0]*O[:,0].T/16)

    def test_03_parent_only_power(self):
        for p,j,y in records:
            expected = (16 if p==0 else F(32,3)) if j==4 else (9 if p==0 else 6)
            self.assertEqual(power(geometry*y),expected)

    def test_04_mean_is_the_axis(self):
        for A in maps.values():
            self.assertEqual(simple(A*T-P*A),sp.zeros(3,64))
            self.assertEqual(simple(D*A*K),sp.zeros(3,64))

    def test_05_centered_signal_is_exactly_the_loss(self):
        for A in maps.values():
            for p,j,y in records:
                v = simple(A*y)
                self.assertEqual(power(v),power(P*v)+power(D*v))
                self.assertEqual(power(P*v) if p else power(D*v),0)

    def test_06_identical_triangle_after_normalization(self):
        self.assertEqual(directions[:,1:].T*directions[:,1:],F(3,2)*D)
        self.assertEqual(directions[:,0].T*directions[:,1:],sp.zeros(1,3))
        for A in maps.values():
            for p,j,y in records:
                b = directions[:,p]
                self.assertEqual(simple((sp.eye(3)-b*b.T)*A*y),sp.zeros(3,1))

    def test_07_weighted_contraction(self):
        # The row Gram matrix acts by one scalar on the axis and one on the plane.
        H = simple(weighted*weighted.T)
        a = sp.simplify((P*H).trace())
        b = sp.simplify((D*H).trace()/2)
        self.assertEqual(simple(H-a*P-b*D),sp.zeros(3))
        self.assertTrue((1-a).is_positive and (1-b).is_positive)

    def test_08_weighted_interpolation(self):
        self.assertEqual(weighted*Z,desired)
        self.assertEqual((desired.T*desired).diagonal(),den)
        self.assertEqual((weighted*(I-E[2])),sp.zeros(3,64))

    def test_09_one_third_of_joint_power_on_average(self):
        for A in maps.values():
            q = A[0,:].T*A[0,:]
            self.assertEqual(simple((q+R.T*q*R+R*q*R.T)/3-A.T*A/3),sp.zeros(64))

    def test_10_parent_only_cannot_see_omission(self):
        for p in range(4):
            group = Z[:,4*p:4*p+4]
            self.assertEqual(geometry*group,(geometry*group[:,0])*sp.ones(1,4))
            self.assertEqual(len({den[4*p+i] for i in range(4)}),2)


if __name__=='__main__':
    if not unittest.main(exit=False).result.wasSuccessful():
        sys.exit(1)
    save(HERE/'turns.csv',list(report()))
