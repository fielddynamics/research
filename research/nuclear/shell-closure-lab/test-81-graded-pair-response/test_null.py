import unittest
import numpy as np
from scipy.linalg import expm
from core import (R, Q, CONTRAST, DETAIL, I, P, D, grade, kron, ports, A,
                  H4)
from null_bridge import embedding,blocks,transported
from test_core import H, E, V, k, L, a, f, close, sample
import sympy as sp


class NullTests(unittest.TestCase):
    def test_graded_isometry_all_three_choices(self):
        for h in (1,2,3):
            Z=embedding(h)
            close(Z.T@Z,192*np.eye(21))
            close(Z@Z.T,192*CONTRAST)
            for mask,sl in zip(DETAIL,[slice(0,1),slice(1,5),slice(5,21)]):
                close(Z[:,sl]@Z[:,sl].T,192*Q@mask)

    def test_frame_factorization(self):
        S=blocks()[1:5,1:5]
        close((S@np.diag([1,-2,-2,4])@S.T)[[0,2,1,3]],H4)

    def test_null_powers_and_support(self):
        N=blocks()-np.eye(21,dtype=int)
        self.assertEqual(np.count_nonzero(blocks()),91)
        self.assertEqual([np.linalg.matrix_rank(np.linalg.matrix_power(N,j))
                          for j in range(1,6)],[12,7,2,1,0])

    def test_four_block_preserves_determinant(self):
        x,y,z,w,t=sp.symbols('x y z w t')
        X=sp.Matrix([[x,y],[z,w]])
        A2=sp.Matrix([[1,0],[t,1]])
        Y=A2*X*A2.T
        self.assertEqual(sp.expand(Y.det()-X.det()),0)
        self.assertEqual(sp.kronecker_product(A2,A2)*sp.Matrix(list(X)),
                         sp.Matrix(list(Y)).applyfunc(sp.expand))

    def test_two_parameter_product_exact(self):
        s,t,h,l=sp.symbols('s t h l')
        def model(c,z):
            U=sp.Matrix([[1,0],[z,1]])
            N=sp.kronecker_product(U,U)
            return sp.diag(1,c*N,sp.kronecker_product(N,N))
        self.assertEqual((model(s,t)*model(h,l)-model(s*h,t+l)).applyfunc(sp.expand),
                         sp.zeros(21))

    def test_undo_shear_by_contrast_inverse(self):
        for anchor in (1,2,3):
            for t in (-1,0,1,2):
                for s in (-1,0,1):
                    M=transported(s,t,anchor)
                    close(M@transported(1,-t,anchor),grade(s))
                    close(np.trace(M),17+4*s)
                    close(M,grade(s)@transported(1,t,anchor))

    def test_anchor_dependence_of_full_shear(self):
        self.assertGreater(np.linalg.norm(transported(anchor=1)-transported(anchor=3)),1)
        close(transported(t=0,anchor=1),transported(t=0,anchor=3))

    def test_total_vs_spatial_inversion(self):
        # In row-major spinor coordinates spatial parity sends X to adj(X).
        parity=np.array([[0,0,0,1],[0,-1,0,0],[0,0,-1,0],[1,0,0,0]]) @ blocks()[1:5,1:5]
        self.assertEqual(1+np.trace(parity)+np.trace(kron(parity,parity)),1)
        Z=embedding()
        close((np.eye(64)-2*DETAIL[1])@Z[:,1:5],-Z[:,1:5])
        close(transported(-1,1), (np.eye(64)-2*DETAIL[1])@transported(1,1))

    def test_shear_is_not_lossless(self):
        phi=(1+np.sqrt(5))/2
        for s in (1,0,-1):
            close(np.linalg.norm(blocks(s),ord=2),phi**4)
            close(np.linalg.norm(blocks(s),ord='fro')**2,82+9*s*s)

    def test_commuting_sector_extension(self):
        # Extra interaction on two copies. Exact equality for arbitrary signed entries.
        scalar=E*E.T
        vector=V*V.T
        for m,r in ((scalar,sp.ones(4)/4),(vector,sp.eye(4)-sp.ones(4)/4)):
            self.assertEqual(m*m,m)
            self.assertEqual(m*H,H*m)
            self.assertEqual(m[:,7:11],sp.eye(15)[:,7:11]*r)
        self.assertEqual(scalar*vector,sp.zeros(15))

    def test_exact_graded_echo(self):
        scalar=np.asarray(E*E.T,float)
        vector=np.asarray(V*V.T,float)
        K=kron(vector,scalar)
        for _,_,U in sample():
            F=kron(U@A,U@A)
            z=np.exp(1j*0.81)
            kicked=F+(z-1)*K@F
            close(kicked,F@(np.eye(16)+(z-1)*kron(D,P)))
            close(kron(I,F.conj().T@kicked)@transported(),transported(z))

    def test_localized_kick_is_leaky(self):
        odd=np.zeros((15,15))
        odd[1:7,1:7]=np.kron([[1,-1],[-1,1]],np.eye(3))/2
        for _,_,U in sample():
            m,p=ports(U)
            eta=(np.trace(m)/3*np.trace(p)).real
            L0=kron(U@A,U@A)
            phase=np.exp(1j*1.2)
            y=L0+(phase-1)*kron(odd,abs(odd))@L0
            amp=L0.conj().T@y
            close(amp,np.eye(16)+(phase-1)*eta*kron(D,P))
            loss=y-L0@amp
            close(loss.conj().T@loss,abs(phase-1)**2*eta*(1-eta)*kron(D,P))

    def test_moment_obstruction(self):
        # Perfect A to odd core transfer needs equal first and second moments.
        self.assertEqual(L[0,0]-L[1,1],f-a)
        self.assertEqual(sp.expand(((L**2)[0,0]-(L**2)[1,1]).subs(f,a)),2*k**2)
