import unittest
import numpy as np
from matter import (STENCIL, inputs, endpoints, designs, exact_ranks)
from core import R, grade, orbit_rows
from null_bridge import transported


class MatterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sites,cls.rows,cls.obs=inputs()
        cls.X,cls.Y,cls.depth=designs(cls.sites)
        cls.ix={tuple(r):i for i,r in enumerate(cls.sites)}

    def test_ame_reconstruction(self):
        self.assertEqual(len(self.obs),403)
        self.assertEqual(sum(int(r['transfer']) for r in self.rows[:400]),357)

    def test_stencil_cancellation(self):
        for fn in (lambda i,j:i,lambda i,j:j,lambda i,j:i+j):
            for t in (-1,0,1):
                self.assertEqual(sum(w for i,j,w in STENCIL if fn(i,j)==t),0)

    def test_mixed_integration(self):
        rng=np.random.default_rng(81)
        K=rng.integers(-30,31,size=(64,64))
        i,j=np.indices((110,110))
        B=np.pad(np.cumsum(np.cumsum(K[i%64,j%64]*(i+j),axis=0),axis=1),((1,0),(1,0)))
        for p,q,d in self.sites:
            self.assertEqual(sum(s*B[p+d*a,q+d*b] for a,b,s in STENCIL),
                             sum(s*K[a%64,b%64]*(a+b) for a,b,s in endpoints(p,q,d)))

    def test_relative_phase(self):
        w=orbit_rows()[0]
        z=np.exp(2j*np.pi/3)
        y=w@np.array([1,z,z*z])
        for i in range(64):
            for j in (0,1,14,37,63):
                check=3*w[i]@w[j].T-np.outer(w[i].sum(1),w[j].sum(1))
                np.testing.assert_allclose(2*np.outer(y[i],y[j].conj()).real,check,atol=1e-12)

    def test_ranks(self):
        self.assertEqual(exact_ranks(self.sites,self.X,self.Y),
                         dict(separate=310,joint=377,joint_load=400,joint_load_extended=403))

    def test_be_and_carbon(self):
        i,j=self.ix[2,2,1],self.ix[3,3,1]
        self.assertFalse(self.X[[i,j]].any())
        np.testing.assert_array_equal(self.Y[i,0],self.Y[j,0])
        self.assertTrue((self.Y[i,1]!=self.Y[j,1]).any())
        self.assertAlmostEqual(float(self.rows[i]['residual'])-float(self.rows[j]['residual']),
                               0.6774796945,places=9)

    def test_lab_diagonal_equals_vortex_read(self):
        p,q,_=self.sites[:400].T
        for s in (1,0,-1):
            G=grade(s)
            direct=G[p%64,(q-1)%64]-G[(p-1)%64,q%64]
            trial=self.X[:400,0].diagonal(axis1=1,axis2=2)@np.where(self.depth==2,s,1)
            np.testing.assert_allclose(192*direct,trial,atol=1e-12)

    def test_oxygen_symmetry(self):
        for s in (-1,0,1):
            M=grade(s)
            self.assertEqual(M[4,3],M[3,4])
        self.assertAlmostEqual(float(self.rows[self.ix[4,4,1]]['residual']),-0.8309079252)

    def test_full_null_separate_rotation(self):
        for s in (-1,0,1):
            for anchor in (1,2,3):
                M=transported(s,1,anchor)
                np.testing.assert_allclose(M,R@M)
                np.testing.assert_allclose(M,M@R)
                self.assertEqual(M[2,1],M[1,2])
                self.assertEqual(M[3,2],M[2,3])
