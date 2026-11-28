"""Independent synthesis checks of the inherited linear cell.

Each function tests a distinct mathematical assertion; no physical outcome is
prescribed. Frequencies and times are dimensionless. Random preparations use
fixed seeds; exact integer/rational checks do not depend on tolerances.
"""
from itertools import permutations
import numpy as np
import sympy as sp
from scipy.linalg import expm
from native_h36 import native

H, O, S, signs, F, C, base, W = native()
I = np.eye(36)
B = I[:, O]


def order(chamber):
    """Pair addresses by opposite normals and corresponding lateral labels."""
    return [int(np.argmax(F[4*chamber+i][:, 3 if i == j else j-int(j>i)]))
            for i in range(4) for j in range(4)]


A, D = order(0), order(1)
U, V = I[:, A], I[:, D]
Q_port = V @ V.T - U @ U.T
# The original EM04 Q uses geometric triangle ownership, not port ownership.
Q = np.diag([0]+[-1]*16+[1]*16+[0]*3)
P = U @ V.T + V @ U.T + B @ np.diag([1,-1,-1,-1]) @ B.T


def test_01_independent_paired_block_reconstruction():
    """Rebuild all 1296 entries from the paired formula, not the tile algorithm."""
    L = np.kron(np.eye(4), np.eye(4)-np.ones((4,4)))
    N = np.zeros((16,16))
    for i in range(4):
        for k in range(4):
            if i != k:
                e = np.eye(4)[i]+np.eye(4)[k]
                N[4*i:4*i+4,4*k:4*k+4] = -np.outer(e,e)
    D1 = np.zeros((16,4)); D2 = np.zeros((16,4))
    D1[::5] = -np.column_stack([np.ones(4), S])
    D2[::5] = -np.column_stack([np.ones(4), -S])
    M = np.block([[L,N,D1],[N,L,D2],[D1.T,D2.T,np.zeros((4,4))]])
    K = np.column_stack([U,V,B])
    np.testing.assert_array_equal(K @ M @ K.T,H)
    assert np.count_nonzero(np.triu(H,1)) == 128


def test_02_full_symmetry_including_origin():
    """All 24 simultaneous face permutations, with the induced polar rotation."""
    for p in permutations(range(4)):
        g = np.zeros((16,16))
        for i in range(4):
            for j in range(4):
                g[4*p[i]+p[j],4*i+j] = 1
        R = S[list(p)].T @ S / 4
        T = U@g@U.T+V@g@V.T+B[:, :1]@B[:, :1].T+B[:,1:]@R@B[:,1:].T
        np.testing.assert_allclose(T@H@T.T,H,atol=1e-13)
    np.testing.assert_array_equal(P@H,H@P)
    assert np.trace(P) == -2


def test_03_exact_visible_chains_from_moments():
    """Compare full and reduced propagator moments through order 12, including mixed channels."""
    h0=np.array([[0,2*np.sqrt(2),0],[2*np.sqrt(2),-3,2*np.sqrt(3)],[0,2*np.sqrt(3),-3]])
    h1=np.array([[0,2*np.sqrt(2),0,0],[2*np.sqrt(2),-1,2*np.sqrt(2),0],[0,2*np.sqrt(2),-2,np.sqrt(2)],[0,0,np.sqrt(2),1]])
    # Scale to control roundoff in high powers.
    for k in range(13):
        actual=B.T@np.linalg.matrix_power(H/8,k)@B
        target=np.diag([np.linalg.matrix_power(h0/8,k)[0,0]]+[np.linalg.matrix_power(h1/8,k)[0,0]]*3)
        np.testing.assert_allclose(actual,target,atol=2e-13)


