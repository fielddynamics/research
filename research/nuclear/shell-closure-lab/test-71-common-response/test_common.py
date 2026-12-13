"""Test 71. Bounds for a single passive two-channel response across all loads."""
from pathlib import Path
from fractions import Fraction as F
import sys
import unittest
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0, str(LAB/'test-67-quadratic-mixing'))
import sympy as sp
from test_quadratic import (H, I, Y, K30, stored, labels, carbons, oxygens, den, check,
                            save, scale, target, h, roots, M36)

Z,O = Y[carbons],Y[oxygens]
quartets = np.repeat(O,4,axis=0)-Z
E = quartets.T@quartets/4
P = O.T@O/16
d = np.array([float(den[i]) for i in carbons]).reshape(4,4)
length = np.sqrt(d)
Ginv = np.eye(4)/4-np.ones((4,4))/18
cost = ((length@Ginv)*length).sum(axis=1)
raw_max = 2/cost.sum()
dark_max = F(8)/sum(den[i] for i in carbons)
stored_max = (36+(62+2*np.sqrt(601))/5)/d.sum()


def frame(dark):
    """Two rows of an optimal raw readout, lifted from quartet sums."""
    if dark:
        z = np.zeros((4,4,2))
        a,b = length[0,:2]
        c = (a-b)/2
        s = np.sqrt(b*b-c*c)
        z[0] = [[a,0],[-b,0],[-c,s],[-c,-s]]
        # Allocate remaining horizontal power to two mirrored parents.
        r = (d.sum()/2-(z[0,:,0]**2).sum())/(2*d[1].sum())
        assert 0<r<1
        dirs = [[0,1],[np.sqrt(r),np.sqrt(1-r)],[-np.sqrt(r),np.sqrt(1-r)]]
        for p,vec in enumerate(dirs,1):
            for val in np.unique(length[p]):
                z[p,length[p]==val] = np.outer([val,-val],vec)
        gain = float(dark_max)
    else:
        # Row energies of the four parents form a two-dimensional tight frame.
        r = (cost.sum()/2-cost[0])/(2*cost[1])
        assert 0<r<1
        dirs = np.array([[1,0],[0,1],[np.sqrt(r),np.sqrt(1-r)],[-np.sqrt(r),np.sqrt(1-r)]])
        z = length[:,:,None]*dirs[:,None,:]
        gain = raw_max
    return np.sqrt(gain)*(z.reshape(16,2).T@np.kron(np.eye(4),Ginv)@Z)


def three_channels():
    """Constructive feasibility at the target, without any dark constraint."""
    s = np.sqrt(3)/2
    directions = np.array([[1,0,0],[0,1,0],[0,-0.5,s],[0,-0.5,-s]])
    z = (length[:,:,None]*directions[:,None,:]).reshape(16,3)
    A = np.sqrt(float(target))*z.T@np.kron(np.eye(4),Ginv)@Z
    # Three within-quartet differences lie in the nullspace of the inventory.
    residual = np.zeros_like(A)
    for i in range(3):
        residual[i,np.flatnonzero(quartets[i])[:2]] = [1,-1]
    return A+np.linalg.cholesky(np.eye(3)-A@A.T)@residual/np.sqrt(2)


def results():
    for load,dark,limit,status in [('raw',False,raw_max,'sharp'),('raw',True,float(dark_max),'sharp'),
                                   ('stored',False,stored_max,'upper'),('stored',True,float(dark_max),'upper')]:
        yield dict(preparation=load,oxygen_zero=int(dark),bound=status,
                   uniform_ratio=float(limit),uniform_keV=float(scale)*limit,
                   deficit_keV=float(scale)*(float(target)-limit))


