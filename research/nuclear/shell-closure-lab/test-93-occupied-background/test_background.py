"""Run after generating the three CSV reports. No model selection is performed."""
import unittest
import numpy as np
from numpy.testing import assert_allclose as close
import background as b
import certificate as c
import two_shells as t


class Background(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.k=b.kernels()
        cls.d=c.directions()
        cls.records=b.g.read(b.HERE/'errors.csv')
        cls.six=b.g.read(b.HERE/'six.csv')

    def test_definition(self):
        x=(np.arange(64)<np.arange(65)[:,None]).astype(int)
        for k in self.k.values():
            a=k-np.diag(k.diagonal())
            table=b.table(k)
            for i,j in [(0,1),(4,4),(7,8),(8,7),(5,52),(64,64),(59,63)]:
                self.assertAlmostEqual(table[i,j],(x[i]*x[j])@a@(x[i]+x[j])/2)

    def test_all_mixed_entries(self):
        for k in self.k.values():
            mixed=np.diff(np.diff(b.table(k),axis=0),axis=1)
            expected=k/2
            np.fill_diagonal(expected,np.tril(k,-1).sum(axis=1))
            close(mixed,expected,atol=3e-13,rtol=0)

    def test_odd_species_and_sector_reset(self):
        e=b.table(self.k['raw'])
        self.assertAlmostEqual(b.surface(9,13,e),e[4:6,6:8].mean())
        self.assertEqual(b.surface(128,128,e),0.)
        self.assertAlmostEqual(b.surface(127,18,e),e[63,9]/2)

    def test_exchange(self):
        for k in self.k.values():
            close(b.table(k),b.table(k).T,atol=1.e-12)

    def test_silicon_sulfur(self):
        for name,k in self.k.items():
            row=np.tril(k,-1).sum(axis=1)
            close(row[6]-row[7],float(self.d[name][2]),atol=1e-11)
            if name!='pi':
                close(row[6]-row[7],-k[6,7],atol=1e-13)
        self.assertGreater(abs(self.d['cubic'][2]),0.005)
        self.assertEqual(self.d['bilinear'][2],0)

    def test_count_control(self):
        self.assertEqual(self.d['count'],[c.F(x,64) for x in (-5,-3,-1)])

    def test_bound_certificates(self):
        bounds={r['model']:r for r in c.bounds()}
        self.assertLess(bounds['bilinear_raw']['floor_high'],0.2)
        self.assertGreater(bounds['cubic']['floor_low'],0.90)
        self.assertEqual(sum(x['floor_high']<0.2 for x in bounds.values()),1)

    def test_all_symmetries(self):
        from itertools import permutations
        source=t.cube.WORDS
        orbits=set()
        for q in source:
            orbit={tuple(np.array((0,)+p)[q[list(ix)]]) for p in permutations([1,2,3])
                   for ix in permutations(range(3))}
            self.assertEqual({t.pattern(w) for w in orbit},{t.pattern(q)})
            orbits.add(frozenset(orbit))
        self.assertEqual(len(orbits),7)

    def test_two_shell_certificates(self):
        lo,hi=t.fixed_clock()
        free,unc=t.free_bound()
        self.assertTrue(0.70<lo<hi<0.71)
        self.assertGreater(free-unc,0.23)

    def test_direct_rational_inputs(self):
        d,_=t.masses()
        self.assertEqual(d[:3],c.D)
        self.assertEqual(len(d),5)

    def test_five_pair_directions(self):
        _,(p,u)=t.design()
        for m in [p,u]:
            close(np.array(t.NORMAL)@m,np.zeros(7),atol=0.)
        self.assertEqual(np.linalg.matrix_rank(np.c_[p,u]),4)

    def test_counting_and_coverage(self):
        self.assertEqual(len(self.records),1957)
        self.assertEqual(len({r['isotope'] for r in self.records}),1957)
        self.assertEqual(sum(r['stencil']=='h2' for r in self.records),1732)
        self.assertEqual(len(self.six),6)
        self.assertEqual(len(b.g.read(b.HERE/'transfer.csv')),46)

    def test_row_scores(self):
        rows=b.g.read(b.HERE/'scores.csv')
        for r in rows:
            if r['sample']=='step2':
                errors=[abs(float(a[r['model']])) for a in self.records if a['stencil']=='h2']
                self.assertAlmostEqual(float(r['MAE']),np.mean(errors))
                self.assertEqual(int(r['within1']),sum(x<=1 for x in errors))

    def test_common_training_band(self):
        fits=b.g.read(b.HERE/'fits.csv')
        row=next(r for r in fits if r['model']=='cubic' and r['band']=='10')
        actual=float(self.six[2]['cubic'])-float(self.six[3]['cubic'])+float(c.D[2])
        close(actual,float(row['extra1'])*float(self.d['cubic'][2]),atol=1e-10,rtol=0)
        self.assertTrue(0<actual<.001)


if __name__=='__main__':
    unittest.main()
