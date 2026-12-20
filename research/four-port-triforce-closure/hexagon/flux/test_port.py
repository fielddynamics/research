"""Thirty exact tests. Run python -m unittest -v test_port from this folder."""
import unittest
import sympy as s
from port import (A, B, D, I, J, R, SA, SB, U, labels, local_series,
                  power, readings, response, seed, spring)

p, q, r = s.symbols("p q r", real=True)
h = s.symbols("h", real=True)
x = s.Matrix([p, q, r])
y = D*x


class Geometry(unittest.TestCase):
    def test_01_regular_hexagon(self):
        self.assertEqual(D*D.T, s.Matrix(6, 6, lambda i,j:
                         2*s.cos((i-j)*s.pi/3)))

    def test_02_uniform_offset_is_invisible(self):
        self.assertEqual(D.nullspace(), [s.ones(3,1)])
        self.assertEqual(D.T*D, 6*s.eye(3)-2*s.ones(3))

    def test_03_pairing_involutions(self):
        for lift, swap in [(A,SA),(B,SB)]:
            self.assertEqual(lift.T*lift, 2*s.eye(3))
            self.assertEqual(swap*lift, lift)
            self.assertEqual(swap.T*swap, I)
            self.assertEqual(swap**2, I)

    def test_04_two_opposite_three_cycles(self):
        self.assertEqual(U**3, I)
        self.assertEqual(U[:,::2], (R**4)[:,::2])
        self.assertEqual(U[:,1::2], (R**2)[:,1::2])
        t = s.Symbol("t")
        self.assertEqual(s.factor(U.charpoly(t).as_expr()),
                         (t-1)**2*(t**2+t+1)**2)

    def test_05_midcycle_escape_from_initial_plane(self):
        self.assertEqual(D.row_join(U*D).rank(), 4)
        self.assertEqual((I+U+U**2)*D, s.zeros(6,3))

    def test_06_face_exchange_reverses_time(self):
        self.assertEqual(J*U*J, U.T)
        self.assertEqual(U**2*D, -J*U*D)

    def test_07_face_averages(self):
        H = (3*s.eye(3)-s.ones(3))/2
        for n,(a,b) in enumerate(((1,-1),(-1,0),(0,1))):
            self.assertEqual(A.T*U**n*D/2, a*H)
            self.assertEqual(B.T*U**n*D/2, b*H)

    def test_08_global_exchange_readout(self):
        for n,target in enumerate((13,19,19)):
            F = U**n*D
            self.assertEqual(4*F.T*J*F, (target-17)*F.T*F)


class TravelingWaves(unittest.TestCase):
    def test_09_incident_wave_is_the_partner_output(self):
        for swap, partner in [(SB,[1,0,3,2,5,4]),(SA,[5,2,1,4,3,0])]:
            for i,k in enumerate(partner):
                self.assertEqual(swap.row(k), I.row(i))

    def test_10_all_six_physical_sites(self):
        expected = [[13,17,21,13],[21,17,13,21],[17,None,17,17],
                    [17,None,17,17],[21,17,13,21],[13,17,21,13]]
        for site,row in enumerate(expected):
            with self.subTest(site=site):
                self.assertEqual(readings(site),row)

    def test_11_changing_last_face(self):
        for site in range(6):
            self.assertEqual(readings(site,first=SB,last=SA),
                             readings((site+3)%6))

    def test_12_balanced_port_candidates_without_cycle_fit(self):
        # Independent compressed amplitude and stiffness from the v4 model.
        m = s.diag(45,11,11)/81
        k = s.diag(0,0,2)/3
        for swap, expected in [(SB,[0]),(SA,[3])]:
            found = [j for j in range(6)
                     if (swap*D*m*s.ones(3,1))[j]==0
                     and (D*k*s.ones(3,1))[j]==0]
            self.assertEqual(found,expected)
            self.assertIn(1,labels[found[0]])

    def test_13_symbolic_middle_balance_and_endpoints(self):
        pairs = local_series(start=y)
        self.assertEqual(pairs[1], (p-r,r-p))
        self.assertEqual(s.simplify(response(*pairs[1])),17)
        self.assertEqual(s.cancel(response(*pairs[0])+response(*pairs[2])),34)

    def test_14_dark_before_cancellation(self):
        self.assertIsNone(response(0,0))
        self.assertIsNone(readings(start=D*s.Matrix([2,5,2]))[1])
        self.assertEqual(readings(start=D*s.ones(3,1)),[None]*4)

    def test_15_complex_power_and_direction_reversal(self):
        a,b = 2+s.I, 1-3*s.I
        self.assertEqual(response(a,b)+response(b,a),34)
        self.assertEqual(response(a,b),response(s.I*a,-b))
        self.assertEqual(response(a,b),s.Rational(47,3))

    def test_16_complex_pressure_flow_identity(self):
        u,v,w,t = s.symbols("u v w t",real=True)
        a,b = u+s.I*v, w+s.I*t
        pressure, flow = a+b,a-b
        self.assertEqual(s.expand(s.re(pressure*s.conjugate(flow))
                                  -power(a)+power(b)),0)
        self.assertEqual(s.expand(power(pressure)+power(flow)
                                  -2*(power(a)+power(b))),0)

    def test_17_chamber_wave_basis_matters(self):
        # Common/difference modes of two chamber waves vs traveling-wave bias.
        waves = local_series()
        self.assertEqual([response(a+b,a-b) for a,b in waves],[17,13,17,17])
        self.assertEqual([response(a,b) for a,b in waves],[13,17,21,13])

    def test_18_opposite_signed_flux_at_partner_site(self):
        for site in (0,2,4):
            for a,b in zip(readings(site),readings(site+1)):
                self.assertTrue((a is None and b is None) or a+b==34)

    def test_19_energy_per_site_over_cycle(self):
        # True on the initial difference plane, even with complex drives.
        for j in range(6):
            H = I[:,j]*I[j,:]
            net = sum(((U**n).T*(SB.T*H*SB-H)*U**n
                       for n in range(3)),s.zeros(6))
            self.assertEqual(D.T*net*D,s.zeros(3))

    def test_20_alternate_seed_orientation(self):
        self.assertEqual(readings(start=D*s.Matrix([1,1,0])),[21,17,13,21])
        self.assertEqual(readings(start=D*s.Matrix([1,0,1])),[17,None,17,17])


