"""Fixed-power link work and relaxed twist curvature on two closed rays."""
import json
from fractions import Fraction as Q

import numpy as np
from scipy.linalg import block_diag
from acoustic import H, zero
from vortex17 import chi, h, pairs, shift, tangent


def integer36(m):
    n = np.rint(36*m).astype(np.int64)
    assert np.max(abs(36*m-n)) < 1e-12
    return n


def amplitudes(q):
    return (1+2*q-q*q)/(4*(1+q*q)), (1-2*q-q*q)/(4*(1+q*q))


def branch(s, link=1):
    def rates(q):
        a,b = amplitudes(q)
        return 3-2*s*b/a-2*s*link/3+a/(1-a), 3-2*s*a/b+b/(1-b)
    def defect(q):
        m,n = rates(q)
        return m-n
    lo,hi = Q(0),Q(1,10)
    assert s*defect(lo)<0<s*defect(hi)
    for _ in range(55):
        mid=(lo+hi)/2
        if s*defect(mid)<0:
            lo=mid
        else:
            hi=mid
    assert hi-lo<Q(1,10**16)
    a,b=amplitudes(mid)
    assert 48*(a*a+b*b)==6
    return [a,s*b,-b,-s*a],rates(mid)[0]


def border(m,z):
    return np.block([[m,z[:,None]],[z[None,:],np.zeros((1,1),dtype=m.dtype)]])


def rownorm(m):
    return int(abs(m).sum(axis=1).max())


def certify(v,mu,X,h36,L36,s):
    # Integer approximations to the exact bordered matrices at the root.
    N=10**7
    D=36*N
    z=X@np.array([round(D*x) for x in v])
    diag=abs(X)@np.array([round(D*abs(x)/(1-abs(x))) for x in v])
    B=border(N*h36+np.diag(diag-round(D*mu)),z)
    A=B.copy()
    for p in pairs:
        x=abs(v[np.flatnonzero(X[p[0]])[0]])
        A[np.ix_(p,p)]+=round(D*x/(2*(1-x)**2))*np.array([[1,-1],[-1,1]])
    for K in (A,B):
        R=np.rint(N*np.linalg.inv(K/D)).astype(np.int64)
        assert rownorm(R)<350*N and rownorm(K)<25*D and abs(R).max()<10*N
        # Each dot product is bounded by 25 D * 10 N, below 2^63.
        err=K@R-D*N*np.eye(len(K),dtype=np.int64)
        assert int(abs(err).max())*len(K)*1000<D*N
    # Certify one axial response and the sign of the relaxed curvature.
    g=np.r_[L36@np.array([round(N*x) for x in v]),0]
    assert rownorm(L36)<=36 and abs(g).sum()<10*D
    y=np.rint(N*np.linalg.solve(B/D,g/D)).astype(np.int64)
    assert abs(y).max()<N
    assert int(abs(B@y-N*g).max())*10**6<D*N
    beta=Q(8*s,3)*v[0]**2-Q(int(g@y),6*D*N)
    assert beta>Q(1,50)


def metadata():
    o=np.zeros((4,0),dtype=int)
    c=chi[:,None]
    X=block_diag(c,c,o,c,c,o)
    h36=integer36(h)
    L36=integer36(H(1,np.array([np.pi/2,0,0])).imag)@X
    link=h-H(0,zero).real
    k3=np.array([[9,-6,0,2],[-6,9,0,0],[0,0,9,-6],[2,0,-6,9]])
    assert np.array_equal(h36@X,12*X@k3)
    assert np.array_equal(integer36(link)@X,12*X@(k3*(abs(k3)==2)))
    assert np.array_equal(X.T@X,24*np.eye(4))
    assert np.array_equal(X[pairs[:,0]],-X[pairs[:,1]])
    assert np.array_equal(np.sort(pairs.ravel()),np.flatnonzero(abs(X).sum(axis=1)))

    def energy(z,m):
        r=shift(z)[0]
        return (np.vdot(z,m@z).real+4*np.sum(-np.log1p(-r)-r-r*r/2))/6

    rows=[]
    for s in (1,-1):
        v,rate=branch(s)
        certify(v,rate,X,h36,L36,s)
        z=X@np.array(v,float)
        mu=float(rate)
        defect=np.linalg.norm(h@z+(shift(z)[1]-mu)*z)
        assert defect<1e-12 and abs(z@z-6)<1e-13
        J=tangent(z,mu)
        A,B=border(J[:264,:264],z),border(J[264:,264:],z)
        slope=z@link@z/6
        g=L36@np.array(v,float)/36
        y=np.linalg.solve(B,np.r_[g,0])[:-1]
        beta=-slope/2-g@y/6
        assert beta>.018 and s*slope<0
        step=1e-5
        def onsite(kappa):
            w,_=branch(s,kappa)
            return energy(X@np.array(w,float),H(kappa,zero))
        work=(onsite(1+step)-onsite(1-step))/(2*step)
        assert abs(work-slope)<1e-9

        # Correct the twisted state in the full complex space at fixed power.
        def twist(k):
            m=H(1,np.array([k,0,0]))
            w=z-1j*k*y
            freq=mu
            for _ in range(12):
                r=m@w+(shift(w)[1]-freq)*w
                if np.linalg.norm(r)<1e-12 and abs(np.vdot(w,w)-6)<1e-12:
                    break
                x=np.linalg.solve(A,np.r_[r.real,(np.vdot(w,w).real-6)/2])
                p=np.linalg.solve(B,np.r_[r.imag,z@w.imag])
                w-=x[:-1]+1j*p[:-1]
                freq+=x[-1]
            else:
                raise ArithmeticError('twist iteration failed')
            return (energy(w,m)-energy(z,h)-mu*(np.vdot(w,w).real-z@z)/6)/k**2
        check=(4*twist(.001)-twist(.002))/3
        assert abs(check-beta)<1e-7
        rows.append(dict(sign=s,a=float(v[0]),b=float(abs(v[1])),mu=mu,
                         residual=float(defect),slope=float(slope),beta=float(beta),
                         mass=float(.5/beta),forceOverMass=float(-2*beta*slope),
                         workCheck=float(work),twistCheck=float(check)))
    return dict(power=6,rows=rows)


if __name__=='__main__':
    print(json.dumps(metadata(),indent=2,allow_nan=False))
