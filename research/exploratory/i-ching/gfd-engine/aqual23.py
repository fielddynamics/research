"""Proof 29 annulus plus a transverse quadrupole and its quadratic responses."""
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import roots_legendre

def background(r):
    x=(1+np.sqrt(1+4*r*r))/(2*r*r)
    return x,x/(1+x),1-1/(1+x)**2,1/(1+x)**2,2/(1+x)**3

def equations(r,y):
    x,m,A,mp,Ap=background(r)
    dip,flux,U,D,*_=y
    # Proof 29 dipole translation control.
    source=-4*x**2*(3*x**4+26*x**3+56*x**2+48*x+16)/(3*r*(1+x)**2*(x+2)**4)
    u=D/(r*r*A)
    out=[flux/(r*r*A),6*m*dip+source,u,6*m*U]
    for i,k in enumerate((0,6,20)):
        W,F=y[4+2*i:6+2*i]
        B=(r*r*Ap*u*u+(6-k/2)*mp*U*U)/2
        out.extend([(F-B)/(r*r*A),k*(m*W+mp*u*U/2)])
    # At fixed mean flux keep only the inhomogeneous part of W0'.
    out.append(-(.5*Ap*u*u+3*mp*U*U/r**2)/A)
    return np.array(out)

def solve(tol):
    def bc(a,b):
        return np.r_[a[:10:2]-[0,1,0,0,0],b[:10:2],b[-1]]
    r=np.linspace(1,8,101)
    sol=solve_bvp(equations,bc,r,np.zeros((11,len(r))),tol=tol,max_nodes=15000)
    assert sol.success,sol.message
    return sol.sol

def angular_audit(sol):
    # Direct quadrature of the exact nonlinear vector flux. The only
    # potential perturbation supplied here is the first-order harmonic.
    t,w=roots_legendre(28)
    phi=2*np.pi*np.arange(32)/32
    x,y,z=np.broadcast_arrays(t[:,None],np.sqrt(1-t[:,None]**2)*np.cos(phi),
                               np.sqrt(1-t[:,None]**2)*np.sin(phi))
    n=np.stack([x,y,z],axis=-1)
    h=y*y-z*z
    grad=2*(np.stack([0*x,y,-z],axis=-1)-n*h[...,None])
    mean=lambda a:np.sum(a*w[:,None])/64
    p=(3*x*x-1)/2
    k4=x**4+y**4+z**4-.6
    cyc=((x*x-y*y)**2+(y*y-z*z)**2+(z*z-x*x)**2)/3
    np.testing.assert_allclose(cyc,k4+4/15,atol=1e-14)
    np.testing.assert_allclose([mean(h*p),mean(h*h),mean(h*h*p)*5,mean(k4)],
                              [0,4/15,-8/21,0],atol=1e-13)
    for r in (1.,1.56,2.,4.,8.):
        s,mu,A,mp,Ap=background(r)
        U=sol(r)[2]
        u=sol(r,1)[2]
        v=h[...,None]*n*u+U/r*grad
        def radial(e):
            q=n*s+v*e
            length=np.linalg.norm(q,axis=-1)
            return np.sum(n*q,axis=-1)*length/(1+length)
        # Rationalization via a symmetric difference and Richardson step.
        def second(e):return (radial(e)+radial(-e)-2*radial(0))/(2*e*e)
        coeff=(4*second(.0005)-second(.001))/3
        for L,test in [(0,np.ones_like(x)),(6,p),(20,k4)]:
            B=(r*r*Ap*u*u+(6-L/2)*mp*U*U)/2
            np.testing.assert_allclose(r*r*mean(coeff*test),B*mean(h*h*test),atol=2e-8)
        np.testing.assert_allclose(r*r*(A*sol(r,1)[-1]*4/15+mean(coeff)),0,atol=2e-8)
        np.testing.assert_allclose(r*r*(A*sol(r,1)[4]*4/15+mean(coeff)),sol(1)[5]*4/15,atol=2e-8)

def metadata():
    sol=solve(2e-9)
    r=np.linspace(1,8,701)
    check=solve(2e-7)
    a=sol(r)
    np.testing.assert_allclose(a,check(r),atol=2e-8,rtol=1e-6)
    angular_audit(sol)
    dip=a[0]
    assert abs(dip.max()-.05231)<1e-5 and abs(r[dip.argmax()]-1.56)<.02
    assert np.all(a[2,1:-1]>0)
    assert np.ptp(a[5])<1e-12
    return dict(radius=r.tolist(),dipole=dip.tolist(),quad=a[2].tolist(),
                monopole=(a[4]*4/15).tolist(),fixed=(a[10]*4/15).tolist(),
                induced2=(-8*a[6]/21).tolist(),cubic=a[8].tolist(),
                flux=float(a[5,0]*4/15))

if __name__=='__main__':
    import json,sys
    obj=metadata()
    for k,v in obj.items():
        if isinstance(v,list):
            j=np.argmax(abs(np.array(v)))
            print(k,'absolute peak at',obj['radius'][j],v[j],'r=2',v[100])
        else: print(k,v)
    if len(sys.argv)>1:
        from pathlib import Path
        Path(sys.argv[1]).write_text(json.dumps(obj,allow_nan=False))
    print('PASS Proof 29 annulus, angular products, flux differences and refinement')
