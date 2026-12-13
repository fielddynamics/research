"""Test 80. Matched full-cycle reads and a rigidity identity for arbitrary shift weights."""
from pathlib import Path
import sys
import unittest
import sympy as sp

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0,str(LAB/'test-75-cycle-coherence'))
sys.path.insert(0,str(LAB/'test-79-phase-spectrum'))
from test_spectrum import sample, orbit, S, K, F, records, save
from test_joint import unit,target
from test_cycle import gram, mean, sq, paths

V = orbit(sample)
G = V.T*K*V
roll = sp.eye(3)[:,[1,2,0]]
matrices = [roll.T**i*G*roll**i for i in range(3)]
avg = sum(matrices,sp.zeros(3))/3
difference = F(66,43)*avg-G-F(170,129)*sp.ones(3)
weights = {'prepared':gram(1),'empty':gram(0)}
error_constant = F(44,43)*2*G[1,1]


def score(matrix, strength, reverse=False):
    """Mean squared norm of K applied after combining two core paths."""
    j = 2 if reverse else 1
    return sp.trace(matrix.extract([0,j],[0,j])*weights[strength])


def report():
    for p,j,u in records:
        X = orbit(u)
        L = X.T*K*X
        d = L[0,0]
        for mode in weights:
            for rev in (False,True):
                response = score(L,mode,rev)/d
                yield dict(parent=p,omitted=j,preparation=mode,turn=-1 if rev else 1,
                           ratio=str(response),conditional_keV=float(unit*response),
                           error_eV=float(1000*unit*(response-target)) if j!=4 else '')


class Uniform(unittest.TestCase):
    def test_01_orbit_gram_alignment(self):
        self.assertEqual(G,sp.Matrix([[58,36,36],[36,47,37],[36,37,47]])/15)
        self.assertTrue(G.is_positive_definite)

    def test_02_orbit_gram_complete_coverage(self):
        counts = [0]*3
        for p,j,u in records:
            L = orbit(u).T*K*orbit(u)
            if p and 0<j<4:
                counts[matrices.index(L)] += 1
            else:
                self.assertEqual(L,L[0,0]*sp.ones(3))
        self.assertEqual(counts,[3,3,3])

    def test_03_integrate_both_matched_inputs_directly(self):
        for strength,k in [('prepared',1),('empty',0)]:
            a,b,_ = paths(k)
            for L in matrices:
                for rev in (False,True):
                    amps = sp.Matrix([a,0,b] if rev else [a,b,0])
                    self.assertEqual(mean((amps.H*L*amps)[0]),score(L,strength,rev))

    def test_04_cycle_mean_joint_passivity_before_storage(self):
        # Mean of (aI+bS)^*(aI+bS) is I for the prepared case.
        # For empty-core input the missing part is (I-S)^*(I-S)/8.
        I = sp.eye(64)
        for name,g in weights.items():
            joint = (g[0,0]+g[1,1])*I+g[0,1]*S+g[1,0]*S.T
            loss = sp.zeros(64) if name=='prepared' else (I-S).T*(I-S)/8
            self.assertEqual(I-joint,loss)

    def test_05_fixed_controls_keep_unit_ratio(self):
        fixed = [r for r in report() if r['omitted'] in (0,4) or r['parent']==0]
        self.assertEqual(len(fixed),44)
        self.assertEqual({r['ratio'] for r in fixed},{'1'})

    def test_06_aligned_ceiling_and_comparison(self):
        for rev in [False,True]:
            prepared = score(G,'prepared',rev)/G[0,0]
            empty = score(G,'empty',rev)/G[0,0]
            self.assertEqual(prepared,F(105,116))
            self.assertLess(empty,prepared)
            self.assertLess(prepared,target)

    def test_07_universal_difference_matrix(self):
        self.assertEqual(difference,sp.Matrix([[0,0,0],[0,11,-1],[0,-1,11]])/15)
        self.assertEqual(difference.eigenvals(),{0:1,F(2,3):1,F(4,5):1})
        self.assertEqual(difference.nullspace(),[sp.Matrix([1,0,0])])

    def test_08_arbitrary_complex_superposition_identity(self):
        a,b,c = sp.symbols('a b c',complex=True)
        h = sp.Matrix([a,b,c])
        left = (h.H*difference*h)[0]
        right = F(2,3)*(sq(b)+sq(c))+sq(b-c)/15
        self.assertEqual(sp.expand(left-right),0)

    def test_09_exact_cancellation_of_every_common_gain(self):
        d = G.diagonal()
        self.assertEqual(F(66,43)*sum(d)/3-d[0]-F(170,129),0)
        self.assertEqual(F(22,43)*(d[1]+d[2])+F(21,43)*d[0]+F(170,129),error_constant)

    def test_10_observable_slack_for_both_clock_preparations(self):
        for name,g in weights.items():
            for rev in [False,True]:
                energies = [score(L,name,rev) for L in matrices]
                residual = F(66,43)*sum(energies)/3-energies[0]-F(170,129)
                self.assertEqual(residual,F(11,15)*g[1,1])
                worst = max(abs(E/G[i,i]-target) for i,E in enumerate(energies))
                self.assertLessEqual(residual,error_constant*max(worst,abs(1-target)))


if __name__=='__main__':
    if not unittest.main(exit=False).result.wasSuccessful():
        sys.exit(1)
    save(HERE/'responses.csv',list(report()))
