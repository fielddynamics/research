"""Independent algebraic explorations of plates 01–09; no physical calibration."""
import numpy as np
import pytest
from itertools import product, combinations
from scipy.linalg import eigh, null_space
from scipy.integrate import quad
from spatial_algebra import compact_loop, apply_realspace, polynomial_roots, D_r, N_r, H, W, S


def cycle(n):
    return np.roll(np.eye(n),1,axis=0)

@pytest.mark.parametrize('g',[.3,1.2])
def test_01_recursive_hub_response(g):
    """Eliminate five coupled child modules; compare full inverse and pole residue."""
    A=cycle(5)+cycle(5).T; z=3.7; v=np.ones(5)*g
    M=np.block([[np.zeros((1,1)),v[None,:]],[v[:,None],A]])
    assert np.isclose(np.linalg.inv(z*np.eye(6)-M)[0,0],1/(z-5*g*g/(z-2)))
    assert np.isclose(v@np.linalg.solve(z*np.eye(5)-A,v),5*g*g/(z-2))


def lens(d):
    return 0 if d>=2 else 2*np.arccos(d/2)-d*np.sqrt(4-d*d)/2

@pytest.mark.parametrize('r',[.4,1.,1.8])
def test_02_overlap_spectrum(r):
    """Compare disk Gram Fourier eigenvalues to direct diagonalization and positivity."""
    x=r*np.exp(2j*np.pi*np.arange(6)/6); C=np.array([[lens(abs(a-b)) for b in x] for a in x]); e=np.fft.fft(C[0]).real
    np.testing.assert_allclose(np.sort(e),np.linalg.eigvalsh(C),atol=1e-12)
    assert min(e)>0


def cube():
    v=np.array(list(product([-1,1],repeat=3))); A=(np.sum(v[:,None]!=v[None,:],axis=2)==1).astype(float); return v,A


def test_03_hidden_axial_observability():
    """A merged axial read loses one coordinate statically but dynamics recover it."""
    v,A=cube(); h=(np.eye(8)[0]-np.eye(8)[-1])/np.sqrt(2); P=np.eye(8)-np.outer(h,h)
    assert np.linalg.matrix_rank(P)==7
    assert np.linalg.matrix_rank(np.vstack([P,P@A]))==8
    assert np.isclose(np.linalg.norm(P@A@h)**2,3)

@pytest.mark.parametrize('n',[2,3,4,6])
def test_04_general_subdivision(n):
    """Arbitrary chain length: compare exact Chebyshev Schur map to explicit graph."""
    _,A=cube(); edges=np.argwhere(np.triu(A)>0); Hs=np.zeros((8+12*(n-1),)*2)
    for j,(u,v) in enumerate(edges):
        p=[u,*range(8+j*(n-1),8+(j+1)*(n-1)),v]
        for a,b in zip(p,p[1:]): Hs[a,b]=Hs[b,a]=1
    z=2.7; U=[1,z]
    for i in range(2,n): U.append(z*U[-1]-U[-2])
    K=z*np.eye(8)-Hs[:8,8:]@np.linalg.solve(z*np.eye(len(Hs)-8)-Hs[8:,8:],Hs[8:,:8])
    np.testing.assert_allclose(K,((z*U[n-1]-3*U[n-2])*np.eye(8)-A)/U[n-1],atol=1e-12)


def test_05_native_loop_interference():
    """Two overlapping native compact loops: coherent superposition retains eigenvalue."""
    omega=float(polynomial_roots(D_r-N_r)[0].real); a=compact_loop(1,omega,(0,1,2)); b=compact_loop(1,omega,(0,1,3)); keys=a.keys()|b.keys(); zero=np.zeros(36)
    c={k:a.get(k,zero)+1j*b.get(k,zero) for k in keys}; out=apply_realspace_complex(c)
    assert sum(np.linalg.norm(v-omega*c.get(k,zero))**2 for k,v in out.items())<1e-15
    assert sum(np.linalg.norm(v)**2 for v in c.values())>0


def apply_realspace_complex(c):
    a=apply_realspace({k:v.real for k,v in c.items()}); b=apply_realspace({k:v.imag for k,v in c.items()}); return {k:a[k]+1j*b[k] for k in a}

@pytest.mark.parametrize('d',[1,2,3,4])
def test_06_refinement_contrast_tree(d):
    """Orthogonal four-child contrasts at every parent reconstruct arbitrary leaf data."""
    n=4**d; rows=[np.ones(n)/np.sqrt(n)]; h=np.array([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])/2
    for level in range(d):
        size=4**(d-level); block=size//4
        for p in range(4**level):
            for r in h:
                x=np.zeros(n); x[p*size:(p+1)*size]=np.repeat(r,block)/np.sqrt(block); rows.append(x)
    Q=np.array(rows); np.testing.assert_allclose(Q@Q.T,np.eye(n),atol=1e-12)
    x=np.sin(np.arange(n)); np.testing.assert_allclose(Q.T@(Q@x),x,atol=1e-12)


def test_07_edge_hodge_operator():
    """Six-edge polar and axial sectors are complementary spectral projectors."""
    B=np.array([np.eye(4)[i]-np.eye(4)[j] for i,j in combinations(range(4),2)]).T
    D=B.T@S[:4]; C=np.array([np.cross(S[i],S[j]) for i,j in combinations(range(4),2)])
    np.testing.assert_allclose(B.T@B,D@D.T/4); np.testing.assert_allclose(D@D.T+C@C.T,16*np.eye(6))

@pytest.mark.parametrize('m',[1,2])
def test_08_phase_sensitive_read(m):
    """Equal intensity and energy, opposite current; bond coherence recovers winding."""
    x=np.exp(2j*np.pi*m*np.arange(6)/6)/np.sqrt(6); y=x.conj(); A=cycle(6)+cycle(6).T
    np.testing.assert_allclose(abs(x)**2,abs(y)**2); assert np.isclose(x.conj()@A@x,y.conj()@A@y)
    j=np.vdot(x,np.roll(x,-1)); assert np.isclose(j.imag,-np.vdot(y,np.roll(y,-1)).imag); assert np.isclose(np.angle(j),2*np.pi*m/6)


def test_09_triple_overlap_gram():
    """Independent vertical quadrature of triple disk intersection; compare inclusion-exclusion."""
    centers=np.array([[0,0],[1,0],[.5,np.sqrt(3)/2]])
    def width(x):
        h=np.sqrt(np.maximum(0,1-(x-centers[:,0])**2)); return max(0,min(centers[:,1]+h)-max(centers[:,1]-h))
    area=quad(width,0,1,epsabs=1e-10,points=[.5])[0]; assert np.isclose(area,(np.pi-np.sqrt(3))/2,atol=1e-9)
    C=np.full((3,3),lens(1)); np.fill_diagonal(C,np.pi); np.testing.assert_allclose(np.linalg.eigvalsh(C),[np.pi-lens(1)]*2+[np.pi+2*lens(1)])


def test_02_flower_signed_spectrum():
    """Native hopping is indefinite, unlike the disk Gram kernel."""
    np.testing.assert_allclose(np.linalg.eigvalsh(W),[-2/9,-2/9,3/9,7/9])
