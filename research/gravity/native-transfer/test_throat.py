"""Exact tests for a collective flywheel, a single vertex and a measured outlet."""
import unittest
import sympy as s
import throat as t
from throat import H,H0,V,C,v,w,A,B,P,central,force,state,norm,inner,I,R


class Throat(unittest.TestCase):
    def test_31_one_interface(self):
        self.assertEqual(sum(x!=0 for x in C),48)
        self.assertEqual(C,-t.read.T*t.rev*t.read)
        self.assertEqual(C.rank(),12)
        self.assertEqual(t.LA.T*H0*t.LB,s.zeros(16))

    def test_32_only_inner_route(self):
        # Keep every linear bond except direct lateral-to-lateral contact.
        hcut = H+A*t.rev*B.T+B*t.rev*A.T
        for mat in [t.m.VB,t.m.VA]:
            x = s.Matrix(mat)
            self.assertEqual(hcut*x,x)
            self.assertEqual(H0*x,x)
            self.assertEqual(central*x,s.zeros(36,5))
            self.assertEqual(P*x,s.zeros(36,5))

    def test_33_empty_partner(self):
        self.assertEqual(V*v,w)
        self.assertEqual(V*w,v)
        self.assertEqual(t.gain(t.overlap(v)),0)
        self.assertEqual((H0+t.gain(t.overlap(v))*V-I*t.gamma*P)*v,v)

    def test_34_driven_eight(self):
        self.assertEqual(((2*s.eye(36)-H+I*t.gamma*P)*state-force).expand(),s.zeros(36,1))
        self.assertEqual(state[t.m.O,:],s.zeros(4,1))
        self.assertEqual(P*P,P)
        self.assertEqual(((P-central)*state).expand(),s.zeros(36,1))
        self.assertEqual(list(t.ring_inflows()),[R(3,20)]*8)
        self.assertEqual(t.core_moment().norm(),R(8,15))

    def test_35_cut_balance(self):
        self.assertEqual(t.outlet(state)/norm,R(6,5))
        self.assertEqual(sum(t.ring_inflows()),t.outlet(state)/norm)
        self.assertEqual(2*s.im(inner(state,force)),t.outlet(state))
        self.assertEqual(central*force,s.zeros(36,1))

    def test_36_operating_point(self):
        self.assertEqual(t.overlap(state)/norm,R(611,480))
        self.assertEqual(t.drive_squared,R(7080,47047))
        self.assertEqual(t.gain(t.drive_squared*t.overlap(state)/norm),1)
        self.assertEqual(t.drive_squared*t.outlet(state)/norm,R(8496,47047))

    def test_37_exact_superposition(self):
        # Arbitrary relative background phase. Common contrast phase removed.
        a,b,r,j = s.symbols('a b r j',real=True)
        y = a*v-I*b*w
        z = (r+I*j)*state+y
        self.assertEqual(t.overlap(z),(r*r+j*j)*t.overlap(state))
        self.assertEqual(t.outlet(z),(r*r+j*j)*t.outlet(state))
        self.assertEqual(central*y,s.zeros(36,1))
        self.assertEqual(t.LA.T*y,-I*b*t.LA.T*w)
        self.assertEqual(inner(t.LA.T*state,t.LA.T*w),0)
        self.assertEqual(inner(t.LB.T*state,t.LB.T*v),0)

    def test_38_vertex_rate(self):
        a,b = s.symbols('a b',real=True)
        y = a*v-I*b*w
        chi = inner(t.LA.T*y,C*t.LB.T*y)
        self.assertEqual(chi,6*I*a*b)
        self.assertEqual(2*s.im(chi),12*a*b)
        self.assertEqual(t.outlet(y),0)
