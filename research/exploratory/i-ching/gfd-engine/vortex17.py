"""Cyclic standing circulation on a resolved primitive pair. See VORTEX17.md."""
import numpy as np
from scipy.linalg import solve, block_diag
from acoustic import H, pairs, zero
from swirl import loop, tail
from reference.gfd64.model import chi

h=H(1,zero).real
anchors=np.array([6,11,13])+64
active=np.array([np.flatnonzero((pairs==a).any(axis=1))[0] for a in anchors])
pivot=264+anchors[0]


def shift(z):
    r=np.linalg.norm(z[pairs],axis=1)/np.sqrt(2)
    assert max(r)<1
    val=np.zeros(264)
    val[pairs]=(r/(1-r))[:,None]
    return r,val


def tangent(z,mu):
    r,d=shift(z)
    B=h+np.diag(d-mu)
    J=block_diag(B,B)
    for p,a in zip(pairs,r):
        if a>0:
            ix=np.r_[p,p+264]
            v=np.r_[z[p].real,z[p].imag]
            J[np.ix_(ix,ix)]+=np.outer(v,v)/(2*a*(1-a)**2)
    return J


def carrier(mu=30.,sign=-1):
    z=np.zeros(264,complex)
    d=mu-(1-2*sign)
    z[pairs[active]]=(d/(1+d))*np.exp(2j*np.pi*np.arange(3)/3)[:,None]*np.array([1,sign])
    for _ in range(25):
        err=h@z+(shift(z)[1]-mu)*z
        if np.linalg.norm(err)<1e-11:
            return z
        T=tangent(z,mu)
        T[pivot,:]=T[:,pivot]=0
        T[pivot,pivot]=1
        rhs=np.r_[err.real,err.imag]
        rhs[pivot]=0
        delta=solve(T,rhs,assume_a='sym')
        z-=delta[:264]+1j*delta[264:]
    raise ValueError('Carrier did not converge')


def metadata():
    rows=[]
    for mu in [10,12,15,20,24,30]:
        z=carrier(mu)
        prod=z[loop].conj()*z[tail]
        flow=-2*h[loop,tail]*prod.imag
        r,F=shift(z)
        rows.append(dict(mu=mu, power0=float(np.vdot(z[:132],z[:132]).real),
                         power1=float(np.vdot(z[132:],z[132:]).real),
                         rmax=float(max(r)), current=float(sum(flow)),
                         winding=round(np.angle(prod).sum()/(2*np.pi)),
                         weakest=float(min(abs(flow))), residual=float(np.linalg.norm(h@z+(F-mu)*z))))
    return dict(rows=rows)


def certify(mu):
    """Fixed-point proof on a phase slice. All tests after rounding are integer inequalities."""
    from math import isqrt
    z=carrier(mu)
    T=tangent(z,mu)
    T[pivot,:]=T[:,pivot]=0
    T[pivot,pivot]=1
    # R / B represents the approximate inverse. X / A is a sharpened center.
    A,B=2**90,2**48
    R=np.vectorize(lambda x:int(round(x*B)),otypes=[object])(np.linalg.inv(T))
    X=np.array([round(t*A) for t in np.r_[z.real,z.imag]],dtype=object)
    M=np.rint(36*block_diag(h,h)).astype(int)-mu*36*np.eye(528,dtype=int)
    # All structural coefficients in h have denominator dividing 36.
    assert np.max(abs(36*h-np.rint(36*h)))<1e-12

    def evaluate(X):
        J=M.astype(object)*A
        y=(M.astype(object)@X)*A
        for p in pairs:
            ix=np.r_[p,p+264]
            v=X[ix]
            r=isqrt((v@v)//2)
            assert 2<=r and 1000*r<965*A
            f=36*A*r//(A-r)
            y[ix]+=f*v
            J[ix,ix]+=f
            J[np.ix_(ix,ix)]+=18*A*A*np.outer(v,v)//(r*(A-r)**2)
        J[pivot,:]=J[:,pivot]=0
        J[pivot,pivot]=36*A
        y[pivot]=X[pivot]*36*A
        return y,J

    y,_=evaluate(X)
    X-=R@y//(36*A*B)
    assert X[pivot]==0 and max(abs(X))<A and X[anchors[0]]>A//2
    y,J=evaluate(X)
    C=36*A*B
    Rnorm=max(np.sum(abs(R),axis=1))
    defect=max(abs(R@y))+Rnorm*36*A*10**6
    # Bound I - R J using sparse exact columns and conservative rounding bounds.
    E=np.eye(528,dtype=object)*C
    for j in range(528):
        k=np.flatnonzero(J[:,j])
        E[:,j]-=R[:,k]@J[k,j]
    norm=max(np.sum(abs(E),axis=1))+Rnorm*36*10**6
    assert 8*norm<C
    assert 4*defect*10**12<C*A
    assert 8*Rnorm*10**6<B*10**12
    # Entire box has the same signs on all loop edges and same winding.
    # Each clockwise increment lies in (-pi,0). Count crossings
    # using a ray whose endpoints stay off the ray and its opposite.
    assert all(abs(X[i]+X[i+264])>A//10**8 for i in loop)
    winding=0
    for i,j in zip(loop,tail):
        assert X[i]*X[j+264]-X[j]*X[i+264]<-A*A//10**8
        if X[i]+X[i+264]>0>X[j]+X[j+264]:
            winding-=1
    assert winding==-5
    print('mu',mu,'inverse norm',Rnorm/B,'defect',defect/(C*A),'derivative error',norm/C)


def audit():
    from memory_audit import js
    assert np.all(chi[pairs[active]-64]==[-1,1])
    # All contact tiles from the occupied three alternating pairs.
    for row in metadata()['rows']:
        print(row)
        mu=row['mu']
        z=carrier(mu)
        assert row['winding']==-5 and row['current']<0 and row['residual']<1e-10
        assert abs(z[64])<1e-10 and row['power1']>0
        assert np.linalg.norm((h*(z.conj()[:,None]*z).imag).sum(axis=1))<1e-10
        assert np.linalg.norm(tangent(z,mu)@np.r_[-z.imag,z.real])<1e-10
        certify(mu)
    for mu in [10,30]:
        z=carrier(mu)
        res=js(f"""
        const e=require('./mass').periodic('resolved',1,1)
        e.x.set({z.real.tolist()});e.y.set({z.imag.tolist()})
        const a=e.measure(),J=e.ring(0,1,0)
        e.step(1)
        const b=e.measure()
        console.log(JSON.stringify([[...e.x],[...e.y],J,e.ring(0,1,0),b.energy-a.energy]))
        """)
        delta=np.linalg.norm(res[0]+1j*np.asarray(res[1])-z*np.exp(-1j*mu))
        print('Native engine at t=1, mu, field error, current error, energy change',mu,delta,res[3]-res[2],res[4])
        assert delta<1e-7 and abs(res[3]-res[2])<1e-8 and abs(res[4])<1e-9
    print('PASS six certified periodic circulations and two native releases')


if __name__=='__main__':
    audit()
