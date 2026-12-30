"""Independent static susceptibility and soft-mode audit for COLLECTIVE.md."""
import numpy as np
from scipy.linalg import eigh, solve, eigvalsh
from mass_audit import matrices
from reference.gfd64.model import contacts, chi
from memory_audit import js

H=matrices('resolved')
pairs=np.vstack([contacts+i for i in [0,64,132,196]])
zero=np.zeros(3)


def background(Q=6.,g=1.):
    h=H(1,zero).real
    d=np.zeros(264)
    for _ in range(100):
        values,U=eigh(h+np.diag(d))
        u=U[:,0]*np.sign(U[128,0])
        z=u*np.sqrt(Q)
        a=z[pairs]
        r=np.linalg.norm(a,axis=1)/np.sqrt(2)
        assert max(r)<1
        updated=np.zeros(264)
        updated[pairs]=(g*r/(1-r))[:,None]
        if max(abs(updated-d))<2e-14:
            break
        d=updated
    else:
        raise AssertionError('No convergence')
    assert values[1]-values[0]>.5
    D=np.zeros_like(h)
    for ij,v,R in zip(pairs,a,r):
        D[np.ix_(ij,ij)]=g*np.outer(v,v)/(2*R*(1-R)**2)
    assert np.max(abs(a[:,0]-a[:,1]))<1e-12
    p=np.zeros(264)
    p[64:128]=g*chi**2*np.sign(z[64:128])/(2*(1-abs(z[64:128]))**2)
    return u,values[0],np.diag(d-values[0]),D,p


def force(z):
    y=np.zeros_like(z)
    r=np.linalg.norm(z[pairs],axis=1)/np.sqrt(2)
    y[pairs]=z[pairs]*(r/(1-r))[:,None]
    return y


def verify():
    live=js("""
    const c=require('./collective')
    console.log(JSON.stringify([1,6,12].map(Q=>{
      const st=c.state(Q)
      return {Q,mu:st.mu,u:[...st.u],b:st.b,...c.limits(st),
       kernel:['power','pascal'].map(kind=>[.1,.01,.003].map(k=>c.response(st,k,[1,2,3],kind)))}
    })))
    """)
    for q in live:
        Q=q['Q']
        u,mu,L,D,p=background(Q)
        assert abs(q['mu']-mu)<1e-11 and abs(abs(u@q['u'])-1)<1e-12
        A0=H(1,zero).real+L+D
        assert eigvalsh(A0)[0]>.01
        z=u*np.sqrt(Q)
        # The common force on each pair from opposite signed insertions
        # has zero imaginary part in the carrier frame, including at finite phase.
        m=np.zeros(264)
        m[64:128]=chi
        for phase in [0.,.4,1.57]:
            def even(t):
                v=t*m*np.exp(1j*phase)
                return ((force(z+v)+force(z-v))/2-force(z))/t**2
            val=(4*even(.0005)-even(.001))/3
            assert np.max(abs(val-p))<5e-8
        for j,src in enumerate([u,p]):
            for item in q['kernel'][j]:
                k=item['k']
                B=H(1,np.array([1,2,3])*k/np.sqrt(14))+L
                A=B+D
                for key,M in [('phase',B),('density',A)]:
                    val=src@solve(M,src,assume_a='pos')
                    assert abs(item[key]/val-1)<1e-7,(key,item,val)
        # B b = omega^2 A^{-1} b. Verify a genuine dynamical frequency,
        # separately from curvature and compressibility estimates.
        for direction in np.eye(3).tolist()+[[1,2,3]]:
            v=np.array(direction)/np.linalg.norm(direction)
            for k in [.01,.005]:
                B=H(1,k*v)+L
                A=B+D
                inv=solve(A,np.eye(264),assume_a='pos')
                w2=eigvalsh(B,inv,subset_by_index=[0,1])
                assert w2[0]>0 and w2[1]>.1
                c=np.sqrt(w2[0])/k
                assert abs(c/q['speed']-1)<.00025
                assert abs(eigvalsh(B,subset_by_index=[0,0])[0]/k**2-q['b'])<1e-5
        # Two independent thermodynamic derivatives at the common frequency.
        dQ=1e-4
        dmu=(background(Q+dQ)[1]-background(Q-dQ)[1])/(2*dQ)
        assert abs(2*Q*dmu*q['compress']-1)<1e-7
        print('Q, mu, b, soft speed, branch at .005, Pascal drive projection',
              Q,mu,q['b'],q['speed'],c,u@p)
    print('PASS JS and dense operators, three powers, contact even force, four directions and thermodynamic check')


if __name__=='__main__':
    verify()
