"""BdG checks on the two nonuniform branches. See MODES17.md."""
import numpy as np
from scipy.linalg import eigvals, eigvalsh, block_diag, solve
from pattern17 import matrix, background
from vortex17 import carrier, tangent
from acoustic import H, zero


def pattern():
    u,mu,L,D=background(6.)
    B0=matrix().real+L
    A0=B0+D
    assert np.linalg.norm(B0@u)<1e-11
    assert eigvalsh(B0)[0]<-.06 and eigvalsh(A0)[0]<-.01
    hess=np.sort(abs(np.r_[eigvalsh(A0),eigvalsh(B0)]))
    assert hess[0]<1e-11 and hess[1]>.019
    # The phase dispersion coefficient includes *signed* relaxation.
    G=B0+np.outer(u,u)
    denom=u@solve(A0,u,assume_a='sym')
    slopes=[]
    for n in np.eye(3):
        j=matrix(np.pi*n/2).imag@u
        b=-.5*(u@(matrix().real-H(0,zero).real)@u)-j@solve(G,j,assume_a='sym')
        slopes.append(b/denom)
    print('Q=6 pattern squared sound speeds',slopes)
    assert slopes[0]>0>slopes[1] and abs(slopes[1]-slopes[2])<1e-10
    rows=[]
    for k in (0.,.005,.01,.02,.05,.08,.1,.15,.2,np.pi/12,.35,.5):
        v=dict(k=k)
        for n,name,label,expected in zip(np.eye(3)[:2],['axial','transverse'],['X','Y'],slopes[:2]):
            B=matrix(k*n)+L
            A=B+D
            w2=eigvals(A@B)
            w=np.sqrt(w2[np.argsort(abs(w2))])
            if not k:
                assert max(abs(w.imag))<2e-6 and abs(w[0])<2e-6 and .035<abs(w[1])<.036
            if k==.005:
                assert abs(w[0]**2/k**2/expected-1)<.005
            if k==np.pi/12 and label=='X':
                assert abs(max(abs(w.imag))-.01351713)<1e-7
                M=np.block([[np.zeros_like(B),B],[-A,np.zeros_like(B)]])
                assert abs(max(eigvals(M).real)-max(abs(w.imag)))<1e-8
            v[name]=float(max(abs(w.imag))) if k else 0.
            v['gap'+label]=float(abs(w[1]))
        rows.append(v)
    return rows


def vortex():
    z=carrier(30.)
    T=tangent(z,30.)
    phase=np.r_[-z.imag,z.real]/np.linalg.norm(z)
    err=T@phase
    assert np.linalg.norm(err)<1e-9
    # Remove roundoff in the symmetry direction before probing tiny eigenvalues.
    T-=np.outer(err,phase)+np.outer(phase,err)-np.outer(phase,phase)*(phase@err)
    near=np.sort(abs(eigvalsh(T)))[:4]
    print('Circulating branch static |eigenvalues|',near,'phase residual',np.linalg.norm(err))
    assert near[0]<1e-10 and .00032<near[1]<=near[2]<.00033 and near[3]>3.
    rows=[]
    for k in (0.,.05,.1,.2,.5,1.):
        h=H(1,[k,0,0])-H(1,zero)
        M=T+block_diag(h,h)
        # In real-space quadratures the same Bloch hopping acts on x and y.
        lam=eigvals(np.vstack((M[264:],-M[:264])))
        w=np.sort(abs(lam))
        assert .54<w[2]<.56 and max(abs(lam.real))<2e-5
        if k==0:
            assert w[1]<2e-5
        else:
            assert .008<w[0]/k<.011
        rows.append(dict(k=k,soft=float(w[0]) if k else 0.,
                         gap=float(w[2]),growth=float(max(lam.real if k else lam.real[abs(lam)>.01]))))
    return rows


def metadata():
    return dict(pattern=pattern(),vortex=vortex())


if __name__=='__main__':
    for name,rows in metadata().items():
        for row in rows:
            print(name,row)
    print('PASS nonuniform BdG, transverse instability, axial quartet and circulating gap')
