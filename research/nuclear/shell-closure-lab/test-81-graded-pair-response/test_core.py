"""Use python -B -m unittest -v in this directory."""
import unittest
from itertools import product
from math import pi
import numpy as np
from scipy.linalg import expm
import sympy as sp
from core import (S, F, H4, I, J, P, D, C, R, Q, DC, CONTRAST, DETAIL, A, B,
                  graph, reductions, grade, orbit_rows, kron, ports)

pars = sp.symbols("o f a b u v w h g k", real=True)
o,f,a,b,u,v,w,h,g,k = pars
H = graph(*pars)
E, M, V, L = reductions(*pars)
W, depth, weight = orbit_rows()
basis = W.sum(axis=2)/np.sqrt(192)


def close(x,y):
    np.testing.assert_allclose(x,y,atol=3e-12,rtol=1e-12)


def sample():
    rng = np.random.default_rng(8101)
    for t in (0.02, 0.1, 0.47, 1., 2.9, 7.1):
        vals = rng.normal(size=10).tolist()
        U = expm(-1j*t*np.asarray(graph(*vals),float))
        yield vals, t, U


class CoreTests(unittest.TestCase):
    def test_frame(self):
        close(H4.T@H4,4*I)
        close(S@S.T,4*I-J)
        close(C.T@S,np.roll(S,1,axis=1))

    def test_full_reductions(self):
        for cols, mat in [(E,M),(V,sp.kronecker_product(L,sp.eye(3)))]:
            self.assertEqual(cols.T*cols,sp.eye(cols.cols))
            self.assertEqual((H*cols-cols*mat).applyfunc(sp.expand),sp.zeros(*cols.shape))
        self.assertEqual(E.T*V,sp.zeros(4,9))
        self.assertEqual(E[:,2:]*E[:,2:].T+V[:,3:]*V[:,3:].T,sp.diag(*([0]*7+[1]*8)))

    def test_vortex_secular_polynomial(self):
        z = sp.Symbol('z')
        rhs = (z-f)*(z-a)*(z-b)-2*g**2*(z-b)-2*k**2*(z-a)
        self.assertEqual(sp.expand((z*sp.eye(3)-L).det()-rhs),0)

    def test_odd_even_signed_incidence(self):
        for offset,gain,sign in [(7,g,1),(11,k,-1)]:
            hi, lo = (H[i:i+3,offset:offset+4] for i in (1,4))
            self.assertEqual(hi-lo,sign*gain*sp.Matrix(S.T))
            self.assertEqual(hi+lo,gain*sp.ones(3,4))
            self.assertEqual((hi-lo).T*(hi-lo)/2, gain**2*(4*sp.eye(4)-sp.ones(4))/2)
            self.assertEqual((hi+lo).T*(hi+lo)/2, 3*gain**2*sp.ones(4)/2)

    def test_exact_second_moment(self):
        self.assertEqual((H*H)[11:15,7:11], v*w*sp.ones(4)+2*g*k*(sp.ones(4)-sp.eye(4)))

    def test_finite_time_both_chambers(self):
        for vals,t,U in sample():
            _,m,_,l=reductions(*vals)
            e=expm(-1j*t*np.asarray(m,float))
            r=expm(-1j*t*np.asarray(l,float))
            for j,source in enumerate([A,B]):
                minus,plus=ports(U,source)
                close(minus,abs(r[0,j+1])**2*D)
                close(plus,abs(e[1,j+2])**2*P)
            close(B.T@U@A, e[3,2]*P+r[2,1]*D)

    def test_joint_detector_on_complex_correlated_inputs(self):
        rng=np.random.default_rng(8102)
        for vals,t,U in sample():
            m,p=ports(U)
            scale=(np.trace(m)/3*np.trace(p)).real
            self.assertGreater(scale,0)
            read=kron(I,m,p)/scale
            close(read,DETAIL[1])
            for j in range(12):
                x=CONTRAST@(rng.normal(size=64)+1j*rng.normal(size=64))
                close(x.conj()@read@x,np.linalg.norm(DETAIL[1]@x)**2)

    def test_no_read_at_zero_time(self):
        for power in ports(np.eye(15)):
            close(power,0)

    def test_symmetry_breaking_control(self):
        X=np.array(graph(*range(1,11)),float)
        X[1,7]=X[7,1]=0
        m,p=ports(X)
        self.assertGreater(np.linalg.norm(m-np.trace(m)*D/3),1)
        self.assertGreater(np.linalg.norm(p-np.trace(p)*P),1)

    def test_axial_hand_cannot_be_seen_by_power(self):
        x = S @ np.array([1,1j,0])
        self.assertAlmostEqual(abs(x.T@x),0)
        for _,_,U in sample():
            for m in ports(U):
                close(x.conj()@m@x,x@m@x.conj())

    def test_actual_quarter_and_leg_turns(self):
        # The axial rotoreflection and the leg rotation have different orders.
        for fn,n,tr in [(lambda x:(-x[1],x[0],-x[2]),4,0),
                        (lambda x:(x[2],x[0],x[1]),3,1)]:
            sites=list(map(tuple,np.vstack([[0]*3,F,S,-S])))
            perm=[sites.index(fn(x)) for x in sites]
            T=sp.eye(15)[:,perm]
            self.assertEqual(T*H,H*T)
            self.assertEqual(T**n,sp.eye(15))
            self.assertEqual(T[7:11,7:11].trace(),tr)