class PhysicalPerturbations(unittest.TestCase):
    def test_21_phase_only_reciprocal_pairs(self):
        # Each orbit visits every A and B link once.
        a,b,c,d,e,f = s.symbols("a b c d e f")
        V = s.diag(d,d,e,e,f,f)*SB*s.diag(a,b,b,c,c,a)*SA
        self.assertEqual(V**3, a*b*c*d*e*f*I)

    def test_22_phase_delays_preserve_power_sequence(self):
        first = s.diag(1,s.I,s.I,-1,-1,1)*SA
        last = s.diag(-s.I,-s.I,1,1,1,1)*SB
        self.assertEqual(readings(first=first,last=last),[13,17,21,13])
        self.assertEqual((last*first)**3,-I)

    def test_23_loss_before_receiver(self):
        self.assertEqual(readings(first=SA/2),[13,17,21,13])
        self.assertEqual((SB*SA/2)**3,I/8)

    def test_24_loss_at_receiver(self):
        g = s.symbols("g",positive=True)
        row = readings(last=g*SB)
        self.assertEqual(s.cancel(row[1]-17-4*(1-g*g)/(1+g*g)),0)
        self.assertEqual(readings(last=SB/2),[13,s.Rational(97,5),21,13])

    def test_25_nonreciprocal_phase_splits_return(self):
        V = s.diag(s.I,1,1,1,1,1)*U
        self.assertEqual(V**3,s.diag(s.I,1,s.I,1,s.I,1))
        self.assertNotEqual(V**3*seed,seed)

    def test_26_spring_is_unitary_for_real_frequency(self):
        for swap in (SA,SB):
            W = spring(swap,h)
            self.assertEqual((W.H*W-I).applyfunc(s.cancel),s.zeros(6))
            self.assertEqual(W.subs(h,0),swap)

    def test_27_spring_modal_scattering(self):
        for swap in (SA,SB):
            W = spring(swap,h)
            rho = (s.I*h-1)/(s.I*h+1)
            self.assertEqual((W*(I+swap)-(I+swap)).applyfunc(s.cancel),s.zeros(6))
            self.assertEqual(((W-rho*I)*(I-swap)).applyfunc(s.cancel),s.zeros(6))

    def test_28_frequency_detunes_first_two_readings(self):
        A1,B1 = spring(SA,h),spring(SB,h)
        v0 = (B1.H*seed)[0]
        v1 = (A1*seed)[0]
        w1 = (B1*A1*seed)[0]
        self.assertEqual(s.cancel(response(v0,seed[0])-13-8*h*h/(1+2*h*h)),0)
        self.assertEqual(s.cancel(response(v1,w1)-17+
                                  4*h*h/((h*h+2)*(2*h*h+1))),0)

    def test_29_half_power_frequency_breaks_closure(self):
        S,T = spring(SA,1),spring(SB,1)
        self.assertNotEqual((T*S)**3,I)
        self.assertNotEqual(((T*S)**3*seed).row_join(seed).rank(),1)
        self.assertNotEqual(readings(first=S,last=T)[0],readings(first=S,last=T)[3])

    def test_30_no_finite_positive_frequency_full_state_identity(self):
        S,T = spring(SA,h),spring(SB,h)
        V = T*S
        alt = s.Matrix([1,-1]*3)
        rho = (s.I*h-1)/(s.I*h+1)
        self.assertEqual((V*alt-rho**2*alt).applyfunc(s.cancel),s.zeros(6,1))
        # Direct certificate: every entry of (1+ih)^6*(V^3-I) must vanish.
        N = (s.I*h*I+SB)*(s.I*h*I+SA)
        # Component 1 starts at zero. Any nonzero value rules out return
        # even up to an arbitrary common complex factor for the seed.
        self.assertEqual(seed[1],0)
        self.assertEqual(s.factor((N**3*seed)[1]), -h**2*(3*h**2+2))
        residual = N**3-(1+s.I*h)**6*I
        polys = [s.Poly(v,h,extension=s.I) for v in residual]
        gcd = polys[0]
        for poly in polys[1:]:
            gcd = gcd.gcd(poly)
        self.assertEqual(gcd.monic().as_expr(),h)
