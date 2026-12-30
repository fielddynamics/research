"""Anisotropic phase stiffness and phase-reference controls. See SCALE17.md."""
from functools import lru_cache
import numpy as np
from scipy.linalg import block_diag, solve, eigvalsh, eigvals
from scipy.optimize import brentq
from vortex17 import carrier, tangent, H, h, zero

axes=np.eye(3)
along=np.ones(3)/np.sqrt(3)
across=np.array([1.,-1.,0.])/np.sqrt(2)
# S_l,i = +/-1, so exp(i pi S_l,i /2)=i S_l,i on every port.
der=np.array([H(1,np.pi*n/2).imag for n in axes])
second=np.array([[H(1,np.pi*(n+m)/2).real-H(0,zero).real for n in axes] for m in axes])


def setup(mu):
    z=carrier(mu)
    Q=np.vdot(z,z).real
    u=np.r_[z.real,z.imag]/np.sqrt(Q)
    e=np.r_[-z.imag,z.real]/np.sqrt(Q)
    M=tangent(z,mu)
    r=M@e
    assert np.linalg.norm(r)<1e-9
    M-=np.outer(e,r)+np.outer(r,e)-(e@r)*np.outer(e,e)
    return Q,u,e,M


@lru_cache(None)
def coefficients(mu):
    Q,u,e,M=setup(mu)
    j=np.column_stack([np.r_[v@e[:264],v@e[264:]] for v in der])
    base=sum(np.einsum('i,abij,j->ab',q,second,q) for q in np.split(e,2))/2
    R=solve(M+np.outer(e,e),np.column_stack((j,u)),assume_a='sym')
    b=base-j.T@R[:,:3]
    w=j.T@R[:,3]
    d=u@R[:,3]
    # The input is invariant under a cyclic permutation modulo global phase.
    assert max(abs(b-np.roll(b,(1,1),axis=(0,1))).ravel())<1e-12
    assert np.ptp(w)<1e-12 and np.linalg.norm(b-b.T)<1e-12
    assert d>0 and min(eigvalsh(b))>0
    return Q,b,w,d


def row(mu):
    Q,b,w,d=coefficients(mu)
    parallel=along@b@along
    transverse=across@b@across
    axial=b[0,0]
    drift=w[0]/d
    return dict(mu=float(mu),Q=float(Q),axial=float(axial),
                parallel=float(parallel),transverse=float(transverse),
                anisotropy=float(transverse/parallel),compress=float(2*Q*d),
                speed=float(drift+np.sqrt(drift**2+axial/d)),drift=float(drift))


def metadata():
    rows=[row(mu) for mu in (10,12,15,20,24,30)]
    cross=brentq(lambda mu: coefficients(mu)[1][0,1],10.,12.,xtol=1e-9)
    tuned=row(cross)
    assert abs(tuned['anisotropy']-1)<1e-7
    return dict(rows=rows,tuned=tuned)


def audit():
    data=metadata()
    for rowdata in data['rows']+[data['tuned']]:
        mu=rowdata['mu']
        print(rowdata)
        # Independent check of the amplitude coefficient along the branch.
        eps=.001
        v1=carrier(mu+eps)
        v2=carrier(mu-eps)
        derivative=(np.vdot(v1,v1).real-np.vdot(v2,v2).real)/(2*eps)
        assert abs(derivative/rowdata['compress']-1)<1e-6
    # Away from zero, compare the actual 528-dimensional response and
    # dynamical spectrum to the leading-order prediction.
    mu=data['tuned']['mu']
    Q,u,e,M=setup(mu)
    _,b,w,d=coefficients(mu)
    for n in [axes[0],along,across]:
        values=[]
        for k in [.02,.01]:
            D=block_diag(*[H(1,k*n)-h]*2)
            V=M+D
            grad=np.sqrt(Q)*(2*mu*u+D@u)
            cols=np.column_stack((e,grad))
            phase,energy=np.diag(cols.conj().T@solve(V,cols,assume_a='her')).real
            values.append(k*k*energy)
            print('direction, k, k² phase, energy, k² energy',n,k,k*k*phase,energy,values[-1])
            assert abs(k*k*phase*(n@b@n)-1)<.001
        assert abs(values[1]/values[0]-.25)<.00001
        freq=1j*eigvals(np.vstack((V[264:],-V[:264])))
        pair=np.sort(freq[np.argsort(abs(freq))][:2].real)/k
        drift=w@n/d
        prediction=drift+np.array([-1,1])*np.sqrt(drift**2+n@b@n/d)
        print('speeds and prediction',pair,prediction)
        assert np.max(abs(pair-prediction))<2e-6 and abs(pair.mean()-drift)<1.e-8
        assert np.max(abs(freq.imag))<1e-6
    from energy17 import Response
    probe=Response('vortex')
    b=coefficients(30)[1]
    for n in [axes[0],along,across]:
        s=probe.sample(.001,n)
        assert abs(s['phase']*(n@b@n)-1)<1e-5
    print('PASS anisotropic phase coefficients, tuned isotropy, finite-wave slopes and energy test')


if __name__=='__main__':
    audit()
