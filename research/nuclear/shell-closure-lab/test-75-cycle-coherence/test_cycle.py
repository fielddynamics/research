"""Test 75. Coherent overlap of matched antipodal amplitudes."""
import csv
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
import unittest

import numpy as np
from scipy.linalg import expm
import sympy as s

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'test-64-core-energy'))
if not __debug__:
    raise RuntimeError("Enable assertions to run the Test 64 checks.")
with redirect_stdout(StringIO()):
    import walsh_exchange as graph


theta, r, j, phase = s.symbols("theta r j phase", real=True)
k = r+s.I*j
c, t = s.cos(theta), s.sin(theta)


def paths(preparation):
    odd = c-s.I*preparation*t
    core = preparation*c-s.I*t
    return (1+odd)/2, (1-odd)/2, core/s.sqrt(2)


def sq(x):
    return s.expand(x*s.conjugate(x))


def mean(x):
    return s.simplify(s.integrate(s.expand(x), (theta, 0, 2*s.pi))/(2*s.pi))


def gram(preparation):
    a,b,_ = paths(preparation)
    return s.Matrix([[mean(s.conjugate(x)*y) for y in (a,b)] for x in (a,b)])


class Cycle(unittest.TestCase):
    def test_01_reduced_generator_solves_initial_value_problem(self):
        a,b,z = paths(k)
        state = s.Matrix([(a+b)/s.sqrt(2),(a-b)/s.sqrt(2),z])
        op = graph.K.subs({graph.eps:0,graph.g:s.Rational(1,2)})
        self.assertEqual((s.I*state.diff(theta)-op*state).applyfunc(s.simplify),s.zeros(3,1))
        self.assertEqual(state.subs(theta,0),s.Matrix([1,1,k])/s.sqrt(2))

    def test_02_independent_15_site_matrix_exponential(self):
        for axis in range(3):
            e,o,z = [np.asarray(b[:,axis],float).ravel() for b in (graph.even,graph.odd,graph.core)]
            probe = np.stack(((e+o)/np.sqrt(2),(e-o)/np.sqrt(2),z))
            for strength in [0,1,-1,0.2+0.6j]:
                psi = (e+o+strength*z)/np.sqrt(2)
                for angle in [0.17,1.33,3.1,4.09]:
                    evolved = expm(-1j*graph.Hn*angle/2)@psi
                    expected = np.array([complex(x.subs(theta,angle)) for x in paths(strength)])
                    np.testing.assert_allclose(evolved,probe.T@expected,atol=2e-13,rtol=0)

    def test_03_total_norm_includes_occupied_core(self):
        self.assertEqual(s.trigsimp(sum(sq(x) for x in paths(k))),1+(r*r+j*j)/2)

    def test_04_hamiltonian_expectation_is_phase_independent(self):
        a,b,z = paths(k)
        state = s.Matrix([1,a-b,z*s.sqrt(2)])/s.sqrt(2)
        energy = (state.H*graph.K*state)[0]
        expected = graph.eps*(1+(r*r+j*j)/2)+2*graph.g*r
        self.assertEqual(s.trigsimp(s.expand(energy-expected)),0)

    def test_05_prepared_paths_in_quadrature_at_each_time(self):
        a,b,_ = paths(1)
        self.assertEqual(s.trigsimp(s.expand(s.conjugate(a)*b)),s.I*t/2)
        self.assertEqual(s.trigsimp(sq(a)+sq(b)),1)

    def test_06_general_complex_preparation_gram(self):
        h = r*r+j*j
        self.assertEqual(gram(k),s.Matrix([[3+h,1-h],[1-h,3+h]])/8)

    def test_07_all_unit_modulus_preparations_lose_average_cross_term(self):
        g = gram(k).subs({r:s.cos(phase),j:s.sin(phase)})
        self.assertEqual(g.applyfunc(s.trigsimp),s.eye(2)/2)

    def test_08_empty_core_interference_and_balanced_combiner(self):
        a,b,_ = paths(0)
        self.assertEqual(mean(2*a*b),s.Rational(1,4))
        self.assertEqual(mean(sq((a+b)/s.sqrt(2))),s.Rational(1,2))
        self.assertEqual(mean(sq((a-b)/s.sqrt(2))),s.Rational(1,4))
        self.assertEqual(s.trigsimp(sq(a+b)+sq(a-b)-2*(sq(a)+sq(b))),0)

    def test_09_fixed_phase_and_time_delay_are_different(self):
        a,b,_ = paths(1)
        self.assertEqual(mean(s.conjugate(a)*b*s.exp(s.I*phase)),0)
        delay = b.subs(theta,theta+phase)
        want = (1-s.cos(phase)+s.I*s.sin(phase))/4
        self.assertEqual(s.simplify(mean(s.conjugate(a)*delay)-want),0)

    def test_10_three_samples_are_exact_here_but_two_can_alias(self):
        a,b,_ = paths(k)
        z = s.conjugate(a)*b
        sample = sum(z.subs(theta,2*s.pi*i/3) for i in range(3))/3
        self.assertEqual(s.expand(sample-mean(z)),0)
        self.assertEqual(sum(z.subs(theta,i).subs({r:0,j:0}) for i in (0,s.pi))/2,0)
        self.assertEqual(mean(z.subs({r:0,j:0})),s.Rational(1,8))


def report():
    for label,h in [('prepared',1),('reversed',-1),('imaginary',s.I),
                    ('empty',0),('half',s.Rational(1,2)),('double',2)]:
        a,b,z = paths(h)
        g = gram(h)
        yield [label,g[0,0],g[1,1],mean(sq(z)),2*g[0,1],
               mean(sq(a+b)),mean(sq(a+b))/2]


if __name__=='__main__':
    if not unittest.main(exit=False).result.wasSuccessful():
        sys.exit(1)
    with (HERE/'cycle.csv').open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(['input','mean_A','mean_B','mean_core','mean_cross',
                         'mean_sum_squared','mean_balanced_plus'])
        writer.writerows(report())
