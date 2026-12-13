"""Exact finite-dimensional results and independent numerical/data controls."""
import csv
import unittest
from itertools import product
import sympy as s
import numpy as np
import geometry as g
import angular as a
import lift
import forecast as f
from recovery import I, A, Q, W, hidden, D, locations, bins
from crossing import crossing

def rows(name):
    with (g.HERE/name).open() as file:
        return list(csv.DictReader(file))


class Symmetry(unittest.TestCase):
    def test_group(self):
        group=list(g.rotations())
        self.assertEqual(len({tuple(m) for m in group}),12)
        self.assertTrue(all(r.det()==1 and r.T*r==s.eye(3) for r in group))
        self.assertTrue(all(p*q in group for p,q in product(group,repeat=2)))

    def test_tetrahedral_projection(self):
        B=g.reynolds()
        self.assertEqual(B,g.projector(g.tensor(g.T))+g.projector(g.tensor(g.Y)))
        self.assertEqual(B*g.tensor(g.S),g.tensor(g.Y))
        self.assertEqual(B.rank(),2)

    def test_orientation(self):
        u,v,w=[s.symbols(tag+'0:3') for tag in 'uvw']
        self.assertEqual(g.contract(g.tensor(g.T),u,v,w),s.Matrix([u,v,w]).det())
        self.assertEqual(g.contract(g.tensor(g.T)),0)
        self.assertEqual(g.contract(g.tensor(g.Y)),6*a.x*a.y*a.z)

    def test_hidden_fraction(self):
        P=g.kernels()['hidden']
        self.assertEqual(P*g.Y,g.S/4)
        self.assertEqual(g.Y.dot(P*g.Y)/g.Y.dot(g.Y),s.Rational(1,4))
        self.assertEqual(A*g.V,A*g.Y)
        self.assertEqual(g.V.T*hidden,s.zeros(1,2))

    def test_scalar_ambiguity(self):
        self.assertEqual(A*g.S,s.zeros(27,1))
        self.assertEqual(g.Y.dot(g.S),6)
        self.assertEqual(D[locations.index((0,0)),:]*hidden,s.Matrix([[6,0]]))

    def test_projectors(self):
        for k in g.kernels().values():
            self.assertEqual(k,k.T)
            self.assertEqual(k*k,k)
            self.assertEqual(Q*k,k)
            self.assertEqual(k*s.ones(64,1),s.zeros(64,1))