class Common(unittest.TestCase):
    def test_01_carbon_frame_and_inverse(self):
        np.testing.assert_array_equal(Z@Z.T,np.kron(np.eye(4),4*np.eye(4)+8*np.ones((4,4))))
        np.testing.assert_allclose((Z@Z.T)@np.kron(np.eye(4),Ginv),np.eye(16),atol=1e-14)

    def test_02_oxygen_sum_rule(self):
        np.testing.assert_array_equal(Z.reshape(4,4,64).sum(axis=1),3*O)
        np.testing.assert_array_equal(Z.T@Z,4*E+2*O.T@O)
        self.assertEqual(sum(den[i] for i in carbons),F(354,5))
        residual = Z-np.repeat(0.75*O,4,axis=0)
        np.testing.assert_array_equal(residual@O.T,np.zeros((16,4)))
        np.testing.assert_array_equal(np.sum(residual**2,axis=1),np.full(16,3))
        self.assertTrue(all(3/den[i]<target for i in carbons))

    def test_03_positive_cost_gradient_at_threshold(self):
        # Positive derivative componentwise, verified symbolically.
        for group in np.array(carbons).reshape(4,4):
            lengths = sp.Matrix([sp.sqrt(sp.Rational(den[i].numerator,den[i].denominator))
                                 for i in group])
            self.assertTrue(all(x.is_positive for x in (9*sp.eye(4)-2*sp.ones(4))*lengths))

    def test_04_minimum_frobenius_cost_lift(self):
        rng = np.random.default_rng(7104)
        L = rng.normal(size=(2,64))
        minimal = L@Z.T@np.kron(np.eye(4),Ginv)@Z
        np.testing.assert_allclose(minimal@Z.T,L@Z.T,atol=1e-12)
        self.assertAlmostEqual(np.sum(minimal*(L-minimal)),0,places=11)
        self.assertAlmostEqual(np.sum(minimal**2),np.sum((L@Z.T@np.kron(np.eye(4),Ginv))*(L@Z.T)),11)

    def test_05_sharp_two_channel_limit_and_third_channel_witness(self):
        A = frame(False)
        np.testing.assert_allclose(A@A.T,np.eye(2),atol=1e-13)
        np.testing.assert_allclose(((A@Z.T)**2).sum(axis=0),raw_max*d.ravel(),atol=1e-13,rtol=0)
        self.assertLess(raw_max,float(target))
        B = three_channels()
        np.testing.assert_allclose(B@B.T,np.eye(3),atol=1e-13,rtol=0)
        np.testing.assert_allclose(((B@Z.T)**2).sum(axis=0),float(target)*d.ravel(),rtol=0,atol=1e-13)
        self.assertTrue(np.all(np.linalg.norm(B@O.T,axis=0)>0))

    def test_06_sharp_frame_with_dark_oxygen(self):
        A = frame(True)
        np.testing.assert_allclose(A@O.T,0,atol=1e-13)
        np.testing.assert_allclose(A@A.T,np.eye(2),atol=1e-13)
        np.testing.assert_allclose(((A@Z.T)**2).sum(axis=0),float(dark_max)*d.ravel(),rtol=0,atol=1e-13)

    def test_07_implement_both_frames_on_original_readout(self):
        Q = np.linalg.qr(roots.T,mode='complete')[0]
        for dark in [False,True]:
            A = frame(dark)
            B = np.linalg.qr(A.T,mode='complete')[0]
            U = Q@B.T
            np.testing.assert_allclose(U.T@U,I,atol=1e-13)
            np.testing.assert_allclose(U.T@M36@U/36,A.T@A,atol=1e-13)

    def test_08_stored_covariance_spectrum(self):
        k = sp.Matrix(stored[carbons])/30
        p = (k*k.T).charpoly()
        t = p.gen
        expected = t**10*(t-2)*(t-4)**2*(t-36)*(5*t**2-124*t+288)/5
        self.assertEqual(sp.expand(p.as_expr()-expected),0)
        self.assertLess(stored_max,raw_max)

    def test_09_shared_bounds_on_random_contractions(self):
        rng = np.random.default_rng(7109)
        for _ in range(32):
            U = np.linalg.qr(rng.normal(size=(64,2)))[0].T
            for A in (U,U@K30/30):
                actual = np.sum((A@Z.T)**2)
                leakage = np.sum((A@O.T)**2)
                self.assertLessEqual(actual,8+2*leakage+1e-12)
                self.assertLessEqual(np.min(np.sum((A@Z.T)**2,axis=0)/d.ravel()),raw_max)

    def test_10_generators_for_unrestricted_orthogonal_density(self):
        # A two-key reflection product rotates in span(e_i,W e_j).
        # Its angle has 2*cos(theta) = -31/16. The 64 W columns span R^64.
        e = I[:,0]
        w = H[:,0]
        R = (I-2*np.outer(e,e))@(32*I-np.outer(w,w))
        self.assertEqual(F(int(np.trace(R)),32)-62,F(-31,16))
        np.testing.assert_array_equal(H@H.T,64*I)
        np.testing.assert_array_equal(H**2,np.ones((64,64)))


if __name__=='__main__':
    check(Common)
    save(HERE/'limits.csv',list(results()))
