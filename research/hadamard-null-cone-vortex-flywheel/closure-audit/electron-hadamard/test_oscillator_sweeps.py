"""Exact checks plus a complex probe recovery control."""
from itertools import permutations,product
import unittest
import numpy as np
from numpy.testing import assert_array_equal as same
import oscillator_sweeps as o
from inventory_routes import cyclic_gram, cyclic_read, detector, index, routes


class Read(unittest.TestCase):
    def test_cube_edges(self):
        cube = np.array([[int((int(i)^int(j)).bit_count()==1)
                          for i in o.CORNERS] for j in o.CORNERS])
        same(cube,o.CUBE)

    def test_cube_spectrum(self):
        modes = o.walsh(8)[o.CORNERS]
        same(o.CUBE @ modes, modes*np.array([3-2*i.bit_count() for i in range(8)]))

    def test_polar_decomposition(self):
        same(o.R2@o.R2,4*o.I)
        same(o.M3@o.R2*2,o.h.F12)
        same(o.h.F12,2*o.J+4*o.I)
        same(o.H@o.M3@o.H,4*np.diag([3,-1,-1,-1]))

    def test_full_jacobian_polar_factor(self):
        # Positive but unequal slopes at the two chamber inputs.
        for r,s in [(2,5),(7,1),(1,1)]:
            d = np.kron([[0,r],[s,0]],o.M3/3)
            u = np.kron(o.X,o.R2/2)
            mag = np.kron(np.diag([s,r]),o.h.F12/12)
            np.testing.assert_allclose(u@mag,d,atol=1e-15)
            same(u.T@u,np.eye(8))
            self.assertGreater(np.linalg.eigvalsh(mag).min(),0)
            opposite = np.vstack([o.I,-o.I])
            same(u@opposite,-opposite@o.R2/2)
            left,_,right = np.linalg.svd(d)
            np.testing.assert_allclose(left@right,u,atol=5e-15)

    def test_clock_and_bit_order(self):
        same(o.clock_read(o.R2),o.H)
        self.assertFalse(np.array_equal(-o.GAUGE@o.R2@o.GAUGE,o.H))

    def test_six_sweep_orders(self):
        for order in permutations(range(3)):
            same(o.sweeps(o.H,order),o.H64)
        same(o.H64.T@o.H64,64*np.eye(64))

    def test_signed_and_absolute_bridges(self):
        for s,local in [(True,4*o.M3),(False,o.h.F12)]:
            op = (o.H64*o.bridge27(s))@o.H64
            same(op,o.tensor3(local,local,local))
            same(op@o.LIFT,o.LIFT@np.linalg.matrix_power(local,3))

    def test_sign_loses_analog_information(self):
        x = np.array(list(product([-1,1],repeat=4))) @ o.LIFT.T
        for signed in (False,True):
            y = o.spectral_tick(x,o.bridge27(signed))
            balanced = x.sum(axis=1)==0
            same(y[balanced],(-1 if signed else 1)*x[balanced])
            same(y[~balanced],np.sign(x[~balanced].sum(axis=1))[:,None]*np.ones((1,64)))

    def test_local_routes(self):
        direct = np.einsum('qi,ijk->qjk',o.H,o.h.A3)
        same(o.H@direct@o.H,16*o.factors3())

    def test_three_factor_spectrum(self):
        f = o.factors3()
        i,j,k = o.h.DIGITS.T
        same(o.response27(),f[k]@f[j]@f[i])

    def test_parseval(self):
        b = o.response27()
        same((b.transpose(0,2,1)@b).sum(axis=0),np.diag([729,27,27,27]))
        same(b[0],np.diag([27,1,1,1]))
        same(np.count_nonzero(b,axis=(0,1)),[1,27,27,27])

    def test_dark_exactly_aba(self):
        for (i,j,k),m in zip(o.h.DIGITS,o.response27()):
            self.assertEqual(not m.any(),bool(i==k and i and j and i!=j))

    def test_inventory_partition(self):
        rows = list(routes())
        same(sorted(index(pair) for r in rows for pair in r['orbit'].split()),range(1,64))
        for r in rows:
            self.assertEqual(r['phase']==0,r['ijk']==2)
            for pair in r['orbit'].split():
                i,j,k = o.h.DIGITS[index(pair)]
                self.assertEqual(r['depth'],3 if k else 2 if j else 1)
                self.assertEqual(r['phase']==0,len({i,j,k}-{0})==1)

    def test_single_order_and_reversal(self):
        m = detector([0],[1,0,0])
        self.assertEqual(np.linalg.matrix_rank(m),19)
        self.assertEqual([(r['trigram'],r['phase']) for r in routes() if not r['ijk']],
                         [('100',1),('100',2)])
        b = o.response27().reshape(4,4,4,4,4)
        same(b,b.transpose(2,1,0,4,3))

    def test_two_orders_suffice(self):
        for a,b in permutations(range(3),2):
            m = detector([a,b],[1,0,0])
            self.assertEqual(np.linalg.matrix_rank(m),21)

    def test_coherent_gram_all_probes(self):
        gram = cyclic_gram()
        same(gram,gram[:,0,0,None,None]*np.eye(3,dtype=int))
        same(sorted(gram[:,0,0]),[2]*6+[3]*2+[5]*6+[18]*7)

    def test_average_before_sweeps(self):
        z = o.h.HIST27.reshape(4,4,4,4,4)
        z = z+z.transpose(2,0,1,3,4)+z.transpose(1,2,0,3,4)
        y = (o.sweeps(o.H)@z.reshape(64,16)).reshape(64,4,4)
        b = o.response27().reshape(4,4,4,4,4)
        expected = b+b.transpose(2,0,1,3,4)+b.transpose(1,2,0,3,4)
        same(o.H@y@o.H,256*expected.reshape(64,4,4))

    def test_recovery(self):
        v = np.array([1+2j,-2j,3])
        m = cyclic_read(v)
        weights = cyclic_gram()[:,0,0]*np.vdot(v,v)/81**2
        inverse = m.conj().T/weights[:,None]
        np.testing.assert_allclose(inverse@m,np.eye(21),rtol=1e-13,atol=1e-14)
        self.assertAlmostEqual(np.linalg.cond(m),3.)
        self.assertEqual(np.linalg.matrix_rank(cyclic_read([0,0,0])),0)

    def test_trace_after_recovery(self):
        grades = np.array([r['depth'] for r in routes()])
        same(np.bincount(grades),[0,1,4,16])
        for s in (-1,0,1):
            self.assertEqual(np.where(grades==2,s,1).sum(),17+4*s)


    def test_full_ledger(self):
        from inventory_routes import measure, recover
        t = np.eye(4)[[0,2,3,1]]
        turn = o.tensor3(t,t,t)
        probe = np.array([1,1j,-2])
        y = np.stack([recover(*measure(x,probe),probe) for x in np.eye(64)])
        np.testing.assert_allclose(y,(np.eye(64)+turn+turn.T)/3,atol=1e-14)

    def test_lost_information(self):
        from inventory_routes import measure, recover
        x = np.eye(64)
        v = [0,1,0]
        dc,y = measure(x[1]-x[2],v)
        np.testing.assert_allclose(y,0,atol=1e-15)
        with self.assertRaises(ValueError):
            recover(dc,y,[0,0,0])


if __name__=='__main__':
    unittest.main()