class Shells(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.L=lift.lift()
        cls.full=[lift.galerkin(h) for h in [a.H4,a.H6]]
        cls.blocks=[a.angular_row(q[0]) for q in a.subspaces().values()]

    def test_shells(self):
        self.assertEqual(list(map(len,a.DIRECTIONS)),[6,12,8])
        self.assertEqual(a.M*a.INVERSE,s.eye(3))
        self.assertEqual(a.INVERSE*a.samples((a.x*a.y*a.z)**2),s.Matrix([s.Rational(1,105),-s.Rational(1,22),1]))

    def test_degree_seven(self):
        # All odd powers vanish by reflection. Test every remaining monomial.
        for i,j,k in product(range(4),repeat=3):
            if i+j+k<=3:
                h=a.x**(2*i)*a.y**(2*j)*a.z**(2*k)
                self.assertEqual((a.INVERSE*a.samples(h))[0],a.avg(h))

    def test_degree_eight_limit(self):
        self.assertEqual(a.avg(a.H8),0)
        self.assertEqual((a.INVERSE*a.samples(a.H8))[1],s.Rational(405,256))

    def test_isometry(self):
        self.assertEqual(self.L.T*self.L,s.eye(16))
        U=W*self.L
        self.assertEqual((U.T*U).applyfunc(s.expand),s.eye(16))
        self.assertEqual(self.L.T*hidden,s.zeros(16,2))

    def test_angular_blocks(self):
        for j,h in enumerate(self.full,1):
            expected=s.diag(*[r[j] for r,m in zip(self.blocks,[2,3,1,3,3]) for _ in range(m)])
            self.assertEqual(h[4:,4:],expected)
            self.assertEqual(h[:4,:4],s.zeros(4))
            self.assertEqual(h[1:4,10:13],s.eye(3)*(8*s.sqrt(21)/315 if j==1 else 0))
            self.assertEqual(h,h.T)
            self.assertEqual(h.trace(),0)

    def test_alias(self):
        self.assertEqual(lift.sampled(a.H6,self.L)[1,10],s.sqrt(21)/2079)
        self.assertEqual(self.full[1][1,10],0)

    def test_gap_identity(self):
        d,t,f,u,v=self.blocks
        self.assertEqual(10*(f-v)-15*(u-v)+14*(d-t),s.zeros(1,3))
        self.assertEqual((f-v)[2]/(u-v)[2],s.Rational(3,2))
        self.assertEqual((d-t)*a.INVERSE,s.Matrix([[70,-16,-54]])/231)

    def test_aqual(self):
        for b,r in enumerate([.484318545,.397170270]):
            out=crossing(b,1e-9)
            self.assertAlmostEqual(out['share'],r,places=7)
            self.assertAlmostEqual(out['ratio'],1.5,places=10)
            self.assertGreater(out['H6'],.03)

    def test_green(self):
        data=rows('aqual.csv')
        self.assertEqual(len(data),24)
        for r in data:
            self.assertLess(float(r['green_error']),1e-9)
            if r['degree']=='4':
                self.assertGreater(float(r['xyz_flux']),0)


class Binding(unittest.TestCase):
    def test_two_shell_obstruction(self):
        self.assertAlmostEqual(float(g.NORMAL.dot(g.measured())),4.718333702358462,places=11)
        for name,k in g.kernels().items():
            self.assertEqual(g.NORMAL.dot(g.differences(k,False)),0)
            self.assertEqual(g.differences(k,False)[2],0)
        self.assertEqual(g.NORMAL.dot(g.differences(g.kernels()['tetra'],True)),s.Rational(1,16))

    def test_pair_separation(self):
        self.assertEqual(g.differences(g.kernels()['tetra'],True)[2],s.Rational(1,32))
        self.assertEqual(g.kernels()['tetra'][3,3],s.Rational(1,96))

    def test_complete_blocks(self):
        for v in [g.S,g.T,g.Y]:
            self.assertTrue(all(sum(v[i:i+4])==0 for i in range(0,64,4)))
        for K in g.kernels().values():
            for i in range(3,64,4):
                self.assertEqual(sum(K[i,:i]),-K[i,i])

    def test_background(self):
        for k in f.KERNELS.values():
            diff=np.diff(np.diff(f.table(k),axis=0),axis=1)
            check=k/2
            np.fill_diagonal(check,np.tril(k,-1).sum(1))
            np.testing.assert_allclose(diff,check,atol=1e-14)

    def test_oxygen_and_zinc(self):
        cells=np.array([[[z,n],[z-2,n],[z,n-2],[z-2,n-2]] for z,n in [(8,8),(30,34)]])
        feat=f.features(cells)
        self.assertAlmostEqual(feat[f.PRIMARY][0],-1/96)
        self.assertAlmostEqual(feat[f.PRIMARY][1],f.KERNELS['tetra'][14,16]/2)

    def test_benchmark(self):
        data=rows('errors.csv')
        self.assertEqual(len(data),1957)
        standard=[t for t in data if int(t['step2'])]
        self.assertEqual(len(standard),1732)
        self.assertEqual(sum(int(t['Z'])+int(t['N'])<=192 for t in standard),1410)
        for sample,ref in [(standard,.31139821881),(rows('transfer.csv'),.4337184523)]:
            baseline=np.mean([abs(float(t['shell'])) for t in sample])
            self.assertAlmostEqual(baseline,ref,places=8)
            self.assertGreater(np.mean([abs(float(t[f.PRIMARY])) for t in sample]),baseline)

if __name__=='__main__':
    unittest.main(verbosity=2)
