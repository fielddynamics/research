"""Test 79. Angular response of the relative Walsh turn."""
from pathlib import Path
import sys
import unittest
import sympy as sp

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0,str(LAB/'test-78-relative-turn'))
from test_relative import C, Zsin, plane, S
from test_joint import I, T, J, K, M, F, f, records, save

x,y = sp.symbols('x y',real=True)
alpha = 2*sp.pi/3
axis = plane*plane.T
sample = next(z for p,j,z in records if (p,j)==(1,1))
center = (I-axis)*T*sample
# The coefficients below follow from projecting the aligned sample onto the
# orthonormal plane. Recompute the power directly to check the angular law.
state = center-C*x/9-Zsin*sp.sqrt(3)*y/9
stored = sp.expand(state.dot(K*state))
mixed = sp.expand(state.dot(M*state))
D = sp.expand(stored.subs(y**2,1-x*x))
N = sp.expand(mixed.subs(y**2,1-x*x))
dc,first,second = F(152,45),F(8,27),F(26,135)


def at(poly,angle):
    return sp.simplify(poly.subs({x:sp.cos(angle),y:sp.sin(angle)}))


def orbit(load):
    return sp.Matrix.hstack(load,S*load,S.T*load)


class PhaseLaw(unittest.TestCase):
    def test_01_plane_storage_and_probe_compressions(self):
        self.assertEqual(plane.T*K*plane,sp.diag(F(14,15),F(1,2)))
        self.assertEqual(plane.T*M*plane,sp.diag(0,F(1,2)))

    def test_02_generator_interpolates_native_turn_on_six_coordinates(self):
        G = (S-S.T)/sp.sqrt(3)
        self.assertEqual(G.T,-G)
        self.assertEqual(G**3,-G)
        self.assertEqual(I+sp.sin(alpha)*G+(1-sp.cos(alpha))*(G**2),S)
        self.assertEqual(G*plane,plane*sp.Matrix([[0,-1],[1,0]]))

    def test_03_exact_three_samples_for_all_nonzero_pairs(self):
        for n in range(3):
            z = state.subs({x:sp.cos(n*alpha),y:sp.sin(n*alpha)})
            self.assertEqual(z,T*S**n*sample)
        active = [T*u for p,j,u in records if p and 0<j<4]
        self.assertEqual([active.count(T*S**n*sample) for n in range(3)],[3]*3)

    def test_04_zero_labels_and_completions_are_fixed_after_averaging(self):
        inactive = [u for p,j,u in records if p==0 or j in (0,4)]
        self.assertEqual(len(inactive),11)
        for u in inactive:
            self.assertEqual(S*T*u,T*u)
            self.assertEqual(K*S*u,K*u)

    def test_05_full_angular_law_from_independent_losses(self):
        self.assertEqual(sp.expand(state.dot(f)),(10-4*x)/3)
        self.assertEqual(sp.expand(state.dot(Zsin)),-8*sp.sqrt(3)*y/3)
        self.assertEqual(N,F(4,9)*(1-x**2))
        self.assertEqual(sp.expand(D+N-4+(10-4*x)**2/270),0)

    def test_06_harmonic_split_and_alias(self):
        self.assertEqual(sp.expand(D-dc-first*x-second*(2*x**2-1)),0)
        for k in range(3):
            self.assertEqual(sp.cos(k*alpha),sp.cos(2*k*alpha))
        self.assertEqual(F(3,2)*(first+second),F(11,15))
        self.assertNotEqual(at(D,sp.pi),dc-first-second)

    def test_07_exact_stored_and_mixed_at_grid_points(self):
        self.assertEqual([at(D,k*alpha) for k in range(3)],[F(58,15),F(47,15),F(47,15)])
        self.assertEqual([at(N,k*alpha) for k in range(3)],[0,F(1,3),F(1,3)])
        self.assertEqual(sum(at(D,k*alpha) for k in range(3))/3,dc)

    def test_08_bounds_for_the_continuous_interpolation(self):
        self.assertEqual(sp.solve(sp.diff(D,x),x),[-F(5,13)])
        self.assertGreater(sp.diff(D,x,2),0)
        self.assertGreater(D.subs(x,1),D.subs(x,-1))
        self.assertLess(D.subs(x,-F(5,13)),at(D,alpha))

    def test_09_static_read_cannot_resolve_reflection(self):
        self.assertEqual(J*state,state.subs(y,-y))
        self.assertEqual(stored.subs(y,-y),stored)
        self.assertEqual(mixed.subs(y,-y),mixed)

    def test_10_ordered_turns_recover_sign_using_both_readouts(self):
        # Difference of D+N at +120 and -120 degrees.
        zplus = -x/2-sp.sqrt(3)*y/2
        zminus = -x/2+sp.sqrt(3)*y/2
        diff = (D+N).subs(x,zplus)-(D+N).subs(x,zminus)
        self.assertEqual(sp.expand(diff+sp.sqrt(3)*y*(80+16*x)/270),0)
        self.assertGreater(80-16,0)


def report():
    for p,j,z in records:
        V = orbit(z)
        d = (V.T*K*V).diagonal()
        m = (V.T*M*V).diagonal()
        yield dict(parent=p,omitted=j,stored_0=str(d[0]),stored_plus=str(d[1]),
                   stored_minus=str(d[2]),mixed_0=str(m[0]),mixed_plus=str(m[1]),
                   mixed_minus=str(m[2]),ordered_difference=str(d[1]+m[1]-d[2]-m[2]))


if __name__=='__main__':
    if not unittest.main(exit=False).result.wasSuccessful():
        sys.exit(1)
    save(HERE/'angles.csv',list(report()))
