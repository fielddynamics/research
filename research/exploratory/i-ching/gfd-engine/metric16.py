"""Two signed beat clocks and a common-metric test. See METRIC16.md."""
from functools import lru_cache

import numpy as np
from scipy.linalg import eigh, eigvalsh, solve
from acoustic import H, background, zero
from rectify import X
from memory_audit import js

h=H(1,zero).real
J=H(1,[np.pi/2,0,0]).imag
W=h-H(0,zero).real


@lru_cache(None)
def blocks(Q):
    u,mu,L,D,_=background(Q)
    B=h+L
    A=B+D
    assert np.linalg.norm(D@X)<1e-11
    K=X.T@B@X/24
    assert np.linalg.norm(B@X-X@K)<1e-11
    assert np.linalg.norm(K-K[::-1,::-1])<1e-11
    return u,A,B,K


def clocks(Q):
    u,A,B,K=blocks(Q)
    # The eigenvalues of B are phase stiffnesses. Relax the optical variables.
    j=J@u
    b=-.5*(u@W@u)-j@solve(B+np.outer(u,u),j,assume_a='pos')
    rho=2*Q*b
    chi=2*Q*(u@solve(A,u,assume_a='pos'))
    lapse=rho**.75/chi**.25
    gaps=[]
    for sign in (1,-1):
        Z=(np.eye(4)[:,:2]+sign*np.eye(4)[::-1,:2])/np.sqrt(2)
        gap=np.hypot(4,K[0,0]-K[1,1]+sign*2/3)
        assert abs(np.ptp(eigvalsh(Z.T@K@Z))-gap)<1e-11
        gaps.append(gap)
    return dict(Q=Q,lapse=float(lapse),plus=float(gaps[0]),minus=float(gaps[1]),
                ratio=float(gaps[0]/gaps[1]))


def metadata():
    return [clocks(Q) for Q in range(1,13)]


def dispersion(Q):
    _,A,B,K=blocks(Q)
    w,V=eigh(K)
    vectors=X@V/np.sqrt(24)
    M=A@B
    P=J@B+A@J
    C=-(W@B+A@W)/2-J@J
    values=[]
    for freq,x in zip(w,vectors.T):
        lam=freq**2
        assert np.linalg.norm(M@x-lam*x)+np.linalg.norm(M.T@x-lam*x)<1e-10
        correction=solve(M-lam*np.eye(264)+np.outer(x,x),P@x)
        values.append(x@(C@x+P@correction))
    def bands(k):
        perturb=H(1,k)-h
        return eigvalsh(B+perturb,solve(A+perturb,np.eye(264),assume_a='pos'))
    dist=np.sort(abs(bands(zero)[None,:]-w[:,None]**2),axis=1)
    assert max(dist[:,0])<1e-10 and min(dist[:,1])>.01
    for v in [[1,0,0],[1,2,3]]:
        def estimate(k):
            y=bands(k*np.array(v)/np.linalg.norm(v))
            return (y[abs(y[None,:]-w[:,None]**2).argmin(axis=1)]-w**2)/k**2
        rich=(4*estimate(.001)-estimate(.002))/3
        assert max(abs(rich-values))<3e-5,(values,rich)
    return w,np.array(values)


def run():
    live=js("""
    const G=require('./geometry16'),M=require('./mass')
    console.log(JSON.stringify([1,6,12].map(Q=>{
      const m=G.medium(Q),eps=1e-5
      const tests=[1,-1].map(sign=>{
        const e=M.periodic('resolved',1,1)
        e.x.set(m.st.z)
        for(let j=0;j<64;j++){
          const a=e.local.nodes[j].chi*eps/Math.sqrt(48)
          e.x[j]+=a
          e.x[196+j]+=sign*a
        }
        return [.25,.5,.75,1].map(t=>{
          e.step(.25)
          let p=0
          for(const k of [64,132]){
            let a=0,b=0
            for(let j=0;j<64;j++){
              const v=e.local.nodes[j].chi
              a+=v*e.x[k+j];b+=v*e.y[k+j]
            }
            p+=(a*a+b*b)/(24*eps*eps)
          }
          return p
        })
      })
      return {Q,lapse:m.lapse,tests}
    })))
    """)
    rows=metadata()
    assert min(np.diff([q['plus'] for q in rows]))>0
    assert max(np.diff([q['minus'] for q in rows]))<0
    for item in live:
        q=clocks(item['Q'])
        assert abs(q['lapse']-item['lapse'])<1e-10
        for y,d in zip(item['tests'],[q['plus'],q['minus']]):
            expect=(4*np.sin(np.arange(1,5)*d/8)/d)**2
            assert max(abs(y-expect))<1e-8,(q,y,expect)
        print(q)
        print('Frequencies and squared-frequency curvatures',dispersion(q['Q']))
    print('PASS two signed clocks, JS nonlinear propagation and independent dispersions')


if __name__=='__main__':
    run()
