"""One face drive, twelve contact radii. See VACANCY16.md."""
from itertools import combinations
import numpy as np
import sympy as sp

from memory_audit import js
from reference.gfd64.model import f,c,u,k,chi,contacts,full,T

M=T/2
H=full()
active=chi**2
U=np.eye(4)[f]/4


def flux(x):
    z=M@x
    return M.T@np.array([sum(a/(1+a) for j in range(4) if i!=j
                              for a in [np.sqrt(2*(z[i]**2+z[j]**2))])*z[i]/3
                         for i in range(4)])


def encode(x,theta=0.):
    z=M@x
    return active*((z[c]-z[u]+np.exp(1j*theta)*(z[f]-z[k]))/np.sqrt(2)
                   +1j*(z[c]+z[u]))


def exact():
    # On the x axis the base face vector is (1,1,-1,-1)/2.
    z=[sp.Rational(int(t),2) for t in T[:,0]]
    C,S=sp.symbols('C S',real=True)
    h=sp.Matrix((2*H).astype(int))/2
    assert np.array_equal(H,np.array(h,float))
    a=sp.zeros(132,1)
    for j in np.flatnonzero(active):
        a[64+int(j)]=(z[c[j]]-z[u[j]]+(C+sp.I*S)*(z[f[j]]-z[k[j]]))/sp.sqrt(2)+sp.I*(z[c[j]]+z[u[j]])
    b=h*a
    d=h*b
    def reduce(t):
        return sp.expand(sp.re(t.expand())).subs(S*S,1-C*C).expand()
    for j,pair in enumerate(64+contacts):
        assert reduce(sum(a[i].conjugate()*a[i] for i in pair))==2
        assert reduce(sum(-sp.I*a[i].conjugate()*b[i] for i in pair))==0
        value=reduce(sum(b[i].conjugate()*b[i]-a[i].conjugate()*d[i] for i in pair))
        if j==0: assert value==-42+sp.sqrt(2)*S
        if j==1: assert value==-27-C+S/sp.sqrt(2)
    print('Exact x-axis normalized pair accelerations',-42+sp.sqrt(2)*S,-27-C+S/sp.sqrt(2))


def run():
    exact()
    assert np.array_equal(active,np.isin(np.arange(64),contacts).astype(int))
    assert np.array_equal(U.T@U,np.eye(4))
    v=np.zeros(64);v[[5,10,53,58]]=[1,-1,1,-1]
    assert not np.any(active*v) and not np.any(U.T@v)
    assert v@H[64:128,64:128]@v==-4
    for n in ([1,0,0],[1,1,1],[1,2,3]):
        x=.5*np.array(n)/np.linalg.norm(n)
        z=M@x
        off=(1-active)*z[f]*.4
        assert np.allclose(U.T@off,z) and not np.any(active*off)
        drive=2*z[f]
        settled=drive.copy()
        radii=np.linalg.norm(drive[contacts],axis=1)/np.sqrt(2)
        settled[contacts]/=1+radii[:,None]
        r=np.linalg.norm(settled[contacts],axis=1)/np.sqrt(2)
        grad=settled-drive
        grad[contacts]+=settled[contacts]*(r/(1-r))[:,None]
        assert np.linalg.norm(grad)<1e-14
        direct=x-M.T@U.T@settled/8
        assert np.allclose(direct,flux(x)*3/8)
        mu=x@flux(x)/(x@x)
        cross=np.linalg.norm(flux(x)-mu*x)
        print(n,'active radial fraction',mu,'transverse',cross)
        if n==[1,0,0]:assert abs(mu-1/3)<1e-14
        if n==[1,1,1]:assert mu>1/3
        if n==[1,2,3]:assert cross>.001
        for theta in [0,.5,1.,3.]:
            b=encode(x,theta)
            assert abs(np.vdot(b,b)-24*x@x)<1e-12
            assert abs(np.vdot(b,H[64:128,64:128]@b)-8*x@x)<1e-12
            assert np.max(abs(np.linalg.norm(b[contacts],axis=1)/np.sqrt(2)-.5))<1e-14
    readings=js("""
    const {Engine}=require('./engine')
    const run=(theta,g,t)=>{
      const e=new Engine({seed:'transfer',g}),z=[.25,.25,-.25,-.25]
      for(let i=64;i<128;i++){
        const {c,u,f,chi}=e.local.nodes[i],k=f^c^u
        if(!chi)continue
        e.x[i]=(z[c]-z[u]+Math.cos(theta)*(z[f]-z[k]))/Math.SQRT2
        e.y[i]=(z[c]+z[u])+Math.sin(theta)*(z[f]-z[k])/Math.SQRT2
      }
      e.step(t)
      return e.pairs.slice(12,14).map(p=>p.reduce((s,i)=>s+e.x[i]**2+e.y[i]**2,0)/2)
    }
    console.log(JSON.stringify([0,.9,2].flatMap(theta=>[0,1,2].map(g=>[theta,g,...[-.0001,.0001,.1].map(t=>run(theta,g,t))]))))
    """)
    for theta,g,minus,plus,end in readings:
        acc=(np.array(minus)+plus-.5)/(.25e-8)
        expect=[-42+np.sqrt(2)*np.sin(theta),-27-np.cos(theta)+np.sin(theta)/np.sqrt(2)]
        assert max(abs(acc-expect))<2e-5,(theta,g,acc,expect)
        if theta==0 and g==1: print('R=.5 at t=.1, radii',np.sqrt(end))
    print('PASS capacity, native energy direction, isotropy, exact splitting, JS at 3 phases and 3 couplings')


if __name__=='__main__':
    run()
