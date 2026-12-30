"""Minimal angular extension of the measured two-shell coefficients."""
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import roots_legendre
from aqual23 import background
from tree21 import lattice

def eq(r,y):
    _,mu,A,mp,Ap=background(r)
    U,D,V,E,W,F,H,L=y
    u,v=D/(r*r*A),E/(r*r*A)
    B=4/35*(r*r*Ap*u*v+8*mp*U*V)
    C=4/35*mp*(4*u*V-2*v*U)
    b=4/105*(r*r*Ap*v*v/2+6*mp*V*V)
    return np.array([u,6*mu*U,v,12*mu*V,(F-B)/(r*r*A),2*mu*W+C,(L-b)/(r*r*A),0*r])

def solve(tol):
    def bc(a,b):return np.r_[a[::2]-[1,1,0,0],b[::2]]
    r=np.linspace(1.,8.,101)
    sol=solve_bvp(eq,bc,r,np.zeros((8,len(r))),tol=tol,max_nodes=16000)
    assert sol.success,sol.message
    return sol.sol

def audit(sol):
    t,w=roots_legendre(28)
    phi=np.arange(32)*2*np.pi/32
    X,Y,Z=np.broadcast_arrays(t[:,None],np.sqrt(1-t[:,None]**2)*np.cos(phi),
                               np.sqrt(1-t[:,None]**2)*np.sin(phi))
    n=np.stack([X,Y,Z],axis=-1)
    h=Y*Y-Z*Z
    g=2*(np.stack([0*X,Y,-Z],axis=-1)-n*h[...,None])
    dx=np.array([1,0,0])-X[...,None]*n
    mean=lambda a:np.sum(a*w[:,None])/64
    dot=lambda a,b:np.sum(a*b,axis=-1)
    assert abs(mean(X*X*h*h)-4/105)<1e-13
    for r in (1.,1.5,2.,4.,8.):
        x,m,A,mp,Ap=background(r)
        U,_,V=sol(r)[:3]
        u,_,v=sol(r,1)[:3]
        a=u*h[...,None]*n+U/r*g
        b=X[...,None]*v*h[...,None]*n+V/r*(X[...,None]*g+h[...,None]*dx)
        def flux(e,f):
            p=x*n+e*a+f*b
            l=np.linalg.norm(p,axis=-1,keepdims=True)
            return p*l/(1+l)
        def cross(e):
            return (flux(e,e)+flux(-e,-e)-flux(e,-e)-flux(-e,e))/(4*e*e)
        z=(4*cross(.0005)-cross(.001))/3
        observed=[3*r*r*mean(X*dot(n,z)),3*r*mean(dot(dx,z))]
        prediction=[4/35*(r*r*Ap*u*v+8*mp*U*V),4/35*mp*(4*u*V-2*v*U)]
        np.testing.assert_allclose(observed,prediction,atol=2e-8)

def metadata(rows):
    r=np.linspace(1,8,701)
    sol=solve(2e-9)
    audit(sol)
    U,_,V,_,W,_,H,L=sol(r)
    np.testing.assert_allclose(sol(r),solve(2e-7)(r),atol=2e-8,rtol=1e-6)
    xyz=lattice(2)[0]
    x,y,z=xyz.T
    X,Y,Z=xyz.T/np.sqrt(8.)
    nonzero=(y*y!=z*z)
    assert np.all(np.sum(xyz[nonzero]**2,axis=1)==8)
    out=[]
    for q in rows:
        a,b=q['a'],q['b']
        d2,d3=-(a+b),-np.sqrt(2)*(a-b)
        np.testing.assert_allclose((d2+d3*X)*(Y*Y-Z*Z),np.where(x>0,a,b)*(z*z-y*y)/4,atol=1e-14)
        out.append(dict(time=q['time'],d2=d2,d3=d3,product=d2*d3,at2=d2*d3*W[100],
                        axial=q['axial']))
    assert not np.all(np.sign([q['product']*q['axial'] for q in out])==np.sign(out[0]['product']*out[0]['axial']))
    return dict(octupole=V.tolist(),induced1=W.tolist(),mono3=H.tolist(),flux3=float(L[0]),rows=out)

if __name__=='__main__':
    import json
    from pathlib import Path
    from oscillator23 import metadata as osc
    x=metadata(osc()['rows'])
    print('PASS nonlinear mixed flux and radial convergence',x['rows'])
