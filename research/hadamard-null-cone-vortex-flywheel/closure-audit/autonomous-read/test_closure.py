"""Regression checks and exact matrix certificates for the native read."""
import unittest

import numpy as np
import sympy as sp

import closure as c
import experiment


def rational(x):
    return sp.Matrix(x).applyfunc(lambda z: sp.Rational(str(z)))


def swap23():
    """Reflection applied to both chambers with the centre fixed."""
    corner = [0, 1, 3, 2]
    perm = list(range(33))
    for (s,i,j), k in c.model.outer.items():
        perm[k] = c.model.outer[s,corner[i],corner[j]]
    for (s,i), k in c.model.inner.items():
        perm[k] = c.model.inner[s,corner[i]]
    return perm


class TestOperator(unittest.TestCase):
    def test_encoding_and_initial_probe(self):
        E = sp.Matrix(c.CODE)
        self.assertEqual(E.T*E, sp.eye(22))
        C = rational(c.C)
        a = C.T.inv()[:,12]
        self.assertEqual(a.T*C, sp.eye(16)[12,:])
        np.testing.assert_allclose(c.PROBE, np.array(a,float).ravel())
        # -i g e12 has no retained coordinate.
        self.assertTrue((E.T*sp.eye(32)[:,28]).is_zero_matrix)
        self.assertEqual(sp.Matrix(c.LEDGER)*sp.Matrix(c.LEDGER).T,
                         sp.diag(64,*([192]*21)))

    def test_prescribed_control(self):
        T = sp.Matrix(c.TURN)[1:,1:]
        P = sp.diag(*[int(k in c.VISIBLE) for k in range(1,22)])
        self.assertEqual(T**3,sp.eye(21))
        stack = sp.Matrix.vstack(P, P*T, P*T**2)
        self.assertEqual([stack[:21*k,:].rank() for k in (1,2,3)], [17,20,21])
        self.assertEqual(((P*T)**3).rank(),12)
        self.assertEqual((stack.T*stack).inv()*stack.T*stack,sp.eye(21))

    def test_reflection_forbids_both_turns(self):
        perm = swap23()
        Q = sp.eye(33)[:,perm]
        for op in (c.model.H0,c.model.V):
            X = rational(op)
            self.assertEqual(Q*X,X*Q)
        b = next(c.cases())[1]
        self.assertEqual(set(b),{0,1})
        x = c.LEDGER@b
        self.assertEqual(x.tolist(),[16,48]+[0]*20)
        a = rational(c.C).T.inv()[:,12]
        self.assertEqual(Q.extract(c.A,c.A)*a,a)
        E = sp.Matrix(c.CODE)
        QB = Q.extract(c.B,c.B)
        self.assertEqual(sp.diag(QB,QB)*E*sp.Matrix(x),E*sp.Matrix(x))
        # Both visible target slots are in the swapped pair.
        self.assertTrue({2,3}.issubset(c.VISIBLE))
        self.assertEqual(perm[c.B[1]], c.B[2])
        self.assertEqual((c.TURN@x)[2:4].tolist(),[48,0])
        self.assertEqual((c.TURN.T@x)[2:4].tolist(),[0,48])
        self.assertEqual(np.argmax(c.CODE[:,2]),1)
        self.assertEqual(np.argmax(c.CODE[:,3]),2)

    def test_exact_derivative_rank(self):
        H, E = rational(c.HB), sp.Matrix(c.CODE)
        J = sp.kronecker_product(sp.Matrix([[0,1],[-1,0]]), H)
        K = E[:,c.VISIBLE].T*J*E
        D = K[:,c.HIDDEN]
        self.assertEqual(D.T*D,sp.diag(2,1,2,2))
        self.assertTrue(D[0,:].is_zero_matrix)
        measure = sp.eye(22)[c.VISIBLE,:]
        self.assertEqual(measure.rank(),18)
        self.assertEqual(measure.col_join(K).rank(),22)
        # No internal site-to-site evolution leaves all four contrasts hidden.
        self.assertEqual(measure.col_join(sp.zeros(18,22)).rank(),18)
        np.testing.assert_array_equal(np.array(D,float),c.D)

    def test_gain_cancels_in_ratio(self):
        rng = np.random.default_rng(8104)
        for _ in range(20):
            record = rng.normal(size=22)
            record[0] = rng.uniform(0.01,64)
            y,dy = c.analytic_read(c.prepare(record))
            np.testing.assert_allclose(c.decode(y,dy+5.9*y),record,atol=1e-10,rtol=0)

    def test_empty_is_outside_inverse(self):
        with self.assertRaises(ValueError):
            c.decode(np.zeros(18),np.zeros(18))

    def test_one_snapshot_collision(self):
        observations = []
        for _,b in list(c.cases())[:4]:
            x = c.LEDGER@b
            y,dy = c.analytic_read(c.prepare(x))
            observations.append(y)
            np.testing.assert_allclose(c.decode(y,dy),x,atol=1e-10)
        np.testing.assert_allclose(observations,[observations[0]]*4,atol=1e-10)

    def test_native_reflection_trajectory(self):
        x = c.LEDGER@next(c.cases())[1]
        traj = c.evolve(c.prepare(x),np.linspace(0,1,101))
        np.testing.assert_allclose(traj,traj[:,swap23()],atol=1e-9,rtol=0)
        for p in traj:
            y = c.observe(p[c.LOCAL],c.model.rhs(p)[c.A])
            self.assertAlmostEqual(y[1],y[2],places=9)

    def test_numerical_experiment(self):
        rows = experiment.run()
        self.assertEqual(len(rows),197*3)
        report = experiment.summarize(rows)
        for group in report.values():
            self.assertLess(group['exact']['max'],1e-9)
            self.assertLess(group['energy_drift']['max'],1e-8)
            self.assertLess(group['norm_drift']['max'],1e-8)
            self.assertLess(group['tolerance_change']['max'],1e-4)
            self.assertEqual(group['response3']['below_half'],197)
            self.assertEqual(group['local5']['below_half'],197)
        self.assertLess(report['0.001']['local3']['below_half'],197)
        self.assertEqual(report['0.001']['local3_corrected']['below_half'],197)
        self.assertLess(report['0.0005']['noise_1e-08']['below_half'],197)


if __name__ == '__main__':
    unittest.main(verbosity=2)