def test_04_exact_observer_nesting():
    """Compute Krylov ranks over rationals and prove invariant 21/10 dark spaces."""
    h=sp.Matrix(H); b=sp.Matrix(B.astype(int)); c=sp.Matrix(C)
    ro=sp.Matrix.vstack(*[b.T*h**k for k in range(5)])
    rf=sp.Matrix.vstack(*[c*h**k for k in range(7)])
    assert ro.rank()==15 and rf.rank()==26
    assert ro.col_join(ro*h).rank()==15
    assert rf.col_join(rf*h).rank()==26
    assert ro.col_join(rf).rank()==26


def test_05_resolvent_every_entry_at_complex_frequencies():
    """Test explicit transfer formula against numerical linear solves off real spectrum."""
    for l in [0.2+0.7j,-1.4+0.05j,4+2j]:
        d0=l**3+6*l**2-11*l-24; d1=l**4+2*l**3-19*l**2-4*l+32
        r=np.zeros((36,4),complex)
        r[O[0],0]=(l*l+6*l-3)/d0
        r[O[1:],1:]=np.eye(3)*(l**3+2*l*l-11*l+4)/d1
        for i in range(4):
            for j in range(4):
                k=4*i+j
                r[A[k],0]=r[D[k],0]=(-(l+3) if i==j else 2)/d0
                v=(-(l*l+l-4)*S[i] if i==j else (l-3)*S[i]-(l+1)*S[j])/d1
                r[A[k],1:]=v; r[D[k],1:]=-v
        np.testing.assert_allclose(np.linalg.solve(l*I-H,B),r,rtol=1e-11,atol=1e-12)


def test_06_static_response_and_first_dispersion():
    """Equal static Origin response does not imply equal dynamic response."""
    l=sp.symbols('l'); g0=(l*l+6*l-3)/(l**3+6*l*l-11*l-24);g1=(l**3+2*l*l-11*l+4)/(l**4+2*l**3-19*l*l-4*l+32)
    assert g0.subs(l,0)==g1.subs(l,0)==sp.Rational(1,8)
    # Derivative of resolvent is minus the squared resolvent; use pseudoinverse
    # because the zero eigenspace is invisible to B.
    hinv=np.linalg.pinv(H,hermitian=True)
    np.testing.assert_allclose(-B.T@hinv@B,np.eye(4)/8,atol=1e-12)
    np.testing.assert_allclose(-B.T@hinv@hinv@B,np.diag([float(sp.diff(g0,l).subs(l,0))]+[float(sp.diff(g1,l).subs(l,0))]*3),atol=1e-12)
    assert sp.diff(g0-g1,l).subs(l,0)!=0


def test_07_dark_exchange_doublets_and_dephasing():
    """Verify Q maps all five zero modes onto energy two, with no static read."""
    h=sp.Matrix(H); q=sp.Matrix(Q.astype(int)); eye=sp.eye(36)
    z=sp.Matrix.hstack(*h.nullspace()); w=sp.Matrix.hstack(*(h-2*eye).nullspace())
    assert z.cols==w.cols==5 and (h-2*eye)*q*z==sp.zeros(36,5)
    assert q*q*z==z and z.T*q*z==w.T*q*w==sp.zeros(5)
    assert sp.Matrix(C)*z==sp.Matrix(C)*w==sp.zeros(8,5)
    vals,vec=np.linalg.eigh(H); groups=np.split(np.arange(36),np.where(np.diff(vals)>1e-8)[0]+1)
    for g in groups:
        np.testing.assert_allclose(vec[:,g].T@Q@vec[:,g],0,atol=2e-13)
    u=np.asarray(z[:,0],float).ravel();u/=np.linalg.norm(u); initial=(u+Q@u)/np.sqrt(2)
    for t in [0,.3,np.pi/4,np.pi/2,2.1]:
        state=expm(-1j*t*H)@initial
        np.testing.assert_allclose([np.vdot(state,Q@state),np.vdot(state,H@state),np.vdot(state,state)],[np.cos(2*t),1,1],atol=2e-13)


