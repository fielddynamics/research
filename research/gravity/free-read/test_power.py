"""Study 13. Independent algebraic and numerical checks on power readings."""
import unittest
import numpy as np
import power as pw
import ring as r


class Power(unittest.TestCase):
    def test_commutator_transpose(self):
        for j in range(3):
            m = pw.moments(j,1009)
            signs = (-1)**np.arange(len(m))[:,None,None]
            self.assertFalse(((m-signs*m.transpose(0,2,1))%1009).any())

    def test_leibniz(self):
        for j in range(3):
            for n in (0,2,4,5,17,214,423,464):
                np.testing.assert_array_equal(pw.binomial(j,1009,n),pw.moments(j,1009)[n])

    def test_exact_spans(self):
        for p in (1009,1013):
            for j in range(3):
                self.assertEqual(pw.counts(j,p),[(231,464),(210,423)] if j else [(153,306),(136,273)])

    def test_hermitian_coordinates(self):
        A = r.samples(1,1,50)
        rng = np.random.default_rng(333)
        U = rng.normal(size=(21,21))+1j*rng.normal(size=(21,21))
        X = U+U.conj().T
        np.testing.assert_allclose(pw.design(A)@pw.pack(X),np.diag(A@X@A.conj().T),atol=1e-13)
        self.assertAlmostEqual(np.linalg.norm(pw.pack(X)),np.linalg.norm(X))

    def test_power_reconstruction(self):
        for j in (1,2):
            for n in (441,1764):
                data = pw.experiment(j,n)
                self.assertEqual(data['rank'],441)
                self.assertLess(data['coordinate_error'],1e-5)
                self.assertLess(data['product_relative_error'],1e-4)
                self.assertAlmostEqual(data['ratio'],5/9,places=4)

    def test_condition_improves(self):
        for j in (1,2):
            M = pw.design(r.samples(j,1,1764))
            self.assertLess(np.linalg.cond(M)*50,np.linalg.cond(M[:441]))

    def test_diagonal_spans(self):
        for p in (1009,1013):
            for j in range(3):
                D = np.diagonal(pw.moments(j,p),axis1=1,axis2=2)
                expected = range(4,45,2) if j else range(2,41,2)
                self.assertEqual(r.echelon(D.T,p),list(expected))

    def test_diagonal_average(self):
        # Orthogonal phase codes give an exact finite average in exact arithmetic.
        x = np.arange(1,22)/22
        A = r.samples(2,1,84)
        codes = np.fft.fft(np.eye(21))
        y = np.mean(abs(A@(x[:,None]*codes))**2,axis=1)
        np.testing.assert_allclose(y,abs(A)**2@x**2,atol=1e-14)
        np.testing.assert_allclose(np.linalg.lstsq(abs(A)**2,y,rcond=None)[0],x**2,atol=1e-12)

    def test_noisy_product(self):
        for j in (1,2):
            short = pw.noise_experiment(j,21,True)
            long = pw.noise_experiment(j,84,True)
            self.assertLess(long[1],short[1])
            self.assertLess(long[2],1e-3)