class HierarchyTests(unittest.TestCase):
    def test_orbit_isometry(self):
        close(basis.T@basis,np.eye(21))
        close(basis@basis.T,CONTRAST)
        close(R@basis,basis)

    def test_shuffled_two_cubes(self):
        # Regroup two 3-bit indices into three bit pairs, using the symplectic Walsh convention.
        pair=lambda x:sum((((x>>i)&1)+2*((x>>(i+3))&1))<<(2*i) for i in range(3))
        pi=[pair(i) for i in range(64)]
        H=kron(H4,H4,H4)[np.ix_(pi,pi)]
        close(H,[[(-1)**(((i&7)&(j>>3))^((i>>3)&(j&7))).bit_count()
                  for j in range(64)] for i in range(64)])
        for x in range(64):
            a,b=x&7,x>>3
            self.assertEqual(R[:,pair(x)].argmax(),pair(b+8*(a^b)))

    def test_depth_support_table(self):
        table=np.array([[sum((depth==j)&(weight==m)) for m in (1,2,3)] for j in (1,2,3)])
        close(table,[[1,0,0],[1,3,0],[1,6,9]])
        close(table.sum(0),[3,9,9])
        close(table.sum(1),[1,4,16])

    def test_trace_and_ranks(self):
        for s,rank in [(1,21),(0,17),(-1,21)]:
            G=grade(s)
            close(basis.T@G@basis,np.diag(np.where(depth==2,s,1)))
            close(np.trace(G),17+4*s)
            self.assertEqual(np.linalg.matrix_rank(G),rank)
            close(G@G,grade(s*s))

    def test_conditional_phase(self):
        gate=DETAIL[1]
        for phi in [0,pi/3,pi/2,pi]:
            z=np.exp(1j*phi)
            U=np.eye(64)+(z-1)*gate
            close(U.conj().T@U,np.eye(64))
            close(CONTRAST@U,grade(z))
            close(CONTRAST@U.real,grade(np.cos(phi)))
            close(np.linalg.det(basis.T@U@basis),z**4)

    def test_gain_determinant(self):
        for s in [-1,0,1]:
            for alpha in [0.00729735256,0.33,1.25]:
                h = basis.T@grade(s)@basis
                close(np.linalg.slogdet(expm(np.log(alpha)*h))[1],(17+4*s)*np.log(alpha))

    def test_minimal_pair_term(self):
        # All seven nonempty supports occur in the invariant subspace.
        rows=np.array(list(product([0,1],repeat=3))[1:])
        X=sp.Matrix(np.column_stack([np.ones(7,int),rows]))
        t=sp.Matrix(rows[:,1]*(1-rows[:,2]))
        self.assertEqual((X.rank(),X.row_join(t).rank()),(4,5))
        close(np.array(t).astype(int).ravel(),rows[:,1]-rows[:,1]*rows[:,2])
        close(DETAIL[1],kron(I,D,I)-kron(I,D,D))

    def test_empty_and_overlapping_controls(self):
        close(DETAIL[1]@DC,0)
        close(DETAIL[1]@kron(I,D,D),0)
        close(DETAIL[1]@kron(I,D,P),DETAIL[1])

    def test_parallel_gain_counterexample(self):
        r=sp.symbols('r')
        self.assertEqual(sp.prod(r**int(m) for m in weight),r**48)
        for t in [0.63,1j]:
            Z=kron(*([P+t*D]*3))
            close(basis.T@Z@basis,np.diag(t**weight))
            for s in [-1,0,1]:
                close(np.trace(grade(s)@Z),(2+s)*t+(6+3*s)*t**2+9*t**3)

    def test_spatial_cube_turn_is_different(self):
        c8=np.kron(np.eye(2),C)
        close(np.trace(kron(c8,c8)),4)
        close(np.trace(R),1)
        self.assertEqual(np.linalg.matrix_rank(np.eye(64)+kron(c8,c8)+kron(c8,c8).T),24)