def test_08_slow_beat_is_actual_bilinear_not_norm():
    """Prepare two native eigenmodes and compare polar beat to full evolution."""
    e,v=np.linalg.eigh(H)
    def mode(target,coord):
        sub=v[:,abs(e-target)<1e-6]; q=sub@sub.T@I[:,coord]; return q/np.linalg.norm(q)
    s=mode(-1.3809919151056524,O[0]); p=mode(-1.3740518372603794,O[1])
    es=s@H@s; ep=p@H@p; state=(s+p)/np.sqrt(2); amp=s[O[0]]*p[O[1]]
    period=2*np.pi/abs(es-ep); coeff=v.T@state
    for t in np.linspace(0,period,9):
        x=v@(np.exp(-1j*e*t)*coeff); a,b=x[O[0]],x[O[1:]]
        np.testing.assert_allclose(2*np.real(a.conjugate()*b),[amp*np.cos((ep-es)*t),0,0],atol=3e-11)
        np.testing.assert_allclose(abs(a)**2+np.vdot(b,b).real,(s[O[0]]**2+p[O[1]]**2)/2,atol=3e-11)


def test_09_two_cell_leading_origin_transfer():
    """Full and filtered Flower kernels share the central entry, not all later propagation."""
    w=np.array([1,1,1,6]); wc=np.outer(w,w)/54
    for i in range(4):
        T=np.outer(np.r_[1,-S[i]],np.r_[1,S[i]])
        for kernel in (W,wc):
            cross=-F[i]@kernel@F[i+4].T
            h=np.block([[H,cross],[cross.T,H]])
            for k in (1,2): np.testing.assert_allclose(np.linalg.matrix_power(h,k)[np.ix_(np.array(O)+36,O)],0,atol=1e-13)
            np.testing.assert_allclose(np.linalg.matrix_power(h,3)[np.ix_(np.array(O)+36,O)],-kernel[3,3]*T,atol=1e-13)
        assert not np.allclose(W,wc)


def test_10_polar_axial_covariance_and_capacity():
    """Under proper/improper orthogonal transformations the polar and axial reads differ."""
    a=0.6+0.2j;b=np.array([.3+.5j,-.1+.2j,.7-.4j]); n=abs(a)**2+np.vdot(b,b).real
    def reads(b):return 2*np.real(a.conjugate()*b),(-1j*np.cross(b.conj(),b)).real
    polar,axial=reads(b)
    for R in [np.diag([-1,1,1]),np.array([[0,1,0],[0,0,1],[1,0,0]])]:
        p,c=reads(R@b);np.testing.assert_allclose(p,R@polar);np.testing.assert_allclose(c,np.linalg.det(R)*R@axial)
    np.testing.assert_allclose(polar@axial,0,atol=1e-14)
    assert np.dot(polar,polar)+np.dot(axial,axial)<=n*n+1e-14


def test_11_port_side_versus_geometric_chamber_ownership():
    """The eight central tiles change sign convention; dark doublets do not."""
    assert set(np.flatnonzero(np.diag(Q-Q_port))) == set(base)
    for i in range(4):
        assert A[5*i] in range(17,33) and D[5*i] in range(1,17)
    h=sp.Matrix(H); q=sp.Matrix(Q.astype(int)); qp=sp.Matrix(Q_port.astype(int))
    z=sp.Matrix.hstack(*h.nullspace()); w=sp.Matrix.hstack(*(h-2*sp.eye(36)).nullspace())
    for basis in (z,w):
        assert (q-qp)*basis == sp.zeros(36,5)
    assert (h-2*sp.eye(36))*qp*z==sp.zeros(36,5)
    assert qp*qp*z==z
    vals,vec=np.linalg.eigh(H); groups=np.split(np.arange(36),np.where(np.diff(vals)>1e-8)[0]+1)
    for g in groups:
        np.testing.assert_allclose(vec[:,g].T@Q_port@vec[:,g],0,atol=2e-13)
